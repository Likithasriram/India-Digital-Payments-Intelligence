# Step 20A Power BI connection guide

Use the native **MySQL database** connector in **Import** mode for all 11 unified views in `india_digital_payments_db`. The MySQL connector supports Import. Apply that mode to the RBI lineage facts as well.

## Connection prerequisites

- Use Power BI Desktop on an approved workstation and verify that Oracle MySQL Connector/NET is available to that installation. A PowerShell provider check is `[System.Data.Common.DbProviderFactories]::GetFactoryClasses() | Where-Object InvariantName -Match 'MySql'`. Confirm the connector can open if the provider listing is inconclusive.
- Obtain the approved DNS hostname and port, network access, and an existing dedicated read-only MySQL account from the database owner. The account should have effective `SELECT` on the 11 views below and no write or administrative privileges. Use the approved private network or VPN and trusted TLS certificate chain. Stop if Power BI offers an unencrypted connection or the certificate cannot be verified.
- Use **Database** authentication with the dedicated account. Enter credentials only in the Power BI credential dialog. Keep credentials out of M code, project files, and screenshots. Treat the PBIX as a copy of the imported data and store it in the approved location.
- For later Power BI Service refresh against a private server, plan for a standard on-premises data gateway with Connector/NET, network reachability, and the same approved read-only access. Desktop preparation does not require gateway setup. [Microsoft MySQL connector documentation](https://learn.microsoft.com/en-us/power-query/connectors/mysql-database)

## Connect and select the views

In Power BI Desktop, choose **Home → Get data → More → Database → MySQL database**. Enter the approved server and port and the database `india_digital_payments_db`. Use the Navigator to select the views below and choose **Transform Data**. Review each preview and its types before **Close & Apply**. Use the Navigator views directly and leave the native SQL field blank.

| Required view | Grain | Reference rows¹ |
| --- | --- | ---: |
| `vw_dpa_dim_month_v1` | Calendar month | 70 |
| `vw_dpa_dim_fiscal_year_v1` | Financial year | 6 |
| `vw_dpa_dim_payment_channel_v1` | Channel key | 88 |
| `vw_dpa_dim_metric_v1` | Metric key | 10 |
| `vw_dpa_dim_rbi_category_v1` | RBI category key | 88 |
| `vw_dpa_dim_source_v1` | Source lineage key | 71 |
| `vw_dpa_rbi_monthly_fact_v1` | Trusted monthly or as-on RBI observation | 10,058 |
| `vw_dpa_rbi_fy_fact_v1` | Trusted RBI financial-year observation | 662 |
| `vw_dpa_npci_metric_fact_v1` | NPCI source metric cell | 660 |
| `vw_dpa_npci_monthly_fact_v1` | NPCI channel-month | 180 |
| `vw_dpa_forecast_monthly_v1` | NPCI channel-month-metric target | 360 |

¹ Row counts are from the final audited Docker snapshot and serve as a first-import check for the same source snapshot. [Unified integration summary](../FINAL_PROJECT_REPORT.md#9-docker-integration-and-environment-validation)

## Power Query types

| Tables | Columns and target types |
| --- | --- |
| Month dimension | **Date** for `month_key`. **Whole Number** for calendar year/month, fiscal year start and fiscal month number. **Text** for month name and fiscal year. |
| Fiscal-year dimension | **Whole Number** for `fiscal_year_start`. **Text** for the fiscal-year key and label. |
| Channel, metric, RBI category and source dimensions | **Text** for keys, labels, source category and parent codes, hierarchy metadata, source names, release period and dataset hash. Keep hierarchy flags in their source text form. |
| RBI monthly and FY facts | **Date** for the monthly fact's `month_key`. **Text** for observation and relationship keys, FY labels, release periods, metric/unit fields, source text and provenance flags. **Decimal Number** for `source_numeric_value`, `standardized_value` and `channel_transaction_value`. |
| NPCI metric fact | **Date** for `month_key`. **Decimal Number** for `standardized_value`. **Text** for keys, source display values, labels, units, status and hashes. |
| NPCI monthly fact | **Date** for `month_key`. **Whole Number** for calendar and fiscal ordinals. **Decimal Number** for transaction amounts, volumes, growth, ticket, share and reported count fields. **Text** for keys, fiscal-year labels, scopes, origins and measurement bases. |
| Forecast fact | **Date** for `month_key`. **Decimal Number** for `actual_value`. **Text** for series and relationship keys, units, source fields, partition and leakage guard. |

Use **Whole Number** for numeric source row ordinals and convert NPCI `is_current_partial` from 0/1 to **True/False** consistently. Keep NULLs as blanks. Preserve exact text in observation keys and lineage columns, including spaces and leading zeros. The RBI observation key is the original composite source identifier. The NPCI observation key is a SHA-256 hash. Power BI Decimal Number uses floating-point representation, so retain source display text for exact audit comparisons. The SQL columns can carry more precision than Power BI's decimal model type, and Fixed Decimal would round to four decimal places.

## Modeling review before loading

- Use the 19 documented single-direction one-to-many relationships and check matching types on both ends. Review any relationship Power BI proposes automatically. Keep RBI FY on its fiscal-year key and keep the RBI and NPCI facts separate. [Relationship model](step19_relationship_model.json)
- For RBI channel totals, filter to the intended transaction metric and use `channel_transaction_value`. Use `standardized_value` under a single RBI category for category reporting. Keep stock, fraud and cumulative NETC counts at their documented grains. Treat NPCI share columns as percentage points and divide by 100 in a percentage-formatted measure. Use that share at channel-month grain. [KPI dictionary](step19_kpi_dictionary.csv) · [Data dictionary](step19_data_dictionary.csv)
- The month view is month-grain. The classic DAX date-table setup requires a contiguous daily date column. For the supplied MoM and YoY examples, use explicit previous-month keys against the month dimension, or plan a separate contiguous daily date table with a deliberate month filter design before using classic `DATEADD`. [DAX examples](step19_dax_measures.md) · [Microsoft guidance on date tables](https://learn.microsoft.com/en-us/power-bi/transform-model/desktop-date-tables)

## Dashboard validation progress

Dashboard 07 Banking & Infrastructure is complete. Source-to-MySQL reconciliation passed with 564 calculated checks, and representative screenshot verification passed for four filters. Exhaustive chart-point verification and exact individual values for the overlapping April 2021 growth index markers remain unverified. [Project progress tracker](PROJECT_PROGRESS.md) · [Dashboard 07 audit](../../outputs/audit/powerbi_infrastructure_reconciliation.md)
