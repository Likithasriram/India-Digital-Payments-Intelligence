# Step 19: Unified Digital Payments Analytics

**Status: complete.** On 25 November 2026, the project operator confirmed that production deployment and final read-only validation both passed. Step 20A is documented in the [Power BI connection guide](STEP20A_POWER_BI_CONNECTION_GUIDE.md).

## Architecture

Use conformed dimensions with source-separated facts. Do not create a fact-to-fact relationship or a combined RBI+NPCI transaction total.

| Layer | Grain | Use |
|---|---|---|
| `vw_dpa_dim_month_v1` | One calendar month | Shared month, calendar year, and April–March fiscal-year attributes |
| `vw_dpa_dim_fiscal_year_v1` | One fiscal year | Filters month and RBI FY observations without treating annual figures as months |
| `vw_dpa_dim_payment_channel_v1` | One canonical channel/category key | UPI, IMPS, NETC shared only where RBI category labels match; other RBI categories remain RBI-specific |
| `vw_dpa_dim_metric_v1` | One semantic metric | Standard unit and aggregation guard |
| `vw_dpa_dim_rbi_category_v1` | One RBI source category grain | RBI category, parent, part, and section lineage |
| `vw_dpa_dim_source_v1` | One source workbook/release or NPCI dataset | Source file, sheet, release period, and dataset SHA-256 |
| `vw_dpa_rbi_monthly_fact_v1` | One trusted RBI monthly/as-on observation | Monthly flow, point-in-time stock, international, and fraud measures with separate metric classes |
| `vw_dpa_rbi_fy_fact_v1` | One trusted RBI FY observation | FY flow history; no month-key relationship |
| `vw_dpa_npci_metric_fact_v1` | One NPCI source metric cell | Raw value/status and row-level source lineage, including NULL values |
| `vw_dpa_npci_monthly_fact_v1` | One NPCI channel-month | Volume, value, growth, average ticket, and the scoped three-channel share columns |
| `vw_dpa_forecast_monthly_v1` | One NPCI channel-month-metric actual | Six regular monthly series, with the last 12 months marked as holdout |

Power BI should use single-direction 1-to-many relationships from dimensions to facts. Relate fiscal year to month and the separate RBI FY fact. Relate source lineage to the RBI monthly/FY and NPCI metric-cell facts. The monthly wide NPCI fact has source-file fields for convenience; use the metric-cell fact for exact source-level drill-through.

## Metric handling

- RBI volume reported in lakh is standardized to million (`× 0.1`); RBI infrastructure counts in lakh are standardized to individual counts (`× 100,000`). Crore values remain crore. Original source values, units, raw text, and row lineage are retained.
- NPCI volume is million and value is crore; imported raw cell text and normalized numeric values remain side by side.
- RBI monthly and FY observations are separate. Stocks are point-in-time and non-additive over time. NETC tag issuance is FY-to-date and must not be summed across months. Annual-pass values retain NULLs and their basis remains unspecified.
- Fraud volume/value/frequency/ratios remain fraud measures and are never added to transaction counts/values.
- RBI and NPCI UPI, IMPS, and NETC transaction metrics can be compared after period, scope, and unit alignment, but remain separate series. No cross-source sum is defined.

## Supported KPIs

Monthly volume and value trends, MoM and YoY growth, average transaction value, endpoint CAGR, RBI FY observations, bank participation, infrastructure counts, and separate fraud indicators. NPCI volume/value share is valid only among UPI, IMPS, and NETC when all three channels are present. It is not the full Indian digital-payments market share.

Forecast input is deliberately NPCI-only in v1 because the three series have validated continuous monthly coverage and because overlapping RBI series must not be pooled. Each channel has separate transaction-volume and transaction-value series. There are no future-derived features; April 2025–March 2026 is marked as the 12-month holdout for this snapshot. Fit transformations and lag features on training periods only.

## Validation evidence

| Check | Result | Evidence |
|---|---|---|
| Final production deployment | PASS | Operator confirmation on 25 November 2026 |
| Final production read-only validation | PASS | Operator confirmation on 25 November 2026 |
| Patched production read-only replay before deployment | PASS | Recorded read-only reconciliation |
| Final isolated deployment, read-only validation, rollback and redeployment | PASS | [Unified integration summary](../FINAL_PROJECT_REPORT.md#9-docker-integration-and-environment-validation) |

The saved production replay reconciled all 10,720 trusted RBI observations one-to-one with zero duplicate category keys. It matched seven source counts and 19 source definition hashes to the prior recovery baseline. The replay's zero Step 19 objects was a predeployment check. The final Docker run validated all 19 documented relationships and six NPCI forecast series. These saved audits support the operator's completion record. The final production command output was unavailable in the workspace, so its PASS results are recorded as operator-confirmed.
