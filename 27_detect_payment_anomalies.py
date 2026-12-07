"""Score observed NPCI months using causal robust and one-step forecast detectors."""

import argparse
import hashlib
import importlib
import json
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_CEILING
from statistics import median

import mysql.connector


FINAL = importlib.import_module("25_finalize_forecast_models")
BASE = FINAL.BASE
MONTHS = BASE.MONTHS
SEASON = 12
ROLLING_WINDOW = 12
MIN_HISTORY = 12
MIN_CALIBRATION = 8
MAD_SCALE = Decimal("1.4826")
THRESHOLD_FLOOR = Decimal("3.5")
THRESHOLD_QUANTILE = Decimal("0.95")
METHODS = ("ROLLING_YOY_MAD", "ONE_STEP_FORECAST_ERROR")


def month_before(month):
    return date(month.year, month.month - 1, 1) if month.month > 1 else date(month.year - 1, 12, 1)


def log_change(actual, reference):
    if actual is None or reference is None or actual <= 0 or reference <= 0:
        return None
    return Decimal(100) * (actual / reference).ln()


def robust_reference(values):
    center = median(values)
    scale = MAD_SCALE * median(abs(value - center) for value in values)
    return center, scale


def calibrated_threshold(scores):
    if len(scores) < MIN_CALIBRATION:
        return None
    rank = int((THRESHOLD_QUANTILE * len(scores)).to_integral_value(rounding=ROUND_CEILING))
    return max(THRESHOLD_FLOOR, sorted(scores)[rank - 1])


def rating(value, center, scale, threshold):
    if value is None:
        return None, None, None, "UNAVAILABLE_INPUT"
    if center is None or scale is None:
        return None, None, None, "INSUFFICIENT_HISTORY"
    if scale == 0:
        return None, None, None, "ZERO_MAD"
    delta = value - center
    score = abs(delta) / scale
    direction = "HIGH" if delta > 0 else "LOW" if delta < 0 else "AT_CENTER"
    if threshold is None:
        return score, direction, None, "INSUFFICIENT_CALIBRATION"
    if score <= threshold:
        return score, direction, "NONE", "WITHIN_THRESHOLD"
    severity = "SEVERE" if score >= 2 * threshold else "HIGH" if score >= Decimal("1.5") * threshold else "MODERATE"
    return score, direction, severity, "FLAGGED"


def score_row(key, month, method, actual, value, center, scale, threshold, history_n,
              calibration_n, source, explanation, model=None, origin=None, forecast=None, unavailable=None):
    score, direction, severity, status = rating(value, center, scale, threshold)
    if unavailable is not None:
        score, direction, severity, status = None, None, None, unavailable
    details = {"INSUFFICIENT_HISTORY": "Too few usable reference observations for a median/MAD score.",
               "ZERO_MAD": "The reference MAD is zero, so no standardized score is available.",
               "INSUFFICIENT_CALIBRATION": "Too few earlier training scores to assign a threshold."}
    if status in details:
        explanation = f"{explanation} {details[status]}"
    channel, metric, unit = BASE.SERIES[key]
    return {"series_key": key, "channel_key": channel, "metric_key": metric, "unit": unit,
            "target_month": month, "partition": "TRAIN" if month in BASE.TRAIN else "HOLDOUT",
            "method": method, "actual_value": actual, "forecast_value": forecast, "forecast_origin": origin,
            "model": model, "transformed_value_log_pct": value, "reference_median_log_pct": center,
            "scaled_mad_log_pct": scale, "history_n": history_n, "calibration_n": calibration_n,
            "anomaly_score": score, "threshold": threshold, "direction": direction, "severity": severity,
            "status": status, "input_source": source, "explanation": explanation}


def rolling_scores(key, actuals, source):
    yoy, training_scores, rows = [], [], []
    for index, month in enumerate(MONTHS):
        actual = actuals[key, month]
        seasonal_actual = actuals[key, MONTHS[index - SEASON]] if index >= SEASON else None
        value = log_change(actual, seasonal_actual)
        history = [growth for growth in yoy[-ROLLING_WINDOW:] if growth is not None]
        center, scale = robust_reference(history) if len(history) >= MIN_HISTORY else (None, None)
        threshold = calibrated_threshold(training_scores)
        unavailable = None
        if actual is None:
            unavailable = "MISSING_ACTUAL"
        elif index < SEASON:
            unavailable = "NO_SEASONAL_REFERENCE"
        elif seasonal_actual is None:
            unavailable = "MISSING_SEASONAL_REFERENCE"
        elif actual <= 0 or seasonal_actual <= 0:
            unavailable = "NONPOSITIVE_LOG_INPUT"
        why = {"MISSING_ACTUAL": "The observed target value is missing.",
               "NO_SEASONAL_REFERENCE": "The same month of the prior year is outside observed coverage.",
               "MISSING_SEASONAL_REFERENCE": "The same month of the prior year is missing.",
               "NONPOSITIVE_LOG_INPUT": "Log growth requires positive current and prior-year actuals."}
        row = score_row(key, month, METHODS[0], actual, value, center, scale, threshold, len(history),
                        len(training_scores), source, why.get(unavailable, "YoY log growth compared with the median "
                        "and MAD of the preceding 12 monthly YoY changes."), unavailable=unavailable)
        rows.append(row)
        if month in BASE.TRAIN and row["anomaly_score"] is not None:
            training_scores.append(row["anomaly_score"])
        yoy.append(value)
    return rows, {"calibration_n": len(training_scores), "threshold": calibrated_threshold(training_scores)}


