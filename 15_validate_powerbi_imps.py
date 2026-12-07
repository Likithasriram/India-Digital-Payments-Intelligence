"""Reconcile Beyond UPI (IMPS) against the MySQL NPCI fact view."""
import argparse
import csv
import getpass
import os
import warnings
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import mysql.connector

ROOT = Path(__file__).resolve().parent
DB = "india_digital_payments_db"
VIEW = "vw_dpa_npci_monthly_fact_v1"
REPORT = ROOT / "outputs/audit/powerbi_imps_reconciliation.md"
FIRST = date(2021, 4, 1)
LAST = date(2026, 3, 1)
MONTHS = tuple(
    date(year, month, 1)
    for year in range(FIRST.year, LAST.year + 1)
    for month in range(1, 13)
    if FIRST <= date(year, month, 1) <= LAST
)
TARGETS = ("2688.52", "310.58", "-12.12", "11551.98", "971")
CARD_LABELS = (
    "Total transactions (crore)",
    "Total transaction value (lakh crore)",
    "Transaction YoY growth (%)",
    "Weighted average transfer value (INR)",
    "Latest live banks",
)


def snapshot_rows():
    path = ROOT / "outputs/clean/npci_imps_monthly.csv"
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            month = date.fromisoformat(row["period"])
            if row["product"] == "IMPS" and FIRST <= month <= LAST:
                volume = Decimal(row["volume_mn"])
                value = Decimal(row["value_cr"])
                yield month, volume, value, Decimal(row["banks_count"]), value * 10 / volume


def mysql_rows(prompt_password):
    password = os.getenv("MYSQL_PASSWORD")
    if prompt_password:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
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
                f"""SELECT month_key, transaction_volume_mn, transaction_value_cr,
                           banks_live_count, average_transaction_value_rs
                    FROM {VIEW}
                    WHERE channel_key = %s AND month_key BETWEEN %s AND %s""",
                ("IMPS", FIRST, LAST),
            )
            return cursor.fetchall()


def index_months(rows):
    indexed = {}
    for month, volume, value, banks, average in rows:
        if month in indexed:
            raise ValueError("Duplicate IMPS month in the reconciliation range.")
        if (
            any(metric is None for metric in (volume, value, banks, average))
            or volume <= 0 or min(value, banks, average) < 0
        ):
            raise ValueError("Invalid IMPS metric in the reconciliation range.")
        indexed[month] = (volume, value, Decimal(banks), average)
    if indexed.keys() != set(MONTHS):
        raise ValueError("Expected one IMPS observation for each of the 60 months.")
    return indexed


def period_cards(indexed, start, end):
    selected = [month for month in MONTHS if start <= month <= end]
    volume = sum(indexed[month][0] for month in selected)
    value = sum(indexed[month][1] for month in selected)
    prior = [month.replace(year=month.year - 1) for month in selected]
    growth = None
    if all(month in indexed for month in prior):
        prior_volume = sum(indexed[month][0] for month in prior)
        growth = 100 * (volume / prior_volume - 1)
    return volume / 10, value / 100000, growth, value * 10 / volume, indexed[end][2]


def dashboard_cards(indexed):
    total = period_cards(indexed, FIRST, LAST)
    fiscal_growth = period_cards(indexed, date(2025, 4, 1), LAST)[2]
    return (*total[:2], fiscal_growth, *total[3:])


