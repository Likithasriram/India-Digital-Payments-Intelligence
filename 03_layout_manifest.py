"""03_layout_manifest.py - read-only layout manifest for RBI / NPCI Excel sources.

Run from the project root:  python 03_layout_manifest.py
Writes: outputs/audit/file_manifest.csv and outputs/audit/manifest_warnings.csv
Source files are opened read-only and never modified. Uncertain metadata is left
blank and logged in the warnings file.
"""
import calendar
import csv
import re
from collections import Counter
from datetime import date, datetime
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs" / "audit"
OUT.mkdir(parents=True, exist_ok=True)

EXPECTED = {
    "RBI_Payment_Indicators": 56,
    "NPCI_UPI_Historical": 5,
    "NPCI_UPI_Operations_2026": 7,
    "NPCI_IMPS": 5,
    "NPCI_NETC": 5,
}
TODAY = date.today()
MONTH_WORDS = {}
for _i, _n in enumerate("january february march april may june july august "
                        "september october november december".split(), 1):
    MONTH_WORDS[_n] = _i
    MONTH_WORDS[_n[:3]] = _i
MONTH_WORDS["sept"] = 9

FYRE = re.compile(r"^FY\s*(\d{4}-\d{2})$", re.I)
NUMTXT = re.compile(r"^-?[\d,]+(\.\d+)?%?$")
TOTALRE = re.compile(r"^(grand\s+)?total$", re.I)
GOODGROUP = re.compile(r"^-?(\d{1,3}(,\d{2})*,\d{3}|\d{1,3}(,\d{3})*|\d+)(\.\d+)?%?$")
SERIES = {"NPCI_PRODUCT_MONTHLY", "NPCI_NETC_MONTHLY", "NPCI_UPI_MONTHLY_AVG"}

FAMILIES = [  # (family, grain, header test on lower-cased joined header text)
    ("NPCI_NETC_MONTHLY", "monthly", lambda h: "tag issuance" in h and "netc volume" in h),
    ("NPCI_UPI_MONTHLY_AVG", "monthly", lambda h: "avg. daily volume" in h),
    ("NPCI_PRODUCT_MONTHLY", "monthly",
     lambda h: h.startswith("month") and "banks" in h and "volume" in h and "value" in h),
    ("NPCI_UPI_DAILY", "daily", lambda h: h.startswith("day") and "volume" in h and "value" in h),
    ("NPCI_BANK_MANDATE", "bank_month", lambda h: "remitter bank" in h and "approved" in h),
    ("NPCI_UPI_DOWNTIME", "bank_month", lambda h: "incident count" in h and "downtime" in h),
    ("NPCI_UPI_UPTIME", "monthly", lambda h: h.startswith("month") and "uptime" in h),
]

FIELDS = ["folder", "file", "sheet", "family", "product", "grain", "header_row",
          "header_last_row", "label_row", "data_first_row", "data_last_row", "n_data_rows",
          "n_section_rows", "n_footer_rows", "hier_rows", "period_start", "period_end",
          "n_periods", "period_source", "fy", "comparative_fy", "fy_relation",
          "volume_unit", "value_unit", "unit_tokens", "text_number_cells", "is_partial",
          "partial_reason", "is_revised", "flags", "n_warnings"]

manifest, warnings, coverage = [], [], {}


# ---------- helpers ----------
def txt(v):
    return re.sub(r"\s+", " ", str(v)).strip() if v is not None else ""


def month_year(v):
    """(year, month) only when exactly one month word and one year are present."""
    if isinstance(v, (datetime, date)):
        return (v.year, v.month)
    s = txt(v)
    years = set(re.findall(r"(?<!\d)(20\d\d)(?!\d)", s))
    months = {MONTH_WORDS[w] for w in re.findall(r"[a-z]+", s.lower()) if w in MONTH_WORDS}
    return (int(years.pop()), months.pop()) if len(years) == 1 and len(months) == 1 else None


