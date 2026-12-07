"""Read-only validation and conflict reporting for the RBI MySQL load.

Default mode connects read-only to the local MySQL database, prompting with getpass
when MYSQL_PASSWORD is unset. --source-only validates the ETL CSV snapshot and writes
lineage-rich conflict reports without connecting to MySQL.
"""
import argparse
import csv
import getpass
import os
import sys
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP, localcontext
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CSV_PATH = ROOT / "outputs" / "clean" / "rbi_payment_indicators_long.csv"
AUDIT = ROOT / "outputs" / "audit"
DB_NAME = "india_digital_payments_db"
TABLE_NAME = "rbi_payment_indicators_raw"
VIEW_NAME = "vw_rbi_numeric"

CONFLICT_DETAIL_FIELDS = ["canonical_observation_key", "source_file", "source_sheet", "source_row",
    "reporting_period", "observation_period", "layout", "part_id", "section_label", "category_code",
    "category_name", "metric_id", "metric", "unit", "value", "value_raw", "value_status",
    "release_revised", "file_flags", "observation_key"]
CONFLICT_SUMMARY_FIELDS = ["canonical_observation_key", "layout", "metric_id", "metric", "unit",
    "source_rows", "distinct_values", "values", "source_files", "reporting_periods", "release_revised_values"]
DUP_FIELDS = ["canonical_observation_key", "layout", "metric_id", "metric", "unit", "copy_count",
    "distinct_values", "value_consensus", "values", "source_files", "reporting_periods", "revision_flags"]
KEY_REVIEW_FIELDS = ["candidate_key", "key_origin", "layout", "metric_id", "metric", "unit",
    "source_rows", "distinct_values", "value_consensus", "values", "source_files", "reporting_periods"]
SUMMARY_FIELDS = ["check", "observed", "expected", "status", "details"]
PRECISION_FIELDS = ["check", "observed", "details"]


def write_csv(name, rows, fields):
    path = AUDIT / name
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore", restval="")
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(path)
    return path


def read_source():
    if not CSV_PATH.is_file():
        raise FileNotFoundError(f"ETL CSV not found: {CSV_PATH}")
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def source_groups(rows):
    grouped = defaultdict(list)
    for row in rows:
        key = (row.get("canonical_observation_key") or "").strip()
        if key:
            grouped[key].append(row)
    return grouped


def distinct_values(records):
    # Numeric equality is evaluated at the database view's DECIMAL(30,18) scale.
    # Missing-versus-reported remains a conflict class.
    values = set()
    for r in records:
        raw = (r.get("value") or "").strip()
        if not raw:
            values.add("<NULL>")
            continue
        try:
            with localcontext() as ctx:
                ctx.prec = 80
                values.add(str(Decimal(raw).quantize(Decimal("0.000000000000000001"), rounding=ROUND_HALF_UP)))
        except Exception:
            values.add("RAW:" + raw)
    return values


def source_precision_profile(rows):
    """Measure scale loss and numeric range from already normalized ETL values."""
    valid = [r for r in rows if r.get("value_status") in ("ok", "text_ok") and r.get("value", "")]
    counts = Counter()
    max_abs = Decimal(0)
    max_integer_digits = 0
    max_fractional_digits = 0
    out_of_decimal_30_18 = 0
    with localcontext() as ctx:
        ctx.prec = 80
        for row in valid:
            value = Decimal(row["value"])
            rounded = {scale: value.quantize(Decimal(1).scaleb(-scale), rounding=ROUND_HALF_UP)
                       for scale in (6, 12, 18)}
            counts["scale_6_vs_12"] += rounded[6] != rounded[12]
            counts["scale_6_vs_18"] += rounded[6] != rounded[18]
            counts["scale_12_vs_18"] += rounded[12] != rounded[18]
            int_digits = len(str(abs(value).to_integral_value(rounding="ROUND_DOWN")))
            frac_digits = max(0, -value.as_tuple().exponent)
            max_integer_digits = max(max_integer_digits, int_digits)
            max_fractional_digits = max(max_fractional_digits, frac_digits)
            max_abs = max(max_abs, abs(value))
            out_of_decimal_30_18 += int(int_digits > 12 or frac_digits > 18)
    return {"eligible_numeric_rows": len(valid), "scale_6_vs_12": counts["scale_6_vs_12"],
        "scale_6_vs_18": counts["scale_6_vs_18"], "scale_12_vs_18": counts["scale_12_vs_18"],
        "max_integer_digits": max_integer_digits, "max_fractional_digits": max_fractional_digits,
        "max_absolute_value": str(max_abs), "outside_decimal_30_18": out_of_decimal_30_18}


