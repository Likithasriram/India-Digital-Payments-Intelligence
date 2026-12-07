# Dashboard 09 — Future of Payments reconciliation

## Validation scope

Offline checks use the original frozen ML registry, predictions, forecasts, diagnostics and anomaly files, plus the original NPCI historical workbooks and reconciled extracts. Live checks compare every column and business key in the six reporting views and reconcile the upstream NPCI view in one read-only MySQL transaction.

**Power BI visual validation: PASS for the representative checks listed below.** These results use the reported Dashboard 09 observations and are separate from the offline and live MySQL checks.

## Source and database checks

| Offline check | Result | Detail |
| --- | --- | --- |
| Original NPCI workbooks | PASS | 360 volume and value cells match the extracts. |
| Frozen ML files and model metrics | PASS | Manifest hashes and saved predictions reconcile. |
| NPCI history and temporal provenance | PASS | 360 source actuals; raw-to-normalized units, training and refit hashes, and holdout windows reconcile. |
| Grain, missingness and bounds | PASS | Exact point grid; no duplicate keys; supported bounds are paired and nested. |
| Representative filter expectations | PASS | Ten date/channel scenarios match expected point counts and date-independent evaluation counts. |

| MySQL view | Expected rows | Observed rows | Database result | Discrepancies |
| --- | --- | --- | --- | --- |
| vw_dpa_forecast_monthly_v1 | 360 | 360 | PASS |  |
| vw_dpa_ml_month_v1 | 72 | 72 | PASS |  |
| vw_dpa_ml_series_v1 | 6 | 6 | PASS |  |
| vw_dpa_ml_evaluation_v1 | 60 | 60 | PASS |  |
| vw_dpa_ml_monthly_v1 | 504 | 504 | PASS |  |
| vw_dpa_ml_monthly_interval_v1 | 144 | 144 | PASS |  |
| vw_dpa_ml_anomaly_month_v1 | 360 | 360 | PASS |  |

## Headline KPI reconciliation

Volume is converted from million transactions to crore by dividing by 10. Value is converted from crore to lakh crore by dividing by 100,000. Growth compares the FY 2026-27 forecast against FY 2025-26 actuals using unrounded totals. Anomalies count distinct flagged series-months.

| Card | Target | Offline | Result | Database | Database result | Power BI |
| --- | --- | --- | --- | --- | --- | --- |
| Forecast volume (Cr transactions) | 30,300.03 | 30,300.03 | PASS | 30,300.03 | PASS | PASS (30,300.03) |
| Forecast value (Lakh Cr) | 462.18 | 462.18 | PASS | 462.18 | PASS | PASS (462.18) |
| Forecast volume growth (%) | 20.71 | 20.71 | PASS | 20.71 | PASS | PASS (20.71) |
| Forecast value growth (%) | 17.97 | 17.97 | PASS | 17.97 | PASS | PASS (17.97) |
| Historical detected anomalies | 10 | 10 | PASS | 10 | PASS | PASS (10) |

## Coverage and selected models

| Population | First month | Last month | Rows | Missing points | 80% / 95% bounds available |
| --- | --- | --- | --- | --- | --- |
| ACTUAL | 2021-04 | 2026-03 | 360 | 0 | — |
| HOLDOUT | 2025-04 | 2026-03 | 72 | 0 | 48/72 / 48/72 |
| FUTURE | 2026-04 | 2027-03 | 72 | 0 | 72/72 / 48/72 |

| Channel | Metric | Selected model | Holdout WAPE (%) | Holdout RMSE | RMSE unit | Power BI |
| --- | --- | --- | --- | --- | --- | --- |
| IMPS | TRANSACTION_VALUE | SARIMA | 2.61 | 19,251.26 | crore | UNVERIFIED |
| IMPS | TRANSACTION_VOLUME | Seasonal Naive | 14.76 | 66.96 | million | UNVERIFIED |
| NETC | TRANSACTION_VALUE | SARIMA | 3.70 | 320.24 | crore | UNVERIFIED |
| NETC | TRANSACTION_VOLUME | Naive | 4.08 | 19.43 | million | UNVERIFIED |
| UPI | TRANSACTION_VALUE | ARIMA | 2.94 | 87,793.64 | crore | UNVERIFIED |
| UPI | TRANSACTION_VOLUME | SARIMA | 1.50 | 362.84 | million | UNVERIFIED |

Anomaly coverage across 360 observed series-months: 10 flagged, 158 decided normal and 192 undecided (blank). Bounds are monthly and non-additive. Missing interval pairs stay blank. Evaluation scores describe whole windows.

## Representative filter expectations

Point volumes are in millions of transactions and values are in crore. Each pair is volume / value. Point rows are actual / holdout / future. Bound counts are holdout 80% / 95% then future 80% / 95%. The anomaly column shows flagged events and observed series-months. Selected holdout evaluations respond to channel but stay independent of the date filters.

The Power BI column records the scope of the observed checks. Point totals, bound counts, and anomaly blanks in this table are reference outputs.

