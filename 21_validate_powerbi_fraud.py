"""Read-only reconciliation of Dashboard 08 from workbook cells to MySQL."""
import argparse
import csv
import getpass
import os
import runpy
import warnings
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import mysql.connector

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "outputs/audit/powerbi_fraud_reconciliation.md"
CATEGORY = "b06ac06a9f7b686e8bd44e7a3d51306aa5fd2b60026b7df8cfd4ce00cba18b62"
MONTHS = {f"{2022 + (i + 8) // 12}-{(i + 8) % 12 + 1:02}" for i in range(43)}
METRICS = ("FRAUD_VOLUME", "FRAUD_VALUE", "FRAUD_FREQUENCY", "FRAUD_TO_PAYMENT_BPS")
UNITS = dict(zip(METRICS, ("million", "crore", "payments per fraud", "basis points")))
SOURCE_UNITS = dict(zip(METRICS, ("lakh", "crore", "payments", "bps")))
CONFLICT_REASON = "CROSS_RELEASE_BUSINESS_CONFLICT"
CUTOFF = "2026-03"


def source_checks():
    workbook_cells = runpy.run_path(str(ROOT / "20_validate_powerbi_infrastructure.py"))["workbook_cells"]
    releases, groups = defaultdict(list), defaultdict(list)
    with (ROOT / "outputs/clean/rbi_payment_indicators_long.csv").open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            if row["layout"] == "FRAUD_MONTHLY" and row["reporting_period"] <= CUTOFF:
                releases[row["source_file"], row["source_sheet"]].append(row)
                groups[row["observation_period"], row["metric"].upper()].append(row)
    errors = []
    for (name, sheet), rows in releases.items():
        cells = dict(workbook_cells(ROOT / "RBI_Payment_Indicators" / name, sheet))
        header = next(cell for cell, value in cells.items()
                      if isinstance(value, str) and value.strip() == "One in every X payment transaction fraudulent")
        column = ord(header[0])
        for row in rows:
            metric = row["metric"].upper()
            metric_column = chr(column - 2 + METRICS.index(metric))
            address = metric_column + row["source_row"]
            original_cell = cells[address]
            original = Decimal(str(original_cell).lower().replace("bps", "").replace(",", "").strip())
            cleaned = Decimal(row["value"])
            label = cells[chr(column - 3) + row["source_row"]]
            header_label = cells[metric_column + header[1:]]
            # The workbook spells January 2025 as Jauuary 2025.
            month_label = "January 2025" if label == "Jauuary 2025" else label
            if (abs(original - cleaned) > max(Decimal("1e-12"), abs(original) * Decimal("1e-15"))
                    or label != row["row_label_raw"]
                    or datetime.strptime(month_label, "%B %Y").strftime("%Y-%m") != row["observation_period"]
                    or " ".join(header_label.split()) != row["column_header_raw"]
                    or row["unit"] != SOURCE_UNITS[metric]
                    or row["column_position"] != "1"
                    or (isinstance(original_cell, str) and original_cell.strip() != row["value_raw"])):
                errors.append(f"{name} {sheet} {address}")

    def db_value(row):
        return Decimal(row["value"]).quantize(Decimal("1e-18"))

    raw, trusted, conflicts, fact, status, history = [], [], [], [], [], []
    for (month, metric), versions in sorted(groups.items()):
        latest_release = max(row["reporting_period"] for row in versions)
        latest = [row for row in versions if row["reporting_period"] == latest_release]
        preferred = [row for row in versions if row["preferred_release"] == "TRUE"]
        if len(latest) != 1 or preferred != latest:
            errors.append(f"{month} {metric}: latest release or preferred flag mismatch")
        winner = latest[0]
        quarantined = len({db_value(row) for row in versions}) != 1
        value = key = None
        if not quarantined:
            key = winner["observation_key"]
            value = db_value(winner) * (Decimal("0.1") if metric == "FRAUD_VOLUME" else 1)
            trusted.append((key, month, metric, winner["reporting_period"], db_value(winner)))
            fact.append((key, month, metric, CATEGORY, f"RBI:{CATEGORY}", UNITS[metric], value))
        lineage = (None,) * 5 if quarantined else (
            winner["reporting_period"], winner["source_file"], winner["source_sheet"],
            winner["source_row"], winner["unit"],
        )
        status.append((month, metric, UNITS[metric], "QUARANTINED" if quarantined else "AVAILABLE",
                       value, key, *lineage))
        for row in versions:
            record = (row["observation_key"], month, metric, row["reporting_period"], db_value(row))
            raw.append(record)
            if quarantined:
                conflicts.append((row["observation_key"], CONFLICT_REASON))
            role = "QUARANTINED" if quarantined else "ACCEPTED" if row is winner else "HISTORICAL"
            history.append((*record, row["preferred_release"], role, row["part_id"],
                            row["source_file"], row["source_sheet"], row["source_row"],
                            row["column_position"], row["row_label_raw"], row["unit"], row["value_raw"],
                            row["release_revised"], CONFLICT_REASON if quarantined else None))

    if set(groups) != {(month, metric) for month in MONTHS for metric in METRICS}:
        errors.append("43-by-four observation grid mismatch")
    if len({row[0] for row in raw}) != len(raw) or len(raw) != 3588 or len(releases) != 40:
        errors.append("release or lineage count mismatch")
    if len(trusted) != 158 or len(conflicts) != 336 or len(status) - len(trusted) != 14:
        errors.append("trusted or quarantine counts mismatch")
    if [row[3] for row in status if row[0] == "2024-02"] != ["QUARANTINED"] * 4:
        errors.append("February 2024 must be entirely quarantined")
    return errors, (raw, trusted, conflicts, fact, status, history)


