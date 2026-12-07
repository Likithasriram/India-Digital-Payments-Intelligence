"""Idempotent secure NPCI CSV-to-MySQL bulk loader for v1."""
import argparse
import csv
import getpass
import hashlib
import json
import os
import re
import sys
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_NAME = "india_digital_payments_db"
AUDIT = ROOT / "outputs/audit"
DATASETS = {"UPI": ROOT / "outputs/clean/npci_upi_monthly.csv",
            "IMPS": ROOT / "outputs/clean/npci_imps_monthly.csv",
            "NETC": ROOT / "outputs/clean/npci_netc_monthly.csv"}
EXPECTED_PERIODS = []
y, m = 2021, 4
for _ in range(60):
    EXPECTED_PERIODS.append(f"{y}-{m:02d}-01")
    y, m = (y + 1, 1) if m == 12 else (y, m + 1)

FIELDS = ["observation_key", "product_code", "observation_period", "calendar_year", "calendar_month",
          "fiscal_year", "fiscal_year_start", "fiscal_month_no", "metric_code", "source_metric_label",
          "measurement_basis", "source_unit", "normalized_unit", "source_value_raw", "normalized_value",
          "value_status", "source_month_label", "source_file", "source_sheet", "source_row",
          "source_dataset_sha256", "is_current_partial"]


def decimal_value(value):
    value = (value or "").strip()
    if not value:
        return None
    try:
        d = Decimal(value.replace(",", ""))
    except InvalidOperation as exc:
        raise ValueError(f"Non-numeric standardized source value: {value!r}") from exc
    if not d.is_finite() or max(-d.as_tuple().exponent, 0) > 12:
        raise ValueError(f"Value exceeds DECIMAL(30,12) precision: {value!r}")
    return d


UNIT_CONVERSIONS = {("", "banks"): Decimal(1), ("million", "million"): Decimal(1),
    ("lakh", "million"): Decimal("0.1"), ("crore", "crore"): Decimal(1),
    ("lakh", "crore"): Decimal("0.01"), ("nos", "nos"): Decimal(1)}


def metric_cells(product, row):
    common = []
    banks_label = row["banks_label"]
    banks_unit = row.get("banks_source_unit", "")
    bank_raw_col = "banks_raw" if "banks_raw" in row else "banks_count"
    common.append(("BANKS_LIVE", banks_label, "STOCK_SNAPSHOT", banks_unit, "banks", bank_raw_col, "banks_count"))
    if product in ("UPI", "IMPS"):
        common.extend([
            ("TXN_VOLUME", row.get("volume_label", "Volume (In Mn.)"), "MONTHLY_FLOW",
             row.get("volume_source_unit", "million"), "million", "volume_raw", "volume_mn"),
            ("TXN_VALUE", row.get("value_label", "Value (In Cr.)"), "MONTHLY_FLOW",
             row.get("value_source_unit", "crore"), "crore", "value_raw", "value_cr"),
        ])
    else:
        common.extend([
            ("TAG_ISSUANCE", row.get("tag_issuance_label", "Tag Issuance (In Nos. BTD)"), "FY_TO_DATE",
             row.get("tag_issuance_source_unit", "nos"), "nos", "tag_issuance_raw", "tag_issuance_nos"),
            ("TXN_VOLUME", row.get("netc_txn_volume_label", "NETC Volume (Toll + Parking) (In Mn.) MTD"), "MONTH_TO_DATE",
             row.get("netc_txn_volume_source_unit", "million"), "million", "netc_txn_volume_raw", "netc_txn_volume_mn"),
            ("ANNUAL_PASS_VOLUME", row.get("annual_pass_volume_label", "Annual Pass Volume (In Mn.)"), "UNSPECIFIED",
             row.get("annual_pass_source_unit", "million"), "million", "annual_pass_raw", "annual_pass_volume_mn"),
            ("TXN_VALUE", row.get("netc_txn_amount_label", "Amount (In Cr) MTD"), "MONTH_TO_DATE",
             row.get("netc_txn_amount_source_unit", "crore"), "crore", "netc_txn_amount_raw", "netc_txn_amount_cr"),
        ])
    return common


