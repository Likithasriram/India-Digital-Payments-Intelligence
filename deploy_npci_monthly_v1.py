"""Controlled deployer for Step 18 NPCI monthly objects; production mode requires confirmation."""
import argparse
import getpass
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB_NAME = "india_digital_payments_db"
MIGRATION = ROOT / "sql/migrations/2026_11_24_002_create_npci_monthly_layer_v1.sql"
ROLLBACK = ROOT / "sql/rollback/2026_11_24_002_create_npci_monthly_layer_v1_rollback.sql"
TABLES = ["npci_monthly_observation_raw"]
VIEWS = ["vw_npci_source_lineage_v1", "vw_npci_metric_profile_v1", "vw_npci_month_profile_v1",
         "vw_npci_unresolved_metrics_v1", "vw_npci_trusted_metrics_v1", "vw_npci_monthly_fact_v1",
         "vw_npci_monthly_analytics_v1", "vw_npci_market_share_v1"]
EXPECTED_ROWS = {"UPI": 60, "IMPS": 60, "NETC": 60}


class DeploymentError(RuntimeError):
    pass


def strip_comments(sql):
    sql = re.sub(r"/\*.*?\*/", " ", sql, flags=re.S)
    return re.sub(r"(?m)^\s*--[^\n]*$", " ", sql)


def split_sql(sql):
    return [x.strip() for x in strip_comments(sql).split(";") if x.strip()]


def migration_statements():
    if not MIGRATION.is_file() or not ROLLBACK.is_file():
        raise DeploymentError("NPCI migration or rollback file is missing.")
    statements = split_sql(MIGRATION.read_text(encoding="utf-8-sig"))
    objects = []
    for statement in statements:
        match = re.match(r"(?is)^CREATE\s+(TABLE|VIEW)\s+`?([A-Za-z0-9_]+)`?\b", statement)
        if not match:
            raise DeploymentError("Migration contains an unapproved non-CREATE TABLE/VIEW statement.")
        objects.append((match.group(1).upper(), match.group(2)))
    expected = [("TABLE", TABLES[0])] + [("VIEW", name) for name in VIEWS]
    if objects != expected:
        raise DeploymentError(f"Unexpected NPCI migration object list/order: {objects}")
    drops = re.findall(r"(?i)DROP\s+VIEW\s+IF\s+EXISTS\s+`?([A-Za-z0-9_]+)`?", strip_comments(ROLLBACK.read_text(encoding="utf-8-sig")))
    if drops != list(reversed(VIEWS)):
        raise DeploymentError(f"Rollback targets are not the eight NPCI views in reverse dependency order: {drops}")
    return statements


def artifact_check():
    stmts = migration_statements()
    print(f"Artifact check PASS: one source table and {len(VIEWS)} versioned views; rollback removes only those views and retains raw data.")
    print("The migration contains no DROP/ALTER/INSERT and does not target RBI objects.")
    return stmts


def scalar(cur, sql, args=()):
    cur.execute(sql, args)
    row = cur.fetchone()
    return row[0] if row else None


def snapshot_rbi(cur):
    cur.execute("SELECT TABLE_NAME, TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND (TABLE_NAME='rbi_payment_indicators_raw' OR TABLE_NAME='vw_rbi_numeric' OR TABLE_NAME LIKE 'vw_rbi_%_v1') ORDER BY TABLE_NAME", (DB_NAME,))
    objects = cur.fetchall()
    counts = {}
    for name, kind in objects:
        if name == "rbi_payment_indicators_raw":
            counts[name] = scalar(cur, "SELECT COUNT(*) FROM rbi_payment_indicators_raw")
        elif name == "vw_rbi_numeric":
            counts[name] = scalar(cur, "SELECT COUNT(*) FROM vw_rbi_numeric")
    cur.execute("SELECT TABLE_NAME, VIEW_DEFINITION FROM information_schema.VIEWS WHERE TABLE_SCHEMA=%s AND (TABLE_NAME='vw_rbi_numeric' OR TABLE_NAME LIKE 'vw_rbi_%_v1') ORDER BY TABLE_NAME", (DB_NAME,))
    definitions = dict(cur.fetchall())
    return objects, counts, definitions


