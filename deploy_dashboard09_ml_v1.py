"""Control Dashboard 09 preflight, deployment, validation and rollback."""

import argparse
import getpass
import json
import warnings

import mysql.connector

import import_dashboard09_ml_v1 as release


ROOT = release.BASE.ROOT
VERSION = "2026_12_03_005_create_dashboard09_ml_reporting_v1"
MIGRATION = ROOT / "sql/migrations" / f"{VERSION}.sql"
ROLLBACK = ROOT / "sql/rollback" / f"{VERSION}_rollback.sql"
HASHES = {
    MIGRATION: "19aee50704457d05dd608bfe6e3154729eb63b2b7dafbea5f9733c5ae423acf8",
    ROLLBACK: "03495506cf1dafc931865134fbad4a3e97267471a7d26cdd1e2ab7f3dd375d7e",
    ROOT / "import_dashboard09_ml_v1.py": "174d617a1a211df60896b6ebb065fadf09f7fe3ad8787d9845adf1957c439dbc",
}
TABLES = {"dpa_ml_release_v1", *release.TABLES}
VIEWS = {f"vw_dpa_ml_{name}_v1" for name in ("month", "series", "evaluation", "monthly", "monthly_interval",
                                                "anomaly_score", "anomaly_month", "anomaly_event")}
OBJECTS = TABLES | VIEWS


def verify_scripts():
    for path, expected in HASHES.items():
        if release.FINAL.sha(path) != expected:
            raise ValueError(f"Tested artifact hash mismatch: {path.name}")


def inventory(cursor):
    cursor.execute("SELECT TABLE_NAME, TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=DATABASE()")
    return dict(cursor.fetchall())


def upstream(cursor):
    definitions = []
    for name in (release.VIEW, "vw_dpa_dim_month_v1"):
        cursor.execute(f"SHOW CREATE VIEW {name}")
        definitions.append(cursor.fetchone())
    other_objects = {k: v for k, v in inventory(cursor).items() if k not in OBJECTS}
    return other_objects, definitions, release.digest(sorted(release.read_live_history(cursor), key=release.canonical))


def check_server(cursor, write):
    cursor.execute("SELECT VERSION(), @@version_comment, @@server_uuid, DATABASE(), @@read_only, @@super_read_only")
    version, description, uuid, schema, read_only, super_read_only = cursor.fetchone()
    parts = tuple(map(int, version.split("-")[0].split(".")))
    if ("mariadb" in f"{version} {description}".lower() or parts[0] != 8 or parts < (8, 0, 16)
            or schema != release.BASE.DB_NAME):
        raise ValueError(f"Unsupported server or schema: {version} {schema}")
    if write and (read_only or super_read_only):
        raise ValueError("Target server is read-only")
    cursor.execute("SELECT SUPPORT FROM information_schema.ENGINES WHERE ENGINE='InnoDB'")
    support = cursor.fetchone()
    if not support or support[0] not in ("YES", "DEFAULT"):
        raise ValueError("InnoDB is unavailable")
    print(f"Target MySQL {version} | schema {schema} | server UUID {uuid}")
    return uuid


def validate_installed(cursor, payload, provenance):
    expected_sha = release.digest({"provenance": provenance,
                                   "rows": {k: sorted(v, key=release.canonical) for k, v in payload.items()}})
    cursor.execute("SELECT release_id, model_version, release_sha256, source_system, provenance FROM dpa_ml_release_v1")
    rows = cursor.fetchall()
    if len(rows) != 1 or rows[0][:4] != (1, provenance["registry_sha256"], expected_sha, "LIVE_MYSQL"):
        raise ValueError("Installed release identity does not match validated inputs")
    if release.canonical(json.loads(rows[0][4])) != release.canonical(provenance):
        raise ValueError("Installed provenance differs")
    for name, fields in release.TABLES.items():
        columns = fields.split()
        cursor.execute(f"SELECT {', '.join(columns)} FROM {name}")
        if release.normalized_rows(cursor.fetchall(), columns) != release.normalized_rows(payload[name], columns):
            raise ValueError(f"Installed content differs: {name}")
    checks = (
        ("SELECT COUNT(*), SUM(is_selected_model) FROM vw_dpa_ml_evaluation_v1", (60, 12)),
        ("SELECT COUNT(*), MIN(month_key), MAX(month_key) FROM vw_dpa_ml_month_v1", (72, release.BASE.MONTHS[0], release.FUTURE.TARGETS[-1])),
        ("SELECT COUNT(*) FROM vw_dpa_ml_series_v1", (6,)),
        ("SELECT COUNT(*), SUM(record_type='ACTUAL'), SUM(record_type='HOLDOUT'), SUM(record_type='FUTURE') FROM vw_dpa_ml_monthly_v1", (504, 360, 72, 72)),
        ("SELECT COUNT(*), COUNT(lower_80), COUNT(lower_95) FROM vw_dpa_ml_monthly_interval_v1 WHERE record_type='FUTURE'", (72, 72, 48)),
        ("SELECT COUNT(*), COUNT(anomaly_score), COUNT(method_decision), SUM(method_decision) FROM vw_dpa_ml_anomaly_score_v1", (720, 222, 174, 10)),
        ("SELECT COUNT(*), SUM(event_flag IS NULL) FROM vw_dpa_ml_anomaly_month_v1", (360, 192)),
        ("SELECT COUNT(*) FROM vw_dpa_ml_anomaly_event_v1", (10,)),
    )
    for statement, expected in checks:
        cursor.execute(statement)
        if cursor.fetchall() != [expected]:
            raise ValueError(f"Reporting view reconciliation failed: {statement}")


