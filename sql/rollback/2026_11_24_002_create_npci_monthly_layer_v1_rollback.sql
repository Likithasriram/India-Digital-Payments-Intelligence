-- Step 18 rollback for the NPCI monthly v1 analytics layer.
-- Drops only versioned NPCI views. The source-lineage raw table is retained so
-- imported original values and provenance are not destroyed by a view rollback.
DROP VIEW IF EXISTS vw_npci_market_share_v1;
DROP VIEW IF EXISTS vw_npci_monthly_analytics_v1;
DROP VIEW IF EXISTS vw_npci_monthly_fact_v1;
DROP VIEW IF EXISTS vw_npci_trusted_metrics_v1;
DROP VIEW IF EXISTS vw_npci_unresolved_metrics_v1;
DROP VIEW IF EXISTS vw_npci_month_profile_v1;
DROP VIEW IF EXISTS vw_npci_metric_profile_v1;
DROP VIEW IF EXISTS vw_npci_source_lineage_v1;
