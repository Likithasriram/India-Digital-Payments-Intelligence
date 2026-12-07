"""Freeze NPCI model selections from saved live forecasts and diagnose training residuals."""

import argparse
import ast
import csv
import hashlib
import importlib
import json
import math
import platform
import re
import sys
import warnings
from collections import defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation
from importlib.metadata import version

import mysql.connector
import numpy as np
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.stattools import acf


STAT = importlib.import_module("24_train_statistical_forecasts")
BASE = STAT.BASELINE
ROOT = BASE.ROOT
ML = ROOT / "outputs/ml"
AUDIT = ROOT / "outputs/audit"
MODELS = (*BASE.MODELS, *STAT.GRID)
SCORES = ("mae", "rmse", "mape_pct", "smape_pct", "wape_pct")
LB_LAG = 6


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows or any(row["input_source"] != "LIVE_MYSQL" for row in rows):
        raise ValueError(f"{path.name}: expected populated LIVE_MYSQL output")
    return rows


def number(text):
    value = Decimal(text)
    if not value.is_finite():
        raise ValueError(f"Nonfinite numeric value: {text}")
    return value


def assert_metric(actual, expected, context):
    if expected is None and actual == "":
        return
    if expected is None or not actual or abs(number(actual) - expected) > Decimal("1e-12"):
        raise ValueError(f"Metric disagreement for {context}: {actual!r} vs {expected}")


def windows(scope):
    if scope == "HOLDOUT":
        return {(BASE.TRAIN[-1], month, h) for h, month in enumerate(BASE.HOLDOUT, start=1)}
    return {(BASE.TRAIN[end - 1], month, h)
            for end in range(BASE.MIN_BACKTEST_HISTORY, len(BASE.TRAIN) - BASE.HORIZON + 1)
            for h, month in enumerate(BASE.TRAIN[end:end + BASE.HORIZON], start=1)}


def manifest(row):
    return tuple(row[k] for k in ("order", "seasonal_order", "trend"))


