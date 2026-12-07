"""Offline artifact and mapping checks for Dashboard 09 v1 import."""

import unittest
from collections import Counter
from copy import deepcopy
from decimal import Decimal

import import_dashboard09_ml_v1 as layer


class Dashboard09Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.artifacts = layer.load_artifacts()
        cls.history = layer.snapshot_history()
        cls.payload, _ = layer.build_payload(cls.artifacts, cls.history)

    def test_exact_grain_and_null_intervals(self):
        self.assertEqual([len(rows) for rows in self.payload.values()], [6, 60, 504, 720])
        rows = self.payload["dpa_ml_monthly_v1"]
        self.assertEqual(Counter(row[2] for row in rows), {"ACTUAL": 360, "HOLDOUT": 72, "FUTURE": 72})
        self.assertEqual(len({row[:3] for row in rows}), len(rows))
        future = [row for row in rows if row[2] == "FUTURE"]
        self.assertEqual(max(row[1] for row in future), layer.date(2027, 3, 1))
        self.assertEqual(sum(row[8] is not None for row in future), 72)
        self.assertEqual(sum(row[10] is not None for row in future), 48)
        self.assertTrue(all((row[10] is None) == (row[11] is None) for row in future))
        self.assertTrue(all(row[15] and row[16] for row in rows if row[2] == "ACTUAL"))

    def test_reject_changed_hash(self):
        with self.assertRaisesRegex(ValueError, "Manifest hash mismatch"):
            layer.checked_hash("future_forecasts.csv", "0" * 64)

    def test_reject_changed_source_history(self):
        changed = self.history.copy()
        changed[0] = (*changed[0][:6], changed[0][6] + 1, *changed[0][7:])
        with self.assertRaisesRegex(ValueError, "training hash differs"):
            layer.build_payload(self.artifacts, changed)

    def test_reject_duplicate_forecast_and_anomaly(self):
        for index, message in ((4, "Invalid future coverage"), (6, "Anomaly actuals, dates or keys disagree")):
            with self.subTest(index=index):
                duplicate = list(self.artifacts)
                duplicate[index] = [*duplicate[index], duplicate[index][0]]
                with self.assertRaisesRegex(ValueError, message):
                    layer.build_payload(duplicate, self.history)

    def test_missing_scores_preserved_and_events_distinct(self):
        rows = self.payload["dpa_ml_anomaly_v1"]
        self.assertEqual(sum(row[5] is not None for row in rows), 222)
        self.assertEqual(sum(row[4] in ("FLAGGED", "WITHIN_THRESHOLD") for row in rows), 174)
        flags = [row[:2] for row in rows if row[4] == "FLAGGED"]
        self.assertEqual(len(flags), 10)
        self.assertEqual(len(set(flags)), 10)

    def test_unavailable_interval_cannot_contain_bounds(self):
        bad = deepcopy(self.artifacts[4][0])
        bad["interval_80_status"] = "UNSUPPORTED"
        with self.assertRaisesRegex(ValueError, "Unavailable interval"):
            layer.timeline_row(bad, "FUTURE", "future_forecasts.csv")
        self.assertIsNone(layer.decimal(""))
        self.assertEqual(layer.decimal("0"), Decimal(0))


if __name__ == "__main__":
    unittest.main()
