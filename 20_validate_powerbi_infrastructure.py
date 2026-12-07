"""Reconcile Dashboard 07 stocks and participating-bank measures read-only."""
import argparse
import json
import runpy
from getpass import GetPassWarning
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from posixpath import normpath
from xml.etree import ElementTree
from zipfile import ZipFile

import mysql.connector

ROOT = Path(__file__).resolve().parent
AUDIT = runpy.run_path(str(ROOT / "19_audit_powerbi_infrastructure.py"))
REPORT = ROOT / "outputs/audit/powerbi_infrastructure_reconciliation.md"
SCREENSHOT_VERIFICATION = REPORT.with_name("powerbi_infrastructure_screenshot_verification.md")
BASE = "2021-04"
END = "2026-03"
MATRIX = {
    "Credit Cards": ("83ff1e25a9255e2db929f298bd225ef2afea9df7d7bcfa9a3e5df6c3a99eb635", "crore", 10_000_000),
    "Debit Cards": ("1330ab638c252054899b47dc7442fce5cbe65c17ea470126bc80f6319c88b61b", "crore", 10_000_000),
    "Number of Micro ATMs @": ("384867267d60dbcfc79f12dd3b72c42d225c8ee10855d4ae4ead5d48772064d8", "lakh", 100_000),
    "Bharat QR @": ("c86c63112252c7980346e319467a16b4f8245ab4549ca9780c3c13a20f1e6bec", "lakh", 100_000),
    "Number of PPIs @": ("2c0a001b624c8afd4fa6045a0930b219b0a0029970cd528dc9324da11ff3dd16", "crore", 10_000_000),
}
STOCK_ALIASES = {"Number of ATMs and CRMs": "ATM/CRM", "Number of PoS Terminals": "POS", "UPI QR *": "UPI QR"}
REPRESENTATIVE = ("FULL", "FY2024-25", "2023-03", "2021-04")
INDICES = ("UPI QR", "POS", "Bharat QR @")
SCENARIOS = {"FULL": END, "FY2024-25": "2025-03", "2024-04": "2024-04",
             "2021-12": "2021-12", "2023-03": "2023-03", "2021-04": BASE}
QR_TRACE = {
    ("2021-11", "2021-11", "month"), ("2026-03", "2026-03", "month"),
    ("2024-03", "2024-03", "month"), ("2024-03", "2025-03", "month"),
    ("2024-04", "2024-04", "month"), ("2024-04", "2025-04", "month"),
    ("2024-08", "2024-08", "month"), ("2024-08", "2024-09", "month"),
    ("2024-08", "2025-08", "month"), ("2024-09", "2024-09", "month"),
}


def workbook_cells(path, sheet_name):
    """Read original XLSX cell values, including shared text and cached numbers."""
    spreadsheet = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    relationship = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
    with ZipFile(path) as archive:
        workbook = ElementTree.fromstring(archive.read("xl/workbook.xml"))
        sheet = next(sheet for sheet in workbook.iter(f"{spreadsheet}sheet")
                     if sheet.attrib["name"] == sheet_name)
        rels = ElementTree.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        target = next(rel.attrib["Target"] for rel in rels if rel.attrib["Id"] == sheet.attrib[f"{relationship}id"])
        member = target.lstrip("/") if target.startswith("/") else normpath(f"xl/{target}")
        shared = []
        if "xl/sharedStrings.xml" in archive.namelist():
            strings = ElementTree.fromstring(archive.read("xl/sharedStrings.xml"))
            shared = ["".join(node.text or "" for node in item.iter(f"{spreadsheet}t")) for item in strings]
        worksheet = ElementTree.fromstring(archive.read(member))
        for cell in worksheet.iter(f"{spreadsheet}c"):
            kind = cell.get("t", "n")
            value = cell.findtext(f"{spreadsheet}v")
            if kind == "inlineStr":
                value = "".join(node.text or "" for node in cell.iter(f"{spreadsheet}t"))
            elif value is None:
                continue
            elif kind == "s":
                value = shared[int(value)]
            elif kind == "n":
                value = Decimal(value)
            yield cell.attrib["r"], value