def one_step_inputs(predictions, selected, allowed_months):
    result = {}
    for row in predictions:
        key = row["series_key"]
        if row["model"] != selected[key] or row["forecast_horizon"] != "1":
            continue
        month = date.fromisoformat(row["target_month"])
        origin = date.fromisoformat(row["forecast_origin"])
        if month not in allowed_months or origin != month_before(month) or (key, month) in result:
            raise ValueError(f"Invalid or duplicate one-step forecast for {key} at {month}")
        value = FINAL.number(row["forecast_value"]) if row["forecast_value"] else None
        if value is not None and row.get("fit_status", "OK") != "OK":
            raise ValueError(f"Failed fit has a point value for {key} at {month}")
        result[key, month] = (origin, value)
    return result


def forecast_error_scores(key, model, actuals, backtest, holdout, source):
    errors = [value for month in BASE.TRAIN if (key, month) in backtest
              if (value := log_change(actuals[key, month], backtest[key, month][1])) is not None]
    center, scale = robust_reference(errors) if len(errors) >= MIN_CALIBRATION else (None, None)
    scores = [abs(error - center) / scale for error in errors] if scale else []
    threshold = calibrated_threshold(scores)
    rows = []
    for month in MONTHS:
        actual = actuals[key, month]
        origin, forecast = holdout.get((key, month), (None, None))
        value = log_change(actual, forecast)
        unavailable = None
        if actual is None:
            unavailable, reason = "MISSING_ACTUAL", "The observed target value is missing."
        elif month in BASE.TRAIN:
            unavailable = "CALIBRATION_ONLY" if (key, month) in backtest else "NO_TRAINING_ONE_STEP_FORECAST"
            reason = "Training errors calibrate the model chosen at the end of training. No retrospective flags are assigned."
        elif origin is None:
            unavailable, reason = "NO_ONE_STEP_FORECAST", "No saved forecast from the immediately preceding month."
        elif forecast is None:
            unavailable, reason = "FAILED_FORECAST", "The saved one-step model fit produced no point forecast."
        elif value is None:
            unavailable, reason = "NONPOSITIVE_LOG_INPUT", "Log forecast errors require positive actuals and forecasts."
        else:
            reason = "One-step log actual/forecast error compared with the training-only median and MAD."
        rows.append(score_row(key, month, METHODS[1], actual, value, center if month in BASE.HOLDOUT else None,
                              scale if month in BASE.HOLDOUT else None, threshold if month in BASE.HOLDOUT else None,
                              len(errors) if month in BASE.HOLDOUT else None, len(scores) if month in BASE.HOLDOUT else None,
                              source, reason, model, origin, forecast, unavailable))
    return rows, {"training_errors": len(errors), "calibration_n": len(scores), "median_log_pct": center,
                  "scaled_mad_log_pct": scale, "threshold": threshold}


def observed_values(rows):
    """Keep missing observations explicit while enforcing the snapshot's identity and cutoff."""
    seen = {}
    for key, channel, metric, unit, month, partition, actual, source, partial in rows:
        expected_partition = "TRAIN" if month in BASE.TRAIN else "HOLDOUT"
        if (BASE.SERIES.get(key) != (channel, metric, unit) or month not in MONTHS or partition != expected_partition
                or source != "NPCI" or partial != 0 or (key, month) in seen):
            raise ValueError(f"Invalid or duplicate observed row for {key} at {month}")
        value = FINAL.number(str(actual)) if actual is not None else None
        if value is not None and value < 0:
            raise ValueError(f"Negative observed target for {key} at {month}")
        seen[key, month] = value
    return {(key, month): seen.get((key, month)) for key in sorted(BASE.SERIES) for month in MONTHS}


