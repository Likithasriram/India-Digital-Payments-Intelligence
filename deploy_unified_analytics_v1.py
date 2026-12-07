"""Controlled deployer for Step 19 read-only unified analytics views."""
import argparse
import getpass
import hashlib
import json
import os
import re
import sys
from collections import Counter
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = "india_digital_payments_db"
MIGRATION = ROOT / "sql/migrations/2026_11_24_003_create_unified_analytics_v1.sql"
ROLLBACK = ROOT / "sql/rollback/2026_11_24_003_create_unified_analytics_v1_rollback.sql"
RELATIONSHIP_MODEL = ROOT / "docs/powerbi/step19_relationship_model.json"
TARGETS = ["vw_dpa_dim_month_v1", "vw_dpa_dim_payment_channel_v1", "vw_dpa_dim_metric_v1",
    "vw_dpa_dim_rbi_category_v1", "vw_dpa_dim_source_v1", "vw_dpa_rbi_monthly_fact_v1",
    "vw_dpa_rbi_fy_fact_v1", "vw_dpa_dim_fiscal_year_v1", "vw_dpa_npci_metric_fact_v1",
    "vw_dpa_npci_monthly_fact_v1", "vw_dpa_forecast_monthly_v1"]
REQUIRED_EXISTING = {
    "rbi_payment_indicators_raw": "BASE TABLE", "vw_rbi_numeric": "VIEW",
    "vw_rbi_lineage_v1": "VIEW", "vw_rbi_reporting_profile_v1": "VIEW",
    "vw_rbi_business_profile_v1": "VIEW", "vw_rbi_latest_release_v1": "VIEW",
    "vw_rbi_release_observations_v1": "VIEW", "vw_rbi_trusted_observations_v1": "VIEW",
    "vw_rbi_unresolved_conflicts_v1": "VIEW", "vw_rbi_source_lineage_v1": "VIEW",
    "npci_monthly_observation_raw": "BASE TABLE", "vw_npci_source_lineage_v1": "VIEW",
    "vw_npci_metric_profile_v1": "VIEW", "vw_npci_month_profile_v1": "VIEW",
    "vw_npci_unresolved_metrics_v1": "VIEW", "vw_npci_trusted_metrics_v1": "VIEW",
    "vw_npci_monthly_fact_v1": "VIEW", "vw_npci_monthly_analytics_v1": "VIEW",
    "vw_npci_market_share_v1": "VIEW",
}


class DeploymentError(RuntimeError):
    pass


def split_sql(sql):
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.S)
    sql = re.sub(r"(?m)^\s*--[^\n]*$", " ", sql)
    return [s.strip() for s in sql.split(";") if s.strip()]


def artifacts():
    sql = split_sql(MIGRATION.read_text(encoding="utf-8-sig"))
    objects = []
    for statement in sql:
        m = re.match(r"(?is)^CREATE\s+VIEW\s+`?([A-Za-z0-9_]+)`?\b", statement)
        if not m:
            raise DeploymentError("Unified migration may contain only CREATE VIEW statements.")
        objects.append(m.group(1))
    if objects != TARGETS:
        raise DeploymentError(f"Migration view order/name mismatch: {objects}")
    rollback_sql = split_sql(ROLLBACK.read_text(encoding="utf-8-sig"))
    drops = []
    for statement in rollback_sql:
        m = re.fullmatch(r"(?is)DROP\s+VIEW\s+IF\s+EXISTS\s+`([A-Za-z0-9_]+)`|DROP\s+VIEW\s+IF\s+EXISTS\s+([A-Za-z0-9_]+)", statement)
        if not m:
            raise DeploymentError("Rollback may only DROP VIEW IF EXISTS objects.")
        drops.append(m.group(1) or m.group(2))
    if drops != list(reversed(TARGETS)):
        raise DeploymentError(f"Rollback must drop only new views in reverse order: {drops}")
    return sql


def scalar(cur, sql, args=()):
    cur.execute(sql, args)
    row = cur.fetchone()
    return row[0] if row else None