def sql_file(cursor, path):
    sql = "\n".join(line for line in path.read_text(encoding="utf-8").splitlines()
                    if not line.lstrip().startswith("--"))
    for statement in sql.split(";"):
        if statement.strip():
            cursor.execute(statement.strip())


def run(connection, action, artifacts):
    connection.start_transaction(readonly=True, consistent_snapshot=True, isolation_level="REPEATABLE READ")
    with connection.cursor() as cursor:
        uuid = check_server(cursor, action in ("apply", "rollback"))
        before = upstream(cursor)
        current = inventory(cursor)
        present = OBJECTS & current.keys()
        if any(current[name] != ("BASE TABLE" if name in TABLES else "VIEW") for name in present):
            raise ValueError("Dashboard 09 object name collision")
        if action == "apply" and present:
            raise ValueError("Dashboard 09 names already exist. Validate the existing release or review partial deployment.")
        if action == "validate" and present != OBJECTS:
            raise ValueError("Dashboard 09 deployment is missing objects")
        if artifacts is not None:
            payload, provenance = release.build_payload(artifacts, release.read_live_history(cursor))
            if action == "validate" or (action == "preflight" and present == OBJECTS):
                validate_installed(cursor, payload, provenance)
            if action == "preflight" and present and present != OBJECTS:
                raise ValueError("Partial Dashboard 09 object set exists")
    connection.rollback()
    if action in ("preflight", "validate"):
        print(f"PASS: read-only {action}; Dashboard 09 objects present: {len(present)}/{len(OBJECTS)}")
        return
    if action == "rollback" and not present:
        print("PASS: no Dashboard 09 objects to roll back")
        return
    phrase = f"{action.upper()} DASHBOARD09 V1 {uuid}"
    if input(f"Type {phrase} to proceed: ") != phrase:
        raise ValueError("Confirmation did not match. No changes made.")
    with connection.cursor() as cursor:
        if inventory(cursor) != current:
            raise ValueError("Target inventory changed after preflight. Restart the procedure.")
        sql_file(cursor, MIGRATION if action == "apply" else ROLLBACK)
    connection.commit()
    if action == "apply" and release.import_release(connection, artifacts) != "IMPORTED":
        raise ValueError("Import did not create the expected release")
    connection.start_transaction(readonly=True, consistent_snapshot=True, isolation_level="REPEATABLE READ")
    with connection.cursor() as cursor:
        if upstream(cursor) != before:
            raise ValueError("Upstream inventory, key view definitions, or source rows changed during the operation")
        expected_objects = OBJECTS if action == "apply" else set()
        if OBJECTS & inventory(cursor).keys() != expected_objects:
            raise ValueError("Unexpected Dashboard 09 object inventory after operation")
        if action == "apply":
            validate_installed(cursor, payload, provenance)
    connection.rollback()
    print(f"PASS: {action}; upstream checks unchanged")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("preflight", "apply", "validate", "rollback"))
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--user", required=True)
    args = parser.parse_args()
    try:
        verify_scripts()
        artifacts = release.load_artifacts() if args.action != "rollback" else None
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
        with mysql.connector.connect(host=args.host, port=args.port, user=args.user, password=password,
                                     database=release.BASE.DB_NAME, connection_timeout=10) as connection:
            run(connection, args.action, artifacts)
    except (mysql.connector.Error, ValueError, KeyError, OSError, EOFError, getpass.GetPassWarning) as error:
        parser.exit(1, f"Dashboard 09 {args.action} failed: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
