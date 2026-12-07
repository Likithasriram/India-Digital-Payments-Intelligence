"""Fit and evaluate leakage-safe statsmodels ARIMA and SARIMA forecasts for NPCI."""

import argparse
import importlib
import math
import warnings
from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

import mysql.connector
import numpy as np
import statsmodels
from statsmodels.tsa.statespace.sarimax import SARIMAX


BASELINE = importlib.import_module("23_train_baseline_forecasts")
TRAIN, HOLDOUT = BASELINE.TRAIN, BASELINE.HOLDOUT
HORIZON, SEASON = BASELINE.HORIZON, BASELINE.SEASON
VALIDATION_MONTHS = 6
GRID = {
    "ARIMA": (((0, 1, 1), (0, 0, 0, 0)), ((1, 1, 0), (0, 0, 0, 0)), ((1, 1, 1), (0, 0, 0, 0))),
    "SARIMA": (((0, 1, 0), (1, 0, 0, SEASON)), ((0, 1, 0), (0, 0, 1, SEASON)),
               ((0, 1, 0), (0, 1, 0, SEASON)), ((0, 0, 0), (0, 1, 0, SEASON))),
}
INTERVAL_FIELDS = ("lower_80", "upper_80", "lower_95", "upper_95")
FIT_ERRORS = (ValueError, ArithmeticError, RuntimeError, np.linalg.LinAlgError)


@dataclass(frozen=True)
class Fit:
    status: str
    converged: bool | None = None
    message: str = ""
    points: tuple = ()
    intervals: tuple = ()


def trend_for(candidate):
    order, seasonal = candidate
    return "c" if order[1] + seasonal[1] == 1 else "n"


def intervals_for(result, points, scale):
    """Return both nested intervals or mark the affected horizon unavailable."""
    try:
        bounds80 = np.asarray(result.conf_int(alpha=0.20), dtype=float) * scale
        bounds95 = np.asarray(result.conf_int(alpha=0.05), dtype=float) * scale
    except FIT_ERRORS:
        return (None,) * len(points)
    if bounds80.shape != (len(points), 2) or bounds95.shape != (len(points), 2):
        return (None,) * len(points)
    intervals = []
    for point, (lo80, hi80), (lo95, hi95) in zip(points, bounds80, bounds95):
        values = (lo80, hi80, lo95, hi95)
        valid = all(map(math.isfinite, values)) and lo95 <= lo80 <= point <= hi80 <= hi95 and lo80 < hi80
        intervals.append(tuple(Decimal(str(v)) for v in values) if valid else None)
    return tuple(intervals)


def fit_forecast(history, horizon, candidate, with_intervals=False):
    order, seasonal = candidate
    minimum = max(12, seasonal[3] * max(seasonal[:3]) + order[1] + 4)
    if len(history) < minimum:
        return Fit("INSUFFICIENT_HISTORY", message=f"Requires at least {minimum} months")
    converged = None
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        try:
            values = np.asarray(history, dtype=float)
            scale = float(np.median(np.abs(values))) or 1.0
            if not np.all(np.isfinite(values)) or not math.isfinite(scale):
                return Fit("INVALID_HISTORY", message="Training values cannot be represented as finite floats")
            model = SARIMAX(values / scale, order=order, seasonal_order=seasonal, trend=trend_for(candidate),
                            enforce_stationarity=True, enforce_invertibility=True)
            fitted = model.fit(disp=False, maxiter=75, cov_type="none")
            converged = bool(fitted.mle_retvals.get("converged", False))
            if not converged:
                return Fit("NONCONVERGED", False, f"Optimizer did not converge: {fitted.mle_retvals}")
            if not np.all(np.isfinite(fitted.params)) or not math.isfinite(fitted.llf):
                return Fit("NUMERICAL_FAILURE", True, "Nonfinite parameters or likelihood")
            result = fitted.get_forecast(steps=horizon)
            points = np.asarray(result.predicted_mean, dtype=float) * scale
            if points.shape != (horizon,) or not np.all(np.isfinite(points)):
                return Fit("INVALID_FORECAST", True, "Forecast has wrong shape or nonfinite values")
            intervals = intervals_for(result, points, scale) if with_intervals else ()
            message = " | ".join(dict.fromkeys(str(item.message).replace("\n", " ") for item in captured))
            return Fit("OK", True, message, tuple(Decimal(str(v)) for v in points), intervals)
        except FIT_ERRORS as error:
            return Fit("NUMERICAL_FAILURE", converged, f"{type(error).__name__}: {error}")


def attempt_record(context, phase, candidate, result, history_months, validation_wape=None, selected=False):
    order, seasonal = candidate if candidate is not None else (None, None)
    return {**context, "phase": phase, "order": order, "seasonal_order": seasonal,
            "trend": trend_for(candidate) if candidate else None, "history_months": history_months,
            "status": result.status, "converged": result.converged, "validation_wape_pct": validation_wape,
            "selected": selected, "interval_horizons_supported": sum(value is not None for value in result.intervals),
            "message": result.message}