def object_inventory(cur):
    cur.execute("SELECT TABLE_NAME,TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s ORDER BY TABLE_NAME", (DB,))
    return dict(cur.fetchall())


def object_definitions(cur, inventory):
    defs = {}
    for name, kind in inventory.items():
        cur.execute(f"SHOW CREATE {'VIEW' if kind == 'VIEW' else 'TABLE'} `{DB}`.`{name}`")
        row = cur.fetchone()
        if not row or len(row) < 2:
            raise DeploymentError(f"Could not inspect existing {kind} definition for {name}.")
        defs[name] = row[1]
    return defs


RBI_UNITS = {
    ("FLOW8", "volume"): ("lakh", "million", Decimal("0.1"), "TRANSACTION_VOLUME"),
    ("FLOW8", "value"): ("crore", "crore", 1, "TRANSACTION_VALUE"),
    ("INTERNATIONAL4", "volume"): ("lakh", "million", Decimal("0.1"), "TRANSACTION_VOLUME"),
    ("INTERNATIONAL4", "value"): ("crore", "crore", 1, "TRANSACTION_VALUE"),
    ("STOCK4", "infrastructure_count"): ("lakh", "count", 100000, "INFRASTRUCTURE_COUNT"),
    ("FRAUD_MONTHLY", "fraud_volume"): ("lakh", "million", Decimal("0.1"), "FRAUD_VOLUME"),
    ("FRAUD_MONTHLY", "fraud_value"): ("crore", "crore", 1, "FRAUD_VALUE"),
    ("FRAUD_MONTHLY", "fraud_frequency"): ("payments", "payments per fraud", 1, "FRAUD_FREQUENCY"),
    ("FRAUD_MONTHLY", "fraud_to_payment_bps"): ("bps", "basis points", 1, "FRAUD_TO_PAYMENT_BPS"),
}
RBI_PERIOD_TYPES = {
    "FLOW8": {"month", "financial_year"}, "STOCK4": {"month", "as_on"},
    "INTERNATIONAL4": {"month"}, "FRAUD_MONTHLY": {"month"},
}
RBI_CHANNELS = {
    ("I", "B. Payment Systems", "2.3", "IMPS"): "IMPS",
    ("I", "B. Payment Systems", "2.6", "UPI @"): "UPI",
    ("I", "B. Payment Systems", "3.3", "NETC (linked to bank account) @"): "NETC",
}


def records(cur, query):
    cur.execute(query)
    return [dict(zip(cur.column_names, row)) for row in cur.fetchall()]


def digest(*fields):
    return hashlib.sha256(chr(31).join(str(field or "") for field in fields).encode()).hexdigest()


