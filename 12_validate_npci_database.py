"""Consolidated read-only post-import validation for the NPCI MySQL reporting layer."""
import getpass
import json
import os
from datetime import datetime
from pathlib import Path

import mysql.connector

ROOT = Path(__file__).resolve().parent
DB = "india_digital_payments_db"
VIEWS = {
    "vw_npci_source_lineage_v1": 660,
    "vw_npci_metric_profile_v1": 660,
    "vw_npci_month_profile_v1": 180,
    "vw_npci_unresolved_metrics_v1": 0,
    "vw_npci_trusted_metrics_v1": 660,
    "vw_npci_monthly_fact_v1": 180,
    "vw_npci_monthly_analytics_v1": 180,
    "vw_npci_market_share_v1": 180,
}


def main():
    password = os.getenv("MYSQL_PASSWORD")
    if password is None:
        password = getpass.getpass("MySQL password (input hidden): ")
    conn = mysql.connector.connect(host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")), user=os.getenv("MYSQL_USER", "root"),
        password=password, database=DB, connection_timeout=10)
    cur = conn.cursor(dictionary=True)
    checks = {}
    try:
        cur.execute("START TRANSACTION READ ONLY")
        cur.execute("SELECT VERSION() AS version, @@SESSION.sql_mode AS sql_mode")
        server = cur.fetchone()
        if not str(server["version"]).startswith("8."):
            raise RuntimeError(f"MySQL 8 required; found {server['version']}.")
        cur.execute("SELECT TABLE_NAME,TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (%s)",
                    (DB, "npci_monthly_observation_raw"))
        raw_obj = cur.fetchone()
        if not raw_obj or raw_obj["TABLE_TYPE"] != "BASE TABLE":
            raise RuntimeError("NPCI raw metric table is missing or not a base table.")
        cur.execute("SELECT TABLE_NAME,TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (" + ",".join(["%s"]*len(VIEWS)) + ")", (DB, *VIEWS))
        view_objects = {r["TABLE_NAME"]: r["TABLE_TYPE"] for r in cur.fetchall()}
        if view_objects != {v: "VIEW" for v in VIEWS}:
            raise RuntimeError(f"NPCI view inventory mismatch: {view_objects}")

        cur.execute("SELECT COUNT(*) AS n FROM npci_monthly_observation_raw")
        checks["raw_metric_rows"] = cur.fetchone()["n"]
        cur.execute("SELECT value_status,COUNT(*) AS n FROM npci_monthly_observation_raw GROUP BY value_status")
        status_counts = {r["value_status"]: r["n"] for r in cur.fetchall()}
        checks["valid_rows"] = status_counts.get("VALID", 0)
        checks["null_metric_cells"] = status_counts.get("MISSING", 0)
        cur.execute("SELECT COUNT(*) AS n FROM npci_monthly_observation_raw WHERE value_status='MISSING' AND (normalized_value IS NOT NULL OR metric_code<>'ANNUAL_PASS_VOLUME')")
        checks["invalid_missing_rows"] = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM npci_monthly_observation_raw WHERE value_status='VALID' AND normalized_value IS NULL")
        checks["valid_rows_without_value"] = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM (SELECT observation_key FROM npci_monthly_observation_raw GROUP BY observation_key HAVING COUNT(*)>1) d")
        checks["duplicate_observation_keys"] = cur.fetchone()["n"]
        cur.execute("""SELECT COUNT(*) AS n FROM npci_monthly_observation_raw
            WHERE source_file='' OR source_sheet='' OR source_row=0 OR source_month_label=''
               OR source_dataset_sha256='' OR source_metric_label='' OR normalized_unit=''
               OR (metric_code<>'BANKS_LIVE' AND source_unit='')""")
        checks["missing_source_metadata"] = cur.fetchone()["n"]
        cur.execute("""SELECT COUNT(*) AS n FROM npci_monthly_observation_raw
            WHERE value_status='VALID' AND normalized_value <>
              CASE WHEN source_unit=normalized_unit THEN CAST(REPLACE(TRIM(source_value_raw),',','') AS DECIMAL(30,12))
                   WHEN source_unit='lakh' AND normalized_unit='million' THEN CAST(REPLACE(TRIM(source_value_raw),',','') AS DECIMAL(30,12))*0.1
                   WHEN source_unit='lakh' AND normalized_unit='crore' THEN CAST(REPLACE(TRIM(source_value_raw),',','') AS DECIMAL(30,12))*0.01
                   ELSE normalized_value END""")
        checks["raw_to_normalized_mismatches"] = cur.fetchone()["n"]
        cur.execute("SELECT NUMERIC_PRECISION,NUMERIC_SCALE FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=%s AND TABLE_NAME='npci_monthly_observation_raw' AND COLUMN_NAME='normalized_value'", (DB,))
        decimal_type = cur.fetchone()
        checks["normalized_decimal_type"] = f"DECIMAL({decimal_type['NUMERIC_PRECISION']},{decimal_type['NUMERIC_SCALE']})" if decimal_type else "MISSING"

        cur.execute("SELECT product_code,COUNT(*) AS n,MIN(observation_period) AS first_period,MAX(observation_period) AS last_period,COUNT(DISTINCT observation_period) AS distinct_periods FROM vw_npci_monthly_fact_v1 GROUP BY product_code")
        coverage = {r["product_code"]: {"rows": r["n"], "distinct_periods": r["distinct_periods"],
                    "first_period": str(r["first_period"]), "last_period": str(r["last_period"])} for r in cur.fetchall()}
        expected_coverage = {p: {"rows": 60, "distinct_periods": 60, "first_period": "2021-04-01", "last_period": "2026-03-01"}
                             for p in ("UPI", "IMPS", "NETC")}
        checks["product_period_coverage"] = coverage
        checks["product_period_coverage_pass"] = coverage == expected_coverage
        cur.execute("SELECT COUNT(*) AS n FROM vw_npci_metric_profile_v1 WHERE candidate_rows<>1 OR resolution_status<>'UNIQUE'")
        checks["duplicate_or_unresolved_metric_groups"] = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM vw_npci_month_profile_v1 WHERE metric_groups<>expected_metric_groups OR unresolved_metric_groups<>0")
        checks["incomplete_product_months"] = cur.fetchone()["n"]
        for view, expected in VIEWS.items():
            cur.execute(f"SELECT COUNT(*) AS n FROM `{view}`")
            checks[f"rows:{view}"] = cur.fetchone()["n"]
            if checks[f"rows:{view}"] != expected:
                raise RuntimeError(f"{view}: {checks[f'rows:{view}']} rows; expected {expected}.")
        cur.execute("SELECT COUNT(*) AS n FROM vw_npci_monthly_analytics_v1 WHERE observation_period>'2021-04-01' AND (volume_mom_pct IS NULL OR value_mom_pct IS NULL)")
        checks["missing_mom_values_after_first_month"] = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM vw_npci_monthly_analytics_v1 WHERE observation_period>='2022-04-01' AND (volume_yoy_pct IS NULL OR value_yoy_pct IS NULL)")
        checks["missing_yoy_values_after_first_year"] = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM vw_npci_monthly_analytics_v1 WHERE average_transaction_value_rs IS NULL OR ABS(average_transaction_value_rs-(transaction_value_cr*10/transaction_volume_mn))>0.0000000001")
        checks["average_transaction_value_errors"] = cur.fetchone()["n"]
        cur.execute("SELECT COUNT(*) AS n FROM (SELECT observation_period FROM vw_npci_market_share_v1 GROUP BY observation_period HAVING COUNT(volume_share_pct)<>3 OR COUNT(value_share_pct)<>3 OR ABS(SUM(volume_share_pct)-100)>0.0000001 OR ABS(SUM(value_share_pct)-100)>0.0000001) d")
        checks["invalid_channel_share_months"] = cur.fetchone()["n"]

        scalar_expectations = {
            "raw_metric_rows": 660, "valid_rows": 608, "null_metric_cells": 52,
            "invalid_missing_rows": 0, "valid_rows_without_value": 0,
            "duplicate_observation_keys": 0, "missing_source_metadata": 0,
            "raw_to_normalized_mismatches": 0, "normalized_decimal_type": "DECIMAL(30,12)",
            "duplicate_or_unresolved_metric_groups": 0, "incomplete_product_months": 0,
            "missing_mom_values_after_first_month": 0, "missing_yoy_values_after_first_year": 0,
            "average_transaction_value_errors": 0, "invalid_channel_share_months": 0,
        }
        failures = {k: {"observed": checks.get(k), "expected": v} for k, v in scalar_expectations.items() if checks.get(k) != v}
        if not checks["product_period_coverage_pass"]:
            failures["product_period_coverage"] = {"observed": coverage, "expected": expected_coverage}
        for view, expected in VIEWS.items():
            if checks[f"rows:{view}"] != expected:
                failures[f"rows:{view}"] = {"observed": checks[f"rows:{view}"], "expected": expected}
        result = {"status": "PASS" if not failures else "FAIL", "database": DB,
                  "server_version": server["version"], "only_full_group_by": "ONLY_FULL_GROUP_BY" in server["sql_mode"],
                  "checks": checks, "failures": failures, "validated_at": datetime.now().isoformat(timespec="seconds")}
        conn.rollback()
        out = ROOT / "outputs/audit/npci_post_import_validation.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(result, indent=2, default=str) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2, default=str))
        print(f"Read-only validation report: {out.relative_to(ROOT)}")
        return 0 if not failures else 1
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    raise SystemExit(main())
