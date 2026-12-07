"""Formula, temporal boundary, and leakage tests for the baseline forecasts."""

import importlib
import unittest
from datetime import date
from decimal import Decimal
from unittest.mock import patch


baseline = importlib.import_module("23_train_baseline_forecasts")


def sample_rows():
    return [(key, *identity, month, "TRAIN" if month in baseline.TRAIN else "HOLDOUT", Decimal(i), "NPCI", 0)
            for key, identity in baseline.SERIES.items() for i, month in enumerate(baseline.MONTHS, start=1)]


class BaselineTests(unittest.TestCase):
    def test_forecast_formulas(self):
        values = tuple(map(Decimal, range(1, 25)))
        result = baseline.baseline_values(values, 14)
        self.assertEqual(result["Naive"], (Decimal(24),) * 14)
        self.assertEqual(result["Seasonal Naive"], tuple(range(13, 25)) + (13, 14))
        self.assertEqual(result["Drift"], tuple(range(25, 39)))

    def test_temporal_boundaries(self):
        train, _ = baseline.validate_rows(sample_rows())
        predictions, backtests = baseline.forecast(train)
        self.assertEqual(len(predictions), 216)
        self.assertEqual(len(backtests), 2808)
        self.assertEqual({row.forecast_origin for row in predictions}, {date(2025, 3, 1)})
        self.assertEqual({row.target_month for row in predictions}, set(baseline.HOLDOUT))
        self.assertEqual({row.forecast_horizon for row in predictions}, set(range(1, 13)))
        origins = {row.forecast_origin for row in backtests}
        self.assertEqual(len(origins), 13)
        self.assertEqual((min(origins), max(origins)), (date(2023, 3, 1), date(2024, 3, 1)))
        for row in backtests:
            self.assertIn(row.target_month, baseline.TRAIN)
            self.assertEqual(baseline.TRAIN.index(row.target_month) - baseline.TRAIN.index(row.forecast_origin),
                             row.forecast_horizon)

    def test_rejects_missing_duplicate_and_wrong_partition(self):
        rows = sample_rows()
        first = rows[0]
        cases = (
            (rows[1:], "Missing 1 observations"),
            ([(*first[:6], None, *first[7:]), *rows[1:]], "Missing actual value"),
            (rows + [first], "Duplicate observation"),
            ([(*first[:5], "HOLDOUT", *first[6:]), *rows[1:]], "Unexpected month or partition"),
        )
        for changed, message in cases:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                baseline.validate_rows(changed)

    def test_holdout_changes_scoring_only(self):
        rows = sample_rows()
        changed = [(*row[:6], Decimal(1_000_000), *row[7:]) if row[5] == "HOLDOUT" else row for row in rows]
        train, holdout = baseline.validate_rows(rows)
        changed_train, changed_holdout = baseline.validate_rows(changed)
        predictions, backtests = baseline.forecast(train)
        self.assertEqual(baseline.forecast(changed_train), (predictions, backtests))
        self.assertNotEqual(baseline.scored_rows(predictions, holdout, "TEST"),
                            baseline.scored_rows(predictions, changed_holdout, "TEST"))

    def test_backtest_uses_only_history_at_each_origin(self):
        train, _ = baseline.validate_rows(sample_rows())
        _, regular = baseline.forecast(train)
        changed = {key: (*values[:24], *((Decimal(999),) * 24)) for key, values in train.items()}
        _, modified = baseline.forecast(changed)
        first_origin = date(2023, 3, 1)
        self.assertEqual([row for row in regular if row.forecast_origin == first_origin],
                         [row for row in modified if row.forecast_origin == first_origin])
        self.assertNotEqual(regular, modified)

    def test_scoring_with_zero_actuals(self):
        metrics = baseline.error_metrics([(Decimal(0), Decimal(0)), (Decimal(2), Decimal(0)),
                                         (Decimal(4), Decimal(2))])
        self.assertEqual(metrics["n_mape"], 1)
        self.assertEqual(metrics["mape_pct"], 100)
        self.assertEqual(metrics["wape_pct"], 200)
        self.assertEqual(metrics["mae"], Decimal(4) / 3)
        self.assertEqual(metrics["rmse"], (Decimal(8) / 3).sqrt())
        self.assertAlmostEqual(float(metrics["smape_pct"]), 800 / 9)
        zero = baseline.error_metrics([(Decimal(0), Decimal(0))])
        self.assertIsNone(zero["mape_pct"])
        self.assertIsNone(zero["wape_pct"])
        self.assertEqual(zero["smape_pct"], 0)

    def test_mysql_password_prompt_and_read_only_access(self):
        with patch("getpass.getpass", return_value="fixture") as password, \
                patch("mysql.connector.connect") as connect:
            connection = connect.return_value.__enter__.return_value
            cursor = connection.cursor.return_value.__enter__.return_value
            cursor.fetchall.return_value = sample_rows()
            self.assertEqual(baseline.read_view(True), cursor.fetchall.return_value)
            password.assert_called_once()
            self.assertEqual(connect.call_args.kwargs["password"], "fixture")
            connection.start_transaction.assert_called_once_with(readonly=True)
            cursor.execute.assert_called_once()
            self.assertTrue(cursor.execute.call_args.args[0].strip().startswith("SELECT"))


if __name__ == "__main__":
    unittest.main()
