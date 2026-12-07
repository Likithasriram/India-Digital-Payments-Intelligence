# Setup and execution guide

Run the PowerShell commands from the project root. The ETL, training, and corpus preparation commands write outputs. Database apply commands change the selected schema. Preserve any frozen release artifacts before regenerating them.

## System and Python setup

The inspected environment uses 64-bit Windows, Python 3.12.6, and SQLite 3.45.3 with FTS5. Use MySQL for database-backed workflows, Docker with a Linux container engine for isolated integration, and Power BI Desktop with MySQL Connector/NET for workbook refresh. The integration harnesses use the `mysql:8.0.44` image. GroqCloud runs require HTTPS access and a Groq API key.

```powershell
py -3.12 -m venv .venv
$py = '.\.venv\Scripts\python.exe'
& $py -m pip install -r requirements.txt
& $py -m pip check
& $py -c "import sqlite3; sqlite3.connect(':memory:').execute('CREATE VIRTUAL TABLE probe USING fts5(text)')"
```

Skip environment creation when reusing the existing `.venv`. No shell activation is needed. The requirements pin direct project dependencies. The Groq SDK already depends on `httpx`, which the mocked transport test imports directly. The inspected test environment had `httpx==0.29.0`; use that version if recreating the test environment exactly. Tests use the standard-library `unittest` runner. Statsmodels installs its own transitive dependencies, including SciPy and pandas. Power BI, Connector/NET, MySQL, and Docker are installed separately.

## Acquire the source snapshots

Use the official RBI Payment System Indicators and annual report chapters and NPCI product statistics. Preserve the downloaded filenames and compare the source periods and local filenames against [the collection README](../README_DATA_COLLECTION.txt) and regenerate the layout manifest with the inventory sequence below.

| Publisher | Expected folders and files |
| --- | --- |
| RBI | `RBI_Payment_Indicators/` with 56 workbooks and `RBI_Annual_Reports/` with six chapter PDFs. |
| NPCI | `NPCI_UPI_Historical/`, `NPCI_IMPS/`, and `NPCI_NETC/`, with five historical monthly workbooks each. `NPCI_UPI_Operations_2026/` holds seven operational workbooks. |