def candidate_key(row):
    key = (row.get("canonical_observation_key") or "").strip()
    if key:
        return key, "SOURCE_KEY"
    entity = row.get("category_code", "") or ("LABEL:" + (row.get("category_name", "") or row.get("row_label_raw", "~")))
    return "|".join(("DERIVED", row.get("layout", ""), row.get("part_id", ""),
        row.get("section_label", ""), entity, row.get("metric_id", ""),
        row.get("observation_type", ""), row.get("observation_period", ""))), "DERIVED_CANDIDATE"


def build_reports(rows, prefix="source"):
    groups = source_groups(rows)
    repeated = {k: v for k, v in groups.items() if len(v) > 1}
    conflicts = {k: v for k, v in repeated.items() if len(distinct_values(v)) > 1}
    detail, summary, duplicates = [], [], []
    for key, records in sorted(conflicts.items()):
        first = records[0]
        vals = sorted(distinct_values(records))
        summary.append({"canonical_observation_key": key, "layout": first.get("layout", ""),
            "metric_id": first.get("metric_id", ""), "metric": first.get("metric", ""), "unit": first.get("unit", ""),
            "source_rows": len(records), "distinct_values": len(vals), "values": " | ".join(vals),
            "source_files": " | ".join(sorted({r.get("source_file", "") for r in records})),
            "reporting_periods": " | ".join(sorted({r.get("reporting_period", "") for r in records})),
            "release_revised_values": " | ".join(sorted({r.get("release_revised", "") or "NULL" for r in records}))})
        detail.extend({f: r.get(f, "") for f in CONFLICT_DETAIL_FIELDS} for r in records)
    for key, records in sorted(repeated.items()):
        first = records[0]
        vals = distinct_values(records)
        duplicates.append({"canonical_observation_key": key, "layout": first.get("layout", ""),
            "metric_id": first.get("metric_id", ""), "metric": first.get("metric", ""), "unit": first.get("unit", ""),
            "copy_count": len(records), "distinct_values": len(vals), "value_consensus": "TRUE" if len(vals) == 1 else "FALSE",
            "values": " | ".join(sorted(vals)), "source_files": " | ".join(sorted({r.get("source_file", "") for r in records})),
            "reporting_periods": " | ".join(sorted({r.get("reporting_period", "") for r in records})),
            "revision_flags": " | ".join(sorted({r.get("release_revised", "") or "NULL" for r in records}))})
    candidate_groups = defaultdict(list)
    candidate_origins = {}
    for row in rows:
        key, origin = candidate_key(row)
        candidate_groups[key].append(row)
        candidate_origins[key] = origin
    key_review = []
    for key, records in sorted(candidate_groups.items()):
        if len(records) < 2:
            continue
        first = records[0]
        vals = sorted(distinct_values(records))
        key_review.append({"candidate_key": key, "key_origin": candidate_origins[key],
            "layout": first.get("layout", ""), "metric_id": first.get("metric_id", ""),
            "metric": first.get("metric", ""), "unit": first.get("unit", ""),
            "source_rows": len(records), "distinct_values": len(vals), "value_consensus": "TRUE" if len(vals) == 1 else "FALSE",
            "values": " | ".join(vals), "source_files": " | ".join(sorted({r.get("source_file", "") for r in records})),
            "reporting_periods": " | ".join(sorted({r.get("reporting_period", "") for r in records}))})
    write_csv(f"rbi_{prefix}_canonical_conflict_details.csv", detail, CONFLICT_DETAIL_FIELDS)
    write_csv(f"rbi_{prefix}_canonical_conflict_keys.csv", summary, CONFLICT_SUMMARY_FIELDS)
    write_csv(f"rbi_{prefix}_canonical_duplicate_groups.csv", duplicates, DUP_FIELDS)
    write_csv(f"rbi_{prefix}_candidate_key_review.csv", key_review, KEY_REVIEW_FIELDS)
    return groups, repeated, conflicts