def load_predictions(actuals):
    registry_path = FINAL.ML / "forecast_model_registry.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    expected = (list(map(str, (BASE.TRAIN[0], BASE.TRAIN[-1]))), list(map(str, (BASE.HOLDOUT[0], BASE.HOLDOUT[-1]))))
    if (registry["schema_version"] != 1 or registry["input_source"] != "LIVE_MYSQL"
            or (registry["training_months"], registry["holdout_months"]) != expected
            or Counter(row["series_key"] for row in registry["models"]) != Counter(BASE.SERIES.keys())):
        raise ValueError("Invalid frozen registry provenance, windows or series")
    selected = {row["series_key"]: row["model"] for row in registry["models"]}
    if not set(selected.values()) <= set(FINAL.MODELS):
        raise ValueError("Unknown model in the frozen registry")
    for row in registry["models"]:
        key = row["series_key"]
        history = [actuals[key, month] for month in BASE.TRAIN]
        if all(value is not None for value in history):
            canonical = "\n".join(format(value.normalize(), "f") for value in history)
            if hashlib.sha256(canonical.encode()).hexdigest() != row["training_sha256"]:
                raise ValueError(f"Observed training history disagrees with the frozen registry for {key}")
    backtest, holdout, hashes = [], [], {registry_path.name: FINAL.sha(registry_path)}
    for family in ("baseline", "statistical"):
        for suffix, scope, outputs in (("backtesting", "BACKTEST", backtest), ("predictions", "HOLDOUT", holdout)):
            name = f"{family}_{suffix}.csv"
            path = FINAL.ML / name
            hashes[name] = FINAL.sha(path)
            if hashes[name] != registry["input_sha256"].get(name):
                raise ValueError(f"Prediction file changed after selection: {name}")
            for row in FINAL.read_csv(path):
                key = row["series_key"]
                month = date.fromisoformat(row["target_month"])
                if (month not in (BASE.TRAIN if scope == "BACKTEST" else BASE.HOLDOUT)
                        or row.get("evaluation", scope) != scope
                        or BASE.SERIES.get(key) != tuple(row[k] for k in ("channel_key", "metric_key", "unit"))):
                    raise ValueError(f"Invalid saved forecast metadata in {name} for {key} at {month}")
                if actuals[key, month] is not None and actuals[key, month] != FINAL.number(row["actual_value"]):
                    raise ValueError(f"Saved actual disagrees with observed input for {key} at {month}")
                outputs.append(row)
    return selected, one_step_inputs(backtest, selected, BASE.TRAIN), one_step_inputs(holdout, selected, BASE.HOLDOUT), hashes


def detect(actuals, selected, backtest, holdout, source):
    scores, calibration = [], {}
    for key in sorted(BASE.SERIES):
        rolling, rolling_cal = rolling_scores(key, actuals, source)
        residuals, residual_cal = forecast_error_scores(key, selected[key], actuals, backtest, holdout, source)
        scores.extend(rolling + residuals)
        calibration[key] = {METHODS[0]: rolling_cal, METHODS[1]: residual_cal}
    return scores, calibration