def parse_period(text):
    try:
        start, end = (date.fromisoformat(f"{part}-01") for part in text.split(":"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Use YYYY-MM:YYYY-MM for a selected period.") from exc
    if not FIRST <= start <= end <= LAST:
        raise argparse.ArgumentTypeError("Select an ordered range within April 2021 through March 2026.")
    return start, end


def comparison(label, expected, actual, live, places=2, extract=None):
    unit = Decimal(1).scaleb(-places)

    def rounded(value):
        return value.quantize(unit, rounding=ROUND_HALF_UP) if value is not None else None

    def shown(value):
        return f"{value:,.{places}f}" if value is not None else "—"

    expected, actual = rounded(expected), rounded(actual)
    difference = actual - expected if actual is not None and expected is not None else None
    status = "UNVERIFIED"
    if live:
        status = "PASS" if actual == expected else "FAIL"
    fields = [label, shown(expected), shown(actual), shown(difference), status]
    if extract is not None:
        extract = rounded(extract)
        extract_difference = extract - expected
        fields.extend((shown(extract), shown(extract_difference), "PASS" if extract_difference == 0 else "FAIL"))
    return "| " + " | ".join(fields) + " |", status


def write_report(reference, actual, periods, issue):
    ist = timezone(timedelta(hours=5, minutes=30))
    lines = [
        "# Beyond UPI - IMPS reconciliation", "",
        f"Run time (IST) {datetime.now(ist).isoformat(timespec='seconds')}.",
        f"MySQL source `{DB}.{VIEW}`, filtered to IMPS for April 2021 through March 2026.",
        "Monthly volume and bank targets come from the packaged NPCI IMPS clean extract. "
        "Monthly ticket targets divide extract value by volume and are compared with the view's monthly ticket column.",
        "For each selected range, volume and value are summed, the weighted ticket uses total value and volume, "
        "and the bank count comes from the last selected month.",
        "Selected-period YoY uses the same months a year earlier. An em dash for YoY represents a blank "
        "when the full prior period falls outside the snapshot.",
        "Differences are MySQL actual minus expected at the displayed precision. YoY differences are percentage points.",
        "",
    ]
    if issue:
        lines.extend([f"**{issue}**", ""])
    statuses = []

    def table(title, labels, expected, observed, places, extract=None):
        lines.extend([
            f"## {title}", "",
            "| Metric | Expected | MySQL actual | Difference | Status |" + (" NPCI extract | Extract difference | Extract status |" if extract else ""),
            "| --- | ---: | ---: | ---: | --- |" + (" ---: | ---: | --- |" if extract else ""),
        ])
        for i, (label, target, precision) in enumerate(zip(labels, expected, places)):
            row, status = comparison(
                label, target, observed[i] if observed else None, actual is not None,
                precision, extract[i] if extract else None,
            )
            lines.append(row)
            statuses.append(status)
        lines.append("")

    labels = (*CARD_LABELS[:2], "FY 2025–26 vs FY 2024–25 transaction YoY (%)",
              CARD_LABELS[3], "Latest live banks (March 2026)")
    table("Dashboard targets", labels, tuple(map(Decimal, TARGETS)),
          dashboard_cards(actual) if actual else None, (2, 2, 2, 2, 0), dashboard_cards(reference))

    monthly_labels = ("Transactions (crore)", "Participating banks", "Average transfer value (INR)")
    lines.extend([
        "## Monthly trends", "",
        "| Month | Metric | Expected | MySQL actual | Difference | Status |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ])
    for month in MONTHS:
        volume, _, banks, average = reference[month]
        observed_volume, _, observed_banks, observed_average = actual[month] if actual else (None,) * 4
        observed = (observed_volume / 10 if actual else None, observed_banks, observed_average)
        for label, target, value, places in zip(monthly_labels, (volume / 10, banks, average), observed, (2, 0, 2)):
            row, status = comparison(f"{month:%Y-%m} | {label}", target, value, actual is not None, places)
            lines.append(row)
            statuses.append(status)
    lines.append("")

    for start, end in periods:
        table(f"Selected period {start:%Y-%m} through {end:%Y-%m}", CARD_LABELS,
              period_cards(reference, start, end), period_cards(actual, start, end) if actual else None,
              (2, 2, 2, 2, 0))

    lines.append("**Live checks**  " + " · ".join(f"{statuses.count(status)} {status}" for status in ("PASS", "FAIL", "UNVERIFIED")))
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    extract_checks_pass = all(
        Decimal(target) == value.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
        for target, value, places in zip(TARGETS, dashboard_cards(reference), (2, 2, 2, 2, 0))
    )
    return extract_checks_pass and all(status == "PASS" for status in statuses)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    parser.add_argument("--period", action="append", type=parse_period, metavar="YYYY-MM:YYYY-MM",
                        help="Selected period, inclusive. Repeat to validate multiple ranges.")
    args = parser.parse_args()
    periods = args.period or [
        parse_period(text) for text in ("2026-03:2026-03", "2025-04:2026-03", "2024-12:2025-02", "2021-04:2021-06")
    ]
    reference = index_months(snapshot_rows())
    issue = None
    actual = None
    try:
        actual = index_months(mysql_rows(args.prompt_password))
    except mysql.connector.Error as exc:
        reason = "rejected authentication" if exc.errno in (1045, 1698) else "connection or query failed"
        issue = f"Live reconciliation blocked. MySQL {reason} (error {exc.errno})."
    except (getpass.GetPassWarning, EOFError):
        issue = "Live reconciliation blocked. Hidden password input requires an interactive terminal."
    except ValueError:
        issue = "Live reconciliation failed. MySQL rows or connection settings failed validation."
    passed = write_report(reference, actual, periods, issue)
    print(f"{'PASS' if passed else 'INCOMPLETE' if issue else 'FAIL'} {REPORT.relative_to(ROOT)}")
    return 0 if passed else 2 if issue else 1


if __name__ == "__main__":
    raise SystemExit(main())
