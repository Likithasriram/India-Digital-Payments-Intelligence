"""Read-only Step 19 RBI observation and category join audit."""
import argparse
import csv
import getpass
import json
import os
import re
from collections import Counter, defaultdict
from pathlib import Path

import mysql.connector

from deploy_unified_analytics_v1 import (
    DB, ROOT, REQUIRED_EXISTING, TARGETS, artifacts, object_definitions,
    object_inventory, records, validate_source_only,
)
from hashlib import sha256


KEY = "PAYMENTSJUNE202136ECF4FA4B9C441196CFB964810295DE.XLSX|June 2021 |9|P1_VALUE_CRORE|2"
FIELDS = (
    "observation_key", "source_file", "source_sheet", "source_row", "metric_id",
    "reporting_period", "observation_period", "observation_type", "part_id",
    "section_label", "category_code", "category_name", "category_level",
    "parent_code", "has_children", "value", "value_raw", "value_status",
)
SQL_FIELDS = ", ".join(f"`{name}`" for name in FIELDS)


def describe_csv(path, key):
    matches = []
    with path.open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["observation_key"].rstrip(" ").casefold() == key.rstrip(" ").casefold():
                matches.append({name: row[name] for name in FIELDS} | {
                    "key_hex": row["observation_key"].encode().hex().upper(),
                    "sheet_hex": row["source_sheet"].encode().hex().upper(),
                })
    return matches


def query_trace(cur, table, key):
    cur.execute(f"""
        SELECT raw_id, column_position, {SQL_FIELDS}, HEX(observation_key) AS key_hex,
               HEX(source_sheet) AS sheet_hex, CHAR_LENGTH(observation_key) AS key_characters,
               OCTET_LENGTH(observation_key) AS key_bytes, COLLATION(observation_key) AS key_collation,
               COLLATION(source_sheet) AS sheet_collation,
               CAST(observation_key AS BINARY)=CAST(%s AS BINARY) AS byte_exact
        FROM `{table}` WHERE observation_key=%s OR
            (source_file=%s AND source_row=%s AND metric_id=%s AND column_position=%s)
    """, (key, key, key.split("|")[0], key.split("|")[2], key.split("|")[3], key.split("|")[4]))
    return [dict(zip(cur.column_names, row)) for row in cur.fetchall()]


