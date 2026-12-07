-- Removes the Dashboard 09 v1 reporting release and its data only.
DROP VIEW IF EXISTS vw_dpa_ml_anomaly_event_v1;
DROP VIEW IF EXISTS vw_dpa_ml_anomaly_month_v1;
DROP VIEW IF EXISTS vw_dpa_ml_anomaly_score_v1;
DROP VIEW IF EXISTS vw_dpa_ml_monthly_interval_v1;
DROP VIEW IF EXISTS vw_dpa_ml_monthly_v1;
DROP VIEW IF EXISTS vw_dpa_ml_evaluation_v1;
DROP VIEW IF EXISTS vw_dpa_ml_series_v1;
DROP VIEW IF EXISTS vw_dpa_ml_month_v1;
DROP TABLE IF EXISTS dpa_ml_anomaly_v1;
DROP TABLE IF EXISTS dpa_ml_monthly_v1;
DROP TABLE IF EXISTS dpa_ml_evaluation_v1;
DROP TABLE IF EXISTS dpa_ml_series_v1;
DROP TABLE IF EXISTS dpa_ml_release_v1;