def validate_rbi_facts(cur):
    sources = records(cur, """
        SELECT observation_key, observation_type, CAST(observation_period AS CHAR) AS period,
               layout, metric, metric_id, unit, numeric_value_v1, part_id, section_label,
               category_code, category_name, category_level, parent_code, has_children,
               source_file, source_sheet, source_row, reporting_period, business_key_v1,
               value AS source_value_text, value_raw, value_status
        FROM vw_rbi_trusted_observations_v1
    """)
    category_rows = records(cur, "SELECT * FROM vw_dpa_dim_rbi_category_v1")
    categories = {row["category_key"]: row for row in category_rows}
    fact_fields = """
        observation_key, category_key, channel_key, metric_key, source_unit,
        source_numeric_value, standardized_unit, standardized_value, channel_transaction_value,
        category_aggregation_rule, source_file, source_sheet, source_row, reporting_period,
        business_key_v1, source_key, source_value_text, value_raw, value_status
    """
    facts = {}
    for grain, period_field in (("monthly", "month_key"), ("fy", "observation_fiscal_year")):
        for row in records(cur, f"""
            SELECT {fact_fields}, {period_field} AS period
            FROM vw_dpa_rbi_{grain}_fact_v1
        """):
            key = row["observation_key"]
            if key in facts or key is None:
                raise DeploymentError(f"Duplicate or missing RBI fact observation key: {key}")
            facts[key] = (grain, row)

    unit_counts = Counter()
    channel_counts = Counter()
    channel_totals = set()
    channel_scope = set()
    used_categories = set()
    for source in sources:
        key = source["observation_key"]
        grain, fact = facts.pop(key, (None, None))
        kind = source["observation_type"]
        layout = source["layout"]
        rule = RBI_UNITS.get((layout, source["metric"]))
        if not rule or source["unit"] != rule[0] or kind not in RBI_PERIOD_TYPES[layout]:
            raise DeploymentError(f"Unsupported RBI unit/period for {key}: {layout}, {kind}, {source['metric']}, {source['unit']}")
        if fact is None or grain != ("fy" if kind == "financial_year" else "monthly"):
            raise DeploymentError(f"RBI observation missing or in wrong fact: {key}")
        period = source["period"] if grain == "fy" else date.fromisoformat(source["period"][:7] + "-01")
        unit, standardized_unit, multiplier, metric = rule
        numeric = source["numeric_value_v1"]
        code = (source["category_code"] or "").strip()
        label = (source["category_name"] or "").strip()
        part, section = source["part_id"], source["section_label"]
        category_key = digest("RBI", code, label, part, section)
        canonical = RBI_CHANNELS.get((part, section, code, label))
        channel = canonical or f"RBI:{category_key}"
        category = categories.get(category_key)
        expected_category = {
            "source_category_code": code or None, "category_name": label or "Unlabelled RBI category",
            "category_level": source["category_level"] or "", "parent_code": source["parent_code"] or "",
            "has_children": source["has_children"] or "", "part_id": part or "", "section_label": section or "",
            "canonical_channel_key": canonical,
        }
        if category is None or any(category[k] != v for k, v in expected_category.items()):
            raise DeploymentError(f"RBI category mapping mismatch for {key}: {category_key}")
        used_categories.add(category_key)
        channel_scope.add(channel)
        lineage = {k: source[k] for k in ("source_file", "source_sheet", "source_row", "reporting_period",
                                             "business_key_v1", "source_value_text", "value_raw", "value_status")}
        expected = {
            **lineage, "period": period, "metric_key": metric, "category_key": category_key,
            "channel_key": channel, "source_unit": unit, "source_numeric_value": numeric,
            "standardized_unit": standardized_unit, "standardized_value": numeric * multiplier,
            "source_key": digest("RBI", source["source_file"], source["source_sheet"], source["reporting_period"]),
            "channel_transaction_value": numeric * multiplier if canonical else None,
            "category_aggregation_rule": "SINGLE_RBI_CATEGORY_ONLY",
        }
        mismatches = [k for k, v in expected.items() if fact[k] != v]
        if mismatches:
            raise DeploymentError(f"RBI fact mismatch for {key}: {mismatches}")
        if canonical:
            total_key = (grain, period, canonical, metric)
            if layout != "FLOW8" or total_key in channel_totals:
                raise DeploymentError(f"RBI channel total overlaps another observation: {total_key}")
            channel_totals.add(total_key)
            channel_counts[canonical] += 1
        unit_counts[f"{layout}/{kind}/{source['metric']}/{unit} -> {standardized_unit}"] += 1

    channel_dimension = {
        key: scope for key, scope in query_rows(cur, "SELECT channel_key, channel_scope FROM vw_dpa_dim_payment_channel_v1")
    }
    if (facts or used_categories != categories.keys() or len(category_rows) != len(categories)
            or set(channel_counts) != set(RBI_CHANNELS.values())
            or channel_scope != channel_dimension.keys()
            or any(scope != ("RBI_CATEGORY_ONLY" if key.startswith("RBI:") else "CROSS_SOURCE")
                   for key, scope in channel_dimension.items())):
        raise DeploymentError(
            f"RBI reconciliation mismatch: extra facts={len(facts)}, "
            f"unused categories={len(categories.keys() - used_categories)}, "
            f"duplicate categories={len(category_rows) - len(categories)}, "
            f"canonical channels found={sorted(channel_counts)}, "
            f"channels absent from dimension={len(channel_scope - channel_dimension.keys())}, "
            f"unused dimension channels={len(channel_dimension.keys() - channel_scope)}."
        )
    return {"observations_matched": len(sources), "categories_matched": len(categories),
            "source_unit_rules": dict(sorted(unit_counts.items())),
            "channel_total_observations": dict(sorted(channel_counts.items()))}