def qr_evidence(raw):
    observations = [r for key, rows in raw.items() if key[0] == "7" for r in rows
                    if (r["observation_period"], r["reporting_period"], r["observation_type"]) in QR_TRACE]
    evidence, notes = [], {}
    if len(observations) != len(QR_TRACE):
        raise ValueError("Expected each original UPI QR release-history observation exactly once.")
    for row in sorted(observations, key=lambda r: (r["observation_period"], r["reporting_period"])):
        path = ROOT / "RBI_Payment_Indicators" / row["source_file"]
        cells = list(workbook_cells(path, row["source_sheet"]))
        row_no = int(row["source_row"])
        numeric = [(cell, value) for cell, value in cells
                   if isinstance(value, Decimal) and int(cell.lstrip("ABCDEFGHIJKLMNOPQRSTUVWXYZ")) == row_no]
        if len(numeric) != 4:
            raise ValueError(f"Unexpected stock layout in {path.name}, row {row_no}.")
        cell, excel = numeric[int(row["column_position"]) - 1]
        for address, value in cells:
            if isinstance(value, str) and "static upi qr" in value.lower():
                qr_note = next((line.strip() for line in value.splitlines() if "static upi qr" in line.lower()), value)
                notes[row["reporting_period"]] = (address, " ".join(qr_note.split()))
        evidence.append((row, cell, excel, Decimal(row["value"])))
    return evidence, notes


def stock_labels(raw):
    keys = {AUDIT["category_key"](parts): parts[1] for parts in raw}
    for label, (key, _, _) in MATRIX.items():
        if [candidate for candidate, name in keys.items() if name == label] != [key]:
            raise ValueError(f"Unexpected infrastructure category key for {label}.")
    return {key: STOCK_ALIASES.get(label, label) for key, label in keys.items()}


def stock_lookup(rows, labels):
    groups = defaultdict(list)
    for _, month, _, key, _, _, _, _, _, _, _, value in rows:
        label = labels.get(key)
        if label is not None and (label != "ATM/CRM" or month >= "2021-12"):
            groups[label, month].append(value)
    return {key: values[0] if len(set(values)) == 1 else None for key, values in groups.items()}


def month_yoy(stocks, label, month):
    prior = f"{int(month[:4]) - 1:04}{month[4:]}"
    if label == "ATM/CRM" and prior < "2021-12":
        return None
    current, baseline = stocks.get((label, month)), stocks.get((label, prior))
    return 100 * (current / baseline - 1) if current is not None and baseline else None


def calculate(stocks, banks):
    result = {}
    for (month, channel), (count, volume) in sorted(banks.items()):
        result["Monthly", month, f"{channel} participating banks"] = (count, 0)
        result["Monthly", month, f"{channel} transactions per bank"] = (
            volume * 1000000 / count if count is not None and count else None, 2
        )
    for month in AUDIT["months_between"](BASE, END):
        for label in INDICES:
            baseline, value = stocks.get((label, BASE)), stocks.get((label, month))
            result["Monthly", month, f"{label} index (April 2021 = 100)"] = (
                100 * value / baseline if value is not None and baseline else None, 2
            )
    for scenario, month in SCENARIOS.items():
        for label in ("UPI", "IMPS"):
            result["KPI", scenario, f"{label} participating banks"] = (banks.get((month, label), (None, None))[0], 0)
        for label in ("ATM/CRM", "POS", "UPI QR"):
            result["KPI", scenario, label] = (stocks.get((label, month)), 0)
        for label, (_, unit, divisor) in MATRIX.items():
            value = stocks.get((label, month))
            result["Matrix", scenario, f"{label} count ({unit})"] = (
                value / divisor if value is not None else None, 2
            )
            result["Matrix", scenario, f"{label} YoY (%)"] = (month_yoy(stocks, label, month), 2)
        result["Stock guard", scenario, "ATM/CRM YoY (%)"] = (month_yoy(stocks, "ATM/CRM", month), 2)
        for channel in ("UPI", "IMPS"):
            ratio, _ = result.get(("Monthly", month, f"{channel} transactions per bank"), (None, 2))
            result["Filter", scenario, f"{channel} transactions per bank (lakh)"] = (
                ratio / 100_000 if ratio is not None else None, 2
            )
        for label in INDICES:
            metric = f"{label} index (April 2021 = 100)"
            result["Filter", scenario, metric] = result["Monthly", month, metric]
        for label in ("Number of PPIs @", "Wallets @", "Cards @"):
            result["Stock guard", scenario, label] = (stocks.get((label, month)), 0)
    return result


def rounding(value, places):
    if value is None:
        return None
    value = Decimal(value)
    # Source Excel doubles can carry harmless artifacts below one millionth of a count.
    if places == 0 and abs(value - value.to_integral_value()) > Decimal("0.000001"):
        return value
    return value.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)


def show(value):
    return "BLANK" if value is None else format(value, ",f")


