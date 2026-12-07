"""Isolated NPCI MySQL integration test using the project's MySQL 8 Compose setup."""
from __future__ import annotations

import argparse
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
COMPOSE = ROOT / "docker/rbi-reporting-integration/compose.yaml"
PORT = 3308
IMAGE = "mysql:8.0.44"
DB = "india_digital_payments_db"
EXPECTED_PRODUCTS = {"UPI": 60, "IMPS": 60, "NETC": 60}
NPCI_OBJECTS = ["npci_monthly_observation_raw", "vw_npci_source_lineage_v1",
    "vw_npci_metric_profile_v1", "vw_npci_month_profile_v1", "vw_npci_unresolved_metrics_v1",
    "vw_npci_trusted_metrics_v1", "vw_npci_monthly_fact_v1", "vw_npci_monthly_analytics_v1",
    "vw_npci_market_share_v1"]


def docker(*args, env=None, check=True):
    p = subprocess.run(["docker", *args], cwd=ROOT, env=env, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if check and p.returncode:
        raise RuntimeError(f"docker {' '.join(args)} failed ({p.returncode}): {p.stdout[-6000:]}")
    return p


def port_free():
    with socket.socket() as sock:
        return sock.connect_ex(("127.0.0.1", PORT)) != 0


def run_script(script, args, password, confirmation=None):
    env = os.environ.copy()
    env.update(MYSQL_HOST="127.0.0.1", MYSQL_PORT=str(PORT), MYSQL_USER="root", MYSQL_PASSWORD=password)
    p = subprocess.run([sys.executable, str(ROOT / script), *args], cwd=ROOT, env=env,
        input=(confirmation + "\n") if confirmation else None, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode:
        raise RuntimeError(f"{script} failed ({p.returncode}): {p.stdout[-10000:]}")
    return p.stdout


def connect(connector, password):
    last = None
    for _ in range(60):
        try:
            return connector.connect(host="127.0.0.1", port=PORT, user="root", password=password,
                                     database=DB, connection_timeout=3)
        except Exception as exc:
            last = exc
            time.sleep(2)
    raise RuntimeError(f"Isolated MySQL did not become ready: {last}")


def snapshot_rbi(cur):
    cur.execute("SELECT TABLE_NAME,TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND (TABLE_NAME='rbi_payment_indicators_raw' OR TABLE_NAME='vw_rbi_numeric' OR TABLE_NAME LIKE 'vw_rbi_%_v1') ORDER BY TABLE_NAME", (DB,))
    objects = cur.fetchall()
    counts = {}
    for name, _ in objects:
        if name in ("rbi_payment_indicators_raw", "vw_rbi_numeric"):
            cur.execute(f"SELECT COUNT(*) FROM `{name}`")
            counts[name] = cur.fetchone()[0]
    cur.execute("SELECT TABLE_NAME,VIEW_DEFINITION FROM information_schema.VIEWS WHERE TABLE_SCHEMA=%s AND (TABLE_NAME='vw_rbi_numeric' OR TABLE_NAME LIKE 'vw_rbi_%_v1') ORDER BY TABLE_NAME", (DB,))
    return objects, counts, cur.fetchall()


def database_checks(connector, password):
    conn = connect(connector, password)
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT TABLE_NAME,TABLE_TYPE FROM information_schema.TABLES WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (" + ",".join(["%s"]*len(NPCI_OBJECTS)) + ")", (DB, *NPCI_OBJECTS))
    objects = {r["TABLE_NAME"]: r["TABLE_TYPE"] for r in cur.fetchall()}
    if objects.get(NPCI_OBJECTS[0]) != "BASE TABLE" or any(objects.get(v) != "VIEW" for v in NPCI_OBJECTS[1:]):
        raise RuntimeError(f"NPCI object inventory mismatch: {objects}")
    queries = {
        "raw_metric_rows": "SELECT COUNT(*) n FROM npci_monthly_observation_raw",
        "missing_metric_cells": "SELECT COUNT(*) n FROM npci_monthly_observation_raw WHERE value_status='MISSING'",
        "duplicate_observation_keys": "SELECT COUNT(*) n FROM (SELECT observation_key FROM npci_monthly_observation_raw GROUP BY observation_key HAVING COUNT(*)>1) d",
        "missing_source_trace": "SELECT COUNT(*) n FROM npci_monthly_observation_raw WHERE source_file='' OR source_sheet='' OR source_row=0 OR source_month_label='' OR source_dataset_sha256=''",
        "missing_metric_metadata": "SELECT COUNT(*) n FROM npci_monthly_observation_raw WHERE source_metric_label='' OR normalized_unit='' OR (metric_code<>'BANKS_LIVE' AND source_unit='')",
        "complete_month_rows": "SELECT COUNT(*) n FROM vw_npci_monthly_fact_v1",
        "analytics_rows": "SELECT COUNT(*) n FROM vw_npci_monthly_analytics_v1",
        "market_share_rows": "SELECT COUNT(*) n FROM vw_npci_market_share_v1",
        "unresolved_metric_rows": "SELECT COUNT(*) n FROM vw_npci_unresolved_metrics_v1",
        "bad_period_months": "SELECT COUNT(*) n FROM (SELECT product_code,observation_period FROM vw_npci_monthly_fact_v1 GROUP BY product_code,observation_period HAVING COUNT(*)<>1) d",
        "missing_average_values": "SELECT COUNT(*) n FROM vw_npci_monthly_analytics_v1 WHERE average_transaction_value_rs IS NULL",
        "missing_mom_after_first_month": "SELECT COUNT(*) n FROM vw_npci_monthly_analytics_v1 WHERE observation_period>'2021-04-01' AND volume_mom_pct IS NULL",
        "missing_yoy_after_first_year": "SELECT COUNT(*) n FROM vw_npci_monthly_analytics_v1 WHERE observation_period>='2022-04-01' AND volume_yoy_pct IS NULL",
        "non_100_share_months": "SELECT COUNT(*) n FROM (SELECT observation_period FROM vw_npci_market_share_v1 GROUP BY observation_period HAVING COUNT(volume_share_pct)<>3 OR COUNT(value_share_pct)<>3 OR ABS(SUM(volume_share_pct)-100)>0.0000001 OR ABS(SUM(value_share_pct)-100)>0.0000001) d",
    }
    checks = {}
    for key, sql in queries.items():
        cur.execute(sql); checks[key] = cur.fetchone()["n"]
    cur.execute("SELECT product_code,COUNT(*) n,MIN(observation_period) first_period,MAX(observation_period) last_period FROM vw_npci_monthly_fact_v1 GROUP BY product_code")
    products = {r["product_code"]: {"rows": r["n"], "first": str(r["first_period"]), "last": str(r["last_period"])} for r in cur.fetchall()}
    cur.close(); conn.close()
    expected = {"raw_metric_rows": 660, "missing_metric_cells": 52, "duplicate_observation_keys": 0,
        "missing_source_trace": 0, "missing_metric_metadata": 0, "complete_month_rows": 180, "analytics_rows": 180,
        "market_share_rows": 180, "unresolved_metric_rows": 0, "bad_period_months": 0,
        "missing_average_values": 0, "missing_mom_after_first_month": 0,
        "missing_yoy_after_first_year": 0, "non_100_share_months": 0}
    if checks != expected:
        raise RuntimeError(f"NPCI database checks failed. Expected={expected}; observed={checks}")
    for product, n in EXPECTED_PRODUCTS.items():
        if product not in products or products[product]["rows"] != n or products[product]["first"] != "2021-04-01" or products[product]["last"] != "2026-03-01":
            raise RuntimeError(f"Product period coverage failed: {products}")
    return checks, products


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--approve-docker-resources", action="store_true",
        help="Acknowledge pulling mysql:8.0.44 if missing and creating/removing a uniquely named isolated test container/network.")
    args = ap.parse_args()
    record = {"status": "NOT_RUN", "port": PORT, "image": IMAGE, "production_database_touched": False}
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    project = f"npci-it-{secrets.token_hex(4)}"
    container = f"{project}-mysql"
    created = False
    env = os.environ.copy()
    try:
        run_script("deploy_npci_monthly_v1.py", ["--check-artifacts"], "")
        run_script("npci_monthly_import.py", ["--check-only"], "")
        engine = docker("info", "--format", "{{.ServerVersion}}", check=False)
        if engine.returncode:
            raise RuntimeError(f"Docker engine is unavailable to this process: {engine.stdout[-2000:]}")
        record["docker_server_version"] = engine.stdout.strip()
        if not port_free():
            raise RuntimeError(f"localhost port {PORT} is occupied; no Docker resources created")
        image = docker("image", "inspect", IMAGE, check=False)
        record["image_present_at_preflight"] = image.returncode == 0
        if not args.approve_docker_resources:
            record.update(status="AWAITING_DOCKER_RESOURCE_APPROVAL", docker_image_pull_required=image.returncode != 0)
            print(f"Preflight PASS. Run with --approve-docker-resources to create an isolated test container; image present={image.returncode == 0}.")
            return 3
        if image.returncode:
            docker("pull", IMAGE); record["image_pulled"] = True
        password = secrets.token_urlsafe(32)
        env.update(RBI_TEST_PORT=str(PORT), RBI_TEST_PASSWORD=password, RBI_TEST_CONTAINER=container)
        docker("compose", "-p", project, "-f", str(COMPOSE), "up", "-d", "--no-build", env=env)
        created = True
        try:
            import mysql.connector
        except ImportError as exc:
            raise RuntimeError("Install mysql-connector-python to run the isolated integration test.") from exc
        conn = connect(mysql.connector, password); cur = conn.cursor()
        rbi_before = snapshot_rbi(cur)
        cur.close(); conn.close()

        record["deploy_output"] = run_script("deploy_npci_monthly_v1.py", ["--apply"], password, "APPLY NPCI MONTHLY V1")[-8000:]
        record["import_output"] = run_script("npci_monthly_import.py", ["--apply"], password, "IMPORT NPCI MONTHLY V1")[-8000:]
        record["idempotent_reimport_output"] = run_script("npci_monthly_import.py", ["--apply"], password, "IMPORT NPCI MONTHLY V1")[-8000:]
        record["validation"] = run_script("deploy_npci_monthly_v1.py", ["--preflight-only"], password)[-8000:]
        checks, products = database_checks(mysql.connector, password)
        conn = connect(mysql.connector, password); cur = conn.cursor()
        rbi_after = snapshot_rbi(cur)
        if rbi_before != rbi_after:
            raise RuntimeError("RBI object inventory/counts/definitions changed in integration test.")
        record.update(database_checks=checks, product_periods=products, rbi_unchanged=True)

        rollback = (ROOT / "sql/rollback/2026_11_24_002_create_npci_monthly_layer_v1_rollback.sql").read_text(encoding="utf-8-sig")
        rollback = "\n".join(line for line in rollback.splitlines() if not line.lstrip().startswith("--"))
        for statement in [s.strip() for s in rollback.split(";") if s.strip()]:
            cur.execute(statement)
        cur.execute("SELECT COUNT(*) FROM npci_monthly_observation_raw")
        retained = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM information_schema.VIEWS WHERE TABLE_SCHEMA=%s AND TABLE_NAME LIKE 'vw_npci_%_v1'", (DB,))
        remaining = cur.fetchone()[0]
        conn.commit(); cur.close(); conn.close()
        if retained != 660 or remaining != 0:
            raise RuntimeError(f"Rollback check failed: retained raw={retained}; remaining views={remaining}.")
        record["rollback"] = {"retained_raw_rows": retained, "remaining_versioned_views": remaining}
        record["redeploy_output"] = run_script("deploy_npci_monthly_v1.py", ["--apply"], password, "APPLY NPCI MONTHLY V1")[-8000:]
        checks2, products2 = database_checks(mysql.connector, password)
        if checks2 != checks or products2 != products:
            raise RuntimeError("Post-rollback redeployment did not reproduce the validated NPCI layer.")
        record["status"] = "PASS"
        return 0
    except Exception as exc:
        record.update(status="FAIL", error=f"{type(exc).__name__}: {exc}")
        print(record["error"], file=sys.stderr)
        return 1
    finally:
        if created:
            cleanup = docker("compose", "-p", project, "-f", str(COMPOSE), "down", "--remove-orphans", env=env, check=False)
            record["cleanup_exit_code"] = cleanup.returncode
            record["cleanup_output"] = cleanup.stdout
        audit = ROOT / "outputs/audit" / f"npci_docker_integration_{stamp}.json"
        audit.parent.mkdir(parents=True, exist_ok=True)
        audit.write_text(json.dumps(record, indent=2, default=str) + "\n", encoding="utf-8")
        print(f"Integration report: {audit.relative_to(ROOT)}")


if __name__ == "__main__":
    raise SystemExit(main())
