"""Validate and optionally import the single immutable Dashboard 09 v1 release."""

import argparse
import csv
import hashlib
import importlib
import json
import os
from collections import Counter
from datetime import date
from decimal import Decimal, InvalidOperation, localcontext

import mysql.connector
from npci_monthly_import import FIELDS, build_rows


FUTURE = importlib.import_module("26_generate_future_forecasts")
FINAL, BASE = FUTURE.FINAL, FUTURE.BASE
ANOMALY = importlib.import_module("27_detect_payment_anomalies")
ML, AUDIT = FINAL.ML, FINAL.AUDIT
VIEW = "vw_dpa_forecast_monthly_v1"
TABLES = {
    "dpa_ml_series_v1": "series_key release_id channel_key metric_key unit selected_model parameters_json selection_criterion selection_origin prior_baseline baseline_improvement_pct residual_status ljung_box_p_value final_fit_status fit_optimizer warning_codes diagnostics_json",
    "dpa_ml_evaluation_v1": "series_key evaluation_scope model_name evaluation_start evaluation_end expected_forecasts valid_forecasts mae rmse mape_pct smape_pct wape_pct bias interval_count hits_80 hits_95",
    "dpa_ml_monthly_v1": "series_key month_key record_type forecast_origin forecast_horizon point_value forecast_status fit_converged lower_80 upper_80 lower_95 upper_95 interval_method calibration_n source_artifact source_file source_sheet",
    "dpa_ml_anomaly_v1": "series_key month_key method temporal_partition status anomaly_score threshold_score direction severity forecast_origin forecast_value transformed_value_log_pct reference_log_pct scaled_mad_log_pct history_n calibration_n explanation",
}
JSON_COLUMNS = {"parameters_json", "diagnostics_json"}


