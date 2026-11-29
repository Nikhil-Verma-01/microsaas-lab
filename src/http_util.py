from __future__ import annotations

import logging
import time
from urllib.parse import urlsplit

import httpx

from .rate_limit import RateLimitStop, retry_seconds

log = logging.getLogger(__name__)
MAX_RATE_LIMIT_WAIT = 15


def get_json(
    client: httpx.Client,
    url: str,
    params: dict | None = None,
    headers: dict | None = None,
    max_retries: int = 5,
) -> dict | None:
    """GET with transient retries and at most one short rate-limit retry."""
    retried_rate_limit = False
    for attempt in range(max_retries):
        has_retry = attempt + 1 < max_retries
        try:
            response = client.get(url, params=params, headers=headers)
        except httpx.TransportError as exc:
            if has_retry:
                wait = 2 ** attempt
                log.warning("network error (%s); retrying in %ss", exc, wait)
                time.sleep(wait)
            continue

        status = response.status_code
        if status == 200:
            return response.json()
        if status == 422:
            log.warning("422 for params=%s: %s", params, response.text[:160])
            return None
        rate_limited = status == 429 or (
            status == 403 and (response.headers.get("x-ratelimit-remaining") == "0"
                               or "retry-after" in response.headers
                               or "secondary rate limit" in response.text.lower()
                               or "api rate limit exceeded" in response.text.lower())
        )
        if rate_limited:
            service = urlsplit(url).hostname or "Source"
            wait = retry_seconds(response.headers)
            if not has_retry or retried_rate_limit or wait is None or wait > MAX_RATE_LIMIT_WAIT:
                raise RateLimitStop(service, wait)
            retried_rate_limit = True
            log.warning("%s returned HTTP %s; retrying once in %ss", service, status, wait)
            time.sleep(wait)
            continue
        if status >= 500:
            if has_retry:
                time.sleep(2 ** attempt)
            continue
        log.error("HTTP %s: %s", status, response.text[:160])
        return None

    log.error("giving up on %s", url)
    return None
