"""Reconcile Dashboard 05 (Payment Landscape) with NPCI extracts and MySQL."""
import argparse
import csv
import getpass
import json
import os
import warnings
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import mysql.connector

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "outputs/audit/powerbi_payment_landscape_reconciliation.md"
DATABASE = "india_digital_payments_db"
VIEW = "vw_dpa_npci_monthly_fact_v1"
CHANNELS = ("UPI", "IMPS", "NETC")
MONTHS = tuple(date(2021 + (offset + 3) // 12, (offset + 3) % 12 + 1, 1) for offset in range(60))
KEYS = {(month, channel) for month in MONTHS for channel in CHANNELS}
REPRESENTATIVE = ("FULL", "FY2025-26", "2026-03", "2021-04")
TWO_PLACES = Decimal("0.01")
SHARE_TOLERANCE = Decimal("0.000001")
METRICS = (
    "volume_crore", "value_lakh_crore", "weighted_payment_inr", "volume_share_pct",
    "value_share_pct", "volume_yoy_pct", "value_yoy_pct", "volume_rank", "value_rank",
)
STORED_METRICS = ("weighted_payment_inr", "volume_share_pct", "value_share_pct",
                  "volume_yoy_pct", "value_yoy_pct")


def extract_rows():
    for channel in CHANNELS:
        path = ROOT / f"outputs/clean/npci_{channel.lower()}_monthly.csv"
        columns = ("netc_txn_volume_mn", "netc_txn_amount_cr") if channel == "NETC" else ("volume_mn", "value_cr")
        with path.open(encoding="utf-8-sig", newline="") as source:
            for row in csv.DictReader(source):
                month = date.fromisoformat(row["period"])
                if MONTHS[0] <= month <= MONTHS[-1]:
                    yield month, row["product"], *(Decimal(row[column]) for column in columns)


def mysql_rows(prompt_password):
    password = os.getenv("MYSQL_PASSWORD")
    if prompt_password:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
    with mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"), port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"), password=password, database=DATABASE,
        connection_timeout=10,
    ) as connection:
        connection.start_transaction(readonly=True)
        with connection.cursor() as cursor:
            cursor.execute(
                f"""SELECT month_key, channel_key, transaction_volume_mn, transaction_value_cr,
                           average_transaction_value_rs, volume_share_pct, value_share_pct,
                           volume_yoy_pct, value_yoy_pct
                    FROM {VIEW}
                    WHERE month_key BETWEEN %s AND %s AND channel_key IN (%s, %s, %s)""",
                (MONTHS[0], MONTHS[-1], *CHANNELS),
            )
            return cursor.fetchall()


def index_rows(rows):
    indexed = {}
    for month, channel, volume, value, *stored in rows:
        key = month, channel
        if key in indexed or key not in KEYS:
            raise ValueError("Unexpected or duplicate channel-month.")
        if volume is None or value is None or volume < 0 or value < 0:
            raise ValueError("Missing or invalid volume or value.")
        indexed[key] = volume, value, stored
    if indexed.keys() != KEYS:
        raise ValueError(f"Expected 180 distinct channel-months, found {len(indexed)}.")
    return indexed


def ratio(numerator, denominator, multiplier=1):
    return numerator * multiplier / denominator if denominator else None


def growth(current, prior):
    return ratio(current - prior, prior, 100) if prior is not None else None


def ranks_and_leaders(totals):
    positions = {value: rank for rank, value in enumerate(sorted(set(totals.values()), reverse=True), 1)}
    ranks = {channel: positions[value] for channel, value in totals.items()}
    return ranks, ", ".join(sorted(channel for channel, rank in ranks.items() if rank == 1))


def totals_by_channel(index, months, metric):
    return {channel: sum(index[month, channel][metric] for month in months) for channel in CHANNELS}


