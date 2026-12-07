"""05_rbi_payment_indicators_etl.py (v2, multi-part) - ETL for the 56 RBI Payment System Indicator workbooks.

Run from the project root:  python 05_rbi_payment_indicators_etl.py
Requires outputs/audit/file_manifest.csv (from 03_layout_manifest.py). Source files are opened read-only.

Each workbook is split into RBI "Parts" (Part I, II, III ...). Every part is validated independently:
  FLOW8  = FY column + 3 month columns for Volume (lakh) and again for Value (Rs crore) -> 8 metric columns
  STOCK4 = 4 infrastructure-count columns (lakh): 'As on <month year>' + 3 month columns -> no value block
A part is loaded only if its header positions, header periods, unit labels and reporting period are all
confirmed from the workbook itself. Otherwise that SECTION is marked FAILED with the exact reason and no
rows from it are written. Column positions are never inferred from the 1-2-3-4 numbering row alone.

One narrowly scoped, audited exception exists (June 2021 workbook, numbering row 1,2,4,blank | 1,2,4,blank).

Outputs (old copies are deleted at start and the status file is written last, so stale files cannot be
mistaken for a new run):
  outputs/clean/rbi_payment_indicators_long.csv
  outputs/audit/rbi_etl_dq_issues.csv, rbi_etl_file_summary.csv, rbi_etl_section_summary.csv,
                 rbi_etl_header_map.csv, rbi_etl_run_status.txt
Parent and child categories are never summed. Missing values are never replaced with zero.
"""
import csv
import hashlib
import os
import re
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal
from pathlib import Path

import openpyxl
from openpyxl.utils import get_column_letter

SCRIPT_VERSION = "05.6-layouts"
RUN_ID = datetime.now().strftime("%Y%m%dT%H%M%S")
ROOT = Path(__file__).resolve().parent
FOLDER = "RBI_Payment_Indicators"
EXPECTED_FILES = 56
CLEAN = ROOT / "outputs" / "clean"
AUDIT = ROOT / "outputs" / "audit"
MANIFEST = AUDIT / "file_manifest.csv"

# Verified June 2021 layout exception (the ONLY accepted deviation from a 1,2,3,4 | 1,2,3,4 numbering row)
EXC = {"file": "PAYMENTSJUNE202136ECF4FA4B9C441196CFB964810295DE.XLSX", "period": (2021, 6), "fy": "2020-21",
       "months": [(2020, 6), (2021, 5), (2021, 6)], "cols": (2, 6), "nums": ["1", "2", "4", ""] * 2}

MONTH_WORDS = {}
for _i, _n in enumerate("january february march april may june july august "
                        "september october november december".split(), 1):
    MONTH_WORDS[_n] = _i
    MONTH_WORDS[_n[:3]] = _i
MONTH_WORDS["sept"] = 9
# Explicit normalization for the recurring source typo in fraud-history labels.
# Raw source text remains in row_label_raw and is flagged in the DQ report.
MONTH_WORDS["jauuary"] = 1
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8, "IX": 9, "X": 10}
FYRE = re.compile(r"^FY\s*(\d{4})\s*[-\u2013\u2014]\s*(\d{2})$", re.I)
FYSEARCH = re.compile(r"FY\s*(\d{4})\s*[-\u2013\u2014]\s*(\d{2})", re.I)
ASON = re.compile(r"^as\s+on\b", re.I)
NUM = re.compile(r"^-?[\d,]+(\.\d+)?$")
GOODGROUP = re.compile(r"^-?(\d{1,3}(,\d{2})*,\d{3}|\d{1,3}(,\d{3})*|\d+)(\.\d+)?$")
MARKERS = {"-", "--", "\u2013", "\u2014", "na", "n.a", "n.a.", "nil", "*", "..", "\u2026"}
PART_RE = re.compile(r"^\s*PART\s+([IVX]+|\d+)\b[\s\-\u2013\u2014:.)]*(.*)$", re.I)
LETTER = re.compile(r"^([A-Z])\.\s+(\S.*)$")
CODE = re.compile(r"^(\d+(?:\.\d+)*)\.?\s+(\S.*)$")
ROW_MARK = re.compile(r"\(\s*[PR]\s*\)|\*+|provisional|revised", re.I)
KEYWORDS = ("revised", "provisional", "partial")

LONG_FIELDS = ["etl_run_id", "source_file", "source_sheet", "source_row", "reporting_period", "reporting_fy",
               "part_id", "part_number", "part_title", "section_key", "layout", "release_revised", "file_flags",
               "section_label", "heading_context", "row_label_raw", "row_marker", "category_code", "category_name",
               "category_level", "parent_code", "has_children", "metric_id", "metric", "measure_class", "unit",
               "column_position", "column_role", "observation_type", "observation_period", "column_header_raw",
               "value", "value_raw", "value_status", "extraction_status", "validation_flags", "observation_key",
               "canonical_observation_key", "preferred_release"]
ISSUE_FIELDS = ["etl_run_id", "severity", "check", "file", "sheet", "part_id", "source_row", "column",
                "original_value", "message"]
FILE_FIELDS = ["etl_run_id", "file", "sheet", "status", "fail_code", "fail_reason", "source_sha256", "manifest_family",
               "reporting_period", "reporting_fy", "sections_found", "sections_loaded", "sections_failed", "parts_found",
               "release_revised", "file_flags", "layout_exceptions", "manifest_data_first_row",
               "manifest_data_last_row", "manifest_data_rows", "sheet_scan_rows", "loaded_rows",
               "rows_in_failed_sections", "rows_outside_sections", "bounds_status"]
SECTION_FIELDS = ["etl_run_id", "file", "sheet", "section_key", "part_id", "part_number", "part_title", "layout", "status",
                  "fail_code", "fail_reason", "section_start_row", "section_end_row", "header_row", "column_number_row",
                  "metric_blocks", "units", "column_roles", "data_first_row", "data_last_row", "data_rows",
                  "heading_rows", "footer_rows", "cells_ok", "cells_missing", "cells_marker", "cells_bad",
                  "layout_exception", "release_revised", "file_flags"]
MAP_FIELDS = ["etl_run_id", "file", "sheet", "section_key", "part_id", "layout", "metric_id", "metric", "position",
              "column_letter", "header_row", "header_text", "column_role", "observation_type", "observation_period",
              "unit", "unit_source", "status", "layout_exception"]

issues, file_sum, sec_sum, header_map, long_rows = [], [], [], [], []