def audit_rbi_keys(cur, key=KEY, statements=None):
    bodies = {}
    for statement in artifacts() if statements is None else statements:
        name, body = re.split(r"\s+AS\s+", statement, maxsplit=1, flags=re.I)
        bodies[name.split()[-1]] = body
    category_dim = "vw_dpa_dim_rbi_category_v1"
    cte = f"WITH {category_dim} AS ({bodies[category_dim]}) "
    trusted = records(cur, """
        SELECT observation_key, HEX(observation_key) AS key_hex, raw_id, business_key_v1,
               observation_type, observation_period, category_code, category_name, category_level,
               parent_code, has_children, part_id, section_label
        FROM vw_rbi_trusted_observations_v1
    """)
    trusted_by_key = defaultdict(list)
    for row in trusted:
        trusted_by_key[row["key_hex"]].append(row)
    facts_by_key = defaultdict(list)
    for grain in ("monthly", "fy"):
        fact = bodies[f"vw_dpa_rbi_{grain}_fact_v1"]
        # Run the exact projection and JOIN from the migration with its dimension in a CTE.
        for row in records(cur, cte + f"""
            SELECT observation_key, HEX(observation_key) AS key_hex,
                   category_key, channel_key, metric_key
            FROM ({fact}) f
        """):
            facts_by_key[row["key_hex"]].append({"grain": grain, **row})
    aliases = records(cur, """
        SELECT MIN(observation_key) AS example_key, COUNT(*) AS rows_in_group,
               COUNT(DISTINCT HEX(observation_key)) AS byte_variants
        FROM vw_rbi_trusted_observations_v1
        GROUP BY observation_key HAVING COUNT(*)>1
    """)
    category_rows = records(cur, cte + f"SELECT * FROM {category_dim}")
    category_count = Counter(row["category_key"] for row in category_rows)
    discrepancies = []
    for hexkey in sorted(trusted_by_key.keys() | facts_by_key.keys(), key=lambda k: k or ""):
        source_rows, fact_rows = trusted_by_key.get(hexkey, []), facts_by_key.get(hexkey, [])
        if hexkey is None or len(source_rows) != 1 or len(fact_rows) != 1:
            discrepancies.append({"key_hex": hexkey, "trusted": source_rows, "facts": fact_rows})
    key_hex = key.encode().hex().upper()
    focus_categories = {r["category_key"] for r in facts_by_key.get(key_hex, [])}
    return {
        "csv_trace": describe_csv(ROOT / "outputs/clean/rbi_payment_indicators_long.csv", key),
        "database_trace": {table: query_trace(cur, table, key) for table in (
            "rbi_payment_indicators_raw", "vw_rbi_lineage_v1", "vw_rbi_release_observations_v1",
            "vw_rbi_trusted_observations_v1")},
        "focus_facts": facts_by_key.get(key_hex, []),
        "focus_category_rows": [row for row in category_rows if row["category_key"] in focus_categories],
        "trusted_rows": len(trusted), "fact_rows": sum(map(len, facts_by_key.values())),
        "trusted_collation_key_groups": aliases,
        "category_key_conflicts": [row for row in category_rows if category_count[row["category_key"]] > 1],
        "observation_key_discrepancies": discrepancies,
        "status": "FAIL" if aliases or discrepancies or any(n > 1 for n in category_count.values()) else "PASS",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", required=True, type=Path)
    parser.add_argument("--baseline", type=Path, help="Prior read-only audit for source-definition comparison.")
    args = parser.parse_args()
    if args.audit.exists():
        parser.error("The audit path already exists. Choose a new file.")
    password = os.getenv("MYSQL_PASSWORD")
    if password is None:
        password = getpass.getpass("MySQL password (input hidden): ")
    with mysql.connector.connect(host=os.getenv("MYSQL_HOST", "127.0.0.1"),
                                 port=int(os.getenv("MYSQL_PORT", "3306")),
                                 user=os.getenv("MYSQL_USER", "root"), password=password,
                                 database=DB, connection_timeout=10) as conn:
        with conn.cursor() as cur:
            cur.execute("START TRANSACTION READ ONLY")
            inventory = object_inventory(cur)
            remaining = {name: inventory[name] for name in TARGETS if name in inventory}
            missing = {name: kind for name, kind in REQUIRED_EXISTING.items() if inventory.get(name) != kind}
            definitions = object_definitions(cur, {name: inventory[name] for name in REQUIRED_EXISTING if name not in missing})
            report = {
                "remaining_step19_objects": remaining,
                "missing_or_wrong_source_objects": missing,
                "source_definition_sha256": {name: sha256(sql.encode()).hexdigest()
                                             for name, sql in definitions.items()},
            }
            try:
                report["source_counts"] = validate_source_only(cur)
                report["rbi_key_audit"] = audit_rbi_keys(cur)
            except (mysql.connector.Error, RuntimeError) as exc:
                report["error"] = str(exc)
            conn.rollback()
    if args.baseline:
        baseline = json.loads(args.baseline.read_text(encoding="utf-8-sig"))
        report["matches_prior_source_definitions"] = (
            report["source_definition_sha256"] == baseline["source_definition_sha256"])
    report["status"] = "PASS" if (
        not remaining and not missing and "error" not in report
        and report.get("matches_prior_source_definitions", True)
        and report["rbi_key_audit"]["status"] == "PASS"
    ) else "FAIL"
    with args.audit.open("x", encoding="utf-8") as out:
        json.dump(report, out, indent=2, default=str)
        out.write("\n")
    print(f"Read-only RBI key audit {report['status']}: {args.audit}")
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