def query_rows(cur, query):
    cur.execute(query)
    return cur.fetchall()


def validate_relationships(cur):
    model = json.loads(RELATIONSHIP_MODEL.read_text(encoding="utf-8-sig"))
    unique = {}
    for item in model["dimensions"]:
        table, column = item["name"], item["key"]
        values = [row[0] for row in query_rows(cur, f"SELECT `{column}` FROM `{table}`")]
        unique[f"{table}.{column}"] = set(values)
        if None in values or len(unique[f"{table}.{column}"]) != len(values):
            raise DeploymentError(f"Invalid dimension key: {table}.{column}")
    validated = {}
    for relation in model["relationships"]:
        one, many = relation["one"], relation["many"]
        if one not in unique or relation["cardinality"] != "1:*" or relation["filter"] != "single direction":
            raise DeploymentError(f"Invalid documented dimension relationship: {relation}")
        table, column = many.split(".")
        keys = {row[0] for row in query_rows(cur, f"SELECT DISTINCT `{column}` FROM `{table}`")}
        orphans = keys - unique[one]
        if orphans:
            raise DeploymentError(f"Orphan keys on {many} -> {one}: {len(orphans)} distinct keys")
        validated[f"{one} -> {many}"] = len(keys)
    return {"unique_dimensions": len(unique), "relationships_passed": len(validated),
            "matched_distinct_foreign_keys": validated}


def validate_forecast(cur):
    forecast_rows = query_rows(cur, """
        SELECT source_system, channel_key, month_key, metric_key, actual_value, unit,
               series_key, is_current_partial, temporal_partition, source_file, source_sheet, leakage_guard
        FROM vw_dpa_forecast_monthly_v1
    """)
    month_rows = query_rows(cur, """
        SELECT channel_key, month_key, transaction_volume_mn, transaction_value_cr, is_current_partial,
               source_system, source_file, source_sheet, volume_share_pct, value_share_pct, market_share_scope
        FROM vw_dpa_npci_monthly_fact_v1
    """)
    source_actuals = {}
    for channel, month, metric, actual, unit, source_system in query_rows(cur, """
        SELECT f.channel_key, f.month_key, f.metric_key, f.standardized_value, f.standardized_unit, s.source_system
        FROM vw_dpa_npci_metric_fact_v1 f
        JOIN vw_dpa_dim_source_v1 s ON s.source_key=f.source_key
        WHERE f.metric_key IN ('TRANSACTION_VOLUME','TRANSACTION_VALUE')
    """):
        key = (channel, month, metric)
        if key in source_actuals or source_system != "NPCI":
            raise DeploymentError(f"Duplicate or non-NPCI source cell in forecast window: {key}")
        source_actuals[key] = (actual, unit)
    months = [date(year, month, 1) for year in range(2021, 2027) for month in range(1, 13)
              if date(2021, 4, 1) <= date(year, month, 1) <= date(2026, 3, 1)]
    allowed_months = {(channel, month) for channel in ("UPI", "IMPS", "NETC") for month in months}
    expected = {}
    for channel, month, volume, value, partial, source, file, sheet, volume_share, value_share, scope in month_rows:
        if ((channel, month) not in allowed_months or partial != 0 or source != "NPCI"
                or volume_share is None or value_share is None or scope != "UPI+IMPS+NETC_REPORTED_CHANNELS"):
            raise DeploymentError(f"Invalid NPCI monthly forecast input: {channel}, {month}")
        allowed_months.remove((channel, month))
        for metric, actual, unit in (("TRANSACTION_VOLUME", volume, "million"), ("TRANSACTION_VALUE", value, "crore")):
            key = (channel, month, metric)
            if actual is None or source_actuals.pop(key, None) != (actual, unit):
                raise DeploymentError(f"NPCI monthly actual disagrees with source metric cell: {key}")
            expected[key] = (actual, unit, file, sheet)
    if allowed_months or source_actuals:
        raise DeploymentError("NPCI source/monthly forecast inputs have gaps or extra cells.")
    series = Counter()
    for source, channel, month, metric, actual, unit, key, partial, partition, file, sheet, guard in forecast_rows:
        expected_partition = "HOLDOUT" if month in months[-12:] else "TRAIN"
        if (expected.pop((channel, month, metric), None) != (actual, unit, file, sheet)
                or source != "NPCI" or partial != 0 or key != f"NPCI:{channel}:{metric}"
                or partition != expected_partition or guard != "OBSERVED_ACTUAL_WITH_NO_FUTURE_DERIVED_FEATURES"):
            raise DeploymentError(f"Invalid or duplicate NPCI forecast target: {key}, {month}")
        series[(key, partition)] += 1
    if expected:
        raise DeploymentError(f"Forecast missing {len(expected)} expected targets.")
    return {"source": "NPCI", "series": {key: {"train": series[key, "TRAIN"], "holdout": series[key, "HOLDOUT"]}
                                          for key in sorted({key for key, _ in series})},
            "first_month": str(months[0]), "holdout_start": str(months[-12]), "last_month": str(months[-1])}


