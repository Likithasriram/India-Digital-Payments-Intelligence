"""Regression tests for the statistical forecasting pipeline."""

import importlib
import math
import unittest
from decimal import Decimal as D
from unittest.mock import Mock, patch


stat = importlib.import_module("24_train_statistical_forecasts")
KEY = next(iter(stat.BASELINE.SERIES))


def fake_forecast(history, horizon, candidate, with_intervals=False):
    return stat.Fit("OK", True, points=(history[-1],) * horizon)


class StatisticalTests(unittest.TestCase):
    def setUp(self):
        self.history = tuple(map(D, range(1, 49)))

    def test_temporal_coverage_matches_baseline(self):
        training = {key: self.history for key in stat.BASELINE.SERIES}
        with patch.object(stat, "fit_forecast", side_effect=fake_forecast):
            holdout, backtest, diagnostics = stat.forecast(training, "TEST")
        expected_holdout, expected_backtest = stat.BASELINE.forecast(training)
        def coverage(rows):
            return {(row["series_key"], row["forecast_origin"], row["target_month"], row["forecast_horizon"])
                    for row in rows}
        for actual, expected in ((holdout, expected_holdout), (backtest, expected_backtest)):
            self.assertEqual(coverage(actual), {(row.series_key, row.forecast_origin, row.target_month,
                                                 row.forecast_horizon) for row in expected})
            self.assertEqual(len(actual), len(coverage(actual)) * len(stat.GRID))
        per_origin = sum(len(candidates) + 1 for candidates in stat.GRID.values())
        self.assertEqual(len(diagnostics), 6 * 14 * per_origin)

    def test_training_only_tuning_and_holdout_isolation(self):
        with patch.object(stat, "fit_forecast", side_effect=fake_forecast) as fit:
            holdout, backtest, diagnostics = stat.forecast({KEY: self.history}, "TEST")
        per_origin = sum(len(candidates) + 1 for candidates in stat.GRID.values())
        for call in fit.call_args_list[:per_origin]:
            history, horizon, _ = call.args
            self.assertEqual(history, self.history[:18 if horizon == 6 else 24])
        self.assertEqual(holdout[0]["forecast_value"], self.history[-1])
        changed = self.history[:24] + (D(999),) * 24
        with patch.object(stat, "fit_forecast", side_effect=fake_forecast):
            _, revised, _ = stat.forecast({KEY: changed}, "TEST")
        self.assertEqual(backtest[:24], revised[:24])
        self.assertNotEqual(backtest[24:], revised[24:])
        self.assertTrue(all(row["validation_end"] <= stat.TRAIN[-1] for row in diagnostics))
        for actual in (D(0), D(2000)):
            scored = stat.attach_actuals(holdout, {(KEY, month): actual for month in stat.HOLDOUT})
            self.assertEqual([row["forecast_value"] for row in scored], [row["forecast_value"] for row in holdout])

    def test_metrics_and_bias_with_zero_actuals(self):
        with patch.object(stat, "fit_forecast", side_effect=fake_forecast):
            rows, _ = stat.run_origin(KEY, self.history, stat.TRAIN, stat.HOLDOUT[:2], "HOLDOUT", "TEST")
        scores = stat.metrics_for(stat.attach_actuals(rows, {(KEY, stat.HOLDOUT[0]): D(0),
                                                            (KEY, stat.HOLDOUT[1]): D(72)}))[0]
        self.assertEqual(scores["mae"], 36)
        self.assertEqual(scores["rmse"], D(1440).sqrt())
        self.assertEqual(scores["mape_pct"], D(100) / 3)
        self.assertEqual(scores["smape_pct"], 120)
        self.assertEqual(scores["wape_pct"], 100)
        self.assertEqual(scores["forecast_bias"], 12)

    def test_interval_validity(self):
        forecast = Mock()
        forecast.conf_int.side_effect = [[[8, 12], [8, 12], [10, 10]], [[7, 13], [9, 11], [9, 11]]]
        intervals = stat.intervals_for(forecast, [20, 20, 20], 2)
        self.assertEqual(intervals, ((D(16), D(24), D(14), D(26)), None, None))
        candidate = stat.GRID["ARIMA"][1]
        series = [D(str(100 + 2 * i + 4 * math.sin(i * 0.7))) for i in range(48)]
        fitted = stat.fit_forecast(series, 12, candidate, with_intervals=True)
        self.assertEqual(fitted.status, "OK", fitted.message)
        self.assertTrue(fitted.converged)
        self.assertEqual(len(fitted.points), 12)
        for point, (lo80, hi80, lo95, hi95) in zip(fitted.points, fitted.intervals):
            self.assertTrue(lo95 <= lo80 < point < hi80 <= hi95)

    def test_failed_models_keep_all_horizons_and_suppress_partial_metrics(self):
        with patch.object(stat, "fit_forecast", return_value=stat.Fit("NONCONVERGED", False)):
            rows, diagnostics = stat.run_origin(KEY, self.history, stat.TRAIN, stat.HOLDOUT, "HOLDOUT", "TEST")
        self.assertEqual(len(rows), 24)
        self.assertTrue(all(row["fit_status"] == "NO_ELIGIBLE_MODEL" for row in rows))
        self.assertEqual(sum(row["status"] == "NONCONVERGED" for row in diagnostics),
                         sum(map(len, stat.GRID.values())))
        scored = stat.attach_actuals(rows, {(KEY, month): D(50) for month in stat.HOLDOUT})
        scored[0]["forecast_value"] = D(50)
        metrics = stat.metrics_for(scored)[0]
        self.assertEqual(metrics["status"], "INCOMPLETE")
        self.assertEqual(metrics["failed_forecasts"], 11)
        self.assertIsNone(metrics["wape_pct"])
        self.assertIsNone(metrics["forecast_bias"])

    def test_refit_failure_uses_next_ranked_candidate(self):
        best = stat.GRID["ARIMA"][0]

        def fit(history, horizon, candidate, with_intervals=False):
            if horizon == 12 and candidate == best:
                return stat.Fit("NONCONVERGED", False)
            return fake_forecast(history, horizon, candidate, with_intervals)

        with patch.object(stat, "fit_forecast", side_effect=fit):
            rows, diagnostics = stat.run_origin(KEY, self.history, stat.TRAIN, stat.HOLDOUT, "HOLDOUT", "TEST")
        refits = [row for row in diagnostics if row["model"] == "ARIMA" and row["phase"] == "REFIT"]
        self.assertEqual([(row["status"], row["selected"]) for row in refits],
                         [("NONCONVERGED", False), ("OK", True)])
        self.assertEqual(rows[0]["order"], stat.GRID["ARIMA"][1][0])

    def test_invalid_forecast_and_insufficient_history(self):
        candidate = stat.GRID["SARIMA"][0]
        self.assertEqual(stat.fit_forecast(self.history[:10], 12, candidate).status, "INSUFFICIENT_HISTORY")
        with patch.object(stat, "SARIMAX") as constructor:
            fitted = constructor.return_value.fit.return_value
            fitted.mle_retvals = {"converged": True}
            fitted.params = [1]
            fitted.llf = 1
            fitted.get_forecast.return_value.predicted_mean = [float("nan")] * 12
            self.assertEqual(stat.fit_forecast(self.history, 12, candidate).status, "INVALID_FORECAST")


if __name__ == "__main__":
    unittest.main()
