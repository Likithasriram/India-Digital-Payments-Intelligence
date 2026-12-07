# Dashboard 08 - How Safe Are Payments?

**Status: proposed for approval.** Scope is RBI-reported domestic payment fraud through March 2026. [Fraud reconciliation](../../outputs/audit/powerbi_fraud_reconciliation.md)

## Business objectives

- Show how reported domestic fraud volume and value move over time, and whether those measures move together.
- Show the RBI-reported count frequency and value-based FTS for a clearly identified observation month.
- Make unavailable metrics, cross-release conflicts, and partial fiscal years visible before readers compare periods.
- Give reviewers enough lineage to trace a displayed number to the accepted RBI release and original cell.

## KPI cards and measure definitions

Use one shared anchor: the latest observation month in the current selection within September 2022–March 2026. All four cards show that same month. If a metric is unavailable at the anchor, show blank with a coverage explanation. The default is March 2026. The anchored month never steps backward to fill an individual card.

| Card | Measure and format | Default source reference |
| --- | --- | ---: |
| Reported fraud transactions | FRAUD_VOLUME in lakh. Convert the unified million value × 10 | 2.59 lakh (259,380 at full count precision) |
| Reported fraud value | FRAUD_VALUE in INR crore | 337.21 crore |
| One in every X payments | FRAUD_FREQUENCY, whole payments per fraud at display precision | 103,466 |
| Fraud-to-payment value | FRAUD_TO_PAYMENT_BPS, basis points to three decimals | 0.097 bps |

The default source references matched the original March 2026 workbook. A separate coverage label reports months available/selected by metric. Currency and counts remain distinct. Only the volume/value summaries can aggregate across a complete selection.

## Visuals and interactions

Use the recurring dashboard structure from the project: title and question, compact slicer/reset row, KPI cards, trends, matrix, then a short source and insight band. Confirm actual colors, typography, navigation targets, tooltips, bookmark behavior and visual spacing against the local Dashboards 01–07 Power BI file once it is available.

1. Upper trends: separate aligned monthly lines for fraud volume (lakh) and value (crore), with a shared observation-month axis. Show gaps at quarantined or unavailable points and no interpolation across them.
2. Lower trends: small aligned monthly panels for RBI frequency and FTS, with separate axes and clear direction labels. One in more payments means a lower reported incidence count relative to payments.
3. Matrix: FY → observation month with volume, value, frequency, FTS, and coverage. For month rows show accepted metrics. FY totals for volume/value require all 12 accepted months. Suppress rollups for the ratios. If a filtered subset is shown as a selected-month total, label it explicitly and require all selected months.
4. Tooltip or drill-through: observation month, workbook release month, source title, source unit and accepted/quarantined status. Keep conflicting versions on a lineage detail view with raw values, separate from charts and KPI measures.
5. Slicers: observation FY and observation month/range only; fiscal years are April–March. Set initial date coverage to September 2022–March 2026. An explicit no-data state covers dates outside the available series. Do not offer instrument, NPCI channel, or geography slicers for the domestic fraud aggregate. Keep release version selection on the lineage detail only. Reset clears the date filters and restores the default view.

## SQL and model proposal

The existing `vw_dpa_rbi_monthly_fact_v1` supports the core metrics. Filter `layout = 'FRAUD_MONTHLY'`, accepted category/metric keys, and the March 2026 cutoff. Use the current Month, FY, Metric, RBI Category and Source dimensions. The channel dimension has one selected fraud category; keep unrelated channel filters out of this page.

No new SQL object is required for the cards or charts. If the coverage and lineage visuals are approved, prefer a Power Query import of read-only projections or propose separate reporting views for review:

- `vw_dpa_rbi_fraud_monthly_status_v1` (proposed) — observation month × four metrics. Use a month/metric scaffold, left join the trusted facts, preserve NULL values and expose distinct statuses for available, quarantined and unavailable. Include accepted source lineage. Validate uniqueness before import.
- `vw_dpa_rbi_fraud_release_history_v1` (proposed) — one source release/metric/month candidate. Project source row, raw and parsed values, flags and resolution from lineage/conflict views. Keep it out of quantitative KPI aggregation.

The existing projections and the proposed views must never select a preferred release as a substitute for an unresolved trusted value. Keep all relationships single direction, with filters flowing from dimensions to facts.

## DAX specification

