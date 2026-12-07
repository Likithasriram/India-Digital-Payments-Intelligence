-- Step 18 NPCI monthly source and analytics layer, version 1.
-- Creates one source-traceable metric-cell table and analytics views only.
-- It does not modify RBI tables, views, data, or database settings.

CREATE TABLE npci_monthly_observation_raw (
  observation_key CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  product_code VARCHAR(8) NOT NULL,
  observation_period DATE NOT NULL,
  calendar_year SMALLINT UNSIGNED NOT NULL,
  calendar_month TINYINT UNSIGNED NOT NULL,
  fiscal_year CHAR(7) NOT NULL,
  fiscal_year_start SMALLINT UNSIGNED NOT NULL,
  fiscal_month_no TINYINT UNSIGNED NOT NULL,
  metric_code VARCHAR(32) NOT NULL,
  source_metric_label VARCHAR(160) NOT NULL,
  measurement_basis VARCHAR(24) NOT NULL,
  source_unit VARCHAR(16) NOT NULL,
  normalized_unit VARCHAR(16) NOT NULL,
  source_value_raw VARCHAR(128) NULL,
  normalized_value DECIMAL(30,12) NULL,
  value_status VARCHAR(16) NOT NULL,
  source_month_label VARCHAR(80) NOT NULL,
  source_file VARCHAR(255) NOT NULL,
  source_sheet VARCHAR(128) NOT NULL,
  source_row INT UNSIGNED NOT NULL,
  source_dataset_sha256 CHAR(64) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  is_current_partial TINYINT(1) NOT NULL DEFAULT 0,
  loaded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (observation_key),
  KEY ix_npci_raw_business_metric (product_code, observation_period, metric_code),
  KEY ix_npci_raw_source (source_file, source_sheet, source_row),
  CONSTRAINT chk_npci_product CHECK (product_code IN ('UPI','IMPS','NETC')),
  CONSTRAINT chk_npci_month CHECK (calendar_month BETWEEN 1 AND 12),
  CONSTRAINT chk_npci_fiscal_month CHECK (fiscal_month_no BETWEEN 1 AND 12),
  CONSTRAINT chk_npci_value_status CHECK (value_status IN ('VALID','MISSING'))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

CREATE VIEW vw_npci_source_lineage_v1 AS
SELECT observation_key, product_code, observation_period, calendar_year, calendar_month,
       fiscal_year, fiscal_year_start, fiscal_month_no, metric_code, source_metric_label,
       measurement_basis, source_unit, normalized_unit, source_value_raw, normalized_value,
       value_status, source_month_label, source_file, source_sheet, source_row,
       source_dataset_sha256, is_current_partial, loaded_at
FROM npci_monthly_observation_raw;

-- Multiple candidates at a business metric key are retained and quarantined;
-- even identical duplicate source rows are not silently added to aggregates.
CREATE VIEW vw_npci_metric_profile_v1 AS
SELECT r.product_code, r.observation_period, r.metric_code,
       COUNT(*) AS candidate_rows,
       COUNT(DISTINCT r.normalized_value) AS distinct_numeric_values,
       CASE WHEN COUNT(*)=1 THEN 'UNIQUE'
            WHEN COUNT(DISTINCT r.normalized_value)<=1 THEN 'DUPLICATE_CANDIDATES'
            ELSE 'CONFLICTING_CANDIDATES' END AS resolution_status
FROM npci_monthly_observation_raw r
GROUP BY r.product_code, r.observation_period, r.metric_code;

CREATE VIEW vw_npci_month_profile_v1 AS
SELECT p.product_code, p.observation_period,
       COUNT(*) AS metric_groups,
       SUM(p.candidate_rows>1) AS unresolved_metric_groups,
       CASE p.product_code WHEN 'NETC' THEN 5 ELSE 3 END AS expected_metric_groups
FROM vw_npci_metric_profile_v1 p
GROUP BY p.product_code, p.observation_period;

CREATE VIEW vw_npci_unresolved_metrics_v1 AS
SELECT r.*, p.candidate_rows AS business_key_candidate_rows,
       p.distinct_numeric_values, p.resolution_status AS resolution_status_v1
FROM npci_monthly_observation_raw r
JOIN vw_npci_metric_profile_v1 p
  ON p.product_code=r.product_code
 AND p.observation_period=r.observation_period
 AND p.metric_code=r.metric_code
WHERE p.candidate_rows>1;

CREATE VIEW vw_npci_trusted_metrics_v1 AS
SELECT r.*
FROM npci_monthly_observation_raw r
JOIN vw_npci_metric_profile_v1 p
  ON p.product_code=r.product_code
 AND p.observation_period=r.observation_period
 AND p.metric_code=r.metric_code
WHERE p.candidate_rows=1;

-- One complete product-month only. Bank counts are snapshots; tag issuance is
-- fiscal-year-to-date; annual pass volume keeps an unspecified basis. None are
-- merged into transaction volume or value.
CREATE VIEW vw_npci_monthly_fact_v1 AS
SELECT t.product_code, t.observation_period,
       MAX(t.calendar_year) AS calendar_year,
       MAX(t.calendar_month) AS calendar_month,
       MAX(t.fiscal_year) AS fiscal_year,
       MAX(t.fiscal_year_start) AS fiscal_year_start,
       MAX(t.fiscal_month_no) AS fiscal_month_no,
       MAX(CASE WHEN t.metric_code='BANKS_LIVE' THEN t.normalized_value END) AS banks_live_count,
       MAX(CASE WHEN t.metric_code='BANKS_LIVE' THEN t.measurement_basis END) AS banks_measurement_basis,
       MAX(CASE WHEN t.metric_code='TXN_VOLUME' THEN t.normalized_value END) AS transaction_volume_mn,
       MAX(CASE WHEN t.metric_code='TXN_VOLUME' THEN t.measurement_basis END) AS transaction_volume_basis,
       MAX(CASE WHEN t.metric_code='TXN_VALUE' THEN t.normalized_value END) AS transaction_value_cr,
       MAX(CASE WHEN t.metric_code='TXN_VALUE' THEN t.measurement_basis END) AS transaction_value_basis,
       MAX(CASE WHEN t.metric_code='TAG_ISSUANCE' THEN t.normalized_value END) AS tag_issuance_nos_btd,
       MAX(CASE WHEN t.metric_code='TAG_ISSUANCE' THEN t.measurement_basis END) AS tag_issuance_basis,
       MAX(CASE WHEN t.metric_code='ANNUAL_PASS_VOLUME' THEN t.normalized_value END) AS annual_pass_volume_mn_reported,
       MAX(CASE WHEN t.metric_code='ANNUAL_PASS_VOLUME' THEN t.measurement_basis END) AS annual_pass_volume_basis,
       MAX(t.is_current_partial) AS is_current_partial,
       MIN(t.source_file) AS source_file,
       MIN(t.source_sheet) AS source_sheet,
       MIN(t.source_row) AS representative_source_row
FROM vw_npci_trusted_metrics_v1 t
JOIN vw_npci_month_profile_v1 m
  ON m.product_code=t.product_code
 AND m.observation_period=t.observation_period
WHERE m.unresolved_metric_groups=0
  AND m.metric_groups=m.expected_metric_groups
GROUP BY t.product_code, t.observation_period;

-- MoM and YoY changes require the exact preceding calendar month/year; gaps
-- and zero denominators produce NULL. Average ticket is Rs/transaction because
-- crore divided by million must be multiplied by 10.
CREATE VIEW vw_npci_monthly_analytics_v1 AS
SELECT lagged.*,
       CASE WHEN lagged.prior_month=DATE_SUB(lagged.observation_period, INTERVAL 1 MONTH)
                  AND lagged.prior_volume_mn IS NOT NULL AND lagged.prior_volume_mn<>0
            THEN (lagged.transaction_volume_mn/lagged.prior_volume_mn-1)*100 END AS volume_mom_pct,
       CASE WHEN lagged.prior_month=DATE_SUB(lagged.observation_period, INTERVAL 1 MONTH)
                  AND lagged.prior_value_cr IS NOT NULL AND lagged.prior_value_cr<>0
            THEN (lagged.transaction_value_cr/lagged.prior_value_cr-1)*100 END AS value_mom_pct,
       CASE WHEN lagged.prior_year_month=DATE_SUB(lagged.observation_period, INTERVAL 1 YEAR)
                  AND lagged.prior_year_volume_mn IS NOT NULL AND lagged.prior_year_volume_mn<>0
            THEN (lagged.transaction_volume_mn/lagged.prior_year_volume_mn-1)*100 END AS volume_yoy_pct,
       CASE WHEN lagged.prior_year_month=DATE_SUB(lagged.observation_period, INTERVAL 1 YEAR)
                  AND lagged.prior_year_value_cr IS NOT NULL AND lagged.prior_year_value_cr<>0
            THEN (lagged.transaction_value_cr/lagged.prior_year_value_cr-1)*100 END AS value_yoy_pct,
       CASE WHEN lagged.transaction_volume_mn IS NOT NULL AND lagged.transaction_volume_mn<>0
                  AND lagged.transaction_value_cr IS NOT NULL
            THEN lagged.transaction_value_cr*10/lagged.transaction_volume_mn END AS average_transaction_value_rs
FROM (
  SELECT f.*,
         LAG(f.observation_period,1) OVER (PARTITION BY f.product_code ORDER BY f.observation_period) AS prior_month,
         LAG(f.transaction_volume_mn,1) OVER (PARTITION BY f.product_code ORDER BY f.observation_period) AS prior_volume_mn,
         LAG(f.transaction_value_cr,1) OVER (PARTITION BY f.product_code ORDER BY f.observation_period) AS prior_value_cr,
         LAG(f.observation_period,12) OVER (PARTITION BY f.product_code ORDER BY f.observation_period) AS prior_year_month,
         LAG(f.transaction_volume_mn,12) OVER (PARTITION BY f.product_code ORDER BY f.observation_period) AS prior_year_volume_mn,
         LAG(f.transaction_value_cr,12) OVER (PARTITION BY f.product_code ORDER BY f.observation_period) AS prior_year_value_cr
  FROM vw_npci_monthly_fact_v1 f
) lagged;

-- Market share is explicitly limited to these three NPCI channels. A share is
-- returned only when all three product observations have nonmissing values.
CREATE VIEW vw_npci_market_share_v1 AS
SELECT s.*,
       'UPI+IMPS+NETC_REPORTED_CHANNELS' AS market_share_scope,
       CASE WHEN s.channels_with_volume=3 AND s.total_volume_mn<>0
            THEN s.transaction_volume_mn/s.total_volume_mn*100 END AS volume_share_pct,
       CASE WHEN s.channels_with_value=3 AND s.total_value_cr<>0
            THEN s.transaction_value_cr/s.total_value_cr*100 END AS value_share_pct
FROM (
  SELECT a.*,
         COUNT(a.transaction_volume_mn) OVER (PARTITION BY a.observation_period) AS channels_with_volume,
         SUM(a.transaction_volume_mn) OVER (PARTITION BY a.observation_period) AS total_volume_mn,
         COUNT(a.transaction_value_cr) OVER (PARTITION BY a.observation_period) AS channels_with_value,
         SUM(a.transaction_value_cr) OVER (PARTITION BY a.observation_period) AS total_value_cr
  FROM vw_npci_monthly_analytics_v1 a
) s;