def write_outputs(scores, calibration, hashes, actuals, source):
    events = [{**row, "event_classification": "STATISTICAL_FLAG_UNCONFIRMED"}
              for row in scores if row["status"] == "FLAGGED"]
    score_path = FINAL.ML / "payment_anomaly_scores.csv"
    event_path = FINAL.ML / "payment_anomaly_events.csv"
    BASE.write_csv(score_path, scores)
    if events:
        BASE.write_csv(event_path, events)
    else:
        fields = [*scores[0], "event_classification"]
        event_path.write_text(",".join(fields) + "\n", encoding="utf-8")
    counts = Counter((row["method"], row["partition"], row["status"]) for row in scores)
    canonical = "\n".join(f"{key}|{month}|{'' if value is None else format(value.normalize(), 'f')}"
                          for (key, month), value in sorted(actuals.items()))
    manifest = {"schema_version": 1, "input_source": source, "observed_first_month": MONTHS[0],
                "observed_last_month": MONTHS[-1], "history_sha256": hashlib.sha256(canonical.encode()).hexdigest(),
                "input_sha256": hashes, "detector_sha256": FINAL.sha(BASE.ROOT / "27_detect_payment_anomalies.py"),
                "runtime": FINAL.runtime_versions(), "rolling_window_months": ROLLING_WINDOW,
                "seasonal_lag_months": SEASON, "min_rolling_history": MIN_HISTORY, "min_calibration": MIN_CALIBRATION,
                "threshold_floor": THRESHOLD_FLOOR, "training_quantile": THRESHOLD_QUANTILE, "mad_scale": MAD_SCALE,
                "calibration": calibration, "coverage": [{"method": method, "partition": partition, "status": status,
                    "count": count} for (method, partition, status), count in sorted(counts.items())],
                "output_sha256": {path.name: FINAL.sha(path) for path in (score_path, event_path)}}
    (FINAL.ML / "anomaly_detection_manifest.json").write_text(json.dumps(manifest, default=str, indent=2) + "\n", encoding="utf-8")
    lines = ["# NPCI payment anomaly detection", "",
             f"Observed input **{source}**. Six series, April 2021–March 2026. "
             f"The run produced {len(scores)} method-month rows and {len(events)} flags. "
             "These flags identify unusual volumes or values for review. They provide no confirmation of fraud.", "",
             "## Methods and thresholds", "",
             "- **Rolling YoY MAD.** Compare the current log year-over-year change with the median of the preceding "
             "12 monthly YoY changes. The year-over-year comparison reduces annual seasonality and the rolling center "
             "allows the prevailing growth rate to change. Divide the absolute deviation by 1.4826 × MAD.",
             "- **One-step forecast error.** Compare log actual/forecast error with a fixed median and scaled MAD from "
             "the chosen family’s horizon-one training backtests. Each target contributes at most one error per series. "
             "Family selection used the full training partition, so training errors calibrate the detector and are "
             "excluded from prospective residual flags. Only April 2025 has a one-step forecast in the saved fixed-origin "
             "holdout. Later holdout horizons remain unscored by this detector.",
             "- Both thresholds are the larger of 3.5 and the nearest-rank 95th percentile of at least eight valid "
             "training scores. Rolling thresholds during training use only strictly earlier training scores and freeze "
             "for holdout. Flags require a score strictly above the threshold. High and severe start at 1.5× and "
             "2× threshold. Direction is above or below the method’s reference median.",
             "- Missing values, nonpositive log inputs, short history and zero MAD have explicit statuses and blank "
             "unavailable scores. Thresholds are heuristic, with short and potentially dependent calibration samples. "
             "Structural changes can produce repeated flags. Future forecast targets are excluded.", "",
             "## Detection coverage", "",
             "| Method | Partition | Score available | Decision available | Flagged | Total |",
             "| --- | --- | ---: | ---: | ---: | ---: |"]
    for method in METHODS:
        for partition in ("TRAIN", "HOLDOUT"):
            group = [row for row in scores if row["method"] == method and row["partition"] == partition]
            available = sum(row["anomaly_score"] is not None for row in group)
            decided = sum(row["status"] in ("WITHIN_THRESHOLD", "FLAGGED") for row in group)
            lines.append(f"| {method} | {partition} | {available} | {decided} | {counts[method, partition, 'FLAGGED']} | {len(group)} |")
    lines.extend(["", "| Series | Rolling training scores | Rolling threshold | Training one-step errors | Error threshold |",
                  "| --- | ---: | ---: | ---: | ---: |"])
    for key, methods in calibration.items():
        rolling, error = (methods[method] for method in METHODS)
        r = f"{rolling['threshold']:.2f}" if rolling["threshold"] is not None else "—"
        e = f"{error['threshold']:.2f}" if error["threshold"] is not None else "—"
        lines.append(f"| {key} | {rolling['calibration_n']} | {r} | {error['training_errors']} | {e} |")
    if source != "LIVE_MYSQL":
        lines.extend(["", "The observed input came from the reconciled NPCI snapshot. Available actuals matched "
                      "the frozen live prediction files wherever those files contained actuals."])
    (FINAL.AUDIT / "payment_anomaly_detection_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return len(events)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    mode.add_argument("--source-snapshot", action="store_true", help="Use the reconciled NPCI snapshot explicitly.")
    args = parser.parse_args()
    source = "RECONCILED_NPCI_SNAPSHOT" if args.source_snapshot else "LIVE_MYSQL"
    try:
        actuals = observed_values(BASE.snapshot_rows() if args.source_snapshot else BASE.read_view(args.prompt_password))
        selected, backtest, holdout, hashes = load_predictions(actuals)
        scores, calibration = detect(actuals, selected, backtest, holdout, source)
        count = write_outputs(scores, calibration, hashes, actuals, source)
    except mysql.connector.Error as error:
        parser.exit(2, f"MySQL read failed (error {error.errno}).\n")
    except (EOFError, BASE.getpass.GetPassWarning):
        parser.exit(2, "Hidden password input unavailable.\n")
    except (ValueError, InvalidOperation, OverflowError, OSError, KeyError) as error:
        parser.exit(1, f"Anomaly detection failed: {error}\n")
    print(f"{source}: {len(scores)} observed method-month rows, {count} unconfirmed statistical flags.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
