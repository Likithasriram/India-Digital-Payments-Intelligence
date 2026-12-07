# NPCI payment anomaly detection

Observed input **LIVE_MYSQL**. Six series, April 2021–March 2026. The run produced 720 method-month rows and 10 flags. These flags identify unusual volumes or values for review. They provide no confirmation of fraud.

## Methods and thresholds

- **Rolling YoY MAD.** Compare the current log year-over-year change with the median of the preceding 12 monthly YoY changes. The year-over-year comparison reduces annual seasonality and the rolling center allows the prevailing growth rate to change. Divide the absolute deviation by 1.4826 × MAD.
- **One-step forecast error.** Compare log actual/forecast error with a fixed median and scaled MAD from the chosen family’s horizon-one training backtests. Each target contributes at most one error per series. Family selection used the full training partition, so training errors calibrate the detector and are excluded from prospective residual flags. Only April 2025 has a one-step forecast in the saved fixed-origin holdout. Later holdout horizons remain unscored by this detector.
- Both thresholds are the larger of 3.5 and the nearest-rank 95th percentile of at least eight valid training scores. Rolling thresholds during training use only strictly earlier training scores and freeze for holdout. Flags require a score strictly above the threshold. High and severe start at 1.5× and 2× threshold. Direction is above or below the method’s reference median.
- Missing values, nonpositive log inputs, short history and zero MAD have explicit statuses and blank unavailable scores. Thresholds are heuristic, with short and potentially dependent calibration samples. Structural changes can produce repeated flags. Future forecast targets are excluded.

## Detection coverage

| Method | Partition | Score available | Decision available | Flagged | Total |
| --- | --- | ---: | ---: | ---: | ---: |
| ROLLING_YOY_MAD | TRAIN | 144 | 96 | 6 | 288 |
| ROLLING_YOY_MAD | HOLDOUT | 72 | 72 | 3 | 72 |
| ONE_STEP_FORECAST_ERROR | TRAIN | 0 | 0 | 0 | 288 |
| ONE_STEP_FORECAST_ERROR | HOLDOUT | 6 | 6 | 1 | 72 |

| Series | Rolling training scores | Rolling threshold | Training one-step errors | Error threshold |
| --- | ---: | ---: | ---: | ---: |
| NPCI:IMPS:TRANSACTION_VALUE | 24 | 4.88 | 13 | 3.50 |
| NPCI:IMPS:TRANSACTION_VOLUME | 24 | 6.20 | 13 | 3.80 |
| NPCI:NETC:TRANSACTION_VALUE | 24 | 3.50 | 13 | 3.50 |
| NPCI:NETC:TRANSACTION_VOLUME | 24 | 3.55 | 13 | 3.50 |
| NPCI:UPI:TRANSACTION_VALUE | 24 | 3.50 | 13 | 3.50 |
| NPCI:UPI:TRANSACTION_VOLUME | 24 | 3.50 | 13 | 3.50 |
