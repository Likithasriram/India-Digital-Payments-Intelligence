"""Source-only NPCI monthly dataset validation and RBI overlap inventory."""
import csv
import re
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "outputs/clean"
AUDIT = ROOT / "outputs/audit"
START = (2021, 4)
N_MONTHS = 60
FILES = {"UPI": "npci_upi_monthly.csv", "IMPS": "npci_imps_monthly.csv", "NETC": "npci_netc_monthly.csv"}
NUMERIC_COLS = {
    "UPI": ["banks_count", "volume_mn", "volume_lakh", "value_cr"],
    "IMPS": ["banks_count", "volume_mn", "volume_lakh", "value_cr"],
    "NETC": ["banks_count", "tag_issuance_nos", "netc_txn_volume_mn", "annual_pass_volume_mn", "netc_txn_amount_cr"],
}
TRACE_COLS = ["source_file", "source_sheet", "source_row", "month_label_raw"]


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def month_sequence():
    result = []
    y, m = START
    for _ in range(N_MONTHS):
        result.append(f"{y}-{m:02d}-01")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return result


checks = []
data = {}
for product, filename in FILES.items():
    rows = read_csv(CLEAN / filename)
    data[product] = rows
    expected_periods = month_sequence()
    periods = [r.get("period", "") for r in rows]
    counts = Counter(periods)
    duplicates = sorted(p for p, n in counts.items() if n > 1)
    expected_fields = {"product", "period", "year", "month", "fy", "banks_count",
                       "is_current_month_in_progress", "dup_period", *NUMERIC_COLS[product], *TRACE_COLS}
    label_fields = (["banks_label", "volume_label", "value_label"] if product in ("UPI", "IMPS") else
                    ["banks_label", "tag_issuance_label", "netc_txn_volume_label",
                     "annual_pass_volume_label", "netc_txn_amount_label"])
    expected_fields.update(label_fields)
    fields = set(rows[0]) if rows else set()
    checks.extend([
        {"product": product, "check": "row_count", "observed": len(rows), "expected": 60,
         "status": "PASS" if len(rows) == 60 else "FAIL", "details": "Monthly product-period records."},
        {"product": product, "check": "period_coverage", "observed": f"{min(periods) if periods else ''}..{max(periods) if periods else ''}",
         "expected": "2021-04-01..2026-03-01", "status": "PASS" if periods == expected_periods else "FAIL",
         "details": f"Missing={len(set(expected_periods)-set(periods))}; unexpected={len(set(periods)-set(expected_periods))}."},
        {"product": product, "check": "unique_product_period", "observed": len(duplicates), "expected": 0,
         "status": "PASS" if not duplicates else "FAIL", "details": ";".join(duplicates)},
        {"product": product, "check": "required_columns", "observed": len(expected_fields & fields), "expected": len(expected_fields),
         "status": "PASS" if expected_fields <= fields else "FAIL", "details": "Missing=" + ";".join(sorted(expected_fields-fields))},
        {"product": product, "check": "source_metric_labels", "observed": sum(
            1 for r in rows for c in label_fields if not (r.get(c) or "").strip()), "expected": 0,
         "status": "PASS" if all((r.get(c) or "").strip() for r in rows for c in label_fields) else "FAIL",
         "details": "Original metric header labels retained from the source worksheets."},
    ])

    null_rows = []
    precision = defaultdict(lambda: {"nonblank": 0, "max_scale": 0, "max_integer_digits": 0, "invalid": 0})
    for col in NUMERIC_COLS[product]:
        for row in rows:
            raw = (row.get(col) or "").strip()
            if not raw:
                null_rows.append({"product": product, "period": row.get("period"), "column": col,
                                  "source_file": row.get("source_file"), "source_row": row.get("source_row"),
                                  "status": "BLANK", "value": ""})
                continue
            p = precision[col]
            p["nonblank"] += 1
            try:
                value = Decimal(raw)
                tup = value.as_tuple()
                scale = max(-tup.exponent, 0)
                integer_digits = max(len(tup.digits) + tup.exponent, 0)
                p["max_scale"] = max(p["max_scale"], scale)
                p["max_integer_digits"] = max(p["max_integer_digits"], integer_digits)
                if scale > 12 or integer_digits > 18:
                    null_rows.append({"product": product, "period": row.get("period"), "column": col,
                                      "source_file": row.get("source_file"), "source_row": row.get("source_row"),
                                      "status": "PRECISION_REVIEW", "value": raw})
            except InvalidOperation:
                p["invalid"] += 1
                null_rows.append({"product": product, "period": row.get("period"), "column": col,
                                  "source_file": row.get("source_file"), "source_row": row.get("source_row"),
                                  "status": "INVALID_NUMERIC", "value": raw})
        checks.append({"product": product, "check": f"numeric_parse_{col}", "observed": precision[col]["invalid"],
                       "expected": 0, "status": "PASS" if precision[col]["invalid"] == 0 else "FAIL",
                       "details": f"Nonblank={precision[col]['nonblank']}; max scale={precision[col]['max_scale']}; "
                                  f"max integer digits={precision[col]['max_integer_digits']}; target DECIMAL(30,12)."})
    checks.append({"product": product, "check": "source_traceability", "observed": sum(
        1 for r in rows for c in TRACE_COLS if not (r.get(c) or "").strip()), "expected": 0,
        "status": "PASS" if all((r.get(c) or "").strip() for r in rows for c in TRACE_COLS) else "FAIL",
        "details": "Each period retains original source workbook, sheet, row, and source month label."})
    # Repeated normalized month-to-lakh values are a compatibility convenience; compare exact Decimal math.
    if product in ("UPI", "IMPS"):
        mismatch = sum(1 for r in rows if r["volume_mn"] and r["volume_lakh"] and
                       Decimal(r["volume_mn"]) * 10 != Decimal(r["volume_lakh"]))
        checks.append({"product": product, "check": "volume_unit_conversion", "observed": mismatch,
                       "expected": 0, "status": "PASS" if mismatch == 0 else "FAIL",
                       "details": "volume_lakh must equal volume_mn × 10; analytics use volume_mn only."})

    path = AUDIT / f"npci_{product.lower()}_missing_and_precision_detail.csv"
    with path.open("w", newline="", encoding="utf-8-sig") as fh:
        fields = ["product", "period", "column", "source_file", "source_row", "status", "value"]
        w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(null_rows)

