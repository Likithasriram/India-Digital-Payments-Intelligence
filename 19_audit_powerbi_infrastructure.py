"""Read-only Dashboard 07 infrastructure audit through March 2026."""
import argparse
import csv
import getpass
import hashlib
import os
import warnings
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

import mysql.connector

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "outputs/clean"
REPORT = ROOT / "outputs/audit/powerbi_infrastructure_data_audit.md"
CUTOFF = "2026-03"
STOCK = ("INFRASTRUCTURE_COUNT", "INFRASTRUCTURE_STOCK", "lakh", "count", "POINT_IN_TIME_STOCK")


def csv_rows(name):
    with (CLEAN / name).open(encoding="utf-8-sig", newline="") as handle:
        yield from csv.DictReader(handle)


def category(row):
    return tuple(row[key].strip() for key in ("category_code", "category_name", "part_id", "section_label"))


def category_key(parts):
    return hashlib.sha256(chr(31).join(("RBI", *parts)).encode()).hexdigest()


def rbi_source():
    candidates = defaultdict(list)
    raw = defaultdict(list)
    for row in csv_rows("rbi_payment_indicators_long.csv"):
        if row["layout"] != "STOCK4" or row["reporting_period"] > CUTOFF or row["observation_period"][:7] > CUTOFF:
            continue
        parts = category(row)
        raw[parts].append(row)
        # The reporting layer versions by source code and observation type, independently of the category label.
        business = (parts[0], parts[2], parts[3], *(row[key] for key in (
            "metric", "unit", "observation_type", "observation_period"
        )))
        candidates[business].append(row)
    trusted = []
    withheld = Counter()
    for rows in candidates.values():
        release = max(row["reporting_period"] for row in rows)
        latest = [row for row in rows if row["reporting_period"] == release]
        releases = {(row["source_file"], row["source_sheet"]) for row in latest}
        values = {Decimal(row["value"]) if row["value_status"] in ("ok", "text_ok") and row["value"].strip()
                  else None for row in latest}
        if len(releases) == len(values) == 1 and None not in values:
            trusted.append(min(latest, key=lambda row: row["observation_key"]))
        else:
            withheld["non-numeric" if values == {None} else "ambiguous latest release"] += 1
    return raw, trusted, withheld


def rbi_tuple(row):
    key = category_key(category(row))
    value = Decimal(row["value"]).quantize(Decimal("0.000000000000000001"))
    return (row["observation_key"], row["observation_period"][:7], row["observation_type"],
            key, f"RBI:{key}", *STOCK, value, value * 100000)


def npci_source():
    result = {}
    for channel in ("UPI", "IMPS"):
        rows = [r for r in csv_rows(f"npci_{channel.lower()}_monthly.csv") if r["period"][:7] <= CUTOFF]
        result[channel] = rows
    return result