def run_origin(key, history, history_dates, targets, scope, input_source):
    """Tune on the last six available history months, then refit through the origin."""
    channel, metric, unit = BASELINE.SERIES[key]
    origin = history_dates[-1]
    inner_history = history[:-VALIDATION_MONTHS]
    inner_actual = history[-VALIDATION_MONTHS:]
    validation_end = history_dates[-1]
    validation_start = history_dates[-VALIDATION_MONTHS]
    predictions, diagnostics = [], []
    for family, candidates in GRID.items():
        context = {"evaluation": scope, "series_key": key, "channel_key": channel, "metric_key": metric,
                   "unit": unit, "model": family, "forecast_origin": origin, "input_source": input_source}
        attempts = []
        for candidate in candidates:
            fitted = fit_forecast(inner_history, VALIDATION_MONTHS, candidate)
            score = None
            if fitted.status == "OK":
                score = BASELINE.error_metrics(list(zip(fitted.points, inner_actual)))["wape_pct"]
            attempts.append((candidate, fitted, score))
        eligible = sorted((attempt for attempt in attempts if attempt[2] is not None), key=lambda attempt: attempt[2])
        validation_winner = eligible[0][0] if eligible else None
        for candidate, fitted, score in attempts:
            diagnostics.append({**attempt_record(context, "SELECTION", candidate, fitted, len(inner_history), score,
                                                  candidate == validation_winner),
                                "validation_start": validation_start, "validation_end": validation_end})
        selected = None
        refit = Fit("NO_ELIGIBLE_MODEL", message="No candidate produced a valid inner WAPE")
        for candidate, _, score in eligible:
            selected = candidate
            refit = fit_forecast(history, len(targets), candidate, with_intervals=scope == "HOLDOUT")
            diagnostics.append({**attempt_record(context, "REFIT", candidate, refit, len(history), score,
                                                  selected=refit.status == "OK"),
                                "validation_start": validation_start, "validation_end": validation_end})
            if refit.status == "OK":
                break
        if not eligible:
            diagnostics.append({**attempt_record(context, "REFIT", None, refit, len(history)),
                                "validation_start": validation_start, "validation_end": validation_end})
        for horizon, target in enumerate(targets, start=1):
            bounds = refit.intervals[horizon - 1] if refit.intervals else None
            interval_status = ("AVAILABLE" if bounds else "UNAVAILABLE") if scope == "HOLDOUT" else "NOT_REQUESTED"
            order, seasonal = selected if selected is not None else (None, None)
            predictions.append({**context, "order": order, "seasonal_order": seasonal,
                                "trend": trend_for(selected) if selected else None, "target_month": target,
                                "forecast_horizon": horizon, "fit_status": refit.status, "converged": refit.converged,
                                "forecast_value": refit.points[horizon - 1] if refit.status == "OK" else None,
                                "interval_status": interval_status,
                                **dict(zip(INTERVAL_FIELDS, bounds or (None,) * len(INTERVAL_FIELDS)))})
    return predictions, diagnostics


def forecast(train, input_source):
    predictions, backtesting, diagnostics = [], [], []
    for key, history in sorted(train.items()):
        if len(history) != len(TRAIN):
            raise ValueError(f"{key}: expected exactly {len(TRAIN)} training observations")
        for end in range(BASELINE.MIN_BACKTEST_HISTORY, len(TRAIN) - HORIZON + 1):
            rows, attempts = run_origin(key, history[:end], TRAIN[:end], TRAIN[end:end + HORIZON],
                                        "BACKTEST", input_source)
            backtesting.extend(rows)
            diagnostics.extend(attempts)
        rows, attempts = run_origin(key, history, TRAIN, HOLDOUT, "HOLDOUT", input_source)
        predictions.extend(rows)
        diagnostics.extend(attempts)
    return predictions, backtesting, diagnostics


def attach_actuals(rows, actuals):
    return [{**row, "actual_value": actuals[row["series_key"], row["target_month"]]} for row in rows]


def metrics_for(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["evaluation"], row["series_key"], row["model"]].append(row)
    metrics = []
    for (scope, key, model), records in sorted(grouped.items()):
        channel, metric, unit = BASELINE.SERIES[key]
        pairs = [(row["forecast_value"], row["actual_value"]) for row in records if row["forecast_value"] is not None]
        complete = len(pairs) == len(records)
        scores = (BASELINE.error_metrics(pairs) if complete else
                  dict.fromkeys(("n_forecasts", "n_mape", "mae", "rmse", "mape_pct", "smape_pct", "wape_pct")))
        bias = sum(predicted - actual for predicted, actual in pairs) / len(pairs) if complete else None
        intervals = [row for row in records if row["interval_status"] == "AVAILABLE"]
        coverage = {f"interval_coverage_{level}_pct":
                    (Decimal(100) * sum(row[f"lower_{level}"] <= row["actual_value"] <= row[f"upper_{level}"]
                                       for row in intervals) / len(intervals) if intervals else None)
                    for level in (80, 95)}
        metrics.append({"evaluation": scope, "series_key": key, "channel_key": channel, "metric_key": metric,
                        "unit": unit, "model": model, "status": "COMPLETE" if complete else "INCOMPLETE",
                        "expected_forecasts": len(records), "valid_forecasts": len(pairs),
                        "failed_forecasts": len(records) - len(pairs), **scores, "forecast_bias": bias,
                        "interval_horizons_supported": len(intervals), **coverage,
                        "input_source": records[0]["input_source"]})
    return metrics


