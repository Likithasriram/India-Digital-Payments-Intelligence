# Dashboard 08 local installation and visual validation

The four existing MySQL source comparisons passed with zero differences. The two new views returned 1146 in that authenticated run. The SQL migration and DAX are ready. Use the local draft inputs below to start building while view deployment and representative verification are pending.

## 1. Verify the existing database, then install the additive views

1. Use your existing authenticated local Workbench connection for deployment. The unauthenticated terminal probe returned 1045, while the saved authenticated run reached the source views. The validator uses MYSQL_HOST, MYSQL_PORT and MYSQL_USER if configured, otherwise 127.0.0.1:3306 and root. For the post-deployment run, use the authorized account and enter its password at the hidden prompt. Keep credentials out of SQL, scripts and command-line arguments.
2. The saved [Fraud reconciliation](../../outputs/audit/powerbi_fraud_reconciliation.md) already passed the four existing source comparisons. Start with view installation if that run still represents this snapshot. After installation, rerun the verifier and require all six comparisons to pass.
3. In local MySQL Workbench, open that connection with an account already authorized to create views. Unlock it using Workbench's password dialog. In **SCHEMAS**, set **india_digital_payments_db** as the default schema. Open [the SQL migration](../../sql/migrations/2026_12_02_004_create_dashboard08_fraud_views.sql) with **File → Open SQL Script**. Execute the two CREATE VIEW statements in sequence. If either object already exists, inspect its definition and run reconciliation before any change. The migration does not replace objects. The import account must have read privileges for both new views and the underlying objects used by their invoker-security definitions.
4. Run the reconciliation again. Require PASS for all six comparisons. The new status view must have 172 month/metric slots, 158 available and 14 quarantined. The history view must carry 3,588 release candidates. February 2024 must have four QUARANTINED rows and NULL values.

```powershell
.\.venv\Scripts\python.exe -B .\21_validate_powerbi_fraud.py --prompt-password
```

## 2. Build now in Power BI Desktop

### Import and types

1. Open your existing India Digital Payments PBIX/PBIP and save a local working copy. Duplicate Dashboard 07, rename the copy **08 How Safe Are Payments?**, and reuse that page's canvas size, theme, font hierarchy, navigation and card styling. Clear inherited Dashboard 07 page filters, synced slicers, conditional formatting and bookmark assignments on the copy.
2. If the SQL views are deployed, choose **Get Data > MySQL database > india_digital_payments_db**, and import the two views below. To build before deployment, choose **Get Data > Text/CSV > Transform Data** for each local draft file. Set **Data Type Detection** to **Do not detect data types** if shown, or remove the automatically generated **Changed Type** step before applying the types below. Keep the query names exactly as shown in both import modes.

| Exact Power Query name | Local draft input | Types |
| --- | --- | --- |
| `vw_dpa_rbi_fraud_monthly_status_v1` | Generate locally | Date for `month_key`; Decimal Number for `standardized_value`; Whole Number for `source_row`; Text for all other fields |
| `vw_dpa_rbi_fraud_release_history_v1` | Generate locally | Date for `month_key`; Decimal Number for `numeric_value_v1`; Whole Number for `source_row` and `column_position`; Text for all other fields |

The CSV files are build inputs derived from the existing cleaned extract. Add a temporary footer label **Draft data source: local RBI extract** while using them. Keep empty cells as null. For any blank strings left by CSV import in value or lineage fields, replace the empty string with null before changing types. Interpret decimals with **English (United States)** locale if the workstation uses a decimal comma.

3. The existing model supplies `vw_dpa_dim_month_v1` and `vw_dpa_dim_fiscal_year_v1`. Set the month dimension's `month_key` display format to **MMM yyyy** if that already matches the project's date format. Otherwise create a display-only column `Fraud Month Label = FORMAT('vw_dpa_dim_month_v1'[month_key], "MMM yyyy")` and sort it by `month_key` for labels where needed. Use the original `month_key` field, with **Date Hierarchy** deselected, on the matrix rows and trend axes so DAX month scope works.
4. After deployment, keep the two query names and replace the CSV **Source** and navigation steps with the equivalent MySQL view sources in Power Query. Retain the final column names and types. Refresh, rerun the read-only validator and repeat the screenshot cases against the SQL-fed page. Remove any draft-source label after migration and verification.

### Relationships

In Model view, create two **active, single-direction, one-to-many** relationships:

- `vw_dpa_dim_month_v1[month_key]` ? `vw_dpa_rbi_fraud_monthly_status_v1[month_key]`.
- `vw_dpa_dim_month_v1[month_key]` ? `vw_dpa_rbi_fraud_release_history_v1[month_key]`.

Keep the existing FY dimension-to-month relationship. Remove unintended automatic relationships for the new tables. Keep the two new facts separate and use no direct links to NPCI facts.

### Measures and visual fields

Add each block in the [copy-ready DAX file](DASHBOARD08_DAX.md) through **Modeling > New measure**, in the order shown. Set the listed model format strings. For the following visuals, set **Display units = None** so Power BI preserves the named units.

