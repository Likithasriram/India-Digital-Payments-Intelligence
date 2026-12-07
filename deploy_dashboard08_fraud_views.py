"""Guarded additive deployment of the Dashboard 08 fraud views."""
import argparse
import getpass
import hashlib
import json
import os
import re
import runpy
import warnings
from collections import Counter
from pathlib import Path

import mysql.connector

from deploy_unified_analytics_v1 import DB, object_definitions, object_inventory, split_sql

ROOT = Path(__file__).resolve().parent
MIGRATION = ROOT / "sql/migrations/2026_12_02_004_create_dashboard08_fraud_views.sql"
ROLLBACK = ROOT / "sql/rollback/2026_12_02_004_create_dashboard08_fraud_views_rollback.sql"
TARGETS = ("vw_dpa_rbi_fraud_monthly_status_v1", "vw_dpa_rbi_fraud_release_history_v1")
DEPENDENCIES = {
    "vw_dpa_dim_month_v1", "vw_dpa_dim_metric_v1", "vw_dpa_rbi_monthly_fact_v1",
    "vw_rbi_unresolved_conflicts_v1", "vw_rbi_lineage_v1", "vw_rbi_trusted_observations_v1",
}
LOCK = "dpa_dashboard08_fraud_views_v1"


def artifacts():
    creates = split_sql(MIGRATION.read_text(encoding="utf-8-sig"))
    drops = split_sql(ROLLBACK.read_text(encoding="utf-8-sig"))
    prefixes = tuple(
        re.match(r"CREATE SQL SECURITY INVOKER VIEW ([a-z_0-9]+) AS\b", stmt, re.I)
        for stmt in creates
    )
    if (not all(prefixes) or tuple(match[1] for match in prefixes) != TARGETS
            or any(re.search(r"\b(?:ALTER|DROP|INSERT|UPDATE|DELETE|REPLACE|TRUNCATE|CREATE)\b", stmt[6:], re.I)
                   for stmt in creates)):
        raise ValueError("Migration must contain only the two additive invoker-security views.")
    if drops != [f"DROP VIEW IF EXISTS {name}" for name in reversed(TARGETS)]:
        raise ValueError("Rollback must drop only the two Dashboard 08 views.")
    return creates, drops


def evidence_hashes():
    files = (MIGRATION, ROLLBACK, Path(__file__).resolve(),
             ROOT / "21_validate_powerbi_fraud.py", ROOT / "docker/unified-analytics-integration/run_integration.py")
    return {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def reference():
    spec = runpy.run_path(str(ROOT / "21_validate_powerbi_fraud.py"))
    errors, expected = spec["source_checks"]()
    if errors:
        raise ValueError(f"Offline source verification failed ({len(errors)} issues).")
    return spec["LIVE_QUERIES"], expected


def reconcile(cursor, source, start=0, stop=None):
    queries, expected = source
    results = {}
    for (label, sql), data in zip(queries[start:stop], expected[start:stop]):
        cursor.execute(sql)
        actual, required = Counter(cursor.fetchall()), Counter(data)
        missing, extra = sum((required - actual).values()), sum((actual - required).values())
        results[label] = {"expected": len(data), "actual": sum(actual.values()), "missing": missing, "extra": extra}
        if missing or extra:
            raise ValueError(f"{label}: {missing} missing/different, {extra} extra/different.")
    return results


def deploy(cursor, source):
    creates, drops = artifacts()
    cursor.execute("SELECT DATABASE(), GET_LOCK(%s, 10)", (LOCK,))
    database, locked = cursor.fetchone()
    if locked != 1:
        raise ValueError("Another Dashboard 08 deployment is running.")
    created = []
    try:
        if database != DB:
            raise ValueError("Connected schema is not india_digital_payments_db.")
        before = object_inventory(cursor)
        missing = sorted(name for name in DEPENDENCIES if before.get(name) != "VIEW")
        if missing:
            raise ValueError(f"Missing view dependencies: {', '.join(missing)}.")
        present = {name: before[name] for name in TARGETS if name in before}
        if present and present != dict.fromkeys(TARGETS, "VIEW"):
            raise ValueError("A partial or conflicting target inventory was found. Review before deployment.")
        checks = reconcile(cursor, source, stop=4)
        if present:
            checks.update(reconcile(cursor, source, start=4))
            cursor.execute("SELECT TABLE_NAME, SECURITY_TYPE FROM information_schema.VIEWS "
                           "WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (%s,%s)", (DB, *TARGETS))
            if dict(cursor.fetchall()) != dict.fromkeys(TARGETS, "INVOKER"):
                raise ValueError("Existing Dashboard 08 views must use invoker security.")
            return {"action": "NO_CHANGE", "comparisons": checks}
        definitions = object_definitions(cursor, before)
        for name, statement in zip(TARGETS, creates):
            cursor.execute(statement)
            created.append(name)
        checks.update(reconcile(cursor, source, start=4))
        if (object_inventory(cursor) != {**before, **dict.fromkeys(TARGETS, "VIEW")}
                or object_definitions(cursor, before) != definitions):
            raise ValueError("Existing schema inventory or definitions changed during deployment.")
        return {"action": "CREATED", "comparisons": checks}
    except Exception:
        for name, statement in zip(reversed(TARGETS), drops):
            if name in created:
                cursor.execute(statement)
        raise
    finally:
        cursor.execute("SELECT RELEASE_LOCK(%s)", (LOCK,))
        cursor.fetchone()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Create both validated views in the target database.")
    parser.add_argument("--integration-report", type=Path, help="Passing isolated integration report for these artifacts.")
    args = parser.parse_args()
    artifacts()
    if not args.apply:
        print("Artifact check PASS. No database connection opened.")
        return
    if not args.integration_report:
        parser.error("--apply requires a passing --integration-report.")
    report = json.loads(args.integration_report.read_text(encoding="utf-8-sig"))
    integration = report.get("dashboard08", {})
    if (report.get("status") != "PASS" or report.get("production_database_touched") is not False
            or report.get("port") == 3306 or integration.get("status") != "PASS"
            or integration.get("artifact_sha256") != evidence_hashes()):
        parser.error("Integration evidence must pass on an isolated port with the current artifact hashes.")
    host = os.getenv("MYSQL_HOST", "127.0.0.1")
    port = int(os.getenv("MYSQL_PORT", "3306"))
    user = os.getenv("MYSQL_USER", "root")
    if input(f"Target {host}:{port}/{DB}. Type APPLY DASHBOARD 08 to proceed: ") != "APPLY DASHBOARD 08":
        parser.error("Deployment confirmation did not match.")
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        password = getpass.getpass("MySQL password (input hidden): ")
    with mysql.connector.connect(host=host, port=port, user=user, password=password, database=DB,
                                 connection_timeout=10) as connection:
        with connection.cursor() as cursor:
            print(json.dumps(deploy(cursor, reference()), indent=2))


if __name__ == "__main__":
    try:
        main()
    except mysql.connector.Error as exc:
        raise SystemExit(f"MySQL deployment failed (error {exc.errno}).") from None
    except (OSError, ValueError, EOFError, getpass.GetPassWarning) as exc:
        raise SystemExit(str(exc)) from None
