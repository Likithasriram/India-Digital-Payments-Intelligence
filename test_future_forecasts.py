"""Regression tests for frozen-model future forecasts."""

import copy
import importlib
import json
import unittest
from datetime import date
from decimal import Decimal as D
from unittest.mock import patch


future = importlib.import_module("26_generate_future_forecasts")


class FutureForecastTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry, cls.selections, cls.backtesting, _, _ = future.load_inputs()
        train, holdout = future.BASE.validate_rows(future.BASE.snapshot_rows())
        cls.histories = {key: values + tuple(holdout[key, month] for month in future.BASE.HOLDOUT)
                         for key, values in train.items()}
        cls.holdout_rows = [future.FINAL.read_csv(future.ML / f"{family}_predictions.csv")
                            for family in ("baseline", "statistical")]

    def test_all_series_use_sixty_values_and_cover_twelve_future_months(self):
        def fit(history, horizon, candidate, with_intervals=False):
            self.assertEqual(len(history), 60)
            self.assertEqual(horizon, 12)
            self.assertTrue(with_intervals)
            return future.STAT.Fit("OK", True, points=(history[-1],) * horizon)

        with patch.object(future.STAT, "fit_forecast", side_effect=fit) as fitter:
            rows, diagnostics = future.produce(self.selections, self.histories, self.backtesting, "TEST")
        self.assertEqual((len(rows), len(diagnostics), fitter.call_count), (72, 6, 4))
        self.assertEqual({row["forecast_origin"] for row in rows}, {date(2026, 3, 1)})
        self.assertEqual(future.TARGETS[0], date(2026, 4, 1))
        self.assertEqual(future.TARGETS[-1], date(2027, 3, 1))
        self.assertTrue(set(future.TARGETS).isdisjoint(future.BASE.MONTHS))
        for frozen in self.selections:
            series = [row for row in rows if row["series_key"] == frozen["series_key"]]
            self.assertEqual([(row["target_month"], row["forecast_horizon"]) for row in series],
                             list(zip(future.TARGETS, range(1, 13))))
            self.assertTrue(all(row["model"] == frozen["model"] and json.loads(row["parameters"]) == frozen["parameters"]
                                for row in series))

    def test_empirical_intervals_use_finite_sample_rank(self):
        errors = list(map(D, range(1, 14)))
        self.assertEqual(future.empirical_interval(D(20), errors[::-1], 80), (D(8), D(32)))
        self.assertIsNone(future.empirical_interval(D(20), errors, 95))
        self.assertIsNone(future.empirical_interval(D(20), [], 80))

    def test_registry_family_and_parameters_cannot_drift(self):
        registry = copy.deepcopy(self.registry)
        statistical = next(model for model in registry["models"] if model["model"] == "SARIMA")
        statistical["parameters"]["maxiter"] += 1
        with self.assertRaisesRegex(ValueError, "Frozen parameters disagree"):
            future.verify_registry(registry, *self.holdout_rows)
        statistical["model"] = "ARIMA"
        with self.assertRaisesRegex(ValueError, "Inconsistent frozen model selection"):
            future.verify_registry(registry, *self.holdout_rows)

    def test_refit_rejects_missing_or_changed_frozen_training_values(self):
        model = self.selections[0]
        history = self.histories[model["series_key"]]
        with self.assertRaisesRegex(ValueError, "expected all 60"):
            future.fit_selection(model, history[:-1], self.backtesting)
        with self.assertRaisesRegex(ValueError, "frozen training hash"):
            future.fit_selection(model, (history[0] + 1, *history[1:]), self.backtesting)
        self.assertEqual(future.history_hash((D("1.0000"), D("2.0"))), future.history_hash((D(1), D(2))))

    def test_invalid_negative_and_failed_forecasts_remain_blank_without_substitution(self):
        models = [row for row in self.selections if row["model"] in future.STAT.GRID][:2]
        bad = future.STAT.Fit("OK", True, points=(D(-1), D("NaN"), *((D(3),) * 10)))
        failed = future.STAT.Fit("NONCONVERGED", False, "solver did not converge")
        with patch.object(future.STAT, "fit_forecast", side_effect=[bad, failed]) as fitter, \
                patch.object(future, "retry_frozen_fit", return_value=failed):
            rows, diagnostics = future.produce(models, self.histories, self.backtesting, "TEST")
        self.assertEqual(fitter.call_count, 2)
        self.assertEqual([row["forecast_status"] for row in rows[:2]], ["NEGATIVE_FORECAST", "INVALID_FORECAST"])
        self.assertTrue(all(row["forecast_value"] is None for row in rows[:2] + rows[12:]))
        self.assertEqual([r["valid_points"] for r in diagnostics], [10, 0])
        self.assertEqual({row["model"] for row in rows[12:]}, {models[1]["model"]})

    def test_optimizer_retry_preserves_exact_frozen_specification(self):
        model = self.selections[0]
        history = self.histories[model["series_key"]]
        failed = future.STAT.Fit("NONCONVERGED", False)
        passed = future.STAT.Fit("OK", True, points=(D(1),) * 12)
        with patch.object(future.STAT, "fit_forecast", return_value=failed), \
                patch.object(future, "retry_frozen_fit", return_value=passed) as retry:
            rows, diag = future.produce([model], self.histories, self.backtesting, "TEST")
        retry.assert_called_once_with(history, model["parameters"])
        self.assertEqual(diag[0]["fit_optimizer"], "powell")
        self.assertEqual([attempt["status"] for attempt in json.loads(diag[0]["optimizer_attempts"])],
                         ["NONCONVERGED", "OK"])
        self.assertTrue(all(r["model"] == model["model"] and r["forecast_value"] == 1 for r in rows))

    def test_same_inputs_produce_same_baseline_and_interval_rows(self):
        baseline = [model for model in self.selections if model["model"] in future.BASE.MODELS]
        first = future.produce(baseline, self.histories, self.backtesting, "TEST")
        second = future.produce(baseline, self.histories, list(reversed(self.backtesting)), "TEST")
        self.assertEqual(first, second)
        for row in first[0]:
            self.assertEqual(row["calibration_errors_at_horizon"], 13)
            self.assertEqual(row["interval_80_status"], "AVAILABLE")
            self.assertLessEqual(row["lower_80"], row["forecast_value"])
            self.assertGreaterEqual(row["upper_80"], row["forecast_value"])
            self.assertIsNone(row["lower_95"])
            self.assertIsNone(row["upper_95"])


if __name__ == "__main__":
    unittest.main()