class Fail(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code, self.msg = code, msg


# ---------- helpers ----------
def txt(v):
    return re.sub(r"\s+", " ", str(v)).strip() if v is not None else ""


def raw_str(v):
    return "" if v is None else str(v)


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def tok(v):
    return str(int(v)) if is_num(v) and v == int(v) else txt(v)


def month_year(v):
    s = txt(v)
    years = set(re.findall(r"(?<!\d)(20\d\d)(?!\d)", s))
    months = {MONTH_WORDS[w] for w in re.findall(r"[a-z]+", s.lower()) if w in MONTH_WORDS}
    return (int(years.pop()), months.pop()) if len(years) == 1 and len(months) == 1 else None


def ym(p):
    return f"{p[0]}-{p[1]:02d}"


def fy_start(p):
    return p[0] if p[1] >= 4 else p[0] - 1


def fy_of(p):
    return f"{fy_start(p)}-{(fy_start(p) + 1) % 100:02d}"


def fy_in(s):
    m = FYSEARCH.search(s)
    return f"{m[1]}-{m[2]}" if m else None


def fmt(d):
    return "" if d is None else format(d.normalize(), "f")


def parse_cell(v):
    """-> (Decimal | None, status). status: ok | text_ok | missing | marker | non_numeric | malformed."""
    if v is None or (isinstance(v, str) and not v.strip()):
        return None, "missing"
    if isinstance(v, bool):
        return None, "non_numeric"
    if is_num(v):
        return Decimal(str(v)), "ok"
    s = str(v).strip().replace("\u00a0", "")
    if s.lower() in MARKERS:
        return None, "marker"
    if not NUM.match(s):
        return None, "non_numeric"
    if "," in s and not GOODGROUP.match(s):
        return None, "malformed"
    return Decimal(s.replace(",", "")), "text_ok"


def issue(sev, check, file="", sheet="", row="", column="", original="", msg="", part=""):
    issues.append({"etl_run_id": RUN_ID, "severity": sev, "check": check, "file": file, "sheet": sheet,
                   "part_id": part, "source_row": row, "column": column, "original_value": original, "message": msg})


def split_label(label):
    m = LETTER.match(label)
    if m:
        return "letter", m[1], m[2]
    m = CODE.match(label)
    if m:
        return "num", m[1], m[2]
    return "none", "", label


def is_number_row(r, c0, width):
    cells = [tok(v) for v in r[c0:c0 + width] if txt(v)]
    return len(cells) >= 3 and all(re.fullmatch(r"\d{1,2}", c) for c in cells) and not any(txt(v) for v in r[:c0])


def is_data_like(r, c0):
    return any(txt(v) for v in r[:c0]) and any(is_num(v) for v in r[c0:])


def htext(rows, c, a, b, skip=()):
    return " ".join(txt(rows[k][c]) for k in range(a, b)
                    if c < len(rows[k]) and txt(rows[k][c]) and (k, c) not in skip)


def roles_for(months, cur):
    idx = lambda x: x[0] * 12 + x[1]
    out = []
    for mm in months:
        d = idx(cur) - idx(mm)
        out.append("current_month" if d == 0 else "previous_month" if d == 1
                   else "same_month_prior_year" if d == 12 else "other_month")
    return out


def confirm_months(heads_a, heads_b, cur):
    """heads_*: header text for positions 2-4. Returns (months, roles); raises Fail if not confirmed."""
    months = []
    for p, a in enumerate(heads_a):
        mm = month_year(a)
        if mm is None or (heads_b is not None and mm != month_year(heads_b[p])):
            raise Fail("month_header_unconfirmed", f"Position {p + 2}: header '{a}'"
                       + (f" / '{heads_b[p]}'" if heads_b is not None else "") + " is not one single matching month")
        months.append(mm)
    if len(set(months)) != 3:
        raise Fail("month_header_duplicate", f"Header months not distinct: {[ym(x) for x in months]}")
    if months[2] != cur:
        raise Fail("period_mismatch", f"Header current month {ym(months[2])} vs reporting period {ym(cur)}")
    rl = roles_for(months, cur)
    if rl.count("previous_month") > 1 or rl.count("same_month_prior_year") > 1:
        raise Fail("role_ambiguous", f"Column roles ambiguous: {rl}")
    return months, rl


def june_exception_unmet(fname, cur, fy, months, cols, nums):
    """Unmet conditions of the verified June 2021 exception; empty list => the exception applies."""
    bad = []
    if fname.upper() != EXC["file"]:
        bad.append("filename")
    if cur != EXC["period"]:
        bad.append("reporting period")
    if fy != EXC["fy"]:
        bad.append("FY header")
    if months != EXC["months"]:
        bad.append("header months")
    if cols != EXC["cols"]:
        bad.append("metric block columns (need C:F and G:J)")
    if nums != EXC["nums"]:
        bad.append("numbering pattern")
    return bad


# ---------- section discovery ----------
def build_sections(rows):
    marks = []
    for i, r in enumerate(rows):
        for j, v in enumerate(r[:6]):
            m = PART_RE.match(txt(v))
            if not m:
                continue
            title = txt(m[2])
            if not title:
                rest = [txt(x) for x in r[j + 1:] if txt(x)]
                if rest:
                    title = rest[0]
                elif i + 1 < len(rows):
                    nxt = [txt(x) for x in rows[i + 1] if txt(x)]
                    title = nxt[0] if nxt and not PART_RE.match(nxt[0]) else ""
            marks.append((i, m[1].upper(), title))
            break

    def header_like(a, b):
        return any(j >= 2 and (FYRE.match(txt(v)) or (ASON.match(txt(v)) and month_year(v)))
                   for i in range(a, b) for j, v in enumerate(rows[i]))

    secs, first = [], (marks[0][0] if marks else len(rows))
    if header_like(0, first):
        secs.append({"id": "", "num": None, "title": "", "start": 0, "end": first, "implicit": True})
    for k, (i, pid, title) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else len(rows)
        secs.append({"id": pid, "num": ROMAN.get(pid) or (int(pid) if pid.isdigit() else None), "title": title,
                     "start": i, "end": end, "implicit": False})
    ids = Counter(s["id"] for s in secs if not s["implicit"])
    for s in secs:
        s["dup"] = (not s["implicit"]) and ids[s["id"]] > 1
    return secs


def parse_special_section(m, rows, sec, cur):
    """Parse the verified international and domestic-fraud table families."""
    fname, sheet, pid, pnum = m["file"], m["sheet"], sec["id"], sec["num"]
    s, e = sec["start"], sec["end"]
    title = (sec["title"] or "").lower()
    international = "international" in title
    fraud = "fraud" in title
    if not (international or fraud):
        return None
    layout = "INTERNATIONAL4" if international else "FRAUD_MONTHLY"
    pn = str(pnum) if pnum is not None else "U"
    skey = f"{ym(cur)}|P{pn}"
    header_row = None
    for i in range(s, e):
        joined = " ".join(txt(v).lower() for v in rows[i])
        if (international and "volume" in joined and "value" in joined) or (
                fraud and "volume" in joined and "fraud" in joined and "value" in joined):
            header_row = i
            break
    if header_row is None:
        raise Fail("special_header_missing", f"{layout}: no verified metric-label row")
    header_text = [txt(v).lower() for v in rows[header_row]]
    metric_defs = []
    data_first = header_row + 1
    if international:
        # International tables identify Volume and Value blocks on one row, then
        # give years/months on two subordinate rows. Each block must be exactly 2 columns.
        vcols = [j for j, v in enumerate(header_text) if "volume" in v]
        wcols = [j for j, v in enumerate(header_text) if "value" in v]
        if len(vcols) != 1 or len(wcols) != 1 or wcols[0] - vcols[0] != 2:
            raise Fail("international_blocks", f"Volume/Value blocks not confirmed: {vcols}/{wcols}")
        cv, cw = vcols[0], wcols[0]
        if "lakh" not in header_text[cv] or "crore" not in header_text[cw]:
            raise Fail("unit_unconfirmed", "International volume must be lakh and value must be crore")
        year_row = next((i for i in range(header_row + 1, min(header_row + 5, e))
                         if any(re.search(r"20\d\d", txt(v)) for v in rows[i][cv: cw + 2])), None)
        if year_row is None:
            raise Fail("international_period_header", "Missing year header below international block labels")
        month_row = year_row + 1
        periods = []
        for c in (cv, cv + 1, cw, cw + 1):
            raw = " ".join(txt(rows[k][c]) for k in (year_row, month_row) if k < e and c < len(rows[k]))
            pp = month_year(raw)
            if pp is None:
                # Month may be split into a year in row N and month in row N+1.
                yy = re.search(r"20\d\d", txt(rows[year_row][c]) if c < len(rows[year_row]) else "")
                mm = next((MONTH_WORDS[x] for x in re.findall(r"[a-z]+", txt(rows[month_row][c]).lower()) if x in MONTH_WORDS), None)
                pp = (int(yy[0]), mm) if yy and mm else None
            if pp is None:
                raise Fail("international_period_header", f"Unconfirmed month at column {get_column_letter(c+1)}")
            periods.append(pp)
        if periods[0] != periods[2] or periods[1] != periods[3] or periods[1] != cur:
            raise Fail("period_mismatch", f"International periods {periods} do not confirm prior/current {ym(cur)}")
        for metric, cols, unit in (("volume", (cv, cv + 1), "lakh"), ("value", (cw, cw + 1), "crore")):
            for pos, (c, pp) in enumerate(zip(cols, periods[:2]), 1):
                metric_defs.append((metric, c, unit, pos, "previous_month" if pos == 1 else "current_month", pp,
                                    txt(rows[header_row][c]), "international_payment"))
        data_first = month_row + 1
        start_col, width = cv, 4
        # columns are contiguous Volume(2), Value(2)
        start_col, width = cv, 4
    else:
        # Four measure columns, with row dates in the immediately preceding label column.
        expected = (("volume", "lakh", "fraud_volume"), ("value", "crore", "fraud_value"),
                    ("one in every", "payments", "fraud_frequency"), ("fts", "bps", "fraud_to_payment_bps"))
        cols = [j for j, v in enumerate(header_text) if any(k in v for k in ("volume", "value", "one in every", "fts"))]
        if len(cols) != 4 or cols != list(range(cols[0], cols[0] + 4)):
            raise Fail("fraud_metric_columns", f"Expected four contiguous fraud measures, found {cols}")
        for c, (k, unit, metric) in zip(cols, expected):
            if k not in header_text[c]:
                raise Fail("fraud_metric_header", f"Column {get_column_letter(c+1)} expected '{k}', found '{header_text[c]}'")
            if k == "volume" and "lakh" not in header_text[c]:
                raise Fail("unit_unconfirmed", "Fraud volume unit is not lakh")
            if k == "value" and "crore" not in header_text[c]:
                raise Fail("unit_unconfirmed", "Fraud value unit is not crore")
            metric_defs.append((metric, c, unit, 1, "monthly_observation", cur, txt(rows[header_row][c]), "fraud_measure"))
        start_col, width = cols[0], 4
        data_first = header_row + 1

    records, cell_counts = [], Counter()
    for i in range(data_first, e):
        r = rows[i]
        label_col = start_col - 1
        label = txt(r[label_col]) if label_col >= 0 and label_col < len(r) else ""
        if international:
            # Each row is a payment category; metrics are prior/current volume and value.
            if not label or not any(c < len(r) and (is_num(r[c]) or txt(r[c])) for c in range(start_col, start_col + width)):
                continue
            category = label
            operiods = periods
        else:
            obs_period = month_year(label)
            if not obs_period:
                continue
            if "jauuary" in label.lower():
                issue("WARNING", "source_month_spelling", fname, sheet, i + 1, original=label, part=pid,
                      msg="Source spells January as 'Jauuary'; interpreted as January for period alignment, raw label retained")
            category = "Domestic payment fraud"
            operiods = [obs_period] * 4
        for metric, c, unit, pos, role, pp, hraw, mclass in metric_defs:
            raw = r[c] if c < len(r) else None
            if not international and metric == "fraud_to_payment_bps" and raw is not None:
                match = re.fullmatch(r"\s*(-?[\d,]+(?:\.\d+)?)\s*bps\s*", str(raw), re.I)
                if match:
                    parse_raw = match[1]
                    val, vstatus = parse_cell(parse_raw)
                else:
                    val, vstatus = parse_cell(raw)
            else:
                val, vstatus = parse_cell(raw)
            cell_counts[vstatus] += 1
            if vstatus in ("non_numeric", "malformed"):
                issue("WARNING" if vstatus == "non_numeric" else "ERROR", "special_non_numeric", fname, sheet,
                      i + 1, get_column_letter(c + 1), raw_str(raw), f"{layout} {metric}: retained as missing", pid)
            metric_id = f"P{pn}_{metric.upper()}_{unit.upper()}"
            canonical = f"{layout}|{ym(operiods[pos-1] if international else obs_period)}|{category}|{metric}"
            records.append({"etl_run_id": RUN_ID, "source_file": fname, "source_sheet": sheet, "source_row": i + 1,
                "reporting_period": ym(cur), "reporting_fy": fy_of(cur), "part_id": pid, "part_number": pnum or "",
                "part_title": sec["title"], "section_key": skey, "layout": layout, "release_revised": "FALSE",
                "file_flags": "", "section_label": "", "heading_context": "", "row_label_raw": label,
                "row_marker": "", "category_code": "", "category_name": category, "category_level": "",
                "parent_code": "", "has_children": "", "metric_id": metric_id, "metric": metric,
                "measure_class": mclass, "unit": unit, "column_position": pos, "column_role": role,
                "observation_type": "month", "observation_period": ym(operiods[pos-1] if international else obs_period),
                "column_header_raw": hraw, "value": fmt(val), "value_raw": raw_str(raw), "value_status": vstatus,
                "extraction_status": "LOADED", "validation_flags": "", "observation_key": f"{fname}|{sheet}|{i+1}|{metric_id}|{pos}",
                "canonical_observation_key": canonical, "preferred_release": "TRUE"})
    if not records:
        raise Fail("no_data_rows", f"No dated data rows found for {layout}")
    # Header trace map records actual metric columns and source header row.
    for metric, c, unit, pos, role, pp, hraw, mclass in metric_defs:
        header_map.append({"etl_run_id": RUN_ID, "file": fname, "sheet": sheet, "section_key": skey, "part_id": pid,
            "layout": layout, "metric_id": f"P{pn}_{metric.upper()}_{unit.upper()}", "metric": metric, "position": pos,
            "column_letter": get_column_letter(c + 1), "header_row": header_row + 1, "header_text": hraw,
            "column_role": role, "observation_type": "month", "observation_period": ym(pp), "unit": unit,
            "unit_source": f"header row {header_row+1}", "status": "CONFIRMED", "layout_exception": "FALSE"})
    summary = {k: "" for k in SECTION_FIELDS}
    summary.update(etl_run_id=RUN_ID, file=fname, sheet=sheet, section_key=skey, part_id=pid,
        part_number=pnum or "", part_title=sec["title"], layout=layout, status="LOADED",
        section_start_row=s+1, section_end_row=e, header_row=header_row+1, metric_blocks="special_verified",
        units=";".join(sorted({x[2] for x in metric_defs})), data_first_row=records[0]["source_row"],
        data_last_row=records[-1]["source_row"], data_rows=len(set(x["source_row"] for x in records)),
        cells_ok=cell_counts["ok"] + cell_counts["text_ok"], cells_missing=cell_counts["missing"] + cell_counts["marker"],
        cells_bad=cell_counts["non_numeric"] + cell_counts["malformed"], layout_exception="FALSE", release_revised="FALSE")
    return {"rows": records, "summary": summary, "data_rows": {x["source_row"]-1 for x in records},
            "exc": False, "revised": "FALSE", "flags": []}


# ---------- section parsing ----------
def parse_section(m, rows, sec, cur):
    fname, sheet, pid, pnum = m["file"], m["sheet"], sec["id"], sec["num"]
    s, e = sec["start"], sec["end"]
    pn = str(pnum) if pnum is not None else "U"
    skey = f"{ym(cur)}|P{pn}"
    if sec["dup"]:
        raise Fail("duplicate_part_marker", f"Part marker 'PART {pid}' appears more than once in the sheet")
    special = parse_special_section(m, rows, sec, cur)
    if special is not None:
        return special
    fy_rows = [i for i in range(s, e) if any(j >= 1 and FYSEARCH.search(txt(v)) for j, v in enumerate(rows[i]))]
    as_rows = [i for i in range(s, e)
               if any(j >= 1 and ASON.match(txt(v)) and month_year(v) for j, v in enumerate(rows[i]))]
    if fy_rows and as_rows:
        raise Fail("mixed_layout", f"Both FY header (rows {[i + 1 for i in fy_rows]}) and 'As on' header "
                                   f"(rows {[i + 1 for i in as_rows]}) in one part")
    if len(fy_rows) > 1 or len(as_rows) > 1:
        raise Fail("multiple_header_blocks", f"More than one header row in this part: {[i + 1 for i in fy_rows + as_rows]}")
    if not fy_rows and not as_rows:
        raise Fail("no_header_found", "No FY header row or 'As on' header row found in this part")

    exc, metric_cols = False, []
    if fy_rows:  # ---------------- FLOW8: volume (lakh) + value (Rs crore) ----------------
        layout, f = "FLOW8", fy_rows[0]
        # Anchor each 4-column metric block to its labeled Volume/Value header.
        # This supports left-shifted B:I/C:J/D:K layouts and FY cells that also
        # contain a comparative month label (RBI merged-cell variation).
        label_cells = [(i, j, txt(v).lower()) for i in range(s, f + 1) for j, v in enumerate(rows[i])
                       if re.search(r"\b(volume|value)\b", txt(v), re.I)]
        vlabels = [(i, j, t) for i, j, t in label_cells if re.search(r"\bvolume\b", t)]
        wlabels = [(i, j, t) for i, j, t in label_cells if re.search(r"\bvalue\b", t)]
        if len(vlabels) != 1 or len(wlabels) != 1 or wlabels[0][1] - vlabels[0][1] != 4:
            raise Fail("fy_block_layout", f"Volume/Value header blocks not uniquely confirmed: {vlabels}/{wlabels}")
        c_v, c_w = vlabels[0][1], wlabels[0][1]
        c0, width, n = c_v, 8, None
        for k in range(f + 1, min(f + 8, e)):
            if is_number_row(rows[k], c_v, 8):
                n = k
                break
            if is_data_like(rows[k], c_v):
                break
        if n is None:
            raise Fail("column_number_row_missing", "No column-number row found below the FY header")
        nums = [tok(rows[n][c]) if c < len(rows[n]) else "" for c in range(c_v, c_v + 8)]
        vol_lab, val_lab = [], []
        for k in range(s, n):
            for j, v in enumerate(rows[k]):
                t = txt(v).lower()
                if re.search(r"\bvolume\b", t):
                    vol_lab.append((k, j, t))
                if re.search(r"\bvalue\b", t):
                    val_lab.append((k, j, t))
        vl = [x for x in vol_lab if c_v <= x[1] < c_w]
        wl = [x for x in val_lab if c_w <= x[1] < c_w + 4]
        if len(vl) != 1 or len(wl) != 1:
            raise Fail("labels_unconfirmed", f"Volume/Value labels over the blocks: found {len(vl)} and {len(wl)} (need 1 each)")
        if not ("lakh" in vl[0][2] and "crore" not in vl[0][2]):
            raise Fail("unit_unexpected", f"Volume label '{vl[0][2]}' is not in lakh")
        if not ("crore" in wl[0][2] and "lakh" not in wl[0][2]):
            raise Fail("unit_unexpected", f"Value label '{wl[0][2]}' is not in crore")
        skip = {(k, j) for k, j, _ in vol_lab + val_lab}
        hv = [htext(rows, c_v + p, f, n, skip) for p in range(4)]
        hw = [htext(rows, c_w + p, f, n, skip) for p in range(4)]
        fyv, fyw = fy_in(hv[0]), fy_in(hw[0])
        if not fyv or fyv != fyw:
            raise Fail("fy_header_mismatch", f"Position-1 FY header unclear or differs: volume '{hv[0]}' vs value '{hw[0]}'")
        months, rl = confirm_months(hv[1:], hw[1:], cur)
        if nums != list("12341234"):  # numbering row is a cross-check only; positions come from FY/date headers
            if nums == EXC["nums"]:
                unmet = june_exception_unmet(fname, cur, fyv, months, (c_v, c_w), nums)
            else:
                unmet = ["numbering pattern is not the verified one"]
            if unmet:
                raise Fail("column_number_row", f"Row {n + 1} reads {nums}, expected 1-4 twice; June-2021 exception "
                                                f"not applicable (unmet: {', '.join(unmet)})")
            exc = True
            issue("WARNING", "layout_exception_applied", fname, sheet, n + 1, original=" | ".join(nums), part=pid,
                  msg="Verified June 2021 layout: numbering row 1,2,4,blank|1,2,4,blank accepted. Verified: filename, "
                      "period 2021-06, FY 2020-21, header months Jun-2020/May-2021/Jun-2021, blocks C:F and G:J, "
                      "Volume=lakh, Value=crore. Positions taken from FY/date headers, not from the numbering row.")
        roles = ["financial_year"] + rl
        obs = [fyv] + [ym(x) for x in months]
        for metric, cc, unit, heads, labcell in (("volume", c_v, "lakh", hv, vl[0]), ("value", c_w, "crore", hw, wl[0])):
            for p in range(4):
                metric_cols.append({"metric": metric, "unit": unit, "pos": p + 1, "col": cc + p, "role": roles[p],
                                    "obs": obs[p], "otype": "financial_year" if p == 0 else "month", "header": heads[p],
                                    "mclass": "transaction_flow", "usrc": f"label row {labcell[0] + 1}"})
        hdr_first, num_row, data_start = f, n, n + 1
        blocks = (f"{get_column_letter(c_v + 1)}:{get_column_letter(c_v + 4)}|"
                  f"{get_column_letter(c_w + 1)}:{get_column_letter(c_w + 4)}")
        fy_info = (fyv, "same" if fyv == fy_of(cur) else "other")
    else:  # ---------------- STOCK4: infrastructure counts (lakh) ----------------
        layout, r_as = "STOCK4", as_rows[0]
        cells = [j for j, v in enumerate(rows[r_as]) if j >= 1 and ASON.match(txt(v)) and month_year(v)]
        if len(cells) != 1:
            raise Fail("as_on_header_layout", f"Row {r_as + 1}: expected one 'As on <month year>' cell, found {len(cells)}")
        c0, width, n = cells[0], 4, None
        for k in range(r_as + 1, min(r_as + 8, e)):
            if is_number_row(rows[k], c0, 4):
                n = k
                break
            if is_data_like(rows[k], c0):
                break
        if n is not None:
            nums = [tok(rows[n][c]) if c < len(rows[n]) else "" for c in range(c0, c0 + 4)]
            if nums != list("1234"):
                raise Fail("column_number_row", f"Row {n + 1} reads {nums}, expected 1,2,3,4 (no exception applies to this layout)")
            header_end, data_start = n, n + 1
        else:
            k = r_as + 1
            while k < e and not any(txt(v) for v in rows[k][:c0]) and any(
                    txt(v) and not is_num(v) and month_year(v) for v in rows[k][c0:c0 + 4]):
                k += 1
            header_end, data_start = k, k
            issue("INFO", "no_column_number_row", fname, sheet, r_as + 1, part=pid,
                  msg="Infrastructure part has no 1-4 numbering row; positions confirmed from header dates only")
        hd = [htext(rows, c0 + p, r_as, header_end) for p in range(4)]
        ao = month_year(hd[0]) if ASON.match(hd[0]) else None
        if ao is None:
            raise Fail("as_on_header_unconfirmed", f"Position-1 header '{hd[0]}' is not 'As on <month year>'")
        months, rl = confirm_months(hd[1:], None, cur)
        units, ucell = set(), ""
        for k in range(s, header_end):
            for j, v in enumerate(rows[k]):
                t = txt(v).lower()
                for u in ("lakh", "crore"):
                    if u in t:
                        units.add(u)
                        if u == "lakh" and not ucell:
                            ucell = f"{get_column_letter(j + 1)}{k + 1}"
        if units != {"lakh"}:
            raise Fail("unit_unconfirmed", f"Infrastructure unit must be 'lakh'; unit words found in rows "
                                           f"{s + 1}-{header_end}: {sorted(units) or 'none'}")
        roles = ["as_on_prior_fy_end" if (ao[1] == 3 and ao[0] == fy_start(cur)) else "as_on_other"] + rl
        obs = [ym(ao)] + [ym(x) for x in months]
        for p in range(4):
            metric_cols.append({"metric": "infrastructure_count", "unit": "lakh", "pos": p + 1, "col": c0 + p,
                                "role": roles[p], "obs": obs[p], "otype": "as_on" if p == 0 else "month", "header": hd[p],
                                "mclass": "infrastructure_count", "usrc": f"text in cell {ucell}"})
        hdr_first, num_row = r_as, n
        blocks = f"{get_column_letter(c0 + 1)}:{get_column_letter(c0 + 4)}"
        fy_info = ("", "")
        issue("INFO", "part_infrastructure_basis", fname, sheet, r_as + 1, part=pid,
              msg="Infrastructure counts kept separate (measure_class=infrastructure_count). Only column 1 states "
                  "'As on'; columns 2-4 state a month only. Never combined with transaction flows or monetary values.")

    # ---------- data rows with hierarchy context (shared) ----------
    items, section, heading = [], "", ""
    for i in range(data_start, e):
        r = rows[i]
        labels = [v for v in r[:c0] if txt(v)]
        vals = list(r[c0:c0 + width]) + [None] * (width - len(r[c0:c0 + width]))
        has_val = any(txt(v) for v in vals)
        if not labels and not has_val:
            continue
        if has_val and not labels:
            issue("ERROR", "values_without_label", fname, sheet, i + 1, original=" | ".join(raw_str(v) for v in vals),
                  msg="Row has values but no category label; not loaded", part=pid)
            continue
        raw_label = " | ".join(raw_str(v) for v in labels)
        label = " ".join(txt(v) for v in labels)
        kind, code, name = split_label(label)
        if kind == "letter":
            section, heading = label, ""
        elif not has_val and kind != "num":
            heading = label
        items.append({"i": i, "raw": raw_label, "label": label, "kind": kind, "code": code, "name": name,
                      "vals": vals, "has_val": has_val, "section": section, "heading": heading,
                      "extra": any(txt(v) for v in r[c0 + width:])})
    data = [x for x in items if x["has_val"]]
    if not data:
        raise Fail("no_data_rows", "No labelled rows with values below the header in this part")
    last_i = data[-1]["i"]
    foot = [x for x in items if x["i"] > last_i]
    items = [x for x in items if x["i"] <= last_i]

    seen, orphans, kcount = set(), [], Counter()
    keys = {(x["section"], x["code"]) for x in items if x["kind"] == "num"}
    for x in items:
        if x["kind"] != "num":
            x["parent"], x["level"], x["has_children"] = "", "", ""
            continue
        parts = x["code"].split(".")
        x["level"], x["parent"] = len(parts), ".".join(parts[:-1])
        key = (x["section"], x["code"])
        kcount[key] += 1
        if x["parent"] and (x["section"], x["parent"]) not in seen:
            orphans.append(x["code"])
        seen.add(key)
        x["has_children"] = "TRUE" if any(k[0] == x["section"] and k[1].startswith(x["code"] + ".") for k in keys) else "FALSE"
    if orphans:
        issue("WARNING", "parent_not_found", fname, sheet, part=pid,
              msg=f"{len(orphans)} coded row(s) whose parent code is not above them, e.g. {orphans[:5]}")
    dups = [k[1] for k, c in kcount.items() if c > 1]
    if dups:
        issue("WARNING", "duplicate_category_code", fname, sheet, part=pid, msg=f"Code repeated within the same section: {dups[:8]}")
    unnum = sum(1 for x in data if x["kind"] == "none")
    if unnum:
        issue("INFO", "unnumbered_value_rows", fname, sheet, part=pid,
              msg=f"{unnum} value row(s) have no numeric/letter code; hierarchy not derivable for them")
    if sum(x["extra"] for x in data):
        issue("WARNING", "extra_columns", fname, sheet, part=pid,
              msg=f"{sum(x['extra'] for x in data)} data row(s) have values right of the metric columns (not loaded)")

    head_txt = " ".join([sheet, fname] + [txt(v) for r in rows[s:data_start] for v in r]).lower()
    foot_txt = " ".join(x["label"] for x in foot).lower()
    flags = [f"head_{k}" for k in KEYWORDS if k in head_txt] + [f"footer_{k}" for k in KEYWORDS if k in foot_txt]
    revised = "TRUE" if "revised" in head_txt else "FALSE"
    if flags:
        issue("INFO", "release_flags", fname, sheet, part=pid, msg="Keywords found: " + ";".join(flags))
    if foot:
        issue("INFO", "footer_text", fname, sheet, original=" / ".join(x["label"] for x in foot)[:300], part=pid,
              msg=f"{len(foot)} note row(s) below the data of this part")
    if layout == "FLOW8":
        issue("INFO", "fy_column_semantics", fname, sheet, part=pid,
              msg=f"FY column ({fy_info[0]}, {fy_info[1]} vs reporting FY) kept as labelled; full-year vs "
                  "year-to-date is not stated in the header")

    out, st, markers = [], Counter(), Counter()
    for x in data:
        mk = ";".join(t.strip() for t in ROW_MARK.findall(x["raw"]))
        for mc in metric_cols:
            raw = x["vals"][mc["col"] - c0]
            val, status = parse_cell(raw)
            st[status] += 1
            if status == "marker":
                markers[txt(raw)] += 1
            elif status == "non_numeric":
                issue("WARNING", "non_numeric_value", fname, sheet, x["i"] + 1, f"{mc['metric']} pos{mc['pos']}",
                      raw_str(raw), "Text in numeric cell; left blank", pid)
            elif status == "malformed":
                issue("ERROR", "malformed_number", fname, sheet, x["i"] + 1, f"{mc['metric']} pos{mc['pos']}",
                      raw_str(raw), "Invalid comma grouping; left blank, not auto-corrected", pid)
            if val is not None and val < 0:
                st["negative"] += 1
            mid = f"P{pn}_{mc['metric'].upper()}_{mc['unit'].upper()}"
            out.append({"etl_run_id": RUN_ID, "source_file": fname, "source_sheet": sheet, "source_row": x["i"] + 1,
                        "reporting_period": ym(cur), "reporting_fy": fy_of(cur), "part_id": pid,
                        "part_number": pnum if pnum is not None else "", "part_title": sec["title"], "section_key": skey,
                        "layout": layout, "release_revised": revised, "file_flags": ";".join(flags),
                        "section_label": x["section"], "heading_context": x["heading"], "row_label_raw": x["raw"],
                        "row_marker": mk, "category_code": x["code"], "category_name": x["name"],
                        "category_level": x["level"], "parent_code": x["parent"], "has_children": x["has_children"],
                        "metric_id": mid, "metric": mc["metric"], "measure_class": mc["mclass"], "unit": mc["unit"],
                        "column_position": mc["pos"], "column_role": mc["role"], "observation_type": mc["otype"],
                        "observation_period": mc["obs"], "column_header_raw": mc["header"], "value": fmt(val),
                        "value_raw": raw_str(raw), "value_status": status, "extraction_status": "LOADED",
                        "validation_flags": "layout_exception_june2021" if exc else "",
                        "observation_key": f"{fname}|{sheet}|{x['i'] + 1}|{mid}|{mc['pos']}"})
    if st["text_ok"]:
        issue("WARNING", "numbers_as_text", fname, sheet, part=pid, msg=f"{st['text_ok']} valid numeric value(s) stored as text (parsed)")
    for k, c in markers.items():
        issue("INFO", "not_reported_marker", fname, sheet, original=k, part=pid,
              msg=f"{c} cell(s) contain marker '{k}'; left blank, not treated as zero")
    if st["negative"]:
        issue("INFO", "negative_values", fname, sheet, part=pid, msg=f"{st['negative']} negative value(s) kept as reported")

    for mc in metric_cols:
        header_map.append({"etl_run_id": RUN_ID, "file": fname, "sheet": sheet, "section_key": skey, "part_id": pid,
                           "layout": layout, "metric_id": f"P{pn}_{mc['metric'].upper()}_{mc['unit'].upper()}",
                           "metric": mc["metric"], "position": mc["pos"], "column_letter": get_column_letter(mc["col"] + 1),
                           "header_row": hdr_first + 1, "header_text": mc["header"], "column_role": mc["role"],
                           "observation_type": mc["otype"], "observation_period": mc["obs"], "unit": mc["unit"],
                           "unit_source": mc["usrc"], "status": "CONFIRMED", "layout_exception": "TRUE" if exc else "FALSE"})
    summary = {"etl_run_id": RUN_ID, "file": fname, "sheet": sheet, "section_key": skey, "part_id": pid,
               "part_number": pnum if pnum is not None else "", "part_title": sec["title"], "layout": layout,
               "status": "LOADED", "fail_code": "", "fail_reason": "", "section_start_row": s + 1, "section_end_row": e,
               "header_row": hdr_first + 1, "column_number_row": (num_row + 1) if num_row is not None else "",
               "metric_blocks": blocks, "units": ";".join(sorted({mc["unit"] for mc in metric_cols})),
               "column_roles": ";".join(mc["role"] for mc in metric_cols[:4]), "data_first_row": data[0]["i"] + 1,
               "data_last_row": last_i + 1, "data_rows": len(data), "heading_rows": sum(1 for x in items if not x["has_val"]),
               "footer_rows": len(foot), "cells_ok": st["ok"] + st["text_ok"], "cells_missing": st["missing"],
               "cells_marker": st["marker"], "cells_bad": st["non_numeric"] + st["malformed"],
               "layout_exception": "TRUE" if exc else "FALSE", "release_revised": revised, "file_flags": ";".join(flags)}
    return {"rows": out, "summary": summary, "data_rows": {x["i"] for x in data}, "exc": exc, "revised": revised, "flags": flags}


# ---------- per-sheet orchestration ----------
def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def failed_section_row(fname, sheet, cur, sec, code, reason):
    pn = sec["num"] if sec["num"] is not None else "U"
    row = {k: "" for k in SECTION_FIELDS}
    row.update(etl_run_id=RUN_ID, file=fname, sheet=sheet, section_key=f"{ym(cur)}|P{pn}", part_id=sec["id"],
               part_number=sec["num"] if sec["num"] is not None else "", part_title=sec["title"], status="FAILED",
               fail_code=code, fail_reason=reason, section_start_row=sec["start"] + 1, section_end_row=sec["end"])
    return row


def analyze_sheet(m, rows, sha):
    fname, sheet = m["file"], m["sheet"]
    fs = {k: "" for k in FILE_FIELDS}
    fs.update(etl_run_id=RUN_ID, file=fname, sheet=sheet, source_sha256=sha, manifest_family=m["family"],
              manifest_data_first_row=m["data_first_row"], manifest_data_last_row=m["data_last_row"],
              manifest_data_rows=m["n_data_rows"], status="FAILED")
    try:
        man = tuple(int(x) for x in m["period_start"].split("-")) if m["period_start"] else None
        sp = month_year(sheet)
        if man:
            if sp and sp != man:
                raise Fail("period_mismatch", f"Sheet name period {ym(sp)} vs manifest {ym(man)}")
            cur = man
        elif fname.upper() == EXC["file"] and sp == EXC["period"]:
            cur = sp
            issue("INFO", "manifest_period_blank_exception", fname, sheet,
                  msg="Manifest period blank; period taken from the sheet name for the verified June 2021 file "
                      "(every section must still confirm it from its own headers)")
        else:
            raise Fail("manifest_period_blank", "Manifest has no confirmed reporting period for this file")
        fs.update(reporting_period=ym(cur), reporting_fy=fy_of(cur))
        secs = build_sections(rows)
        if not secs:
            raise Fail("no_sections", "No 'PART' marker and no recognisable header rows found in the sheet")
    except Fail as f:
        issue("ERROR", "file_failed", fname, sheet, msg=f"[{f.code}] {f.msg} - file skipped, no rows loaded")
        fs.update(fail_code=f.code, fail_reason=f.msg)
        file_sum.append(fs)
        return None
    if not any(s_["id"] for s_ in secs):
        issue("WARNING", "part_marker_missing", fname, sheet, msg="No 'PART' marker found; sheet treated as one unlabelled section")
    results, failed_segments = [], []
    for sec in secs:
        k0 = len(issues)
        try:
            res = parse_section(m, rows, sec, cur)
            results.append(res)
            sec_sum.append(res["summary"])
        except (Fail, Exception) as exc:
            del issues[k0:]  # drop partial notes from a section that did not validate
            code, reason = (exc.code, exc.msg) if isinstance(exc, Fail) else ("unexpected_error", f"{type(exc).__name__}: {exc}")
            issue("ERROR", "section_failed", fname, sheet, sec["start"] + 1, part=sec["id"],
                  msg=f"[{code}] {reason} - section skipped, no rows loaded")
            failed_segments.append((sec["start"], sec["end"]))
            sec_sum.append(failed_section_row(fname, sheet, cur, sec, code, reason))
    for res in results:
        long_rows.extend(res["rows"])
    ok_parts = [r["summary"]["part_id"] or "?" for r in results]

    # reconcile data bounds with the manifest rule (label cell + >=1 numeric cell, scanned from the manifest's
    # header_last_row to the end of the sheet). Rows inside FAILED sections are reported separately.
    loaded_rows = set().union(*[r["data_rows"] for r in results]) if results else set()
    bstat = "not_checked"
    try:
        start = int(float(m["header_last_row"]))
    except ValueError:
        start = None
    if start is not None and m["data_first_row"]:
        c_man = 2
        scan = {i for i in range(start, len(rows))
                if any(txt(v) and not is_num(v) for v in rows[i][:c_man]) and any(is_num(v) for v in rows[i][c_man:])
                and not any(is_number_row(rows[i], c0, width) for c0 in (1, 2, 3) for width in (4, 8))
                and not any(FYSEARCH.search(txt(v)) or ASON.match(txt(v)) for v in rows[i])}
        in_failed = {i for i in scan if any(a <= i < b for a, b in failed_segments)}
        outside = scan - loaded_rows - in_failed
        fs.update(sheet_scan_rows=len(scan), loaded_rows=len(loaded_rows & scan), rows_in_failed_sections=len(in_failed),
                  rows_outside_sections=len(outside))
        first_sec = next((r["summary"] for r in results if r["summary"]["section_start_row"] == secs[0]["start"] + 1), None)
        if first_sec and first_sec["layout"] == "FLOW8" and (first_sec["header_row"], first_sec["column_number_row"]) != (
                int(float(m["header_row"] or 0)), int(float(m["header_last_row"] or 0))):
            issue("WARNING", "manifest_header_rows_differ", fname, sheet, part=first_sec["part_id"],
                  msg=f"Header rows {first_sec['header_row']}/{first_sec['column_number_row']} vs manifest "
                      f"{m['header_row']}/{m['header_last_row']}")
        mf, ml, mn = (int(float(m[k])) if m[k] else None for k in ("data_first_row", "data_last_row", "n_data_rows"))
        mismatch = bool(scan) and (mf, ml, mn) != (min(scan) + 1, max(scan) + 1, len(scan))
        problems = []
        if outside:
            problems.append(f"{len(outside)} numeric row(s) outside every loaded/failed section, e.g. rows "
                            f"{sorted(i + 1 for i in outside)[:8]}")
        if mismatch:
            problems.append(f"manifest rows {mf}-{ml} (n={mn}) differ from re-scan {min(scan) + 1}-{max(scan) + 1} (n={len(scan)})")
        if in_failed:
            problems.append(f"{len(in_failed)} numeric row(s) lie in FAILED section(s) (expected shortfall, not an extraction gap)")
        if problems:
            bstat = "UNEXPLAINED" if (outside or mismatch) else "failed_sections"
            issue("WARNING", "data_bounds_vs_manifest", fname, sheet, msg="; ".join(problems))
        else:
            bstat = "reconciled"
            issue("INFO", "data_bounds_reconciled", fname, sheet,
                  msg=f"Manifest data rows {mf}-{ml} (n={mn}) span all parts; loaded sections cover exactly those "
                      f"{len(scan)} rows ({len(results)} section(s): parts {', '.join(ok_parts)})")
    revised = "TRUE" if any(r["revised"] == "TRUE" for r in results) else "FALSE"
    if results and m["is_revised"] and m["is_revised"] != revised:
        issue("WARNING", "revised_vs_manifest", fname, sheet, msg=f"Manifest is_revised={m['is_revised']} vs recomputed {revised}")
    nfail = len(failed_segments)
    fs.update(sections_found=len(secs), sections_loaded=len(results), sections_failed=nfail,
              parts_found=";".join(s_["id"] or "?" for s_ in secs), release_revised=revised,
              file_flags=";".join(sorted({f for r in results for f in r["flags"]})),
              layout_exceptions=sum(r["exc"] for r in results), bounds_status=bstat,
              status="LOADED" if results and not nfail else "PARTIAL" if results else "FAILED")
    if not results:
        fs.update(fail_code="no_section_loaded", fail_reason="Every section failed validation")
    file_sum.append(fs)
    return {"parts": [r["summary"]["part_id"] for r in results], "period": ym(cur),
            "part_set": tuple(s_["id"] or "?" for s_ in secs)}


# ---------- run ----------
def write_csv(path, rows, fields):
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore", restval="")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, path)


CLEAN.mkdir(parents=True, exist_ok=True)
AUDIT.mkdir(parents=True, exist_ok=True)
OWNED = [CLEAN / "rbi_payment_indicators_long.csv"] + [AUDIT / n for n in (
    "rbi_etl_dq_issues.csv", "rbi_etl_file_summary.csv", "rbi_etl_section_summary.csv", "rbi_etl_header_map.csv",
    "rbi_etl_run_status.txt")]
for p in OWNED:  # remove previous outputs first so stale files can never pass as a new result
    for q in (p, p.with_suffix(p.suffix + ".tmp")):
        try:
            q.unlink(missing_ok=True)
        except PermissionError:
            raise SystemExit(f"Cannot delete old output (is it open in Excel?): {q}")

if not MANIFEST.exists():
    raise SystemExit(f"Manifest not found: {MANIFEST}. Run 03_layout_manifest.py first.")
with MANIFEST.open(encoding="utf-8-sig", newline="") as fh:
    man = [r for r in csv.DictReader(fh) if r["folder"] == FOLDER]
if len(man) != EXPECTED_FILES:
    issue("ERROR", "manifest_count", msg=f"Manifest has {len(man)} RBI rows, expected {EXPECTED_FILES}")
on_disk = {p.name for p in (ROOT / FOLDER).glob("*") if p.suffix.lower() in (".xlsx", ".xlsm") and not p.name.startswith("~$")}
for name in sorted(on_disk - {r["file"] for r in man}):
    issue("ERROR", "file_not_in_manifest", name, msg="File exists but is not in the manifest; skipped (cannot verify)")

by_file = defaultdict(list)
for r in man:
    by_file[r["file"]].append(r)
loaded = []
for fname in sorted(by_file):
    path = ROOT / FOLDER / fname
    if not path.exists():
        for m in by_file[fname]:
            issue("ERROR", "file_missing", fname, m["sheet"], msg="Listed in manifest but not found on disk")
            file_sum.append({"etl_run_id": RUN_ID, "file": fname, "sheet": m["sheet"], "status": "FAILED",
                             "fail_code": "file_missing", "fail_reason": "Not on disk"})
        continue
    try:
        sha = sha256(path)
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    except Exception as exc:
        issue("ERROR", "read_error", fname, msg=str(exc))
        file_sum.append({"etl_run_id": RUN_ID, "file": fname, "status": "FAILED", "fail_code": "read_error", "fail_reason": str(exc)})
        continue
    try:
        for m in by_file[fname]:
            try:
                ws = wb[m["sheet"]]
                try:
                    ws.reset_dimensions()
                except Exception:
                    pass
                rows = [r[:40] for r in ws.iter_rows(values_only=True)]
                while rows and not any(txt(v) for v in rows[-1]):
                    rows.pop()
                res = analyze_sheet(m, rows, sha)
                if res:
                    loaded.append((fname, res))
            except Exception as exc:
                issue("ERROR", "file_failed", fname, m["sheet"], msg=f"[unexpected_error] {type(exc).__name__}: {exc}")
                file_sum.append({"etl_run_id": RUN_ID, "file": fname, "sheet": m["sheet"], "status": "FAILED",
                                 "fail_code": "unexpected_error", "fail_reason": str(exc), "source_sha256": sha})
    finally:
        wb.close()

# ---------- cross-file checks (gaps are reported, never filled) ----------
by_part = defaultdict(lambda: defaultdict(list))
for fname, res in loaded:
    for pid in set(res["parts"]):
        by_part[pid][res["period"]].append(fname)
coverage = {}
for pid, pm_ in sorted(by_part.items()):
    for per, fl in sorted(pm_.items()):
        if len(fl) > 1:
            issue("ERROR", "duplicate_period", part=pid, msg=f"Part {pid or '?'}: {per} loaded from {len(fl)} files: {'; '.join(fl)}. All kept.")
    ps = sorted(pm_)
    y, mth, end = int(ps[0][:4]), int(ps[0][5:7]), (int(ps[-1][:4]), int(ps[-1][5:7]))
    miss = []
    while (y, mth) <= end:
        if f"{y}-{mth:02d}" not in pm_:
            miss.append(f"{y}-{mth:02d}")
            issue("WARNING", "missing_month", part=pid,
                  msg=f"Part {pid or '?'}: no loaded section for {y}-{mth:02d} (range {ps[0]} to {ps[-1]}); not filled")
        y, mth = (y + 1, 1) if mth == 12 else (y, mth + 1)
    coverage[pid] = (ps[0], ps[-1], len(ps), miss)
sets = Counter(r["part_set"] for _, r in loaded)
if len(sets) > 1:
    modal = sets.most_common(1)[0][0]
    for fname, r in loaded:
        if r["part_set"] != modal:
            issue("WARNING", "part_set_differs", fname,
                  msg=f"Parts found {list(r['part_set'])} vs most common {list(modal)}; layouts are not identical across workbooks")

# Fraud histories are intentionally retained for source traceability. Mark only the
# latest release copy of each observation as preferred so a consumer can avoid
# double counting repeated historical months without losing provenance.
fraud_groups = defaultdict(list)
for row in long_rows:
    if row.get("layout") == "FRAUD_MONTHLY":
        fraud_groups[row["canonical_observation_key"]].append(row)
for copies in fraud_groups.values():
    winner = max(copies, key=lambda r: (r["reporting_period"], r["source_file"], r["source_row"]))
    for row in copies:
        row["preferred_release"] = "TRUE" if row is winner else "FALSE"
    if len(copies) > 1:
        issue("INFO", "fraud_history_repeated", winner["source_file"], winner["source_sheet"],
              winner["source_row"], part=winner["part_id"],
              msg=f"{len(copies)} releases contain canonical observation {winner['canonical_observation_key']}; "
                  "all copies retained and only latest release marked preferred")

# ---------- write (status file last) ----------
long_rows.sort(key=lambda r: (r["reporting_period"], r["source_file"], r["source_row"], r["metric_id"], r["column_position"]))
write_csv(CLEAN / "rbi_payment_indicators_long.csv", long_rows, LONG_FIELDS)
write_csv(AUDIT / "rbi_etl_dq_issues.csv", issues, ISSUE_FIELDS)
write_csv(AUDIT / "rbi_etl_file_summary.csv", file_sum, FILE_FIELDS)
write_csv(AUDIT / "rbi_etl_section_summary.csv", sec_sum, SECTION_FIELDS)
write_csv(AUDIT / "rbi_etl_header_map.csv", header_map, MAP_FIELDS)

f_ok = sum(1 for s in file_sum if s["status"] == "LOADED")
f_part = sum(1 for s in file_sum if s["status"] == "PARTIAL")
f_bad = sum(1 for s in file_sum if s["status"] == "FAILED")
s_ok = sum(1 for s in sec_sum if s["status"] == "LOADED")
s_bad = sum(1 for s in sec_sum if s["status"] == "FAILED")
complete = f_ok == EXPECTED_FILES and f_part == 0 and f_bad == 0 and s_bad == 0
long_hash = hashlib.sha256((CLEAN / "rbi_payment_indicators_long.csv").read_bytes()).hexdigest()
(AUDIT / "rbi_etl_run_status.txt").write_text(
    f"run_id={RUN_ID}\nscript_version={SCRIPT_VERSION}\nstatus={'COMPLETE' if complete else 'INCOMPLETE'}\n"
    f"files_loaded={f_ok}\nfiles_partial={f_part}\nfiles_failed={f_bad}\nsections_loaded={s_ok}\n"
    f"sections_failed={s_bad}\nlong_rows={len(long_rows)}\nlong_csv_sha256={long_hash}\n", encoding="utf-8")

print(f"RBI PAYMENT INDICATORS ETL (v2, run {RUN_ID})")
print(f"Files: {f_ok} LOADED | {f_part} PARTIAL | {f_bad} FAILED | manifest rows {len(man)} (expected {EXPECTED_FILES})")
print(f"Sections: {s_ok} LOADED | {s_bad} FAILED | long rows written: {len(long_rows)}")
for (pid, lay), c in sorted(Counter((s["part_id"] or "?", s["layout"]) for s in sec_sum if s["status"] == "LOADED").items()):
    print(f"  Part {pid} {lay}: {c} section(s) loaded")
print("Layout exceptions applied:", sum(1 for s in sec_sum if s.get("layout_exception") == "TRUE"))
for pid, (lo, hi, n, miss) in coverage.items():
    print(f"Part {pid or '?'} coverage: {lo} to {hi}, {n} periods, missing: {', '.join(miss) or 'none'}")
print("Bounds vs manifest:", dict(Counter(s.get("bounds_status", "") for s in file_sum)))
print("Issues by severity/check:")
for (sev, chk), c in sorted(Counter((x["severity"], x["check"]) for x in issues).items()):
    print(f"  {sev:7} {chk}: {c}")
for s in sec_sum:
    if s["status"] == "FAILED":
        print(f"  FAILED section {s['file']} Part {s['part_id'] or '?'}: [{s['fail_code']}] {s['fail_reason']}")
for s in file_sum:
    if s["status"] == "FAILED":
        print(f"  FAILED file {s['file']}: [{s['fail_code']}] {s['fail_reason']}")
print("RESULT:", "ALL FILES AND SECTIONS LOADED" if complete else "INCOMPLETE - review the FAILED entries above")
print("Saved:", CLEAN / "rbi_payment_indicators_long.csv")
print("Saved DQ reports to:", AUDIT)
if not complete:
    raise SystemExit(1)
