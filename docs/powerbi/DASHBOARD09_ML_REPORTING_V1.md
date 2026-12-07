# Dashboard 09 · Future of Payments

The v1 migration adds a separate reporting layer in `india_digital_payments_db`. Its release fingerprint binds one immutable snapshot to the frozen model registry, live manifests, reported history and imported rows. The `model_version` is the full registry SHA-256. Exact re-imports check destination parity and leave rows unchanged. Changed inputs require a separate release migration. [Migration](../../sql/migrations/2026_12_03_005_create_dashboard09_ml_reporting_v1.sql)

## Tables and views

| Reporting view | Grain and contents |
| --- | --- |
| `vw_dpa_ml_month_v1` | 72 distinct actual and forecast target months, April 2021–March 2027, with April–March fiscal year fields. |
| `vw_dpa_ml_series_v1` | Six channel–metric series. Selected model, frozen parameters, selection criterion, fitted-residual status, final optimizer, quality warnings and release provenance. Historical and final diagnostics are kept separately in JSON. |
| `vw_dpa_ml_evaluation_v1` | 60 rows across 30 series–model pairs, with separate training-backtest and original holdout scopes. Includes errors, bias, counts and interval coverage numerators. |
| `vw_dpa_ml_monthly_v1` | 360 observed actuals, 72 selected-model holdout points and 72 future points. `record_type` separates the three populations. Actuals retain their source workbook and sheet. Predictions retain origin, horizon, model version and source artifact. |
| `vw_dpa_ml_monthly_interval_v1` | Monthly bounds for each selected holdout or future forecast. Unsupported bounds remain NULL. Includes interval method and calibration count where provided. |
| `vw_dpa_ml_anomaly_score_v1` | 720 series–month–method records with original actuals, scores, thresholds, coverage statuses and explanations. Decisions are 1 for a flag, 0 for a decided normal row, and NULL when unavailable. |
| `vw_dpa_ml_anomaly_month_v1` | 360 distinct observed series-months with expected, scored and decided method counts. The event flag is 1 if any method flagged, 0 if at least one method decided and none flagged, and NULL if no method decided. |
| `vw_dpa_ml_anomaly_event_v1` | One row per flagged series-month, labeled as an unconfirmed statistical flag. Use the score view to drill into methods. |

Five tables back these views. They store release provenance, series and model information, evaluation metrics, monthly points and bounds, and anomaly method rows. Events and coverage are derived from the same method records. Financial years and calendar months use the isolated Dashboard 09 date view. The existing historical month dimension and earlier dashboard models need no change.

## Power BI relationships and measures

- Relate the Dashboard 09 date view on `month_key` and the series view on `series_key` to the applicable fact views. Use single-direction, one-to-many relationships. Use the series view for channel and metric slicers and the date view for fiscal year and month slicers. Evaluation rows represent entire validation windows and use their own scope slicer. Keep the date slicer disconnected from evaluation metrics unless explicitly labeling an evaluation-end filter.
- Filter point measures by `record_type` and metric. Actual, holdout and future values use distinct measures so actuals and their holdout predictions cannot be summed together. Sum points only for a single metric and unit. Evaluation scores and bias describe their documented window and should not be summed.
- Set interval columns to **Do not summarize**. For a chart, use a measure guarded by a single series, one month on the axis and one record type. Use the same guard for each bound. The layer provides monthly intervals only, and annual or pooled bounds stay blank.

```dax
Monthly Upper 95 =
IF (
    ISINSCOPE ( 'vw_dpa_ml_month_v1'[month_key] ) &&
    HASONEVALUE ( 'vw_dpa_ml_series_v1'[series_key] ) &&
    HASONEVALUE ( 'vw_dpa_ml_monthly_interval_v1'[record_type] ),
    MAX ( 'vw_dpa_ml_monthly_interval_v1'[upper_95] )
)
```

- Count anomalies with `SUM` of `event_flag` on the anomaly month view, or count rows from the event view when displaying flagged events only. The anomaly method view supports drill-down and coverage counts. Its rows are not unique events. A channel/month flagged for both volume and value has two distinct series events.

## Apply and validate

The controlled deployment wrapper verifies the tested migration, rollback, and importer hashes and uses the same importer for live deployment. It always prompts for the password with hidden input. Preflight and validation use read-only transactions. Apply and rollback require typing the displayed action and full server UUID. Run each stage only after the previous stage succeeds. [Deployment wrapper](../../deploy_dashboard09_ml_v1.py) · [Importer](../../import_dashboard09_ml_v1.py)

```powershell
$dbHost = '127.0.0.1'
$dbPort = 3306
$dbUser = Read-Host 'MySQL deployment username'
.venv/Scripts/python.exe -B import_dashboard09_ml_v1.py
.venv/Scripts/python.exe -B deploy_dashboard09_ml_v1.py preflight --host $dbHost --port $dbPort --user $dbUser
.venv/Scripts/python.exe -B deploy_dashboard09_ml_v1.py apply --host $dbHost --port $dbPort --user $dbUser
.venv/Scripts/python.exe -B deploy_dashboard09_ml_v1.py validate --host $dbHost --port $dbPort --user $dbUser
```

Before confirmation, verify that the server UUID and schema are the intended target. Use an account with the required SELECT and SHOW VIEW privileges plus DDL and DML permissions for the Dashboard 09 objects. A read-only preflight cannot prove write permissions. Apply checks that all new names are free, uses the target forecast view to reconcile history, and validates the installed release and views after import. Apply and rollback compare the upstream inventory, key view definitions, and source rows before and after their operations.

MySQL DDL commits implicitly. If apply fails, review which Dashboard 09 objects were created before running rollback. Confirm rollback only for objects belonging to this deployment. It drops the Dashboard 09 v1 layer and its imported data, including a partial deployment. The wrapper verifies removal. Run read-only preflight again before any retry. [Rollback SQL](../../sql/rollback/2026_12_03_005_create_dashboard09_ml_reporting_v1_rollback.sql)

```powershell
.venv/Scripts/python.exe -B deploy_dashboard09_ml_v1.py rollback --host $dbHost --port $dbPort --user $dbUser
.venv/Scripts/python.exe -B deploy_dashboard09_ml_v1.py preflight --host $dbHost --port $dbPort --user $dbUser
```

**Integration evidence.** Standalone MySQL 8.0.44 **PASS** after the JSON precision correction. The isolated test verified import reconciliation, reporting views, NULL handling, anomaly deduplication, exact re-import, conflicting release rejection, rollback, redeployment, and upstream object preservation. Disposable test resources were removed. Docker-specific integration remains **UNVERIFIED** because the Docker Linux engine was unavailable. [Docker harness](../../docker/dashboard09-ml-integration/run_integration.py)

## Interpretation limits

The forecast origin is March 2026. Historical holdout metrics describe the original March 2025 models and remain separate from the 60-month refits. Conditional Gaussian statistical intervals omit parameter and model-selection uncertainty. Baseline 80% bands use 13 potentially dependent calibration errors per horizon and baseline 95% bounds are unavailable. Source artifacts retain full precision. MySQL reporting decimals use 18 fractional places. Only April 2025 has holdout one-step anomaly coverage. The flags do not confirm fraud. Residual autocorrelation, IMPS volume instability, UPI value undercoverage and SARIMA retry sensitivity remain visible on the series view.