def scope_metrics(index, months):
    prior = tuple(month.replace(year=month.year - 1) for month in months)
    prior_available = all((month, channel) in index for month in prior for channel in CHANNELS)
    volume = totals_by_channel(index, months, 0)
    value = totals_by_channel(index, months, 1)
    prior_volume = totals_by_channel(index, prior, 0) if prior_available else {}
    prior_value = totals_by_channel(index, prior, 1) if prior_available else {}
    volume_rank, volume_leaders = ranks_and_leaders(volume)
    value_rank, value_leaders = ranks_and_leaders(value)
    grand_volume, grand_value = sum(volume.values()), sum(value.values())
    if prior_available:
        prior_volume["TOTAL"] = sum(prior_volume.values())
        prior_value["TOTAL"] = sum(prior_value.values())
    volume["TOTAL"], value["TOTAL"] = grand_volume, grand_value
    result = {"volume_leaders": volume_leaders, "value_leaders": value_leaders}
    for channel in (*CHANNELS, "TOTAL"):
        v, a = volume[channel], value[channel]
        metrics = (
            v / 10, a / 100000, ratio(a, v, 10), ratio(v, grand_volume, 100),
            ratio(a, grand_value, 100), growth(v, prior_volume.get(channel)),
            growth(a, prior_value.get(channel)), volume_rank.get(channel), value_rank.get(channel),
        )
        result.update((f"{channel}.{metric}", number) for metric, number in zip(METRICS, metrics))
    if months == MONTHS:
        latest_fy = scope_metrics(index, MONTHS[-12:])
        for channel in (*CHANNELS, "TOTAL"):
            key = f"{channel}.volume_yoy_pct"
            result[key] = latest_fy[key]

    channel_growth = {
        channel: result[f"{channel}.volume_yoy_pct"] for channel in CHANNELS
        if result[f"{channel}.volume_yoy_pct"] is not None
    }
    average_payment = {
        channel: result[f"{channel}.weighted_payment_inr"] for channel in CHANNELS
        if result[f"{channel}.weighted_payment_inr"] is not None
    }
    result["fastest_growing_channel"] = ranks_and_leaders(channel_growth)[1] if channel_growth else None
    result["highest_average_payment_channel"] = ranks_and_leaders(average_payment)[1] if average_payment else None
    return result


def share_check(shares):
    return "PASS" if all(value is not None for value in shares) and abs(sum(shares) - 100) <= SHARE_TOLERANCE else "FAIL"


def normalized(value):
    return value.quantize(TWO_PLACES, rounding=ROUND_HALF_UP) if isinstance(value, Decimal) else value


def shown(value):
    if value is None:
        return "BLANK"
    return str(value).replace("|", r"\|").replace("\n", " ")


def compare(expected, actual, available):
    if not available:
        return "—", "UNVERIFIED"
    expected, actual = normalized(expected), normalized(actual)
    numeric = (int, Decimal)
    difference = actual - expected if isinstance(actual, numeric) and isinstance(expected, numeric) else "—"
    return shown(difference), "PASS" if expected == actual else "FAIL"


def parse_period(text):
    try:
        start, end = (date.fromisoformat(f"{part}-01") for part in text.split(":"))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Use YYYY-MM:YYYY-MM.") from exc
    if start not in MONTHS or end not in MONTHS or start > end:
        raise argparse.ArgumentTypeError("Use an ordered range within April 2021 through March 2026.")
    return start, end


def scopes(extra):
    yield "FULL", MONTHS
    for year in range(2021, 2026):
        yield f"FY{year}-{str(year + 1)[-2:]}", tuple(
            month for month in MONTHS if date(year, 4, 1) <= month < date(year + 1, 4, 1)
        )
    for month in MONTHS:
        yield f"{month:%Y-%m}", (month,)
    for start, end in dict.fromkeys(extra):
        yield f"{start:%Y-%m}:{end:%Y-%m}", tuple(month for month in MONTHS if start <= month <= end)