def build_rows():
    all_rows = []
    product_counts = {}
    key_seen = set()
    missing_count = 0
    for product, path in DATASETS.items():
        if not path.is_file():
            raise FileNotFoundError(f"Clean dataset missing: {path}")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        with path.open(encoding="utf-8-sig", newline="") as fh:
            records = list(csv.DictReader(fh))
        periods = [r["period"] for r in records]
        if periods != EXPECTED_PERIODS:
            raise ValueError(f"{product}: expected exactly 60 continuous monthly rows; got {len(periods)} records.")
        if len(set(periods)) != len(periods):
            raise ValueError(f"{product}: duplicate business period found.")
        product_counts[product] = len(records)
        for row in records:
            if row.get("product") != product:
                raise ValueError(f"Dataset product column mismatch in {path.name}.")
            period = date.fromisoformat(row["period"])
            for metric, label, basis, source_unit, normalized_unit, raw_col, norm_col in metric_cells(product, row):
                if not (label or "").strip():
                    raise ValueError(f"Missing source metric header label at {product} {row['period']} {metric}.")
                source_key = "\x1f".join((product, row["period"], metric, row["source_file"], row["source_sheet"], row["source_row"]))
                observation_key = hashlib.sha256(source_key.encode("utf-8")).hexdigest()
                if observation_key in key_seen:
                    raise ValueError(f"Duplicate source lineage key: {source_key}")
                key_seen.add(observation_key)
                source_raw = (row.get(raw_col) or "").strip()
                normalized = decimal_value(row.get(norm_col))
                if bool(source_raw) != (normalized is not None):
                    raise ValueError(f"Raw/normalized missingness differs at {product} {row['period']} {metric}.")
                if source_raw:
                    raw_numeric = decimal_value(source_raw)
                    multiplier = UNIT_CONVERSIONS.get((source_unit, normalized_unit))
                    if multiplier is None:
                        raise ValueError(f"Unresolved source-unit conversion {source_unit!r} to {normalized_unit!r} at {product} {row['period']} {metric}.")
                    if raw_numeric * multiplier != normalized:
                        raise ValueError(f"Raw/normalized numeric mismatch at {product} {row['period']} {metric}: {source_raw} {source_unit} vs {normalized} {normalized_unit}.")
                else:
                    missing_count += 1
                fy_start = int(row["fy_start_year"])
                all_rows.append((observation_key, product, period, int(row["year"]), int(row["month"]),
                                 row["fy"], fy_start, int(row["fy_month_no"]), metric, label, basis,
                                 source_unit, normalized_unit, source_raw or None, normalized,
                                 "VALID" if normalized is not None else "MISSING", row["month_label_raw"],
                                 row["source_file"], row["source_sheet"], int(row["source_row"]), digest,
                                 1 if row["is_current_month_in_progress"].upper() == "TRUE" else 0))
    if product_counts != {"UPI": 60, "IMPS": 60, "NETC": 60}:
        raise ValueError(f"Unexpected product row counts: {product_counts}")
    if len(all_rows) != 660 or missing_count != 52:
        raise ValueError(f"Unexpected metric-cell/missing counts: cells={len(all_rows)}, missing={missing_count}.")
    # Reject ETL error conditions before any database write.
    issue_path = AUDIT / "npci_monthly_dq_issues.csv"
    with issue_path.open(encoding="utf-8-sig", newline="") as fh:
        errors = [r for r in csv.DictReader(fh) if r["severity"] == "ERROR"]
    if errors:
        raise ValueError(f"ETL DQ report contains {len(errors)} ERROR rows; see {issue_path.name}.")
    return all_rows, product_counts, missing_count


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check-only", action="store_true", help="Validate files and planned rows without connecting to MySQL.")
    ap.add_argument("--apply", action="store_true", help="Upsert NPCI metric cells into the deployed v1 table.")
    args = ap.parse_args()
    if args.check_only == args.apply:
        ap.error("Choose exactly one of --check-only or --apply.")
    rows, product_counts, missing_count = build_rows()
    print(f"Source preflight PASS: {product_counts}; metric cells={len(rows)}; blank metric cells={missing_count}.")
    if args.check_only:
        print("No database connection or write performed.")
        return 0
    try:
        import mysql.connector
    except ImportError as exc:
        raise RuntimeError("Install mysql-connector-python in the active Python environment.") from exc
    password = os.getenv("MYSQL_PASSWORD") or getpass.getpass("MySQL password (input hidden): ")
    conn = mysql.connector.connect(host=os.getenv("MYSQL_HOST", "127.0.0.1"),
                                   port=int(os.getenv("MYSQL_PORT", "3306")),
                                   user=os.getenv("MYSQL_USER", "root"), password=password,
                                   database=DB_NAME, connection_timeout=10)
    cur = conn.cursor()
    try:
        cur.execute("SELECT TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME='npci_monthly_observation_raw'", (DB_NAME,))
        result = cur.fetchone()
        if not result or result[0] != "BASE TABLE":
            raise RuntimeError("NPCI v1 raw table is missing. Deploy the versioned migration first.")
        if input("Type IMPORT NPCI MONTHLY V1 to upsert the 660 traceable metric cells: ").strip() != "IMPORT NPCI MONTHLY V1":
            print("Confirmation did not match; no DML executed.")
            return 2
        col_sql = ",".join(f"`{c}`" for c in FIELDS)
        placeholders = ",".join(["%s"] * len(FIELDS))
        updates = ",".join(f"`{c}`=new.`{c}`" for c in FIELDS if c != "observation_key")
        sql = f"INSERT INTO npci_monthly_observation_raw ({col_sql}) VALUES ({placeholders}) AS new ON DUPLICATE KEY UPDATE {updates}"
        cur.executemany(sql, rows)
        cur.execute("SELECT COUNT(*) FROM npci_monthly_observation_raw")
        final_rows = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM npci_monthly_observation_raw WHERE value_status='MISSING'")
        final_missing = cur.fetchone()[0]
        if final_rows != 660 or final_missing != 52:
            raise RuntimeError(f"Post-import counts mismatch: rows={final_rows}; blanks={final_missing}.")
        conn.commit()
        report = {"status": "PASS", "rows_upserted": len(rows), "raw_rows": final_rows,
                  "missing_metric_cells": final_missing, "source_product_month_rows": product_counts,
                  "idempotency_key": "sha256(product,period,metric,source_file,sheet,row)"}
        out = AUDIT / "npci_mysql_import_last_run.json"
        out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(f"NPCI import PASS: {report}; report={out.relative_to(ROOT)}")
        return 0
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close(); conn.close()


if __name__ == "__main__":
    raise SystemExit(main())
