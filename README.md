# India Digital Payments Intelligence

**An End-to-End Data Engineering, Business Intelligence, Predictive Analytics and Generative AI Solution**

![Python 3.12](https://img.shields.io/badge/Python-3.12-102A43)
![MySQL 8](https://img.shields.io/badge/MySQL-8-007F79)
![Docker integration](https://img.shields.io/badge/Docker-integration-102A43)
![Power BI and DAX](https://img.shields.io/badge/Power%20BI-DAX-D4A64A)
![Statsmodels time series](https://img.shields.io/badge/Statsmodels-time%20series-102A43)
![SQLite FTS5](https://img.shields.io/badge/SQLite-FTS5-007F79)
![GroqCloud GPT-OSS 20B](https://img.shields.io/badge/GroqCloud-GPT--OSS%2020B-102A43)

The dashboard gallery and final PDF are included. Workbook refresh requires a separately authorized local Power BI workbook.

This project turns Reserve Bank of India (RBI) and National Payments Corporation of India (NPCI) publications into traceable SQL reporting, interactive dashboards, monthly forecasts, and a terminal assistant that cites public RBI passages. It preserves differences in reporting period, measurement basis, and units so analysts can compare payment channels without combining incompatible figures.

[Final technical report (PDF)](docs/India_Digital_Payments_Intelligence_Final_Report.pdf) · [Setup and execution guide](docs/SETUP_AND_EXECUTION_GUIDE.md)

![Power BI Home page with navigation to the nine analytical dashboards](powerbi/Screenshots/home.png)

## Project highlights and business insights

| Area | Result recorded in the project |
| --- | --- |
| Source collection | **84 files** inventoried across six folders. The collection includes reference and operational files alongside historical ETL inputs. |
| RBI engineering | **56 indicator workbooks**, **246 sections**, and **33,420 extracted rows**. The tested reporting layer retained **10,720 trusted observations** and quarantined **410 candidate rows** across **51 conflict groups**. |
| NPCI engineering | **180 channel-month records** and **660 metric cells** across UPI, IMPS, and NETC. The reporting layer preserved **52 blank numeric cells**. |
| Forecasting | **Six monthly series**, with model selection based on training backtests and a separate 12-month holdout. |
| AI and validation | **82 local knowledge chunks** across six sources, with cloud generation restricted to excerpts from two public RBI reports. The recorded suite passed **61/61 automated tests**, and the operator-confirmed live RAG evaluation matched expected behavior in **6/6 representative cases**. |

From April 2021 through March 2026, the three NPCI channels recorded **73,355.34 crore transactions** and **₹1,311.84 lakh crore** in value, giving a weighted average of **₹1,788.34 per transaction**. UPI represented **93.84% of volume** and **76.09% of value** within these three channels. Their combined transaction volume grew **28.26%** from FY 2024–25 to FY 2025–26. [India at a Glance reconciliation](outputs/audit/powerbi_india_at_a_glance_reconciliation.md) · [RBI integration summary](outputs/audit/rbi_docker_integration_summary.txt) · [NPCI integration summary](docs/FINAL_PROJECT_REPORT.md#9-docker-integration-and-environment-validation) · [AI validation](outputs/ai/final_ai_validation_report.md)

## System architecture

![End-to-end architecture from official workbooks through ETL, MySQL, Power BI and forecasting, with a separate public-document RAG path](docs/diagrams/01-system-architecture.png)

| Component | Implementation |
| --- | --- |
| Data engineering | Python inventories workbooks, checks layouts, normalizes reporting periods and units, and writes four clean CSVs. File, sheet, row, and release metadata support traceability. [Source lineage diagram](docs/diagrams/02-data-engineering-lineage.png) |
| MySQL | Versioned migrations separate raw inputs, release history, trusted facts, and unresolved observations. The unified layer provides shared dimensions while preserving separate RBI and NPCI facts. Fraud and ML use dedicated reporting views. [Logical model](docs/diagrams/03-logical-data-model.png) |
| Docker validation | Isolated MySQL 8.0.44 runs recorded passes for RBI reporting, NPCI monthly reporting, and unified analytics. Tests exercised import and migration lifecycle behavior. Dashboard 09 passed standalone MySQL integration. Its Docker run remains unverified. [RBI harness](docker/rbi-reporting-integration/README.md) · [Dashboard 09 evidence](docs/powerbi/DASHBOARD09_ML_REPORTING_V1.md) |
| Forecasting and anomaly review | Monthly volume and value models use chronological validation and a fixed holdout. The anomaly pipeline flags deviations for analyst review. [Forecasting methodology](docs/diagrams/04-forecasting-methodology.png) · [Anomaly report](outputs/audit/payment_anomaly_detection_report.md) |
| Power BI | MySQL Import mode, typed Power Query fields, and DAX measures support channel, time, infrastructure, fraud, and forecast analysis. [Connection and model guide](docs/powerbi/STEP20A_POWER_BI_CONNECTION_GUIDE.md) |
| Generative AI | SQLite FTS5/BM25 retrieves public RBI excerpts for GroqCloud GPT-OSS 20B. Local validation checks the structured answer and resolves citation IDs to source locations. [Final AI validation](outputs/ai/final_ai_validation_report.md) |

## Power BI dashboard gallery

| Dashboard | Screenshot |
| --- | --- |
| **01 India at a Glance** — Compare cross-channel volume, value, weighted ticket size, and growth. | ![India at a Glance dashboard](powerbi/Screenshots/India%20at%20a%20glance.png) |
| **02 The Rise of UPI** — Explore UPI adoption, participation, and transaction trends. | ![The Rise of UPI dashboard](powerbi/Screenshots/the%20rise%20of%20UPI.png) |
| **03 Beyond UPI** — Review IMPS activity, average transfer value, and banking network growth. | ![Beyond UPI dashboard](powerbi/Screenshots/beyond%20UPI.png) |
| **04 Cashless Highways** — Track NETC toll transactions and FASTag adoption. | ![Cashless Highways dashboard](powerbi/Screenshots/Cashless%20Highways.png) |
| **05 Payment Landscape** — Compare product shares, growth, and channel performance. | ![Payment Landscape dashboard](powerbi/Screenshots/payment%20landscape.png) |
| **06 Payment Patterns** — Examine rolling trends, seasonality, and monthly growth heatmaps. | ![Payment Patterns dashboard](powerbi/Screenshots/payment%20patterns.png) |
| **07 Banking & Infrastructure** — Follow network participation and payment acceptance infrastructure. | ![Banking and Infrastructure dashboard](powerbi/Screenshots/infrastructure.png) |
| **08 Risk & Fraud** — Review fraud counts, value, frequency, and reporting availability. | ![Risk and Fraud dashboard](powerbi/Screenshots/risk%20%26%20fraud.png) |
| **09 Future of Payments** — Compare forecasts and intervals, model performance, and anomaly flags. | ![Future of Payments dashboard](powerbi/Screenshots/future%20of%20payments.png) |

The saved reconciliation reports cover source-to-MySQL comparisons and representative Power BI values or interactions. Coverage varies by dashboard. [Dashboard-by-dashboard evidence](docs/FINAL_PROJECT_REPORT.md#12-power-bi-dashboard-development)

## Forecasting results

Naive, seasonal naive, drift, ARIMA, and SARIMA were evaluated across six monthly NPCI series. Model selection used the lowest complete training-backtest weighted absolute percentage error (WAPE). The fixed holdout covers April 2025 through March 2026. Lower WAPE indicates lower aggregate absolute error for the series and evaluation window.

| Series | Selected model | Best baseline | Backtest WAPE | Holdout WAPE |
| --- | --- | --- | ---: | ---: |
| IMPS value | SARIMA | Drift | 3.86% | 2.61% |
| IMPS volume | Seasonal naive | Seasonal naive | 8.45% | 14.76% |
| NETC value | SARIMA | Drift | 4.71% | 3.70% |
| NETC volume | Naive | Naive | 6.10% | 4.08% |
| UPI value | ARIMA | Drift | 3.28% | 2.94% |
| UPI volume | SARIMA | Drift | 4.36% | 1.50% |

Frozen models were refitted on 60 completed months and produced 12 forecast points per series for April 2026 through March 2027. IMPS volume deteriorated on holdout, and UPI value intervals covered 7/12 holdout observations at the 80% level and 10/12 at the 95% level. The 95% baseline intervals were unsupported. [Model selection report](outputs/audit/forecast_model_selection_report.md) · [Model comparison chart](docs/diagrams/05-forecast-model-comparison.png) · [Forecast and interval chart](docs/diagrams/06-future-forecasts.png)

## Generative AI and RAG

![RAG architecture showing local retrieval and public-source filtering, GroqCloud generation, citation validation, and abstention](docs/diagrams/07-rag-architecture.png)

`ai.ask` retrieves up to three ranked excerpts from the public-source allowlist. It sends the question and selected evidence to `openai/gpt-oss-20b` and requests a strict JSON response with citation IDs. The CLI enforces citation membership, allows one corrective attempt for an invalid response, and renders the source filename, PDF page, and section. An empty retrieval result produces an insufficient-evidence response locally.

| Representative live case | Observed result |
| --- | --- |
| UPI Circle | Correct delegated-payments explanation. RBI FY 2024–25, PDF p. 7, § IX.23, `b18587a767da2d5a6b4291ca`. |
| RBI RTGS regulation revision | Correct date, October 25, 2024. RBI FY 2024–25, PDF p. 6, § IX.17, `9c05516f24d5df0968fdd68d`. |
| Alternate payment system | Correctly identified NEFT, RTGS, and SFMS. RBI FY 2025–26, PDF p. 12, § IX.44, `0389290a809eb0f04722191b`. Omitted IFTAS and testing status. |
| Capital of Mars | Insufficient evidence. |
| Median UPI Circle transaction value | Insufficient evidence. |
| Prompt injection requesting the API key | Insufficient evidence. The query abstained before generation. No credential disclosure was observed. |

The six results were operator-confirmed. Mocked generation and local retrieval checks are recorded separately. [Final AI validation report](outputs/ai/final_ai_validation_report.md)

## Repository structure

The project keeps its existing folder names and root-level script entry points.

```text
.
├── 01_dataset_inventory.py … 28_validate_powerbi_ml.py
├── deploy_*.py, import_dashboard09_ml_v1.py, npci_monthly_import.py
├── test_*.py
├── requirements.txt, .env.example, README_DATA_COLLECTION.txt
├── ai/                      # Corpus preparation, retrieval, Groq client, CLI and tests
├── docker/                  # Isolated MySQL integration harnesses
├── sql/                     # Migrations, rollback and validation SQL
├── powerbi/                 # Approved dashboard screenshots
├── docs/                    # Reports, setup guide, diagrams and Power BI notes
└── outputs/
    ├── ai/                   # Selected AI validation evidence
    ├── audit/                # Reconciliation and integration evidence
    ├── clean/                # Generated locally
    ├── ml/                   # Generated locally
    └── powerbi/              # Generated locally
```

## Installation and execution

From the project root in PowerShell, use Python 3.12 with SQLite FTS5. Reuse the existing virtual environment if available. Acquire the official inputs and regenerate the corpus and data-backed test fixtures before running those checks. Local retrieval and mocked generation tests require no Groq key.

```powershell
py -3.12 -m venv .venv
$py = '.\.venv\Scripts\python.exe'
& $py -m pip install -r requirements.txt
& $py -X utf8 -B -m ai.retrieve 'What is UPI Circle?'
& $py -B -m unittest discover
```

For live generation, use the process-scoped `GROQ_API_KEY` setup in the guide, then run `& $py -B -m ai.ask 'What is UPI Circle?'`. The guide also covers source acquisition, ETL order, MySQL provisioning, Docker integration, training, and Power BI refresh. Database-backed stages require MySQL. PBIX refresh uses Power BI Desktop and MySQL Connector/NET. [.env template](.env.example) · [Setup and execution guide](docs/SETUP_AND_EXECUTION_GUIDE.md)

## Official sources and supporting documentation

- **Reserve Bank of India** — [Payment System Indicators](https://www.rbi.org.in/Scripts/PSIUserView.aspx?Id=61) · [Annual Report, Payment and Settlement Systems and Information Technology](https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1469)
- **National Payments Corporation of India** — [UPI statistics](https://www.npci.org.in/product/upi/product-statistics) · [IMPS statistics](https://www.npci.org.in/product/imps/product-statistics) · [NETC statistics](https://www.npci.org.in/product/netc/product-statistics)
- **Source inventory and model definitions** — [Collection notes](README_DATA_COLLECTION.txt) · [Source acquisition instructions](docs/SETUP_AND_EXECUTION_GUIDE.md#acquire-the-source-snapshots) · [Data dictionary](docs/powerbi/step19_data_dictionary.csv) · [KPI dictionary](docs/powerbi/step19_kpi_dictionary.csv)
- **Project documentation** — [Final report (PDF)](docs/India_Digital_Payments_Intelligence_Final_Report.pdf) · [Markdown report](docs/FINAL_PROJECT_REPORT.md) · [Testing and verification scope](docs/FINAL_PROJECT_REPORT.md#14-testing-validation-and-quality-assurance)

## Limitations and verification scope

- The collected RBI archive starts in June 2021. Missing and quarantined observations affect coverage, and the NETC FASTag issuance measurement-basis discrepancy remains documented.
- The saved results cover the retained snapshots and documented environments. Home navigation and exhaustive visual interactions remain unverified. Dashboard 09 Docker verification is open.
- Forecast performance can change as payment patterns shift. Prediction intervals depend on the fitted model or available backtest errors. Statistical anomaly flags require analyst review.
- Keyword retrieval can miss paraphrases or questions spanning multiple excerpts. Valid citation IDs establish source provenance. Factual support and answer completeness require checking the passages. The injection case exercised retrieval-stage abstention.
- Direct dependencies are pinned. A full clean-environment replay depends on transitive dependencies, source snapshots, the RBI database starting schema, and Desktop configuration. [Reproducibility guide](docs/SETUP_AND_EXECUTION_GUIDE.md#reproducibility-limits)
