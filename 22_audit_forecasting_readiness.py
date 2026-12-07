"""Audit the NPCI forecasting snapshot and MySQL views without fitting models."""

import argparse
import csv
import getpass
import os
import warnings
from collections import Counter, defaultdict
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from zipfile import BadZipFile

import mysql.connector
import numpy as np
from openpyxl import load_workbook

from npci_monthly_import import DATASETS, DB_NAME, EXPECTED_PERIODS, decimal_value, metric_cells


ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "outputs/audit/forecasting_readiness_audit.md"
MONTHS = tuple(map(date.fromisoformat, EXPECTED_PERIODS))
HOLDOUT = MONTHS[48:]
SOURCES = {"UPI": "NPCI_UPI_Historical", "IMPS": "NPCI_IMPS", "NETC": "NPCI_NETC"}
METRICS = {"TXN_VOLUME": ("TRANSACTION_VOLUME", "million"),
           "TXN_VALUE": ("TRANSACTION_VALUE", "crore")}
COMMON_HEADERS = dict(zip(METRICS, ("Volume (In Mn.)", "Value (In Cr.)")))
NETC_HEADERS = dict(zip(METRICS, ("NETC Volume (Toll + Parking) (In Mn.) MTD", "Amount (In Cr) MTD")))
GUARD = "OBSERVED_ACTUAL_WITH_NO_FUTURE_DERIVED_FEATURES"
FORECAST_COLUMNS = (
    "source_system", "channel_key", "month_key", "metric_key", "actual_value", "unit", "series_key",
    "source_file", "source_sheet", "is_current_partial", "temporal_partition", "leakage_guard",
)


def partition(month):
    return "HOLDOUT" if month in HOLDOUT else "TRAIN"


def workbook_rows():
    """Enumerate the original monthly cells independently of the cleaned CSVs."""
    rows = []
    for product, folder in SOURCES.items():
        headers = NETC_HEADERS if product == "NETC" else COMMON_HEADERS
        files = sorted((ROOT / folder).glob("*.xlsx"))
        if len(files) != 5:
            raise ValueError(f"{product}: expected five source workbooks, found {len(files)}")
        for path in files:
            workbook = load_workbook(path, read_only=True, data_only=True)
            try:
                sheet = workbook["Product Statistics"]
                sheet.reset_dimensions()
                worksheet = enumerate(sheet.iter_rows(values_only=True), start=1)
                _, header = next((n, cells) for n, cells in worksheet
                                 if n <= 15 and cells and str(cells[0]).strip() == "Month")
                labels = [" ".join(str(value).split()) for value in header]
                columns = {}
                for metric, label in headers.items():
                    if labels.count(label) != 1:
                        raise ValueError(f"{path.name}: expected one {label} header with the stated unit")
                    columns[metric] = labels.index(label)
                for number, cells in worksheet:
                    if not cells or not any(value is not None for value in cells[1:]):
                        continue
                    label = str(cells[0]).strip()
                    month = datetime.strptime(label, "%B-%Y").date()
                    for metric, column in columns.items():
                        cell = cells[column] if column < len(cells) else None
                        value = decimal_value(str(cell)) if cell is not None else None
                        rows.append((product, month, metric, value, METRICS[metric][1],
                                     path.name, sheet.title, number, headers[metric], label))
            finally:
                workbook.close()
    return rows


def cleaned_rows():
    cells, lineage = [], []
    for product, path in DATASETS.items():
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                month = date.fromisoformat(row["period"])
                if row["product"] != product or row["is_current_month_in_progress"] != "FALSE":
                    raise ValueError(f"{path.name}: unexpected product or partial month at {month}")
                for metric, label, basis, raw_unit, unit, raw_col, value_col in metric_cells(product, row):
                    if metric not in METRICS:
                        continue
                    value = decimal_value(row[value_col])
                    raw = (row[raw_col] or "").strip() or None
                    if raw_unit != METRICS[metric][1] or decimal_value(raw) != value:
                        raise ValueError(f"{path.name}: raw units or value disagree at {month} {metric}")
                    file, sheet, number = row["source_file"], row["source_sheet"], int(row["source_row"])
                    month_label = row["month_label_raw"]
                    cells.append((product, month, metric, value, unit, file, sheet, number, label, month_label))
                    lineage.append((*cells[-1], basis, raw_unit, raw,
                                    "VALID" if value is not None else "MISSING", 0))
    return cells, lineage


