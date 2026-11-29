"""Bounded rate-limit handling for discovery and source collection."""
from __future__ import annotations

import logging
import math
import re
import time
from datetime import timezone
from email.utils import parsedate_to_datetime
from functools import wraps
from urllib.parse import urlsplit

log = logging.getLogger(__name__)
MAX_COMPLETION_RETRY_WAIT = 15
RATE_LIMIT_HEADERS = {
    "x-ratelimit-limit-requests": "request_cap",
    "x-ratelimit-remaining-requests": "requests_remaining",
    "x-ratelimit-reset-requests": "request_reset",
    "x-ratelimit-limit-tokens": "token_cap",
    "x-ratelimit-remaining-tokens": "tokens_remaining",
    "x-ratelimit-reset-tokens": "token_reset",
}
BAD_REQUEST_CODES = {
    "context_length_exceeded",
    "invalid_request_error",
    "invalid_value",
    "json_validate_failed",
    "tool_use_failed",
    "unsupported_parameter",
}


class ProviderStop(RuntimeError):
    """A provider problem that requires stopping the current run."""


class RateLimitStop(ProviderStop):
    def __init__(self, service: str, retry_in: int | None = None, *, quota: bool = False):
        message = f"{service} rate limit reached"
        if quota:
            message += ". Check the provider's quota, credits, or billing before restarting."
        elif retry_in is not None:
            message += f". Try again in about {retry_in} seconds."
        else:
            message += ". Wait for the provider's rate limit to reset before restarting."
        super().__init__(message)


def retry_seconds(headers) -> int | None:
    headers = {key.lower(): value for key, value in headers.items()}
    value = headers.get("retry-after") or headers.get("retry-after-ms")
    if value:
        try:
            seconds = float(value)
            if not headers.get("retry-after"):
                seconds /= 1000
        except ValueError:
            try:
                when = parsedate_to_datetime(value)
                if when.tzinfo is None:
                    when = when.replace(tzinfo=timezone.utc)
                seconds = when.timestamp() - time.time()
            except (TypeError, ValueError, OverflowError):
                seconds = math.nan
        if math.isfinite(seconds):
            return max(1, math.ceil(seconds))
    reset = headers.get("x-ratelimit-reset", "")
    if headers.get("x-ratelimit-remaining") == "0" and reset.isdigit():
        return max(1, int(reset) - int(time.time()) + 1)
    return None


def validate_groq_model(model: str) -> None:
    if ":" in model:
        raise ProviderStop(
            f"Groq cannot use the local model tag {model!r}. "
            "Use a Groq model ID such as 'openai/gpt-oss-20b'."
        )


def _limit_details(headers, error: dict, provider: str) -> str:
    message = str(error.get("message", "")).lower()
    dimensions = (
        ("tokens per minute", "TPM"), ("requests per minute", "RPM"),
        ("tokens per day", "TPD"), ("requests per day", "RPD"),
    )
    dimension = next((label for phrase, label in dimensions if phrase in message), "unknown")
    details = [f"limit={dimension}"]
    for header, field in RATE_LIMIT_HEADERS.items():
        value = headers.get(header, "")
        if re.fullmatch(r"\d+|(?:\d+(?:\.\d+)?(?:ms|[smhd]))+", value):
            if provider == "api.groq.com":
                field = field.replace("request", "daily_request").replace("token", "minute_token")
            details.append(f"{field}={value}")
    return " ".join(details)


def _provider_error(exc: Exception) -> dict:
    body = getattr(exc, "body", None)
    error = body.get("error", body) if isinstance(body, dict) else {}
    return error if isinstance(error, dict) else {}


def create_completion(client, *, stage: str = "completion", item: str | int | None = None, **kwargs):
    """Retry one short cooldown and stop the run for persistent provider errors."""
    model = kwargs["model"]
    provider = urlsplit(str(getattr(client, "base_url", ""))).hostname or "LLM provider"
    if provider == "api.groq.com":
        validate_groq_model(model)
    if provider == "api.openai.com" and re.fullmatch(r"gpt-5\.4(?:-mini)?(?:-\d{4}-\d{2}-\d{2})?", model):
        # These pilot models accept temperature with reasoning disabled.
        kwargs.setdefault("reasoning_effort", "none")
        if kwargs["reasoning_effort"] != "none":
            kwargs.pop("temperature", None)
        if "max_tokens" in kwargs:
            kwargs.setdefault("max_completion_tokens", kwargs.pop("max_tokens"))
    context = f"stage={stage} provider={provider} model={model}"
    if item is not None:
        context += f" item={item!r}"
    for retried in (False, True):
        started = time.monotonic()
        try:
            result = client.chat.completions.create(**kwargs)
        except Exception as exc:
            status = getattr(exc, "status_code", None)
            if status == 404:
                raise ProviderStop(f"{provider} returned HTTP 404 for model {model!r}. Check the model ID and access on this provider.") from None
            if status in {401, 403}:
                raise ProviderStop(f"{provider} returned HTTP {status}. Check the API key and model access.") from None
            if status == 400:
                error = _provider_error(exc)
                code = error.get("code") or error.get("type")
                public_code = code if isinstance(code, str) and code in BAD_REQUEST_CODES else "unknown"
                response_format = kwargs.get("response_format") or {}
                log.warning(
                    "%s status=400 code=%s response_format=%s completion_cap=%s failed_generation_present=%s",
                    context, public_code, response_format.get("type", "default"),
                    kwargs.get("max_completion_tokens", kwargs.get("max_tokens", "provider_default")),
                    bool(error.get("failed_generation")),
                )
            if status != 429:
                from openai import APIConnectionError
                if isinstance(exc, APIConnectionError):
                    raise ProviderStop(f"Could not connect to {provider} for model {model!r}. Check that the configured endpoint is running and reachable.") from None
                raise
            response = getattr(exc, "response", None)
            headers = {key.lower(): value for key, value in response.headers.items()} if response is not None else {}
            error = _provider_error(exc)
            code = error.get("code") or error.get("type")
            quota = code in {"insufficient_quota", "billing_hard_limit_reached"}
            retry_in = retry_seconds(headers)
            details = _limit_details(headers, error, provider)
            if not retried and not quota and retry_in is not None and retry_in < MAX_COMPLETION_RETRY_WAIT:
                wait = retry_in + 1  # Allow the provider's rounded reset time to pass.
                log.warning("%s status=429 action=retry wait=%ss %s", context, wait, details)
                time.sleep(wait)
                continue
            reason = "quota" if quota else "retry_exhausted" if retried else "no_short_cooldown"
            log.warning("%s status=429 action=stop reason=%s retry_after=%s %s", context, reason, retry_in, details)
            raise RateLimitStop(f"{provider} ({model})", retry_in, quota=quota) from None
        else:
            usage = getattr(result, "usage", None)
            log.debug(
                "%s status=ok attempt=%d elapsed=%.2fs input_tokens=%s output_tokens=%s total_tokens=%s",
                context, 2 if retried else 1, time.monotonic() - started,
                getattr(usage, "prompt_tokens", None), getattr(usage, "completion_tokens", None),
                getattr(usage, "total_tokens", None),
            )
            return result


def stop_on_provider_error(main):
    @wraps(main)
    def run(*args, **kwargs):
        try:
            return main(*args, **kwargs)
        except RateLimitStop as exc:
            log.error("%s Restart without a force/rerun flag to reuse saved work.", exc)
            raise SystemExit(75) from None
        except ProviderStop as exc:
            log.error("%s", exc)
            raise SystemExit(78) from None
    return run
