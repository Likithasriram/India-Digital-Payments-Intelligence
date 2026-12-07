"""06_rbi_layout_diagnostic.py - READ-ONLY structural diagnostic for the RBI payment-indicator workbooks.

Run from the project root:
    python 06_rbi_layout_diagnostic.py                 (detail for 2022-09, 2023-04, 2023-07, 2024-03)
    python 06_rbi_layout_diagnostic.py 2022-10 2023-01 (detail for the months you list instead)

Source workbooks are opened for reading only and never saved. The only file written is
outputs/audit/rbi_layout_diagnostic.csv (existing ETL outputs are not touched).
It prints structure (positions, header texts, units, merged ranges, labels) - never cell VALUES.
"""
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl
from openpyxl.utils import get_column_letter as COL

ROOT = Path(__file__).resolve().parent
FOLDER = ROOT / "RBI_Payment_Indicators"
OUT = ROOT / "outputs" / "audit" / "rbi_layout_diagnostic.csv"
DEFAULT_FOCUS = {(2022, 9), (2023, 4), (2023, 7), (2024, 3)}

MONTH_WORDS = {}
for _i, _n in enumerate("january february march april may june july august "
                        "september october november december".split(), 1):
    MONTH_WORDS[_n] = _i
    MONTH_WORDS[_n[:3]] = _i
MONTH_WORDS["sept"] = 9
FILE_MONTH = re.compile(r"(january|february|march|april|may|june|july|august|september|october|november|december)\D{0,3}(20\d\d)", re.I)
PART = re.compile(r"^\s*PART\s*[-\u2013\u2014:.]?\s*([IVX]+|\d+)\b[\s\-\u2013\u2014:.)]*(.*)$", re.I)
FYR = re.compile(r"^FY\s*\d{4}\s*[-\u2013\u2014]\s*\d{2}$", re.I)
ASON = re.compile(r"^as\s+on\b", re.I)
UNITS = re.compile(r"lakh|crore|million|billion|thousand|'000|\bnumber\b|\bnos\b", re.I)


def safe(s):
    return str(s).encode("ascii", "replace").decode()


def txt(v):
    return re.sub(r"\s+", " ", str(v)).strip() if v is not None else ""


def short(s, n=24):
    s = safe(txt(s))
    return s if len(s) <= n else s[:n - 1] + "~"


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def yearlike(v):
    return is_num(v) and float(v).is_integer() and 1990 <= v <= 2100


def month_year(v):
    s = txt(v)
    years = set(re.findall(r"(?<!\d)(20\d\d)(?!\d)", s))
    months = {MONTH_WORDS[w] for w in re.findall(r"[a-z]+", s.lower()) if w in MONTH_WORDS}
    return (int(years.pop()), months.pop()) if len(years) == 1 and len(months) == 1 else None


def period_of(sheet, fname):
    p = month_year(sheet)
    if p:
        return p
    m = FILE_MONTH.search(fname)
    return (int(m[2]), MONTH_WORDS[m[1].lower()[:3]]) if m else None


def ps(p):
    return f"{p[0]}-{p[1]:02d}" if p else "unknown"


def is_data_row(r):
    nums = [j for j, v in enumerate(r) if is_num(v) and not yearlike(v)]
    texts = [j for j, v in enumerate(r) if txt(v) and not is_num(v) and month_year(v) is None
             and not FYR.match(txt(v)) and not ASON.match(txt(v))]
    return bool(nums and texts and texts[0] <= 3 and texts[0] < min(nums))


def find_parts(rows):
    marks = []
    for i, r in enumerate(rows):
        for j, v in enumerate(r[:6]):
            m = PART.match(txt(v))
            if not m:
                continue
            title = txt(m[2])
            if not title:
                rest = [txt(x) for x in r[j + 1:] if txt(x)]
                if rest:
                    title = rest[0]
                elif i + 1 < len(rows):
                    nxt = [txt(x) for x in rows[i + 1] if txt(x)]
                    title = nxt[0] if nxt and not PART.match(nxt[0]) else ""
            marks.append((i, m[1].upper(), title))
            break
    return marks