def audit_report(source, live, raw_checks, evidence, notes, issue, targets):
    lines = [
        "# Dashboard 07 — Banking & Infrastructure reconciliation", "",
        "Observation and release cutoff March 2026. Stock cards and matrix use the end month "
        "of each selection. FULL ends March 2026; FY2024-25 ends March 2025.",
        "The five KPI mappings are UPI banks, IMPS banks, ATM/CRM, POS and UPI QR. "
        "The matrix uses the five exact RBI category keys listed below.",
        "Matrix counts display in crore for credit cards, debit cards and PPIs, and lakh for Micro ATMs and Bharat QR. "
        "YoY stays blank if either stock is missing or conflicted, or the prior-year stock is zero.",
        "Stock counts use lakh × 100,000. Stocks are never summed across months or across overlapping parent and child categories. "
        "Matching duplicate observation roles collapse to one value. Conflicting roles return blank, "
        "including the March 2023 PPI total and both children. Missing values remain blank.",
        "ATM/CRM growth excludes pre-December 2021 baseline observations. Stock YoY uses the same month "
        "a year earlier. Monthly indices have a fixed April 2021 denominator. Transactions per bank "
        "uses same-channel, same-month volume in units divided by that month's bank count.",
        "Shown percentages, indices and ratios use two decimal places. Stock display allows a one-millionth-count "
        "Excel precision artifact. Raw reconciliation retains the fact's source precision.", "",
        "## Original RBI workbook evidence — UPI QR", "",
        "| Observation month | Release | Workbook / sheet / cell | Excel (lakh) | Extract (lakh) | Status |",
        "| --- | --- | --- | ---: | ---: | --- |",
    ]
    excel_ok = True
    for row, cell, excel, extract in evidence:
        matched = abs(excel - extract) <= Decimal("0.000000001")
        excel_ok = excel_ok and matched
        lines.append(f"| {row['observation_period']} | {row['reporting_period']} | "
                     f"{row['source_file']} / {row['source_sheet']} / {cell} | {excel} | {extract} | "
                     f"{'PASS' if matched else 'FAIL'} |")
    lines.extend([
        "", "The August 2024 workbook originally reported 3,412.10254 lakh for August. The September 2024 "
        "release revised that same observation up by 2,500 lakh. Later releases also revised April 2024 "
        "up from 3,195.01113 to 5,597.20407 lakh. The latest-release series therefore places a large break "
        "between March and April 2024 even though the contemporaneous April release showed a decline.",
        "The workbook evidence supports a revision or reporting discontinuity. The available footnotes "
        "do not establish a new UPI QR definition or explain the cause of the revision.", "",
    ])
    for release, (cell, note) in sorted(notes.items()):
        lines.append(f"- {release} workbook footnote, {cell} — {note}")
    lines.extend(["", "## Source-to-MySQL reconciliation", ""])
    if issue:
        lines.extend([issue, ""])
    for label, status, detail in raw_checks:
        lines.append(f"- {label} **{status}**. {detail}")
    lines.extend(["", "## Calculated Dashboard 07 expectations", "",
                  "| Group | Filter or month | Metric | Extract expected | MySQL actual | Difference | Status |",
                  "| --- | --- | --- | ---: | ---: | ---: | --- |"])
    counts, observed = Counter(), Counter()
    for (group, scope, metric), (expected, places) in source.items():
        available = live is not None and (group, scope, metric) in live
        target = rounding(expected, places)
        actual = rounding(live[group, scope, metric][0], places) if available else None
        status = ("PASS" if target == actual else "FAIL") if available else "UNVERIFIED"
        counts[status] += 1
        difference = actual - target if actual is not None and target is not None else None
        lines.append(f"| {group} | {scope} | {metric} | {show(target)} | "
                     f"{show(actual) if available else '—'} | {show(difference) if difference is not None else '—'} | {status} |")
    lines.extend(["", "## Matrix category keys", "", "| Category | Category key | Count unit |",
                  "| --- | --- | --- |"])
    for label, (key, unit, _) in MATRIX.items():
        lines.append(f"| {label} | `{key}` | {unit} |")

    lines.extend([
        "", "## Representative Power BI verification values", "",
        "These are extract-based expectations. Supply independently observed values to verify the visuals.",
        "", "| Metric | FULL (Mar 2026) | FY2024-25 (Mar 2025) | March 2023 | April 2021 |",
        "| --- | ---: | ---: | ---: | ---: |",
    ])
    for group, scope, metric in source:
        if scope != "FULL" or group not in ("KPI", "Matrix", "Filter"):
            continue
        values = [show(rounding(*source[group, selection, metric])) for selection in REPRESENTATIVE]
        lines.append("| " + " | ".join((f"{group} / {metric}", *values)) + " |")

    if SCREENSHOT_VERIFICATION.is_file():
        lines.extend(["", SCREENSHOT_VERIFICATION.read_text(encoding="utf-8").rstrip()])
    lines.extend(["", "## Automated Power BI target comparison", ""])
    if not targets:
        lines.append("**UNVERIFIED.** No numeric Power BI targets were supplied to the validator.")
    else:
        lines.extend(["| Check ID | Observed | Extract | MySQL | Extract status | Live status |",
                      "| --- | ---: | ---: | ---: | --- | --- |"])
    for key, target in targets.items():
        group, scope, metric = key.split("|")
        value, places = source[group, scope, metric]
        target = rounding(target, places)
        expected = rounding(value, places)
        actual = rounding(live[group, scope, metric][0], places) if live is not None and (group, scope, metric) in live else None
        statuses = ("PASS" if target == expected else "FAIL",
                    ("PASS" if target == actual else "FAIL") if live is not None else "UNVERIFIED")
        observed.update(statuses)
        lines.append(f"| {group} / {scope} / {metric} | {show(target)} | {show(expected)} | "
                     f"{show(actual) if live is not None else '—'} | {' | '.join(statuses)} |")
    source_status = ("FAIL" if not excel_ok or counts["FAIL"] or any(s == "FAIL" for _, s, _ in raw_checks)
                     else "UNVERIFIED" if live is None else "PASS")
    dashboard = "FAIL" if observed["FAIL"] else "UNVERIFIED" if not targets or observed["UNVERIFIED"] else "PASS"
    lines.extend(["", "## Summary", "",
                  f"- Source-to-MySQL **{source_status}**. Calculated checks {dict(counts)}.",
                  f"- Automated Power BI target comparison **{dashboard}**. {len(targets)} supplied targets. {dict(observed)}."])
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return source_status, dashboard