def reconcile(files):
    """Validate exact coverage, actuals, units, fit metadata and all saved scores."""
    groups, actuals, saved, refits = defaultdict(list), {}, {}, {}
    for row in files["statistical_model_diagnostics"]:
        origin = date.fromisoformat(row["forecast_origin"])
        if row["evaluation"] not in ("BACKTEST", "HOLDOUT") or origin not in BASE.TRAIN:
            raise ValueError("Invalid statistical diagnostic scope or origin")
        if date.fromisoformat(row["validation_end"]) != origin or date.fromisoformat(row["validation_start"]) >= origin:
            raise ValueError("Statistical validation dates are inconsistent with the origin")
        if row["phase"] == "REFIT" and row["selected"] == "True":
            key = (row["evaluation"], row["series_key"], row["model"], origin)
            if key in refits or row["status"] != "OK" or row["converged"] != "True":
                raise ValueError(f"Invalid selected statistical refit: {key}")
            refits[key] = manifest(row)
    for group, model_set in (("baseline", BASE.MODELS), ("statistical", STAT.GRID)):
        for row in files[f"{group}_model_metrics"]:
            key = (row["evaluation"], row["series_key"], row["model"])
            if key in saved or row["model"] not in model_set:
                raise ValueError(f"Unexpected or duplicate model metrics: {key}")
            saved[key] = row
        for scope, name in (("BACKTEST", "backtesting"), ("HOLDOUT", "predictions")):
            for row in files[f"{group}_{name}"]:
                key, model = row["series_key"], row["model"]
                if (BASE.SERIES.get(key) != tuple(row[f] for f in ("channel_key", "metric_key", "unit"))
                        or model not in model_set or row.get("evaluation", scope) != scope):
                    raise ValueError(f"Unexpected series, model, scope or units for {key}/{model}")
                origin, month = (date.fromisoformat(row[f]) for f in ("forecast_origin", "target_month"))
                value = number(row["actual_value"])
                if actuals.setdefault((key, month), value) != value:
                    raise ValueError(f"Actual disagrees across forecasts for {key} at {month}")
                if group == "statistical" and row["forecast_value"]:
                    if (row["fit_status"] != "OK" or row["converged"] != "True"
                            or refits.get((scope, key, model, origin)) != manifest(row)):
                        raise ValueError(f"Forecast/refit disagreement for {key}/{model} at {origin}")
                groups[scope, key, model].append((origin, month, int(row["forecast_horizon"]), row))

    expected = {(scope, series, model) for scope in ("BACKTEST", "HOLDOUT")
                for series in BASE.SERIES for model in MODELS}
    if groups.keys() != expected or saved.keys() != expected:
        raise ValueError("Expected 30 series/model pairs in each evaluation scope")
    results = {}
    for key, records in groups.items():
        scope, series, model = key
        required = windows(scope)
        if len(records) != len(required) or {r[:3] for r in records} != required:
            raise ValueError(f"Missing, duplicate or out-of-window forecasts for {key}")
        stats = saved[key]
        if tuple(stats[f] for f in ("channel_key", "metric_key", "unit")) != BASE.SERIES[series]:
            raise ValueError(f"Metric metadata disagrees for {key}")
        pairs, hits = [], []
        for _, _, _, row in records:
            if not row["forecast_value"]:
                if model in BASE.MODELS or row["fit_status"] == "OK" or row["interval_status"] == "AVAILABLE":
                    raise ValueError(f"Unexplained missing or inconsistent forecast for {key}")
                continue
            point, actual = map(number, (row["forecast_value"], row["actual_value"]))
            pairs.append((point, actual))
            if row.get("interval_status") == "AVAILABLE":
                lo80, hi80, lo95, hi95 = (number(row[f]) for f in STAT.INTERVAL_FIELDS)
                if scope != "HOLDOUT" or not (lo95 <= lo80 <= point <= hi80 <= hi95 and lo80 < hi80):
                    raise ValueError(f"Invalid interval for {key}")
                hits.append((lo80 <= actual <= hi80, lo95 <= actual <= hi95))
        complete = len(pairs) == len(records)
        scores = BASE.error_metrics(pairs) if complete else dict.fromkeys((*SCORES, "n_forecasts", "n_mape"))
        for field, value in scores.items():
            assert_metric(stats[field], value, (key, field))
        bias = sum(p - a for p, a in pairs) / len(pairs) if complete else None
        if model in STAT.GRID:
            for field, value in (("expected_forecasts", len(records)), ("valid_forecasts", len(pairs)),
                                 ("failed_forecasts", len(records) - len(pairs)), ("forecast_bias", bias),
                                 ("interval_horizons_supported", len(hits)),
                                 *((f"interval_coverage_{level}_pct", Decimal(100) * sum(h[i] for h in hits) / len(hits)
                                    if hits else None) for i, level in enumerate((80, 95)))):
                assert_metric(stats[field], value, (key, field))
            if stats["status"] != ("COMPLETE" if complete else "INCOMPLETE"):
                raise ValueError(f"Metric completion status disagrees for {key}")
        results[key] = {**scores, "bias": bias, "complete": complete, "interval_count": len(hits),
                        "hits_80": sum(x[0] for x in hits), "hits_95": sum(x[1] for x in hits)}
    return results, groups, actuals


def select_models(scores):
    """Accept backtest scores only. Exact ties follow MODELS order."""
    selections = {}
    for series in sorted(BASE.SERIES):
        eligible = [model for model in MODELS if scores[series, model]["complete"]
                    and scores[series, model]["wape_pct"] is not None]
        if not eligible or not any(model in BASE.MODELS for model in eligible):
            raise ValueError(f"Missing eligible model or baseline for {series}")
        def rank(model):
            return scores[series, model]["wape_pct"], MODELS.index(model)

        winner = min(eligible, key=rank)
        baseline = min((model for model in eligible if model in BASE.MODELS), key=rank)
        reference = scores[series, baseline]["wape_pct"]
        gain = 100 * (reference - scores[series, winner]["wape_pct"]) / reference if reference else None
        selections[series] = (winner, baseline, gain)
    return selections


def fixed_parameters(model, records):
    if model in BASE.MODELS:
        return {"seasonal_period": BASE.SEASON} if model == "Seasonal Naive" else {}
    configs = {manifest(row) for _, _, _, row in records}
    if len(configs) != 1:
        raise ValueError(f"Inconsistent fixed-origin parameters for {model}")
    order, seasonal, trend = configs.pop()
    candidate = ast.literal_eval(order), ast.literal_eval(seasonal)
    if candidate not in STAT.GRID[model] or trend != STAT.trend_for(candidate):
        raise ValueError(f"Unexpected fixed-origin parameters for {model}: {candidate}, {trend}")
    return {"order": list(candidate[0]), "seasonal_order": list(candidate[1]), "trend": trend,
            "enforce_stationarity": True, "enforce_invertibility": True, "maxiter": 75,
            "cov_type": "none", "scaling": "training median absolute value"}