def validate(cur, before_inventory=None, before_defs=None):
    current = object_inventory(cur)
    for name, expected in REQUIRED_EXISTING.items():
        if current.get(name) != expected:
            raise DeploymentError(f"Required deployed source object {name} expected {expected}; found {current.get(name)}.")
    if any(name not in current or current[name] != "VIEW" for name in TARGETS):
        raise DeploymentError("Unified Step 19 view inventory is incomplete.")
    counts = {
        "rbi_raw": scalar(cur, "SELECT COUNT(*) FROM rbi_payment_indicators_raw"),
        "rbi_numeric": scalar(cur, "SELECT COUNT(*) FROM vw_rbi_numeric"),
        "rbi_trusted": scalar(cur, "SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1"),
        "rbi_unresolved": scalar(cur, "SELECT COUNT(*) FROM vw_rbi_unresolved_conflicts_v1"),
        "npci_raw": scalar(cur, "SELECT COUNT(*) FROM npci_monthly_observation_raw"),
        "npci_unresolved": scalar(cur, "SELECT COUNT(*) FROM vw_npci_unresolved_metrics_v1"),
        "npci_market_share": scalar(cur, "SELECT COUNT(*) FROM vw_npci_market_share_v1"),
    }
    expected = {"rbi_raw": 33420, "rbi_numeric": 33417, "rbi_trusted": 10720,
                "rbi_unresolved": 410, "npci_raw": 660, "npci_unresolved": 0,
                "npci_market_share": 180}
    if counts != expected:
        raise DeploymentError(f"Source baseline changed: observed={counts}; expected={expected}.")
    rows = {name: scalar(cur, f"SELECT COUNT(*) FROM `{name}`") for name in TARGETS}
    minimums = {"vw_dpa_dim_month_v1": 60, "vw_dpa_dim_fiscal_year_v1": 5,
        "vw_dpa_dim_payment_channel_v1": 4, "vw_dpa_dim_metric_v1": 10,
        "vw_dpa_dim_rbi_category_v1": 1, "vw_dpa_dim_source_v1": 1,
        "vw_dpa_rbi_monthly_fact_v1": 1, "vw_dpa_rbi_fy_fact_v1": 1,
        "vw_dpa_npci_metric_fact_v1": 660, "vw_dpa_npci_monthly_fact_v1": 180,
        "vw_dpa_forecast_monthly_v1": 360}
    for name, lower in minimums.items():
        if rows[name] < lower:
            raise DeploymentError(f"{name} has {rows[name]} rows; expected at least {lower}.")
    rbi = validate_rbi_facts(cur)
    relationships = validate_relationships(cur)
    forecast = validate_forecast(cur)
    if before_inventory is not None:
        expected_inventory = dict(before_inventory)
        expected_inventory.update({name: "VIEW" for name in TARGETS})
        if current != expected_inventory:
            raise DeploymentError("Base-table or pre-existing view inventory changed.")
        after_defs = object_definitions(cur, {k:v for k,v in current.items() if k not in TARGETS})
        if after_defs != before_defs:
            changed = sorted(k for k in before_defs if before_defs.get(k) != after_defs.get(k))
            raise DeploymentError(f"Existing RBI/NPCI object definitions changed: {changed}")
    return {"source_counts": counts, "unified_view_counts": rows, "rbi_reconciliation": rbi,
            "relationships": relationships, "forecast": forecast}