def compare(label, expected, observed, details):
    wanted, actual = Counter(expected), Counter(observed)
    missing, extra = wanted - actual, actual - wanted
    for kind, mismatches in (("missing or different expected", missing), ("extra or different observed", extra)):
        if mismatches:
            examples = ", ".join(f"{row[:5]!r}" for row in list(mismatches)[:3])
            details.append(f"{label}, {kind} ({mismatches.total()} rows). Examples {examples}.")
    return label, len(expected), len(observed), missing.total(), extra.total(), "FAIL" if missing or extra else "PASS"


def inspect_grid(rows):
    index = defaultdict(list)
    for product, month, metric, value, unit, *_ in rows:
        index[product, metric].append((month, value, unit))
    summaries, series = [], {}
    expected_keys = {(product, metric) for product in SOURCES for metric in METRICS}
    for key in sorted(expected_keys | index.keys()):
        records = index[key]
        counts = Counter(month for month, _, _ in records)
        duplicates = sum(count - 1 for count in counts.values())
        missing = len(set(MONTHS) - counts.keys())
        extra = len(counts.keys() - set(MONTHS))
        nulls = sum(value is None for _, value, _ in records)
        invalid = sum(value is not None and (not value.is_finite() or value <= 0) for _, value, _ in records)
        units = sorted({unit for _, _, unit in records})
        valid = key in expected_keys and not any((duplicates, missing, extra, nulls, invalid)) and units == [METRICS[key[1]][1]]
        summaries.append((" ".join(key), len(records), missing, extra, duplicates, nulls, invalid,
                          ", ".join(units) or "—", "PASS" if valid else "FAIL"))
        if valid:
            series[key] = [value for _, value, _ in sorted(records)]
    return summaries, series


def forecast_rows(cells):
    return [("NPCI", product, month, METRICS[metric][0], value, unit,
             f"NPCI:{product}:{METRICS[metric][0]}", file, sheet, 0, partition(month), GUARD)
            for product, month, metric, value, unit, file, sheet, *_ in cells]


def live_rows(prompt):
    password = os.getenv("MYSQL_PASSWORD")
    if prompt:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("MySQL password (input hidden): ")
    with mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "127.0.0.1"), port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "root"), password=password, database=DB_NAME, connection_timeout=10,
    ) as connection:
        connection.start_transaction(consistent_snapshot=True, readonly=True, isolation_level="REPEATABLE READ")
        with connection.cursor() as cursor:
            cursor.execute("""SELECT product_code, observation_period, metric_code, normalized_value,
                normalized_unit, source_file, source_sheet, source_row, source_metric_label, source_month_label,
                measurement_basis, source_unit, source_value_raw, value_status, is_current_partial
                FROM vw_npci_source_lineage_v1 WHERE metric_code IN ('TXN_VOLUME','TXN_VALUE')""")
            lineage = cursor.fetchall()
            cursor.execute("SELECT * FROM vw_dpa_forecast_monthly_v1")
            columns = tuple(cursor.column_names)
            observed = cursor.fetchall()
    return lineage, columns, observed


def correlation(values, lag):
    left, right = values[:-lag], values[lag:]
    if np.std(left) == 0 or np.std(right) == 0:
        return "—"
    return f"{np.corrcoef(left, right)[0, 1]:+.2f}"


