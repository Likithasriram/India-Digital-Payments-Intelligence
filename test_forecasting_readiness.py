"""Regression tests for forecast source-lineage comparison."""

import csv
import io
import runpy
import unittest
from pathlib import Path
from unittest.mock import patch


AUDIT = runpy.run_path(str(Path(__file__).with_name("22_audit_forecasting_readiness.py")))


class SourceLineageTests(unittest.TestCase):
    def read_lineage(self, raw_value, normalized_value="18301.51"):
        row = {
            "product": "UPI", "period": "2025-03-01", "is_current_month_in_progress": "FALSE",
            "banks_label": "No. of Banks live on UPI", "volume_raw": raw_value,
            "volume_mn": normalized_value, "value_raw": "337.21", "value_cr": "337.21",
            "source_file": "upi.xlsx", "source_sheet": "Product Statistics", "source_row": "2",
            "month_label_raw": "March-2025",
        }
        handle = io.StringIO(newline="")
        writer = csv.DictWriter(handle, fieldnames=list(row))
        writer.writeheader()
        writer.writerow(row)
        handle.seek(0)
        with patch.dict(AUDIT["cleaned_rows"].__globals__, {"DATASETS": {"UPI": Path("upi.csv")}}), \
                patch.object(Path, "open", return_value=handle):
            _, lineage = AUDIT["cleaned_rows"]()
        return lineage[0]

    def test_trailing_whitespace_and_tabs_match_trimmed_lineage(self):
        database_row = self.read_lineage("18,301.51")
        self.assertEqual(database_row[-3], "18,301.51")
        for suffix in (" ", "\t", "\xa0", " \t\xa0"):
            with self.subTest(suffix=suffix):
                row = self.read_lineage("18,301.51" + suffix)
                self.assertEqual(AUDIT["compare"]("lineage", [row], [database_row], [])[-1], "PASS")

    def test_empty_and_whitespace_only_values_remain_missing(self):
        for raw in ("", " \t\xa0"):
            with self.subTest(raw=raw):
                row = self.read_lineage(raw, normalized_value="")
                self.assertIsNone(row[3])
                self.assertEqual(row[-3:-1], (None, "MISSING"))

    def test_genuine_raw_value_mismatch_fails_numeric_validation(self):
        with self.assertRaisesRegex(ValueError, "raw units or value disagree"):
            self.read_lineage("18,301.52\t")

    def test_genuine_lineage_mismatch_fails_exact_comparison(self):
        row = self.read_lineage("18,301.51\t")
        # A changed raw representation still fails even when its numeric value agrees.
        database_row = (*row[:-3], "18301.51", *row[-2:])
        result = AUDIT["compare"]("lineage", [row], [database_row], [])
        self.assertEqual(result[3:], (1, 1, "FAIL"))


if __name__ == "__main__":
    unittest.main()