def live_data(prompt_password):
    password = os.getenv("MYSQL_PASSWORD")
    if prompt_password:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
    with mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"), port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"), password=password,
        database="india_digital_payments_db", connection_timeout=10,
    ) as connection:
        connection.start_transaction(readonly=True)
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT observation_key, DATE_FORMAT(month_key, '%Y-%m'), observation_type,
                       category_key, channel_key, metric_key, measurement_class,
                       source_unit, standardized_unit, measure_basis, source_numeric_value, standardized_value
                FROM vw_dpa_rbi_monthly_fact_v1
                WHERE layout = 'STOCK4' AND month_key < '2026-04-01' AND reporting_period <= '2026-03'
            """)
            stocks = cursor.fetchall()
            cursor.execute("""
                SELECT DATE_FORMAT(month_key, '%Y-%m'), channel_key, banks_live_count,
                       banks_measurement_basis, transaction_volume_mn
                FROM vw_dpa_npci_monthly_fact_v1
                WHERE channel_key IN ('UPI', 'IMPS') AND month_key < '2026-04-01'
            """)
            banks = cursor.fetchall()
            cursor.execute("""
                SELECT DATE_FORMAT(month_key, '%Y-%m'), channel_key, standardized_value,
                       measurement_basis, source_unit, standardized_unit
                FROM vw_dpa_npci_metric_fact_v1
                WHERE channel_key IN ('UPI','IMPS') AND metric_key = 'BANKS_LIVE' AND month_key < '2026-04-01'
            """)
            bank_metrics = cursor.fetchall()
            cursor.execute("""
                SELECT category_key, source_category_code, category_name, part_id, section_label,
                       parent_code, has_children, canonical_channel_key
                FROM vw_dpa_dim_rbi_category_v1 WHERE part_id = 'III'
            """)
            categories = cursor.fetchall()
            cursor.execute("SELECT channel_key FROM vw_dpa_dim_payment_channel_v1")
            channels = cursor.fetchall()
            cursor.execute("""
                SELECT metric_key, measurement_class, standard_unit, aggregation_rule
                FROM vw_dpa_dim_metric_v1 WHERE metric_key IN ('INFRASTRUCTURE_COUNT','BANKS_LIVE')
            """)
            metrics = cursor.fetchall()
            cursor.execute("SELECT DATE_FORMAT(month_key, '%Y-%m') FROM vw_dpa_dim_month_v1 WHERE month_key < '2026-04-01'")
            months = cursor.fetchall()
    return stocks, banks, bank_metrics, categories, channels, metrics, months


def months_between(start, end):
    sy, sm = map(int, start.split("-"))
    ey, em = map(int, end.split("-"))
    return [f"{offset // 12:04}-{offset % 12 + 1:02}"
            for offset in range(sy * 12 + sm - 1, ey * 12 + em)]


def show(value):
    return format(value, ",f").rstrip("0").rstrip(".") if isinstance(value, Decimal) and value % 1 else f"{int(value):,}"


def audit(raw, trusted, withheld, npci, live, issue):
    by_category = defaultdict(list)
    for row in trusted:
        by_category[category(row)].append(row)
    lines = [
        "# Dashboard 07 infrastructure data audit", "",
        "Cutoff March 2026 for both observation months and RBI releases. Earlier pre-2021 observations in the extract are retained.",
        "The source reconstruction applies the SQL latest-unique-release and within-release consensus rules. "
        "Observation dates below are source month labels. The model month key is the first day of that month.",
        "",
        "## RBI Part III stock metrics", "",
        "Every row uses metric key `INFRASTRUCTURE_COUNT`, source metric ID `P3_INFRASTRUCTURE_COUNT_LAKH`, "
        "class `INFRASTRUCTURE_STOCK`, basis `POINT_IN_TIME_STOCK`, source unit `lakh`, standardized unit "
        "`count` (source value × 100,000). Source class is `infrastructure_count`.",
        "Coverage counts unique numeric months in the reconstructed trusted snapshot, including available as-on observations. "
        "Missing months are within each row's source-label span. Raw repeats are excess numeric rows by month before release selection. "
        "Trusted repeats are excess rows after release selection at category-month grain.", "",
        "| Code | Exact source label | Parent | First trusted | Last trusted | Covered / possible | Missing months | Raw repeats | Trusted repeats | Latest count (observation month) |",
        "| --- | --- | --- | --- | --- | ---: | --- | ---: | ---: | --- |",
    ]
    duplicate_conflicts = []
    for parts, rows in sorted(raw.items()):
        resolved = by_category[parts]
        grouped = defaultdict(list)
        for row in resolved:
            grouped[row["observation_period"][:7]].append(row)
        source_months = sorted(row["observation_period"][:7] for row in rows)
        span = months_between(source_months[0], source_months[-1])
        missing = ", ".join(month for month in span if month not in grouped)
        raw_counts = Counter(row["observation_period"][:7] for row in rows if row["value_status"] in ("ok", "text_ok"))
        repeat = sum(raw_counts.values()) - len(raw_counts)
        trusted_repeat = len(resolved) - len(grouped)
        dates = sorted(grouped)
        latest_month = dates[-1] if dates else ""
        latest = [Decimal(row["value"]) * 100000 for row in grouped[latest_month]] if latest_month else []
        display_latest = " / ".join(show(value) for value in sorted(set(latest))) + f" ({latest_month})" if latest else "—"
        for month, observations in grouped.items():
            if len({Decimal(row["value"]) for row in observations}) > 1:
                roles = ", ".join(
                    f"{row['observation_type']} {show(Decimal(row['value']) * 100000)} ({row['reporting_period']} release)"
                    for row in sorted(observations, key=lambda item: item["observation_type"])
                )
                duplicate_conflicts.append(f"{parts[1]} {month} [{roles}]")
        first, last = (dates[0], dates[-1]) if dates else ("—", "—")
        lines.append(f"| {parts[0]} | {parts[1]} | {rows[0]['parent_code'] or '—'} | {first} | {last} | "
                     f"{len(dates)} / {len(span)} | {missing or 'None'} | {repeat} | {trusted_repeat} | {display_latest} |")
    lines.extend([
        "", f"Source rows {sum(map(len, raw.values())):,}. Reconstructed trusted observations {len(trusted):,}. "
        f"Withheld business keys {dict(withheld)}.",
        "Category-months with different trusted numeric values across observation roles " +
        (", ".join(duplicate_conflicts) if duplicate_conflicts else "none") + ".",
        "", "### Exact category and channel keys", "",
        "Keys are derived from the unified dimension SQL using SHA-256 over the source system, source code, exact label, part and section. "
        "Labels that are superseded during release resolution are identified even when they have no surviving stock rows.", "",
        "| Exact source label | Category key | Channel key |",
        "| --- | --- | --- |",
    ])
    for parts in sorted(raw):
        key = category_key(parts)
        lines.append(f"| {parts[1]} | `{key}` | `RBI:{key}` |")
    lines.extend([
        "", "### Definition changes and aggregation", "",
        "- In the November 2021 workbook, the ATM-only parent and bank-owned child show November 2021 stocks "
        "of 241,921 and 212,718. Later releases replace the separate label at the same business key. "
        "The December 2021 workbook is the only release with the spaced ATM/CRM child label, "
        "and its December 2021 observation is 219,402. The coverage table shows the surviving trusted labels.",
        "- RBI workbook notes identify UPI QR as static QR only, introduced September 2020. "
        "White-label and bank-owned ATM detail began separate reporting in November 2019; the notes mark other "
        "infrastructure categories, including Micro ATMs and Bharat QR, as newly included from November 2019. "
        "The CRM footnote identifies co-operative banks, local area banks and regional rural banks as included from December 2021.",
        "- The March 2026 release describes its data as provisional. The workbook's November 2019 comparability note "
        "for card payments and PPIs concerns payment reporting and does not by itself establish a stock break within this extract.",
        "- December 2021 is the first release with the ATM and CRM combined parent and bank-owned child labels. "
        "January 2022 changes spacing in the bank-owned label, producing another key. Older comparison columns can carry the newer "
        "release label, so use original release lineage and comparable definitions when bridging series. No standalone CRM series is exposed.",
        "- Use either reported cards total or credit and debit card children. Use either reported PPI total or its wallets and cards children. "
        "Use the reported ATM/CRM total or compatible children for the same month and definition. Keep Micro ATMs separate. "
        "PPI cards are distinct from credit and debit cards. Keep Bharat QR and UPI QR as separate infrastructure series.",
        "- Use one numeric stock per category and month. Check monthly and as-on agreement, select one role when both agree, "
        "and investigate discrepancies before using the month. Never add stocks over time or substitute zero for missing observations.",
        "- For infrastructure growth use like-for-like POS, UPI QR, Bharat QR, Micro ATMs, credit and debit cards or PPIs, "
        "with explicit start and end months. Show ATM/CRM growth only across comparable definitions. "
        "Within a series use current stock ÷ comparable prior stock − 1 and return blank when the baseline is missing or zero.",
        "", "## NPCI participating banks", "",
        "Channel keys `UPI` and `IMPS`; metric key `BANKS_LIVE`. There is no RBI category key for these NPCI observations. "
        "The metric dimension class is `INFRASTRUCTURE_STOCK`, standardized unit `banks`; the fact basis is `STOCK_SNAPSHOT`. "
        "Source bank-count headers have no explicit unit in the extract.",
        "", "| Channel | Source label | First | Last | Numeric months | Missing months | Duplicate rows | Latest banks | Latest transactions per bank |",
        "| --- | --- | --- | --- | ---: | --- | ---: | ---: | ---: |",
    ])
    bank_expected, bank_metric_expected = [], []
    for channel, rows in npci.items():
        valid = [r for r in rows if r["banks_count"].strip()]
        counts = Counter(r["period"][:7] for r in valid)
        first, last = min(counts), max(counts)
        missing = sorted(set(months_between("2021-04", CUTOFF)) - counts.keys())
        latest = max(valid, key=lambda row: row["period"])
        volume = Decimal(latest["volume_mn"]) * 1000000
        banks = Decimal(latest["banks_count"])
        lines.append(f"| {channel} | {latest['banks_label']} | {first} | {last} | {len(counts)} / 60 | "
                     f"{', '.join(missing) or 'None'} | {len(rows) - len({r['period'] for r in rows})} | {banks:,.0f} | {volume / banks:,.2f} |")
        for row in rows:
            count = Decimal(row["banks_count"]) if row["banks_count"].strip() else None
            period = row["period"][:7]
            bank_expected.append((period, channel, count, "STOCK_SNAPSHOT", Decimal(row["volume_mn"])))
            bank_metric_expected.append((period, channel, count, "STOCK_SNAPSHOT", row["banks_source_unit"], "banks"))
    lines.extend([
        "", "Transactions per participating bank = same-channel, same-month NPCI transactions in units divided by that month's reported banks. "
        "For a multi-month KPI, explicitly choose either the latest month's ratio or total transactions divided by bank-months "
        "(transactions per bank-month). Bank populations overlap across channels, so a summed UPI + IMPS bank count cannot represent unique banks.",
        "", "## Source-to-MySQL verification", "",
    ])
    if live is None:
        lines.append(f"**UNVERIFIED.** {issue}")
    else:
        stocks, banks, bank_metrics, categories, channels, metrics, months = live
        checks = {"RBI stock fact": ([rbi_tuple(row) for row in trusted], stocks),
                  "NPCI monthly bank and transaction fact": (bank_expected, banks),
                  "NPCI bank metric fact": (bank_metric_expected, bank_metrics)}
        lines.extend(["| Check | Expected rows | Actual rows | Missing/different | Extra/different | Status |",
                      "| --- | ---: | ---: | ---: | ---: | --- |"])
        failures = 0
        examples = []
        for label, (expected, actual) in checks.items():
            missing, extra = Counter(expected) - Counter(actual), Counter(actual) - Counter(expected)
            failures += bool(missing or extra)
            lines.append(f"| {label} | {len(expected)} | {len(actual)} | {sum(missing.values())} | "
                         f"{sum(extra.values())} | {'FAIL' if missing or extra else 'PASS'} |")
            if missing or extra:
                examples.extend(["", f"First missing/different tuple `{next(iter(missing), None)}`. "
                              f"First extra/different tuple `{next(iter(extra), None)}`."])
        lines.extend(examples)
        expected_categories = set()
        for row in trusted:
            parts = category(row)
            expected_categories.add((category_key(parts), *parts, row["parent_code"], row["has_children"], None))
        expected_metrics = {("INFRASTRUCTURE_COUNT", "INFRASTRUCTURE_STOCK", "count", "NON_ADDITIVE_OVER_TIME"),
                            ("BANKS_LIVE", "INFRASTRUCTURE_STOCK", "banks", "NON_ADDITIVE_OVER_TIME")}
        dimensions = {
            "RBI category keys and hierarchy": expected_categories <= set(categories),
            "Payment channel keys": {(f"RBI:{row[0]}",) for row in expected_categories} | {("UPI",), ("IMPS",)} <= set(channels),
            "Stock measurement class and units": set(metrics) == expected_metrics,
            "Month dimension coverage": {(row["observation_period"][:7],) for row in trusted}
                                        | {(row[0],) for row in bank_expected} <= set(months),
        }
        lines.append("")
        for label, passed in dimensions.items():
            failures += not passed
            lines.append(f"- {label} **{'PASS' if passed else 'FAIL'}**.")
        lines.append(f"\n**Overall {'FAIL' if failures else 'PASS'}.**")
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 2 if live is None else int(bool(failures))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-password", action="store_true", help="Read MySQL password via hidden input.")
    args = parser.parse_args()
    live = None
    issue = None
    try:
        live = live_data(args.prompt_password)
    except mysql.connector.Error as exc:
        issue = f"Live read-only connection or query failed (MySQL error {exc.errno})."
    except (getpass.GetPassWarning, EOFError, ValueError):
        issue = "Live connection settings or hidden password input were unavailable."
    result = audit(*rbi_source(), npci_source(), live, issue)
    print(f"{('PASS', 'FAIL', 'UNVERIFIED')[result]} {REPORT.relative_to(ROOT)}")
    return result


if __name__ == "__main__":
    raise SystemExit(main())