def canonical(value):
    return json.dumps(value, default=str, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def decimal(value):
    if value is None or value == "":
        return None
    with localcontext() as context:
        context.prec = 50
        return FINAL.number(str(value)).quantize(Decimal("1e-18"))


def optional_integer(value):
    return int(value) if value not in (None, "") else None


def optional_date(value):
    return date.fromisoformat(value) if value else None


def checked_hash(name, expected):
    if name != (ML / name).name or len(expected) != 64:
        raise ValueError(f"Invalid manifest link: {name}")
    path = (AUDIT if name.endswith(".md") else ML) / name
    if FINAL.sha(path) != expected:
        raise ValueError(f"Manifest hash mismatch: {name}")


def require_hashes(links, required):
    if not set(required) <= links.keys():
        raise ValueError("Manifest is missing required input or output hashes")
    for name, expected in links.items():
        checked_hash(name, expected)


def load_artifacts():
    registry, selected, _, _, registry_hash = FUTURE.load_inputs()
    future_path = ML / "future_forecast_manifest.json"
    anomaly_path = ML / "anomaly_detection_manifest.json"
    future = json.loads(future_path.read_text(encoding="utf-8"))
    anomaly = json.loads(anomaly_path.read_text(encoding="utf-8"))
    if (future["schema_version"] != 1 or anomaly["schema_version"] != 1
            or future["refit_input_source"] != "LIVE_MYSQL" or future["model_selection_source"] != "LIVE_MYSQL"
            or future["mysql_view"] != VIEW or anomaly["input_source"] != "LIVE_MYSQL"
            or future["registry_sha256"] != registry_hash or future["historical_evaluation_input_sha256"] != registry["input_sha256"]
            or future["forecast_origin"] != str(FUTURE.ORIGIN) or future["target_months"] != list(map(str, FUTURE.TARGETS))
            or future["refit_first_month"] != str(BASE.MONTHS[0]) or future["refit_last_month"] != str(BASE.MONTHS[-1])
            or anomaly["observed_first_month"] != str(BASE.MONTHS[0]) or anomaly["observed_last_month"] != str(BASE.MONTHS[-1])):
        raise ValueError("Unexpected manifest provenance, version or temporal coverage")
    saved_holdout = {row["series_key"]: {"model": row["model"], **{k: v for k, v in row.items() if k.startswith("holdout_")}}
                     for row in selected}
    if future["historical_holdout_evaluation"] != saved_holdout:
        raise ValueError("Future manifest changed the historical holdout evaluation")
    require_hashes(future["output_sha256"], ("future_forecasts.csv", "future_forecast_diagnostics.csv"))
    require_hashes(anomaly["input_sha256"], ("forecast_model_registry.json", "baseline_backtesting.csv",
                   "baseline_predictions.csv", "statistical_backtesting.csv", "statistical_predictions.csv"))
    require_hashes(anomaly["output_sha256"], ("payment_anomaly_scores.csv", "payment_anomaly_events.csv"))
    if anomaly["input_sha256"]["forecast_model_registry.json"] != registry_hash:
        raise ValueError("Anomaly manifest points to a different registry")
    for field, file in (("generator_sha256", "26_generate_future_forecasts.py"),
                        ("shared_fitter_sha256", "24_train_statistical_forecasts.py"),
                        ("shared_baseline_sha256", "23_train_baseline_forecasts.py")):
        if future[field] != FINAL.sha(BASE.ROOT / file):
            raise ValueError(f"Manifest code hash mismatch: {file}")
    if anomaly["detector_sha256"] != FINAL.sha(BASE.ROOT / "27_detect_payment_anomalies.py"):
        raise ValueError("Manifest detector hash mismatch")
    historical = {name: FINAL.read_csv(ML / name) for name in registry["input_sha256"] if name.endswith(".csv")}
    scores, groups, actuals = FINAL.reconcile({name[:-4]: rows for name, rows in historical.items()})
    for row in registry["reconciled_metrics"]:
        expected = scores[row["evaluation"], row["series_key"], row["model"]]
        if expected["complete"] != row["complete"] or any(decimal(expected[k]) != decimal(row[k])
                for k in (*FINAL.SCORES, "bias", "interval_count", "hits_80", "hits_95")):
            raise ValueError("Registry evaluation metrics differ from saved predictions")
    future_rows, diagnostic_rows = [], []
    for name, target in (("future_forecasts.csv", future_rows), ("future_forecast_diagnostics.csv", diagnostic_rows)):
        with (ML / name).open(encoding="utf-8-sig", newline="") as handle:
            target.extend(csv.DictReader(handle))
        if any(row["refit_input_source"] != "LIVE_MYSQL" or row["model_selection_source"] != "LIVE_MYSQL" for row in target):
            raise ValueError(f"{name}: all rows must be LIVE_MYSQL")
    anomaly_rows = FINAL.read_csv(ML / "payment_anomaly_scores.csv")
    with (ML / "payment_anomaly_events.csv").open(encoding="utf-8-sig", newline="") as handle:
        events = list(csv.DictReader(handle))
    if events != [{**row, "event_classification": "STATISTICAL_FLAG_UNCONFIRMED"}
                  for row in anomaly_rows if row["status"] == "FLAGGED"]:
        raise ValueError("Anomaly events do not match flagged score rows")
    provenance = {"registry_sha256": registry_hash, "future_manifest_sha256": FINAL.sha(future_path),
                  "anomaly_manifest_sha256": FINAL.sha(anomaly_path), "source_view": VIEW,
                  "historical_inputs": registry["input_sha256"], "future_inputs": future["output_sha256"],
                  "anomaly_inputs": anomaly["output_sha256"], "future_runtime": future["runtime"],
                  "anomaly_runtime": anomaly["runtime"], "registry_runtime": registry["finalization_runtime"],
                  "limitations": ["Monthly bounds are non-additive", "Anomalies are unconfirmed statistical flags",
                                  "Only April 2025 has holdout one-step residual coverage", "Baseline 95% intervals unsupported",
                                  "Historical diagnostics precede the final refit"]}
    return selected, scores, groups, actuals, future_rows, diagnostic_rows, anomaly_rows, future, anomaly, provenance


def normalize_history(rows):
    train, holdout = BASE.validate_rows([row[:9] for row in rows])
    full = {(key, month): value for key, values in train.items() for month, value in zip(BASE.TRAIN, values)} | holdout
    lineage = {(row[0], row[4]): (row[9], row[10]) for row in rows}
    if any(not file or not sheet for file, sheet in lineage.values()):
        raise ValueError("Actuals must retain source workbook and sheet")
    return train, holdout, full, lineage


def snapshot_history():
    """Reconciled local fixture for offline validation. Apply always reads the target view."""
    rows, _, _ = build_rows()
    history = []
    for values in rows:
        row = dict(zip(FIELDS, values))
        if row["metric_code"] not in ("TXN_VOLUME", "TXN_VALUE"):
            continue
        channel, month = row["product_code"], row["observation_period"]
        metric = row["metric_code"].replace("TXN_", "TRANSACTION_")
        history.append((f"NPCI:{channel}:{metric}", channel, metric, row["normalized_unit"], month,
                        "TRAIN" if month in BASE.TRAIN else "HOLDOUT", row["normalized_value"], "NPCI",
                        row["is_current_partial"], row["source_file"], row["source_sheet"]))
    return history


def timeline_row(row, kind, artifact):
    baseline = row["model"] in BASE.MODELS
    method = (row["interval_method"] if kind == "FUTURE" else None if baseline else "CONDITIONAL_GAUSSIAN")
    point = decimal(row["forecast_value"])
    bounds = [decimal(row.get(f)) for f in ("lower_80", "upper_80", "lower_95", "upper_95")]
    if kind == "FUTURE" or not baseline:
        for index, level in enumerate((80, 95)):
            lo, hi = bounds[index * 2:index * 2 + 2]
            status = row[f"interval_{level}_status"] if kind == "FUTURE" else row["interval_status"]
            if status == "AVAILABLE":
                if lo is None or hi is None or point is None or not lo <= point <= hi or lo >= hi:
                    raise ValueError("Invalid forecast interval")
            elif lo is not None or hi is not None:
                raise ValueError("Unavailable interval unexpectedly contains bounds")
        if bounds[2] is not None and (bounds[0] is None or not bounds[2] <= bounds[0] <= bounds[1] <= bounds[3]):
            raise ValueError("Forecast intervals must be nested")
    status = row.get("forecast_status", row.get("fit_status", "OK"))
    if (point is None) == (status == "OK") or (kind == "FUTURE" and point is not None and point < 0):
        raise ValueError("Invalid point forecast or status")
    converged = {"True": 1, "False": 0, "": None}[row.get("converged", "")]
    return (row["series_key"], optional_date(row["target_month"]), kind, optional_date(row["forecast_origin"]),
            int(row["forecast_horizon"]), point, status, converged, *bounds, method,
            optional_integer(row.get("calibration_errors_at_horizon")), artifact, None, None)


def build_payload(artifacts, history):
    (selected, scores, groups, actuals, future_rows, diagnostics, anomaly_rows, future, anomaly, provenance) = artifacts
    train, holdout, full, lineage = normalize_history(history)
    FINAL.validate_training_reference(train, holdout, actuals)
    for row in selected:
        if FUTURE.history_hash(train[row["series_key"]]) != row["training_sha256"]:
            raise ValueError("Source view training hash differs from the frozen registry")
    canonical_history = "\n".join(f"{key}|{month}|{format(value.normalize(), 'f')}" for (key, month), value in sorted(full.items()))
    if hashlib.sha256(canonical_history.encode()).hexdigest() != anomaly["history_sha256"]:
        raise ValueError("Live history hash differs from anomaly manifest")
    models = {row["series_key"]: row for row in selected}
    future_diag = {row["series_key"]: row for row in diagnostics}
    diag_manifest = {row["series_key"]: row for row in future["refit_diagnostics"]}
    if len(diagnostics) != 6 or len(future["refit_diagnostics"]) != 6 or future_diag.keys() != models.keys() or diag_manifest.keys() != models.keys():
        raise ValueError("Expected one future refit diagnostic per selected model")
    payload = {name: [] for name in TABLES}
    for key, model in models.items():
        refit = future_diag[key]
        if (refit["model"] != model["model"] or json.loads(refit["parameters"]) != model["parameters"]
                or refit["history_sha256"] != FUTURE.history_hash(train[key] + tuple(holdout[key, m] for m in BASE.HOLDOUT))
                or refit["history_sha256"] != diag_manifest[key]["history_sha256"]):
            raise ValueError(f"Refit diagnostic differs from frozen model or observed history: {key}")
        residual = model["residual_diagnostics"]
        # JSON binary doubles are rendered by MySQL at its own precision. Keep the
        # recorded diagnostic numbers as decimal text for exact artifact parity.
        residual_json = {name: str(value) if isinstance(value, float) else value for name, value in residual.items()}
        payload["dpa_ml_series_v1"].append((key, 1, *BASE.SERIES[key], model["model"], canonical(model["parameters"]),
            model["criterion"], optional_date(model["forecast_origin"]), model["prior_baseline"],
            decimal(model["baseline_improvement_pct"]), residual["ljung_box_status"], decimal(residual["ljung_box_p_value"]),
            refit["fit_status"], refit["fit_optimizer"] or None, refit["warning_codes"] or None,
            canonical({"historical_residuals": residual_json, "future_refit": diag_manifest[key]})))
    for (scope, key, model), metrics in sorted(scores.items()):
        records = groups[scope, key, model]
        dates = [record[1] for record in records]
        payload["dpa_ml_evaluation_v1"].append((key, scope, model, min(dates), max(dates), len(records),
            sum(bool(row["forecast_value"]) for *_, row in records), *(decimal(metrics[f]) for f in (*FINAL.SCORES, "bias")),
            *(metrics[f] for f in ("interval_count", "hits_80", "hits_95"))))
    timeline = payload["dpa_ml_monthly_v1"]
    for (key, month), value in sorted(full.items()):
        timeline.append((key, month, "ACTUAL", None, None, decimal(value), None, None, *([None] * 6), VIEW, *lineage[key, month]))
    for key, model in models.items():
        group = "baseline" if model["model"] in BASE.MODELS else "statistical"
        for *_, row in groups["HOLDOUT", key, model["model"]]:
            timeline.append(timeline_row(row, "HOLDOUT", f"{group}_predictions.csv"))
    expected = {(key, str(month), str(h)) for key in models for h, month in enumerate(FUTURE.TARGETS, 1)}
    seen = set()
    for row in future_rows:
        key = row["series_key"]
        index = key, row["target_month"], row["forecast_horizon"]
        if (index not in expected or index in seen or row["forecast_origin"] != str(FUTURE.ORIGIN)
                or row["model"] != models[key]["model"] or json.loads(row["parameters"]) != models[key]["parameters"]
                or tuple(row[f] for f in ("channel_key", "metric_key", "unit")) != BASE.SERIES[key]):
            raise ValueError(f"Invalid future coverage, model or units: {index}")
        seen.add(index)
        timeline.append(timeline_row(row, "FUTURE", "future_forecasts.csv"))
    if seen != expected:
        raise ValueError("Expected all 72 future horizons")
    expected_anomalies = {(key, month, method) for key, month in full for method in ANOMALY.METHODS}
    seen_anomalies = set()
    coverage = Counter()
    for row in anomaly_rows:
        key, month, method = row["series_key"], optional_date(row["target_month"]), row["method"]
        index = key, month, method
        partition = "TRAIN" if month in BASE.TRAIN else "HOLDOUT"
        if (index not in expected_anomalies or index in seen_anomalies or row["partition"] != partition
                or full[key, month] != FINAL.number(row["actual_value"])
                or tuple(row[f] for f in ("channel_key", "metric_key", "unit")) != BASE.SERIES[key]):
            raise ValueError(f"Anomaly actuals, dates or keys disagree: {index}")
        seen_anomalies.add(index)
        coverage[method, partition, row["status"]] += 1
        payload["dpa_ml_anomaly_v1"].append((*index, partition, row["status"], decimal(row["anomaly_score"]),
            decimal(row["threshold"]), row["direction"] or None, row["severity"] or None, optional_date(row["forecast_origin"]),
            *(decimal(row[f]) for f in ("forecast_value", "transformed_value_log_pct", "reference_median_log_pct", "scaled_mad_log_pct")),
            optional_integer(row["history_n"]), optional_integer(row["calibration_n"]), row["explanation"]))
    if seen_anomalies != expected_anomalies or coverage != Counter({(r["method"], r["partition"], r["status"]): r["count"]
                                                                  for r in anomaly["coverage"]}):
        raise ValueError("Anomaly records do not reconcile to manifest coverage")
    return payload, provenance


def read_live_history(cursor):
    cursor.execute(f"""SELECT series_key, channel_key, metric_key, unit, month_key, temporal_partition,
                       actual_value, source_system, is_current_partial, source_file, source_sheet FROM {VIEW}""")
    return cursor.fetchall()


def normalized_rows(rows, columns):
    def normalize(value, column):
        return canonical(json.loads(value)) if column in JSON_COLUMNS else value
    return Counter(tuple(normalize(value, column) for value, column in zip(row, columns)) for row in rows)


def import_release(connection, artifacts):
    # Lock the release row before testing or inserting children. DML and parity checks share one transaction.
    connection.start_transaction(consistent_snapshot=True, isolation_level="REPEATABLE READ")
    try:
        with connection.cursor() as cursor:
            payload, provenance = build_payload(artifacts, read_live_history(cursor))
            release_sha = digest({"provenance": provenance, "rows": {k: sorted(v, key=canonical) for k, v in payload.items()}})
            cursor.execute("""INSERT INTO dpa_ml_release_v1
                (release_id, model_version, release_sha256, source_system, provenance) VALUES (1,%s,%s,'LIVE_MYSQL',%s)
                ON DUPLICATE KEY UPDATE release_id=release_id""",
                (provenance["registry_sha256"], release_sha, canonical(provenance)))
            inserted = cursor.rowcount == 1
            cursor.execute("SELECT release_sha256, model_version, source_system, provenance FROM dpa_ml_release_v1 WHERE release_id=1 FOR UPDATE")
            stored_sha, version, source, saved_provenance = cursor.fetchone()
            if (stored_sha != release_sha or version != provenance["registry_sha256"] or source != "LIVE_MYSQL"
                    or canonical(json.loads(saved_provenance)) != canonical(provenance)):
                raise ValueError("A different immutable Dashboard 09 v1 release is already installed")
            for name, fields in TABLES.items():
                columns = fields.split()
                rows = payload[name]
                if inserted:
                    cursor.executemany(f"INSERT INTO {name} ({', '.join(columns)}) VALUES ({', '.join(['%s'] * len(columns))})", rows)
                cursor.execute(f"SELECT {', '.join(columns)} FROM {name} FOR UPDATE")
                stored = normalized_rows(cursor.fetchall(), columns)
                wanted = normalized_rows(rows, columns)
                if stored != wanted:
                    missing, extra = wanted - stored, stored - wanted
                    first = next(iter(missing), ())
                    other = next((row for row in extra if row[0] == first[0]), ()) if first else ()
                    fields = [column for column, expected, actual in zip(columns, first, other) if expected != actual]
                    raise ValueError(f"Imported rows disagree with the immutable release: {name} "
                                     f"({missing.total()} missing, {extra.total()} extra, differing fields {fields})")
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    return "IMPORTED" if inserted else "UNCHANGED"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Import into the explicitly configured MySQL database.")
    parser.add_argument("--prompt-password", action="store_true", help="Read an apply password using hidden input.")
    parser.add_argument("--port", type=int, help="Explicit MySQL TCP port for apply.")
    args = parser.parse_args()
    if args.apply and args.port is None:
        parser.error("--apply requires --port to identify the target explicitly")
    if not args.apply and (args.prompt_password or args.port is not None):
        parser.error("--prompt-password and --port require --apply")
    try:
        artifacts = load_artifacts()
        if not args.apply:
            payload, _ = build_payload(artifacts, snapshot_history())
            print("PASS: LIVE_MYSQL artifacts and local history reconciled. No database connection.")
            print({name: len(rows) for name, rows in payload.items()})
            return 0
        password = os.getenv("MYSQL_PASSWORD")
        if args.prompt_password:
            with BASE.warnings.catch_warnings():
                BASE.warnings.simplefilter("error", BASE.getpass.GetPassWarning)
                password = BASE.getpass.getpass("MySQL password (input hidden): ")
        with mysql.connector.connect(host=os.getenv("MYSQL_HOST", "127.0.0.1"), port=args.port,
                                     user=os.getenv("MYSQL_USER", "root"), password=password, database=BASE.DB_NAME,
                                     connection_timeout=10) as connection:
            print(import_release(connection, artifacts))
    except mysql.connector.Error as error:
        parser.exit(1, f"MySQL import failed (error {error.errno}): {error.msg}\n")
    except (ValueError, OSError, KeyError, InvalidOperation, EOFError, BASE.getpass.GetPassWarning) as error:
        parser.exit(1, f"Dashboard 09 preflight/import failed: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