def validate(cur):
    q = lambda n: f"`{n}`"
    expected_names = TABLES + VIEWS
    cur.execute("SELECT TABLE_NAME, TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (" + ",".join(["%s"] * len(expected_names)) + ")", (DB_NAME, *expected_names))
    present = dict(cur.fetchall())
    if present.get(TABLES[0]) != "BASE TABLE":
        raise DeploymentError("NPCI raw table is missing or is not a base table.")
    if any(present.get(name) != "VIEW" for name in VIEWS):
        raise DeploymentError(f"NPCI view inventory mismatch: {present}")

    counts = {
        "raw_metric_rows": scalar(cur, f"SELECT COUNT(*) FROM {q(TABLES[0])}"),
        "lineage_rows": scalar(cur, "SELECT COUNT(*) FROM vw_npci_source_lineage_v1"),
        "trusted_metric_rows": scalar(cur, "SELECT COUNT(*) FROM vw_npci_trusted_metrics_v1"),
        "unresolved_candidate_rows": scalar(cur, "SELECT COUNT(*) FROM vw_npci_unresolved_metrics_v1"),
        "complete_month_rows": scalar(cur, "SELECT COUNT(*) FROM vw_npci_monthly_fact_v1"),
        "analytics_rows": scalar(cur, "SELECT COUNT(*) FROM vw_npci_monthly_analytics_v1"),
        "market_share_rows": scalar(cur, "SELECT COUNT(*) FROM vw_npci_market_share_v1"),
        "missing_numeric_rows": scalar(cur, f"SELECT COUNT(*) FROM {q(TABLES[0])} WHERE value_status='MISSING'"),
        "source_trace_missing": scalar(cur, f"SELECT COUNT(*) FROM {q(TABLES[0])} WHERE source_file='' OR source_sheet='' OR source_row=0 OR source_month_label=''"),
        "duplicate_observation_keys": scalar(cur, f"SELECT COUNT(*) FROM (SELECT observation_key FROM {q(TABLES[0])} GROUP BY observation_key HAVING COUNT(*)>1) d"),
    }
    if counts["raw_metric_rows"] == 0:
        if any(counts[k] != 0 for k in ("lineage_rows", "trusted_metric_rows", "unresolved_candidate_rows",
                                        "complete_month_rows", "analytics_rows", "market_share_rows")):
            raise DeploymentError("Empty raw table produced nonempty reporting views.")
        return counts, {}
    exp = {"raw_metric_rows": 660, "lineage_rows": 660, "trusted_metric_rows": 660,
           "unresolved_candidate_rows": 0, "complete_month_rows": 180, "analytics_rows": 180,
           "market_share_rows": 180, "missing_numeric_rows": 52, "source_trace_missing": 0,
           "duplicate_observation_keys": 0}
    for key, want in exp.items():
        if counts[key] != want:
            raise DeploymentError(f"Post-deployment validation {key}: got {counts[key]}, expected {want}.")

    cur.execute("SELECT product_code, COUNT(*) FROM vw_npci_monthly_fact_v1 GROUP BY product_code")
    products = dict(cur.fetchall())
    if products != EXPECTED_ROWS:
        raise DeploymentError(f"Product/month fact counts mismatch: {products}")
    checks = {
        "period_key_duplicates": scalar(cur, "SELECT COUNT(*) FROM (SELECT product_code,observation_period FROM vw_npci_monthly_fact_v1 GROUP BY product_code,observation_period HAVING COUNT(*)<>1) d"),
        "market_share_periods_not_100": scalar(cur, "SELECT COUNT(*) FROM (SELECT observation_period, SUM(volume_share_pct) sv, SUM(value_share_pct) sa, COUNT(volume_share_pct) cv, COUNT(value_share_pct) ca FROM vw_npci_market_share_v1 GROUP BY observation_period HAVING cv<>3 OR ca<>3 OR ABS(sv-100)>0.0000001 OR ABS(sa-100)>0.0000001) d"),
        "average_ticket_missing": scalar(cur, "SELECT COUNT(*) FROM vw_npci_monthly_analytics_v1 WHERE average_transaction_value_rs IS NULL"),
        "expected_mom_values_missing": scalar(cur, "SELECT COUNT(*) FROM vw_npci_monthly_analytics_v1 WHERE observation_period>='2021-05-01' AND volume_mom_pct IS NULL"),
        "expected_yoy_values_missing": scalar(cur, "SELECT COUNT(*) FROM vw_npci_monthly_analytics_v1 WHERE observation_period>='2022-04-01' AND volume_yoy_pct IS NULL"),
        "basis_misclassification": scalar(cur, "SELECT COUNT(*) FROM vw_npci_source_lineage_v1 WHERE (metric_code='BANKS_LIVE' AND measurement_basis<>'STOCK_SNAPSHOT') OR (metric_code='TAG_ISSUANCE' AND measurement_basis<>'FY_TO_DATE') OR (metric_code='ANNUAL_PASS_VOLUME' AND measurement_basis<>'UNSPECIFIED') OR (product_code='NETC' AND metric_code IN ('TXN_VOLUME','TXN_VALUE') AND measurement_basis<>'MONTH_TO_DATE')"),
        "unit_misclassification": scalar(cur, "SELECT COUNT(*) FROM vw_npci_source_lineage_v1 WHERE (metric_code='BANKS_LIVE' AND normalized_unit<>'banks') OR (metric_code='TXN_VOLUME' AND normalized_unit<>'million') OR (metric_code='TXN_VALUE' AND normalized_unit<>'crore') OR (metric_code='TAG_ISSUANCE' AND normalized_unit<>'nos') OR (metric_code='ANNUAL_PASS_VOLUME' AND normalized_unit<>'million')"),
    }
    for key, want in {"period_key_duplicates": 0, "market_share_periods_not_100": 0,
                      "average_ticket_missing": 0, "expected_mom_values_missing": 0,
                      "expected_yoy_values_missing": 0, "basis_misclassification": 0,
                      "unit_misclassification": 0}.items():
        if checks[key] != want:
            raise DeploymentError(f"Post-deployment check {key}: got {checks[key]}, expected {want}.")
    counts.update(checks)
    return counts, products


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check-artifacts", action="store_true")
    ap.add_argument("--preflight-only", action="store_true")
    ap.add_argument("--apply", action="store_true", help="Apply versioned NPCI DDL after explicit confirmation.")
    args = ap.parse_args()
    statements = artifact_check()
    if args.check_artifacts:
        return 0
    if not (args.preflight_only or args.apply):
        ap.error("Choose --check-artifacts, --preflight-only, or --apply.")
    try:
        import mysql.connector
    except ImportError as exc:
        raise DeploymentError("Install mysql-connector-python in the active environment.") from exc
    password = os.getenv("MYSQL_PASSWORD") or getpass.getpass("MySQL password (input hidden): ")
    conn = mysql.connector.connect(host=os.getenv("MYSQL_HOST", "127.0.0.1"),
                                   port=int(os.getenv("MYSQL_PORT", "3306")),
                                   user=os.getenv("MYSQL_USER", "root"), password=password,
                                   database=DB_NAME, connection_timeout=10)
    cur = conn.cursor()
    created = []
    try:
        before_rbi = snapshot_rbi(cur)
        cur.execute("SELECT VERSION(), @@SESSION.sql_mode")
        version, sql_mode = cur.fetchone()
        if not str(version).startswith("8.") or "ONLY_FULL_GROUP_BY" not in sql_mode:
            raise DeploymentError(f"Requires MySQL 8 with ONLY_FULL_GROUP_BY enabled; got {version}; {sql_mode}")
        names = TABLES + VIEWS
        cur.execute("SELECT TABLE_NAME,TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (" + ",".join(["%s"]*len(names)) + ")", (DB_NAME, *names))
        existing = dict(cur.fetchall())
        if existing:
            if existing == {TABLES[0]: "BASE TABLE", **{name: "VIEW" for name in VIEWS}}:
                counts, products = validate(cur)
                print("NPCI v1 objects already deployed; idempotent validation PASS.")
                print(counts); print(products)
                return 0
            if existing != {TABLES[0]: "BASE TABLE"}:
                raise DeploymentError(f"Partial/conflicting NPCI v1 object set; refusing to overwrite: {existing}")
            cur.execute(f"SHOW COLUMNS FROM `{TABLES[0]}`")
            columns = {r[0] for r in cur.fetchall()}
            required = {"observation_key", "product_code", "observation_period", "metric_code", "normalized_value", "source_file", "source_row"}
            if not required <= columns:
                raise DeploymentError("Existing raw table has an unexpected schema; refusing to create views.")
        if args.preflight_only:
            print(f"Read-only preflight PASS: MySQL {version}; ONLY_FULL_GROUP_BY enabled; {len(names)} NPCI target names absent.")
            print(f"RBI objects found and snapshotted: {len(before_rbi[0])}; no RBI DDL is in the migration.")
            return 0
        if input("Type APPLY NPCI MONTHLY V1 to create the NPCI table and eight views: ").strip() != "APPLY NPCI MONTHLY V1":
            print("Confirmation did not match; no DDL executed.")
            return 2
        for statement in statements:
            match = re.match(r"(?is)^CREATE\s+(TABLE|VIEW)\s+`?([A-Za-z0-9_]+)`?\b", statement)
            kind, name = match.group(1).upper(), match.group(2)
            if kind == "TABLE" and name in existing:
                continue
            try:
                cur.execute(statement)
                created.append((kind, name))
                print(f"Created {kind.lower()} {name}")
            except Exception as exc:
                raise DeploymentError(f"CREATE {kind} {name} failed: {exc}\nStatement: {statement[:1600]}") from exc
        counts, products = validate(cur)
        after_rbi = snapshot_rbi(cur)
        if before_rbi != after_rbi:
            raise DeploymentError("RBI object inventory, counts, or view definitions changed unexpectedly.")
        print("NPCI v1 DDL validation PASS (empty raw table baseline).")
        print(counts); print(products)
        return 0
    except Exception as exc:
        print(f"NPCI deployment stopped: {exc}", file=sys.stderr)
        # MySQL DDL implicitly commits. Remove only this run's acknowledged views.
        for kind, name in reversed(created):
            if kind == "VIEW":
                try: cur.execute(f"DROP VIEW IF EXISTS `{DB_NAME}`.`{name}`")
                except Exception as cleanup: print(f"Cleanup failed for {name}: {cleanup}", file=sys.stderr)
            elif kind == "TABLE":
                try:
                    if scalar(cur, f"SELECT COUNT(*) FROM `{DB_NAME}`.`{name}`") == 0:
                        cur.execute(f"DROP TABLE `{DB_NAME}`.`{name}`")
                    else:
                        print(f"Data-bearing table retained after failure: {name}", file=sys.stderr)
                except Exception as cleanup: print(f"Table cleanup failed for {name}: {cleanup}", file=sys.stderr)
        return 1
    finally:
        cur.close(); conn.close()


if __name__ == "__main__":
    raise SystemExit(main())
