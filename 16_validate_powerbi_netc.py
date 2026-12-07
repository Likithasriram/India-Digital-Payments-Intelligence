"""Read-only Power BI NETC reconciliation against the NPCI extract and MySQL."""
import argparse
import csv
import getpass
import os
import warnings
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from typing import NamedTuple

import mysql.connector

ROOT = Path(__file__).resolve().parent
DATABASE = "india_digital_payments_db"
VIEW = "vw_dpa_npci_monthly_fact_v1"
REPORT = ROOT / "outputs/audit/powerbi_netc_reconciliation.md"
FIRST = date(2021, 4, 1)
LAST = date(2026, 3, 1)
MONTHS = tuple(
    date(year, month, 1)
    for year in range(FIRST.year, LAST.year + 1)
    for month in range(1, 13)
    if FIRST <= date(year, month, 1) <= LAST
)
PERIOD_METRICS = (
    ("Toll transactions (crore)", 2),
    ("Toll value (lakh crore)", 2),
    ("Transaction YoY growth (%)", 2),
    ("Weighted average toll payment (INR)", 2),
    ("Latest cumulative FASTag issuance (tags)", 0),
    ("Latest cumulative FASTag issuance (crore tags)", 2),
)
TARGETS = tuple(map(Decimal, ("1833.68", "3.13", "5.70", "170.62", "122452408", "12.25")))


class Observation(NamedTuple):
    month: date
    volume_mn: Decimal
    value_cr: Decimal
    average_rs: Decimal
    tags: Decimal
    tag_basis: str
    annual_pass_mn: Decimal | None


def extract_rows():
    path = ROOT / "outputs/clean/npci_netc_monthly.csv"
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            month = date.fromisoformat(row["period"])
            if row["product"] == "NETC" and FIRST <= month <= LAST:
                volume = Decimal(row["netc_txn_volume_mn"])
                value = Decimal(row["netc_txn_amount_cr"])
                annual_pass = row["annual_pass_volume_mn"].strip()
                yield Observation(month, volume, value, value * 10 / volume,
                                  Decimal(row["tag_issuance_nos"]), row["tag_issuance_basis"],
                                  Decimal(annual_pass) if annual_pass else None)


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
        database=DATABASE,
        connection_timeout=10,
    ) as connection:
        connection.start_transaction(readonly=True)
        with connection.cursor() as cursor:
            cursor.execute(
                f"""SELECT month_key, transaction_volume_mn, transaction_value_cr,
                           average_transaction_value_rs, tag_issuance_nos_btd,
                           tag_issuance_basis, annual_pass_volume_mn_reported
                    FROM {VIEW}
                    WHERE channel_key = %s AND month_key BETWEEN %s AND %s
                    ORDER BY month_key""",
                ("NETC", FIRST, LAST),
            )
            return [Observation(*row) for row in cursor.fetchall()]


def month_index(rows):
    result = {}
    for row in rows:
        if row.month in result or row.month not in MONTHS:
            raise ValueError("Unexpected or duplicate NETC month.")
        result[row.month] = row
    return result


def period_metrics(index, start, end):
    months = [month for month in MONTHS if start <= month <= end]
    rows = [index[month] for month in months if month in index]
    tags = next((row.tags for row in reversed(rows) if row.tags is not None), None)
    tags_cr = tags / 10000000 if tags is not None else None
    if len(rows) != len(months):
        return None, None, None, None, tags, tags_cr
    volumes = [row.volume_mn for row in rows]
    values = [row.value_cr for row in rows]
    volume = sum(volumes) if None not in volumes else None
    value = sum(values) if None not in values else None
    prior_rows = [index.get(month.replace(year=month.year - 1)) for month in months]
    growth = None
    if volume is not None and all(row is not None and row.volume_mn is not None for row in prior_rows):
        prior_volume = sum(row.volume_mn for row in prior_rows)
        if prior_volume:
            growth = 100 * (volume / prior_volume - 1)
    return (
        volume / 10 if volume is not None else None,
        value / 100000 if value is not None else None,
        growth,
        value * 10 / volume if value is not None and volume else None,
        tags,
        tags_cr,
    )