LIVE_QUERIES = (
    ("RBI lineage", """SELECT observation_key, observation_period, UPPER(metric), reporting_period, numeric_value_v1
        FROM vw_rbi_lineage_v1 WHERE layout='FRAUD_MONTHLY' AND reporting_period <= '2026-03'"""),
    ("Trusted RBI snapshot", """SELECT observation_key, observation_period, UPPER(metric), reporting_period, numeric_value_v1
        FROM vw_rbi_trusted_observations_v1 WHERE layout='FRAUD_MONTHLY' AND reporting_period <= '2026-03'"""),
    ("Quarantined lineage", """SELECT observation_key, resolution_status_v1 FROM vw_rbi_unresolved_conflicts_v1
        WHERE layout='FRAUD_MONTHLY' AND reporting_period <= '2026-03'"""),
    ("Unified monthly fact", """SELECT observation_key, DATE_FORMAT(month_key,'%Y-%m'), metric_key, category_key,
        channel_key, standardized_unit, standardized_value FROM vw_dpa_rbi_monthly_fact_v1
        WHERE layout='FRAUD_MONTHLY' AND reporting_period <= '2026-03'"""),
    ("Dashboard 08 monthly status", """SELECT DATE_FORMAT(month_key,'%Y-%m'), metric_key, standard_unit,
        coverage_status, standardized_value, observation_key, reporting_period, source_file, source_sheet,
        CAST(source_row AS CHAR), source_unit FROM vw_dpa_rbi_fraud_monthly_status_v1"""),
    ("Dashboard 08 release history", """SELECT observation_key, DATE_FORMAT(month_key,'%Y-%m'), metric_key,
        reporting_period, numeric_value_v1, preferred_release, release_status, part_id, source_file, source_sheet,
        CAST(source_row AS CHAR), CAST(column_position AS CHAR), row_label_raw, source_unit, value_raw,
        release_revised, conflict_reason FROM vw_dpa_rbi_fraud_release_history_v1"""),
)


def run_live(expected, prompt):
    password = os.getenv("MYSQL_PASSWORD")
    if prompt:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
    checks = []
    with mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"), port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"), password=password,
        database="india_digital_payments_db", connection_timeout=10,
    ) as connection:
        connection.start_transaction(readonly=True)
        with connection.cursor() as cursor:
            for (label, sql), rows in zip(LIVE_QUERIES, expected):
                try:
                    cursor.execute(sql)
                    actual = Counter(cursor.fetchall())
                except mysql.connector.Error as error:
                    checks.append((label, len(rows), None, None, None, f"UNVERIFIED (MySQL {error.errno})"))
                    continue
                wanted = Counter(rows)
                missing, extra = sum((wanted - actual).values()), sum((actual - wanted).values())
                checks.append((label, len(rows), sum(actual.values()), missing, extra,
                               "FAIL" if missing or extra else "PASS"))
    return checks


def fiscal_year(month):
    year, number = map(int, month.split("-"))
    start = year - (number < 4)
    return f"{start}-{(start + 1) % 100:02d}"


def dashboard_values(status, months):
    selected = set(months) & MONTHS
    anchor = max(selected, default=None)
    rows = {(row[0], row[1]): row for row in status}

    def month_values(month):
        result = []
        for metric in METRICS:
            row = rows.get((month, metric))
            value = row[4] if row and row[3] == "AVAILABLE" else None
            result.append(value * 10 if value is not None and metric == "FRAUD_VOLUME" else value)
        return tuple(result)

    monthly = {month: month_values(month) for month in sorted(months)}
    subtotals = {}
    for fy in sorted({fiscal_year(month) for month in months}):
        period = [values for month, values in monthly.items() if fiscal_year(month) == fy]
        subtotals[fy] = tuple(
            sum(values) if index < 2 and len(values) == 12 and None not in values else None
            for index, values in enumerate(zip(*period))
        )
    return anchor, month_values(anchor), monthly, subtotals