def write_report(reference, actual, targets, selections, issue, source_failed=False):
    now = datetime.now(timezone(timedelta(hours=5, minutes=30)))
    lines = [
        "# Dashboard 05 - Payment Landscape reconciliation", "",
        f"Run time (IST) {now.isoformat(timespec='seconds')}.",
        f"MySQL source `{DATABASE}.{VIEW}`, filtered to UPI, IMPS and NETC, April 2021 through March 2026.",
        "Matrix metrics are independently computed from extract and MySQL base values. "
        "Monthly comparisons also check the MySQL view's published shares, weighted payment and YoY.",
        "Shares use the selected period's three-channel totals. Weighted payment uses aggregate value and volume.",
        "Ranks use unrounded totals and dense descending ranks. Every tied leader is listed alphabetically.",
        "FULL volume YoY compares the latest complete financial year with the preceding financial year. "
        "Other YoY measures compare the selected months with the same months one year earlier. "
        "YoY stays blank if the applicable prior window is incomplete or its total is zero.",
        "Numeric differences use two-decimal display rounding, with exact integer ranks. "
        "Share sum checks use unrounded shares within 0.000001 percentage point of 100.",
        "Dashboard targets are independent. Supply a flat JSON object keyed by the report's check IDs with "
        "numeric values, comma-separated alphabetical leader names, or null for a visible blank.",
        "",
    ]
    if issue:
        lines.extend([f"**{issue}**", ""])
    if not targets:
        lines.extend(["**Dashboard 05 targets were unavailable.** Dashboard comparisons remain unverified.", ""])
    extract_counts, live_counts, dashboard_counts = Counter(), Counter(), Counter()
    representative = {scope: Counter() for scope in REPRESENTATIVE}
    target_keys = set()

    for scope, months in selections:
        expected = scope_metrics(reference, months)
        observed = scope_metrics(actual, months) if actual is not None else {}
        lines.extend([
            f"## {scope}", "",
            "| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |",
            "| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |",
        ])
        for label, extract in expected.items():
            key = f"{scope}.{label}"
            target_keys.add(key)
            live = observed.get(label)
            live_diff, live_status = compare(extract, live, actual is not None)
            target = targets.get(key)
            extract_diff, extract_status = compare(target, extract, key in targets)
            dashboard_diff, dashboard_status = compare(target, live, key in targets and actual is not None)
            live_counts[live_status] += 1
            dashboard_counts.update((extract_status, dashboard_status))
            if scope in representative and key in targets:
                representative[scope].update((extract_status, dashboard_status))
            fields = (key, shown(normalized(extract)), shown(normalized(live)) if actual is not None else "—",
                      live_diff, live_status, shown(target) if key in targets else "—",
                      extract_diff, extract_status, dashboard_diff, dashboard_status)
            lines.append("| " + " | ".join(fields) + " |")

        for metric in ("volume_share_pct", "value_share_pct"):
            extract_status = share_check([expected[f"{channel}.{metric}"] for channel in CHANNELS])
            live_status = (share_check([observed[f"{channel}.{metric}"] for channel in CHANNELS])
                           if actual is not None else "UNVERIFIED")
            live_counts[live_status] += 1
            lines.extend(["", f"{metric} sum to 100% — extract **{extract_status}**, MySQL **{live_status}**."])
            extract_counts[extract_status] += 1

        if len(months) == 1:
            lines.extend(["", "| MySQL view field | Extract expected | MySQL actual | Difference | Status |",
                          "| --- | ---: | ---: | ---: | --- |"])
            for channel in CHANNELS:
                stored = actual[months[0], channel][2] if actual is not None else (None,) * len(STORED_METRICS)
                for metric, live in zip(STORED_METRICS, stored):
                    extract = expected[f"{channel}.{metric}"]
                    difference, status = compare(extract, live, actual is not None)
                    live_counts[status] += 1
                    lines.append(f"| {channel}.{metric} | {shown(normalized(extract))} | "
                                 f"{shown(normalized(live)) if actual is not None else '—'} | {difference} | {status} |")
            for metric, position in (("volume_share_pct", 1), ("value_share_pct", 2)):
                status = (share_check([actual[months[0], channel][2][position] for channel in CHANNELS])
                          if actual is not None else "UNVERIFIED")
                live_counts[status] += 1
                lines.extend(["", f"MySQL view {metric} sums to 100% — **{status}**."])
        lines.append("")

    unknown = targets.keys() - target_keys
    if unknown:
        lines.extend(["**Unknown dashboard check IDs**", "", *(f"- {shown(key)}" for key in sorted(unknown)), ""])
        dashboard_counts["FAIL"] += len(unknown)
    source_status, dashboard_status, summary = status_summary(
        extract_counts, live_counts, dashboard_counts, len(targets.keys() & target_keys),
        len(target_keys), source_failed, representative,
    )
    lines.extend(summary)

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    return source_status, dashboard_status