def full_metrics(index):
    total = period_metrics(index, FIRST, LAST)
    fy_yoy = period_metrics(index, date(2025, 4, 1), LAST)[2]
    reported = sum(row.annual_pass_mn is not None for row in index.values())
    missing = len(index) - reported
    return (*total[:2], fy_yoy, *total[3:], len(index), reported, missing,
            sum(row.tags is not None for row in index.values()),
            int(LAST in index and index[LAST].tags is not None))


def parse_period(text):
    try:
        start, end = (date.fromisoformat(f"{part}-01") for part in text.split(":"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Use YYYY-MM:YYYY-MM.") from exc
    if not FIRST <= start <= end <= LAST:
        raise argparse.ArgumentTypeError("Use an ordered range within April 2021 through March 2026.")
    return start, end


def compare(expected, actual, places, available):
    unit = Decimal(1).scaleb(-places)
    def normalized(value):
        if value is None:
            return None
        value = Decimal(value)
        return value.quantize(unit, rounding=ROUND_HALF_UP) if places else value

    expected, actual = normalized(expected), normalized(actual)
    difference = actual - expected if expected is not None and actual is not None else None
    status = ("PASS" if expected == actual else "FAIL") if available else "UNVERIFIED"
    def shown(value):
        if value is None:
            return "\u2014"
        if not places and value != value.to_integral_value():
            return f"{value.normalize():,f}"
        return f"{value:,.{places}f}"

    fields = tuple(shown(value) for value in (expected, actual, difference))
    return (*fields, status)


def write_report(reference, actual, periods, issue):
    ist = timezone(timedelta(hours=5, minutes=30))
    lines = [
        "# NETC Power BI reconciliation", "",
        f"Run time (IST) {datetime.now(ist).isoformat(timespec='seconds')}.",
        f"Live source `{DATABASE}.{VIEW}` filtered to NETC, April 2021 through March 2026.",
        "Reference source `outputs/clean/npci_netc_monthly.csv`. The NETC source volume field includes toll and parking.",
        "Comparisons use half-up display rounding to two decimals for displayed KPIs and exact integer comparisons "
        "for counts. Monthly toll volume and annual pass volume use six decimal places in millions.",
        "Differences are actual minus expected. YoY differences are percentage points.",
        "Period calculations sum volume and value, recompute the weighted toll payment, "
        "and compare transaction volume with the same months a year earlier. YoY stays blank when the full prior period "
        "is unavailable. Issuance uses the last reported observation in the filter window. Annual pass blanks remain blank.",
        "", "## FASTag metadata discrepancy", "",
        "The extract labels issuance `BTD`. The unified SQL definition carries `FY_TO_DATE`, but each "
        "observed April issuance count is higher than the preceding March count. "
        "For example, March 2025 reports 107,227,494 tags and April 2025 reports 108,544,984 tags. "
        "The reconciliation treats issuance as cumulative, as reported, and never sums it.", "",
    ]
    if actual is not None:
        bases = Counter(row.tag_basis for row in actual.values())
        lines.extend(["Live issuance basis counts " + ", ".join(
            f"`{basis or 'NULL'}` ({count})" for basis, count in bases.items()
        ) + ".", ""])
    if issue:
        lines.extend([f"**{issue}**", ""])

    live_statuses = Counter()
    extract_statuses = Counter()

    def add(label, expected, observed, places, extract_available=False, extract=None, row_available=True):
        fields = compare(expected, observed, places, actual is not None)
        if actual is not None and not row_available:
            fields = (*fields[:-1], "FAIL")
        live_statuses[fields[-1]] += 1
        if extract_available:
            extract_fields = compare(expected, extract, places, True)[1:]
            extract_statuses[extract_fields[-1]] += 1
            fields += extract_fields
        lines.append("| " + " | ".join((label, *fields)) + " |")

    header = "| Metric | Expected | MySQL actual | Difference | Live status |"
    separator = "| --- | ---: | ---: | ---: | --- |"
    metrics = list(PERIOD_METRICS) + [
        ("Monthly observations", 0), ("Annual pass reported months", 0), ("Annual pass missing months", 0),
        ("Months with FASTag issuance", 0), ("March 2026 issuance present (1 = yes)", 0),
    ]
    metrics[2] = ("FY 2025–26 vs FY 2024–25 transaction YoY (%)", 2)
    expected = (*TARGETS, 60, 8, 52, 60, 1)
    observed = full_metrics(actual) if actual is not None else (None,) * len(metrics)
    lines.extend(["## Dashboard KPIs and coverage", "",
                  header + " NPCI extract | Extract difference | Extract status |",
                  separator + " ---: | ---: | --- |"])
    for (label, places), target, value, extract in zip(metrics, expected, observed, full_metrics(reference)):
        add(label, target, value, places, extract_available=True, extract=extract)

    lines.extend(["", "## Monthly trends and annual pass", "", "| Month " + header, "| --- " + separator])
    monthly_metrics = (
        ("Toll transactions (million)", "volume_mn", 6),
        ("Average toll payment (INR)", "average_rs", 2),
        ("Cumulative FASTag issuance (tags)", "tags", 0),
        ("Annual pass volume (million)", "annual_pass_mn", 6),
    )
    for month in MONTHS:
        row = actual.get(month) if actual is not None else None
        for label, field, places in monthly_metrics:
            add(f"{month:%Y-%m} | {label}", getattr(reference[month], field),
                getattr(row, field, None), places, row_available=row is not None)

    for start, end in periods:
        lines.extend(["", f"## Filter {start:%Y-%m} through {end:%Y-%m}", "", header, separator])
        observed = period_metrics(actual, start, end) if actual is not None else (None,) * len(PERIOD_METRICS)
        for (label, places), target, value in zip(PERIOD_METRICS, period_metrics(reference, start, end), observed):
            add(label, target, value, places)

    for label, counts in (("Extract checks", extract_statuses), ("Live checks", live_statuses)):
        lines.extend(["", f"**{label}**  " + " · ".join(
            f"{counts[status]} {status}" for status in ("PASS", "FAIL", "UNVERIFIED")
        )])
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return not (live_statuses["FAIL"] or extract_statuses["FAIL"] or live_statuses["UNVERIFIED"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    parser.add_argument("--period", action="append", type=parse_period, metavar="YYYY-MM:YYYY-MM",
                        help="Check an additional inclusive month range. Repeat to add more ranges.")
    args = parser.parse_args()
    periods = [(date(year, 4, 1), date(year + 1, 3, 1)) for year in range(2021, 2026)]
    periods.extend([(FIRST, FIRST), (date(2025, 8, 1), date(2025, 8, 1)), (LAST, LAST)])
    periods.extend(args.period or [])
    reference = month_index(extract_rows())
    if reference.keys() != set(MONTHS):
        raise SystemExit("The NETC extract must contain one observation for each requested month.")
    actual = None
    issue = None
    exit_on_failure = 1
    try:
        actual = month_index(mysql_rows(args.prompt_password))
    except mysql.connector.Error as exc:
        reason = "rejected authentication" if exc.errno in (1045, 1698) else "connection or query failed"
        issue = f"Live reconciliation blocked. MySQL {reason} (error {exc.errno})."
        exit_on_failure = 2
    except (getpass.GetPassWarning, EOFError):
        issue = "Live reconciliation blocked. Hidden password input requires an interactive terminal."
        exit_on_failure = 2
    except ValueError:
        issue = "Live reconciliation failed. Duplicate or unexpected month, or invalid connection settings."
    passed = write_report(reference, actual, periods, issue)
    status = "PASS" if passed else "INCOMPLETE" if exit_on_failure == 2 else "FAIL"
    print(f"{status} {REPORT.relative_to(ROOT)}")
    return 0 if passed else exit_on_failure


if __name__ == "__main__":
    raise SystemExit(main())
