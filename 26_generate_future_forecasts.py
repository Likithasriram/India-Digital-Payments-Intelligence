"""Refit the frozen NPCI specifications through March 2026 and forecast 12 months."""

import argparse
import hashlib
import importlib
import json
import math
import warnings
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation

import mysql.connector
import numpy as np


FINAL = importlib.import_module("25_finalize_forecast_models")
BASE, STAT = FINAL.BASE, FINAL.STAT
ML, AUDIT = FINAL.ML, FINAL.AUDIT
ORIGIN = BASE.MONTHS[-1]
TARGETS = tuple(date(2026 + (month - 1) // 12, (month - 1) % 12 + 1, 1) for month in range(4, 16))
LEVELS = (80, 95)


def history_hash(values):
    canonical = "\n".join(format(value.normalize(), "f") for value in values)
    return hashlib.sha256(canonical.encode("ascii")).hexdigest()


def verify_registry(registry, baseline_holdout, statistical_holdout):
    if (registry.get("schema_version") != 1 or registry.get("input_source") != "LIVE_MYSQL"
            or registry.get("reconciled_combinations") != 30
            or registry.get("training_months") != list(map(str, (BASE.TRAIN[0], BASE.TRAIN[-1])))
            or registry.get("holdout_months") != list(map(str, (BASE.HOLDOUT[0], ORIGIN)))):
        raise ValueError("Unexpected registry version, provenance, or evaluation dates")
    models = registry["models"]
    if Counter(row["series_key"] for row in models) != Counter(BASE.SERIES.keys()):
        raise ValueError("Registry must contain exactly one selection per series")
    backtest = {(row["series_key"], row["model"]):
                {"complete": row["complete"], "wape_pct": Decimal(row["wape_pct"]) if row["wape_pct"] is not None else None}
                for row in registry["reconciled_metrics"] if row["evaluation"] == "BACKTEST"}
    if backtest.keys() != {(key, model) for key in BASE.SERIES for model in FINAL.MODELS}:
        raise ValueError("Registry is missing reconciled training model combinations")
    # Consistency assertion only. Forecasting always uses the stored selections.
    expected = FINAL.select_models(backtest)
    by_model = defaultdict(list)
    for row in baseline_holdout + statistical_holdout:
        by_model[row["series_key"], row["model"]].append(row)
    for selection in models:
        key, model = selection["series_key"], selection["model"]
        if (model != expected[key][0] or selection.get("criterion") != "TRAINING_BACKTEST_WAPE"
                or selection.get("input_source") != "LIVE_MYSQL"
                or selection.get("forecast_origin") != str(BASE.TRAIN[-1])
                or tuple(selection[k] for k in ("channel_key", "metric_key", "unit")) != BASE.SERIES[key]):
            raise ValueError(f"Inconsistent frozen model selection for {key}")
        rows = by_model[key, model]
        coverage = {(date.fromisoformat(row["forecast_origin"]), date.fromisoformat(row["target_month"]),
                     int(row["forecast_horizon"])) for row in rows}
        if len(rows) != BASE.HORIZON or coverage != FINAL.windows("HOLDOUT"):
            raise ValueError(f"Missing historical fixed-origin forecast coverage for {key}/{model}")
        params = FINAL.fixed_parameters(model, [(None, None, None, row) for row in rows])
        if selection["parameters"] != params:
            raise ValueError(f"Frozen parameters disagree with saved live output for {key}/{model}")
    return sorted(models, key=lambda row: row["series_key"])


def calibration_errors(rows, key, model):
    errors = defaultdict(list)
    coverage = []
    for row in rows:
        if (row["series_key"], row["model"]) != (key, model):
            continue
        horizon = int(row["forecast_horizon"])
        coverage.append((date.fromisoformat(row["forecast_origin"]), date.fromisoformat(row["target_month"]), horizon))
        errors[horizon].append(abs(FINAL.number(row["actual_value"]) - FINAL.number(row["forecast_value"])))
    if len(coverage) != len(FINAL.windows("BACKTEST")) or set(coverage) != FINAL.windows("BACKTEST"):
        raise ValueError(f"Incomplete horizon-specific baseline calibration for {key}/{model}")
    return errors


def empirical_interval(point, errors, level):
    """Use the finite-sample absolute-error rank when that rank is observable."""
    rank = ((len(errors) + 1) * level + 99) // 100
    if rank > len(errors):
        return None
    radius = sorted(errors)[rank - 1]
    return (point - radius, point + radius) if radius > 0 else None


def warnings_for(selection):
    result = []
    if selection["residual_diagnostics"]["ljung_box_status"] == "AUTOCORRELATION_FLAG":
        result.append("HISTORICAL_RESIDUAL_AUTOCORRELATION")
    if selection["series_key"] == "NPCI:IMPS:TRANSACTION_VOLUME":
        result.append("IMPS_VOLUME_HOLDOUT_INSTABILITY")
    if selection["series_key"] == "NPCI:UPI:TRANSACTION_VALUE":
        result.append("UPI_VALUE_HISTORICAL_INTERVAL_UNDERCOVERAGE")
    if selection["model"] == "SARIMA":
        result.append("SARIMA_CONVERGENCE_SENSITIVITY")
    if selection["model"] in BASE.MODELS:
        result.append("LIMITED_DEPENDENT_BACKTEST_CALIBRATION")
    return result


def retry_frozen_fit(history, params):
    """Try a different optimizer on the identical frozen likelihood specification."""
    converged = None
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        try:
            values = np.asarray(history, dtype=float)
            scale = float(np.median(np.abs(values))) or 1.0
            model = STAT.SARIMAX(values / scale, order=tuple(params["order"]),
                                 seasonal_order=tuple(params["seasonal_order"]), trend=params["trend"],
                                 enforce_stationarity=params["enforce_stationarity"],
                                 enforce_invertibility=params["enforce_invertibility"])
            fit = model.fit(method="powell", disp=False, maxiter=params["maxiter"], cov_type=params["cov_type"])
            converged = bool(fit.mle_retvals.get("converged"))
            if not converged:
                return STAT.Fit("NONCONVERGED", False, f"Optimizer did not converge: {fit.mle_retvals}")
            if not np.all(np.isfinite(fit.params)) or not math.isfinite(fit.llf):
                return STAT.Fit("NUMERICAL_FAILURE", True, "Nonfinite parameters or likelihood")
            result = fit.get_forecast(steps=BASE.HORIZON)
            points = np.asarray(result.predicted_mean, dtype=float) * scale
            if points.shape != (BASE.HORIZON,) or not np.all(np.isfinite(points)):
                return STAT.Fit("INVALID_FORECAST", True, "Forecast has wrong shape or nonfinite values")
            intervals = STAT.intervals_for(result, points, scale)
            message = " | ".join(dict.fromkeys(str(item.message).replace("\n", " ") for item in captured))
            return STAT.Fit("OK", True, message, tuple(Decimal(str(v)) for v in points), intervals)
        except STAT.FIT_ERRORS as error:
            return STAT.Fit("NUMERICAL_FAILURE", converged, f"{type(error).__name__}: {error}")


def fit_selection(selection, history, backtesting):
    key, model = selection["series_key"], selection["model"]
    if len(history) != len(BASE.MONTHS) or len(history) != 60:
        raise ValueError(f"{key}: expected all 60 completed observations")
    if history_hash(history[:len(BASE.TRAIN)]) != selection["training_sha256"]:
        raise ValueError(f"{key}: first 48 observations disagree with the frozen training hash")
    if model in BASE.MODELS:
        errors = calibration_errors(backtesting, key, model)
        points = BASE.baseline_values(history, BASE.HORIZON)[model]
        return STAT.Fit("OK", points=points), errors, "EMPIRICAL_BACKTEST_ABSOLUTE_ERROR", []
    params = selection["parameters"]
    # verify_registry compares the entire frozen configuration to this shared fitter's contract.
    candidate = tuple(params["order"]), tuple(params["seasonal_order"])
    fitted = STAT.fit_forecast(history, BASE.HORIZON, candidate, with_intervals=True)
    attempts = [{"optimizer": "lbfgs", "status": fitted.status, "message": fitted.message}]
    if fitted.status in ("NONCONVERGED", "NUMERICAL_FAILURE"):
        fitted = retry_frozen_fit(history, params)
        attempts.append({"optimizer": "powell", "status": fitted.status, "message": fitted.message})
    return fitted, {}, "CONDITIONAL_GAUSSIAN", attempts


def produce(selections, histories, backtesting, source):
    forecasts, diagnostics = [], []
    for selection in selections:
        key, model = selection["series_key"], selection["model"]
        history = histories[key]
        fitted, errors, method, attempts = fit_selection(selection, history, backtesting)
        if fitted.status == "OK" and len(fitted.points) != len(TARGETS):
            fitted = STAT.Fit("INVALID_FORECAST", fitted.converged, "Unexpected point forecast count")
        warning_codes = warnings_for(selection)
        if len(attempts) > 1:
            warning_codes.append("SAME_SPECIFICATION_OPTIMIZER_RETRY")
        common = {"series_key": key, "channel_key": selection["channel_key"], "metric_key": selection["metric_key"],
                  "unit": selection["unit"], "model": model,
                  "parameters": json.dumps(selection["parameters"], sort_keys=True), "forecast_origin": ORIGIN,
                  "model_selection_source": "LIVE_MYSQL", "refit_input_source": source,
                  "fit_optimizer": attempts[-1]["optimizer"] if attempts else None}
        series_rows = []
        for h, target in enumerate(TARGETS, start=1):
            status = fitted.status
            point = fitted.points[h - 1] if status == "OK" else None
            if point is not None and (not point.is_finite() or point < 0):
                status = "NEGATIVE_FORECAST" if point.is_finite() else "INVALID_FORECAST"
                point = None
            bounds = {level: None for level in LEVELS}
            if point is not None:
                if errors:
                    bounds = {level: empirical_interval(point, errors[h], level) for level in LEVELS}
                elif fitted.intervals and fitted.intervals[h - 1]:
                    lo80, hi80, lo95, hi95 = fitted.intervals[h - 1]
                    bounds = {80: (lo80, hi80), 95: (lo95, hi95)}
            row_warnings = warning_codes.copy()
            if any(bound is not None and bound[0] < 0 for bound in bounds.values()):
                row_warnings.append("INTERVAL_EXTENDS_BELOW_ZERO")
            row = {**common, "target_month": target, "forecast_horizon": h, "forecast_value": point,
                   "forecast_status": status, "converged": fitted.converged, "interval_method": method,
                   "calibration_errors_at_horizon": len(errors[h]) if errors else None,
                   "warning_codes": "|".join(row_warnings)}
            for level in LEVELS:
                interval = bounds[level]
                row.update({f"lower_{level}": interval[0] if interval else None,
                            f"upper_{level}": interval[1] if interval else None,
                            f"interval_{level}_status": "AVAILABLE" if interval else "UNSUPPORTED"})
            series_rows.append(row)
        forecasts.extend(series_rows)
        counts = Counter(row["forecast_status"] for row in series_rows)
        diagnostics.append({**common, "observations": len(history), "refit_first_month": BASE.MONTHS[0],
                            "refit_last_month": ORIGIN, "history_sha256": history_hash(history),
                            "fit_status": fitted.status, "converged": fitted.converged,
                            "point_status_counts": json.dumps(counts, sort_keys=True), "valid_points": counts["OK"],
                            "interval_80_count": sum(row["interval_80_status"] == "AVAILABLE" for row in series_rows),
                            "interval_95_count": sum(row["interval_95_status"] == "AVAILABLE" for row in series_rows),
                            "calibration_errors_per_horizon": min(map(len, errors.values())) if errors else None,
                            "interval_method": method, "warning_codes": "|".join(warning_codes),
                            "fit_message": fitted.message, "optimizer_attempts": json.dumps(attempts, sort_keys=True)})
    return forecasts, diagnostics


def load_inputs():
    registry_path = ML / "forecast_model_registry.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    required = {"baseline_predictions.csv", "baseline_backtesting.csv", "statistical_predictions.csv"}
    if not required <= registry["input_sha256"].keys():
        raise ValueError("Registry is missing required live input hashes")
    for name, expected in registry["input_sha256"].items():
        if name != (ML / name).name:
            raise ValueError(f"Unexpected registry input name: {name}")
        path = (AUDIT if name.endswith(".md") else ML) / name
        if FINAL.sha(path) != expected:
            raise ValueError(f"Historical evaluation output changed after model selection: {name}")
    baseline_holdout, statistical_holdout, backtesting = (
        FINAL.read_csv(ML / name) for name in
        ("baseline_predictions.csv", "statistical_predictions.csv", "baseline_backtesting.csv"))
    selections = verify_registry(registry, baseline_holdout, statistical_holdout)
    actuals = {}
    for row in baseline_holdout + statistical_holdout + backtesting:
        key = row["series_key"], date.fromisoformat(row["target_month"])
        value = FINAL.number(row["actual_value"])
        if actuals.setdefault(key, value) != value:
            raise ValueError(f"Historical actual disagreement at {key}")
    return registry, selections, backtesting, actuals, FINAL.sha(registry_path)


def write_results(forecasts, diagnostics, selections, source, registry, registry_hash, runtime):
    forecast_path = ML / "future_forecasts.csv"
    diagnostic_path = ML / "future_forecast_diagnostics.csv"
    BASE.write_csv(forecast_path, forecasts)
    BASE.write_csv(diagnostic_path, diagnostics)
    manifest = {
        "schema_version": 1, "registry_sha256": registry_hash,
        "historical_evaluation_input_sha256": registry["input_sha256"],
        "generator_sha256": FINAL.sha(BASE.ROOT / "26_generate_future_forecasts.py"),
        "shared_fitter_sha256": FINAL.sha(BASE.ROOT / "24_train_statistical_forecasts.py"),
        "shared_baseline_sha256": FINAL.sha(BASE.ROOT / "23_train_baseline_forecasts.py"),
        "runtime": runtime, "model_selection_source": "LIVE_MYSQL", "refit_input_source": source,
        "mysql_view": "vw_dpa_forecast_monthly_v1" if source == "LIVE_MYSQL" else None,
        "refit_first_month": BASE.MONTHS[0], "refit_last_month": ORIGIN, "forecast_origin": ORIGIN,
        "target_months": TARGETS, "point_status_counts": dict(Counter(row["forecast_status"] for row in forecasts)),
        "refit_diagnostics": diagnostics,
        "historical_holdout_evaluation": {row["series_key"]: {"model": row["model"],
                                          **{key: value for key, value in row.items() if key.startswith("holdout_")}}
                                          for row in selections},
        "output_sha256": {path.name: FINAL.sha(path) for path in (forecast_path, diagnostic_path)},
    }
    (ML / "future_forecast_manifest.json").write_text(json.dumps(manifest, default=str, indent=2, allow_nan=False) + "\n",
                                                   encoding="utf-8")
    lines = ["# Future NPCI forecasts", "",
             f"The frozen LIVE_MYSQL selections were refit using **{source}**. Each refit uses 60 completed monthly "
             "observations from April 2021 through March 2026. The forecast origin is March 2026 and the 12 targets "
             "run from April 2026 through March 2027. The historical April 2025–March 2026 holdout metrics remain "
             "separate in the manifest and were not recalculated after refitting.", "",
             "Statistical intervals use the fitted model’s conditional Gaussian distribution. Baseline intervals use "
             "absolute errors at the same horizon from the 13 training backtest origins. A symmetric interval uses "
             "the error at rank ceil((n + 1) × coverage). At n = 13, the 80% rank is 12 and the 95% rank is 14, so "
             "95% baseline intervals are unsupported. The 80% baseline bands are descriptive because errors from "
             "overlapping origins can be dependent. They have no guaranteed nominal coverage.", "",
             "Failed fits, invalid predictions, and negative point forecasts retain their target rows with blank "
             "values. If L-BFGS fails to converge or encounters a numerical error, Powell retries the identical "
             "frozen specification. The diagnostics record both attempts. A valid interval extending below zero "
             "is preserved with a warning.", "",
             "| Series | Model | Valid points | 80% intervals | 95% intervals | Refit status |",
             "| --- | --- | ---: | ---: | ---: | --- |"]
    lines.extend(f"| {r['series_key']} | {r['model']} | {r['valid_points']}/12 | {r['interval_80_count']} | "
                 f"{r['interval_95_count']} | {r['fit_status']} |" for r in diagnostics)
    lines.extend(["", "## Carried-forward warnings", "",
                  "- The frozen registry flagged residual autocorrelation for five series. These are historical "
                  "diagnostics from the 48-month training window applied as warnings to the refit.",
                  "- IMPS volume holdout WAPE rose from 8.45% in training backtests to 14.76% in holdout.",
                  "- UPI value historical 80% and 95% intervals covered only 7/12 and 10/12 holdout actuals.",
                  "- SARIMA showed sensitivity to convergence and model order during historical validation. "
                  "The future diagnostics record each frozen specification’s refit outcome and warnings.", "",
                  f"Runtime was Python {runtime['python']} and statsmodels {runtime['dependencies']['statsmodels']}. "
                  "The manifest records dependencies, input and output hashes, and per-series refit history hashes."])
    if source != "LIVE_MYSQL":
        lines.extend(["", "This run used the previously reconciled local NPCI snapshot. The 48-month training "
                      "hashes and all saved live backtest and holdout actuals matched the refit history."])
    (AUDIT / "future_forecasting_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    mode.add_argument("--source-snapshot", action="store_true", help="Explicitly use the reconciled NPCI snapshot.")
    args = parser.parse_args()
    source = "RECONCILED_NPCI_SNAPSHOT" if args.source_snapshot else "LIVE_MYSQL"
    try:
        registry, selections, backtesting, actuals, registry_hash = load_inputs()
        runtime = FINAL.runtime_versions()
        if runtime["dependencies"]["statsmodels"] != registry["statistical_producer_statsmodels"]:
            raise ValueError("Use the statsmodels version recorded in the frozen registry")
        train, holdout = BASE.validate_rows(BASE.snapshot_rows() if args.source_snapshot else BASE.read_view(args.prompt_password))
        FINAL.validate_training_reference(train, holdout, actuals)
        histories = {key: values + tuple(holdout[key, month] for month in BASE.HOLDOUT) for key, values in train.items()}
        forecasts, diagnostics = produce(selections, histories, backtesting, source)
        write_results(forecasts, diagnostics, selections, source, registry, registry_hash, runtime)
    except mysql.connector.Error as error:
        parser.exit(2, f"MySQL read failed (error {error.errno}).\n")
    except (EOFError, BASE.getpass.GetPassWarning):
        parser.exit(2, "Hidden password input unavailable.\n")
    except (ValueError, InvalidOperation, OSError, KeyError) as error:
        parser.exit(1, f"Future forecast run failed: {error}\n")
    valid = sum(row["valid_points"] for row in diagnostics)
    print(f"{source}: {valid}/{len(forecasts)} point forecasts, "
          f"{sum(row['interval_80_count'] for row in diagnostics)} 80% intervals, "
          f"{sum(row['interval_95_count'] for row in diagnostics)} 95% intervals.")
    return 0 if valid == len(forecasts) else 1


if __name__ == "__main__":
    raise SystemExit(main())
