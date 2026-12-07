"""Reconcile India at a Glance against the existing NPCI Power BI fact view."""
import argparse
import csv
import getpass
import os
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import mysql.connector

ROOT = Path(__file__).resolve().parent
DB = "india_digital_payments_db"
VIEW = "vw_dpa_npci_monthly_fact_v1"
REPORT = ROOT / "outputs/audit/powerbi_india_at_a_glance_reconciliation.md"
FIRST = date(2021, 4, 1)
END = date(2026, 4, 1)
CHANNELS = ("UPI", "IMPS", "NETC")
DASHBOARD = {
    "Total transactions (crore)": "73355.34",
    "Total transaction value (lakh crore)": "1311.84",
    "Weighted average transaction value (INR)": "1788.34",
    "FY 2025-26 vs FY 2024-25 transaction YoY (%)": "28.26",
}
CENT = Decimal("0.01")


def snapshot_rows():
    rows = []
    for channel in CHANNELS:
        with (ROOT / f"outputs/clean/npci_{channel.lower()}_monthly.csv").open(
            encoding="utf-8-sig", newline=""
        ) as source:
            for row in csv.DictReader(source):
                month = date.fromisoformat(row["period"])
                if FIRST <= month < END:
                    volume, value = (
                        ("netc_txn_volume_mn", "netc_txn_amount_cr")
                        if channel == "NETC" else ("volume_mn", "value_cr")
                    )
                    rows.append((channel, month, Decimal(row[volume]), Decimal(row[value])))
    return rows


def mysql_rows(prompt_password):
    password = getpass.getpass("MySQL password (input hidden): ") if prompt_password else os.getenv("MYSQL_PASSWORD")
    with mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"),
        password=password,
        database=DB,
        connection_timeout=10,
    ) as connection:
        connection.start_transaction(readonly=True)
        with connection.cursor() as cursor:
            cursor.execute(
                f"""SELECT channel_key, month_key, transaction_volume_mn, transaction_value_cr
                FROM {VIEW}
                WHERE month_key >= %s AND month_key < %s""",
                (FIRST, END),
            )
            return cursor.fetchall()


def metrics(rows):
    expected_keys = {
        (channel, date(year, month, 1))
        for channel in CHANNELS
        for year in range(FIRST.year, END.year + 1)
        for month in range(1, 13)
        if FIRST <= date(year, month, 1) < END
    }
    if len(rows) != len(expected_keys) or {(r[0], r[1]) for r in rows} != expected_keys:
        raise ValueError("Expected exactly one observation for each of 60 months per channel.")
    by_month = defaultdict(Decimal)
    by_fy = defaultdict(Decimal)
    channel_volume = defaultdict(Decimal)
    channel_value = defaultdict(Decimal)
    for channel, month, volume, value in rows:
        if volume is None or value is None or volume < 0 or value < 0:
            raise ValueError("Found a missing or negative transaction metric.")
        by_month[month] += volume
        by_fy[month.year - (month.month < 4)] += volume
        channel_volume[channel] += volume
        channel_value[channel] += value
    total_volume = sum(channel_volume.values())
    total_value = sum(channel_value.values())
    result = dict(zip(DASHBOARD, (
        total_volume / 10,
        total_value / 100000,
        total_value * 10 / total_volume,
        100 * (by_fy[2025] / by_fy[2024] - 1),
    )))
    result["FY 2024-25 vs FY 2023-24 transaction YoY (%)"] = 100 * (by_fy[2024] / by_fy[2023] - 1)
    for year, month, label in ((2022, 7, "July 2022"), (2025, 6, "June 2025")):
        result[f"{label} transaction YoY (%)"] = 100 * (
            by_month[date(year, month, 1)] / by_month[date(year - 1, month, 1)] - 1
        )
    for channel in CHANNELS:
        result[f"{channel} contribution by volume (%)"] = 100 * channel_volume[channel] / total_volume
        result[f"{channel} contribution by value (%)"] = 100 * channel_value[channel] / total_value
    return result


def display(value):
    return f"{value.quantize(CENT, rounding=ROUND_HALF_UP):,.2f}"


def write_report(reference, actual, issue):
    lines = [
        "# India at a Glance reconciliation", "",
        f"Run time (IST) {datetime.now(timezone(timedelta(hours=5, minutes=30))).isoformat(timespec='seconds')}.",
        f"Source view `{DB}.{VIEW}`.", "",
        "Scope covers UPI, IMPS and NETC from April 2021 through March 2026.",
        "Financial years run April through March. Growth compares summed volume against the same period a year earlier.",
        "The weighted average divides total rupee value by total transactions. Each contribution divides the channel total by the corresponding three-channel total.",
        "Differences use actual minus expected at two-decimal display precision. Percentage differences are percentage points.",
        "The four supplied dashboard figures are dashboard targets. Other targets use the packaged NPCI clean extracts as a reference.",
        "",
    ]
    if issue:
        lines.extend([f"**Live reconciliation blocked.** {issue}", ""])
    lines += [
        "| Metric | Expected | Expected source | MySQL actual | Difference | Status | Extract reference |",
        "| --- | ---: | --- | ---: | ---: | --- | ---: |",
    ]
    passed = actual is not None
    for label, baseline in reference.items():
        expected = Decimal(DASHBOARD[label]) if label in DASHBOARD else baseline
        source = "Dashboard" if label in DASHBOARD else "NPCI extracts"
        observed = difference = "—"
        status = "UNVERIFIED"
        if actual is not None:
            observed = display(actual[label])
            difference_value = actual[label].quantize(CENT, rounding=ROUND_HALF_UP) - expected.quantize(
                CENT, rounding=ROUND_HALF_UP
            )
            difference = display(difference_value)
            status = "PASS" if difference_value == 0 else "FAIL"
            passed = passed and status == "PASS"
        lines.append(f"| {label} | {display(expected)} | {source} | {observed} | {difference} | {status} | {display(baseline)} |")
    if actual is None:
        lines += ["", "An authenticated run is required to populate the MySQL results. "
                  "Use `--prompt-password` for hidden input or the existing `MYSQL_PASSWORD` environment variable."]
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return passed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-password", action="store_true", help="Read the MySQL password from hidden terminal input.")
    args = parser.parse_args()
    reference = metrics(snapshot_rows())
    actual = None
    issue = None
    try:
        actual = metrics(mysql_rows(args.prompt_password))
    except mysql.connector.Error as exc:
        issue = f"MySQL rejected authentication (error {exc.errno})." if exc.errno in (1045, 1698) else (
            f"MySQL connection or query failed (error {exc.errno})."
        )
    except (ValueError, ArithmeticError):
        issue = "MySQL data or connection configuration failed validation."
    passed = write_report(reference, actual, issue)
    print(f"{'PASS' if passed else 'BLOCKED' if issue else 'FAIL'} {REPORT.relative_to(ROOT)}")
    return 0 if passed else 2 if issue else 1


if __name__ == "__main__":
    raise SystemExit(main())
