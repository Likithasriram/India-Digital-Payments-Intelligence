# Future NPCI forecasts

The frozen LIVE_MYSQL selections were refit using **LIVE_MYSQL**. Each refit uses 60 completed monthly observations from April 2021 through March 2026. The forecast origin is March 2026 and the 12 targets run from April 2026 through March 2027. The historical April 2025–March 2026 holdout metrics remain separate in the manifest and were not recalculated after refitting.

Statistical intervals use the fitted model’s conditional Gaussian distribution. Baseline intervals use absolute errors at the same horizon from the 13 training backtest origins. A symmetric interval uses the error at rank ceil((n + 1) × coverage). At n = 13, the 80% rank is 12 and the 95% rank is 14, so 95% baseline intervals are unsupported. The 80% baseline bands are descriptive because errors from overlapping origins can be dependent. They have no guaranteed nominal coverage.

Failed fits, invalid predictions, and negative point forecasts retain their target rows with blank values. If L-BFGS fails to converge or encounters a numerical error, Powell retries the identical frozen specification. The diagnostics record both attempts. A valid interval extending below zero is preserved with a warning.

| Series | Model | Valid points | 80% intervals | 95% intervals | Refit status |
| --- | --- | ---: | ---: | ---: | --- |
| NPCI:IMPS:TRANSACTION_VALUE | SARIMA | 12/12 | 12 | 12 | OK |
| NPCI:IMPS:TRANSACTION_VOLUME | Seasonal Naive | 12/12 | 12 | 0 | OK |
| NPCI:NETC:TRANSACTION_VALUE | SARIMA | 12/12 | 12 | 12 | OK |
| NPCI:NETC:TRANSACTION_VOLUME | Naive | 12/12 | 12 | 0 | OK |
| NPCI:UPI:TRANSACTION_VALUE | ARIMA | 12/12 | 12 | 12 | OK |
| NPCI:UPI:TRANSACTION_VOLUME | SARIMA | 12/12 | 12 | 12 | OK |

## Carried-forward warnings

- The frozen registry flagged residual autocorrelation for five series. These are historical diagnostics from the 48-month training window applied as warnings to the refit.
- IMPS volume holdout WAPE rose from 8.45% in training backtests to 14.76% in holdout.
- UPI value historical 80% and 95% intervals covered only 7/12 and 10/12 holdout actuals.
- SARIMA showed sensitivity to convergence and model order during historical validation. The future diagnostics record each frozen specification’s refit outcome and warnings.

Runtime was Python 3.12.6 and statsmodels 0.15.0. The manifest records dependencies, input and output hashes, and per-series refit history hashes.