def write_outputs(predictions, backtesting, diagnostics, metrics, input_source):
    ml = BASELINE.ROOT / "outputs/ml"
    report = BASELINE.ROOT / "outputs/audit/statistical_forecasting_report.md"
    ml.mkdir(parents=True, exist_ok=True)
    report.parent.mkdir(parents=True, exist_ok=True)
    for name, rows in (("predictions", predictions), ("backtesting", backtesting),
                       ("model_diagnostics", diagnostics), ("model_metrics", metrics)):
        BASELINE.write_csv(ml / f"statistical_{name}.csv", rows)

    lines = ["# NPCI statistical forecasts", "", f"Input source **{input_source}**. statsmodels {statsmodels.__version__}.", "",
             "The backtest uses 13 expanding origins from March 2023 to March 2024 and 12 horizons per origin. "
             "The fixed holdout origin is March 2025, with forecasts for April 2025–March 2026. The holdout actuals "
             "are joined after forecasting. Each origin selects parameters by WAPE on the last six months available "
             "at that origin, using a fixed forecast from the preceding history. The selected candidate is refit "
             "on all history through the origin. Exact ties follow grid order. If a refit fails, the next candidate "
             "in inner-validation order is tried and every attempt is recorded.", "",
             "The grid contains three ARIMA and four SARIMA candidates. SARIMA uses a 12-month seasonal period. "
             "Fits use history-only median absolute scaling, stationarity and invertibility constraints, and at most "
             "75 optimizer iterations. A constant is used with one total difference. Forecasts are in original units. "
             "Intervals are statsmodels conditional Gaussian prediction intervals, with no adjustment for model selection "
             "or parameter uncertainty. Empirical coverage uses only horizons with valid intervals and is descriptive "
             "with 12 months available.", "",
             "Every expected horizon is written. If refitting fails, predictions and scores remain blank for that "
             "fold. Aggregate point metrics are blank for incomplete series/model/scope groups. Candidate attempts, "
             "refits, and convergence failures are retained in the diagnostics CSV. Bias is mean forecast minus actual. "
             "MAPE excludes zero actuals, sMAPE assigns zero error to two zeros, and WAPE is blank for a zero denominator."]
    if input_source != "LIVE_MYSQL":
        lines.extend(["", "This run used the local NPCI snapshot reconciled to the view in the saved readiness audit. "
                      "This run did not query MySQL."])
    for scope in ("BACKTEST", "HOLDOUT"):
        lines.extend(["", f"## {scope.title()}", "",
                      "| Series | Model | Valid / expected | WAPE % | Bias | Intervals |",
                      "| --- | --- | ---: | ---: | ---: | ---: |"])
        for row in metrics:
            if row["evaluation"] != scope:
                continue
            wape = f"{row['wape_pct']:.2f}" if row["wape_pct"] is not None else "—"
            bias = f"{row['forecast_bias']:+,.2f}" if row["forecast_bias"] is not None else "—"
            intervals = row["interval_horizons_supported"] if scope == "HOLDOUT" else "—"
            lines.append(f"| {row['series_key']} | {row['model']} | {row['valid_forecasts']} / "
                         f"{row['expected_forecasts']} | {wape} | {bias} | {intervals} |")
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    mode.add_argument("--source-snapshot", action="store_true", help="Use the local reconciled NPCI snapshot.")
    args = parser.parse_args()
    input_source = "NPCI_SOURCE_SNAPSHOT" if args.source_snapshot else "LIVE_MYSQL"
    try:
        rows = BASELINE.snapshot_rows() if args.source_snapshot else BASELINE.read_view(args.prompt_password)
        train, holdout = BASELINE.validate_rows(rows)
        predictions, backtesting, diagnostics = forecast(train, input_source)
        train_actuals = {(key, month): value for key, values in train.items() for month, value in zip(TRAIN, values)}
        predictions = attach_actuals(predictions, holdout)
        backtesting = attach_actuals(backtesting, train_actuals)
        metrics = metrics_for(predictions + backtesting)
        write_outputs(predictions, backtesting, diagnostics, metrics, input_source)
    except mysql.connector.Error as error:
        parser.exit(2, f"MySQL read failed (error {error.errno}).\n")
    except (EOFError, BASELINE.getpass.GetPassWarning):
        parser.exit(2, "Hidden password input unavailable.\n")
    except (ValueError, InvalidOperation, OSError) as error:
        parser.exit(1, f"Statistical forecast run failed: {error}\n")
    failed = sum(row["failed_forecasts"] for row in metrics)
    print(f"{input_source}: {len(predictions)} holdout horizons, {len(backtesting)} backtest horizons, "
          f"{len(diagnostics)} diagnostics, {failed} failed horizons.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