def source_only():
    rows = read_source()
    precision = source_precision_profile(rows)
    groups, repeated, conflicts = build_reports(rows, "source")
    candidate_groups = defaultdict(list)
    for r in rows:
        key, _ = candidate_key(r)
        candidate_groups[key].append(r)
    candidate_repeated = [v for v in candidate_groups.values() if len(v) > 1]
    candidate_conflicts = [v for v in candidate_repeated if len(distinct_values(v)) > 1]
    status_groups = defaultdict(list)
    revision_counts = Counter()
    layout_counts = Counter()
    period_groups = defaultdict(list)
    for r in rows:
        status_groups[r.get("value_status", "<blank>")].append(r)
        revision_counts[r.get("release_revised", "<blank>") or "<blank>"] += 1
        layout_counts[r.get("layout", "<blank>")] += 1
        period_groups[r.get("reporting_period", "<blank>")].append(r)
    write_csv("rbi_source_value_status_counts.csv", [
        {"value_status": k, "row_count": len(v), "blank_value_rows": sum(not r.get("value") for r in v),
         "parseable_numeric_rows": sum(bool(r.get("value")) and r.get("value_status") in ("ok", "text_ok") for r in v)}
        for k, v in sorted(status_groups.items())], ["value_status", "row_count", "blank_value_rows", "parseable_numeric_rows"])
    write_csv("rbi_source_release_flag_counts.csv", [{"release_revised": k, "row_count": v}
        for k, v in sorted(revision_counts.items())], ["release_revised", "row_count"])
    write_csv("rbi_source_layout_counts.csv", [{"layout": k, "row_count": v}
        for k, v in sorted(layout_counts.items())], ["layout", "row_count"])
    write_csv("rbi_source_reporting_period_coverage.csv", [{"reporting_period": k, "row_count": len(v),
        "source_files": len({r.get("source_file") for r in v}), "layouts": " | ".join(sorted({r.get("layout", "") for r in v}))}
        for k, v in sorted(period_groups.items())], ["reporting_period", "row_count", "source_files", "layouts"])
    values = [r.get("value", "") for r in rows]
    obs = [r.get("observation_key", "") for r in rows]
    status_counts_source = Counter(r.get("value_status", "") for r in rows)
    precision_report = [
        {"check": "source_numeric_eligible_rows", "observed": precision["eligible_numeric_rows"],
         "details": "Includes value_status ok and text_ok; markers remain excluded."},
        {"check": "numeric_value_status_ok", "observed": status_counts_source["ok"],
         "details": "Original numeric cells."},
        {"check": "numeric_value_status_text_ok", "observed": status_counts_source["text_ok"],
         "details": "Strictly parsed text values; current source snapshot is bps values with numeric value field."},
        {"check": "marker_rows_excluded", "observed": status_counts_source["marker"],
         "details": "Not-reported markers are not numeric rows."},
        {"check": "precision_loss_scale_6_vs_12", "observed": precision["scale_6_vs_12"],
         "details": "Rows whose exact source value differs after rounding to 6 vs 12 decimals."},
        {"check": "precision_loss_scale_6_vs_18", "observed": precision["scale_6_vs_18"],
         "details": "Rows whose exact source value differs after rounding to 6 vs 18 decimals."},
        {"check": "precision_loss_scale_12_vs_18", "observed": precision["scale_12_vs_18"],
         "details": "Rows whose exact source value differs after rounding to 12 vs 18 decimals."},
        {"check": "max_integer_digits", "observed": precision["max_integer_digits"],
         "details": "DECIMAL(30,18) has 12 integer digits available."},
        {"check": "max_fractional_digits", "observed": precision["max_fractional_digits"],
         "details": "DECIMAL(30,18) has 18 fractional digits available."},
        {"check": "max_absolute_value", "observed": precision["max_absolute_value"],
         "details": "Observed in eligible source values."},
        {"check": "outside_decimal_30_18", "observed": precision["outside_decimal_30_18"],
         "details": "Source values exceeding DECIMAL(30,18) integer or scale capacity."},
    ]
    write_csv("rbi_source_numeric_precision_checks.csv", precision_report, PRECISION_FIELDS)
    checks = [
        ("source_row_count", len(rows), 33420, len(rows) == 33420, "Local ETL CSV row count"),
        ("observation_key_unique", len(obs) - len(set(obs)), 0, len(obs) == len(set(obs)), "Duplicate source-coordinate keys"),
        ("canonical_null_rows", sum(not r.get("canonical_observation_key") for r in rows), 27552, None, "Source snapshot only"),
        ("canonical_repeated_keys", len(repeated), 1218, None, "Repeated non-NULL canonical keys"),
        ("canonical_conflicting_keys", len(conflicts), 51, None, "Groups with more than one distinct value"),
        ("numeric_source_rows_ok_and_text_ok", precision["eligible_numeric_rows"], 33417, None, "Expected numeric view row count after including ok and text_ok"),
        ("numeric_source_cells_status_ok", status_counts_source["ok"], 32520, None, "Original numeric cells"),
        ("parseable_text_numeric_cells", status_counts_source["text_ok"], 897, None, "Strictly parsed normalized numeric strings; should be included in numeric analytics"),
        ("unreported_marker_cells", status_counts_source["marker"], 3, None, "Missing markers remain excluded, not zero"),
        ("derived_candidate_repeated_groups", len(candidate_repeated), None, None, "Exploratory key for rows with missing source canonical keys; not approved"),
        ("derived_candidate_conflicting_groups", len(candidate_conflicts), None, None, "Exact source-string conflicts; may include numeric representation differences"),
        ("blank_values", sum(v == "" for v in values), None, None, "Missing values retained; not treated as zero"),
        ("reporting_period_coverage", len({r.get("reporting_period", "") for r in rows}), None, None, "Distinct release periods"),
    ]
    report = []
    for name, observed, expected, passed, details in checks:
        report.append({"check": name, "observed": observed, "expected": "" if expected is None else expected,
            "status": "PASS" if passed is True else "MATCH" if expected is not None and observed == expected else "INFO",
            "details": details})
    write_csv("rbi_source_snapshot_validation.csv", report, SUMMARY_FIELDS)
    print(f"Source-only validation: {len(rows)} rows; {len(groups)} canonical keys; "
          f"{len(repeated)} repeated groups; {len(conflicts)} conflicting groups.")
    print("Created source-snapshot conflict detail, key summary, duplicate-group, and validation CSVs.")
    print("No database connection or database writes were made.")


