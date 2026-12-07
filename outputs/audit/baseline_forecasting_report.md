# NPCI baseline forecasts

Input source is **LIVE_MYSQL**.

April 2021–March 2025 provides 48 training observations per series. The fixed forecast origin is March 2025, after that month's actual is available. Forecast targets are April 2025–March 2026. Holdout actuals are joined for scoring after forecasts are generated. Each CSV records its input source.

The training backtest expands from 24 months and issues 12-step forecasts at 13 monthly origins from March 2023 to March 2024. Metrics pool all 156 origin–target forecasts per model and series. Overlapping target months are scored once per forecast origin. The comparison uses training backtest MAE to choose a baseline per series, with ties resolved in Naive, Seasonal Naive, Drift order. Holdout scores are reported separately.

Naive carries the last observation forward. Seasonal Naive repeats the last 12 observed months. Drift extrapolates the average monthly change from the first to the last training observation. Every model operates in the original units without rounding or clipping predictions.

MAPE omits zero actuals and reports the eligible count. sMAPE treats two zeros as zero error. MAPE and WAPE remain blank when their denominators are unavailable. MAE and RMSE use original units.

| Series | Unit | Lowest training backtest MAE | Backtest MAE | Holdout MAE for that model |
| --- | --- | --- | ---: | ---: |
| NPCI:IMPS:TRANSACTION_VALUE | crore | Drift | 37,999.74 | 79,585.21 |
| NPCI:IMPS:TRANSACTION_VOLUME | million | Seasonal Naive | 42.25 | 60.81 |
| NPCI:NETC:TRANSACTION_VALUE | crore | Drift | 355.00 | 466.88 |
| NPCI:NETC:TRANSACTION_VOLUME | million | Naive | 20.29 | 15.12 |
| NPCI:UPI:TRANSACTION_VALUE | crore | Drift | 65,274.55 | 132,939.31 |
| NPCI:UPI:TRANSACTION_VOLUME | million | Drift | 713.50 | 474.79 |
