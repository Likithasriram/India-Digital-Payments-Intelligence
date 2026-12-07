"""Validate Power BI payment patterns using NPCI extracts and a read-only MySQL view."""
import argparse
import csv
import getpass
import os
import warnings
from calendar import monthrange
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import mysql.connector

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "outputs/audit/powerbi_payment_patterns_reconciliation.md"
VIEW = "vw_dpa_npci_monthly_fact_v1"
CHANNELS = ("UPI", "IMPS", "NETC")
MONTHS = tuple(date(2021 + (i + 3) // 12, (i + 3) % 12 + 1, 1) for i in range(60))
FISCAL_YEARS = {2021 + i: MONTHS[12 * i:12 * (i + 1)] for i in range(5)}
KEYS = {(month, channel) for month in MONTHS for channel in CHANNELS}
TARGETS = {
    "MoM (%)": Decimal("10.86"),
    "Financial-year CAGR (%)": Decimal("47.47"),
    "YoY (%)": Decimal("28.26"),
    "Peak month": "2026-03",
    "Average daily transactions (crore)": Decimal("40.17"),
}


def extract_rows():
    for channel in CHANNELS:
        path = ROOT / f"outputs/clean/npci_{channel.lower()}_monthly.csv"
        column = "netc_txn_volume_mn" if channel == "NETC" else "volume_mn"
        with path.open(encoding="utf-8-sig", newline="") as source:
            for row in csv.DictReader(source):
                month = date.fromisoformat(row["period"])
                if MONTHS[0] <= month <= MONTHS[-1]:
                    yield month, row["product"], Decimal(row[column]), None, None


def mysql_rows(prompt_password):
    password = os.getenv("MYSQL_PASSWORD")
    if prompt_password:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
    with mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"), password=password,
        database="india_digital_payments_db", connection_timeout=10,
    ) as connection:
        connection.start_transaction(readonly=True)
        with connection.cursor() as cursor:
            cursor.execute(
                f"""SELECT month_key, channel_key, transaction_volume_mn,
                           volume_mom_pct, volume_yoy_pct
                    FROM {VIEW}
                    WHERE month_key BETWEEN %s AND %s AND channel_key IN (%s, %s, %s)""",
                (MONTHS[0], MONTHS[-1], *CHANNELS),
            )
            return cursor.fetchall()


def index_rows(rows):
    result = {}
    for month, channel, volume, mom, yoy in rows:
        key = month, channel
        if key not in KEYS or key in result or volume is None or volume < 0:
            raise ValueError("Unexpected or duplicate channel-month, or invalid volume.")
        result[key] = volume, mom, yoy
    if result.keys() != KEYS:
        raise ValueError("Expected one observation for each of 180 channel-months.")
    return result


def previous_month(month):
    return (month - timedelta(days=1)).replace(day=1)


def growth(current, prior):
    return 100 * (current / prior - 1) if prior else None


def period_yoy(series, months):
    prior = [month.replace(year=month.year - 1) for month in months]
    if any(month not in series for month in prior):
        return None
    return growth(sum(series[month] for month in months), sum(series[month] for month in prior))


def fiscal_cagr(series, months):
    selected = set(months)
    complete_years = [year for year, fy_months in FISCAL_YEARS.items() if selected.issuperset(fy_months)]
    if len(complete_years) < 2:
        return None
    first, last = complete_years[0], complete_years[-1]
    initial = sum(series[m] for m in FISCAL_YEARS[first])
    ending = sum(series[m] for m in FISCAL_YEARS[last])
    return 100 * ((ending / initial) ** (Decimal(1) / (last - first)) - 1) if initial else None


def rolling_average(series, month):
    prior = previous_month(month)
    window = (previous_month(prior), prior, month)
    if all(member in series for member in window):
        return sum(series[member] for member in window) / 3
    return None


def card_metrics(series, months):
    latest = months[-1]
    peak_volume = max(series[month] for month in months)
    peaks = ", ".join(month.strftime("%Y-%m") for month in months if series[month] == peak_volume)
    day_count = sum(monthrange(month.year, month.month)[1] for month in months)
    # The unfiltered YoY card displays the latest complete financial year's growth.
    yoy_months = FISCAL_YEARS[max(FISCAL_YEARS)] if months == MONTHS else months
    return {
        "MoM (%)": growth(series[latest], series.get(previous_month(latest))),
        "Financial-year CAGR (%)": fiscal_cagr(series, months),
        "YoY (%)": period_yoy(series, yoy_months),
        "Peak month": peaks,
        "Peak volume (crore)": peak_volume,
        "Average daily transactions (crore)": sum(series[month] for month in months) / day_count,
        "Calendar days": day_count,
    }


def calculated_checks(index):
    checks = {}
    selections = [("FULL", MONTHS)]
    selections.extend((f"FY{year}-{(year + 1) % 100:02}", months) for year, months in FISCAL_YEARS.items())
    selections.extend((month.strftime("%Y-%m"), (month,)) for month in MONTHS)
    for label in ("ALL", *CHANNELS):
        channels = CHANNELS if label == "ALL" else (label,)
        series = {month: sum(index[month, channel][0] for channel in channels) / 10 for month in MONTHS}
        for scope, months in selections:
            for name, value in card_metrics(series, months).items():
                checks[label, scope, name] = value
            if len(months) == 1:
                month = months[0]
                checks[label, scope, "Rolling three-month average (crore)"] = rolling_average(series, month)
                checks[label, scope, "Heatmap MoM (%)"] = growth(series[month], series.get(previous_month(month)))
                checks[label, scope, "Heatmap YoY (%)"] = period_yoy(series, months)
            else:
                for calendar_month in range(1, 13):
                    volumes = [series[month] for month in months if month.month == calendar_month]
                    checks[label, scope, f"Seasonality {calendar_month:02} mean volume (crore)"] = (
                        sum(volumes) / len(volumes) if volumes else None
                    )
    return checks


def compare(expected, actual, available=True):
    def display(value):
        if isinstance(value, Decimal):
            return value.quantize(Decimal(".01"), rounding=ROUND_HALF_UP)
        return value

    def show(value):
        return "BLANK" if value is None else str(value)

    expected, actual = display(expected), display(actual)
    comparable = isinstance(expected, (Decimal, int)) and isinstance(actual, (Decimal, int))
    difference = show(actual - expected) if available and comparable else "—"
    status = ("PASS" if expected == actual else "FAIL") if available else "UNVERIFIED"
    return show(expected), show(actual) if available else "—", difference, status


def summary(counts):
    return " · ".join(f"{counts[status]:,} {status}" for status in ("PASS", "FAIL", "UNVERIFIED"))


def write_report(reference, actual, issue, source_failed=False):
    extract_checks = calculated_checks(reference)
    live_checks = calculated_checks(actual) if actual is not None else {}
    observed_extract, observed_live, reconciliation = Counter(), Counter(), Counter()
    lines = [
        "# Power BI payment patterns reconciliation", "",
        f"Run time (IST) {datetime.now(timezone(timedelta(hours=5, minutes=30))).isoformat(timespec='seconds')}.",
        f"Source NPCI cleaned CSVs and MySQL `india_digital_payments_db.{VIEW}`.",
        "Scope April 2021 to March 2026, UPI, IMPS, NETC and the combined channel total.",
        "Known Power BI targets cover five unfiltered cards. Other calculations are source-to-MySQL checks.",
        "FULL and FY MoM use the last selected month's rate. FULL YoY uses FY 2025–26 versus FY 2024–25. "
        "FY YoY uses the preceding FY, and month YoY uses the same month one year earlier.",
        "CAGR uses the first and last complete FY totals and elapsed fiscal years. It is blank with fewer than two complete years.",
        "Peak volume uses the maximum selected monthly total and lists all tied months. Daily averages divide summed "
        "transactions by actual selected calendar days, including leap days.",
        "Rolling averages use the selected month and two preceding calendar months, including history outside the selection. "
        "Seasonality uses the arithmetic mean of volume by calendar month. Heatmaps use monthly MoM and YoY growth cells.",
        "Incomplete historical windows and growth with a zero baseline remain blank. "
        "Decimal comparisons use half-up rounding to two places. Differences are actual minus expected.",
        "",
    ]
    if issue:
        lines.extend([f"**{issue}**", ""])
    lines.extend([
        "## Observed Power BI targets", "",
        "| Card | Power BI | Extract | Difference | Extract status | MySQL | Difference | MySQL status |",
        "| --- | ---: | ---: | ---: | --- | ---: | ---: | --- |",
    ])
    for metric, target in TARGETS.items():
        key = "ALL", "FULL", metric
        extract_row = compare(target, extract_checks[key])
        live_row = compare(target, live_checks.get(key), actual is not None)
        observed_extract[extract_row[-1]] += 1
        observed_live[live_row[-1]] += 1
        lines.append("| " + " | ".join((metric, *extract_row, *live_row[1:])) + " |")

    lines.extend([
        "", "## Source-to-MySQL checks", "",
        "| Channel | Filter | Metric | Extract | MySQL | Difference | Status |",
        "| --- | --- | --- | ---: | ---: | ---: | --- |",
    ])
    for (channel, scope, metric), expected in extract_checks.items():
        row = compare(expected, live_checks.get((channel, scope, metric)), actual is not None)
        reconciliation[row[-1]] += 1
        lines.append("| " + " | ".join((channel, scope, metric, *row)) + " |")
    for month, channel in sorted(KEYS):
        scope = month.strftime("%Y-%m")
        stored = actual[month, channel][1:] if actual is not None else (None, None)
        for kind, value in zip(("MoM", "YoY"), stored):
            row = compare(extract_checks[channel, scope, f"Heatmap {kind} (%)"], value, actual is not None)
            reconciliation[row[-1]] += 1
            lines.append("| " + " | ".join((channel, scope, f"Published MySQL {kind} (%)", *row)) + " |")

    source_status = "FAIL" if source_failed or reconciliation["FAIL"] else "INCOMPLETE" if actual is None else "PASS"
    dashboard_status = (
        "FAIL" if observed_extract["FAIL"] or observed_live["FAIL"]
        else "INCOMPLETE" if observed_live["UNVERIFIED"] else "PASS"
    )
    lines.extend([
        "", "## Status", "",
        f"- Source-to-MySQL reconciliation **{source_status}**. {summary(reconciliation)}.",
        f"- Observed Power BI verification **{dashboard_status}** across {len(TARGETS)} supplied cards.",
        f"  - Extract versus observed {summary(observed_extract)}.",
        f"  - MySQL versus observed {summary(observed_live)}.",
    ])
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return source_status, dashboard_status


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    args = parser.parse_args()
    reference = index_rows(extract_rows())
    actual = None
    issue = None
    source_failed = False
    try:
        actual = index_rows(mysql_rows(args.prompt_password))
    except mysql.connector.Error as exc:
        reason = "rejected authentication" if exc.errno in (1045, 1698) else "connection or query failed"
        issue = f"Live reconciliation blocked. MySQL {reason} (error {exc.errno})."
    except (getpass.GetPassWarning, EOFError):
        issue = "Live reconciliation blocked. Hidden password input requires an interactive terminal."
    except ValueError:
        source_failed = True
        issue = "Live reconciliation failed. Invalid MySQL coverage, volumes or connection settings."
    source, dashboard = write_report(reference, actual, issue, source_failed)
    print(f"Source-to-MySQL: {source} | Observed Power BI: {dashboard} | {REPORT.relative_to(ROOT)}")
    if "FAIL" in (source, dashboard):
        return 1
    return 2 if "INCOMPLETE" in (source, dashboard) else 0


if __name__ == "__main__":
    raise SystemExit(main())
