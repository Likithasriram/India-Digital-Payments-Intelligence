"""Validate the saved corpus against the project and the local PDFs."""

from collections import Counter
import json
from pathlib import Path
import re
import unittest

from ai.prepare import DOCS, MAX_CHARS, REPORTS, ROOT, TITLE, build


class KnowledgeBaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = ROOT / "outputs/ai/knowledge_base.jsonl"
        cls.rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]

    def test_export_matches_rebuild_and_has_unique_ids(self):
        self.assertEqual(self.rows, build())
        self.assertEqual(len(self.rows), len({row["chunk_id"] for row in self.rows}))
        self.assertEqual(
            set(DOCS) | {f"RBI_Annual_Reports/{report[0]}" for report in REPORTS},
            {row["source_path"] for row in self.rows},
        )
        for row in self.rows:
            self.assertEqual(row["source_file"], Path(row["source_path"]).name)
            self.assertTrue(row["section"].strip())
            self.assertTrue(0 < len(row["text"].strip()) <= MAX_CHARS)

    def test_pdf_provenance_and_narrative_only(self):
        pdf_rows = [row for row in self.rows if "page" in row]
        self.assertEqual(Counter(row["reporting_year"] for row in pdf_rows),
                         {"2024-25": 14, "2025-26": 18})
        reports = {report[1]: report for report in REPORTS}
        for row in pdf_rows:
            filename, _, first, total, _, _ = reports[row["reporting_year"]]
            self.assertEqual(row["source_file"], filename)
            self.assertEqual(row["title"], TITLE)
            self.assertTrue(1 <= row["page"] <= total)
            self.assertEqual(row["printed_page"], first + row["page"] - 1)
            self.assertTrue(row["text"].startswith(row["section"] + " "))
            self.assertIsNone(re.search(r"Table\s+IX\.|Chart\s+IX\.|Source:\s*RBI", row["text"], re.I))
        accessibility = next(row for row in pdf_rows
                             if row["reporting_year"] == "2024-25" and row["section"] == "IX.22")
        self.assertIn("Based on the review", accessibility["text"])


if __name__ == "__main__":
    unittest.main()
