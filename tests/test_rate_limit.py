import argparse
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from src import discover
from src.http_util import get_json
from src.rate_limit import ProviderStop, RateLimitStop, create_completion


def response(status, headers=None, text=""):
    return SimpleNamespace(status_code=status, headers=headers or {}, text=text, json=lambda: {"ok": True})


class ProviderRateLimit(Exception):
    status_code = 429

    def __init__(self, headers=None, code=None):
        self.response = response(429, headers)
        self.body = {"code": code}


class RateLimitTests(unittest.TestCase):
    def test_collection_retries_only_once_for_short_wait(self):
        client = MagicMock()
        client.get.return_value = response(429, {"retry-after": "3"})
        with patch("src.http_util.time.sleep") as sleep, self.assertRaisesRegex(RateLimitStop, "about 3 seconds"):
            get_json(client, "https://api.github.com/search/issues")
        sleep.assert_called_once_with(3)
        self.assertEqual(client.get.call_count, 2)

    def test_collection_can_recover_from_short_cooldown(self):
        client = MagicMock()
        client.get.side_effect = [response(429, {"retry-after": "2"}), response(200)]
        with patch("src.http_util.time.sleep"):
            self.assertEqual(get_json(client, "https://api.github.com/search/issues"), {"ok": True})

    def test_collection_stops_on_long_wait_but_does_not_retry_forbidden(self):
        client = MagicMock()
        client.get.side_effect = [
            response(403, {"retry-after": "120"}),
            response(403),
        ]
        with patch("src.http_util.time.sleep") as sleep:
            with self.assertRaisesRegex(RateLimitStop, "about 120 seconds"):
                get_json(client, "https://api.github.com/search/issues")
            self.assertIsNone(get_json(client, "https://api.github.com/search/issues"))
            sleep.assert_not_called()
        self.assertEqual(client.get.call_count, 2)

    def test_collect_command_exits_before_the_next_limited_query(self):
        from src import collect

        client = MagicMock()
        client.get.return_value = response(429)
        with tempfile.TemporaryDirectory() as directory:
            raw = Path(directory) / "raw.jsonl"
            host_client = MagicMock()
            host_client.__enter__.return_value = client
            with (
                patch.object(sys, "argv", ["collect", "--keywords", "csv", "excel", "--sources", "github"]),
                patch.object(collect, "RAW_PATH", raw),
                patch.object(collect, "load_ids", return_value=set()),
                patch.object(collect.httpx, "Client", return_value=host_client),
                self.assertRaises(SystemExit) as stopped,
            ):
                collect.main()
            self.assertEqual(stopped.exception.code, 75)
            client.get.assert_called_once()
            self.assertEqual(raw.read_text(), "")

    def test_quota_error_identifies_provider_without_retry(self):
        client = MagicMock(base_url="https://api.example.com/v1")
        client.chat.completions.create.side_effect = ProviderRateLimit(code="insufficient_quota")
        with self.assertRaisesRegex(RateLimitStop, r"api\.example\.com .* Check the provider's quota"):
            create_completion(client, model="example-model")
        client.chat.completions.create.assert_called_once_with(model="example-model")

    def test_completion_logs_rate_limit_and_successful_retry(self):
        client = MagicMock(base_url="https://api.groq.com/openai/v1")
        limited = ProviderRateLimit({
            "Retry-After": "7",
            "X-RateLimit-Remaining-Tokens": "42",
            "X-RateLimit-Reset-Tokens": "7.1s",
            "X-RateLimit-Remaining-Requests": "930",
            "Authorization": "secret-header",
        })
        limited.body["message"] = "Limit reached on tokens per minute (TPM). private-body"
        completed = SimpleNamespace(
            usage=SimpleNamespace(prompt_tokens=100, completion_tokens=20, total_tokens=120),
        )
        client.chat.completions.create.side_effect = [limited, completed]
        with patch("src.rate_limit.time.sleep") as sleep, self.assertLogs("src.rate_limit", "DEBUG") as records:
            result = create_completion(client, model="example-model", stage="extraction", item="github:1")
        self.assertIs(result, completed)
        sleep.assert_called_once_with(8)
        self.assertEqual(client.chat.completions.create.call_count, 2)
        logged = "\n".join(records.output)
        for detail in ("stage=extraction", "github:1", "status=429 action=retry", "limit=TPM",
                       "minute_tokens_remaining=42", "minute_token_reset=7.1s", "daily_requests_remaining=930",
                       "status=ok attempt=2", "total_tokens=120"):
            self.assertIn(detail, logged)
        self.assertNotIn("secret-header", logged)
        self.assertNotIn("private-body", logged)

    def test_completion_logs_stop_after_one_short_retry(self):
        client = MagicMock(base_url="https://api.groq.com/openai/v1")
        client.chat.completions.create.side_effect = ProviderRateLimit({"Retry-After": "2"})
        with patch("src.rate_limit.time.sleep") as sleep, self.assertLogs("src.rate_limit", "WARNING") as records:
            with self.assertRaises(RateLimitStop):
                create_completion(client, model="example-model", stage="mvp")
        sleep.assert_called_once_with(3)
        self.assertEqual(client.chat.completions.create.call_count, 2)
        self.assertIn("status=429 action=stop reason=retry_exhausted", records.output[-1])

    def test_bad_request_logs_code_without_logging_provider_payload(self):
        client = MagicMock(base_url="https://api.groq.com/openai/v1")
        error = Exception("private-request-data")
        error.status_code = 400
        error.body = {"error": {
            "code": "json_validate_failed",
            "message": "private-provider-message",
            "failed_generation": "private-generated-text",
        }}
        client.chat.completions.create.side_effect = error
        with self.assertLogs("src.rate_limit", "WARNING") as records, self.assertRaises(Exception) as raised:
            create_completion(
                client, model="example-model", stage="critique", max_tokens=850,
                response_format={"type": "json_object"},
            )
        self.assertIs(raised.exception, error)
        client.chat.completions.create.assert_called_once()
        logged = "\n".join(records.output)
        self.assertIn("status=400 code=json_validate_failed", logged)
        self.assertIn("response_format=json_object completion_cap=850 failed_generation_present=True", logged)
        self.assertNotIn("private-", logged)

    def test_groq_rejects_local_model_tag_before_request(self):
        client = MagicMock(base_url="https://api.groq.com/openai/v1")
        with self.assertRaisesRegex(ProviderStop, "local model tag"):
            create_completion(client, model="gpt-oss:20b")
        client.chat.completions.create.assert_not_called()

    def test_openai_pilot_models_use_compatible_completion_parameters(self):
        for model in ("gpt-5.4-2026-03-05", "gpt-5.4-mini-2026-03-17"):
            with self.subTest(model=model):
                client = MagicMock(base_url="https://api.openai.com/v1")
                create_completion(client, model=model, max_tokens=850, temperature=0.2)
                client.chat.completions.create.assert_called_once_with(
                    model=model, max_completion_tokens=850, temperature=0.2, reasoning_effort="none",
                )

    def test_unknown_model_stops_hypothesis_generation_after_one_request(self):
        from src.pipeline.hypothesize import generate_hypotheses_for_cluster

        client = MagicMock(base_url="https://api.groq.com/openai/v1")
        error = Exception("model does not exist")
        error.status_code = 404
        client.chat.completions.create.side_effect = error
        with self.assertRaisesRegex(ProviderStop, "HTTP 404.*missing-model"):
            generate_hypotheses_for_cluster(
                {"id": 1, "name": "Example"}, [], client, force=True, model="missing-model",
            )
        self.assertEqual(client.chat.completions.create.call_count, 1)

    def test_discovery_stops_after_429_and_reuses_extractions(self):
        client = MagicMock(base_url="https://api.example.com/v1")
        no_problem = SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="{}"))])
        client.chat.completions.create.side_effect = [no_problem, ProviderRateLimit({"Retry-After": "60"})]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            args = argparse.Namespace(
                track="general", raw=root / "raw.jsonl", limit=0, top_n=0, embedding_model="none",
                distance_threshold=0.30, model="example-model", market_evidence=None, force=False,
            )
            args.raw.write_text("".join(json.dumps({"id": f"web:{i}", "text": "Sample"}) + "\n" for i in range(3)))
            with (
                patch("src.discover.OpenAI", return_value=client) as factory,
                patch("src.discover.LLM_API_KEY", "test"),
                patch("src.discover.DATA_DIR", root),
                patch("src.extract.EXTRACT_CACHE_DIR", root / "cache"),
                patch("src.extract.time.sleep"),
            ):
                with self.assertRaisesRegex(RateLimitStop, "about 60 seconds"):
                    discover.run(args)
                self.assertEqual(client.chat.completions.create.call_count, 2)
                self.assertEqual(factory.call_args.kwargs["max_retries"], 0)
                client.chat.completions.create.reset_mock(side_effect=True)
                client.chat.completions.create.return_value = no_problem
                discover.run(args)
                self.assertEqual(client.chat.completions.create.call_count, 2)
                self.assertTrue((root / "discovery" / "general" / "report.md").exists())
