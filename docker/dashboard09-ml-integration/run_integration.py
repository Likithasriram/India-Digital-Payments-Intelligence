"""Exercise Dashboard 09 migration, import, views, and rollback in isolated Docker MySQL."""

import copy
import os
import secrets
import subprocess
import sys
import time
from pathlib import Path

import mysql.connector


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import import_dashboard09_ml_v1 as release
from npci_monthly_import import FIELDS, build_rows


IMAGE = "mysql:8.0.44"
MIGRATION = "2026_12_03_005_create_dashboard09_ml_reporting_v1"


def docker(*args, env=None, check=True):
    result = subprocess.run(["docker", *args], env=env, capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=300)
    if check and result.returncode:
        raise RuntimeError(f"docker {args[0]} failed: {result.stderr.strip()}")
    return result


def statements(path):
    script = "\n".join(line for line in path.read_text(encoding="utf-8-sig").splitlines()
                       if not line.lstrip().startswith("--"))
    return [sql.strip() for sql in script.split(";") if sql.strip()]


def execute(cursor, path):
    for statement in statements(path):
        cursor.execute(statement)


def assert_rows(cursor, sql, expected):
    cursor.execute(sql)
    actual = cursor.fetchall()
    if actual != expected:
        raise AssertionError(f"{sql}: expected {expected!r}, got {actual!r}")


def upstream_signature(cursor):
    signature = []
    for name in ("vw_dpa_forecast_monthly_v1", "vw_dpa_dim_month_v1", "vw_npci_monthly_analytics_v1"):
        cursor.execute(f"SHOW CREATE VIEW {name}")
        signature.append(cursor.fetchone())
    for name in ("vw_dpa_forecast_monthly_v1", "vw_dpa_dim_month_v1", "npci_monthly_observation_raw"):
        cursor.execute(f"SELECT * FROM {name}")
        signature.append(release.normalized_rows(cursor.fetchall(), cursor.column_names))
    return signature