def diagnostics(values):
    # Fit no thresholds on the holdout. This screen is confined to training.
    level = np.log(np.asarray(values[:48], dtype=float))
    growth = np.diff(level) * 100
    center = np.median(growth)
    scale = np.median(np.abs(growth - center)) * 1.4826
    outliers = [f"{month:%Y-%m} ({change:+.1f})" for month, change in zip(MONTHS[1:48], growth)
                if abs(change - center) > 3.5 * scale]
    # Compare adjacent six-month median growth windows at each admissible split.
    shifts = {i: np.median(growth[i:i+6]) - np.median(growth[i-6:i]) for i in range(6, len(growth) - 5)}
    split = max(shifts, key=lambda i: abs(shifts[i]))
    shift = shifts[split]
    # Screen for seasonal recurrence in changes to reduce the influence of level trends.
    seasonal = correlation(growth, 12)
    half_sd = np.std(growth[:23]), np.std(growth[24:])
    spread = f"{half_sd[1] / half_sd[0]:.2f}" if half_sd[0] else "—"
    annualized = np.expm1((level[-1] - level[0]) * 12 / 47) * 100
    return (f"{annualized:+.1f}%", correlation(level, 1), correlation(growth, 1), seasonal,
            f"{np.mean(growth[:23]):+.1f} / {np.mean(growth[24:]):+.1f}", spread,
            f"{MONTHS[split + 1]:%Y-%m} ({shift:+.1f})", "<br>".join(outliers) or "None")


def holdout_flags(values):
    log_changes = np.diff(np.log(np.asarray(values, dtype=float))) * 100
    training = log_changes[:47]
    center = np.median(training)
    limit = 3.5 * 1.4826 * np.median(np.abs(training - center))
    return [f"{month:%Y-%m} ({change:+.1f})" for month, change in zip(HOLDOUT, log_changes[47:])
            if abs(change - center) > limit]