Pin each measure to the domestic fraud category and its metric key. Use the existing fact columns `month_key`, `category_key`, `metric_key` and `standardized_value`. Template below illustrates the row guard for volume; other metrics use the same guard, omit the volume unit multiplier, and substitute their exact key.

```dax
Fraud Volume (Lakh, Month) =
VAR RowsForMetric =
    CALCULATETABLE (
        'vw_dpa_rbi_monthly_fact_v1',
        KEEPFILTERS ( 'vw_dpa_rbi_monthly_fact_v1'[layout] = "FRAUD_MONTHLY" ),
        KEEPFILTERS ( 'vw_dpa_rbi_monthly_fact_v1'[metric_key] = "FRAUD_VOLUME" ),
        KEEPFILTERS (
            'vw_dpa_rbi_monthly_fact_v1'[category_key]
                = "b06ac06a9f7b686e8bd44e7a3d51306aa5fd2b60026b7df8cfd4ce00cba18b62"
        )
    )
RETURN
    IF (
        HASONEVALUE ( 'vw_dpa_dim_month_v1'[month_key] ) && COUNTROWS ( RowsForMetric ) = 1,
        10 * MAXX ( RowsForMetric, 'vw_dpa_rbi_monthly_fact_v1'[standardized_value] )
    )
```

- **Month measures:** Fraud Volume, Fraud Value, RBI Fraud Frequency and RBI FTS. Return blank for zero rows or multiple accepted rows. Nonblank source zeros, if ever present, preserve zero.
- **Card measures:** Filter the month dimension to the shared latest eligible month using `MAXX` over selected month keys and `KEEPFILTERS` on that anchor; evaluate the corresponding monthly measure. Show the anchor independently of metric availability.
- **Coverage:** Count selected dates and dates with one accepted observation using `COUNTROWS(FILTER(VALUES(...), NOT ISBLANK(CALCULATE([Monthly Measure]))))`. Use the status scaffold for reasons, including conflict.
- **Complete-selection totals:** Iterate selected month keys with `SUMX` only when accepted-month count equals the nonzero selected-month count. For the FY matrix total, require all 12 months even if a filter removes part of the FY. Use `ISINSCOPE` to dispatch month versus FY and suppress ratio totals.
- **Optional YoY for volume/value:** Compare complete fiscal years or the identical calendar month in the previous year. Reset both FY and month context before applying the prior key; use `DIVIDE` with blank for missing or zero baseline. No aggregated frequency/FTS or newly derived fraud-rate measure is proposed.

## Attribution and business insight copy

Source label: “Reserve Bank of India, Payment System Indicators, Domestic Payment Frauds (CPFIR). Provisional. Observation coverage September 2022–March 2026. Attempts excluded. See coverage for conflicts and missing values.” Add the source entity scope in the footer or tooltip and link to workbook-level provenance in project documentation.

Candidate insight, pending live parity: “Across the two complete fiscal years, reported fraud volume rose 6.58%, while reported fraud value fell 6.83%. These measures describe reported activity and should be read alongside the published monthly frequency and FTS.” A second optional insight can contrast the September 2025 volume peak with the May 2024 value peak, with trusted-series scope and conflict caveat.

## Validation and approval gates

1. **Read-only live reconciliation:** Compare all cleaned fraud lineage rows by observation key and release, match the 158 accepted rows including exact keys and standardization, confirm 14 conflicting metric-months / 336 candidate rows and all nulls, and verify Power BI dimension join coverage. Reproduce the four March 2026 cards against workbook cells C161:F161. Fresh SQL access is pending valid authentication.
2. **Period tests:** Full reset; March 2026; February 2024 (all four missing); January 2024 (volume/value only); earliest September 2022; missing-file months May 2023 and November 2025 carried in later releases; full FY 2025–26; incomplete FY 2023–24; FY 2022–23 partial coverage; and dates outside the fraud range. Expect FTS/frequency totals to remain blank and FY volume/value totals to require 12 trusted months.
3. **Visual checks:** Confirm slicer reset, gap rendering, month labels, ratio direction and units, drill-through lineage, and no inappropriate category or channel filters. Compare independent screenshots only for selected scenarios and record any unobserved coverage explicitly.
4. **Approvals:** Confirm the domestic-only page and card anchor convention, approve the conflict treatment and coverage visual, and supply the current Power BI file for styling and independent screenshot verification. Review any proposed database view separately. This document introduces no implementation changes.
