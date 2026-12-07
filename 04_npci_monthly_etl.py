"""04_npci_monthly_etl.py - monthly ETL for NPCI UPI (historical), IMPS and NETC files.

Run from the project root:  python 04_npci_monthly_etl.py
Reads source workbooks read-only. Writes:
  outputs/clean/npci_upi_monthly.csv, npci_imps_monthly.csv, npci_netc_monthly.csv
  outputs/audit/npci_monthly_dq_issues.csv   (one row per data-quality issue)
  outputs/audit/npci_monthly_dq_summary.csv  (one row per source file)
Nothing is imputed: unparseable, missing or malformed values stay blank and are logged.
"""
import csv
import re
from collections import defaultdict
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "outputs" / "clean"
AUDIT = ROOT / "outputs" / "audit"
CLEAN.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)
TODAY = date.today()

SOURCES = {  # folder -> (product, clean file, expected file count)
    "NPCI_UPI_Historical": ("UPI", "npci_upi_monthly.csv", 5),
    "NPCI_IMPS": ("IMPS", "npci_imps_monthly.csv", 5),
    "NPCI_NETC": ("NETC", "npci_netc_monthly.csv", 5),
}
EXPECTED_FIELDS = {"UPI": ["banks", "vol", "amt"], "IMPS": ["banks", "vol", "amt"],
                   "NETC": ["banks", "tag", "vol", "annual", "amt"]}
TARGET_UNIT = {"banks": "", "tag": "nos", "vol": "million", "annual": "million", "amt": "crore"}
CONV = {("million", "million"): Decimal(1), ("lakh", "million"): Decimal("0.1"),
        ("crore", "crore"): Decimal(1), ("lakh", "crore"): Decimal("0.01"),
        ("nos", "nos"): Decimal(1)}

MONTH_WORDS = {}
for _i, _n in enumerate("january february march april may june july august "
                        "september october november december".split(), 1):
    MONTH_WORDS[_n] = _i
    MONTH_WORDS[_n[:3]] = _i
MONTH_WORDS["sept"] = 9
NUM = re.compile(r"^-?[\d,]+(\.\d+)?$")
GOODGROUP = re.compile(r"^-?(\d{1,3}(,\d{2})*,\d{3}|\d{1,3}(,\d{3})*|\d+)(\.\d+)?$")

issues, summaries = [], []
clean = {p: [] for p, _, _ in SOURCES.values()}


# ---------- helpers ----------
def txt(v):
    return re.sub(r"\s+", " ", str(v)).strip() if v is not None else ""


def raw_str(v):
    return v.isoformat() if isinstance(v, (datetime, date)) else ("" if v is None else str(v))


def month_year(v):
    if isinstance(v, (datetime, date)):
        return (v.year, v.month)
    s = txt(v)
    years = set(re.findall(r"(?<!\d)(20\d\d)(?!\d)", s))
    months = {MONTH_WORDS[w] for w in re.findall(r"[a-z]+", s.lower()) if w in MONTH_WORDS}
    return (int(years.pop()), months.pop()) if len(years) == 1 and len(months) == 1 else None


def fy_start(y, m):
    return y if m >= 4 else y - 1


def fy_label(s):
    return f"{s}-{(s + 1) % 100:02d}"


def unit_of(label):
    t = label.lower()
    if "lakh" in t:
        return "lakh"
    if re.search(r"\bmn\b|million", t):
        return "million"
    if "crore" in t or re.search(r"\bcr\b", t):
        return "crore"
    if re.search(r"\bnos\b", t):
        return "nos"
    return ""


def parse_num(v):
    """-> (Decimal | None, status). status: ok | missing | non_numeric | malformed."""
    if v is None or (isinstance(v, str) and not v.strip()):
        return None, "missing"
    if isinstance(v, bool):
        return None, "non_numeric"
    if isinstance(v, (int, float)):
        return Decimal(str(v)), "ok"
    s = str(v).strip().replace("\u00a0", "")
    if not NUM.match(s):
        return None, "non_numeric"
    if "," in s and not GOODGROUP.match(s):
        return None, "malformed"  # e.g. 29,029,88.05 - never auto-corrected
    return Decimal(s.replace(",", "")), "ok"


def fmt(d):
    return "" if d is None else format(d.normalize(), "f")


def issue(sev, check, product, file="", sheet="", row="", period="", column="", original="", msg=""):
    issues.append({"severity": sev, "check": check, "product": product, "file": file, "sheet": sheet,
                   "source_row": row, "period": period, "column": column,
                   "original_value": original, "message": msg})