def as_date(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    for f in ("%B %d, %Y", "%b %d, %Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(txt(v), f).date()
        except ValueError:
            pass
    return None


def fy_of(y, m):
    s = y if m >= 4 else y - 1
    return f"{s}-{(s + 1) % 100:02d}"


def ym(p):
    return f"{p[0]}-{p[1]:02d}"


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


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def text_numbers(cells):
    """Count numeric-looking text cells and those with invalid Indian/Western comma grouping."""
    t = [c.strip() for c in cells if isinstance(c, str) and NUMTXT.match(c.strip())]
    return len(t), [c for c in t if "," in c and not GOODGROUP.match(c)]


def check_text_numbers(rec, cells):
    rec["text_number_cells"], bad = text_numbers(cells)
    if bad:
        rec["flags"].append("malformed_number_text")
        warn(rec, "WARNING", "malformed_number_text",
             f"{len(bad)} value(s) with unusual comma grouping, e.g. {bad[:3]} - do not auto-correct")


def warn(rec, sev, code, msg):
    warnings.append({"severity": sev, "folder": rec["folder"], "file": rec["file"],
                     "sheet": rec["sheet"], "code": code, "message": msg})
    rec["n_warnings"] += 1


def set_partial(rec, reasons):
    rec["is_partial"] = "TRUE" if reasons else "FALSE"
    rec["partial_reason"] = "; ".join(reasons)


def load_sheets(path):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        out = []
        for ws in wb.worksheets:
            try:
                ws.reset_dimensions()  # do not trust the stored dimension tag
            except Exception:
                pass
            rows = [r[:40] for r in ws.iter_rows(values_only=True)]
            while rows and not any(txt(v) for v in rows[-1]):
                rows.pop()
            out.append((ws.title, rows))
        return out
    finally:
        wb.close()


# ---------- NPCI ----------
def analyze_npci(rec, rows):
    fl = rec["file"].lower()
    hdr = None
    for i, r in enumerate(rows[:15]):
        h = " ".join(txt(v) for v in r if txt(v)).lower()
        for fam, grain, test in FAMILIES:
            if h and test(h):
                hdr, rec["family"], rec["grain"] = i, fam, grain
                break
        if hdr is not None:
            break
    if hdr is None:
        rec["family"] = "UNKNOWN"
        warn(rec, "ERROR", "unknown_layout", "No known NPCI header in first 15 rows")
        return
    if rec["family"] == "NPCI_BANK_MANDATE":
        kind = [k for k in ("creation", "execution") if k in fl]
        if len(kind) == 1:
            rec["family"] += "_" + kind[0].upper()
        else:
            warn(rec, "WARNING", "mandate_type", "Cannot tell creation vs execution from filename")
    toks = {p for p in ("upi", "imps", "netc") if re.search(rf"(?<![a-z]){p}(?![a-z])", fl)}
    if len(toks) == 1:
        rec["product"] = toks.pop().upper()
    else:
        warn(rec, "WARNING", "product_unclear", f"Product not identifiable from filename: {sorted(toks)}")

    raw = [v for v in rows[hdr] if txt(v)]
    hc = [txt(v) for v in raw]
    if any(isinstance(v, str) and re.search(r"[\t\n]", v) for v in raw):
        rec["flags"].append("header_whitespace_noise")
    rec["unit_tokens"] = ";".join(sorted({unit_of(c) for c in hc} - {""}))
    for kind, keys, col in (("volume", ("volume",), "volume_unit"),
                            ("value", ("value", "amount"), "value_unit")):
        cells = [c for c in hc if any(k in c.lower() for k in keys)]
        units = {unit_of(c) for c in cells}
        if len(units) == 1 and "" not in units:
            rec[col] = units.pop()
        elif cells:
            warn(rec, "WARNING", "unit_unclear", f"{kind} unit not stated or ambiguous in header: {cells}")

    data = [i for i in range(hdr + 1, len(rows)) if sum(1 for v in rows[i] if txt(v)) >= 2]
    if not data:
        warn(rec, "ERROR", "no_data_rows", "No data rows found below header")
        return
    f, last = data[0], data[-1]
    rec.update(header_row=hdr + 1, header_last_row=hdr + 1, data_first_row=f + 1,
               data_last_row=last + 1, n_data_rows=len(data))
    if (last - f + 1) != len(data):
        warn(rec, "WARNING", "gap_rows", "Blank/sparse rows inside the data block")
    foot = [i for i in range(last + 1, len(rows)) if any(txt(v) for v in rows[i])]
    rec["n_footer_rows"] = len(foot)
    if foot:
        warn(rec, "INFO", "footer_rows", f"{len(foot)} non-data row(s) after the data block")
    check_text_numbers(rec, [v for i in data for v in rows[i]])
    if any(TOTALRE.match(txt(v)) for i in data for v in rows[i]):
        rec["flags"].append("total_row")
        warn(rec, "WARNING", "total_row", "Row labelled Total inside data - exclude to avoid double counting")

    labels = [rows[i][0] if rows[i] else None for i in data]
    fmt, periods = ym, []
    if rec["grain"] == "monthly":
        ps = [month_year(x) for x in labels]
        periods = sorted({p for p in ps if p})
        if len(periods) != len([p for p in ps if p]):
            warn(rec, "WARNING", "duplicate_periods", "Same month appears more than once in file")
        if None in ps:
            warn(rec, "WARNING", "bad_period_labels", f"{ps.count(None)} month label(s) not parseable")
        rec["period_source"] = "sheet"
    elif rec["grain"] == "daily":
        ds = [as_date(x) for x in labels]
        periods = sorted({d for d in ds if d})
        fmt = lambda d: d.isoformat()
        if None in ds:
            warn(rec, "WARNING", "bad_period_labels", f"{ds.count(None)} day label(s) not parseable")
        rec["period_source"] = "sheet"
        if periods and (periods[-1] - periods[0]).days + 1 != len(periods):
            warn(rec, "WARNING", "missing_days", "Gaps between first and last day")
    else:  # bank_month: month comes from filename only
        p = month_year(rec["file"])
        periods = [p] if p else []
        rec["period_source"] = "filename" if p else ""
    if not periods:
        warn(rec, "ERROR", "no_period", "Reporting period could not be determined")
        return

    rec.update(period_start=fmt(periods[0]), period_end=fmt(periods[-1]), n_periods=len(periods))
    mset = sorted({(p.year, p.month) if rec["grain"] == "daily" else p for p in periods})
    fys = sorted({fy_of(*m) for m in mset})
    rec["fy"] = ";".join(fys)
    m = re.search(r"(20\d\d)-(\d\d)(?!\d)", rec["file"])
    if m and rec["fy"] != f"{m[1]}-{m[2]}":
        warn(rec, "WARNING", "fy_mismatch", f"Filename FY {m[1]}-{m[2]} vs data FY {rec['fy']}")

    reasons = []
    if rec["family"] in SERIES and len(fys) == 1 and len(mset) < 12:
        reasons.append(f"{len(mset)}/12 months of FY {fys[0]}")
    if rec["grain"] == "daily":
        dim = calendar.monthrange(periods[-1].year, periods[-1].month)[1]
        if len(mset) == 1 and periods[-1].day < dim:
            reasons.append(f"data to day {periods[-1].day} of {dim}")
    if mset[-1] == (TODAY.year, TODAY.month):
        reasons.append("current month in progress")
    set_partial(rec, reasons)
    if rec["grain"] == "monthly":
        coverage.setdefault((rec["family"], rec["product"]), []).append((rec["folder"], rec["file"], mset))


# ---------- RBI ----------
def analyze_rbi(rec, rows):
    sheet, fname = rec["sheet"], rec["file"]
    fy_i = next((i for i, r in enumerate(rows[:15])
                 if sum(bool(FYRE.match(txt(v))) for v in r) >= 2), None)
    if fy_i is None:
        rec["family"] = "UNKNOWN"
        warn(rec, "ERROR", "unknown_layout", "No FY header row (2+ 'FY yyyy-yy' cells) in first 15 rows")
        return
    rec["family"] = f"RBI_PSI_FYROW{fy_i + 1}"
    rec["grain"] = "monthly_report"
    rec["product"] = "RBI_PSI"
    rec["header_row"] = fy_i + 1
    fy_cols = [j for j, v in enumerate(rows[fy_i]) if FYRE.match(txt(v))]
    if len(fy_cols) != 2:
        rec["family"] += "_UNCERTAIN"
        warn(rec, "ERROR", "fy_block_count", f"Expected 2 FY columns (volume, value), found {len(fy_cols)}")
        return
    num_i = next((k for k in range(fy_i + 1, min(fy_i + 6, len(rows)))
                  if sum(txt(v) in {"1", "2", "3", "4", "1.0", "2.0", "3.0", "4.0"} for v in rows[k]) >= 6), None)
    hk_end = num_i if num_i is not None else min(fy_i + 2, len(rows) - 1)
    if num_i is None:
        warn(rec, "WARNING", "no_col_number_row", "Column-number row (1,2,3,4) not found; header end uncertain")
    else:
        rec["header_last_row"] = num_i + 1
    last_c = max((j for k in range(fy_i, hk_end + 1) for j, v in enumerate(rows[k]) if txt(v)),
                 default=fy_cols[1])
    n_vol, n_val = fy_cols[1] - fy_cols[0], last_c - fy_cols[1] + 1
    if (n_vol, n_val) != (4, 4):
        warn(rec, "WARNING", "block_width", f"Volume/value blocks are {n_vol}/{n_val} columns, expected 4/4")

    lab = {"volume": [], "value": []}
    for k in range(0, hk_end + 1):
        for j, v in enumerate(rows[k]):
            t = txt(v).lower()
            for kind in lab:
                if re.search(rf"\b{kind}\b", t):
                    lab[kind].append((k, j, unit_of(t)))
    vh = [x for x in lab["volume"] if fy_cols[0] <= x[1] < fy_cols[1]]
    wh = [x for x in lab["value"] if fy_cols[1] <= x[1] <= last_c]
    if len(vh) == 1 and len(wh) == 1:
        rec["label_row"] = vh[0][0] + 1
        rec["volume_unit"], rec["value_unit"] = vh[0][2], wh[0][2]
        rec["unit_tokens"] = ";".join(sorted({vh[0][2], wh[0][2]} - {""}))
        if not (rec["volume_unit"] and rec["value_unit"]):
            warn(rec, "WARNING", "unit_unclear", "Volume/value label found but unit not stated")
    else:
        warn(rec, "WARNING", "labels_unconfirmed",
             "Volume/value block labels not found over the expected columns; units left blank")

    start = (num_i if num_i is not None else fy_i) + 1
    c0 = fy_cols[0]
    label = lambda r: " ".join(txt(v) for v in r[:c0] if txt(v))
    nums = lambda r: sum(is_num(v) for v in r[c0:])
    data = [i for i in range(start, len(rows)) if label(rows[i]) and nums(rows[i]) >= 1]
    if not data:
        warn(rec, "ERROR", "no_data_rows", "No labelled numeric rows found below header")
        return
    f, last = data[0], data[-1]
    rec.update(data_first_row=f + 1, data_last_row=last + 1, n_data_rows=len(data))
    rec["n_section_rows"] = sum(1 for i in range(start, last + 1) if label(rows[i]) and not nums(rows[i]))
    foot = [i for i in range(last + 1, len(rows)) if any(txt(v) for v in rows[i])]
    rec["n_footer_rows"] = len(foot)
    rec["hier_rows"] = sum(1 for i in data if re.match(r"^\d+\.\d+", label(rows[i])))
    check_text_numbers(rec, [v for i in data for v in rows[i][c0:]])
    if rec["hier_rows"]:
        rec["flags"].append("hierarchical_rows")
    if any(TOTALRE.match(label(rows[i])) for i in data):
        rec["flags"].append("total_row")
        warn(rec, "WARNING", "total_row", "Row labelled Total inside data")
    if rec["text_number_cells"]:
        warn(rec, "WARNING", "numbers_as_text", f"{rec['text_number_cells']} numeric-looking text cell(s)")

    # period: header (last volume column) cross-checked with sheet name
    head = " ".join(txt(rows[k][fy_cols[1] - 1]) for k in range(fy_i, hk_end + 1)
                    if len(rows[k]) > fy_cols[1] - 1)
    p_head, p_sheet = month_year(head), month_year(sheet)
    period = None
    if p_head and p_sheet and p_head != p_sheet:
        warn(rec, "ERROR", "period_mismatch",
             f"Header says {ym(p_head)}, sheet name says {ym(p_sheet)}; period left blank")
    elif p_head or p_sheet:
        period = p_head or p_sheet
        rec["period_source"] = "header+sheet" if p_head and p_sheet else ("header" if p_head else "sheet")
        if not (p_head and p_sheet):
            warn(rec, "INFO", "period_single_source", f"Period taken from {rec['period_source']} only")
    else:
        warn(rec, "ERROR", "no_period", "Reporting period not found in header or sheet name")
    if period:
        rec.update(period_start=ym(period), period_end=ym(period), n_periods=1, fy=fy_of(*period))
        set_partial(rec, ["current month in progress"] if period == (TODAY.year, TODAY.month) else [])
        coverage.setdefault(("RBI_PSI", "RBI_PSI"), []).append((rec["folder"], fname, [period]))
        cmp_fy = FYRE.match(txt(rows[fy_i][fy_cols[0]])).group(1)
        rec["comparative_fy"] = cmp_fy
        s = int(rec["fy"][:4])
        prior = f"{s - 1}-{s % 100:02d}"
        rec["fy_relation"] = "same" if cmp_fy == rec["fy"] else "prior" if cmp_fy == prior else "other"
        if rec["fy_relation"] == "other":
            warn(rec, "WARNING", "fy_relation", f"Comparative FY {cmp_fy} vs reporting FY {rec['fy']}")
    if FYRE.match(txt(rows[fy_i][fy_cols[1]])).group(1) != rec["comparative_fy"] and period:
        warn(rec, "WARNING", "fy_blocks_differ", "Volume and value blocks show different FY labels")

    head = " ".join([sheet, fname] + [txt(v) for r in rows[:start] for v in r]).lower()
    foot_txt = " ".join(txt(v) for i in foot for v in rows[i]).lower()
    rec["is_revised"] = "TRUE" if "revised" in head else "FALSE"
    if rec["is_revised"] == "TRUE":
        rec["flags"].append("revised")
        warn(rec, "INFO", "revised_file", "Marked revised in sheet/file/header - need precedence rule vs original release")
    for kw in ("revised", "provisional", "partial"):
        if kw in foot_txt or (kw != "revised" and kw in head):
            rec["flags"].append(f"text_{kw}")
            warn(rec, "INFO", f"keyword_{kw}", f"'{kw}' appears in header/footer text - review")


# ---------- main ----------
for folder_name in EXPECTED:
    folder = ROOT / folder_name
    base = {"folder": folder_name, "file": "", "sheet": "", "n_warnings": 0}
    if not folder.is_dir():
        warn(base, "ERROR", "folder_missing", f"Folder not found: {folder}")
        continue
    files = sorted(p for p in folder.iterdir()
                   if p.is_file() and p.suffix.lower() in (".xlsx", ".xlsm") and not p.name.startswith("~$"))
    for p in folder.iterdir():
        if p.is_file() and p.suffix.lower() not in (".xlsx", ".xlsm", ".pdf") and not p.name.startswith("~$"):
            warn({**base, "file": p.name}, "INFO", "skipped_extension", f"Not scanned: {p.suffix}")
    if len(files) != EXPECTED[folder_name]:
        warn(base, "WARNING", "file_count", f"Found {len(files)} Excel files, expected {EXPECTED[folder_name]}")
    for p in files:
        try:
            sheets = load_sheets(p)
        except Exception as exc:
            rec = {k: "" for k in FIELDS}
            rec.update(folder=folder_name, file=p.name, family="UNREADABLE", n_warnings=0, flags=[])
            warn(rec, "ERROR", "read_error", str(exc))
            manifest.append(rec)
            continue
        for sheet, rows in sheets:
            rec = {k: "" for k in FIELDS}
            rec.update(folder=folder_name, file=p.name, sheet=sheet, n_warnings=0, flags=[])
            if len(sheets) > 1:
                warn(rec, "INFO", "multiple_sheets", f"Workbook has {len(sheets)} sheets")
            if not rows:
                rec["family"] = "EMPTY"
                warn(rec, "ERROR", "empty_sheet", "No readable rows")
            elif folder_name.startswith("RBI"):
                analyze_rbi(rec, rows)
            else:
                analyze_npci(rec, rows)
            manifest.append(rec)

# ---------- coverage: duplicates and gaps (never filled) ----------
cov_summary = {}
for (fam, prod), items in coverage.items():
    seen = {}
    for folder_name, fname, periods in items:
        for p in periods:
            seen.setdefault(p, []).append(fname)
    pseudo = {"folder": items[0][0], "file": "(coverage)", "sheet": "", "n_warnings": 0}
    for p, fl in sorted(seen.items()):
        if len(fl) > 1:
            warn(pseudo, "WARNING", "duplicate_period", f"{fam}/{prod} {ym(p)} in {len(fl)} files: {'; '.join(fl)}")
    lo, hi = min(seen), max(seen)
    missing, (y, m) = [], lo
    while (y, m) <= hi:
        if (y, m) not in seen:
            missing.append((y, m))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    for p in missing:
        warn(pseudo, "WARNING", "missing_month", f"{fam}/{prod}: no file/row for {ym(p)} (range {ym(lo)} to {ym(hi)})")
    cov_summary[(fam, prod)] = (lo, hi, len(seen), missing)

# ---------- write outputs ----------
for rec in manifest:
    rec["flags"] = ";".join(rec["flags"])
with (OUT / "file_manifest.csv").open("w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(manifest)
WFIELDS = ["severity", "folder", "file", "sheet", "code", "message"]
with (OUT / "manifest_warnings.csv").open("w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=WFIELDS)
    w.writeheader()
    w.writerows(warnings)

# ---------- console summary ----------
print("LAYOUT MANIFEST COMPLETE")
for fo, n in EXPECTED.items():
    print(f"  {fo}: {sum(1 for r in manifest if r['folder'] == fo)} sheets (expected {n} files)")
print("Manifest rows:", len(manifest), "| distinct files:", len({(r['folder'], r['file']) for r in manifest}))
print("Families:", dict(Counter(r["family"] for r in manifest)))
print("Partial:", sum(r["is_partial"] == "TRUE" for r in manifest),
      "| Revised:", sum(r["is_revised"] == "TRUE" for r in manifest))
print("Warnings:", dict(Counter(x["severity"] for x in warnings)))
for (fam, prod), (lo, hi, n, miss) in cov_summary.items():
    if fam.startswith("RBI") or miss:
        print(f"Coverage {fam}/{prod}: {ym(lo)} to {ym(hi)}, {n} periods, missing: "
              f"{', '.join(ym(p) for p in miss) or 'none'}")
print("Saved:", OUT / "file_manifest.csv")
print("Saved:", OUT / "manifest_warnings.csv")