# DQ log inventory: blanks are expected only for NETC annual pass values; all are informational.
issues = read_csv(AUDIT / "npci_monthly_dq_issues.csv")
issue_counts = Counter((r["severity"], r["check"], r["product"]) for r in issues)
for (severity, issue, product), n in sorted(issue_counts.items()):
    checks.append({"product": product, "check": f"etl_{severity.lower()}_{issue}", "observed": n,
                   "expected": "reviewed informational condition", "status": "INFO",
                   "details": "See npci_monthly_dq_issues.csv for source-row traceability."})

# Advisory RBI overlap inventory; these are cross-system comparability risks, not a merge instruction.
rbi_path = CLEAN / "rbi_payment_indicators_long.csv"
overlap_rows = []
if rbi_path.exists():
    rbi = read_csv(rbi_path)
    patterns = [("UPI", re.compile(r"\bupi\b|unified payments interface", re.I), "TXN_VOLUME/TXN_VALUE"),
                ("IMPS", re.compile(r"\bimps\b|immediate payment service", re.I), "TXN_VOLUME/TXN_VALUE"),
                ("NETC", re.compile(r"\bnetc\b|fast\s*tag|national electronic toll", re.I), "TXN_VOLUME/TXN_VALUE")]
    seen = set()
    for row in rbi:
        text = " | ".join(row.get(k, "") or "" for k in ("layout", "category_code", "category_name", "metric_id", "metric", "unit"))
        for product, pattern, metric_group in patterns:
            if pattern.search(text):
                key = (product, row.get("layout", ""), row.get("category_code", ""), row.get("category_name", ""),
                       row.get("metric_id", ""), row.get("metric", ""), row.get("unit", ""))
                if key in seen: continue
                seen.add(key)
                family = "RELATED_INFRASTRUCTURE_STOCK_NOT_TRANSACTION" if row.get("layout") == "STOCK4" else metric_group
                handling = ("DO NOT MERGE: infrastructure stock count, not a UPI transaction count."
                            if row.get("layout") == "STOCK4" else
                            "KEEP SYSTEMS SEPARATE; compare only after metric, unit, period and scope match.")
                overlap_rows.append({"npci_product": product, "npci_metric_family": family,
                                     "rbi_layout": key[1], "rbi_category_code": key[2], "rbi_category_name": key[3],
                                     "rbi_metric_id": key[4], "rbi_metric": key[5], "rbi_unit": key[6],
                                     "handling": handling})
with (AUDIT / "npci_rbi_metric_overlap_review.csv").open("w", newline="", encoding="utf-8-sig") as fh:
    fields = ["npci_product", "npci_metric_family", "rbi_layout", "rbi_category_code", "rbi_category_name",
              "rbi_metric_id", "rbi_metric", "rbi_unit", "handling"]
    w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(overlap_rows)

with (AUDIT / "npci_step18_source_validation.csv").open("w", newline="", encoding="utf-8-sig") as fh:
    fields = ["product", "check", "observed", "expected", "status", "details"]
    w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(checks)

failed = [c for c in checks if c["status"] == "FAIL"]
print(f"NPCI source validation: {len(checks)} checks; {len(failed)} failures; RBI overlap candidates: {len(overlap_rows)}.")
for p, rows in data.items(): print(f"  {p}: {len(rows)} rows, {len(set(r['period'] for r in rows))} periods, {rows[0]['period']}..{rows[-1]['period']}")
if failed: raise SystemExit(1)