| Area and visual | Title | Fields and formatting |
| --- | --- | --- |
| Header, text box | How Safe Are Payments? | Subtitle **RBI-reported domestic payment fraud**. Match Dashboard 07 heading sizes, margins and theme. |
| Slicer 1, dropdown | Financial year | `vw_dpa_dim_fiscal_year_v1[fiscal_year_label]`. Default clear. Allow multi-select. |
| Slicer 2, Between | Observation month | `vw_dpa_dim_month_v1[month_key]`; use Date, without hierarchy. Set page filter to 1 Sep 2022?1 Mar 2026 for the approved coverage and leave the slicer at its full span. |
| KPI label, card | Observation month and coverage | **Fraud Card Coverage**. Display the shared month and available/quarantined slots. |
| KPI 1, card | Reported fraud transactions (lakh) | **Fraud Volume (Lakh) Card**; two decimals. |
| KPI 2, card | Reported fraud value (INR crore) | **Fraud Value (Crore) Card**; two decimals. |
| KPI 3, card | One fraud in every X payments | **RBI Frequency Card**; whole payments. |
| KPI 4, card | Fraud-to-payment value (bps) | **RBI FTS (bps) Card**; three decimals. |
| Trend 1, line or markers | Reported fraud transactions by month (lakh) | X = month key; Y = **Fraud Volume (Lakh) Monthly**; two decimals. |
| Trend 2, line or markers | Reported fraud value by month (INR crore) | X = month key; Y = **Fraud Value (Crore) Monthly**; two decimals. |
| Trend 3, line or markers | Payments per reported fraud by month | X = month key; Y = **RBI Frequency Monthly**; whole payments. |
| Trend 4, line or markers | RBI fraud-to-payment value by month (bps) | X = month key; Y = **RBI FTS (bps) Monthly**; three decimals. |
| Matrix | Monthly fraud metrics and coverage | Rows: FY label, then month key. Values: **Fraud Volume (Lakh) Matrix**, **Fraud Value (Crore) Matrix**, **RBI Frequency Matrix**, **RBI FTS (bps) Matrix**, **Fraud Coverage**. Enable FY subtotals; disable grand total. |
| Hidden drill-through page, table | RBI fraud release history | Drill-through field: month dimension month key. Table fields: history `metric_key`, `reporting_period`, `release_status`, `conflict_reason`, `source_file`, `source_sheet`, `source_row`, `column_position`, `source_unit`, `value_raw`. Set row and column identifiers to **Don't summarize**. Add a Back button. |

Sort all trends and month rows ascending by month key. Add **Fraud Coverage** to each trend's tooltip. Enable **Show items with no data** for the matrix month row, so February 2024 stays visible with 0/4 coverage and blank numeric cells. Verify gaps on the trend visuals. If the line visual joins missing points, switch to markers without lines or monthly columns. Keep frequency and FTS on separate scales and retain their original monthly units.

### Layout, interactions and reset

Use the duplicated page grid. Place the title and subtitle at top, then FY, observation month and Reset on one row. Below the shared anchor, align four equal KPI cards. Place trends in a two-by-two grid, with volume/value above frequency/FTS. Put the coverage matrix below the trends and the source/insight text in the existing footer style. Match the original page's theme colors, borders, fonts and padding by copying its formatting. Keep the existing navigation controls and postpone global navigation changes to Dashboard 00.

In **Format > Edit interactions**, set both slicers to filter all four cards, the coverage card, all four trends and the matrix. Disable filtering from visuals back to the slicers and between charts, matrix and cards. Use drill-through for release evidence. For Reset, clear both slicers, save a new bookmark with **Data** and **Current page** enabled and only the two slicers under **Selected visuals**. Assign the copied reset button to the new bookmark and test it independently of Dashboard 07.

## 3. Source and insight wording

**Source:** Reserve Bank of India, Payment System Indicators, Domestic Payment Frauds (CPFIR). Provisional. September 2022 to March 2026 observations. Fraud attempts excluded. Coverage reflects RBI's published reporting population. Conflicting histories are withheld. Reported fraud value describes the amount in the published fraud records.

**Insight, to publish after fresh SQL parity:** Across the two complete fiscal years, reported fraud volume rose 6.58% while reported fraud value fell 6.83%. The published frequency and FTS describe separate monthly exposure measures. This comparison alone cannot establish whether payments became safer.

## 4. Representative screenshots

Capture the slicers, shared card month, cards, visible blank state and matrix in each case. Record observed values individually and compare at displayed precision. Store screenshots with their date and filter context under the local audit directory. Mark each case PASS or FAIL based on what was displayed.

| Case | Source expectation |
| --- | --- |
| Default / reset | March 2026 shared anchor. 2.59 lakh, 337.21 crore, 103,466 payments per fraud and 0.097 bps. Coverage 4/4 available. |
| February 2024 only | February 2024 anchor. Four blanks. Coverage 0/4 available and four quarantined; verify the trend gap under a wider selection. |
| January 2024 only | Both monetary value and volume display numeric values; frequency and FTS are blank. Coverage 2/4 available and two quarantined. |
| FY 2025-26 | March 2026 card anchor. Matrix FY subtotals 29.38 lakh and 4,494.39 crore. Both ratio subtotals blank. |
| FY 2023-24 | March 2024 card anchor. Both fiscal-year volume/value subtotals blank due to February conflict; ratio subtotals also blank. |
| May 2023 or November 2025 | Observation rows are present via later release history even though standalone source release files are absent. Verify lineage dates differ from observation dates. |
| Restore defaults | After a month and FY filter, use Reset. Expect the March 2026 anchor and original default card values. |

Retain the original workbook audit and prior-dashboard verification limitations. This matrix tests only the representative visual cases above.

## Local Dashboard 08 extracts

Regenerate the two local extracts from the validated Dashboard 08 monthly-status and release-history reporting views. Follow the [setup guide](../SETUP_AND_EXECUTION_GUIDE.md#regenerate-local-artifacts) for source acquisition, ETL and database prerequisites.
