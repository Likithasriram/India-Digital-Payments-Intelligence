"""Read-only Dashboard 09 reconciliation from frozen artifacts to Power BI inputs."""

import argparse
import csv
import getpass
import json
import os
import warnings
from collections import Counter, defaultdict
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP, localcontext
from pathlib import Path

import mysql.connector
import openpyxl

import import_dashboard09_ml_v1 as release
from npci_monthly_import import DATASETS, metric_cells


REPORT = Path(__file__).resolve().parent / "outputs/audit/powerbi_ml_reconciliation.md"
VOLUME, VALUE = "TRANSACTION_VOLUME", "TRANSACTION_VALUE"
KINDS = ("ACTUAL", "HOLDOUT", "FUTURE")
PERIODS = dict(zip(KINDS, (release.BASE.MONTHS, release.BASE.HOLDOUT, release.FUTURE.TARGETS)))
KEYS = {
    "month": ("month_key",),
    "series": ("series_key",),
    "evaluation": ("series_key", "evaluation_scope", "model_name"),
    "monthly": ("series_key", "month_key", "record_type"),
    "monthly_interval": ("series_key", "month_key", "record_type"),
    "anomaly_month": ("series_key", "month_key"),
}
TARGETS = (
    ("Forecast volume (Cr transactions)", Decimal("30300.03")),
    ("Forecast value (Lakh Cr)", Decimal("462.18")),
    ("Forecast volume growth (%)", Decimal("20.71")),
    ("Forecast value growth (%)", Decimal("17.97")),
    ("Historical detected anomalies", 10),
)
SCENARIOS = (
    # Label, FY, month, channel, and expected month / actual / holdout / future row counts.
    ("All months and channels", None, None, None, (72, 360, 72, 72)),
    ("FY 2021-22", "2021-22", None, None, (12, 72, 0, 0)),
    ("FY 2025-26", "2025-26", None, None, (12, 72, 72, 0)),
    ("FY 2026-27", "2026-27", None, None, (12, 0, 0, 72)),
    ("March 2026", "2025-26", "2026-03", None, (1, 6, 6, 0)),
    ("April 2026", "2026-27", "2026-04", None, (1, 0, 0, 6)),
    ("FY 2026-27 / UPI", "2026-27", None, "UPI", (12, 0, 0, 24)),
    ("April 2026 / IMPS", "2026-27", "2026-04", "IMPS", (1, 0, 0, 2)),
    ("March 2027 / NETC", "2026-27", "2027-03", "NETC", (1, 0, 0, 2)),
    ("FY 2026-27 / March 2026 (empty)", "2026-27", "2026-03", None, (0, 0, 0, 0)),
)
SOURCE_FOLDERS = {"UPI": "NPCI_UPI_Historical", "IMPS": "NPCI_IMPS", "NETC": "NPCI_NETC"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def select(row, fields):
    return {field: row[field] for field in fields.split()}


def check_workbooks():
    checked = 0
    for product, path in DATASETS.items():
        with path.open(encoding="utf-8-sig", newline="") as handle:
            groups = defaultdict(list)
            for record in csv.DictReader(handle):
                groups[record["source_file"], record["source_sheet"]].append(record)
        for (file, sheet), records in groups.items():
            source = path.parents[2] / SOURCE_FOLDERS[product] / file
            book = openpyxl.load_workbook(source, read_only=True, data_only=True)
            try:
                ws = book[sheet]
                ws.reset_dimensions()
                rows = list(ws.iter_rows(max_col=40, values_only=True))
            finally:
                book.close()
            headers = [[" ".join(str(v).split()) if v is not None else "" for v in row] for row in rows[:15]]
            header = next((h for h in headers if next((v for v in h if v), "").lower() == "month"), None)
            require(header is not None, f"Month header missing in {file}/{sheet}")
            month_col = next(i for i, label in enumerate(header) if label.lower() == "month")
            for record in records:
                row_no = int(record["source_row"])
                row = rows[row_no - 1]
                month = row[month_col]
                raw_month = month.isoformat() if isinstance(month, (date, datetime)) else str(month)
                require(raw_month == record["month_label_raw"], f"Workbook month differs in {file}/{sheet}/{row_no}")
                for metric, label, _, _, _, raw_col, _ in metric_cells(product, record):
                    if metric not in ("TXN_VOLUME", "TXN_VALUE"):
                        continue
                    require(header.count(label) == 1, f"Ambiguous {metric} header in {file}/{sheet}")
                    raw = row[header.index(label)]
                    require(raw is not None and Decimal(str(raw).strip().replace(",", ""))
                            == Decimal(record[raw_col].strip().replace(",", "")),
                            f"Workbook {metric} differs in {file}/{sheet}/{row_no}")
                    checked += 1
    require(checked == 360, f"Expected 360 workbook cells, read {checked}")
    return checked


def expected_views(payload, provenance):
    tables = {
        name: [dict(zip(release.TABLES[name].split(), row)) for row in rows]
        for name, rows in payload.items()
    }
    sha = release.digest({"provenance": provenance,
                          "rows": {k: sorted(v, key=release.canonical) for k, v in payload.items()}})
    views = {name: [] for name in KEYS}
    series = {}
    for row in tables["dpa_ml_series_v1"]:
        series[row["series_key"]] = entry = {
            **row, "model_version": provenance["registry_sha256"], "release_sha256": sha,
            "source_system": "LIVE_MYSQL", "provenance": release.canonical(provenance),
        }
        views["series"].append(entry)

    def metadata(key):
        return select(series[key], "channel_key metric_key unit model_version")

    for month in (*release.BASE.MONTHS, *release.FUTURE.TARGETS):
        start = month.year - (month.month < 4)
        views["month"].append(dict(month_key=month, calendar_year=month.year, calendar_month=month.month,
                                  fiscal_year_start=start, fiscal_year=f"{start}-{(start + 1) % 100:02}",
                                  fiscal_month_number=(month.month - 4) % 12 + 1))
    for row in tables["dpa_ml_evaluation_v1"]:
        key = row["series_key"]
        count = row["interval_count"]
        views["evaluation"].append({
            **row, **metadata(key), "is_selected_model": row["model_name"] == series[key]["selected_model"],
            "is_complete": row["expected_forecasts"] == row["valid_forecasts"],
            **{f"interval_coverage_{n}_pct": Decimal(100) * row[f"hits_{n}"] / count if count else None
               for n in (80, 95)},
        })
    for row in tables["dpa_ml_monthly_v1"]:
        key = row["series_key"]
        shared = {**select(row, "series_key month_key record_type forecast_origin forecast_horizon"),
                  **metadata(key), "model_name": series[key]["selected_model"] if row["record_type"] != "ACTUAL" else None}
        views["monthly"].append({
            **shared, **select(row, "point_value forecast_status fit_converged source_artifact source_file source_sheet"),
            "release_sha256": sha,
        })
        if row["record_type"] != "ACTUAL":
            views["monthly_interval"].append({
                **shared, **select(row, "lower_80 upper_80 lower_95 upper_95 interval_method calibration_n"),
            })
    grouped = defaultdict(list)
    for row in tables["dpa_ml_anomaly_v1"]:
        grouped[row["series_key"], row["month_key"]].append(row)
    for (key, month), methods in sorted(grouped.items()):
        decided = [m for m in methods if m["status"] in ("FLAGGED", "WITHIN_THRESHOLD")]
        views["anomaly_month"].append(dict(
            series_key=key, month_key=month, **metadata(key), temporal_partition=methods[0]["temporal_partition"],
            methods_expected=len(methods), methods_scored=sum(m["anomaly_score"] is not None for m in methods),
            methods_decided=len(decided), event_flag=int(any(m["status"] == "FLAGGED" for m in decided)) if decided else None,
        ))
    return views


def identity(row, columns):
    return tuple(row[col] for col in columns)


def indexed(rows, columns):
    result = {identity(row, columns): row for row in rows}
    require(len(result) == len(rows), f"Duplicate records at grain {', '.join(columns)}")
    return result


def validate_grains(views):
    for name, rows in views.items():
        indexed(rows, KEYS[name])
    series = {r["series_key"]: (r["channel_key"], r["metric_key"], r["unit"]) for r in views["series"]}
    require(series == release.BASE.SERIES, "Unexpected channels, metrics or units")
    points = indexed(views["monthly"], KEYS["monthly"])
    expected = {(key, month, kind) for key in series for kind, months in PERIODS.items() for month in months}
    require(points.keys() == expected, "Actual, holdout or future series-month grid mismatch")
    for (key, month, kind), row in points.items():
        require(identity(row, ("channel_key", "metric_key", "unit")) == series[key],
                f"Incorrect point units or series metadata for {key}/{month}/{kind}")
        require(row["point_value"] is not None, f"Missing point for {key}/{month}/{kind}")
        if kind == "ACTUAL":
            require(row["forecast_origin"] is None and row["forecast_horizon"] is None
                    and row["source_file"] and row["source_sheet"], f"Invalid actual lineage for {key}/{month}")
        else:
            origin = release.BASE.TRAIN[-1] if kind == "HOLDOUT" else release.BASE.MONTHS[-1]
            horizon = (month.year - origin.year) * 12 + month.month - origin.month
            require(row["forecast_origin"] == origin and row["forecast_horizon"] == horizon and 1 <= horizon <= 12,
                    f"Invalid forecast origin or horizon for {key}/{month}/{kind}")
    intervals = indexed(views["monthly_interval"], KEYS["monthly_interval"])
    require(intervals.keys() == {key for key in expected if key[2] != "ACTUAL"}, "Interval grid mismatch")
    for key, row in intervals.items():
        point = points[key]["point_value"]
        lo80, hi80, lo95, hi95 = identity(row, ("lower_80", "upper_80", "lower_95", "upper_95"))
        for lo, hi in ((lo80, hi80), (lo95, hi95)):
            require((lo is None and hi is None) or (lo is not None and hi is not None and lo <= point <= hi and lo < hi),
                    f"Partial, inverted or non-containing interval for {key}")
        require(lo95 is None or (lo80 is not None and lo95 <= lo80 <= hi80 <= hi95),
                f"Non-nested intervals for {key}")
    for kind, count80, count95 in (("HOLDOUT", 48, 48), ("FUTURE", 72, 48)):
        rows = [row for key, row in intervals.items() if key[2] == kind]
        require((sum(r["lower_80"] is not None for r in rows), sum(r["lower_95"] is not None for r in rows))
                == (count80, count95), f"Unexpected interval support for {kind}")


def total(rows, kind, metric):
    values = [row["point_value"] for row in rows if row["record_type"] == kind and row["metric_key"] == metric]
    return sum(values, Decimal(0)) if values and all(v is not None for v in values) else None


def scenario(views, fy=None, month=None, channel=None):
    dates = {r["month_key"] for r in views["month"] if (fy is None or r["fiscal_year"] == fy)
             and (month is None or r["month_key"].strftime("%Y-%m") == month)}
    keys = {r["series_key"] for r in views["series"] if channel is None or r["channel_key"] == channel}

    def filtered(name):
        return [r for r in views[name] if r["series_key"] in keys and r["month_key"] in dates]

    points = filtered("monthly")
    intervals = filtered("monthly_interval")
    anomalies = filtered("anomaly_month")
    decided = [r["event_flag"] for r in anomalies if r["event_flag"] is not None]
    counts = Counter(r["record_type"] for r in points)
    interval_counts = tuple(sum(r["record_type"] == kind and r[f"lower_{level}"] is not None for r in intervals)
                            for kind in KINDS[1:] for level in (80, 95))
    evaluations = sum(r["series_key"] in keys and r["evaluation_scope"] == "HOLDOUT" and r["is_selected_model"]
                      for r in views["evaluation"])
    return (len(dates), *(counts[k] for k in KINDS),
            *(total(points, k, m) for k in KINDS for m in (VOLUME, VALUE)),
            sum(decided) if decided else None, len(anomalies), interval_counts, evaluations)


def kpis(views):
    baseline = scenario(views, "2025-26")[4:6]
    future = scenario(views, "2026-27")[8:10]
    return (*(value / scale if value is not None else None for value, scale in zip(future, (10, 100_000))),
            *(100 * (value / prior - 1) if value is not None and prior else None
              for value, prior in zip(future, baseline)), scenario(views)[10])


def rounded(value):
    return Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def equal_value(column, expected, actual):
    if expected is None or actual is None:
        return expected is actual
    if column in (*release.JSON_COLUMNS, "provenance"):
        return json.loads(expected) == json.loads(actual)
    if column in ("interval_coverage_80_pct", "interval_coverage_95_pct"):
        # MySQL division scale depends on the session's div_precision_increment.
        return abs(expected - actual) <= Decimal("0.0001")
    return expected == actual


def compare_rows(expected, actual, columns):
    want, got = indexed(expected, columns), indexed(actual, columns)
    issues = []
    for key in sorted(want.keys() - got.keys()):
        issues.append(f"Missing {key}")
    for key in sorted(got.keys() - want.keys()):
        issues.append(f"Unexpected {key}")
    for key in sorted(want.keys() & got.keys()):
        for field, value in want[key].items():
            if not equal_value(field, value, got[key][field]):
                    if field in (*release.JSON_COLUMNS, "provenance"):
                        issues.append(f"{key}: {field} differs")
                    else:
                        issues.append(f"{key}: {field} expected {value!s}, observed {got[key][field]!s}")
    return issues


def run_live(args, expected, history):
    password = os.getenv("MYSQL_PASSWORD")
    if args.prompt_password:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
    results, actual = {}, {}
    with mysql.connector.connect(host=args.host, port=args.port, user=args.user, password=password,
                                 database="india_digital_payments_db", connection_timeout=10) as connection:
        connection.start_transaction(consistent_snapshot=True, readonly=True, isolation_level="REPEATABLE READ")
        with connection.cursor() as cursor:
            try:
                live_history = release.read_live_history(cursor)
                missing = sum((Counter(history) - Counter(live_history)).values())
                extra = sum((Counter(live_history) - Counter(history)).values())
                issues = [f"{missing} missing and {extra} unexpected or changed rows"] if missing or extra else []
                results[release.VIEW] = len(live_history), issues
            except mysql.connector.Error as error:
                results[release.VIEW] = None, [f"MySQL error {error.errno}"]
        with connection.cursor(dictionary=True) as cursor:
            for name, rows in expected.items():
                view = f"vw_dpa_ml_{name}_v1"
                try:
                    cursor.execute(f"SELECT * FROM {view}")
                    actual[name] = cursor.fetchall()
                    wanted_columns = set(rows[0])
                    require(set(cursor.column_names) == wanted_columns, "Column inventory differs")
                    issues = compare_rows(rows, actual[name], KEYS[name])
                    results[view] = len(actual[name]), issues
                except (mysql.connector.Error, ValueError, TypeError, KeyError) as error:
                    detail = f"MySQL error {error.errno}" if isinstance(error, mysql.connector.Error) else str(error)
                    results[view] = None, [detail]
                    actual.pop(name, None)
    return results, actual


def table(lines, headers, rows):
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join("---" for _ in headers) + " |")
    for row in rows:
        cells = [str(value).replace("|", r"\|").replace("\n", " ") for value in row]
        lines.append("| " + " | ".join(cells) + " |")
    lines.append("")


