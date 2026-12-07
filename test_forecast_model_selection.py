"""Regression tests for freezing forecasts and screening fitted residuals."""

import importlib
import unittest
from decimal import Decimal as D
from unittest.mock import patch

import numpy as np


finalize = importlib.import_module("25_finalize_forecast_models")
KEY = next(iter(finalize.BASE.SERIES))


class ForecastSelectionTests(unittest.TestCase):
    def test_selection_uses_only_eligible_backtest_wape(self):
        scores = {(key, model): {"complete": True, "wape_pct": D(index + 2)}
                  for key in finalize.BASE.SERIES for index, model in enumerate(finalize.MODELS)}
        scores[KEY, "ARIMA"]["wape_pct"] = D(1)
        scores[KEY, "SARIMA"] = {"complete": False, "wape_pct": D("0.5")}
        selections = finalize.select_models(scores)
        self.assertEqual(selections[KEY], ("ARIMA", "Naive", D(50)))
        scores[KEY, "ARIMA"]["wape_pct"] = D(2)
        self.assertEqual(finalize.select_models(scores)[KEY], ("Naive", "Naive", D(0)))

    def test_frozen_statistical_specification_must_be_constant(self):
        records = [(None, None, None, {"order": "(0, 1, 1)", "seasonal_order": "(0, 0, 0, 0)", "trend": "c"})]
        self.assertEqual(finalize.fixed_parameters("ARIMA", records)["order"], [0, 1, 1])
        changed = {**records[0][3], "order": "(1, 1, 0)"}
        with self.assertRaisesRegex(ValueError, "Inconsistent fixed-origin parameters"):
            finalize.fixed_parameters("ARIMA", records + [(None, None, None, changed)])

    def test_temporal_windows_match_required_calendar(self):
        backtest, holdout = (finalize.windows(scope) for scope in ("BACKTEST", "HOLDOUT"))
        self.assertEqual((len(backtest), len(holdout)), (156, 12))
        self.assertTrue(all(origin < target <= finalize.BASE.TRAIN[-1] for origin, target, _ in backtest))
        self.assertTrue(all(origin == finalize.BASE.TRAIN[-1] < target for origin, target, _ in holdout))

    def test_baseline_fitted_errors_and_ljung_box_eligibility(self):
        history = tuple(map(D, range(1, 49)))
        values, burn, scale, df, _, _ = finalize.residuals("Seasonal Naive", {"seasonal_period": 12}, history)
        self.assertEqual((len(values), burn, scale, df), (36, 12, "original_units", 0))
        summary = finalize.residual_summary(values, df)
        self.assertEqual(summary["mean_residual"], 12)
        self.assertEqual(summary["ljung_box_status"], "NOT_APPLICABLE")
        values = np.asarray([(-1.) ** i for i in range(36)])
        self.assertEqual(finalize.residual_summary(values[:29], 0)["ljung_box_status"], "NOT_APPLICABLE")
        self.assertEqual(finalize.residual_summary(values, 6)["ljung_box_status"], "NOT_APPLICABLE")
        screened = finalize.residual_summary(values, 1)
        self.assertEqual(screened["ljung_box_lag"], 6)
        self.assertLess(screened["ljung_box_p_value"], 0.05)

    def test_failed_diagnostic_refit_preserves_selected_model(self):
        with patch.object(finalize, "residuals", side_effect=ValueError("optimizer failed")):
            diagnostic, coefficients = finalize.diagnostics_for(KEY, "ARIMA", {}, (), "TEST")
        self.assertEqual(diagnostic["model"], "ARIMA")
        self.assertEqual(diagnostic["status"], "FAILED")
        self.assertEqual(diagnostic["ljung_box_status"], "UNVERIFIED")
        self.assertEqual(coefficients, {})

    def test_training_reference_and_score_mismatches_fail(self):
        month = finalize.BASE.TRAIN[0]
        with self.assertRaisesRegex(ValueError, "reference disagrees"):
            finalize.validate_training_reference({KEY: (D(10),)}, {}, {(KEY, month): D(11)})
        with self.assertRaisesRegex(ValueError, "Metric disagreement"):
            finalize.assert_metric("2", D(1), "fixture")


if __name__ == "__main__":
    unittest.main()
