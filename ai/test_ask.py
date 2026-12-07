import json
import unittest
from unittest.mock import patch

from . import ask
from .llm_client import LLMError
from .retrieve import Retriever


class AskTests(unittest.TestCase):
    @patch("ai.ask.complete")
    def test_real_retrieval_and_mocked_generation(self, complete):
        with Retriever(include=ask.is_public) as retriever:
            rows = retriever.search("What is UPI?")
            source = rows[0]
            complete.return_value = json.dumps({"claims": [
                {"claim": "UPI supports payments.", "sources": [source["chunk_id"]]}
            ]})
            result = ask.answer("What is UPI?", retriever)
            self.assertTrue(all(ask.is_public(row) for row in retriever.records.values()))
        prompt = complete.call_args.args[0]
        payload = json.loads(prompt.removeprefix(ask.INSTRUCTIONS))
        self.assertEqual(payload["evidence"], [
            {"id": row["chunk_id"], "text": row["text"]} for row in rows
        ])
        self.assertEqual(len(payload["evidence"]), 3)
        self.assertEqual(complete.call_args.kwargs["model"], "openai/gpt-oss-20b")
        self.assertIn(source["chunk_id"], result)
        self.assertIn(f"{source['source_file']}, PDF page {source['page']}", result)

    @patch("ai.ask.complete")
    def test_no_public_evidence_skips_api(self, complete):
        with Retriever() as retriever:
            question = "UPI transaction volume"
            self.assertTrue(retriever.search(question))
            self.assertEqual(ask.answer(question, retriever), ask.INSUFFICIENT)
        complete.assert_not_called()

    @patch("ai.ask.complete")
    def test_invalid_source_rejects_answer(self, complete):
        complete.return_value = '{"claims":[{"claim":"Unsupported","sources":["invented"]}]}'
        with Retriever(include=ask.is_public) as retriever:
            with self.assertRaisesRegex(LLMError, "source ID outside the retrieved evidence"):
                ask.answer("What is UPI?", retriever)
        self.assertEqual(complete.call_count, 2)

    @patch.dict("os.environ", {"GROQ_API_KEY": "mock-secret"})
    @patch("ai.ask.complete")
    @patch("sys.stderr")
    def test_upi_circle_corrective_retry_and_debug(self, stderr, complete):
        source_id = "b18587a767da2d5a6b4291ca"
        complete.side_effect = [
            "invalid JSON mock-secret",
            json.dumps({"claims": [{
                "claim": "UPI Circle enables delegated UPI payments.",
                "sources": [source_id],
            }]}),
        ]
        self.assertEqual(ask.main(["--debug", "What is UPI Circle?"]), 0)
        first, second = complete.call_args_list
        schema = first.kwargs["response_format"]["json_schema"]
        self.assertTrue(schema["strict"])
        sources = schema["schema"]["properties"]["claims"]["items"]["properties"]["sources"]
        self.assertEqual(sources["items"]["enum"], [source_id])
        self.assertIn("response is not valid JSON", second.args[0])
        self.assertNotIn("mock-secret", second.args[0])
        output = "".join(call.args[0] for call in stderr.write.call_args_list)
        self.assertIn(source_id, output)
        self.assertIn("response is not valid JSON", output)
        self.assertIn("[redacted]", output)
        self.assertNotIn("mock-secret", output)

    @patch("ai.ask.complete", return_value='{"claims":[]}')
    def test_model_can_abstain_without_retry(self, complete):
        with Retriever(include=ask.is_public) as retriever:
            self.assertEqual(ask.answer("What is UPI Circle?", retriever), ask.INSUFFICIENT)
        complete.assert_called_once()

    @patch("ai.ask.complete", side_effect=LLMError("private diagnostic"))
    @patch("sys.stderr")
    def test_cli_masks_api_failure(self, stderr, complete):
        self.assertEqual(ask.main(["What is UPI?"]), 1)
        output = "".join(call.args[0] for call in stderr.write.call_args_list)
        self.assertIn("GroqCloud could not complete", output)
        self.assertNotIn("private diagnostic", output)
