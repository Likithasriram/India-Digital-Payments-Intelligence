"""Check retrieval relevance and terminal output against the saved corpus."""

from contextlib import redirect_stdout
from io import StringIO
import unittest

from ai.retrieve import Retriever, main


class RetrievalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.retriever = Retriever()
        cls.addClassCleanup(cls.retriever.__exit__, None, None, None)

    def test_topic_relevance(self):
        cases = (
            ("UPI delegated payments", "IX.23", "UPI Circle"),
            ("IMPS transaction volume", "Supported KPIs", "IMPS"),
            ("NETC tag issuance", "NETC tag issuance BTD", "FY-to-date"),
            ("RBI payment infrastructure", "Payment infrastructure count", "RBI STOCK4"),
            ("forecasting methodology", "Leakage and model suitability", "expanding-window"),
        )
        for query, section, evidence in cases:
            with self.subTest(query=query):
                results = self.retriever.search(query)
                self.assertTrue(1 <= len(results) <= 3)
                self.assertEqual(results[0]["section"], section)
                self.assertIn(evidence, results[0]["text"])
                self.assertTrue(all(row["source_file"] and row["chunk_id"] for row in results))

    def test_acronym_aliases_and_normalization(self):
        for alias, acronym in (
            ("Unified Payments Interface", "UPI"),
            ("Immediate Payment Service", "IMPS"),
            ("National Electronic Toll Collection", "NETC"),
            ("FASTag", "NETC"),
            ("Reserve Bank of India", "RBI"),
        ):
            with self.subTest(alias=alias):
                self.assertEqual(
                    self.retriever.search(f' "{alias.upper()}"?! '),
                    self.retriever.search(acronym),
                )

    def test_ranking_limit_and_tie_break(self):
        results = self.retriever.search("IMPS")
        self.assertEqual(len(results), 3)
        keys = [(row["score"], row["chunk_id"]) for row in results]
        self.assertEqual(keys, sorted(keys))
        self.assertEqual(results, self.retriever.search("IMPS"))

    def test_empty_and_unsupported_queries(self):
        cases = ("", "?!", "what is the", "weather in Mumbai",
                 "UPI weather forecast", "UPI fraud in 2099",
                 "How do I make a payment with Bitcoin?")
        for query in cases:
            with self.subTest(query=query):
                self.assertEqual(self.retriever.search(query), [])

    def test_cli_citations_and_no_match_message(self):
        output = StringIO()
        with redirect_stdout(output):
            self.assertEqual(main(["UPI delegated payments"]), 0)
            self.assertEqual(main(["weather in Mumbai"]), 0)
            self.assertEqual(main([""]), 0)
        text = output.getvalue()
        self.assertIn("PDF page 7, printed page 170, IX.23", text)
        self.assertIn("BM25", text)
        self.assertIn(self.retriever.search("UPI delegated payments")[0]["chunk_id"], text)
        self.assertIn("No matching evidence", text)
        self.assertIn("Enter a question", text)