# Original UNION projection pairs, retained for read-only regression diagnostics.
SOURCE_UNION_PAIRS = {
    "source_key": (
        "SHA2(CONCAT_WS(CHAR(31),'RBI',COALESCE(r.source_file,''),COALESCE(r.source_sheet,''),COALESCE(CAST(r.reporting_period AS CHAR),'')),256)",
        "SHA2(CONCAT_WS(CHAR(31),'NPCI',COALESCE(n.source_file,''),COALESCE(n.source_sheet,''),COALESCE(n.source_dataset_sha256,'')),256)",
    ),
    "source_system": ("'RBI'", "'NPCI'"),
    "source_file": ("r.source_file", "n.source_file"),
    "source_sheet": ("r.source_sheet", "n.source_sheet"),
    "release_period": ("CAST(r.reporting_period AS CHAR)", "''"),
    "source_dataset_sha256": ("CAST(NULL AS CHAR(64))", "n.source_dataset_sha256"),
}
SOURCE_UNION_FROM = ("vw_rbi_trusted_observations_v1 r", "vw_npci_source_lineage_v1 n")


def probe_union(cur, sql):
    import mysql.connector

    try:
        query_rows(cur, sql)
    except mysql.connector.Error as exc:
        return {"status": "FAIL", "errno": exc.errno, "message": exc.msg}
    return {"status": "PASS"}


def patched_source_union(cur, statements):
    body = next(sql.split(" AS\n", 1)[1] for sql in statements
                if sql.startswith("CREATE VIEW vw_dpa_dim_source_v1 AS"))
    return probe_union(cur, f"SELECT * FROM ({body}) u LIMIT 1")


def collation_diagnostics(cur, statements):
    settings = records(cur, """
        SELECT VERSION() AS server_version, DATABASE() AS db,
               @@character_set_server AS server_charset, @@collation_server AS server_collation,
               @@character_set_database AS database_charset, @@collation_database AS database_collation,
               @@character_set_client AS client_charset, @@character_set_connection AS connection_charset,
               @@character_set_results AS results_charset, @@collation_connection AS connection_collation
    """)[0]
    columns = records(cur, """
        SELECT TABLE_NAME, COLUMN_NAME, CHARACTER_SET_NAME, COLLATION_NAME
        FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE()
          AND TABLE_NAME IN ('rbi_payment_indicators_raw','vw_rbi_trusted_observations_v1',
                             'npci_monthly_observation_raw','vw_npci_source_lineage_v1')
          AND COLUMN_NAME IN ('source_file','source_sheet','reporting_period','source_dataset_sha256')
        ORDER BY TABLE_NAME, ORDINAL_POSITION
    """)
    original = {}
    for name, pair in SOURCE_UNION_PAIRS.items():
        operands = []
        for expr, table in zip(pair, SOURCE_UNION_FROM):
            props = records(cur, f"""
                SELECT CHARSET({expr}) AS charset, COLLATION({expr}) AS collation,
                       COERCIBILITY({expr}) AS coercibility FROM {table} LIMIT 1
            """)
            operands.append({"expression": expr, **(props[0] if props else {})})
        union = " UNION ".join(f"SELECT {expr} FROM {table}" for expr, table in zip(pair, SOURCE_UNION_FROM))
        original[name] = {"operands": operands, **probe_union(cur, f"SELECT * FROM ({union}) u LIMIT 1")}
    original_sql = " UNION ".join(
        "SELECT DISTINCT " + ", ".join(f"{pair[i]} AS {name}" for name, pair in SOURCE_UNION_PAIRS.items())
        + f" FROM {table}" for i, table in enumerate(SOURCE_UNION_FROM)
    )
    return {"settings": settings, "columns": columns, "original_pairs": original,
            "original_union": probe_union(cur, f"SELECT * FROM ({original_sql}) u LIMIT 1"),
            "patched_union": patched_source_union(cur, statements)}