| Filters | Months | Point rows | Actual totals | Holdout totals | Future totals | Flags / observed | Bound counts | Selected evaluations | Database | Power BI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All months and channels | 72 | 360 / 72 / 72 | 733,553.44 / 131,184,144.73 | 254,378.28 / 39,681,495.26 | 303,000.30 / 46,217,882.56 | 10 / 360 | 48 / 48 / 72 / 48 | 6 | PASS | PASS for headline KPIs and model row count |
| FY 2021-22 | 12 | 72 / 0 / 0 | 53,068.50 / 12,624,302.65 | Blank / Blank | Blank / Blank | Blank / 72 | 0 / 0 / 0 / 0 | 6 | PASS | UNVERIFIED |
| FY 2025-26 | 12 | 72 / 72 / 0 | 251,008.91 / 39,176,079.30 | 254,378.28 / 39,681,495.26 | Blank / Blank | 4 / 72 | 48 / 48 / 0 / 0 | 6 | PASS | UNVERIFIED |
| FY 2026-27 | 12 | 0 / 0 / 72 | Blank / Blank | Blank / Blank | 303,000.30 / 46,217,882.56 | Blank / 0 | 0 / 0 / 72 / 48 | 6 | PASS | UNVERIFIED |
| March 2026 | 1 | 6 / 6 / 0 | 23,370.55 / 3,699,911.49 | 24,003.76 / 3,600,070.88 | Blank / Blank | 0 / 6 | 4 / 4 / 0 / 0 | 6 | PASS | PASS for forecast KPI blanks, actual and holdout visibility, and model row count |
| April 2026 | 1 | 0 / 0 / 6 | Blank / Blank | Blank / Blank | 23,046.03 / 3,606,844.23 | Blank / 0 | 0 / 0 / 6 / 4 | 6 | PASS | UNVERIFIED |
| FY 2026-27 / UPI | 12 | 0 / 0 / 24 | Blank / Blank | Blank / Blank | 293,692.08 / 37,421,578.17 | Blank / 0 | 0 / 0 / 24 / 24 | 2 | PASS | PASS for four forecast KPIs and model row count |
| April 2026 / IMPS | 1 | 0 / 0 / 2 | Blank / Blank | Blank / Blank | 449.25 / 702,910.03 | Blank / 0 | 0 / 0 / 2 / 1 | 2 | PASS | UNVERIFIED |
| March 2027 / NETC | 1 | 0 / 0 / 2 | Blank / Blank | Blank / Blank | 363.76 / 8,126.93 | Blank / 0 | 0 / 0 / 2 / 1 | 2 | PASS | UNVERIFIED |
| FY 2026-27 / March 2026 (empty) | 0 | 0 / 0 / 0 | Blank / Blank | Blank / Blank | Blank / Blank | Blank / 0 | 0 / 0 / 0 / 0 | 6 | PASS | UNVERIFIED |

## Observed Power BI interactions

| Scenario | Reported observation | Reference reconciliation | Power BI |
| --- | --- | --- | --- |
| All months and channels | Forecast volume 30,300.03 Cr and value 462.18 Lakh Cr. Volume growth 20.71%, value growth 17.97%, and 10 historical anomalies. | Matches all five headline reference values. | PASS |
| FY 2026-27 / UPI | Forecast volume 29,369.21 Cr and value 374.22 Lakh Cr. Volume growth 21.55%, value growth 19.09%, and two model rows. | The UPI forecasts convert to the displayed units. Compared with FY 2025-26 UPI actuals of 241,616.88 million transactions and 31,423,249.71 crore, the unrounded forecast totals reproduce both growth rates. The reference has two selected UPI evaluations. | PASS |
| March 2026 / UPI | All four forecast KPIs blank. Actual and holdout points visible. Two UPI model rows. | The reference has two actual, two holdout, and zero future points. The channel filter keeps both UPI evaluations, and the month filter leaves their evaluation windows intact. | PASS |
| March 2026 / All channels | All four forecast KPIs blank. Actual and holdout points visible. Six model rows. | The reference has six actual, six holdout, and zero future points, with six selected evaluations. | PASS |
| Reset | All slicers restored to their default selections. The five headline KPIs returned to the all-filter values, with six model rows and 10 anomalies. | Matches the all-months, all-channels reference. | PASS |

**UNVERIFIED** for exact chart point values, anomaly blank semantics, prediction interval visualization, individual model metric values in the visual, and untested filter scenarios or interactions.

## Interpretation and leakage checks

Training and model selection use data through March 2025. The original holdout spans April 2025 through March 2026. The final refit uses observed history through March 2026 and forecasts April 2026 through March 2027. Frozen artifact hashes, training-only backtest windows, saved origins, source actual matches and refit history hashes were checked. This reconciles recorded provenance and temporal boundaries without retraining the models. Actual and holdout points are reported separately for overlapping months.

The anomaly flags are unconfirmed statistical signals. An undecided anomaly month remains blank.