def quote_ident(name):
    if not name.replace("_", "").isalnum():
        raise ValueError(f"Unsafe database identifier in metadata: {name!r}")
    return f"`{name}`"


def fetch_dicts(cursor, sql, params=None):
    cursor.execute(sql, params or ())
    names = [d[0] for d in cursor.description]
    return [dict(zip(names, row)) for row in cursor.fetchall()]


def database_validate():
    try:
        import mysql.connector
    except ImportError as exc:
        raise RuntimeError("MySQL validation requires mysql-connector-python. Install it in the active Python environment.") from exc
    source = read_source()
    _, _, source_conflicts = build_reports(source, "source")
    password = os.getenv("MYSQL_PASSWORD")
    if password is None:
        password = getpass.getpass("MySQL password (input hidden): ")
    conn = mysql.connector.connect(host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")), user=os.getenv("MYSQL_USER", "root"),
        password=password, database=DB_NAME, connection_timeout=10)
    cursor = conn.cursor()
    try:
        cursor.execute("SET SESSION TRANSACTION READ ONLY")
        cursor.execute("START TRANSACTION READ ONLY")
        cols = fetch_dicts(cursor, """SELECT TABLE_NAME, COLUMN_NAME, ORDINAL_POSITION, DATA_TYPE,
            NUMERIC_PRECISION, NUMERIC_SCALE, IS_NULLABLE
            FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (%s,%s)
            ORDER BY TABLE_NAME, ORDINAL_POSITION""", (DB_NAME, TABLE_NAME, VIEW_NAME))
        write_csv("rbi_db_schema_inventory.csv", cols,
                  ["TABLE_NAME", "COLUMN_NAME", "ORDINAL_POSITION", "DATA_TYPE", "NUMERIC_PRECISION", "NUMERIC_SCALE", "IS_NULLABLE"])
        by_object = defaultdict(set)
        for c in cols:
            by_object[c["TABLE_NAME"]].add(c["COLUMN_NAME"])
        if TABLE_NAME not in by_object or VIEW_NAME not in by_object:
            raise RuntimeError("Expected raw table or numeric view not found; schema inventory was written.")
        raw_cols = by_object[TABLE_NAME]
        view_cols = by_object[VIEW_NAME]
        view_def = fetch_dicts(cursor, "SELECT VIEW_DEFINITION FROM information_schema.VIEWS WHERE TABLE_SCHEMA=%s AND TABLE_NAME=%s",
                               (DB_NAME, VIEW_NAME))
        if view_def:
            (AUDIT / "rbi_db_numeric_view_definition.txt").write_text(
                view_def[0].get("VIEW_DEFINITION") or "View definition unavailable to this user.", encoding="utf-8")
        canonical = next((x for x in ("canonical_observation_key", "canonical_key", "canonical_obs_key") if x in raw_cols), None)
        if not canonical:
            raise RuntimeError("No recognized canonical-key column found; inspect rbi_db_schema_inventory.csv.")
        required = {"observation_key", "value", "reporting_period", "source_file"}
        missing = required - raw_cols
        if missing:
            raise RuntimeError(f"Required raw columns missing: {sorted(missing)}")
        qtable, qcanon = quote_ident(TABLE_NAME), quote_ident(canonical)
        qobs, qvalue = quote_ident("observation_key"), quote_ident("value")
        clean_key_expr = f"NULLIF(TRIM({qcanon}),'')"
        def value_class_for(alias=""):
            prefix = f"{alias}." if alias else ""
            value_expr = f"{prefix}{qvalue}"
            if "value_status" in raw_cols:
                status_expr = f"{prefix}{quote_ident('value_status')}"
                valid_condition = f"{status_expr} IN ('ok','text_ok') AND NULLIF(TRIM({value_expr}),'') IS NOT NULL"
            else:
                valid_condition = f"NULLIF(TRIM({value_expr}),'') IS NOT NULL"
            return (f"CASE WHEN {valid_condition} "
                    f"THEN CONCAT('V:',CAST(CAST({value_expr} AS DECIMAL(30,18)) AS CHAR)) "
                    "ELSE 'N:' END")
        qrev = next((quote_ident(x) for x in ("release_revised", "revision_flag", "is_revised") if x in raw_cols), None)
        raw_count = fetch_dicts(cursor, f"SELECT COUNT(*) AS n FROM {qtable}")[0]["n"]
        numeric_count = fetch_dicts(cursor, f"SELECT COUNT(*) AS n FROM {quote_ident(VIEW_NAME)}")[0]["n"]
        source_numeric_count = sum(r.get("value_status") in ("ok", "text_ok") for r in source)
        source_ok_count = sum(r.get("value_status") == "ok" for r in source)
        source_text_ok_count = sum(r.get("value_status") == "text_ok" for r in source)
        source_marker_count = sum(r.get("value_status") == "marker" for r in source)
        scalar_sql = f"""SELECT COUNT(*) AS rows_total,
            COUNT(DISTINCT {qobs}) AS unique_observation_keys,
            SUM({qobs} IS NULL) AS null_observation_keys,
            SUM({qcanon} IS NULL) AS null_canonical_keys,
            SUM({qcanon} IS NOT NULL AND TRIM({qcanon})='') AS blank_canonical_keys,
            SUM({qvalue} IS NULL) AS null_values,
            SUM({qvalue} IS NOT NULL) AS nonnull_values
            FROM {qtable}"""
        stats = fetch_dicts(cursor, scalar_sql)[0]
        dup_stats = fetch_dicts(cursor, f"""SELECT COUNT(*) AS repeated_key_groups FROM (
            SELECT {clean_key_expr} AS canonical_key FROM {qtable}
            WHERE {clean_key_expr} IS NOT NULL
            GROUP BY {clean_key_expr} HAVING COUNT(*)>1) d""")[0]
        value_class = value_class_for()
        conflict_keys = fetch_dicts(cursor, f"""SELECT {clean_key_expr} AS canonical_observation_key,
            COUNT(*) AS source_rows,
            COUNT(DISTINCT {value_class}) AS distinct_values
            FROM {qtable} WHERE {clean_key_expr} IS NOT NULL
            GROUP BY {clean_key_expr}
            HAVING COUNT(DISTINCT {value_class})>1 ORDER BY canonical_observation_key""")
        conflict_detail = []
        if conflict_keys:
            detail_cols = [x for x in (canonical, "source_file", "source_sheet", "source_row", "reporting_period",
                "observation_period", "layout", "part_id", "section_label", "category_code", "category_name",
                "metric_id", "metric", "unit", "value", "value_raw", "value_status", "release_revised",
                "file_flags", "observation_key") if x in raw_cols]
            conflict_key_expr = f"NULLIF(TRIM(c.{qcanon}),'')"
            detail_key_expr = f"NULLIF(TRIM(r.{qcanon}),'')"
            detail_value_class = value_class_for("c")
            selected_detail_cols = [x for x in detail_cols if x != canonical]
            detail_select = [f"{detail_key_expr} AS canonical_observation_key",
                             f"r.{qcanon} AS canonical_key_source_raw"]
            detail_select.extend(f"r.{quote_ident(x)}" for x in selected_detail_cols)
            sql = f"""SELECT {', '.join(detail_select)}
                FROM {qtable} r
                JOIN (
                    SELECT {conflict_key_expr} AS normalized_canonical_key
                    FROM {qtable} c
                    WHERE {conflict_key_expr} IS NOT NULL
                    GROUP BY {conflict_key_expr}
                    HAVING COUNT(DISTINCT {detail_value_class})>1
                ) conflict_groups
                  ON {detail_key_expr}=conflict_groups.normalized_canonical_key
                WHERE {detail_key_expr} IS NOT NULL
                ORDER BY {detail_key_expr}, r.reporting_period, r.source_file, r.source_row"""
            conflict_detail = fetch_dicts(cursor, sql)
        write_csv("rbi_db_canonical_conflict_keys.csv", conflict_keys,
                  ["canonical_observation_key", "source_rows", "distinct_values"])
        write_csv("rbi_db_canonical_conflict_details.csv", conflict_detail,
                  list(conflict_detail[0]) if conflict_detail else CONFLICT_DETAIL_FIELDS)
        revision_counts = []
        if qrev:
            revision_counts = fetch_dicts(cursor, f"SELECT {qrev} AS release_revised, COUNT(*) AS rows_count FROM {qtable} GROUP BY {qrev} ORDER BY {qrev}")
        write_csv("rbi_db_release_flag_counts.csv", revision_counts, ["release_revised", "rows_count"])
        period_rows = fetch_dicts(cursor, f"SELECT reporting_period, COUNT(*) AS rows_count FROM {qtable} GROUP BY reporting_period ORDER BY reporting_period")
        source_period_counts = Counter(r.get("reporting_period", "") for r in source)
        db_period_counts = {str(r["reporting_period"]): int(r["rows_count"]) for r in period_rows}
        period_coverage = [{"reporting_period": p, "db_rows": db_period_counts.get(p, 0),
            "source_rows": source_period_counts.get(p, 0),
            "status": "MATCH" if db_period_counts.get(p, 0) == source_period_counts.get(p, 0) else
                     "DB_ONLY" if p in db_period_counts and p not in source_period_counts else "SOURCE_ONLY"}
            for p in sorted(set(db_period_counts) | set(source_period_counts))]
        write_csv("rbi_db_reporting_period_coverage.csv", period_coverage,
                  ["reporting_period", "db_rows", "source_rows", "status"])
        numeric_key = "observation_key" if "observation_key" in view_cols else None
        numeric_column = next((x for x in ("numeric_value", "value_numeric", "value") if x in view_cols), None)
        if numeric_key and numeric_column:
            numeric_period_coverage = fetch_dicts(cursor, f"""SELECT r.reporting_period,
                SUM(r.value_status IN ('ok','text_ok')) AS eligible_source_rows,
                SUM(r.value_status IN ('ok','text_ok') AND v.{quote_ident(numeric_key)} IS NOT NULL) AS numeric_view_rows,
                SUM(r.value_status IN ('ok','text_ok') AND v.{quote_ident(numeric_key)} IS NULL) AS eligible_rows_missing_from_view,
                SUM(r.value_status='marker' AND v.{quote_ident(numeric_key)} IS NOT NULL) AS marker_rows_in_view
                FROM {qtable} r LEFT JOIN {quote_ident(VIEW_NAME)} v
                  ON v.{quote_ident(numeric_key)}=r.{qobs}
                GROUP BY r.reporting_period ORDER BY r.reporting_period""")
        else:
            numeric_period_coverage = []
        write_csv("rbi_db_numeric_view_period_coverage.csv", numeric_period_coverage,
            ["reporting_period", "eligible_source_rows", "numeric_view_rows",
             "eligible_rows_missing_from_view", "marker_rows_in_view"])
        status_counts = []
        if "value_status" in raw_cols:
            status_counts = fetch_dicts(cursor, f"SELECT value_status, COUNT(*) AS rows_count, SUM(value IS NULL) AS null_values FROM {qtable} GROUP BY value_status ORDER BY value_status")
        write_csv("rbi_db_value_status_counts.csv", status_counts, ["value_status", "rows_count", "null_values"])
        conversion_mismatches = "NOT_CHECKED"
        numeric_coverage = {"eligible_source_rows": "NOT_CHECKED", "view_rows_found": "NOT_CHECKED",
                            "eligible_rows_missing_from_view": "NOT_CHECKED", "marker_rows_in_view": "NOT_CHECKED"}
        if numeric_key and numeric_column:
            qview = quote_ident(VIEW_NAME)
            conversion_mismatches = fetch_dicts(cursor, f"""SELECT COUNT(*) AS mismatches FROM {qview} v
                JOIN {qtable} r ON v.{quote_ident(numeric_key)}=r.{qobs}
                WHERE NOT (v.{quote_ident(numeric_column)} <=>
                           CAST(TRIM(r.{qvalue}) AS DECIMAL(30,18)))""")[0]["mismatches"]
            coverage_rows = fetch_dicts(cursor, f"""SELECT
                SUM(r.value_status IN ('ok','text_ok')) AS eligible_source_rows,
                SUM(r.value_status IN ('ok','text_ok') AND v.{quote_ident(numeric_key)} IS NOT NULL) AS view_rows_found,
                SUM(r.value_status IN ('ok','text_ok') AND v.{quote_ident(numeric_key)} IS NULL) AS eligible_rows_missing_from_view,
                SUM(r.value_status='marker' AND v.{quote_ident(numeric_key)} IS NOT NULL) AS marker_rows_in_view
                FROM {qtable} r LEFT JOIN {qview} v ON v.{quote_ident(numeric_key)}=r.{qobs}""")[0]
            numeric_coverage = coverage_rows
        precision_sql = f"""SELECT
            COUNT(*) AS eligible_numeric_rows,
            SUM(CASE WHEN CAST(TRIM({qvalue}) AS DECIMAL(30,6)) <> CAST(TRIM({qvalue}) AS DECIMAL(30,12)) THEN 1 ELSE 0 END) AS scale_6_vs_12,
            SUM(CASE WHEN CAST(TRIM({qvalue}) AS DECIMAL(30,6)) <> CAST(TRIM({qvalue}) AS DECIMAL(30,18)) THEN 1 ELSE 0 END) AS scale_6_vs_18,
            SUM(CASE WHEN CAST(TRIM({qvalue}) AS DECIMAL(30,12)) <> CAST(TRIM({qvalue}) AS DECIMAL(30,18)) THEN 1 ELSE 0 END) AS scale_12_vs_18,
            MAX(CHAR_LENGTH(REPLACE(SUBSTRING_INDEX(TRIM({qvalue}), '.', 1), '-', ''))) AS max_integer_digits,
            MAX(CASE WHEN LOCATE('.', TRIM({qvalue}))>0 THEN CHAR_LENGTH(SUBSTRING_INDEX(TRIM({qvalue}), '.', -1)) ELSE 0 END) AS max_fractional_digits,
            SUM(CASE WHEN CHAR_LENGTH(REPLACE(SUBSTRING_INDEX(TRIM({qvalue}), '.', 1), '-', ''))>12
                       OR (LOCATE('.', TRIM({qvalue}))>0 AND CHAR_LENGTH(SUBSTRING_INDEX(TRIM({qvalue}), '.', -1))>18)
                     THEN 1 ELSE 0 END) AS outside_decimal_30_18
            FROM {qtable}
            WHERE value_status IN ('ok','text_ok')"""
        precision_db = fetch_dicts(cursor, precision_sql)[0]
        precision_report = [{"check": k, "observed": v,
            "details": "Computed from raw normalized values with status ok or text_ok; this measures scale differences, not view conversion errors."}
            for k, v in precision_db.items()]
        write_csv("rbi_db_numeric_precision_checks.csv", precision_report, PRECISION_FIELDS)
        source_obs = {r.get("observation_key", "") for r in source}
        db_stats = stats
        expected_view_columns = ["observation_key", "source_file", "reporting_period", "reporting_fy",
            "category_name", "metric", "unit", "observation_period", "numeric_value"]
        actual_view_columns = [c["COLUMN_NAME"] for c in cols if c["TABLE_NAME"] == VIEW_NAME]
        numeric_meta = next((c for c in cols if c["TABLE_NAME"] == VIEW_NAME and c["COLUMN_NAME"] == numeric_column), {})
        precision_rows = {r["check"]: r["observed"] for r in precision_report}
        cov = numeric_coverage
        numeric_period_issues = sum(int(r.get("eligible_rows_missing_from_view") or 0) > 0 or
                                    int(r.get("marker_rows_in_view") or 0) > 0 for r in numeric_period_coverage)
        checks = [
            ("raw_row_count", raw_count, len(source), raw_count == len(source), "Database raw table vs ETL CSV rows"),
            ("numeric_view_row_count", numeric_count, source_numeric_count,
             numeric_count == source_numeric_count, "Expected count includes value_status ok and text_ok; excludes markers"),
            ("numeric_conversion_mismatches", conversion_mismatches, 0,
             conversion_mismatches == 0 if isinstance(conversion_mismatches, int) else None,
             "Compared at the view's DECIMAL(30,18) scale, joined by observation_key"),
            ("numeric_value_status_ok_rows", source_ok_count, None, None, "Original numeric source cells"),
            ("numeric_value_status_text_ok_rows", source_text_ok_count, None, None, "Valid normalized numeric text rows expected in the view"),
            ("marker_rows_excluded", cov.get("marker_rows_in_view", "NOT_CHECKED"), 0,
             int(cov.get("marker_rows_in_view", 0) or 0) == 0 if isinstance(cov.get("marker_rows_in_view"), (int, float)) else None,
             f"Raw marker rows={source_marker_count}; markers must not appear in numeric view"),
            ("view_eligible_source_rows_missing", cov.get("eligible_rows_missing_from_view", "NOT_CHECKED"), 0,
             int(cov.get("eligible_rows_missing_from_view", 0) or 0) == 0 if isinstance(cov.get("eligible_rows_missing_from_view"), (int, float)) else None,
             "Expected statuses are ok and text_ok"),
            ("view_column_names_and_order_preserved", " | ".join(actual_view_columns), " | ".join(expected_view_columns),
             actual_view_columns == expected_view_columns, "View output schema is checked against the existing nine columns"),
            ("view_numeric_decimal_scale", f"{numeric_meta.get('NUMERIC_PRECISION')}({numeric_meta.get('NUMERIC_SCALE')})",
             "30(18)", numeric_meta.get("NUMERIC_PRECISION") == 30 and numeric_meta.get("NUMERIC_SCALE") == 18,
             "Expected numeric_value type after migration"),
            ("precision_loss_scale_6_vs_12", precision_rows.get("scale_6_vs_12", "NOT_CHECKED"), None, None, "Reported separately; not a view-conversion failure"),
            ("precision_loss_scale_6_vs_18", precision_rows.get("scale_6_vs_18", "NOT_CHECKED"), None, None, "Reported separately; not a view-conversion failure"),
            ("precision_loss_scale_12_vs_18", precision_rows.get("scale_12_vs_18", "NOT_CHECKED"), None, None, "Reported separately; not a view-conversion failure"),
            ("decimal_30_18_range_fit", precision_rows.get("outside_decimal_30_18", "NOT_CHECKED"), 0,
             precision_rows.get("outside_decimal_30_18") == 0 if isinstance(precision_rows.get("outside_decimal_30_18"), (int, float)) else None,
             f"Observed max integer digits={precision_rows.get('max_integer_digits')}; max scale={precision_rows.get('max_fractional_digits')}"),
            ("observation_key_unique", int(db_stats["rows_total"]) - int(db_stats["unique_observation_keys"] or 0), 0,
             int(db_stats["rows_total"]) == int(db_stats["unique_observation_keys"] or 0) and not int(db_stats["null_observation_keys"] or 0), "Duplicate or NULL source-coordinate keys"),
            ("canonical_null_rows", int(db_stats["null_canonical_keys"] or 0), None, None, "Rows whose canonical key is SQL NULL"),
            ("canonical_blank_rows", int(db_stats["blank_canonical_keys"] or 0), None, None, "Empty or whitespace canonical keys are unkeyed"),
            ("canonical_repeated_key_groups", int(dup_stats["repeated_key_groups"]), None, None, "Non-NULL canonical keys appearing more than once"),
            ("canonical_conflicting_key_groups", len(conflict_keys), None, None, "Canonical groups with more than one raw value"),
            ("canonical_conflict_count_matches_source", len(conflict_keys), len(source_conflicts),
             len(conflict_keys) == len(source_conflicts), "Both sides exclude NULL/blank keys and compare at DECIMAL(30,18) scale"),
            ("database_observation_key_coverage", len(source_obs), int(db_stats["unique_observation_keys"] or 0),
             len(source_obs) == int(db_stats["unique_observation_keys"] or 0), "Unique source keys in ETL CSV vs DB"),
            ("reporting_period_row_counts_match", sum(x["status"] != "MATCH" for x in period_coverage), 0,
             all(x["status"] == "MATCH" for x in period_coverage), "Per-period raw-table rows compared with ETL CSV"),
            ("numeric_view_period_coverage", numeric_period_issues, 0,
             numeric_period_issues == 0 if numeric_key and numeric_column else None,
             "Per-period eligible source rows must be present; markers must remain absent"),

        ]
        report = [{"check": n, "observed": o, "expected": "" if e is None else e,
                   "status": "PASS" if p is True else "FAIL" if p is False else "INFO", "details": d}
                  for n, o, e, p, d in checks]
        write_csv("rbi_db_validation_summary.csv", report, SUMMARY_FIELDS)
        conn.rollback()
        print(f"Read-only DB validation complete. Raw rows={raw_count}; numeric-view rows={numeric_count}; "
              f"canonical conflicts={len(conflict_keys)}; conflict detail rows={len(conflict_detail)}.")
        print("All results saved under outputs/audit/. No database data or schema was changed.")
    finally:
        cursor.close()
        conn.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-only", action="store_true", help="Validate ETL CSV and generate source-snapshot reports without MySQL")
    args = parser.parse_args()
    AUDIT.mkdir(parents=True, exist_ok=True)
    source_only() if args.source_only else database_validate()


if __name__ == "__main__":
    main()