def table(lines, headers, rows):
    lines.extend(["", "| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"])
    lines.extend("| " + " | ".join(map(str, row)) + " |" for row in rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prompt-password", action="store_true", help="Read the MySQL password using hidden input.")
    mode.add_argument("--offline", action="store_true", help="Audit original workbooks and cleaned snapshots only.")
    args = parser.parse_args()
    details, comparisons = [], []
    series, grid, partition_counts = {}, [], []
    source = "FAIL"
    try:
        original = workbook_rows()
        grid, series = inspect_grid(original)
        clean, lineage = cleaned_rows()
        comparisons.append(compare("Original workbook cells → cleaned NPCI", original, clean, details))
        if len(series) == 6 and all(row[-1] == "PASS" for row in grid + comparisons):
            source = "PASS"
    except (OSError, ValueError, KeyError, StopIteration, InvalidOperation, BadZipFile) as error:
        details.append(f"NPCI source audit failed ({type(error).__name__}). {error}")

    live = "UNVERIFIED"
    if args.offline:
        details.append("Offline run requested.")
    elif source == "PASS":
        try:
            actual_lineage, columns, actual_forecast = live_rows(args.prompt_password)
            live_checks = [compare("Cleaned NPCI → live NPCI source lineage", lineage, actual_lineage, details)]
            if columns == FORECAST_COLUMNS:
                live_checks.append(compare("Original workbook cells → live forecast view and partitions",
                                           forecast_rows(original), actual_forecast, details))
                counts = Counter((row[6], row[10]) for row in actual_forecast)
                partition_counts = [(key, counts[key, "TRAIN"], counts[key, "HOLDOUT"])
                                    for key in sorted({row[6] for row in actual_forecast}, key=str)]
            else:
                details.append(f"Forecast view schema differs from the observed-target allowlist. Actual columns {columns!r}.")
                live_checks.append(("Forecast view columns and targets", 360, len(actual_forecast), "—", "—", "FAIL"))
            comparisons.extend(live_checks)
            live = "PASS" if all(row[-1] == "PASS" for row in live_checks) else "FAIL"
        except mysql.connector.Error as error:
            if error.errno in (1054, 1146, 1356):
                live = "FAIL"
                details.append(f"A required MySQL view or column is missing or invalid (error {error.errno}).")
            else:
                details.append(f"Live MySQL unavailable or query incomplete (error {error.errno}).")
        except (getpass.GetPassWarning, EOFError, ValueError):
            details.append("Hidden password input or MySQL connection configuration unavailable.")
    else:
        details.append("Live parity requires a passing source reference.")

    lines = ["# Forecasting readiness audit", "",
             "April 2021–March 2026 NPCI snapshot. No forecasting models were fitted.", "",
             f"Original NPCI source and cleaned snapshot **{source}**. Live MySQL **{live}**.", "",
             "## Source coverage and parity"]
    table(lines, ("Series", "Rows", "Missing months", "Extra months", "Duplicate rows", "Nulls",
                  "Nonpositive or invalid", "Unit", "Status"), grid)
    table(lines, ("Comparison", "Expected", "Observed", "Missing or different", "Extra or different", "Status"), comparisons)
    lines.extend(f"\n- {detail}" for detail in details)
    lines.extend(["", "## Temporal partitions", "",
                  "Each series expects 48 training months (April 2021–March 2025) and 12 holdout months "
                  "(April 2025–March 2026). The comparison checks the assigned partition for every live row.",
                  "The checked-in view definition derives its cutoff from each series' latest eligible month. Appends or gaps can move the cutoff, "
                  "so a backtest should pin these dates and retain its source snapshot."])
    if partition_counts:
        table(lines, ("Observed live series", "TRAIN", "HOLDOUT"), partition_counts)
    else:
        lines.extend(["", "Live partition assignments **UNVERIFIED**."])
    lines.extend(["", "## Training-only diagnostics", "",
                  "Trend is the annualized endpoint change. Lag correlations use Pearson correlation on paired observations. "
                  "Lag 12 on log changes screens for annual recurrence across four training cycles. "
                  "Lag 1 on log levels and changes, the two half-period growth means and their standard-deviation ratio "
                  "screen for persistence and stability. These descriptive checks do not establish statistical stationarity.", "",
                  "Growth is measured in log percentage points. Outliers exceed 3.5 scaled median absolute deviations "
                  "from median monthly growth. The largest difference between adjacent six-month median growth windows "
                  "is a candidate structural shift. Investigate timing and source scope before attributing it to a break."])
    table(lines, ("Series", "Trend p.a.", "Level lag 1", "Growth lag 1", "Growth lag 12", "Early / late growth mean",
                  "Late / early growth SD", "Largest growth shift", "Growth outlier months"),
          [(" ".join(key), *diagnostics(values)) for key, values in sorted(series.items())])
    lines.extend(["", "## Holdout integrity screen", "",
                  "The outlier threshold comes from training. Flags are recorded for data review only. "
                  "Keep the original holdout values for scoring and exclude this screen from model selection."])
    table(lines, ("Series", "Growth outlier months"),
          [(" ".join(key), "<br>".join(holdout_flags(values)) or "None") for key, values in sorted(series.items())])
    lines.extend(["", "## Leakage and model suitability", "",
                  "- Keep the final 12 actuals for final scoring. Use expanding-window validation inside TRAIN for model choice. "
                  "Fit transformations, scalers and any outlier handling separately inside each training fold. "
                  "At a fixed forecast origin, lag and rolling features must use only data available at that origin. "
                  "Holdout actuals are unavailable as inputs to a fixed-origin 12-step forecast.",
                  "- Use only as-of data in features. Contemporary transaction value, volume, average ticket and market "
                  "shares may encode the target or be unavailable at forecast time. Partition labels and source lineage are metadata. "
                  "The current workbooks do not establish what revisions were known at earlier forecast origins.",
                  "- **Baselines:** Compare last value, seasonal naive and drift per series, using identical forecast origins. "
                  "Seasonal naive is available with four training cycles.",
                  "- **ARIMA:** A low-order candidate where log or first differences stabilize the training series. "
                  "Check for remaining dependence and sensitivity to unusual months and growth shifts in training folds.",
                  "- **SARIMA:** Consider a parsimonious 12-month specification where seasonal recurrence is supported. "
                  "Four training cycles limit the evidence for estimating seasonal parameters.",
                  "- **LSTM:** Defer. Each series has 48 training observations and overlapping windows further reduce "
                  "independent information. Volume and value of the same product are related series.",
                  "", "NETC targets retain the published month-to-date toll and parking scope for completed months. "
                  "Tag issuance and annual pass volume are separate source metrics."])
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"NPCI source: {source} | Live MySQL: {live} | {REPORT.relative_to(ROOT)}")
    return 1 if "FAIL" in (source, live) else 2 if live == "UNVERIFIED" else 0


if __name__ == "__main__":
    raise SystemExit(main())