def analyze_part(rows, merged, start, end, pid, title):
    data = [i for i in range(start + 1, end) if is_data_row(rows[i])]
    first = data[0] if data else None
    hdr_end = first if first is not None else min(end, start + 13)
    hdr = list(range(start, hdr_end))
    cells = [(i, j, txt(rows[i][j])) for i in hdr for j in range(len(rows[i])) if txt(rows[i][j])]
    fy = sorted({COL(j + 1) for _, j, t in cells if FYR.match(t)}, key=lambda c: (len(c), c))
    ason = sorted({COL(j + 1) for _, j, t in cells if ASON.match(t)}, key=lambda c: (len(c), c))
    full = sum(1 for _, _, t in cells if month_year(t) and not FYR.match(t) and not ASON.match(t))
    yr = sum(1 for _, _, t in cells if re.fullmatch(r"20\d\d", t))
    mo = sum(1 for _, _, t in cells if t.lower() in MONTH_WORDS)
    numrow = ""
    for i in hdr:
        cs = [(j, txt(rows[i][j])) for j in range(len(rows[i])) if txt(rows[i][j])]
        if len(cs) >= 3 and all(re.fullmatch(r"\d{1,2}", t) for _, t in cs):
            lo, hi = cs[0][0], cs[-1][0]
            toks = {j: t for j, t in cs}
            numrow = f"r{i + 1} {COL(lo + 1)}:{COL(hi + 1)}[" + ",".join(toks.get(j, "_") for j in range(lo, hi + 1)) + "]"
            break
    units = sorted({u.lower() for _, _, t in cells for u in UNITS.findall(t)})
    lab, met = set(), set()
    for i in data[:3]:
        nj = [j for j, v in enumerate(rows[i]) if is_num(v) and not yearlike(v)]
        met |= set(nj)
        lab |= {j for j, v in enumerate(rows[i]) if txt(v) and not is_num(v) and j < min(nj)}
    labc = ",".join(COL(j + 1) for j in sorted(lab))
    metc = f"{COL(min(met) + 1)}:{COL(max(met) + 1)}({len(met)})" if met else ""
    mg_hdr = [r_ for r_ in merged if start <= r_[0] - 1 < hdr_end]
    mg_all = [r_ for r_ in merged if r_[0] - 1 < end and r_[1] - 1 >= start]
    flags = []
    if fy and fy[0] != "C":
        flags.append(f"fy_not_at_C({','.join(fy)})")
    if not fy and not ason:
        flags.append("no_FY_or_AsOn_header")
    if fy and ason:
        flags.append("fy_and_as_on")
    if not numrow:
        flags.append("no_numbering_row")
    if not units:
        flags.append("no_unit_words")
    if first is None:
        flags.append("no_data_row_found")
    if len(fy) == 1:
        flags.append("single_fy_cell")
    sig = (f"HR{len(hdr)}|FY@{','.join(fy) or '-'}|ASON@{','.join(ason) or '-'}|T{full}/{yr}/{mo}"
           f"|NUM@{numrow.split(' ', 1)[1] if numrow else '-'}|LAB@{labc or '-'}|MET@{metc or '-'}")
    drows = []
    for i in data[:3]:
        r = rows[i]
        label = next((txt(v) for v in r if txt(v) and not is_num(v)), "")
        drows.append((i + 1, short(label, 40), ",".join(COL(j + 1) for j, v in enumerate(r) if is_num(v) and not yearlike(v))))
    return {"part_id": pid, "part_title": title, "marker_row": start + 1, "end_row": end, "hdr": hdr, "cells": cells,
            "fy": fy, "ason": ason, "month_cells": f"{full}/{yr}/{mo}", "numrow": numrow, "units": units, "labc": labc,
            "metc": metc, "n_data": len(data), "first_data": (first + 1) if first is not None else "",
            "first_label": drows[0][1] if drows else "", "drows": drows, "mg_hdr": [x[2] for x in mg_hdr],
            "mg_all": len(mg_all), "flags": flags, "sig": sig, "rows": rows}


