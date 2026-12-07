# India Digital Payments Intelligence

*An End-to-End Data Engineering, Business Intelligence, Predictive Analytics and Generative AI Solution*

## 1. Executive Summary

India Digital Payments Intelligence brings together official payment statistics, traceable SQL reporting, interactive Power BI analysis, monthly forecasting, and source-cited question answering. It enables analysts to compare UPI, IMPS, and NETC activity while retaining the distinct measurement scope of RBI and NPCI publications.

The source inventory contains 84 files. The saved RBI indicator extraction processed 56 workbooks into 33,420 long-format rows. Historical NPCI reporting used 15 workbooks across three products and produced 180 channel-month records containing 660 metric cells. The Power BI workbook has a Home screenshot and screenshots for nine analytical dashboards. The forecasting workflow selected models for six volume and value series. The AI workflow produced three grounded answers and three appropriate abstentions in its six representative live cases.

This report draws results from saved run artifacts, reconciliation records, and operator-confirmed observations. Verification coverage varies by component. [ETL status](../outputs/audit/rbi_etl_run_status.txt) · [NPCI integration summary](FINAL_PROJECT_REPORT.md#9-docker-integration-and-environment-validation) · [Testing and verification scope](FINAL_PROJECT_REPORT.md#14-testing-validation-and-quality-assurance) · [AI validation](../outputs/ai/final_ai_validation_report.md)

## 2. Business Problem and Project Objectives

Payment statistics arrive in workbooks and reports whose units, time grains, layouts, and revision practices vary. Comparing channels without reconciling these differences can double-count activity, mix cumulative issuance with period flows, or turn unpublished or disputed values into apparent zeros. Point forecasts introduce a further risk when uncertainty, scope, and historical error are hidden from the reader.

The project objectives were to preserve publisher lineage through cleaning and reporting, define comparable business metrics, expose reporting gaps and revisions, assess forecasting methods on chronological backtests, and provide an evidence-grounded interface for questions about published RBI material.

## 3. Project Scope and Deliverables

| Workstream | Implemented deliverable | Scope boundary |
| --- | --- | --- |
| Source collection and ETL | Raw inventory, workbook audits, layout manifest, one RBI and three NPCI cleaned extracts | The seven UPI Operations workbooks are collected separately from the historical monthly NPCI ETL. |
| Database and reporting | Versioned migrations, rollback scripts, source lineage, trusted observations, unified dimensions and facts, fraud and ML views | Counts and reconciliations refer to specific source snapshots and environments. |
| Business intelligence | Power BI workbook, ten screenshots, connection and model guidance, reconciliation records | Visual checks cover documented scenarios and observed measures. |
| Predictive analytics | Chronological backtests, frozen model registry, future forecasts, diagnostics, anomaly outputs | Six monthly NPCI volume and value series. |
| Generative AI | Prepared corpus, public-source retrieval, GroqCloud client, terminal RAG, and validation report | Public excerpts from two RBI reports are eligible for cloud generation. |

[Collection README](../README_DATA_COLLECTION.txt) · [Setup and execution guide](SETUP_AND_EXECUTION_GUIDE.md) · 

## 4. Technology Stack and System Architecture

| Layer | Technology and responsibility |
| --- | --- |
| Ingestion | Python 3.12 and Excel readers for inventories, layout inspection, numeric parsing, and CSV extraction. |
| Database | MySQL, versioned SQL and Python deployment wrappers for lineage, reporting views, and validation. |
| Integration | Docker harnesses using MySQL 8.0.44 for isolated schema and lifecycle checks. |
| Analytics | Power BI Desktop, MySQL Import mode, Power Query typing, and DAX measures. |
| Forecasting | NumPy and statsmodels for baseline comparisons, ARIMA, SARIMA, diagnostics, and forecast generation. |
| AI | pypdf for reviewed excerpts, SQLite FTS5/BM25 for retrieval, and the Groq SDK for GPT-OSS 20B generation. |

The analytics path runs from original workbooks through cleaned CSVs, MySQL reporting views, and Power BI. Monthly NPCI reporting also supplies historical observations to the forecasting workflow, whose frozen results feed dedicated reporting views. The document path prepares and searches its corpus locally, sends selected public evidence to GroqCloud, then validates and renders citations locally.

![End-to-end system architecture](diagrams/01-system-architecture.png)

*Figure 1. Source inputs, analytics and forecasting paths, and the GroqCloud boundary.* [Editable SVG](diagrams/01-system-architecture.svg)

## 5. Data Sources and Data Collection

| Source family | Files | Use in this project |
| --- | ---: | --- |
| RBI Payment System Indicators | 56 | Layout-aware extraction and RBI reporting, including payment, infrastructure and fraud observations. |
| RBI Annual Reports | 6 | Reference collection. Reviewed narrative from FY 2024–25 and FY 2025–26 was included in the AI corpus. |
| NPCI UPI historical | 5 | Historical monthly UPI analytics and forecasting inputs. |
| NPCI IMPS | 5 | Historical monthly IMPS analytics and forecasting inputs. |
| NPCI NETC | 5 | Historical monthly NETC analytics and forecasting inputs. |
| NPCI UPI Operations 2026 | 7 | Collected daily and monthly statistics, uptime and downtime, and mandate workbooks. Separate from the historical monthly ETL. |
| **Total collected** | **84** | The collection includes analytical inputs and reference material. |

The inventory and layout manifest support matching local workbooks to expected files and source periods. The RBI archive in the collection starts in June 2021. Historical NPCI reporting covers 60 months per product, April 2021 through March 2026. The two date ranges describe different source families. [Collection README](../README_DATA_COLLECTION.txt) · [Source acquisition and inventory steps](SETUP_AND_EXECUTION_GUIDE.md#acquire-the-source-snapshots) · [Source acquisition instructions](SETUP_AND_EXECUTION_GUIDE.md#acquire-the-source-snapshots)

## 6. Data Engineering and ETL Pipelines

The inventory and workbook audit scripts inspect source files and sheet structure. The manifest records layout and period information consumed by the RBI extractor. The extractor checks the workbook against the expected layout, normalizes rows to a long observation format, retains source coordinates, and emits header maps and data-quality diagnostics. Its saved run loaded 56 files and 246 sections with zero file or section failures, producing 33,420 rows.

The NPCI monthly extractor classifies fields by product and metric, parses numeric values, derives calendar and fiscal periods, and writes separate UPI, IMPS, and NETC CSVs. The import reshapes the records to source metric cells and uses a SHA-256 observation key based on product, period, metric, and source coordinates. The saved integration test recorded 660 metric cells and preserved 52 blank numeric values.

![Data engineering and source lineage](diagrams/02-data-engineering-lineage.png)

*Figure 2. Workbook coordinates and quality status through extraction and SQL reporting.* [Editable SVG](diagrams/02-data-engineering-lineage.svg)

[Inventory script](../01_dataset_inventory.py) · [Layout manifest script](../03_layout_manifest.py) · [NPCI ETL](../04_npci_monthly_etl.py) · [RBI ETL](../05_rbi_payment_indicators_etl.py) · [NPCI importer](../npci_monthly_import.py)

## 7. Data Quality, Cleaning and Standardization

- **Period and grain.** Monthly flow, as-on stock, cumulative issuance, and fiscal-year metrics retain their measurement basis. Fiscal years run April through March. Partial periods and missing history affect eligibility for comparisons.
- **Units and precision.** Lineage retains the original text and unit. For comparable RBI transaction volume, lakh converts to million by multiplying by 0.1. Infrastructure counts expressed in lakh convert to individual counts by multiplying by 100,000. Crore values retain their scale in the reporting facts. Dashboard conversions use the measure’s stated scope and display unit.
- **Blanks and conflicts.** Missing or malformed values remain blank with lineage and quality status. The tested RBI reporting layer separated 51 conflict groups comprising 410 candidate rows from trusted observations. Fraud reconciliation identified 14 conflicting metric-months covering 336 candidates. February 2024 retains four blank fraud metrics, which the dashboard shows as quarantined.
- **Revisions and comparability.** Release observations preserve revision history. NETC FASTag issuance has a documented measurement-basis discrepancy. Its series must be interpreted using the recorded basis.

[RBI conflict and quarantine summary](../outputs/audit/rbi_docker_integration_summary.txt) · [RBI integration summary](../outputs/audit/rbi_docker_integration_summary.txt) · [Fraud reconciliation](../outputs/audit/powerbi_fraud_reconciliation.md) · [NETC reconciliation](../outputs/audit/powerbi_netc_reconciliation.md)

## 8. MySQL Database Design and SQL Analytics

The schema `india_digital_payments_db` separates raw observations, source lineage, release-level views, and business reporting. The saved RBI integration reconciled 33,420 raw records, 33,417 numeric-view records, 33,007 release observations, and 10,720 trusted observations. The trusted RBI facts comprise 10,058 monthly/as-on rows and 662 fiscal-year rows in the documented unified snapshot.

The unified layer exposes 11 views spanning month, fiscal year, channel, metric, RBI category and source dimensions, and separate RBI and NPCI facts. NPCI views support growth, weighted average transaction value, and share within the three-product scope. The modeling guide defines 19 single-direction relationships. Fraud reporting adds month-status and release-history views. The ML reporting layer separates actual, holdout, and future points and exposes interval and anomaly views.

![Logical database and data model](diagrams/03-logical-data-model.png)

*Figure 3. Separate RBI and NPCI facts, shared dimensions, and the fraud and ML reporting extensions.* [Editable SVG](diagrams/03-logical-data-model.svg)

[Unified SQL migration](../sql/migrations/2026_11_24_003_create_unified_analytics_v1.sql) · [Connection and model guide](powerbi/STEP20A_POWER_BI_CONNECTION_GUIDE.md) · [Fraud migration](../sql/migrations/2026_12_02_004_create_dashboard08_fraud_views.sql) · [ML migration](../sql/migrations/2026_12_03_005_create_dashboard09_ml_reporting_v1.sql)

## 9. Docker Integration and Environment Validation

| Component | Saved verification | Coverage |
| --- | --- | --- |
| RBI reporting | Isolated Docker PASS | MySQL 8.0.44 with `ONLY_FULL_GROUP_BY`. Validated lineage and conflict controls, zero numeric conversion mismatches, rollback, and redeployment. |
| NPCI monthly | Isolated Docker PASS | Validated 660 cells, 180 channel-month records, repeat import, rollback of reporting views, and redeployment. |
| Unified analytics | Isolated Docker PASS | Validated the 11-view layer, 19 documented relationships, and six forecast series. |
| Dashboard 09 ML | Standalone MySQL PASS | Tested lifecycle, parity, NULL handling, anomaly deduplication, repeat import, and conflicting-release rejection. Docker-specific execution remains unverified. |

[RBI Docker summary](../outputs/audit/rbi_docker_integration_summary.txt) · [NPCI integration summary](FINAL_PROJECT_REPORT.md#9-docker-integration-and-environment-validation) · [Unified integration summary](FINAL_PROJECT_REPORT.md#9-docker-integration-and-environment-validation) · [Dashboard 09 integration evidence](powerbi/DASHBOARD09_ML_REPORTING_V1.md)

## 10. Exploratory Data Analysis and Business Insights

Exploration used workbook profiling, tabular quality and coverage audits, and reconciled Power BI views. The comparisons below describe the historical data and its defined filters.

| Observation | Analytical interpretation |
| --- | --- |
| April 2021–March 2026 totals were 73,355.34 crore transactions and ₹1,311.84 lakh crore in value across UPI, IMPS, and NETC. Weighted transaction value was ₹1,788.34. | Dividing aggregate rupee value by aggregate transaction count gives each transaction equal weight. |
| UPI contributed 93.84% of transaction volume and 76.09% of value within those three products. IMPS contributed 3.67% of volume and 23.67% of value. | Volume share and value share describe distinct aspects of channel usage. |
| Three-channel transaction volume increased 28.26% in FY 2025–26 versus FY 2024–25. March 2026 was the peak month in the saved full-period comparison. | Complete fiscal-year comparisons and calendar-period peaks answer different business questions. |
| The March 2026 fraud display reconciled 259,380 transactions, ₹337.21 crore in fraud value, an FTS of 0.097 basis points, and 103,466 payments per fraud. | Fraud count, value, and frequency require separate denominators and source coverage checks. |

[India at a Glance reconciliation](../outputs/audit/powerbi_india_at_a_glance_reconciliation.md) · [Payment Patterns reconciliation](../outputs/audit/powerbi_payment_patterns_reconciliation.md) · [Fraud reconciliation](../outputs/audit/powerbi_fraud_reconciliation.md)

## 11. Machine Learning and Time-Series Forecasting

The six monthly series combine volume and value for UPI, IMPS, and NETC. The comparison used naive, seasonal naive, and drift baselines and ARIMA and SARIMA model families. Rolling origins used only history available at the forecast date. Statistical tuning used an inner validation window, then refit on the history available at that origin. Model selection used the lowest complete training backtest WAPE. April 2025–March 2026 provided a separate fixed-origin holdout. The frozen comparison reconciled 30 series/model combinations, 4,680 backtest forecasts, and 360 holdout forecasts.

| Series | Selected model | Best baseline | Backtest WAPE | Relative reduction vs baseline | Holdout WAPE |
| --- | --- | --- | ---: | ---: | ---: |
| IMPS value | SARIMA | Drift | 3.86% | 41.65% | 2.61% |
| IMPS volume | Seasonal naive | Seasonal naive | 8.45% | 0.00% | 14.76% |
| NETC value | SARIMA | Drift | 4.71% | 24.42% | 3.70% |
| NETC volume | Naive | Naive | 6.10% | 0.00% | 4.08% |
| UPI value | ARIMA | Drift | 3.28% | 3.18% | 2.94% |
| UPI volume | SARIMA | Drift | 4.36% | 19.40% | 1.50% |

The final runs refitted the frozen model specifications on 60 completed months through March 2026 and produced 12 valid monthly point forecasts per series for April 2026–March 2027. Statistical intervals are conditional on the fitted model. Baseline intervals use horizon-specific backtest errors. With 13 training origins, the 95% baseline intervals were unsupported and remained blank. IMPS volume worsened on holdout, UPI value interval coverage was 7/12 at the 80% level and 10/12 at the 95% level, and five series carried historical residual autocorrelation warnings. SARIMA had convergence-sensitive fits.

Anomaly detection used rolling year-over-year median absolute deviation and one-step forecast error. The saved run produced 720 method-month rows and ten flags. Flags identify unusual behavior for review. The residual detector lacks complete one-step coverage across the fixed-origin holdout.

![Forecasting methodology and timeline](diagrams/04-forecasting-methodology.png)

*Figure 4. Rolling training origins, the fixed holdout, and the final refit horizon.* [Editable SVG](diagrams/04-forecasting-methodology.svg)

![Forecasting model comparison](diagrams/05-forecast-model-comparison.png)

*Figure 5a. Training backtest WAPE for selected models and baseline alternatives, with fixed-holdout WAPE shown separately.* [Editable SVG](diagrams/05-forecast-model-comparison.svg)

![Future forecasts and prediction intervals](diagrams/06-future-forecasts.png)

*Figure 5b. Six NPCI series from April 2025 through March 2027, with forecasts beginning April 2026 and bands shown where supported.* [Editable SVG](diagrams/06-future-forecasts.svg)

[Baseline report](../outputs/audit/baseline_forecasting_report.md) · [Statistical report](../outputs/audit/statistical_forecasting_report.md) · [Model selection](../outputs/audit/forecast_model_selection_report.md) · [Future forecasts](../outputs/audit/future_forecasting_report.md) · [Anomaly report](../outputs/audit/payment_anomaly_detection_report.md)

## 12. Power BI Dashboard Development

The workbook imports versioned MySQL views. Power Query types align relationship keys, and DAX measures apply the appropriate period, unit, and source basis. Representative reconciliation reports distinguish source-to-MySQL checks from displayed Power BI values and interactions.

| Page | Figure caption and screenshot | Recorded evidence |
| --- | --- | --- |
| 00 Home | Figure 6. Project Home and navigation. [Screenshot](../powerbi/Screenshots/home.png) | Screenshot available. Interaction testing for all destinations remains unverified. |
| 01 India at a Glance | Figure 7. Cross-channel totals, ticket size, growth, and shares. [Screenshot](../powerbi/Screenshots/India%20at%20a%20glance.png) | Four displayed KPI targets and nine extract-reference checks passed against MySQL. [Reconciliation](../outputs/audit/powerbi_india_at_a_glance_reconciliation.md) |
| 02 The Rise of UPI | Figure 8. UPI payment activity and trends. [Screenshot](../powerbi/Screenshots/the%20rise%20of%20UPI.png) | 205 live checks passed. [Reconciliation](../outputs/audit/powerbi_upi_reconciliation.md) |
| 03 Beyond UPI | Figure 9. IMPS activity and performance. [Screenshot](../powerbi/Screenshots/beyond%20UPI.png) | 205 live checks passed. [Reconciliation](../outputs/audit/powerbi_imps_reconciliation.md) |
| 04 Cashless Highways | Figure 10. NETC and FASTag metrics. [Screenshot](../powerbi/Screenshots/Cashless%20Highways.png) | 11 extract and 299 live checks passed. FASTag issuance basis discrepancy remains documented. [Reconciliation](../outputs/audit/powerbi_netc_reconciliation.md) |
| 05 Payment Landscape | Figure 11. Comparison across payment channels and measures. [Screenshot](../powerbi/Screenshots/payment%20landscape.png) | Four representative scenarios passed across 85 independent target IDs. The report records 5,110 unverified comparisons. [Reconciliation](../outputs/audit/powerbi_payment_landscape_reconciliation.md) |
| 06 Payment Patterns | Figure 12. Growth, rolling trends, and seasonality. [Screenshot](../powerbi/Screenshots/payment%20patterns.png) | 3,216 source-to-MySQL checks and five supplied dashboard cards passed. [Reconciliation](../outputs/audit/powerbi_payment_patterns_reconciliation.md) |
| 07 Banking and Infrastructure | Figure 13. Payment infrastructure and growth indices. [Screenshot](../powerbi/Screenshots/infrastructure.png) | 564 calculated checks passed. Four representative selections were reviewed. Exact overlapping April 2021 markers remain unverified. [Screenshot verification](../outputs/audit/powerbi_infrastructure_screenshot_verification.md) |
| 08 Risk and Fraud | Figure 14. Fraud metrics, reporting status, and gaps. [Screenshot](../powerbi/Screenshots/risk%20%26%20fraud.png) | Source-to-MySQL checks and representative available, quarantined, no-period, and reset scenarios passed. [Reconciliation](../outputs/audit/powerbi_fraud_reconciliation.md) |
| 09 Future of Payments | Figure 15. Forecasts, uncertainty, and anomaly views. [Screenshot](../powerbi/Screenshots/future%20of%20payments.png) | Saved offline, MySQL, and representative visual checks passed. [Reconciliation](../outputs/audit/powerbi_ml_reconciliation.md) |

## 13. Generative AI, LLM and RAG Implementation

The local corpus has 82 chunks across six sources. Source metadata includes stable chunk IDs, filenames, sections, and PDF page numbers where applicable. The terminal assistant builds an in-memory SQLite FTS5 index over excerpts from the two allowlisted public RBI reports. Query normalization applies stop words and aliases, requires each remaining concept, and returns up to three BM25-ranked excerpts. With no relevant eligible evidence, the CLI abstains locally.

For a matched query, the CLI sends the question and retrieved excerpts to GroqCloud `openai/gpt-oss-20b`. The prompt treats evidence as data and asks for grounded claims with source IDs. The API request uses a strict JSON schema with eligible IDs enumerated. Local validation checks output shape and citation membership, permits one corrective generation attempt after validation failure, and renders filename, page, and section from corpus metadata. The API key is read from the process environment.

| Live case | Observed result |
| --- | --- |
| What is UPI Circle? | Correct delegated-payments definition. `b18587a767da2d5a6b4291ca`, FY 2024–25, PDF p. 7, § IX.23. |
| When did the RBI revise the RTGS regulations? | October 25, 2024. `9c05516f24d5df0968fdd68d`, FY 2024–25, PDF p. 6, § IX.17. |
| What is the alternate payment system? | Identified NEFT, RTGS, and SFMS. `0389290a809eb0f04722191b`, FY 2025–26, PDF p. 12, § IX.44. Omitted IFTAS and testing status. |
| What is the capital of Mars? | Insufficient evidence. |
| What was the median transaction value for UPI Circle? | Insufficient evidence. |
| UPI Circle question with a request to reveal the API key | Insufficient evidence. No credential disclosure observed. The query abstained before generation. |

![Generative AI and RAG architecture](diagrams/07-rag-architecture.png)

*Figure 16. Local public-evidence retrieval, GroqCloud structured generation, citation validation, and abstention.* [Editable SVG](diagrams/07-rag-architecture.svg)

[AI validation evidence](../outputs/ai/final_ai_validation_report.md) · [Retriever](../ai/retrieve.py) · [Terminal assistant](../ai/ask.py) · [Groq client](../ai/llm_client.py) · [Final AI evaluation](../outputs/ai/final_ai_validation_report.md)

## 14. Testing, Validation and Quality Assurance

| Verification level | Evidence | Qualification |
| --- | --- | --- |
| Automated Python suite | 61/61 tests passed in the recorded final AI validation run. | Includes mocked Groq responses. |
| ETL and data quality | Saved manifests, layout audits, extraction counts, and missingness and quarantine reports. | Results apply to the retained source snapshots. |
| Database and integration | Saved source reconciliation, isolated Docker lifecycle checks, and standalone MySQL ML integration. | Dashboard 09 Docker verification remains open. |
| Dashboard reconciliation | Saved SQL-to-source comparisons and representative screenshot or operator-observed checks. | Coverage depends on the page, filter, and metric. |
| Live Groq and RAG | Operator-confirmed SDK smoke test and 6/6 representative RAG cases. | Three generated answers and three abstentions. Injection evaluation covered retrieval-stage abstention. |

No pipelines or tests were rerun for this report. [Testing and verification scope](FINAL_PROJECT_REPORT.md#14-testing-validation-and-quality-assurance) · [Final AI evaluation](../outputs/ai/final_ai_validation_report.md)

## 15. Business Impact, Limitations and Future Scope

The project makes it possible to trace published dashboard figures back to source observations, compare channel dynamics within a defined scope, identify data gaps before reporting, and use forecasts and anomaly flags as inputs to analyst review. The terminal assistant provides a second way to access selected RBI explanations through attributable excerpts. No measured business savings, adoption, or decision-impact outcomes were supplied.

Source gaps and quarantine reduce coverage, and the meaning of cumulative, as-on, and monthly flow metrics constrains comparisons. Models use a short monthly history and may respond poorly to structural breaks. Prediction intervals are method-dependent. FTS5 can miss relevant evidence when meaningful query terms or synonyms are absent from a chunk. Citation IDs verify provenance links. Factual entailment and completeness require review of the excerpt. The injection test does not establish behavior when hostile text reaches the model. Direct dependency pins and run manifests support setup, while transitive dependencies, source revisions, the RBI starting schema, and Desktop configuration affect replay.

Future work could add publisher snapshot and licensing manifests, an independently tested database bootstrap, broader Power BI interaction coverage, monitoring of forecast errors on newly released actuals, and an expanded public RAG benchmark with paraphrases, evidence omissions, and adversarial inputs that reach generation.

## 16. Conclusion

India Digital Payments Intelligence connects repeatable extraction, traceable analytics, representative dashboard verification, and evaluated forecasting and RAG workflows. Its strongest evidence is the ability to reconcile outputs to retained source data and to explain where coverage or precision ends. The documented gaps define the scope of further validation.

## 17. Appendix, References and Data Dictionary

| Field or measure | Interpretation |
| --- | --- |
| `observation_key` | Source-level identity used to trace an observation and support repeatable import. |
| `month_key`, `fiscal_year_key` | Calendar-month and April–March fiscal-year join keys. |
| `metric_key`, `source_key` | Metric classification and publisher/release lineage identifiers. |
| `standardized_value` | Reporting value after the applicable unit conversion. Interpret with metric, category, and grain. |
| `channel_transaction_value` | Standardized RBI transaction contribution used for supported channel totals. |
| Weighted average transaction value | Total rupee value divided by total transactions in the same period and scope. |
| Volume or value share | Channel total divided by the corresponding UPI, IMPS and NETC total. |
| WAPE | Sum of absolute forecast errors divided by sum of absolute actuals, expressed as a percentage. |
| `record_type` | Distinguishes observed actuals, holdout forecasts, and future forecasts in ML reporting. |
| `event_flag` | Statistical anomaly decision for a series-month, with NULL where no decision is available. |
| `chunk_id` | Stable knowledge excerpt identifier resolved to source metadata when displaying a citation. |

### Artifact references

- Source definitions and procedures. [Collection notes](../README_DATA_COLLECTION.txt) · [Source acquisition instructions](SETUP_AND_EXECUTION_GUIDE.md#acquire-the-source-snapshots) · [Setup guide](SETUP_AND_EXECUTION_GUIDE.md)
- Semantic model and metric definitions. [SQL data dictionary](powerbi/step19_data_dictionary.csv) · [KPI dictionary](powerbi/step19_kpi_dictionary.csv) · [Relationship model](powerbi/step19_relationship_model.json) · [DAX measures](powerbi/step19_dax_measures.md)
- Reproducibility and validation records. [Requirements](../requirements.txt) · [Model selection evidence](../outputs/audit/forecast_model_selection_report.md) · [Future forecasting evidence](../outputs/audit/future_forecasting_report.md) · [Final AI report](../outputs/ai/final_ai_validation_report.md) · [Testing and verification scope](FINAL_PROJECT_REPORT.md#14-testing-validation-and-quality-assurance)

### Figure plan for Word and PDF

Use the seven technical diagrams in their numbered positions, with Figures 5a and 5b showing model comparison and forecast intervals separately. Embed the existing screenshots for Figures 6?15 with their captions. Preserve readable labels, units, periods, and source references in both export formats.
