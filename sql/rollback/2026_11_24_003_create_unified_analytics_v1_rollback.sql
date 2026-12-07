-- Step 19 rollback proposal. Removes only the new unified analytics views.
-- Existing RBI and NPCI tables and views remain in place.
DROP VIEW IF EXISTS vw_dpa_forecast_monthly_v1;
DROP VIEW IF EXISTS vw_dpa_npci_monthly_fact_v1;
DROP VIEW IF EXISTS vw_dpa_npci_metric_fact_v1;
DROP VIEW IF EXISTS vw_dpa_dim_fiscal_year_v1;
DROP VIEW IF EXISTS vw_dpa_rbi_fy_fact_v1;
DROP VIEW IF EXISTS vw_dpa_rbi_monthly_fact_v1;
DROP VIEW IF EXISTS vw_dpa_dim_source_v1;
DROP VIEW IF EXISTS vw_dpa_dim_rbi_category_v1;
DROP VIEW IF EXISTS vw_dpa_dim_metric_v1;
DROP VIEW IF EXISTS vw_dpa_dim_payment_channel_v1;
DROP VIEW IF EXISTS vw_dpa_dim_month_v1;
