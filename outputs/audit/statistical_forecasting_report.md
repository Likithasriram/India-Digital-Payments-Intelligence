# NPCI statistical forecasts

Input source **LIVE_MYSQL**. statsmodels 0.15.0.

The backtest uses 13 expanding origins from March 2023 to March 2024 and 12 horizons per origin. The fixed holdout origin is March 2025, with forecasts for April 2025–March 2026. The holdout actuals are joined after forecasting. Each origin selects parameters by WAPE on the last six months available at that origin, using a fixed forecast from the preceding history. The selected candidate is refit on all history through the origin. Exact ties follow grid order. If a refit fails, the next candidate in inner-validation order is tried and every attempt is recorded.

The grid contains three ARIMA and four SARIMA candidates. SARIMA uses a 12-month seasonal period. Fits use history-only median absolute scaling, stationarity and invertibility constraints, and at most 75 optimizer iterations. A constant is used with one total difference. Forecasts are in original units. Intervals are statsmodels conditional Gaussian prediction intervals, with no adjustment for model selection or parameter uncertainty. Empirical coverage uses only horizons with valid intervals and is descriptive with 12 months available.

Every expected horizon is written. If refitting fails, predictions and scores remain blank for that fold. Aggregate point metrics are blank for incomplete series/model/scope groups. Candidate attempts, refits, and convergence failures are retained in the diagnostics CSV. Bias is mean forecast minus actual. MAPE excludes zero actuals, sMAPE assigns zero error to two zeros, and WAPE is blank for a zero denominator.

## Backtest

| Series | Model | Valid / expected | WAPE % | Bias | Intervals |
| --- | --- | ---: | ---: | ---: | ---: |
| NPCI:IMPS:TRANSACTION_VALUE | ARIMA | 156 / 156 | 6.29 | +25,376.50 | — |
| NPCI:IMPS:TRANSACTION_VALUE | SARIMA | 156 / 156 | 3.86 | +7,563.82 | — |
| NPCI:IMPS:TRANSACTION_VOLUME | ARIMA | 156 / 156 | 11.27 | +42.41 | — |
| NPCI:IMPS:TRANSACTION_VOLUME | SARIMA | 156 / 156 | 9.85 | +20.95 | — |
| NPCI:NETC:TRANSACTION_VALUE | ARIMA | 156 / 156 | 6.98 | +350.84 | — |
| NPCI:NETC:TRANSACTION_VALUE | SARIMA | 156 / 156 | 4.71 | +199.59 | — |
| NPCI:NETC:TRANSACTION_VOLUME | ARIMA | 156 / 156 | 8.81 | +26.99 | — |
| NPCI:NETC:TRANSACTION_VOLUME | SARIMA | 156 / 156 | 6.24 | +18.30 | — |
| NPCI:UPI:TRANSACTION_VALUE | ARIMA | 156 / 156 | 3.28 | -39,244.71 | — |
| NPCI:UPI:TRANSACTION_VALUE | SARIMA | 156 / 156 | 3.38 | -32,690.94 | — |
| NPCI:UPI:TRANSACTION_VOLUME | ARIMA | 156 / 156 | 5.73 | -730.33 | — |
| NPCI:UPI:TRANSACTION_VOLUME | SARIMA | 156 / 156 | 4.36 | -506.26 | — |

## Holdout

| Series | Model | Valid / expected | WAPE % | Bias | Intervals |
| --- | --- | ---: | ---: | ---: | ---: |
| NPCI:IMPS:TRANSACTION_VALUE | ARIMA | 12 / 12 | 6.34 | +36,477.03 | 12 |
| NPCI:IMPS:TRANSACTION_VALUE | SARIMA | 12 / 12 | 2.61 | +4,262.53 | 12 |
| NPCI:IMPS:TRANSACTION_VOLUME | ARIMA | 12 / 12 | 15.25 | +55.07 | 12 |
| NPCI:IMPS:TRANSACTION_VOLUME | SARIMA | 12 / 12 | 8.56 | +16.14 | 12 |
| NPCI:NETC:TRANSACTION_VALUE | ARIMA | 12 / 12 | 6.57 | +427.86 | 12 |
| NPCI:NETC:TRANSACTION_VALUE | SARIMA | 12 / 12 | 3.70 | +137.15 | 12 |
| NPCI:NETC:TRANSACTION_VOLUME | ARIMA | 12 / 12 | 12.01 | +42.35 | 12 |
| NPCI:NETC:TRANSACTION_VOLUME | SARIMA | 12 / 12 | 7.80 | +20.38 | 12 |
| NPCI:UPI:TRANSACTION_VALUE | ARIMA | 12 / 12 | 2.94 | +37,718.32 | 12 |
| NPCI:UPI:TRANSACTION_VALUE | SARIMA | 12 / 12 | 1.63 | +42,791.49 | 12 |
| NPCI:UPI:TRANSACTION_VOLUME | ARIMA | 12 / 12 | 3.43 | -594.91 | 12 |
| NPCI:UPI:TRANSACTION_VOLUME | SARIMA | 12 / 12 | 1.50 | +215.60 | 12 |