def dashboard_tables(status):
    scenarios = {
        "All financial years and months": MONTHS,
        "March 2026": {"2026-03"},
        "February 2024": {"2024-02"},
        "June 2022": {"2022-06"},
        "November 2022": {"2022-11"},
        "FY 2024–25, all months": {month for month in MONTHS if fiscal_year(month) == "2024-25"},
    }
    statuses = {(row[0], row[1]): row[3] for row in status}
    places = (2, 2, 0, 3)

    def display(values):
        return ["Blank" if value is None else
                f"{value.quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP):,.{digits}f}"
                for value, digits in zip(values, places)]

    def coverage(months):
        counts = Counter(statuses.get((month, metric)) for month in months for metric in METRICS)
        slots = sum(counts[state] for state in ("AVAILABLE", "QUARANTINED", "UNAVAILABLE"))
        return f"{counts['AVAILABLE']}/{slots} available, {counts['QUARANTINED']} quarantined" if slots else "Blank"

    lines = ["", "## Expected Power BI values", "",
             "The cards use the latest eligible observation month in the selection. "
             "Monthly rows also give the expected trend values. FY subtotals for volume and value "
             "require 12 accepted months per metric. Frequency, FTS and matrix grand totals remain blank.",
             "June 2022 is outside the approved page date range and represents an empty selection.", "",
             "| Filter | Card anchor | Volume (lakh) | Value (crore) | Frequency (payments per fraud) | FTS (bps) | Card coverage |",
             "| --- | --- | ---: | ---: | ---: | ---: | --- |"]
    matrix = []
    for label, months in scenarios.items():
        anchor, cards, monthly, subtotals = dashboard_values(status, months)
        lines.append("| " + " | ".join([label, anchor or "Blank", *display(cards),
                     coverage([anchor]) if anchor else "No eligible observation month"]) + " |")
        matrix.extend(["", f"### {label}", "",
                       "| Matrix row | Volume (lakh) | Value (crore) | Frequency | FTS (bps) | Coverage |",
                       "| --- | ---: | ---: | ---: | ---: | --- |"])
        for fy, values in subtotals.items():
            fy_months = [month for month in monthly if fiscal_year(month) == fy and month in MONTHS]
            if not fy_months:
                matrix.append("| No eligible observation month | Blank | Blank | Blank | Blank | Blank |")
                continue
            matrix.append("| " + " | ".join([f"FY {fy} subtotal", *display(values), coverage(fy_months)]) + " |")
            matrix.extend("| " + " | ".join([month, *display(monthly[month]), coverage([month])]) + " |"
                          for month in fy_months)
    return lines + matrix


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    mode.add_argument("--offline", action="store_true", help="Reconcile original workbooks and source rules only.")
    args = parser.parse_args()
    errors, expected = source_checks()
    checks = []
    issue = "Offline run requested." if args.offline else None
    if not args.offline:
        try:
            checks = run_live(expected, args.prompt_password)
        except mysql.connector.Error as error:
            issue = f"MySQL connection unavailable (error {error.errno})."
        except (getpass.GetPassWarning, EOFError, ValueError):
            issue = "Hidden input or connection configuration unavailable."
    if not checks:
        checks = [(label, len(rows), None, None, None, "UNVERIFIED")
                  for (label, _), rows in zip(LIVE_QUERIES, expected)]
    source = "FAIL" if errors else "PASS"
    live = "FAIL" if any(row[-1] == "FAIL" for row in checks) else (
        "PASS" if all(row[-1] == "PASS" for row in checks) else "UNVERIFIED"
    )
    lines = [
        "# Dashboard 08 fraud reconciliation", "", f"Observation and release cutoff {CUTOFF}.",
        "", "## Original RBI workbooks and MySQL", "",
        f"Original RBI workbook and local consensus reconstruction **{source}**.",
        "Expected 3,588 source cells, 158 trusted observations and 14 conflicting metric-months "
        "covering 336 source candidates. February 2024 retains four blanks.",
        f"Fresh source-to-MySQL **{live}**. {issue or ''}".rstrip(),
        "", "| Comparison | Expected | Actual | Missing/different | Extra/different | Status |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    lines.extend("| " + " | ".join(str(value) if value is not None else "—" for value in row) + " |" for row in checks)
    if errors:
        lines.extend(["", "## Source differences", "", *(f"- {error}" for error in errors)])
    lines.extend(dashboard_tables(expected[4]))
    lines.extend(["", "## Observed Power BI verification", "",
                  "**UNVERIFIED** for all scenarios. This run did not inspect Power BI visuals "
                  "or compare any displayed values with the expectations above."])
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Workbook/source: {source} | Live MySQL: {live} | {REPORT.relative_to(ROOT)}")
    return 1 if "FAIL" in (source, live) else 2 if live == "UNVERIFIED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
