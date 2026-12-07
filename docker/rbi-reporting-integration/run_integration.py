"""Isolated MySQL 8.0.44 RBI reporting integration test; never targets production."""
from __future__ import annotations

import argparse
import csv
import getpass
import json
import os
import secrets
import socket
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMPOSE = Path(__file__).resolve().parent / "compose.yaml"
CSV_PATH = ROOT / "outputs/clean/rbi_payment_indicators_long.csv"
DB = "india_digital_payments_db"
PORT = 3307
EXPECTED = {"raw_rows": 33420, "numeric_rows": 33417, "trusted_rows": 10720,
            "release_rows": 33007, "conflict_groups": 51, "quarantined_rows": 410,
            "numeric_mismatches": 0}


def docker(*args: str, env=None, check=True):
    result = subprocess.run(["docker", *args], cwd=ROOT, env=env, text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if check and result.returncode:
        raise RuntimeError(f"docker {' '.join(args)} failed ({result.returncode}): {result.stdout[-8000:]}")
    return result


def port_free():
    with socket.socket() as sock:
        return sock.connect_ex(("127.0.0.1", PORT)) != 0


def load_mysql():
    try:
        import mysql.connector
        return mysql.connector
    except ImportError as exc:
        raise RuntimeError("Install mysql-connector-python in the active environment.") from exc


def connect(connector, password, retries=60):
    last = None
    for _ in range(retries):
        try:
            return connector.connect(host="127.0.0.1", port=PORT, user="root",
                                     password=password, database=DB, connection_timeout=3)
        except Exception as exc:
            last = exc
            time.sleep(2)
    raise RuntimeError(f"Isolated MySQL did not become ready: {last}")


def create_raw_and_import(connector, password):
    conn = connect(connector, password)
    cur = conn.cursor()
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        columns = reader.fieldnames or []
        if not columns or "raw_id" in columns:
            raise RuntimeError("Unexpected cleaned CSV header; raw_id is expected to be generated.")
        # Match the inventoried schema: generated BIGINT raw_id, all 39 ETL fields LONGTEXT.
        col_sql = ", ".join(f"`{c}` LONGTEXT NULL" for c in columns)
        cur.execute(f"CREATE TABLE `{DB}`.`rbi_payment_indicators_raw` (raw_id BIGINT NOT NULL AUTO_INCREMENT PRIMARY KEY, {col_sql}) ENGINE=InnoDB")
        cur.execute("SET SESSION sql_mode = CONCAT(@@SESSION.sql_mode, ',ONLY_FULL_GROUP_BY')")
        insert = (f"INSERT INTO `{DB}`.`rbi_payment_indicators_raw` "
                  f"({', '.join('`'+c+'`' for c in columns)}) VALUES "
                  f"({', '.join(['%s'] * len(columns))})")
        batch = []
        for row in reader:
            batch.append(tuple(row[c] or None for c in columns))
            if len(batch) == 500:
                cur.executemany(insert, batch); conn.commit(); batch.clear()
        if batch:
            cur.executemany(insert, batch); conn.commit()
    cur.execute(f"CREATE VIEW `{DB}`.`vw_rbi_numeric` AS SELECT observation_key, source_file, reporting_period, reporting_fy, category_name, metric, unit, observation_period, CAST(TRIM(value) AS DECIMAL(30,18)) AS numeric_value FROM `{DB}`.`rbi_payment_indicators_raw` WHERE value_status IN ('ok','text_ok')")
    conn.commit()
    cur.close(); conn.close()


def run_deployer(password):
    env = os.environ.copy()
    env.update(MYSQL_HOST="127.0.0.1", MYSQL_PORT=str(PORT), MYSQL_USER="root", MYSQL_PASSWORD=password)
    return subprocess.run([sys.executable, str(ROOT / "deploy_rbi_reporting_v1.py")],
                          cwd=ROOT, env=env, input="APPLY RBI REPORTING V1\n", text=True,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


def get_validation(connector, password):
    conn = connect(connector, password); cur = conn.cursor(dictionary=True)
    cur.execute("SELECT @@SESSION.sql_mode AS sql_mode")
    sql_mode = cur.fetchone()["sql_mode"]
    if "ONLY_FULL_GROUP_BY" not in sql_mode:
        raise RuntimeError(f"ONLY_FULL_GROUP_BY not active: {sql_mode}")
    cur.execute("SELECT (SELECT COUNT(*) FROM rbi_payment_indicators_raw) raw_rows, (SELECT COUNT(*) FROM vw_rbi_numeric) numeric_rows, (SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1) trusted_rows, (SELECT COUNT(*) FROM vw_rbi_release_observations_v1) release_rows")
    counts = cur.fetchone()
    cur.execute("SELECT COUNT(*) conflict_groups FROM (SELECT NULLIF(TRIM(canonical_observation_key),'') k, COUNT(DISTINCT CASE WHEN value_status IN ('ok','text_ok') AND TRIM(value)<>'' THEN CONCAT('V:',CAST(CAST(TRIM(value) AS DECIMAL(30,18)) AS CHAR)) ELSE CONCAT('S:',COALESCE(value_status,''),':',COALESCE(value,'')) END) n FROM rbi_payment_indicators_raw WHERE NULLIF(TRIM(canonical_observation_key),'') IS NOT NULL GROUP BY NULLIF(TRIM(canonical_observation_key),'') HAVING n>1) c")
    counts["conflict_groups"] = cur.fetchone()["conflict_groups"]
    cur.execute("SELECT COUNT(*) quarantined_rows FROM vw_rbi_unresolved_conflicts_v1")
    counts["quarantined_rows"] = cur.fetchone()["quarantined_rows"]
    cur.execute("SELECT COUNT(*) numeric_mismatches FROM rbi_payment_indicators_raw r LEFT JOIN vw_rbi_numeric n ON n.observation_key=r.observation_key WHERE r.value_status IN ('ok','text_ok') AND (n.numeric_value IS NULL OR n.numeric_value<>CAST(TRIM(r.value) AS DECIMAL(30,18)))")
    counts["numeric_mismatches"] = cur.fetchone()["numeric_mismatches"]
    cur.execute("SELECT COUNT(*) c FROM vw_rbi_trusted_observations_v1 t JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=t.observation_key")
    overlap = cur.fetchone()["c"]
    cur.execute("SELECT COUNT(*) c FROM vw_rbi_source_lineage_v1 l LEFT JOIN rbi_payment_indicators_raw r ON r.observation_key=l.observation_key WHERE r.observation_key IS NULL")
    missing_lineage = cur.fetchone()["c"]
    cur.close(); conn.close()
    return counts, sql_mode, overlap, missing_lineage


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--approve-docker-resources", action="store_true",
                    help="Acknowledge pulling mysql:8.0.44 if missing and creating/removing the isolated test container/network.")
    args = ap.parse_args()
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    project = f"rbi-it-{secrets.token_hex(4)}"
    container = f"{project}-mysql"
    audit = ROOT / "outputs/audit" / f"rbi_docker_integration_{stamp}.json"
    record = {"status": "NOT_RUN", "port": PORT, "image": "mysql:8.0.44", "production_port_touched": False}
    created = False
    try:
        if not CSV_PATH.is_file(): raise RuntimeError(f"CSV missing: {CSV_PATH}")
        if not port_free(): raise RuntimeError(f"localhost port {PORT} is occupied; no resources created")
        img = docker("image", "inspect", "mysql:8.0.44", check=False)
        image_present = img.returncode == 0
        record["image_present_at_preflight"] = image_present
        if not args.approve_docker_resources:
            record["status"] = "AWAITING_APPROVAL"
            record["required_approval"] = "--approve-docker-resources (image pull required)"
            print("Preflight only: port is free. Image mysql:8.0.44 is " + ("available" if image_present else "absent; pull required") + ". No Docker resources changed.")
            return 3
        if not image_present:
            docker("pull", "mysql:8.0.44")
            record["image_pulled"] = True
        password = secrets.token_urlsafe(32)
        env = os.environ.copy(); env.update(RBI_TEST_PORT=str(PORT), RBI_TEST_PASSWORD=password, RBI_TEST_CONTAINER=container)
        docker("compose", "-p", project, "-f", str(COMPOSE), "up", "-d", "--no-build", env=env)
        created = True
        record["container_created"] = True
        connector = load_mysql()
        create_raw_and_import(connector, password)
        deployed = run_deployer(password)
        record["deployment_output"] = deployed.stdout[-12000:]
        if deployed.returncode:
            raise RuntimeError(f"Reporting migration/deployer failed (exit {deployed.returncode}).")
        counts, mode, overlap, missing_lineage = get_validation(connector, password)
        record.update(counts=counts, sql_mode=mode, trusted_unresolved_overlap=overlap,
                      missing_source_lineage=missing_lineage)
        record["expected"] = EXPECTED
        record["checks_pass"] = counts == EXPECTED and overlap == 0 and missing_lineage == 0
        if not record["checks_pass"]: raise RuntimeError("Integration count or safety checks did not match expected results.")
        # Run the reviewed rollback artifact in this isolated database only.
        rollback = (ROOT / "sql/rollback/2026_11_24_001_create_rbi_reporting_layer_v1_rollback.sql").read_text(encoding="utf-8-sig")
        rollback = "\n".join(line for line in rollback.splitlines() if not line.lstrip().startswith("--"))
        conn = connect(connector, password); cur = conn.cursor()
        for stmt in rollback.split(";"):
            stmt = stmt.strip()
            if stmt and not stmt.startswith("--"): cur.execute(stmt)
        conn.commit()
        cur.execute("SELECT COUNT(*) FROM information_schema.VIEWS WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN ('vw_rbi_lineage_v1','vw_rbi_reporting_profile_v1','vw_rbi_business_profile_v1','vw_rbi_latest_release_v1','vw_rbi_release_observations_v1','vw_rbi_trusted_observations_v1','vw_rbi_unresolved_conflicts_v1','vw_rbi_source_lineage_v1')", (DB,))
        record["views_after_rollback"] = cur.fetchone()[0]
        cur.close(); conn.close()
        if record["views_after_rollback"] != 0: raise RuntimeError("Rollback did not remove all v1 views.")
        redeployed = run_deployer(password)
        record["redeployment_exit_code"] = redeployed.returncode
        record["redeployment_output"] = redeployed.stdout[-12000:]
        if redeployed.returncode: raise RuntimeError("Redeployment after rollback failed.")
        counts2, _, overlap2, missing2 = get_validation(connector, password)
        record["redeployment_counts"] = counts2
        if counts2 != EXPECTED or overlap2 or missing2: raise RuntimeError("Redeployment validation failed.")
        record["status"] = "PASS"
        return 0
    except Exception as exc:
        record["status"] = "FAIL"; record["error"] = f"{type(exc).__name__}: {exc}"
        print(record["error"], file=sys.stderr)
        return 1
    finally:
        if created:
            # The compose project is unique to this run. Remove its container/network only; no volume or image removal.
            cleanup = docker("compose", "-p", project, "-f", str(COMPOSE), "down", "--remove-orphans", env=env, check=False)
            record["cleanup_output"] = cleanup.stdout
            record["cleanup_exit_code"] = cleanup.returncode
        audit.parent.mkdir(parents=True, exist_ok=True)
        audit.write_text(json.dumps(record, indent=2, default=str) + "\n", encoding="utf-8")
        print(f"Integration report: {audit.relative_to(ROOT)}")


if __name__ == "__main__":
    raise SystemExit(main())