def exercise(connection, artifacts):
    migration = ROOT / "sql/migrations" / f"{MIGRATION}.sql"
    rollback = ROOT / "sql/rollback" / f"{MIGRATION}_rollback.sql"
    with connection.cursor() as cursor:
        execute(cursor, ROOT / "sql/migrations/2026_11_24_002_create_npci_monthly_layer_v1.sql")
        source_rows, _, _ = build_rows()
        cursor.executemany(f"INSERT INTO npci_monthly_observation_raw ({', '.join(FIELDS)}) "
                           f"VALUES ({', '.join(['%s'] * len(FIELDS))})", source_rows)
        unified = ROOT / "sql/migrations/2026_11_24_003_create_unified_analytics_v1.sql"
        cursor.execute(next(sql for sql in statements(unified) if sql.startswith("CREATE VIEW vw_dpa_forecast_monthly_v1 AS")))
        cursor.execute("CREATE VIEW vw_dpa_dim_month_v1 AS "
                       "SELECT DISTINCT observation_period AS month_key FROM vw_npci_monthly_analytics_v1")
        before = upstream_signature(cursor)
        execute(cursor, migration)
    connection.commit()
    if release.import_release(connection, artifacts) != "IMPORTED" or release.import_release(connection, artifacts) != "UNCHANGED":
        raise AssertionError("Import or exact re-import failed")
    changed = copy.deepcopy(artifacts)
    changed[-1]["limitations"].append("different release")
    try:
        release.import_release(connection, changed)
    except ValueError as error:
        if "different immutable" not in str(error):
            raise
    else:
        raise AssertionError("Different content was accepted for the immutable release")
    with connection.cursor() as cursor:
        assert_rows(cursor, "SELECT COUNT(*) FROM vw_dpa_ml_series_v1", [(6,)])
        assert_rows(cursor, "SELECT COUNT(*), SUM(is_selected_model) FROM vw_dpa_ml_evaluation_v1", [(60, 12)])
        assert_rows(cursor, "SELECT record_type, COUNT(*) FROM vw_dpa_ml_monthly_v1 GROUP BY record_type ORDER BY record_type",
                    [("ACTUAL", 360), ("HOLDOUT", 72), ("FUTURE", 72)])
        assert_rows(cursor, "SELECT COUNT(*), MIN(month_key), MAX(month_key) FROM vw_dpa_ml_month_v1",
                    [(72, release.date(2021, 4, 1), release.date(2027, 3, 1))])
        assert_rows(cursor, "SELECT COUNT(*) FROM vw_dpa_ml_month_v1 WHERE fiscal_year='2026-27'", [(12,)])
        assert_rows(cursor, "SELECT COUNT(*), COUNT(lower_80), COUNT(lower_95) FROM vw_dpa_ml_monthly_interval_v1 WHERE record_type='FUTURE'",
                    [(72, 72, 48)])
        assert_rows(cursor, "SELECT COUNT(*), COUNT(anomaly_score), COUNT(method_decision), SUM(method_decision) FROM vw_dpa_ml_anomaly_score_v1",
                    [(720, 222, 174, 10)])
        assert_rows(cursor, "SELECT COUNT(*) FROM vw_dpa_ml_anomaly_month_v1", [(360,)])
        assert_rows(cursor, "SELECT COUNT(*) FROM vw_dpa_ml_anomaly_event_v1", [(10,)])
        assert_rows(cursor, "SELECT COUNT(*) FROM vw_dpa_ml_anomaly_month_v1 WHERE methods_decided=0 AND event_flag IS NULL", [(192,)])
        if before != upstream_signature(cursor):
            raise AssertionError("An existing upstream object changed")
        cursor.execute("SELECT series_key, month_key FROM vw_dpa_ml_anomaly_event_v1 ORDER BY series_key, month_key LIMIT 1")
        anomaly_key = cursor.fetchone()
        cursor.execute("""UPDATE dpa_ml_anomaly_v1 SET status='FLAGGED', anomaly_score=10, threshold_score=3.5
                          WHERE series_key=%s AND month_key=%s AND status<>'FLAGGED'""", anomaly_key)
        assert_rows(cursor, "SELECT SUM(method_decision) FROM vw_dpa_ml_anomaly_score_v1", [(11,)])
        assert_rows(cursor, "SELECT COUNT(*) FROM vw_dpa_ml_anomaly_event_v1", [(10,)])
    connection.rollback()
    with connection.cursor() as cursor:
        execute(cursor, rollback)
        execute(cursor, rollback)
        assert_rows(cursor, """SELECT COUNT(*) FROM information_schema.TABLES WHERE TABLE_SCHEMA=DATABASE()
                   AND (TABLE_NAME LIKE 'dpa_ml_%' OR TABLE_NAME LIKE 'vw_dpa_ml_%')""", [(0,)])
        if before != upstream_signature(cursor):
            raise AssertionError("Rollback changed an existing upstream object")
        execute(cursor, migration)
    connection.commit()
    if release.import_release(connection, artifacts) != "IMPORTED":
        raise AssertionError("Post-rollback redeployment failed")
    print("PASS: migration, exact re-import, release conflict rejection, views, NULLs, deduplication, rollback and redeploy.")


def main():
    artifacts = release.load_artifacts()
    docker("info", "--format", "{{.ServerVersion}}")
    name = f"dashboard09-ml-it-{secrets.token_hex(6)}"
    password = secrets.token_urlsafe(24)
    env = dict(os.environ, MYSQL_ROOT_PASSWORD=password)
    docker("run", "--detach", "--rm", "--name", name, "--publish", "127.0.0.1::3306",
           "--env", "MYSQL_ROOT_PASSWORD", "--env", f"MYSQL_DATABASE={release.BASE.DB_NAME}", IMAGE, env=env)
    try:
        port = int(docker("port", name, "3306/tcp").stdout.strip().rsplit(":", 1)[1])
        for attempt in range(45):
            try:
                connection = mysql.connector.connect(host="127.0.0.1", port=port, user="root", password=password,
                                                     database=release.BASE.DB_NAME, connection_timeout=2)
            except mysql.connector.Error:
                if attempt == 44:
                    raise RuntimeError("Isolated Docker MySQL did not become ready") from None
                time.sleep(2)
            else:
                with connection:
                    exercise(connection, artifacts)
                return 0
    finally:
        cleanup = docker("stop", name, check=False)
        if cleanup.returncode:
            print(f"Docker cleanup could not stop {name}: {cleanup.stderr.strip()}", file=sys.stderr)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, subprocess.SubprocessError, OSError) as error:
        print(f"Docker integration failed: {error}", file=sys.stderr)
        raise SystemExit(1) from None