def residuals(model, parameters, history):
    values = np.asarray(history, dtype=float)
    if model in ("Naive", "Seasonal Naive"):
        lag = parameters.get("seasonal_period", 1)
        return values[lag:] - values[:-lag], lag, "original_units", 0, {}, ""
    if model == "Drift":
        # Drift is estimated from the complete training window for fitted residuals.
        slope = (values[-1] - values[0]) / (len(values) - 1)
        return np.diff(values) - slope, 1, "original_units", 1, {"slope": slope}, ""
    scale = float(np.median(np.abs(values))) or 1.0
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        fit = STAT.SARIMAX(values / scale, order=tuple(parameters["order"]),
                           seasonal_order=tuple(parameters["seasonal_order"]), trend=parameters["trend"],
                           enforce_stationarity=parameters["enforce_stationarity"],
                           enforce_invertibility=parameters["enforce_invertibility"]).fit(
                               disp=False, maxiter=parameters["maxiter"], cov_type=parameters["cov_type"])
    if not fit.mle_retvals.get("converged") or not np.all(np.isfinite(fit.params)) or not math.isfinite(fit.llf):
        raise ValueError("Frozen statistical specification failed to converge to a finite diagnostic fit")
    burn = max(fit.loglikelihood_burn, fit.filter_results.nobs_diffuse)
    innovations = fit.filter_results.standardized_forecasts_error[0, burn:]
    p, _, q = parameters["order"]
    P, _, Q, _ = parameters["seasonal_order"]
    messages = " | ".join(dict.fromkeys(str(w.message).replace("\n", " ") for w in captured))
    return innovations, burn, "standardized_innovations", p + q + P + Q, dict(zip(fit.param_names, map(float, fit.params))), messages


def residual_summary(errors, model_df):
    n = len(errors)
    if not n or not np.all(np.isfinite(errors)):
        raise ValueError("Residual sequence is empty or nonfinite")
    sd = float(np.std(errors))
    corr = acf(errors, nlags=min(12, n - 1), fft=False) if sd > 0 else []
    valid = sd > 0 and model_df < LB_LAG <= n // 5
    lb = acorr_ljungbox(errors, lags=[LB_LAG], model_df=model_df, return_df=True).iloc[0] if valid else None
    return {"residual_count": n, "mean_residual": float(np.mean(errors)),
            "residual_rmse": float(np.sqrt(np.mean(errors ** 2))), "residual_sd": sd,
            "acf_lag_1": float(corr[1]) if len(corr) > 1 else None,
            "acf_lag_12": float(corr[12]) if len(corr) > 12 else None,
            "ljung_box_lag": LB_LAG if valid else None, "ljung_box_model_df": model_df,
            "ljung_box_statistic": float(lb["lb_stat"]) if valid else None,
            "ljung_box_p_value": float(lb["lb_pvalue"]) if valid else None,
            "ljung_box_status": ("AUTOCORRELATION_FLAG" if lb["lb_pvalue"] < 0.05 else "NO_FLAG_AT_5_PCT")
            if valid else "NOT_APPLICABLE"}


def diagnostics_for(series, model, params, training, source):
    result = {"series_key": series, "model": model, "training_source": source, "status": "OK",
              **dict.fromkeys(("burn_in_months", "residual_scale", "residual_count", "mean_residual", "residual_rmse",
                              "residual_sd", "acf_lag_1", "acf_lag_12", "ljung_box_lag", "ljung_box_model_df",
                              "ljung_box_statistic", "ljung_box_p_value", "ljung_box_status", "message"))}
    try:
        errors, burn, scale, df, coefficients, message = residuals(model, params, training)
        result.update(burn_in_months=burn, residual_scale=scale, message=message, **residual_summary(errors, df))
    except STAT.FIT_ERRORS as error:
        result.update(status="FAILED", ljung_box_status="UNVERIFIED", message=str(error))
        coefficients = {}
    return result, coefficients


