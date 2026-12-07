# NPCI forecast model selection

Reconciled 30 series/model combinations across 4,680 backtest and 360 holdout forecasts. Selections are frozen by lowest complete training backtest WAPE. Holdout results and residual diagnostics were recorded after selection. No future forecasts were generated.

Training for fitted diagnostics came from **RECONCILED_NPCI_SNAPSHOT**. That reference matched every actual in the saved backtest and holdout outputs. The registry records input hashes, the original forecast producer version documented in the report, and exact versions for this finalization run. Historical producer dependency versions beyond statsmodels were not recorded in the source reports.

| Series | Selected | Prior baseline | Backtest WAPE % | Relative reduction % | Holdout WAPE % | Holdout bias | 80% / 95% covered | Ljung–Box p |
| --- | --- | --- | ---: | ---: | ---: | ---: | --- | ---: |
| NPCI:IMPS:TRANSACTION_VALUE | SARIMA | Drift | 3.86 | 41.65 | 2.61 | 4,262.53 | 12/12 · 12/12 | 0.000759 |
| NPCI:IMPS:TRANSACTION_VOLUME | Seasonal Naive | Seasonal Naive | 8.45 | 0.00 | 14.76 | 56.82 | — | 1.11e-09 |
| NPCI:NETC:TRANSACTION_VALUE | SARIMA | Drift | 4.71 | 24.42 | 3.70 | 137.15 | 10/12 · 12/12 | 1.95e-10 |
| NPCI:NETC:TRANSACTION_VOLUME | Naive | Naive | 6.10 | 0.00 | 4.08 | 8.36 | — | 0.116 |
| NPCI:UPI:TRANSACTION_VALUE | ARIMA | Drift | 3.28 | 3.18 | 2.94 | 37,718.32 | 7/12 · 10/12 | 0.00144 |
| NPCI:UPI:TRANSACTION_VOLUME | SARIMA | Drift | 4.36 | 19.40 | 1.50 | 215.60 | 12/12 · 12/12 | 0.00421 |

## Stability and diagnostic scope

- IMPS volume WAPE rose from 8.45% to 14.76%. Bias moved from -18.29 to +56.82 million transactions.
- UPI value interval undercoverage was 7/12 at 80% and 10/12 at 95%. With 12 observations, these are descriptive counts. The intervals are conditional on the fitted model.
- SARIMA recorded 51 nonconverged attempts, including 9 refit attempts. The September 2023 NETC value fold succeeded in the latest live run with a seasonal MA order and still had a nonconverged candidate. The prior snapshot used statsmodels 0.14.0. The saved runs do not isolate the effect of the version change.
- Fitted statistical residuals are standardized one-step innovations after initialization burn-in. Naive baselines use one-step fitted errors in original units after the required lag. Ljung–Box uses lag 6 only when the sample has at least five residuals per lag, has positive variance, and lag exceeds the AR/MA degrees of freedom. Lag-12 ACF is descriptive. P-values are screening results after model selection, with no adjustment across series.
- LSTM is excluded. Forty-eight training months provide four annual cycles and only 36 overlapping one-step examples with a 12-month input window. The six series are related, limiting independent training evidence for a higher-capacity model.