def main():
    focus = set()
    for a in sys.argv[1:]:
        try:
            y, m = a.split("-")
            focus.add((int(y), int(m)))
        except ValueError:
            raise SystemExit(f"Bad period '{a}'. Use YYYY-MM, e.g. 2022-09")
    focus = focus or DEFAULT_FOCUS
    files = sorted(p for p in FOLDER.glob("*") if p.suffix.lower() in (".xlsx", ".xlsm") and not p.name.startswith("~$"))
    if not files:
        raise SystemExit(f"No workbooks found in {FOLDER}")
    recs = []
    for path in files:
        try:
            wb = openpyxl.load_workbook(path, data_only=True)  # full mode (merged ranges); never saved
        except Exception as exc:
            recs.append({"file": path.name, "sheet": "", "period": None, "error": f"{type(exc).__name__}: {exc}", "parts": []})
            continue
        try:
            for ws in wb.worksheets:
                rows = [tuple(r[:40]) for r in ws.iter_rows(values_only=True)]
                while rows and not any(txt(v) for v in rows[-1]):
                    rows.pop()
                merged = [(g.min_row, g.max_row, str(g)) for g in ws.merged_cells.ranges]
                marks = find_parts(rows) or [(0, "(none)", "")]
                parts = []
                for k, (i, pid, title) in enumerate(marks):
                    end = marks[k + 1][0] if k + 1 < len(marks) else len(rows)
                    parts.append(analyze_part(rows, merged, i, end, pid, title))
                recs.append({"file": path.name, "sheet": ws.title, "period": period_of(ws.title, path.name), "error": "",
                             "dims": f"{len(rows)}x{max((len(r) for r in rows), default=0)}", "n_merged": len(merged),
                             "n_sheets": len(wb.worksheets), "parts": parts})
        finally:
            wb.close()
    recs.sort(key=lambda r: (r["period"] or (9999, 0), r["file"]))

    sig_id, sig_first = {}, {}
    for r in recs:
        for p in r["parts"]:
            key = (p["part_id"], p["sig"])
            if key not in sig_id:
                sig_id[key] = f"G{len(sig_id) + 1}"
                sig_first[key] = ps(r["period"])
            p["sig_id"] = sig_id[key]

    print(f"RBI LAYOUT DIAGNOSTIC (read-only) - {len(files)} workbooks, {sum(1 for r in recs if r['error'])} unreadable")
    print("\n[1] Per workbook: part -> layout-signature id (same id = identical structure)")
    for r in recs:
        if r["error"]:
            print(f"  {r['file'][:30]}: ERROR {safe(r['error'])}")
            continue
        print(f"  {ps(r['period'])} {r['file'][:22]:22} {r['dims']:>7} merged={r['n_merged']:<3} "
              + " ".join(f"{p['part_id']}:{p['sig_id']}" for p in r["parts"]))
    print("\n[2] Signature legend (T = month-year cells / year-only cells / month-only cells in header)")
    for (pid, sig), gid in sig_id.items():
        members = [ps(r["period"]) for r in recs for p in r["parts"] if p["sig_id"] == gid]
        print(f"  {gid} Part {pid} x{len(members)} [{members[0]}..{members[-1]}] {sig}")
    print("\n[3] Generation timeline per part (consecutive runs of the same signature)")
    by_part = defaultdict(list)
    for r in recs:
        for p in r["parts"]:
            by_part[p["part_id"]].append((ps(r["period"]), p["sig_id"]))
    for pid, seq in sorted(by_part.items()):
        runs = []
        for per, g in seq:
            if runs and runs[-1][2] == g:
                runs[-1][1] = per
            else:
                runs.append([per, per, g])
        print(f"  Part {pid}: " + " -> ".join(f"{a}..{b} {g}" for a, b, g in runs))
    print("\n[4] Part titles seen (variants and period ranges)")
    titles = defaultdict(list)
    for r in recs:
        for p in r["parts"]:
            titles[(p["part_id"], p["part_title"])].append(ps(r["period"]))
    for (pid, t), per in sorted(titles.items()):
        print(f"  Part {pid}: '{short(t, 70)}' x{len(per)} [{per[0]}..{per[-1]}]")
    print("\n[5] Parts per workbook")
    for k, c in Counter(",".join(p["part_id"] for p in r["parts"]) for r in recs if not r["error"]).most_common():
        print(f"  [{k}] in {c} workbook(s)")
    print("\n[6] Flag counts")
    for k, c in Counter(f.split("(")[0] for r in recs for p in r["parts"] for f in p["flags"]).most_common():
        print(f"  {k}: {c}")

    print("\n[7] DETAIL for " + ", ".join(sorted(ps(x) for x in focus)) + " (structure only; no cell values)")
    for r in recs:
        if r["period"] not in focus or r["error"]:
            continue
        print(f"\n=== {ps(r['period'])} | {r['file'][:34]} | sheet '{safe(r['sheet'])}' | {r['dims']} | merged ranges: {r['n_merged']}")
        for p in r["parts"]:
            print(f"-- PART {p['part_id']} [{p['sig_id']}] marker row {p['marker_row']}, rows {p['marker_row']}-{p['end_row']}: '{short(p['part_title'], 60)}'")
            print(f"   units: {', '.join(p['units']) or 'none found'} | numbering: {p['numrow'] or 'none'} | flags: {', '.join(p['flags']) or '-'}")
            print(f"   merged in header: {', '.join(p['mg_hdr'][:12]) or 'none'}" + (f" (+{len(p['mg_hdr']) - 12} more)" if len(p["mg_hdr"]) > 12 else "")
                  + f" | merged overlapping part: {p['mg_all']}")
            for i in p["hdr"][:10]:
                cs = [(j, txt(p["rows"][i][j])) for j in range(len(p["rows"][i])) if txt(p["rows"][i][j])]
                if cs:
                    print(f"   r{i + 1}: " + " ".join(f"{COL(j + 1)}[{short(t, 22)}]" for j, t in cs[:12]) + (" ..." if len(cs) > 12 else ""))
            for rn, label, cols in p["drows"]:
                print(f"   data r{rn}: label '{label}' numeric cols {cols}")
            print(f"   data rows (estimate): {p['n_data']}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fields = ["period", "file", "sheet", "dims", "n_merged_sheet", "part_id", "part_title", "marker_row", "part_end_row",
              "header_rows", "fy_cols", "as_on_cols", "month_cells_full_year_month", "numbering_row", "units_found",
              "label_cols", "metric_cols", "data_rows_est", "first_data_row", "first_data_label", "merged_in_header",
              "merged_in_part", "sig_id", "signature", "flags", "is_focus", "error"]
    with OUT.open("w", newline="", encoding="utf-8-sig") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for r in recs:
            if r["error"]:
                w.writerow({"period": "", "file": r["file"], "error": r["error"]})
                continue
            for p in r["parts"]:
                w.writerow({"period": ps(r["period"]), "file": r["file"], "sheet": r["sheet"], "dims": r["dims"],
                            "n_merged_sheet": r["n_merged"], "part_id": p["part_id"], "part_title": p["part_title"],
                            "marker_row": p["marker_row"], "part_end_row": p["end_row"],
                            "header_rows": f"{p['hdr'][0] + 1}-{p['hdr'][-1] + 1}" if p["hdr"] else "",
                            "fy_cols": ",".join(p["fy"]), "as_on_cols": ",".join(p["ason"]),
                            "month_cells_full_year_month": p["month_cells"], "numbering_row": p["numrow"],
                            "units_found": ";".join(p["units"]), "label_cols": p["labc"], "metric_cols": p["metc"],
                            "data_rows_est": p["n_data"], "first_data_row": p["first_data"], "first_data_label": p["first_label"],
                            "merged_in_header": ";".join(p["mg_hdr"][:12]), "merged_in_part": p["mg_all"], "sig_id": p["sig_id"],
                            "signature": p["sig"], "flags": ";".join(p["flags"]),
                            "is_focus": "TRUE" if r["period"] in focus else "FALSE", "error": ""})
    print(f"\nSaved: {OUT}")


main()