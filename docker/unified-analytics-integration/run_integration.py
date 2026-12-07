"""Isolated end-to-end MySQL 8 test for the proposed unified analytics layer."""
from __future__ import annotations
import argparse
import csv
import hashlib
import importlib.util
import json
import os
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from collections import Counter
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMPOSE = ROOT / "docker/rbi-reporting-integration/compose.yaml"
RBI_RUNNER = ROOT / "docker/rbi-reporting-integration/run_integration.py"
PORT = 3309
IMAGE = "mysql:8.0.44"
UNIFIED = ["vw_dpa_dim_month_v1", "vw_dpa_dim_fiscal_year_v1", "vw_dpa_dim_payment_channel_v1",
    "vw_dpa_dim_metric_v1", "vw_dpa_dim_rbi_category_v1", "vw_dpa_dim_source_v1",
    "vw_dpa_rbi_monthly_fact_v1", "vw_dpa_rbi_fy_fact_v1", "vw_dpa_npci_metric_fact_v1",
    "vw_dpa_npci_monthly_fact_v1", "vw_dpa_forecast_monthly_v1"]


def docker(*args, env=None, check=True):
    p = subprocess.run(["docker", *args], cwd=ROOT, env=env, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if check and p.returncode:
        raise RuntimeError(f"docker {' '.join(args)} failed ({p.returncode}): {p.stdout[-6000:]}")
    return p


def port_free():
    with socket.socket() as sock:
        return sock.connect_ex(("127.0.0.1", PORT)) != 0


def run(script, args, env, confirmation=None, root=ROOT):
    p = subprocess.run([sys.executable, "-B", str(root / script), *args], cwd=root, env=env,
        input=(confirmation + "\n") if confirmation else None, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode:
        raise RuntimeError(f"{script} failed ({p.returncode}): {p.stdout[-10000:]}")
    return p.stdout


def load_rbi_runner():
    spec = importlib.util.spec_from_file_location("rbi_integration_helpers", RBI_RUNNER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def validate_fixture_units(csv_path):
    sys.path.insert(0, str(ROOT))
    from deploy_unified_analytics_v1 import RBI_PERIOD_TYPES, RBI_UNITS

    counts = Counter()
    with csv_path.open(encoding="utf-8-sig", newline="") as fh:
        for row in csv.DictReader(fh):
            layout, period, metric, unit = (row[k] for k in ("layout", "observation_type", "metric", "unit"))
            rule = RBI_UNITS.get((layout, metric))
            if not rule or rule[0] != unit or period not in RBI_PERIOD_TYPES[layout]:
                raise RuntimeError(f"Unexpected RBI source unit or period at {row['observation_key']}")
            counts[f"{layout}/{period}/{metric}/{unit}"] += 1
    return dict(sorted(counts.items()))


def run_npci_fixture(report, env):
    with tempfile.TemporaryDirectory(prefix="dpa-npci-fixture-") as directory:
        fixture = Path(directory)
        clean = fixture / "outputs/clean"
        clean.mkdir(parents=True)
        audit = fixture / "outputs/audit"
        audit.mkdir()
        shutil.copyfile(ROOT / "outputs/audit/npci_monthly_dq_issues.csv", audit / "npci_monthly_dq_issues.csv")
        for path in (ROOT / "outputs/clean").glob("npci_*_monthly.csv"):
            shutil.copyfile(path, clean / path.name)
        for script in ("npci_monthly_import.py", "12_validate_npci_database.py"):
            shutil.copyfile(ROOT / script, fixture / script)
        report["npc_preflight"] = run("npci_monthly_import.py", ["--check-only"], env, root=fixture)
        report["npc_deployment"] = run("deploy_npci_monthly_v1.py", ["--apply"], env, "APPLY NPCI MONTHLY V1")
        report["npc_import"] = run("npci_monthly_import.py", ["--apply"], env, "IMPORT NPCI MONTHLY V1", root=fixture)
        report["npc_validation"] = run("12_validate_npci_database.py", [], env, root=fixture)


def check_counts(connector, password):
    conn = connector.connect(host="127.0.0.1", port=PORT, user="root", password=password,
                             database="india_digital_payments_db", connection_timeout=5)
    cur = conn.cursor()
    target_counts = {}
    for view in UNIFIED:
        cur.execute(f"SELECT COUNT(*) FROM `{view}`")
        target_counts[view] = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM rbi_payment_indicators_raw")
    rbi_rows = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM npci_monthly_observation_raw")
    npci_rows = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM information_schema.VIEWS WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (" + ",".join(["%s"]*len(UNIFIED)) + ")", ("india_digital_payments_db", *UNIFIED))
    view_count = cur.fetchone()[0]
    conn.rollback(); cur.close(); conn.close()
    if view_count != len(UNIFIED) or rbi_rows != 33420 or npci_rows != 660:
        raise RuntimeError(f"Source/view inventory mismatch: RBI={rbi_rows}, NPCI={npci_rows}, unified views={view_count}")
    if target_counts["vw_dpa_npci_monthly_fact_v1"] != 180 or target_counts["vw_dpa_npci_metric_fact_v1"] != 660 or target_counts["vw_dpa_forecast_monthly_v1"] != 360:
        raise RuntimeError(f"Unified output counts failed: {target_counts}")
    return {"rbi_raw_rows": rbi_rows, "npci_raw_rows": npci_rows, "unified_view_rows": target_counts}


RBI_KEY_RECOVERY = ROOT / "outputs/audit/step19_production_rbi_key_recovery.json"
RBI_CATEGORY_METADATA = ("category_level", "parent_code", "has_children", "part_id", "section_label")


def reproduce_rbi_metadata(connector, password, source_audit):
    # Restore the observed empty strings where the disposable CSV loader used NULL.
    trusted = [item["trusted"][0] for item in source_audit["observation_key_discrepancies"]]
    changes = 0
    with connector.connect(host="127.0.0.1", port=PORT, user="root", password=password,
                           database="india_digital_payments_db", connection_timeout=5) as conn:
        with conn.cursor() as cur:
            for field in RBI_CATEGORY_METADATA:
                rows = [(row["raw_id"], row["key_hex"]) for row in trusted if row[field] == ""]
                if not rows:
                    continue
                cur.executemany(f"""
                    UPDATE rbi_payment_indicators_raw SET `{field}`=''
                    WHERE raw_id=%s AND HEX(observation_key)=%s
                      AND `{field}` IS NULL
                """, rows)
                if cur.rowcount != len(rows):
                    raise RuntimeError(f"Could not reproduce all audited NULL-to-empty fixtures for {field}.")
                changes += cur.rowcount
        conn.commit()
    return changes


def verify_rbi_regression(cur, source_audit, statements):
    from diagnose_step19_rbi_observation import audit_rbi_keys

    previous = list(statements)
    category_index = next(i for i, statement in enumerate(previous)
                          if statement.startswith("CREATE VIEW vw_dpa_dim_rbi_category_v1 AS"))
    for field in RBI_CATEGORY_METADATA:
        previous[category_index] = previous[category_index].replace(
            f"COALESCE(r.{field},'') AS {field}", f"r.{field}"
        )
    before = audit_rbi_keys(cur, statements=previous)
    after = audit_rbi_keys(cur, statements=statements)
    expected_keys = {item["key_hex"] for item in source_audit["observation_key_discrepancies"]}
    observed_keys = {item["key_hex"] for item in before["observation_key_discrepancies"]}
    expected_categories = {row["category_key"] for row in source_audit["category_key_conflicts"]}
    observed_categories = {row["category_key"] for row in before["category_key_conflicts"]}
    if (before["status"] != "FAIL" or before["fact_rows"] != source_audit["fact_rows"]
            or observed_keys != expected_keys or observed_categories != expected_categories
            or before["focus_facts"] != source_audit["focus_facts"]
            or after["status"] != "PASS" or len(after["focus_facts"]) != 1
            or after["trusted_rows"] != source_audit["trusted_rows"]
            or after["fact_rows"] != after["trusted_rows"]):
        raise RuntimeError(f"RBI metadata regression failed: old/new fact counts={before['fact_rows']}/{after['fact_rows']}, "
                           f"observation differences={len(expected_keys ^ observed_keys)}, "
                           f"category differences={len(expected_categories ^ observed_categories)}.")
    return {"production_discrepancy_reproduced": True, "legacy_fact_rows": before["fact_rows"],
            "legacy_duplicated_observations": len(observed_keys),
            "legacy_duplicated_categories": len(observed_categories), "patched": after}


def check_dashboard08(connector, password):
    from deploy_dashboard08_fraud_views import TARGETS, artifacts, deploy, evidence_hashes, reference
    from deploy_unified_analytics_v1 import object_definitions, object_inventory

    if PORT == 3306:
        raise RuntimeError("Dashboard 08 integration cannot target production port 3306.")
    source = reference()

    def fingerprint(cur, names):
        results = {}
        for name in names:
            cur.execute(f"SELECT * FROM `{name}`")
            digests = sorted(hashlib.sha256(repr(row).encode("utf-8")).digest() for row in cur)
            results[name] = {"rows": len(digests), "sha256": hashlib.sha256(b"".join(digests)).hexdigest()}
        return results

    with connector.connect(host="127.0.0.1", port=PORT, user="root", password=password,
                           database="india_digital_payments_db", connection_timeout=5) as conn:
        with conn.cursor() as cur:
            before = object_inventory(cur)
            definitions = object_definitions(cur, before)
            baseline = fingerprint(cur, before)

            def assert_unchanged(include_targets):
                expected = {**before, **dict.fromkeys(TARGETS, "VIEW")} if include_targets else before
                if (object_inventory(cur) != expected or object_definitions(cur, before) != definitions
                        or fingerprint(cur, before) != baseline):
                    raise RuntimeError("Existing inventory, definitions or analytics results changed.")

            first = deploy(cur, source)
            assert_unchanged(True)
            target_before = object_definitions(cur, dict.fromkeys(TARGETS, "VIEW"))
            repeated = deploy(cur, source)
            if (first["action"] != "CREATED" or repeated["action"] != "NO_CHANGE"
                    or object_definitions(cur, dict.fromkeys(TARGETS, "VIEW")) != target_before
                    or repeated["comparisons"] != first["comparisons"]):
                raise RuntimeError("Guarded migration is not idempotent.")
            assert_unchanged(True)

            _, rollback = artifacts()
            for _ in range(2):
                for statement in rollback:
                    cur.execute(statement)
                assert_unchanged(False)

            again = deploy(cur, source)
            if again != first or object_definitions(cur, dict.fromkeys(TARGETS, "VIEW")) != target_before:
                raise RuntimeError("Dashboard 08 redeployment differs from the initial deployment.")
            assert_unchanged(True)

            cur.execute(f"SELECT coverage_status, COUNT(*), COUNT(standardized_value) FROM `{TARGETS[0]}` "
                        "GROUP BY coverage_status")
            counts = {state: [rows, numeric] for state, rows, numeric in cur}
            if counts != {"AVAILABLE": [158, 158], "QUARANTINED": [14, 0]}:
                raise RuntimeError("Fraud coverage or quarantine NULL validation failed.")
            cur.execute(f"SELECT COUNT(*) FROM `{TARGETS[0]}` WHERE month_key='2024-02-01' "
                        "AND coverage_status='QUARANTINED' AND standardized_value IS NULL")
            if cur.fetchone()[0] != 4:
                raise RuntimeError("February 2024 must have four quarantined NULL values.")
            cur.execute(f"SELECT month_key, metric_key FROM `{TARGETS[0]}` "
                        "GROUP BY month_key, metric_key HAVING COUNT(*) <> 1")
            if cur.fetchall():
                raise RuntimeError("Duplicate Dashboard 08 month/metric.")
    return {"status": "PASS", "artifact_sha256": evidence_hashes(), "deployment": first,
            "repeated_apply": repeated["action"], "rollback": "PASS twice", "redeployment": again["action"],
            "coverage_rows_and_non_null_values": counts, "february_2024_nulls": 4,
            "unique_month_metric": True, "existing_object_result_fingerprints": baseline}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--approve-docker-resources", action="store_true",
        help="Acknowledge pulling mysql:8.0.44 if needed and creating/removing a unique isolated test container/network.")
    ap.add_argument("--dashboard08", action="store_true", help="Also exercise the Dashboard 08 migration lifecycle.")
    args = ap.parse_args()
    if PORT == 3306:
        ap.error("Integration cannot use production port 3306.")
    stamp = datetime.now().strftime("%Y%m%dT%H%M%S")
    project = f"dpa-it-{secrets.token_hex(4)}"
    container = f"{project}-mysql"
    report = {"status": "NOT_RUN", "port": PORT, "image": IMAGE, "production_database_touched": False}
    created = False
    env = os.environ.copy()
    try:
        report["artifact_check"] = run("deploy_unified_analytics_v1.py", ["--check-artifacts"], env).strip()
        report["artifact_sha256"] = {
            path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
            for path in (
                "sql/migrations/2026_11_24_003_create_unified_analytics_v1.sql",
                "sql/rollback/2026_11_24_003_create_unified_analytics_v1_rollback.sql",
                "deploy_unified_analytics_v1.py",
                "docs/powerbi/step19_relationship_model.json",
                "docker/unified-analytics-integration/run_integration.py",
                "diagnose_step19_rbi_observation.py",
            )
        }
        report["rbi_fixture_source_units"] = validate_fixture_units(
            ROOT / "outputs/clean/rbi_payment_indicators_long.csv"
        )
        engine = docker("info", "--format", "{{.ServerVersion}}", check=False)
        if engine.returncode:
            raise RuntimeError(f"Docker engine unavailable: {engine.stdout[-2000:]}")
        report["docker_server_version"] = engine.stdout.strip()
        if not port_free():
            raise RuntimeError(f"Port {PORT} is occupied; no container created.")
        img = docker("image", "inspect", IMAGE, check=False)
        report["image_present_at_preflight"] = img.returncode == 0
        if not args.approve_docker_resources:
            report["status"] = "AWAITING_DOCKER_RESOURCE_APPROVAL"
            print("Static preflight PASS. Re-run with --approve-docker-resources for disposable MySQL 8 integration.")
            return 3
        if img.returncode:
            docker("pull", IMAGE); report["image_pulled"] = True
        password = secrets.token_urlsafe(32)
        env.update(RBI_TEST_PORT=str(PORT), RBI_TEST_PASSWORD=password, RBI_TEST_CONTAINER=container,
                   MYSQL_HOST="127.0.0.1", MYSQL_PORT=str(PORT), MYSQL_USER="root", MYSQL_PASSWORD=password)
        docker("compose", "-p", project, "-f", str(COMPOSE), "up", "-d", "--no-build", env=env)
        created = True
        try:
            import mysql.connector
        except ImportError as exc:
            raise RuntimeError("Install mysql-connector-python in the active environment.") from exc
        rbi_test = load_rbi_runner()
        rbi_test.PORT = PORT
        # RBI inherits the database default whereas NPCI declares utf8mb4_0900_ai_ci.
        # Set only the disposable schema default, before the RBI table is created.
        with rbi_test.connect(mysql.connector, password) as conn:
            with conn.cursor() as cur:
                cur.execute("ALTER DATABASE india_digital_payments_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        rbi_test.create_raw_and_import(mysql.connector, password)
        source_bytes = RBI_KEY_RECOVERY.read_bytes()
        source_audit = json.loads(source_bytes.decode("utf-8-sig"))["rbi_key_audit"]
        report["production_rbi_key_audit_sha256"] = hashlib.sha256(source_bytes).hexdigest()
        report["fixture_empty_metadata_cells"] = reproduce_rbi_metadata(mysql.connector, password, source_audit)
        rbi_deploy = rbi_test.run_deployer(password)
        report["rbi_test_deployment"] = rbi_deploy.stdout[-5000:]
        if rbi_deploy.returncode:
            raise RuntimeError("Isolated RBI fixture deployment failed.")
        from deploy_unified_analytics_v1 import artifacts, object_definitions, object_inventory, recovery_checks

        run_npci_fixture(report, env)

        with mysql.connector.connect(host="127.0.0.1", port=PORT, user="root", password=password,
                                     database="india_digital_payments_db", connection_timeout=5) as conn:
            with conn.cursor() as cur:
                cur.execute("START TRANSACTION READ ONLY")
                report["mixed_collation_recovery_checks"] = recovery_checks(cur, artifacts())
                diagnostics = report["mixed_collation_recovery_checks"]["collations"]
                if (report["mixed_collation_recovery_checks"]["status"] != "PASS"
                        or diagnostics["original_union"].get("errno") != 1271
                        or any(diagnostics["original_pairs"][field].get("errno") != 1271
                               for field in ("source_file", "source_sheet"))):
                    raise RuntimeError("Disparate source collations did not reproduce the original 1271 failure.")
                report["rbi_metadata_regression"] = verify_rbi_regression(cur, source_audit, artifacts())
                source_inventory = object_inventory(cur)
                source_definitions = object_definitions(cur, source_inventory)
        report["unified_deployment"] = run("deploy_unified_analytics_v1.py", ["--apply"], env, "APPLY UNIFIED ANALYTICS V1")
        report["unified_read_only_validation"] = run("deploy_unified_analytics_v1.py", ["--validate-only"], env)
        report["counts_before_rollback"] = check_counts(mysql.connector, password)

        rollback = (ROOT / "sql/rollback/2026_11_24_003_create_unified_analytics_v1_rollback.sql").read_text(encoding="utf-8-sig")
        rollback = "\n".join(line for line in rollback.splitlines() if not line.lstrip().startswith("--"))
        conn = mysql.connector.connect(host="127.0.0.1", port=PORT, user="root", password=password,
                                      database="india_digital_payments_db", connection_timeout=5)
        cur = conn.cursor()
        for statement in [x.strip() for x in rollback.split(";") if x.strip()]: cur.execute(statement)
        cur.execute("SELECT COUNT(*) FROM information_schema.VIEWS WHERE TABLE_SCHEMA=%s AND TABLE_NAME IN (" + ",".join(["%s"]*len(UNIFIED)) + ")", ("india_digital_payments_db", *UNIFIED))
        views_left = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM rbi_payment_indicators_raw"); rbi_after = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM npci_monthly_observation_raw"); npci_after = cur.fetchone()[0]
        inventory_after = object_inventory(cur)
        same_definitions = inventory_after == source_inventory and object_definitions(cur, inventory_after) == source_definitions
        conn.commit()
        cur.close()
        conn.close()
        if views_left or rbi_after != 33420 or npci_after != 660 or not same_definitions:
            raise RuntimeError(f"Unified rollback changed existing data or left views: {views_left}, {rbi_after}, {npci_after}")
        report["rollback"] = {"unified_views_remaining": views_left, "rbi_raw_rows_retained": rbi_after, "npci_raw_rows_retained": npci_after,
                              "source_object_definitions_unchanged": same_definitions}
        report["redeployment"] = run("deploy_unified_analytics_v1.py", ["--apply"], env, "APPLY UNIFIED ANALYTICS V1")
        report["final_counts"] = check_counts(mysql.connector, password)
        if report["final_counts"] != report["counts_before_rollback"]:
            raise RuntimeError("Redeployment row counts differ from the initial deployment.")
        if args.dashboard08:
            report["dashboard08"] = check_dashboard08(mysql.connector, password)
        report["status"] = "PASS"
        return 0
    except Exception as exc:
        report.update(status="FAIL", error=f"{type(exc).__name__}: {exc}")
        print(report["error"], file=sys.stderr)
        return 1
    finally:
        if created:
            cleanup = docker("compose", "-p", project, "-f", str(COMPOSE), "down", "--remove-orphans", env=env, check=False)
            report["cleanup_exit_code"] = cleanup.returncode
            report["cleanup_output"] = cleanup.stdout
        prefix = "dashboard08_docker_integration" if args.dashboard08 else "unified_analytics_docker_integration"
        out = ROOT / "outputs/audit" / f"{prefix}_{stamp}.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2, default=str) + "\n", encoding="utf-8")
        print(f"Integration report: {out.relative_to(ROOT)}")


if __name__ == "__main__":
    raise SystemExit(main())
