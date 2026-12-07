"""Leakage, calibration, and reproducibility regressions for anomaly detection."""

import importlib
import unittest
from datetime import date
from decimal import Decimal as D


anomaly = importlib.import_module("27_detect_payment_anomalies")
KEY = next(iter(anomaly.BASE.SERIES))


def actuals():
    return {(key, month): D(1000 + 10 * i + (i % 12) ** 2 + (i % 7) * 3)
            for key in anomaly.BASE.SERIES for i, month in enumerate(anomaly.MONTHS)}


def predictions(values):
    train, holdout = {}, {}
    for key in anomaly.BASE.SERIES:
        for i, month in enumerate(anomaly.BASE.TRAIN[24:37]):
            train[key, month] = (anomaly.month_before(month), values[key, month] + D(i * 3 - 10))
        month = anomaly.BASE.HOLDOUT[0]
        holdout[key, month] = (anomaly.month_before(month), values[key, month] * D("0.95"))
    return train, holdout


class PaymentAnomalyTests(unittest.TestCase):
    def test_calibration_floor_quantile_and_sample_requirement(self):
        self.assertIsNone(anomaly.calibrated_threshold([D(1)] * 7))
        self.assertEqual(anomaly.calibrated_threshold([D(1)] * 8), D("3.5"))
        self.assertEqual(anomaly.calibrated_threshold(list(map(D, range(1, 21)))), D(19))

    def test_rolling_scores_use_only_past_and_freeze_holdout_threshold(self):
        a = actuals()
        original, calibration = anomaly.rolling_scores(KEY, a, "TEST")
        a[KEY, anomaly.MONTHS[40]] *= 20
        changed, _ = anomaly.rolling_scores(KEY, a, "TEST")
        self.assertEqual(original[:40], changed[:40])
        self.assertEqual(original[40]["threshold"], changed[40]["threshold"])
        self.assertEqual(original[40]["reference_median_log_pct"], changed[40]["reference_median_log_pct"])
        self.assertEqual(changed[40]["status"], "FLAGGED")
        self.assertEqual(changed[40]["direction"], "HIGH")
        b = actuals()
        b[KEY, anomaly.BASE.HOLDOUT[0]] *= 50
        revised, revised_calibration = anomaly.rolling_scores(KEY, b, "TEST")
        self.assertEqual(calibration, revised_calibration)
        self.assertEqual({row["threshold"] for row in revised[48:]}, {calibration["threshold"]})

    def test_only_previous_month_origin_and_horizon_one_are_accepted(self):
        selected = {KEY: "Naive"}
        root = {"series_key": KEY, "model": "Naive", "forecast_origin": "2025-03-01", "forecast_horizon": "1",
                "target_month": "2025-04-01", "forecast_value": "99.5"}
        farther = {**root, "target_month": "2025-05-01", "forecast_horizon": "2"}
        result = anomaly.one_step_inputs([root, farther], selected, anomaly.BASE.HOLDOUT)
        self.assertEqual(result, {(KEY, date(2025, 4, 1)): (date(2025, 3, 1), D("99.5"))})
        with self.assertRaisesRegex(ValueError, "Invalid or duplicate one-step"):
            anomaly.one_step_inputs([root, {**farther, "forecast_horizon": "1"}], selected, anomaly.BASE.HOLDOUT)
        with self.assertRaisesRegex(ValueError, "Invalid or duplicate one-step"):
            anomaly.one_step_inputs([root, root], selected, anomaly.BASE.HOLDOUT)

    def test_residual_calibration_excludes_holdout_and_training_flags(self):
        values = actuals()
        train, holdout = predictions(values)
        first, calibration = anomaly.forecast_error_scores(KEY, "Naive", values, train, holdout, "TEST")
        values[KEY, anomaly.BASE.HOLDOUT[0]] *= 100
        second, revised = anomaly.forecast_error_scores(KEY, "Naive", values, train, holdout, "TEST")
        self.assertEqual(calibration, revised)
        self.assertEqual(calibration["training_errors"], 13)
        self.assertEqual(first[:48], second[:48])
        self.assertTrue(all(row["anomaly_score"] is None for row in second[:48]))
        self.assertEqual(second[48]["status"], "FLAGGED")
        self.assertEqual(second[48]["severity"], "SEVERE")
        self.assertTrue(all(row["status"] == "NO_ONE_STEP_FORECAST" and row["anomaly_score"] is None
                            for row in second[49:]))

    def test_zero_mad_missing_actual_and_zero_log_reference(self):
        values = {(KEY, month): D(100) for month in anomaly.MONTHS}
        scores, _ = anomaly.rolling_scores(KEY, values, "TEST")
        self.assertEqual(scores[24]["status"], "ZERO_MAD")
        self.assertIsNone(scores[24]["anomaly_score"])
        values[KEY, anomaly.MONTHS[24]] = None
        values[KEY, anomaly.MONTHS[25]] = D(0)
        scores, _ = anomaly.rolling_scores(KEY, values, "TEST")
        self.assertEqual([scores[i]["status"] for i in (24, 25, 36)],
                         ["MISSING_ACTUAL", "NONPOSITIVE_LOG_INPUT", "MISSING_SEASONAL_REFERENCE"])
        self.assertTrue(all(scores[i]["anomaly_score"] is None for i in (24, 25, 36)))

    def test_reproducible_output_and_observed_date_coverage(self):
        values = actuals()
        selected = dict.fromkeys(anomaly.BASE.SERIES, "Naive")
        train, holdout = predictions(values)
        first = anomaly.detect(values, selected, train, holdout, "TEST")
        second = anomaly.detect(dict(reversed(tuple(values.items()))), selected, train, holdout, "TEST")
        self.assertEqual(first, second)
        rows = first[0]
        self.assertEqual(len(rows), 720)
        self.assertEqual({row["target_month"] for row in rows}, set(anomaly.MONTHS))


if __name__ == "__main__":
    unittest.main()