def compare_rows(label, expected, actual):
    if actual is None:
        return label, "UNVERIFIED", f"{len(expected)} expected source rows"
    expected, actual = Counter(expected), Counter(actual)
    missing, extra = sum((expected - actual).values()), sum((actual - expected).values())
    return label, "FAIL" if missing or extra else "PASS", f"{missing} missing/different; {extra} extra/different"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-password", action="store_true", help="Read MySQL password via hidden input.")
    parser.add_argument("--observed", type=Path, help="Optional Power BI JSON keyed by group|scope|metric.")
    args = parser.parse_args()
    raw, trusted, withheld = AUDIT["rbi_source"]()
    evidence, notes = qr_evidence(raw)
    stock_rows = [AUDIT["rbi_tuple"](r) for r in trusted]
    labels = stock_labels(raw)
    bank_rows = [(row["period"][:7], channel, Decimal(row["banks_count"]) if row["banks_count"].strip() else None,
                  "STOCK_SNAPSHOT", Decimal(row["volume_mn"]))
                 for channel, rows in AUDIT["npci_source"]().items() for row in rows]
    source = calculate(stock_lookup(stock_rows, labels),
                       {(month, channel): (count, volume) for month, channel, count, _, volume in bank_rows})
    targets = {}
    if args.observed:
        try:
            targets = json.loads(args.observed.read_text(encoding="utf-8-sig"), parse_float=Decimal)
            keys = {"|".join(key) for key in source}
            if not isinstance(targets, dict) or not targets.keys() <= keys or any(
                type(value) not in (int, Decimal, type(None)) for value in targets.values()
            ):
                raise ValueError
        except (OSError, ValueError):
            parser.error("Observed targets must be numeric values or null with valid group|scope|metric keys.")
    live = None
    issue = None
    stocks, banks = None, None
    try:
        stocks, banks, *_ = AUDIT["live_data"](args.prompt_password)
        live = calculate(stock_lookup(stocks, labels),
                         {(month, channel): (count, volume) for month, channel, count, _, volume in banks})
    except mysql.connector.Error as exc:
        issue = f"Read-only MySQL connection or query unavailable (error {exc.errno})."
    except (EOFError, ValueError):
        issue = "MySQL settings or hidden input unavailable."
    except GetPassWarning:
        issue = "Hidden password input requires an interactive terminal."
    checks = [compare_rows("RBI trusted stock rows and unit conversions", stock_rows, stocks),
              compare_rows("NPCI participating banks, stock basis and monthly volume", bank_rows, banks),
              ("RBI release exclusions", "PASS", f"{dict(withheld)} withheld source keys")]
    source_status, dashboard = audit_report(source, live, checks, evidence, notes, issue, targets)
    print(f"Source-to-MySQL: {source_status} | Automated Power BI targets: {dashboard} | {REPORT.relative_to(ROOT)}")
    return 1 if "FAIL" in (source_status, dashboard) else 2 if "UNVERIFIED" in (source_status, dashboard) else 0


if __name__ == "__main__":
    raise SystemExit(main())