Use the release snapshots represented by the manifest. The collected RBI 2021 archive starts in June. The historical NPCI monthly ETL uses the historical UPI, IMPS, and NETC inputs. [RBI indicators](https://www.rbi.org.in/Scripts/PSIUserView.aspx?Id=61) · [RBI annual report chapter](https://www.rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1469) · [NPCI product statistics](https://www.npci.org.in/product/imps/product-statistics)

## Inventory, clean, and validate

```powershell
& $py -B 01_dataset_inventory.py
& $py -B 02_excel_structure_audit.py
& $py -B 03_layout_manifest.py
& $py -B 04_npci_monthly_etl.py
& $py -B 05_rbi_payment_indicators_etl.py
& $py -B 11_validate_npci_monthly.py
& $py -B 08_validate_rbi_database.py --source-only
```

Check the files under `outputs/audit/` for layout failures, missing periods, and data-quality issues. The RBI ETL requires `outputs/audit/file_manifest.csv`. Clean extracts are written to `outputs/clean/`.

## MySQL configuration and deployment

[.env.example](../.env.example) lists supported settings. The Python entry points use environment variables or their own prompt or CLI options. They do not load dotenv files. Set `MYSQL_HOST`, `MYSQL_PORT`, and `MYSQL_USER` for the tools that read them. Use hidden password prompts where supported, or supply `MYSQL_PASSWORD` through the process environment.

The deployers expect `india_digital_payments_db`. The RBI bulk importer expects an existing `rbi_payment_indicators_raw` table and explicitly uses local port 3306 and the root account with a hidden prompt. Review the database's raw table definition and the [isolated harness table construction](../docker/rbi-reporting-integration/run_integration.py) before provisioning. The repository has no standalone production bootstrap migration for the RBI raw table.

Once the intended database and raw table have been provisioned and reviewed, the RBI import command is `& $py -B 07_mysql_rbi_bulk_import.py`. Validate the raw database with `& $py -B 08_validate_rbi_database.py`. Review the [precision migration](../sql/migrations/2026_11_23_001_update_vw_rbi_numeric_precision.sql) against its expected pre-existing views before using it.

Run local artifact checks before database preflight.

```powershell
& $py -B deploy_rbi_reporting_v1.py --check-artifacts
& $py -B deploy_npci_monthly_v1.py --check-artifacts
& $py -B npci_monthly_import.py --check-only
& $py -B deploy_unified_analytics_v1.py --check-artifacts
```

Deploy in dependency order on the reviewed target. Start with `deploy_rbi_reporting_v1.py --preflight-only`, then run it without that flag for its confirmed deployment. Run `deploy_npci_monthly_v1.py --preflight-only`, then use its `--apply` path and `npci_monthly_import.py --apply`. Run `12_validate_npci_database.py`, then use `deploy_unified_analytics_v1.py --preflight-only`, followed by its `--apply` and `--validate-only` paths. For Dashboard 08, use the documented passing integration report with the deployment wrapper. For Dashboard 09, finish the ML workflow first and follow the release-specific preflight, apply, and validate commands. [Dashboard 08 implementation](powerbi/DASHBOARD08_IMPLEMENTATION.md) · [Dashboard 09 release](powerbi/DASHBOARD09_ML_REPORTING_V1.md)

## Isolated Docker integration

After generating the clean inputs, check Docker Engine availability. The approval flags enable the harnesses to create isolated test resources.

```powershell
docker info
& $py -B docker/rbi-reporting-integration/run_integration.py --approve-docker-resources
& $py -B docker/npci-monthly-integration/run_integration.py --approve-docker-resources
& $py -B docker/unified-analytics-integration/run_integration.py --approve-docker-resources
& $py -B docker/unified-analytics-integration/run_integration.py --approve-docker-resources --dashboard08
```

After generating the Dashboard 09 inputs, its harness runs with `& $py -B docker/dashboard09-ml-integration/run_integration.py`. It starts an isolated container directly. The saved Dashboard 09 Docker result remains unverified. [RBI Docker harness notes](../docker/rbi-reporting-integration/README.md)

## Machine learning and forecasting

Use the deployed unified views and the same source snapshot for the database-backed workflow.

```powershell
& $py -B 22_audit_forecasting_readiness.py --prompt-password
& $py -B 23_train_baseline_forecasts.py --prompt-password
& $py -B 24_train_statistical_forecasts.py --prompt-password
& $py -B 25_finalize_forecast_models.py --prompt-password
& $py -B 26_generate_future_forecasts.py --prompt-password
& $py -B 27_detect_payment_anomalies.py --prompt-password
& $py -B 28_validate_powerbi_ml.py
```

The readiness audit supports `--offline`. Scripts 23, 24, 26 and 27 expose `--source-snapshot` for explicit local inputs. Keep origin, diagnostics, and registry provenance aligned across runs. The Dashboard 09 release is bound to frozen artifacts. Use `28_validate_powerbi_ml.py --live --prompt-password` after the Dashboard 09 reporting layer is deployed.

## Power BI connection and refresh

Open a separately authorized local Power BI workbook in Power BI Desktop. Edit data source settings for the approved MySQL host, port, and schema. Use Import mode, enter the read-only account in the connection dialog, check the unified and dashboard-specific views, then refresh. Review the Home page, representative filters, and the ten saved screenshots in `powerbi/Screenshots/`. [Connection and modeling guide](powerbi/STEP20A_POWER_BI_CONNECTION_GUIDE.md) · [Dashboard 08](powerbi/DASHBOARD08_IMPLEMENTATION.md) · [Dashboard 09](powerbi/DASHBOARD09_ML_REPORTING_V1.md)

## GroqCloud and RAG

Generate the local knowledge base at `outputs/ai/knowledge_base.jsonl`. Rebuild it with `& $py -B -m ai.prepare` when the inputs listed in `ai/prepare.py` are available and you intend to regenerate the corpus. Acquire the source inputs and generate the required local fixtures before running data-backed checks. Inspect local retrieval and run the automated suite without a live key.

```powershell
& $py -X utf8 -B -m ai.retrieve 'What is UPI Circle?'
& $py -B -m unittest discover
```

For live testing, copy the key to the clipboard and run the block. The key goes into the process environment and is removed afterward. Keep questions free of sensitive data. RAG sends excerpts from the two allowlisted public RBI reports and uses `openai/gpt-oss-20b`.

```powershell
try {
    $env:GROQ_API_KEY = (Get-Clipboard -Raw).Trim()
    Set-Clipboard -Value "Cleared"
    & $py -B -m ai.smoke_test
    & $py -B -m ai.ask 'What is UPI Circle?'
} finally {
    Remove-Item Env:GROQ_API_KEY -ErrorAction SilentlyContinue
}
```

## Reproducibility limits

- Direct dependency pins reflect the inspected environment. Transitive dependencies are resolved by pip. A fresh installation and full end-to-end replay were outside Step 11.3.
- Release revisions, missing periods, local-date checks, and publisher filename changes can affect extraction. Byte-for-byte historical replay requires the same input snapshots and compatible dependency versions.
- MySQL import and deployment depend on the expected starting schema, permissions, and server configuration. The Power BI workbook and all ten PNG files were present. A Desktop refresh was outside this step.
- Forecast selection and intervals depend on the training snapshot, optimizer, and scientific Python versions. Cloud answers can vary. Citation validation verifies returned IDs and locations against retrieved evidence. Review the corresponding excerpt for factual support and completeness. [Final AI validation](../outputs/ai/final_ai_validation_report.md)

## Regenerate local artifacts

The release includes evidence summaries, the final PDF, and dashboard screenshots. Obtain the 84 source snapshots from the publisher links above and place them in the listed folders. Run inventory and ETL to recreate the workbook manifest and clean extracts. Run the database and forecasting sequences for local reporting extracts and the ML registry and manifests. Use the Dashboard 08 implementation notes for the fraud views and their corresponding extracts. Rebuild the public-document corpus with `python -m ai.prepare` after provisioning all inputs in `ai/prepare.py`, including the forecasting-readiness audit generated by script 22. Keep all generated data and local workbooks out of Git.
