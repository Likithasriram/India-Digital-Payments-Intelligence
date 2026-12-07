"""Generate fixed-origin forecasts and training-only backtests for six NPCI series."""

import argparse
import csv
import getpass
import os
import warnings
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

import mysql.connector

from npci_monthly_import import DB_NAME, EXPECTED_PERIODS, FIELDS, build_rows


ROOT = Path(__file__).resolve().parent
MONTHS = tuple(map(date.fromisoformat, EXPECTED_PERIODS))
TRAIN = MONTHS[:48]
HOLDOUT = MONTHS[48:]
SEASON = HORIZON = 12
MIN_BACKTEST_HISTORY = 24
MODELS = ("Naive", "Seasonal Naive", "Drift")
METRICS = {"TRANSACTION_VOLUME": "million", "TRANSACTION_VALUE": "crore"}
SERIES = {f"NPCI:{channel}:{metric}": (channel, metric, unit)
          for channel in ("UPI", "IMPS", "NETC") for metric, unit in METRICS.items()}


@dataclass(frozen=True)
class Prediction:
    series_key: str
    channel_key: str
    metric_key: str
    unit: str
    model: str
    forecast_origin: date
    target_month: date
    forecast_horizon: int
    forecast_value: Decimal


def read_view(prompt):
    password = os.getenv("MYSQL_PASSWORD")
    if prompt:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
    with mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"), port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"), password=password, database=DB_NAME, connection_timeout=10,
    ) as connection:
        connection.start_transaction(readonly=True)
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT series_key, channel_key, metric_key, unit, month_key, temporal_partition,
                       actual_value, source_system, is_current_partial
                FROM vw_dpa_forecast_monthly_v1
            """)
            return cursor.fetchall()


def snapshot_rows():
    """Reconstruct the same target contract from the reconciled NPCI inputs."""
    rows, _, _ = build_rows()
    targets = []
    for values in rows:
        row = dict(zip(FIELDS, values))
        if row["metric_code"] not in ("TXN_VOLUME", "TXN_VALUE"):
            continue
        channel = row["product_code"]
        metric = row["metric_code"].replace("TXN_", "TRANSACTION_")
        month = row["observation_period"]
        targets.append((f"NPCI:{channel}:{metric}", channel, metric, row["normalized_unit"], month,
                        "TRAIN" if month in TRAIN else "HOLDOUT", row["normalized_value"], "NPCI",
                        row["is_current_partial"]))
    return targets


def validate_rows(rows):
    observed = {}
    for key, channel, metric, unit, month, partition, actual, source, partial in rows:
        if SERIES.get(key) != (channel, metric, unit) or source != "NPCI" or partial != 0:
            raise ValueError(f"Unexpected series, units, or source flags for {key} at {month}")
        if not ((month in TRAIN and partition == "TRAIN") or (month in HOLDOUT and partition == "HOLDOUT")):
            raise ValueError(f"Unexpected month or partition for {key} at {month}")
        if (key, month) in observed:
            raise ValueError(f"Duplicate observation for {key} at {month}")
        if actual is None:
            raise ValueError(f"Missing actual value for {key} at {month}")
        value = Decimal(str(actual))
        if not value.is_finite() or value < 0:
            raise ValueError(f"Invalid actual value for {key} at {month}")
        observed[key, month] = value
    missing = [(key, month) for key in sorted(SERIES) for month in MONTHS if (key, month) not in observed]
    if missing:
        key, month = missing[0]
        raise ValueError(f"Missing {len(missing)} observations, starting with {key} at {month}")
    train = {key: tuple(observed[key, month] for month in TRAIN) for key in sorted(SERIES)}
    holdout = {(key, month): observed[key, month] for key in sorted(SERIES) for month in HOLDOUT}
    return train, holdout


def baseline_values(history, horizon):
    if len(history) < SEASON or horizon < 1:
        raise ValueError("Baseline comparison requires at least 12 history months and a positive horizon")
    slope = (history[-1] - history[0]) / (len(history) - 1)
    return {
        "Naive": (history[-1],) * horizon,
        "Seasonal Naive": tuple(history[-SEASON + step % SEASON] for step in range(horizon)),
        "Drift": tuple(history[-1] + step * slope for step in range(1, horizon + 1)),
    }


def predict_window(key, history, origin, targets):
    for model, values in baseline_values(history, len(targets)).items():
        for horizon, (month, value) in enumerate(zip(targets, values), start=1):
            yield Prediction(key, *SERIES[key], model, origin, month, horizon, value)


def forecast(train):
    """The only model inputs are the validated training sequences."""
    predictions, backtests = [], []
    for key, values in sorted(train.items()):
        if len(values) != len(TRAIN):
            raise ValueError(f"{key}: expected exactly 48 training observations")
        predictions.extend(predict_window(key, values, TRAIN[-1], HOLDOUT))
        for end in range(MIN_BACKTEST_HISTORY, len(TRAIN) - HORIZON + 1):
            backtests.extend(predict_window(key, values[:end], TRAIN[end - 1], TRAIN[end:end + HORIZON]))
    return predictions, backtests


def error_metrics(pairs):
    errors = [abs(predicted - actual) for predicted, actual in pairs]
    n = len(pairs)
    ape = [error / abs(actual) for error, (_, actual) in zip(errors, pairs) if actual != 0]
    smape = sum((2 * error / (abs(predicted) + abs(actual)) if predicted or actual else Decimal(0))
                for error, (predicted, actual) in zip(errors, pairs))
    actual_total = sum(abs(actual) for _, actual in pairs)
    return {
        "n_forecasts": n, "n_mape": len(ape), "mae": sum(errors) / n,
        "rmse": (sum(error ** 2 for error in errors) / n).sqrt(),
        "mape_pct": 100 * sum(ape) / len(ape) if ape else None,
        "smape_pct": 100 * smape / n,
        "wape_pct": 100 * sum(errors) / actual_total if actual_total else None,
    }


def scored_rows(predictions, actuals, input_source):
    return [{**vars(prediction), "actual_value": actuals[prediction.series_key, prediction.target_month],
             "input_source": input_source} for prediction in predictions]


def evaluate(scopes, input_source):
    metrics = []
    for scope, rows in scopes.items():
        grouped = defaultdict(list)
        for row in rows:
            grouped[row["series_key"], row["model"]].append((row["forecast_value"], row["actual_value"]))
        for key, model in sorted(grouped):
            channel, metric, unit = SERIES[key]
            metrics.append({"evaluation": scope, "series_key": key, "channel_key": channel, "metric_key": metric,
                            "unit": unit, "model": model, **error_metrics(grouped[key, model]),
                            "input_source": input_source})
    return metrics


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def write_outputs(predictions, backtests, metrics, input_source):
    ml = ROOT / "outputs/ml"
    report = ROOT / "outputs/audit/baseline_forecasting_report.md"
    ml.mkdir(parents=True, exist_ok=True)
    report.parent.mkdir(parents=True, exist_ok=True)
    write_csv(ml / "baseline_predictions.csv", predictions)
    write_csv(ml / "baseline_model_metrics.csv", metrics)
    write_csv(ml / "baseline_backtesting.csv", backtests)

    lines = ["# NPCI baseline forecasts", "", f"Input source is **{input_source}**.", "",
             "April 2021–March 2025 provides 48 training observations per series. The fixed forecast origin is "
             "March 2025, after that month's actual is available. Forecast targets are April 2025–March 2026. "
             "Holdout actuals are joined for scoring after forecasts are generated. Each CSV records its input source.", "",
             "The training backtest expands from 24 months and issues 12-step forecasts at 13 monthly origins "
             "from March 2023 to March 2024. Metrics pool all 156 origin–target forecasts per model and series. "
             "Overlapping target months are scored once per forecast origin. The comparison uses training backtest "
             "MAE to choose a baseline per series, with ties resolved in Naive, Seasonal Naive, Drift order. "
             "Holdout scores are reported separately.", "",
             "Naive carries the last observation forward. Seasonal Naive repeats the last 12 observed months. "
             "Drift extrapolates the average monthly change from the first to the last training observation. "
             "Every model operates in the original units without rounding or clipping predictions.", "",
             "MAPE omits zero actuals and reports the eligible count. sMAPE treats two zeros as zero error. "
             "MAPE and WAPE remain blank when their denominators are unavailable. MAE and RMSE use original units.", "",
             "| Series | Unit | Lowest training backtest MAE | Backtest MAE | Holdout MAE for that model |",
             "| --- | --- | --- | ---: | ---: |"]
    for key in sorted(SERIES):
        candidates = [row for row in metrics if row["evaluation"] == "BACKTEST" and row["series_key"] == key]
        best = min(candidates, key=lambda row: (row["mae"], MODELS.index(row["model"])))
        holdout = next(row for row in metrics if row["evaluation"] == "HOLDOUT" and row["series_key"] == key
                       and row["model"] == best["model"])
        lines.append(f"| {key} | {best['unit']} | {best['model']} | {best['mae']:,.2f} | {holdout['mae']:,.2f} |")
    if input_source != "LIVE_MYSQL":
        lines.extend(["", "This run used the local NPCI snapshot that the saved readiness audit reconciled "
                      "to the forecast view. This run did not query MySQL."])
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    mode.add_argument("--source-snapshot", action="store_true",
                      help="Use the local reconciled NPCI snapshot instead of querying MySQL.")
    args = parser.parse_args()
    input_source = "NPCI_SOURCE_SNAPSHOT" if args.source_snapshot else "LIVE_MYSQL"
    try:
        train, holdout = validate_rows(snapshot_rows() if args.source_snapshot else read_view(args.prompt_password))
        predictions, backtests = forecast(train)
        train_actuals = {(key, month): value for key, values in train.items() for month, value in zip(TRAIN, values)}
        holdout_rows = scored_rows(predictions, holdout, input_source)
        backtest_rows = scored_rows(backtests, train_actuals, input_source)
        metrics = evaluate({"BACKTEST": backtest_rows, "HOLDOUT": holdout_rows}, input_source)
        write_outputs(holdout_rows, backtest_rows, metrics, input_source)
    except mysql.connector.Error as error:
        parser.exit(2, f"MySQL read failed (error {error.errno}).\n")
    except (EOFError, getpass.GetPassWarning):
        parser.exit(2, "Hidden password input unavailable.\n")
    except (ValueError, InvalidOperation, OSError) as error:
        parser.exit(1, f"Baseline run failed: {error}\n")
    print(f"{input_source}: {len(holdout_rows)} predictions, {len(backtest_rows)} backtest rows, {len(metrics)} metric rows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