def validate_training_reference(train, holdout, actuals):
    training = {(key, date): value for key, values in train.items() for date, value in zip(BASE.TRAIN, values)}
    reference = {**training, **holdout}
    if any(reference.get(key) != value for key, value in actuals.items()):
        raise ValueError("Diagnostic training reference disagrees with saved live forecast actuals")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def runtime_versions():
    return {"python": platform.python_version(), "python_build": sys.version, "platform": platform.platform(),
            "dependencies": {name: version(name) for name in
                             ("statsmodels", "numpy", "scipy", "pandas", "patsy", "mysql-connector-python")}}


def write_results(records, diagnostics, registry, files):
    BASE.write_csv(ML / "selected_forecast_models.csv", records)
    BASE.write_csv(ML / "selected_model_diagnostics.csv", diagnostics)
    (ML / "forecast_model_registry.json").write_text(json.dumps(registry, indent=2, default=str, allow_nan=False) + "\n",
                                                   encoding="utf-8")
    lines = ["# NPCI forecast model selection", "",
             "Reconciled 30 series/model combinations across 4,680 backtest and 360 holdout forecasts. "
             "Selections are frozen by lowest complete training backtest WAPE. Holdout results and residual "
             "diagnostics were recorded after selection. No future forecasts were generated.", "",
             f"Training for fitted diagnostics came from **{registry['diagnostic_training_source']}**. "
             "That reference matched every actual in the saved backtest and holdout outputs. "
             "The registry records input hashes, the original forecast producer version documented in the report, "
             "and exact versions for this finalization run. Historical producer dependency versions beyond "
             "statsmodels were not recorded in the source reports.", "",
             "| Series | Selected | Prior baseline | Backtest WAPE % | Relative reduction % | Holdout WAPE % | Holdout bias | 80% / 95% covered | Ljung–Box p |",
             "| --- | --- | --- | ---: | ---: | ---: | ---: | --- | ---: |"]
    for row, diag in zip(records, diagnostics):
        def display(value, digits=2):
            return f"{value:,.{digits}f}" if value is not None else "—"
        n = row["holdout_interval_count"]
        coverage = f"{row['holdout_hits_80']}/{n} · {row['holdout_hits_95']}/{n}" if n else "—"
        p_value = diag["ljung_box_p_value"]
        values = (row["series_key"], row["model"], row["prior_baseline"], display(row["backtest_wape_pct"]),
                  display(row["baseline_improvement_pct"]), display(row["holdout_wape_pct"]),
                  display(row["holdout_bias"]), coverage, f"{p_value:.3g}" if p_value is not None else "—")
        lines.append("| " + " | ".join(values) + " |")
    selected = {row["series_key"]: row for row in records}
    imps = selected["NPCI:IMPS:TRANSACTION_VOLUME"]
    upi = selected["NPCI:UPI:TRANSACTION_VALUE"]
    attempts = files["statistical_model_diagnostics"]
    sar_fail = sum(r["model"] == "SARIMA" and r["status"] == "NONCONVERGED" for r in attempts)
    sar_retry = sum(r["model"] == "SARIMA" and r["phase"] == "REFIT" and r["status"] == "NONCONVERGED" for r in attempts)
    lines.extend(["", "## Stability and diagnostic scope", "",
                  f"- IMPS volume WAPE rose from {imps['backtest_wape_pct']:.2f}% to {imps['holdout_wape_pct']:.2f}%. "
                  f"Bias moved from {imps['backtest_bias']:+,.2f} to {imps['holdout_bias']:+,.2f} million transactions.",
                  f"- UPI value interval undercoverage was {upi['holdout_hits_80']}/{upi['holdout_interval_count']} "
                  f"at 80% and {upi['holdout_hits_95']}/{upi['holdout_interval_count']} at 95%. "
                  "With 12 observations, these are descriptive counts. The intervals are conditional on the fitted model.",
                  f"- SARIMA recorded {sar_fail} nonconverged attempts, including {sar_retry} refit attempts. "
                  "The September 2023 NETC value fold succeeded in the latest live run with a seasonal MA order and "
                  "still had a nonconverged candidate. The prior snapshot used statsmodels 0.14.0. "
                  "The saved runs do not isolate the effect of the version change.",
                  "- Fitted statistical residuals are standardized one-step innovations after initialization burn-in. "
                  "Naive baselines use one-step fitted errors in original units after the required lag. "
                  "Ljung–Box uses lag 6 only when the sample has at least five residuals per lag, has positive variance, "
                  "and lag exceeds the AR/MA degrees of freedom. Lag-12 ACF is descriptive. "
                  "P-values are screening results after model selection, with no adjustment across series.",
                  "- LSTM is excluded. Forty-eight training months provide four annual cycles and only 36 overlapping "
                  "one-step examples with a 12-month input window. The six series are related, limiting independent "
                  "training evidence for a higher-capacity model."])
    (AUDIT / "forecast_model_selection_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt-password", action="store_true", help="Read diagnostic training data from MySQL using hidden input.")
    args = parser.parse_args()
    try:
        names = ("baseline_predictions", "baseline_backtesting", "baseline_model_metrics", "statistical_predictions",
                 "statistical_backtesting", "statistical_model_metrics", "statistical_model_diagnostics")
        paths = {name: ML / f"{name}.csv" for name in names}
        files = {name: read_csv(path) for name, path in paths.items()}
        scores, groups, actuals = reconcile(files)
        chosen = select_models({(key, model): score for (scope, key, model), score in scores.items() if scope == "BACKTEST"})
        reference = "LIVE_MYSQL" if args.prompt_password else "RECONCILED_NPCI_SNAPSHOT"
        train, holdout = BASE.validate_rows(BASE.read_view(True) if args.prompt_password else BASE.snapshot_rows())
        validate_training_reference(train, holdout, actuals)
        statistical_report = AUDIT / "statistical_forecasting_report.md"
        producer = re.search(r"statsmodels ([\w.]+)\.", statistical_report.read_text(encoding="utf-8"))
        versions = runtime_versions()
        if not producer or producer[1] != versions["dependencies"]["statsmodels"]:
            raise ValueError("Use the statsmodels version recorded by the live statistical run for diagnostic refits")
        records, diagnostics, models = [], [], []
        for key, (winner, prior, improvement) in chosen.items():
            params = fixed_parameters(winner, groups["HOLDOUT", key, winner])
            diag, coefficients = diagnostics_for(key, winner, params, train[key], reference)
            diagnostics.append(diag)
            channel, metric, unit = BASE.SERIES[key]
            row = {"series_key": key, "channel_key": channel, "metric_key": metric, "unit": unit, "model": winner,
                   "parameters": json.dumps(params, sort_keys=True), "forecast_origin": BASE.TRAIN[-1],
                   "criterion": "TRAINING_BACKTEST_WAPE", "prior_baseline": prior,
                   "prior_baseline_wape_pct": scores["BACKTEST", key, prior]["wape_pct"],
                   "baseline_improvement_pct": improvement, "input_source": "LIVE_MYSQL"}
            for scope in ("BACKTEST", "HOLDOUT"):
                row.update({f"{scope.lower()}_{field}": value for field, value in scores[scope, key, winner].items()})
            records.append(row)
            models.append({**row, "parameters": params, "diagnostic_refit_coefficients": coefficients,
                           "residual_diagnostics": diag,
                           "training_sha256": hashlib.sha256("\n".join(format(v.normalize(), "f") for v in train[key]).encode()).hexdigest()})
        registry = {"schema_version": 1, "input_source": "LIVE_MYSQL", "diagnostic_training_source": reference,
                    "selection_rule": "Lowest complete training backtest WAPE; holdout excluded",
                    "tie_order": MODELS, "training_months": (BASE.TRAIN[0], BASE.TRAIN[-1]),
                    "holdout_months": (BASE.HOLDOUT[0], BASE.HOLDOUT[-1]), "reconciled_combinations": 30,
                    "input_sha256": {path.name: sha(path) for path in (*paths.values(), statistical_report)},
                    "statistical_producer_statsmodels": producer[1], "finalization_runtime": versions,
                    "reconciled_metrics": [{"evaluation": scope, "series_key": key, "model": model, **value}
                                           for (scope, key, model), value in sorted(scores.items())],
                    "models": models}
        write_results(records, diagnostics, registry, files)
    except mysql.connector.Error as error:
        parser.exit(2, f"MySQL read failed (error {error.errno}).\n")
    except (EOFError, BASE.getpass.GetPassWarning):
        parser.exit(2, "Hidden password input unavailable.\n")
    except (ValueError, InvalidOperation, OSError, KeyError) as error:
        parser.exit(1, f"Model finalization failed: {error}\n")
    failed = sum(d["status"] == "FAILED" for d in diagnostics)
    print(f"Reconciled 30 combinations and froze {len(records)} models. Residual diagnostic failures: {failed}.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