def recovery_checks(cur, statements):
    inventory = object_inventory(cur)
    remaining = {name: inventory[name] for name in TARGETS if name in inventory}
    missing = {name: kind for name, kind in REQUIRED_EXISTING.items() if inventory.get(name) != kind}
    definitions = object_definitions(cur, {name: inventory[name] for name in REQUIRED_EXISTING if name not in missing})
    report = {"remaining_step19_objects": remaining, "missing_or_wrong_source_objects": missing,
              "source_definition_sha256": {name: hashlib.sha256(sql.encode()).hexdigest()
                                           for name, sql in definitions.items()}}
    try:
        report["source_counts"] = validate_source_only(cur)
    except DeploymentError as exc:
        report["source_count_error"] = str(exc)
    report["collations"] = collation_diagnostics(cur, statements)
    report["status"] = ("PASS" if not remaining and not missing and "source_counts" in report
                        and report["collations"]["patched_union"]["status"] == "PASS" else "FAIL")
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check-artifacts", action="store_true")
    ap.add_argument("--diagnose-collations", type=Path, metavar="AUDIT_JSON",
                    help="Run read-only cleanup, source and UNION diagnostics and save a JSON audit.")
    ap.add_argument("--preflight-only", action="store_true")
    ap.add_argument("--validate-only", action="store_true", help="Run read-only checks against an already deployed layer.")
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()
    statements = artifacts()
    if args.check_artifacts:
        print(f"Artifact check PASS: {len(TARGETS)} CREATE VIEW statements; rollback targets only those views.")
        return 0
    if sum((args.preflight_only, args.validate_only, args.apply, bool(args.diagnose_collations))) != 1:
        ap.error("Choose exactly one of --preflight-only, --validate-only, --apply, or --diagnose-collations.")
    try:
        import mysql.connector
    except ImportError as exc:
        raise DeploymentError("Install mysql-connector-python in the active Python environment.") from exc
    password = os.getenv("MYSQL_PASSWORD")
    if password is None:
        password = getpass.getpass("MySQL password (input hidden): ")
    conn = mysql.connector.connect(host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")), user=os.getenv("MYSQL_USER", "root"),
        password=password, database=DB, connection_timeout=10)
    cur = conn.cursor()
    created = []
    try:
        cur.execute("START TRANSACTION READ ONLY")
        version = scalar(cur, "SELECT VERSION()")
        mode = scalar(cur, "SELECT @@SESSION.sql_mode") or ""
        if not str(version).startswith("8.") or "ONLY_FULL_GROUP_BY" not in mode:
            raise DeploymentError(f"Requires MySQL 8 with ONLY_FULL_GROUP_BY; found {version}, {mode}.")
        if args.diagnose_collations:
            report = recovery_checks(cur, statements)
            conn.rollback()
            with args.diagnose_collations.open("x", encoding="utf-8") as audit:
                json.dump(report, audit, indent=2)
                audit.write("\n")
            print(f"Read-only recovery checks {report['status']}: {args.diagnose_collations}")
            return 0 if report["status"] == "PASS" else 1
        before_inventory = object_inventory(cur)
        if args.validate_only:
            missing = {n:t for n,t in REQUIRED_EXISTING.items() if before_inventory.get(n)!=t}
            if missing:
                raise DeploymentError(f"Required source objects unavailable: {missing}")
            targets_missing = {n:before_inventory.get(n) for n in TARGETS if before_inventory.get(n)!="VIEW"}
            if targets_missing:
                raise DeploymentError(f"Unified analytics views unavailable: {targets_missing}")
            report = validate(cur)
            conn.rollback()
            print("Read-only unified analytics validation PASS:")
            print(report)
            return 0
        missing = {n:t for n,t in REQUIRED_EXISTING.items() if before_inventory.get(n)!=t}
        if missing:
            raise DeploymentError(f"Required source objects unavailable: {missing}")
        collisions = sorted(set(TARGETS) & set(before_inventory))
        if collisions:
            raise DeploymentError(f"Step 19 target names already exist; refusing to replace: {collisions}")
        before_defs = object_definitions(cur, before_inventory)
        baseline = validate_source_only(cur)
        union_check = patched_source_union(cur, statements)
        if union_check["status"] != "PASS":
            raise DeploymentError(f"Read-only source UNION check failed: {union_check}")
        conn.rollback()
        print(f"Read-only preflight PASS: MySQL {version}; sources verified; {len(TARGETS)} target names absent.")
        print(baseline)
        if args.preflight_only:
            print("Preflight complete; no DDL executed.")
            return 0
        if input("Type APPLY UNIFIED ANALYTICS V1 to create the proposed views: ").strip() != "APPLY UNIFIED ANALYTICS V1":
            print("Confirmation did not match; no DDL executed.")
            return 2
        for statement in statements:
            match = re.match(r"(?is)^CREATE\s+VIEW\s+`?([A-Za-z0-9_]+)`?\b", statement)
            name = match.group(1)
            cur.execute(statement)
            created.append(name)
            print(f"Created view {name}")
        cur.execute("START TRANSACTION READ ONLY")
        report = validate(cur, before_inventory, before_defs)
        conn.rollback()
        print("Unified analytics post-validation PASS:")
        print(report)
        return 0
    except Exception as exc:
        try: conn.rollback()
        except Exception: pass
        for name in reversed(created):
            try: cur.execute(f"DROP VIEW IF EXISTS `{DB}`.`{name}`")
            except Exception as cleanup: print(f"Cleanup incomplete for {name}: {cleanup}", file=sys.stderr)
        if created:
            print(f"Stopped safely; cleanup attempted for only these new views: {list(reversed(created))}", file=sys.stderr)
        raise DeploymentError(str(exc)) from exc
    finally:
        cur.close(); conn.close()