def display(value):
    return "Blank" if value is None else f"{rounded(value):,.2f}"


def render(expected, source_checks, live, actual, live_issue):
    lines = [
        "# Dashboard 09 — Future of Payments reconciliation", "",
        "## Validation scope", "",
        "Offline checks use the original frozen ML registry, predictions, forecasts, diagnostics and anomaly files, "
        "plus the original NPCI historical workbooks and reconciled extracts. "
        "Live checks compare every column and business key in the six reporting views and reconcile the upstream NPCI view "
        "in one read-only MySQL transaction.", "",
        "**Power BI visual validation: UNVERIFIED.** No Power BI visuals, model relationships, slicer interactions, "
        "display formatting or measures were observed. The filter table gives expected results for comparison.", "",
        "## Source and database checks", "",
    ]
    table(lines, ("Offline check", "Result", "Detail"), source_checks)
    if live_issue:
        lines.extend((f"**Live MySQL: UNVERIFIED.** {live_issue}", ""))
    inventory = {release.VIEW: 360, **{f"vw_dpa_ml_{name}_v1": len(rows) for name, rows in expected.items()}}
    for name, count in zip(KEYS, (72, 6, 60, 504, 144, 360)):
        inventory.setdefault(f"vw_dpa_ml_{name}_v1", count)
    db_rows = []
    for name, count in inventory.items():
        if name in live:
            seen, issues = live[name]
            detail = f"{len(issues)} discrepancy entries. " + "; ".join(issues[:5]) if issues else ""
            db_rows.append((name, count, seen if seen is not None else "—", "FAIL" if issues else "PASS", detail))
        else:
            db_rows.append((name, count, "—", "UNVERIFIED", ""))
    table(lines, ("MySQL view", "Expected rows", "Observed rows", "Database result", "Discrepancies"), db_rows)
    if not expected:
        return lines, False, False

    def actual_result(fn):
        if actual.keys() != expected.keys():
            return None
        return fn(actual)

    lines.extend(("## Headline KPI reconciliation", "",
                  "Volume is converted from million transactions to crore by dividing by 10. Value is converted "
                  "from crore to lakh crore by dividing by 100,000. Growth compares the FY 2026-27 forecast against "
                  "FY 2025-26 actuals using unrounded totals. Anomalies count distinct flagged series-months.", ""))
    offline_kpis = kpis(expected)
    live_kpis = actual_result(kpis)
    kpi_rows = []
    for i, ((label, target), observed) in enumerate(zip(TARGETS, offline_kpis)):
        fmt = display if i < 4 else str
        want = rounded(observed) == target
        db = "UNVERIFIED" if live_kpis is None else (
            "PASS" if live_kpis[i] is not None and rounded(live_kpis[i]) == target else "FAIL")
        kpi_rows.append((label, fmt(target), fmt(observed), "PASS" if want else "FAIL",
                         "—" if live_kpis is None else fmt(live_kpis[i]), db, "UNVERIFIED"))
    table(lines, ("Card", "Target", "Offline", "Result", "Database", "Database result", "Power BI"), kpi_rows)

    lines.extend(("## Coverage and selected models", ""))
    table(lines, ("Population", "First month", "Last month", "Rows", "Missing points", "80% / 95% bounds available"),
          [(kind, f"{months[0]:%Y-%m}", f"{months[-1]:%Y-%m}",
            sum(r["record_type"] == kind for r in expected["monthly"]),
            sum(r["record_type"] == kind and r["point_value"] is None for r in expected["monthly"]),
            "—" if kind == "ACTUAL" else " / ".join(
                f"{sum(r['record_type'] == kind and r[f'lower_{level}'] is not None for r in expected['monthly_interval'])}/72"
                for level in (80, 95))) for kind, months in PERIODS.items()])
    table(lines, ("Channel", "Metric", "Selected model", "Holdout WAPE (%)", "Holdout RMSE", "RMSE unit", "Power BI"),
          [(r["channel_key"], r["metric_key"], r["model_name"], display(r["wape_pct"]), display(r["rmse"]),
            r["unit"], "UNVERIFIED") for r in expected["evaluation"]
           if r["evaluation_scope"] == "HOLDOUT" and r["is_selected_model"]])
    counts = Counter(row["event_flag"] for row in expected["anomaly_month"])
    lines.extend((f"Anomaly coverage across 360 observed series-months: {counts[1]} flagged, {counts[0]} decided normal "
                  f"and {counts[None]} undecided (blank). Bounds are monthly and non-additive. "
                  "Missing interval pairs stay blank. Evaluation scores describe whole windows.", ""))

    lines.extend(("## Representative filter expectations", "",
                  "Point volumes are in millions of transactions and values are in crore. Each pair is volume / value. "
                  "Point rows are actual / holdout / future. Bound counts are holdout 80% / 95% then future 80% / 95%. "
                  "The anomaly column shows flagged events and observed series-months. Selected holdout evaluations "
                  "respond to channel but stay independent of the date filters.", ""))
    scenario_rows = []
    for label, fy, month, channel, _ in SCENARIOS:
        filters = fy, month, channel
        data = scenario(expected, *filters)
        db = actual_result(lambda views: scenario(views, *filters))
        scenario_rows.append((label, data[0], " / ".join(map(str, data[1:4])),
                              *(" / ".join(map(display, data[i:i+2])) for i in (4, 6, 8)),
                              f"{data[10] if data[10] is not None else 'Blank'} / {data[11]}",
                              " / ".join(map(str, data[12])), data[13],
                              "UNVERIFIED" if db is None else ("PASS" if db == data else "FAIL"), "UNVERIFIED"))
    table(lines, ("Filters", "Months", "Point rows", "Actual totals", "Holdout totals", "Future totals",
                  "Flags / observed", "Bound counts", "Selected evaluations", "Database", "Power BI"), scenario_rows)
    lines.extend(("## Interpretation and leakage checks", "",
                  "Training and model selection use data through March 2025. The original holdout spans April 2025 "
                  "through March 2026. The final refit uses observed history through March 2026 and forecasts April 2026 "
                  "through March 2027. Frozen artifact hashes, training-only backtest windows, saved origins, source actual "
                  "matches and refit history hashes were checked. This reconciles recorded provenance and temporal boundaries "
                  "without retraining the models. Actual and holdout points are reported separately for overlapping months.", "",
                  "The anomaly flags are unconfirmed statistical signals. An undecided anomaly month remains blank.", ""))
    return lines, all(r[3] == "PASS" for r in kpi_rows), (
        any(r[5] == "FAIL" for r in kpi_rows) or any(r[-2] == "FAIL" for r in scenario_rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Read the installed MySQL reporting views")
    parser.add_argument("--prompt-password", action="store_true", help="Run live validation with hidden password entry")
    parser.add_argument("--host", default=os.getenv("MYSQL_HOST", "127.0.0.1"))
    parser.add_argument("--port", type=int, default=os.getenv("MYSQL_PORT", "3306"))
    parser.add_argument("--user", default=os.getenv("MYSQL_USER", "root"))
    args = parser.parse_args()
    with localcontext() as context:
        context.prec = 50
        return audit(args)


def audit(args):
    checks, live, actual, expected = [], {}, {}, {}
    live_issue = "Live validation was not requested."
    try:
        cells = check_workbooks()
        checks.append(("Original NPCI workbooks", "PASS", f"{cells} volume and value cells match the extracts."))
        # Release helpers use the original training/metrics decimal context.
        with localcontext() as context:
            context.prec = 28
            artifacts = release.load_artifacts()
            checks.append(("Frozen ML files and model metrics", "PASS", "Manifest hashes and saved predictions reconcile."))
            history = release.snapshot_history()
            payload, provenance = release.build_payload(artifacts, history)
        checks.append(("NPCI history and temporal provenance", "PASS",
                       "360 source actuals; raw-to-normalized units, training and refit hashes, and holdout windows reconcile."))
        reference = expected_views(payload, provenance)
        validate_grains(reference)
        checks.append(("Grain, missingness and bounds", "PASS", "Exact point grid; no duplicate keys; supported bounds are paired and nested."))
        for label, fy, month, channel, counts in SCENARIOS:
            result = scenario(reference, fy, month, channel)
            require(result[:4] == counts and result[13] == (2 if channel else 6),
                    f"Offline filter row counts differ for {label}")
        checks.append(("Representative filter expectations", "PASS",
                       "Ten date/channel scenarios match expected point counts and date-independent evaluation counts."))
        expected = reference
    except (OSError, ValueError, TypeError, KeyError, ArithmeticError) as error:
        checks.append(("Source reconciliation", "FAIL", str(error)))
    if args.live or args.prompt_password:
        live_issue = ""
        if expected:
            try:
                live, actual = run_live(args, expected, history)
            except (mysql.connector.Error, EOFError, getpass.GetPassWarning) as error:
                if isinstance(error, mysql.connector.Error) and error.errno == 1045:
                    live_issue = "MySQL rejected authentication (error 1045). Run with an authorized account and --prompt-password."
                elif isinstance(error, mysql.connector.Error):
                    live_issue = f"Read-only validation could not start (MySQL error {error.errno})."
                else:
                    live_issue = "An interactive terminal is required for hidden password entry."
        else:
            live_issue = "The offline reference failed."
    lines, headline_ok, db_calculations_failed = render(expected, checks, live, actual, live_issue)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    offline_ok = bool(expected) and headline_ok
    db_failed = db_calculations_failed or any(issues for _, issues in live.values())
    live_status = "FAIL" if db_failed else "PASS" if live else "UNVERIFIED"
    print(f"Offline reference and KPI checks: {'PASS' if offline_ok else 'FAIL'}")
    print(f"Live MySQL row reconciliation: {live_status}")
    print("Power BI visuals and slicer interactions: UNVERIFIED")
    print(REPORT)
    return int(not offline_ok or db_failed or ((args.live or args.prompt_password) and not live))


if __name__ == "__main__":
    raise SystemExit(main())