def status_summary(extract_counts, live_counts, dashboard_counts, supplied, eligible, source_failed, representative):
    source = (
        "FAIL" if source_failed or extract_counts["FAIL"] or live_counts["FAIL"]
        else "INCOMPLETE" if live_counts["UNVERIFIED"] else "PASS"
    )
    dashboard = (
        "FAIL" if dashboard_counts["FAIL"]
        else "INCOMPLETE" if dashboard_counts["UNVERIFIED"] else "PASS"
    )

    lines = ["## Validation status", "", f"**Source-to-MySQL reconciliation — {source}**", ""]
    for label, counts in (("Extract share total checks", extract_counts), ("Live checks", live_counts)):
        lines.append(f"- {label} " + count_summary(counts))
    lines.extend([
        "", f"**Power BI dashboard verification — {dashboard}**", "",
        f"- Dashboard comparisons {count_summary(dashboard_counts)}",
        f"- Target coverage {supplied:,} of {eligible:,} eligible check IDs. "
        "Each supplied ID is compared with the extract and MySQL.",
        "", "## Representative Power BI screenshot verification", "",
        "| Filter | Observed targets | Comparisons | Status |",
        "| --- | ---: | --- | --- |",
    ])
    for scope, counts in representative.items():
        total = sum(counts.values())
        status = "FAIL" if counts["FAIL"] else "INCOMPLETE" if counts["UNVERIFIED"] or not total else "PASS"
        lines.append(f"| {scope} | {total // 2} | {count_summary(counts)} | {status} |")
    lines.extend([
        "", "The representative summary covers supplied fields. The exhaustive coverage above includes unobserved fields.",
        "", "## Manual Power BI capture", "",
        "| Power BI filter | Report check ID prefix |",
        "| --- | --- |",
        "| All financial years and months | FULL |",
        "| FY 2025–26, all months | FY2025-26 |",
        "| March 2026 only | 2026-03 |",
        "| April 2021 only | 2021-04 |",
        "",
        "For each filter, record the volume and value leaders, fastest-growing channel and highest average payment channel. For UPI, IMPS, NETC and TOTAL, "
        "capture transaction volume in crore, transaction value in lakh crore, weighted payment in INR, "
        "volume and value shares in percent, volume and value YoY in percent, and both ranks where displayed. "
        "Use the matching check IDs in the period tables above. Those tables show extract and MySQL reference values.",
        "Capture the Power BI value as displayed, keeping percent values in percentage points "
        "(for example, 28.26% is JSON 28.26). Use null only for a displayed blank; omit an unobserved field. "
        "April 2021 has no prior-year data and should show blank YoY. "
        "FULL volume YoY uses the latest complete financial year and its preceding financial year.",
        "",
    ])
    return source, dashboard, lines


def count_summary(counts):
    return " · ".join(f"{counts[status]} {status}" for status in ("PASS", "FAIL", "UNVERIFIED"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    parser.add_argument("--dashboard-expected", type=Path, help="Read independent Dashboard 05 targets from a JSON object.")
    parser.add_argument("--period", action="append", type=parse_period, default=[], help="Add an inclusive YYYY-MM:YYYY-MM range.")
    args = parser.parse_args()
    targets = {}
    if args.dashboard_expected:
        try:
            targets = json.loads(args.dashboard_expected.read_text(encoding="utf-8-sig"), parse_float=Decimal)
            if not isinstance(targets, dict) or any(
                type(value) not in (int, Decimal, str, type(None)) for value in targets.values()
            ):
                raise ValueError
        except (OSError, ValueError):
            parser.error("Dashboard targets must be a readable JSON object with numbers, text or null values.")
    reference = index_rows(extract_rows())
    actual = None
    issue = None
    invalid_rows = False
    try:
        actual = index_rows(mysql_rows(args.prompt_password))
    except mysql.connector.Error as exc:
        reason = "rejected authentication" if exc.errno in (1045, 1698) else "connection or query failed"
        issue = f"Live reconciliation blocked. MySQL {reason} (error {exc.errno})."
    except (getpass.GetPassWarning, EOFError):
        issue = "Live reconciliation blocked. Hidden password input requires an interactive terminal."
    except ValueError:
        issue = "FAIL — MySQL channel-month coverage, metrics or connection settings failed validation."
        invalid_rows = True
    source, dashboard = write_report(reference, actual, targets, scopes(args.period), issue, invalid_rows)
    print(f"Source-to-MySQL: {source} | Power BI: {dashboard} | {REPORT.relative_to(ROOT)}")
    if "FAIL" in (source, dashboard):
        return 1
    return 2 if "INCOMPLETE" in (source, dashboard) else 0


if __name__ == "__main__":
    raise SystemExit(main())