def classify(product, label):
    t = label.lower()
    if "bank" in t:
        return "banks"
    if product == "NETC":
        if "tag issuance" in t:
            return "tag"
        if "annual pass" in t:
            return "annual"
        if "volume" in t:
            return "vol"
    elif "volume" in t:
        return "vol"
    if "amount" in t or "value" in t:
        return "amt"
    return None


def read_sheets(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        out = []
        for ws in wb.worksheets:
            try:
                ws.reset_dimensions()
            except Exception:
                pass
            out.append((ws.title, [r[:40] for r in ws.iter_rows(values_only=True)]))
        return out
    finally:
        wb.close()


# ---------- per-sheet extraction ----------
def process(product, path, sheet, rows):
    fname = path.name
    hdr = next((i for i, r in enumerate(rows[:15])
                if next((txt(v) for v in r if txt(v)), "").lower() == "month"), None)
    if hdr is None:
        issue("ERROR", "header_not_found", product, fname, sheet, msg="No header row starting with 'Month' in first 15 rows")
        return
    month_col, cols, seen = None, {}, set()
    for j, v in enumerate(rows[hdr]):
        label = txt(v)
        if not label:
            continue
        if label.lower() == "month":
            month_col = j
            continue
        key = classify(product, label)
        if key is None or key in seen:
            issue("WARNING", "unmapped_header", product, fname, sheet, hdr + 1, column=label,
                  msg="Header not mapped (unrecognised or duplicate mapping); column not loaded")
            continue
        seen.add(key)
        basis = (re.search(r"\b(MTD|BTD)\b", label, re.I) or [None])[0]
        cols[j] = {"key": key, "label": label, "unit": unit_of(label), "basis": (basis or "").upper()}
    for key in EXPECTED_FIELDS[product]:
        if key not in seen:
            issue("ERROR" if key in ("vol", "amt") else "WARNING", "expected_column_absent", product, fname,
                  sheet, hdr + 1, column=key, msg="Expected metric column not found in header; left blank")
    for c in cols.values():
        tgt = TARGET_UNIT[c["key"]]
        c["conv"] = Decimal(1) if c["key"] == "banks" else CONV.get((c["unit"], tgt))
        if c["conv"] is None:
            issue("ERROR", "unit_unresolved", product, fname, sheet, hdr + 1, column=c["label"],
                  msg=f"Header unit '{c['unit']}' not convertible to '{tgt}'; standardized value left blank")
        if c["basis"]:
            issue("INFO", "basis_label", product, fname, sheet, hdr + 1, column=c["label"],
                  msg=f"Labelled {c['basis']}; kept as reported, not differenced or converted to a monthly flow")

    loaded, rejected, periods = [], 0, []
    for i in range(hdr + 1, len(rows)):
        r = rows[i]
        nonempty = [v for v in r if txt(v)]
        if not nonempty:
            continue
        mv = r[month_col] if month_col is not None and month_col < len(r) else None
        p = month_year(mv)
        if p is None:
            if len(nonempty) >= 2:
                rejected += 1
                issue("ERROR", "unparseable_month", product, fname, sheet, i + 1, column="Month",
                      original=raw_str(mv), msg="Row not loaded: month label not parseable")
            else:
                issue("INFO", "non_data_row", product, fname, sheet, i + 1, original=txt(nonempty[0]),
                      msg="Single-cell non-data row (note/footer) skipped")
            continue
        period = f"{p[0]}-{p[1]:02d}-01"
        s = fy_start(*p)
        rec = {"product": product, "period": period, "year": p[0], "month": p[1], "fy": fy_label(s),
               "fy_start_year": s, "fy_month_no": (p[1] - 4) % 12 + 1, "month_label_raw": raw_str(mv)}
        std = {}
        for j, c in cols.items():
            raw = r[j] if j < len(r) else None
            num, status = parse_num(raw)
            if status == "missing":
                issue("INFO" if c["key"] == "annual" else "WARNING", "missing_value", product, fname, sheet,
                      i + 1, period, c["label"], "", "Blank cell; left blank (not imputed)")
            elif status == "non_numeric":
                issue("WARNING", "non_numeric_value", product, fname, sheet, i + 1, period, c["label"],
                      raw_str(raw), "Text in numeric column; left blank")
            elif status == "malformed":
                issue("ERROR", "malformed_number", product, fname, sheet, i + 1, period, c["label"],
                      raw_str(raw), "Invalid comma grouping; left blank, not auto-corrected")
            if num is not None and num < 0:
                issue("ERROR", "negative_value", product, fname, sheet, i + 1, period, c["label"],
                      raw_str(raw), "Negative value; left blank")
                num = None
            val = num * c["conv"] if num is not None and c["conv"] is not None else None
            if val is not None and c["key"] in ("banks", "tag") and val != val.to_integral_value():
                issue("WARNING", "non_integer_count", product, fname, sheet, i + 1, period, c["label"],
                      raw_str(raw), "Count is not a whole number")
            std[c["key"]] = (val, raw_str(raw), c)
        g = lambda k: std.get(k, (None, "", None))
        if product == "NETC":
            rec.update(banks_count=fmt(g("banks")[0]), banks_label=(g("banks")[2] or {}).get("label", ""),
                       banks_raw=g("banks")[1],
                       banks_source_unit=(g("banks")[2] or {}).get("unit", ""),
                       tag_issuance_label=(g("tag")[2] or {}).get("label", ""),
                       tag_issuance_source_unit=(g("tag")[2] or {}).get("unit", ""),
                       tag_issuance_nos=fmt(g("tag")[0]), tag_issuance_basis=(g("tag")[2] or {}).get("basis", ""),
                       tag_issuance_raw=g("tag")[1],
                       netc_txn_volume_label=(g("vol")[2] or {}).get("label", ""),
                       netc_txn_volume_source_unit=(g("vol")[2] or {}).get("unit", ""),
                       netc_txn_volume_mn=fmt(g("vol")[0]), netc_txn_volume_basis=(g("vol")[2] or {}).get("basis", ""),
                       netc_txn_volume_raw=g("vol")[1],
                       annual_pass_volume_label=(g("annual")[2] or {}).get("label", ""),
                       annual_pass_source_unit=(g("annual")[2] or {}).get("unit", ""),
                       annual_pass_volume_mn=fmt(g("annual")[0]),
                       annual_pass_basis=(g("annual")[2] or {}).get("basis", ""), annual_pass_raw=g("annual")[1],
                       netc_txn_amount_label=(g("amt")[2] or {}).get("label", ""),
                       netc_txn_amount_source_unit=(g("amt")[2] or {}).get("unit", ""),
                       netc_txn_amount_cr=fmt(g("amt")[0]), netc_txn_amount_basis=(g("amt")[2] or {}).get("basis", ""),
                       netc_txn_amount_raw=g("amt")[1])
        else:
            vol = g("vol")[0]
            rec.update(banks_count=fmt(g("banks")[0]), banks_label=(g("banks")[2] or {}).get("label", ""),
                       banks_source_unit=(g("banks")[2] or {}).get("unit", ""),
                       volume_label=(g("vol")[2] or {}).get("label", ""),
                       volume_source_unit=(g("vol")[2] or {}).get("unit", ""),
                       value_label=(g("amt")[2] or {}).get("label", ""),
                       value_source_unit=(g("amt")[2] or {}).get("unit", ""),
                       volume_mn=fmt(vol), volume_lakh=fmt(vol * 10 if vol is not None else None),
                       value_cr=fmt(g("amt")[0]), banks_raw=g("banks")[1], volume_raw=g("vol")[1],
                       value_raw=g("amt")[1])
        rec.update(is_current_month_in_progress="TRUE" if (p[0], p[1]) == (TODAY.year, TODAY.month) else "FALSE",
                   dup_period="FALSE", source_file=fname, source_sheet=sheet, source_row=i + 1)
        loaded.append(rec)
        periods.append(p)

    clean[product].extend(loaded)
    fys = sorted({fy_start(*p) for p in periods})
    fy = ";".join(fy_label(s) for s in fys)
    m = re.search(r"(20\d\d)-(\d\d)(?!\d)", fname)
    if m and loaded and fy != f"{m[1]}-{m[2]}":
        issue("WARNING", "fy_mismatch", product, fname, sheet, msg=f"Filename FY {m[1]}-{m[2]} vs data FY {fy}")
    n_unique = len(set(periods))
    partial = len(fys) == 1 and n_unique < 12
    if partial:
        issue("WARNING", "partial_fy", product, fname, sheet,
              msg=f"{n_unique}/12 months present for FY {fy}; missing months are not filled")
    summaries.append({"product": product, "file": fname, "sheet": sheet, "header_row": hdr + 1,
                      "rows_loaded": len(loaded), "rows_rejected": rejected,
                      "first_period": f"{min(periods)[0]}-{min(periods)[1]:02d}" if periods else "",
                      "last_period": f"{max(periods)[0]}-{max(periods)[1]:02d}" if periods else "",
                      "n_months": n_unique, "fy": fy, "is_partial_fy": "TRUE" if partial else "FALSE",
                      "columns_mapped": ";".join(c["key"] for c in cols.values())})


# ---------- run ----------
for folder_name, (product, _, expected) in SOURCES.items():
    folder = ROOT / folder_name
    if not folder.is_dir():
        issue("ERROR", "folder_missing", product, msg=f"Folder not found: {folder}")
        continue
    files = sorted(p for p in folder.iterdir()
                   if p.is_file() and p.suffix.lower() in (".xlsx", ".xlsm") and not p.name.startswith("~$"))
    if len(files) != expected:
        issue("WARNING", "file_count", product, msg=f"Found {len(files)} Excel files, expected {expected}")
    for path in files:
        try:
            sheets = read_sheets(path)
        except Exception as exc:
            issue("ERROR", "read_error", product, path.name, msg=str(exc))
            continue
        if len(sheets) > 1:
            issue("INFO", "multiple_sheets", product, path.name, msg=f"{len(sheets)} sheets; all processed")
        for sheet, rows in sheets:
            process(product, path, sheet, rows)

# ---------- cross-file validation ----------
for product, rows in clean.items():
    rows.sort(key=lambda r: (r["period"], r["source_file"], r["source_row"]))
    by_period = defaultdict(list)
    for r in rows:
        by_period[r["period"]].append(r)
    metric_keys = [k for k in rows[0] if k.endswith(("_mn", "_cr", "_nos", "_lakh", "banks_count"))] if rows else []
    for period, grp in by_period.items():
        if len(grp) > 1:
            same = len({tuple(r[k] for k in metric_keys) for r in grp}) == 1
            for r in grp:
                r["dup_period"] = "TRUE"
            issue("WARNING" if same else "ERROR", "duplicate_period", product, period=period,
                  msg=f"{len(grp)} rows for this period ({'identical' if same else 'CONFLICTING'} values) in: "
                      + "; ".join(sorted({r['source_file'] for r in grp})) + ". All kept and flagged.")
    if by_period:
        ps = sorted(by_period)
        y, m = int(ps[0][:4]), int(ps[0][5:7])
        end = (int(ps[-1][:4]), int(ps[-1][5:7]))
        while (y, m) <= end:
            if f"{y}-{m:02d}-01" not in by_period:
                issue("WARNING", "missing_month", product, period=f"{y}-{m:02d}-01",
                      msg=f"No observation between {ps[0][:7]} and {ps[-1][:7]}; not filled")
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    for r in rows:
        if r["is_current_month_in_progress"] == "TRUE":
            issue("INFO", "current_month_in_progress", product, r["source_file"], r["source_sheet"],
                  r["source_row"], r["period"], msg="Period is the current calendar month; treat as partial")
    if product == "NETC":
        seq = [(r["period"], Decimal(r["tag_issuance_nos"])) for r in rows
               if r["tag_issuance_nos"] != "" and r["dup_period"] == "FALSE"]
        drops = sum(1 for a, b in zip(seq, seq[1:]) if b[1] < a[1])
        issue("INFO", "tag_issuance_pattern", product,
              msg=f"{drops} decrease(s) across {max(len(seq) - 1, 0)} consecutive observations. "
                  "Labelled BTD; values kept as reported and never differenced into monthly flows.")

# ---------- write ----------
for folder_name, (product, fname, _) in SOURCES.items():
    rows = clean[product]
    if rows:
        with (CLEAN / fname).open("w", newline="", encoding="utf-8-sig") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
IFIELDS = ["severity", "check", "product", "file", "sheet", "source_row", "period", "column",
           "original_value", "message"]
with (AUDIT / "npci_monthly_dq_issues.csv").open("w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=IFIELDS)
    w.writeheader()
    w.writerows(issues)
if summaries:
    with (AUDIT / "npci_monthly_dq_summary.csv").open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=list(summaries[0].keys()))
        w.writeheader()
        w.writerows(summaries)

print("NPCI MONTHLY ETL COMPLETE")
for product, rows in clean.items():
    ps = sorted({r["period"][:7] for r in rows})
    print(f"  {product}: {len(rows)} rows, {len(ps)} months"
          + (f" ({ps[0]} to {ps[-1]})" if ps else "") + f", files: {len({r['source_file'] for r in rows})}")
by = defaultdict(int)
for x in issues:
    by[(x["severity"], x["check"])] += 1
print("Issues by severity/check:")
for (sev, chk), n in sorted(by.items()):
    print(f"  {sev:7} {chk}: {n}")
print("Saved clean data to:", CLEAN)
print("Saved DQ reports to:", AUDIT)