def validate_source_only(cur):
    expected = {"rbi_raw": 33420, "rbi_numeric": 33417, "rbi_trusted": 10720,
                "rbi_unresolved": 410, "npci_raw": 660, "npci_unresolved": 0,
                "npci_market_share": 180}
    queries = {
        "rbi_raw": "SELECT COUNT(*) FROM rbi_payment_indicators_raw",
        "rbi_numeric": "SELECT COUNT(*) FROM vw_rbi_numeric",
        "rbi_trusted": "SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1",
        "rbi_unresolved": "SELECT COUNT(*) FROM vw_rbi_unresolved_conflicts_v1",
        "npci_raw": "SELECT COUNT(*) FROM npci_monthly_observation_raw",
        "npci_unresolved": "SELECT COUNT(*) FROM vw_npci_unresolved_metrics_v1",
        "npci_market_share": "SELECT COUNT(*) FROM vw_npci_market_share_v1",
    }
    counts = {name: scalar(cur, sql) for name, sql in queries.items()}
    if counts != expected:
        raise DeploymentError(f"Preflight source counts differ from approved state: {counts}")
    return counts


if __name__ == "__main__":
    try: raise SystemExit(main())
    except DeploymentError as exc:
        print(f"DEPLOYMENT STOPPED: {exc}", file=sys.stderr)
        raise SystemExit(1)
