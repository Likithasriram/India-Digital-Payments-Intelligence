import json
import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import httpx
from groq import APITimeoutError, Groq

from . import llm_client, smoke_test


class LLMClientTests(unittest.TestCase):
    @patch.dict(os.environ, {"GROQ_API_KEY": "mock-key", "GROQ_MODEL": "custom"}, clear=True)
    @patch("sys.stderr")
    def test_smoke_request_and_sanitized_http_400(self, stderr):
        requests = []

        def respond(request):
            requests.append(request)
            return httpx.Response(
                400,
                headers={"X-Private": "response-header-value"},
                json={"error": {
                    "code": "invalid_request",
                    "message": "Rejected credential mock-key.",
                    "details": "private diagnostic data",
                }},
            )

        transport = httpx.MockTransport(respond)
        with patch(
            "ai.llm_client.Groq",
            side_effect=lambda **options: Groq(
                http_client=httpx.Client(transport=transport), **options
            ),
        ):
            self.assertEqual(smoke_test.main(), 1)

        request, = requests
        self.assertEqual(str(request.url), "https://api.groq.com/openai/v1/chat/completions")
        self.assertEqual(json.loads(request.content), {
            "model": "openai/gpt-oss-20b",
            "messages": [{"role": "user", "content": "Reply with the single word OK."}],
        })
        self.assertEqual(
            "".join(call.args[0] for call in stderr.write.call_args_list),
            "FAIL. GroqCloud returned HTTP 400 (code invalid_request). "
            "Rejected credential [redacted].\n",
        )

    @patch.dict(os.environ, {"GROQ_API_KEY": "mock-key"}, clear=True)
    @patch("ai.llm_client.Groq")
    def test_completion_uses_default_model_and_bounded_retries(self, groq):
        create = groq.return_value.__enter__.return_value.chat.completions.create
        create.return_value = SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=" OK "))]
        )

        self.assertEqual(llm_client.complete("Ping"), "OK")
        create.assert_called_once_with(
            model="openai/gpt-oss-20b",
            messages=[{"role": "user", "content": "Ping"}],
        )
        self.assertEqual(groq.call_args.kwargs["timeout"], 20.0)
        self.assertEqual(groq.call_args.kwargs["max_retries"], 2)

    @patch.dict(os.environ, {}, clear=True)
    @patch("ai.llm_client.Groq")
    def test_missing_key_stops_before_connecting(self, groq):
        with self.assertRaisesRegex(llm_client.LLMError, "Set GROQ_API_KEY"):
            llm_client.complete("Ping")
        groq.assert_not_called()

    @patch.dict(os.environ, {"GROQ_API_KEY": "mock-key", "GROQ_MODEL": "custom"}, clear=True)
    @patch("ai.llm_client.Groq")
    def test_empty_response_with_configured_model(self, groq):
        create = groq.return_value.__enter__.return_value.chat.completions.create
        create.return_value = SimpleNamespace(choices=[])

        with self.assertRaisesRegex(llm_client.LLMError, "no assistant text"):
            llm_client.complete("Ping")
        self.assertEqual(create.call_args.kwargs["model"], "custom")

    @patch.dict(os.environ, {"GROQ_API_KEY": "mock-key"}, clear=True)
    @patch("ai.llm_client.Groq")
    @patch("sys.stderr")
    def test_smoke_test_reports_timeout(self, stderr, groq):
        create = groq.return_value.__enter__.return_value.chat.completions.create
        create.side_effect = APITimeoutError(request=None)

        self.assertEqual(smoke_test.main(), 1)
        stderr.write.assert_any_call("FAIL. GroqCloud request timed out.")
