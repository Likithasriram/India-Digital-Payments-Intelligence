-- Step 19 proposal only. DO NOT execute in production without approval.
-- Adds Power BI conformed dimensions and source-separated facts as views only.
-- Existing RBI and NPCI tables/views are read-only dependencies and are not replaced.

CREATE VIEW vw_dpa_dim_month_v1 AS
SELECT d.month_start_date AS month_key,
       YEAR(d.month_start_date) AS calendar_year,
       MONTH(d.month_start_date) AS calendar_month,
       DATE_FORMAT(d.month_start_date,'%M') AS month_name,
       CASE WHEN MONTH(d.month_start_date)>=4 THEN YEAR(d.month_start_date) ELSE YEAR(d.month_start_date)-1 END AS fiscal_year_start,
       CONCAT(CASE WHEN MONTH(d.month_start_date)>=4 THEN YEAR(d.month_start_date) ELSE YEAR(d.month_start_date)-1 END,
              '-',LPAD(MOD(CASE WHEN MONTH(d.month_start_date)>=4 THEN YEAR(d.month_start_date)+1 ELSE YEAR(d.month_start_date) END,100),2,'0')) AS fiscal_year,
       MOD(MONTH(d.month_start_date)+8,12)+1 AS fiscal_month_number
FROM (
  SELECT STR_TO_DATE(CONCAT(LEFT(CAST(r.observation_period AS CHAR),7),'-01'),'%Y-%m-%d') AS month_start_date
  FROM vw_rbi_trusted_observations_v1 r
  WHERE r.observation_type IN ('month','as_on')
    AND CAST(r.observation_period AS CHAR) REGEXP '^[0-9]{4}-[0-9]{2}(-[0-9]{2})?$'
  UNION
  SELECT n.observation_period FROM vw_npci_monthly_fact_v1 n
) d
WHERE d.month_start_date IS NOT NULL;

CREATE VIEW vw_dpa_dim_payment_channel_v1 AS
SELECT 'UPI' AS channel_key,'UPI' AS channel_name,'Unified Payments Interface' AS canonical_channel_name,'CROSS_SOURCE' AS channel_scope
UNION ALL SELECT 'IMPS','IMPS','Immediate Payment Service','CROSS_SOURCE'
UNION ALL SELECT 'NETC','NETC','National Electronic Toll Collection','CROSS_SOURCE'
UNION
SELECT CONCAT('RBI:',SHA2(CONCAT_WS(CHAR(31),'RBI',COALESCE(NULLIF(TRIM(r.category_code),''),''),COALESCE(NULLIF(TRIM(r.category_name),''),''),COALESCE(r.part_id,''),COALESCE(r.section_label,'')),256)) AS channel_key,
       COALESCE(NULLIF(TRIM(r.category_name),''),'Unlabelled RBI category') AS channel_name,
       COALESCE(NULLIF(TRIM(r.category_name),''),'Unlabelled RBI category') AS canonical_channel_name,
       'RBI_CATEGORY_ONLY' AS channel_scope
FROM vw_rbi_trusted_observations_v1 r
WHERE (CASE
            WHEN (r.part_id='I' AND r.section_label='B. Payment Systems' AND r.category_code='2.3' AND r.category_name='IMPS') THEN 'IMPS'
            WHEN (r.part_id='I' AND r.section_label='B. Payment Systems' AND r.category_code='2.6' AND r.category_name='UPI @') THEN 'UPI'
            WHEN (r.part_id='I' AND r.section_label='B. Payment Systems' AND r.category_code='3.3' AND r.category_name='NETC (linked to bank account) @') THEN 'NETC'
       END) IS NULL;

CREATE VIEW vw_dpa_dim_metric_v1 AS
SELECT 'TRANSACTION_VOLUME' AS metric_key,'Transaction volume' AS metric_name,'TRANSACTION_FLOW' AS measurement_class,'million' AS standard_unit,'RBI_SINGLE_CATEGORY_ONLY_OR_USE_CHANNEL_TOTAL_FIELD' AS aggregation_rule
UNION ALL SELECT 'TRANSACTION_VALUE','Transaction value','TRANSACTION_FLOW','crore','RBI_SINGLE_CATEGORY_ONLY_OR_USE_CHANNEL_TOTAL_FIELD'
UNION ALL SELECT 'INFRASTRUCTURE_COUNT','Payment infrastructure count','INFRASTRUCTURE_STOCK','count','NON_ADDITIVE_OVER_TIME'
UNION ALL SELECT 'FRAUD_VOLUME','Fraudulent transaction count','FRAUD_MEASURE','million','KEEP_SEPARATE_FROM_PAYMENT_FLOWS'
UNION ALL SELECT 'FRAUD_VALUE','Fraudulent transaction value','FRAUD_MEASURE','crore','KEEP_SEPARATE_FROM_PAYMENT_VALUE'
UNION ALL SELECT 'FRAUD_FREQUENCY','Fraud frequency','FRAUD_RATE','payments per fraud','NON_ADDITIVE'
UNION ALL SELECT 'FRAUD_TO_PAYMENT_BPS','Fraud-to-payment ratio','FRAUD_RATE','basis points','NON_ADDITIVE'
UNION ALL SELECT 'BANKS_LIVE','Live participating banks','INFRASTRUCTURE_STOCK','banks','NON_ADDITIVE_OVER_TIME'
UNION ALL SELECT 'TAG_ISSUANCE_BTD','NETC tag issuance','CUMULATIVE_FY_TO_DATE','nos','DO_NOT_SUM_ACROSS_MONTHS'
UNION ALL SELECT 'ANNUAL_PASS_VOLUME','Annual pass volume reported','BASIS_UNSPECIFIED','million','KEEP_SEPARATE_UNTIL_BASIS_CONFIRMED';

-- Source imports represent absent hierarchy metadata as either NULL or empty text.
CREATE VIEW vw_dpa_dim_rbi_category_v1 AS
SELECT DISTINCT
       SHA2(CONCAT_WS(CHAR(31),'RBI',COALESCE(NULLIF(TRIM(r.category_code),''),''),COALESCE(NULLIF(TRIM(r.category_name),''),''),COALESCE(r.part_id,''),COALESCE(r.section_label,'')),256) AS category_key,
       NULLIF(TRIM(r.category_code),'') AS source_category_code,
       COALESCE(NULLIF(TRIM(r.category_name),''),'Unlabelled RBI category') AS category_name,
       COALESCE(r.category_level,'') AS category_level,
       COALESCE(r.parent_code,'') AS parent_code,
       COALESCE(r.has_children,'') AS has_children,
       COALESCE(r.part_id,'') AS part_id,
       COALESCE(r.section_label,'') AS section_label,
       CASE
            WHEN (r.part_id='I' AND r.section_label='B. Payment Systems' AND r.category_code='2.3' AND r.category_name='IMPS') THEN 'IMPS'
            WHEN (r.part_id='I' AND r.section_label='B. Payment Systems' AND r.category_code='2.6' AND r.category_name='UPI @') THEN 'UPI'
            WHEN (r.part_id='I' AND r.section_label='B. Payment Systems' AND r.category_code='3.3' AND r.category_name='NETC (linked to bank account) @') THEN 'NETC'
       END AS canonical_channel_key
FROM vw_rbi_trusted_observations_v1 r;

-- Normalize result expressions after hashing to preserve source keys across collations.
CREATE VIEW vw_dpa_dim_source_v1 AS
SELECT DISTINCT
       CONVERT(SHA2(CONCAT_WS(CHAR(31),'RBI',COALESCE(r.source_file,''),COALESCE(r.source_sheet,''),COALESCE(CAST(r.reporting_period AS CHAR),'')),256) USING utf8mb4) COLLATE utf8mb4_0900_bin AS source_key,
       CONVERT('RBI' USING utf8mb4) COLLATE utf8mb4_0900_bin AS source_system,
       CONVERT(r.source_file USING utf8mb4) COLLATE utf8mb4_0900_bin AS source_file,
       CONVERT(r.source_sheet USING utf8mb4) COLLATE utf8mb4_0900_bin AS source_sheet,
       CONVERT(r.reporting_period USING utf8mb4) COLLATE utf8mb4_0900_bin AS release_period,
       CONVERT(CAST(NULL AS CHAR(64)) USING utf8mb4) COLLATE utf8mb4_0900_bin AS source_dataset_sha256
FROM vw_rbi_trusted_observations_v1 r
UNION
SELECT DISTINCT
       CONVERT(SHA2(CONCAT_WS(CHAR(31),'NPCI',COALESCE(n.source_file,''),COALESCE(n.source_sheet,''),COALESCE(n.source_dataset_sha256,'')),256) USING utf8mb4) COLLATE utf8mb4_0900_bin,
       CONVERT('NPCI' USING utf8mb4) COLLATE utf8mb4_0900_bin,
       CONVERT(n.source_file USING utf8mb4) COLLATE utf8mb4_0900_bin,
       CONVERT(n.source_sheet USING utf8mb4) COLLATE utf8mb4_0900_bin,
       CONVERT('' USING utf8mb4) COLLATE utf8mb4_0900_bin,
       CONVERT(n.source_dataset_sha256 USING utf8mb4) COLLATE utf8mb4_0900_bin
FROM vw_npci_source_lineage_v1 n;

-- RBI fact grain: one trusted numeric source observation. FY observations are
-- kept in a separate fact below. Source values and release lineage remain present.
CREATE VIEW vw_dpa_rbi_monthly_fact_v1 AS
SELECT r.observation_key,
       STR_TO_DATE(CONCAT(LEFT(CAST(r.observation_period AS CHAR),7),'-01'),'%Y-%m-%d') AS month_key,
       r.reporting_period,r.reporting_fy,CAST(r.observation_period AS CHAR) AS source_observation_period,
       r.observation_type,r.layout,r.part_id,r.section_label,
       c.category_key,
       COALESCE(c.canonical_channel_key,CONCAT('RBI:',c.category_key)) AS channel_key,
       CASE WHEN r.layout IN ('FLOW8','INTERNATIONAL4') AND r.metric='volume' THEN 'TRANSACTION_VOLUME'
            WHEN r.layout IN ('FLOW8','INTERNATIONAL4') AND r.metric='value' THEN 'TRANSACTION_VALUE'
            WHEN r.layout='STOCK4' THEN 'INFRASTRUCTURE_COUNT'
            WHEN r.layout='FRAUD_MONTHLY' AND r.metric='fraud_volume' THEN 'FRAUD_VOLUME'
            WHEN r.layout='FRAUD_MONTHLY' AND r.metric='fraud_value' THEN 'FRAUD_VALUE'
            WHEN r.layout='FRAUD_MONTHLY' AND r.metric='fraud_frequency' THEN 'FRAUD_FREQUENCY'
            WHEN r.layout='FRAUD_MONTHLY' AND r.metric='fraud_to_payment_bps' THEN 'FRAUD_TO_PAYMENT_BPS'
            ELSE CONCAT('RBI_OTHER:',COALESCE(r.metric_id,'UNKNOWN')) END AS metric_key,
       CASE WHEN r.layout IN ('FLOW8','INTERNATIONAL4') THEN 'TRANSACTION_FLOW'
            WHEN r.layout='STOCK4' THEN 'INFRASTRUCTURE_STOCK'
            WHEN r.layout='FRAUD_MONTHLY' THEN 'FRAUD_MEASURE' ELSE 'OTHER' END AS measurement_class,
       r.metric_id AS source_metric_id,r.metric AS source_metric_name,
       r.numeric_value_v1 AS source_numeric_value,r.unit AS source_unit,
       CASE WHEN r.metric IN ('volume','fraud_volume') AND r.unit='lakh' THEN r.numeric_value_v1*0.1
            WHEN r.layout='STOCK4' AND r.unit='lakh' THEN r.numeric_value_v1*100000
            ELSE r.numeric_value_v1 END AS standardized_value,
       CASE WHEN (r.layout IN ('FLOW8','INTERNATIONAL4') AND r.metric='volume') OR (r.layout='FRAUD_MONTHLY' AND r.metric='fraud_volume') THEN 'million'
            WHEN r.layout='STOCK4' THEN 'count'
            WHEN r.layout IN ('FLOW8','INTERNATIONAL4') AND r.metric='value' THEN 'crore'
            WHEN r.layout='FRAUD_MONTHLY' AND r.metric='fraud_value' THEN 'crore'
            WHEN r.metric='fraud_frequency' THEN 'payments per fraud'
            WHEN r.metric='fraud_to_payment_bps' THEN 'basis points'
            ELSE r.unit END AS standardized_unit,
       CASE WHEN r.layout='FLOW8' THEN 'MONTHLY_FLOW'
            WHEN r.layout='INTERNATIONAL4' THEN 'MONTHLY_INTERNATIONAL_OBSERVATION'
            WHEN r.layout='STOCK4' THEN 'POINT_IN_TIME_STOCK'
            WHEN r.layout='FRAUD_MONTHLY' THEN 'MONTHLY_FRAUD_MEASURE' END AS measure_basis,
       SHA2(CONCAT_WS(CHAR(31),'RBI',COALESCE(r.source_file,''),COALESCE(r.source_sheet,''),COALESCE(CAST(r.reporting_period AS CHAR),'')),256) AS source_key,
       CASE WHEN c.canonical_channel_key IS NOT NULL AND r.layout='FLOW8'
            THEN CASE r.unit WHEN 'lakh' THEN r.numeric_value_v1*0.1
                             WHEN 'crore' THEN r.numeric_value_v1 END
       END AS channel_transaction_value,
       'SINGLE_RBI_CATEGORY_ONLY' AS category_aggregation_rule,
       r.source_file,r.source_sheet,r.source_row,r.value AS source_value_text,r.value_raw,r.value_status,
       r.release_revised,r.preferred_release,r.business_key_v1,r.latest_reporting_period
FROM vw_rbi_trusted_observations_v1 r
JOIN vw_dpa_dim_rbi_category_v1 c ON c.category_key=SHA2(CONCAT_WS(CHAR(31),'RBI',COALESCE(NULLIF(TRIM(r.category_code),''),''),COALESCE(NULLIF(TRIM(r.category_name),''),''),COALESCE(r.part_id,''),COALESCE(r.section_label,'')),256)
WHERE r.observation_type IN ('month','as_on')
  AND r.numeric_value_v1 IS NOT NULL
  AND CAST(r.observation_period AS CHAR) REGEXP '^[0-9]{4}-[0-9]{2}(-[0-9]{2})?$';

CREATE VIEW vw_dpa_rbi_fy_fact_v1 AS
SELECT r.observation_key,CAST(r.observation_period AS CHAR) AS observation_fiscal_year,
       r.reporting_period,r.reporting_fy,r.layout,r.part_id,r.section_label,
       c.category_key,
       COALESCE(c.canonical_channel_key,CONCAT('RBI:',c.category_key)) AS channel_key,
       CASE WHEN r.metric='volume' THEN 'TRANSACTION_VOLUME' WHEN r.metric='value' THEN 'TRANSACTION_VALUE' ELSE CONCAT('RBI_OTHER:',COALESCE(r.metric_id,'UNKNOWN')) END AS metric_key,
       r.numeric_value_v1 AS source_numeric_value,r.unit AS source_unit,
       CASE WHEN r.metric='volume' AND r.unit='lakh' THEN r.numeric_value_v1*0.1 ELSE r.numeric_value_v1 END AS standardized_value,
       CASE WHEN r.metric='volume' AND r.unit='lakh' THEN 'million' ELSE r.unit END AS standardized_unit,
       SHA2(CONCAT_WS(CHAR(31),'RBI',COALESCE(r.source_file,''),COALESCE(r.source_sheet,''),COALESCE(CAST(r.reporting_period AS CHAR),'')),256) AS source_key,
       CASE WHEN c.canonical_channel_key IS NOT NULL AND r.layout='FLOW8'
            THEN CASE r.unit WHEN 'lakh' THEN r.numeric_value_v1*0.1
                             WHEN 'crore' THEN r.numeric_value_v1 END
       END AS channel_transaction_value,
       'SINGLE_RBI_CATEGORY_ONLY' AS category_aggregation_rule,
       r.source_file,r.source_sheet,r.source_row,r.value AS source_value_text,r.value_raw,r.value_status,
       r.release_revised,r.preferred_release,r.business_key_v1,r.latest_reporting_period
FROM vw_rbi_trusted_observations_v1 r
JOIN vw_dpa_dim_rbi_category_v1 c ON c.category_key=SHA2(CONCAT_WS(CHAR(31),'RBI',COALESCE(NULLIF(TRIM(r.category_code),''),''),COALESCE(NULLIF(TRIM(r.category_name),''),''),COALESCE(r.part_id,''),COALESCE(r.section_label,'')),256)
WHERE r.observation_type='financial_year' AND r.numeric_value_v1 IS NOT NULL;

CREATE VIEW vw_dpa_dim_fiscal_year_v1 AS
SELECT fy.fiscal_year AS fiscal_year_key,CAST(LEFT(fy.fiscal_year,4) AS UNSIGNED) AS fiscal_year_start,
       CONCAT(CAST(LEFT(fy.fiscal_year,4) AS UNSIGNED),'-',LPAD(MOD(CAST(LEFT(fy.fiscal_year,4) AS UNSIGNED)+1,100),2,'0')) AS fiscal_year_label
FROM (
  SELECT DISTINCT CONVERT(fiscal_year USING utf8mb4) COLLATE utf8mb4_0900_bin AS fiscal_year FROM vw_dpa_dim_month_v1
  UNION
  SELECT DISTINCT CONVERT(observation_fiscal_year USING utf8mb4) COLLATE utf8mb4_0900_bin FROM vw_dpa_rbi_fy_fact_v1
) fy;

-- NPCI metric-cell fact keeps all values and NULL status at source metric grain.
CREATE VIEW vw_dpa_npci_metric_fact_v1 AS
SELECT n.observation_key,n.observation_period AS month_key,n.product_code AS channel_key,
       CASE n.metric_code WHEN 'TXN_VOLUME' THEN 'TRANSACTION_VOLUME'
            WHEN 'TXN_VALUE' THEN 'TRANSACTION_VALUE' WHEN 'BANKS_LIVE' THEN 'BANKS_LIVE'
            WHEN 'TAG_ISSUANCE' THEN 'TAG_ISSUANCE_BTD' WHEN 'ANNUAL_PASS_VOLUME' THEN 'ANNUAL_PASS_VOLUME' END AS metric_key,
       n.metric_code AS source_metric_code,n.source_metric_label,n.measurement_basis,
       n.normalized_value AS standardized_value,n.normalized_unit AS standardized_unit,
       n.source_value_raw,n.source_unit,n.value_status,n.source_month_label,
       SHA2(CONCAT_WS(CHAR(31),'NPCI',COALESCE(n.source_file,''),COALESCE(n.source_sheet,''),COALESCE(n.source_dataset_sha256,'')),256) AS source_key,
       n.source_file,n.source_sheet,n.source_row,n.source_dataset_sha256,n.is_current_partial
FROM vw_npci_source_lineage_v1 n;

CREATE VIEW vw_dpa_npci_monthly_fact_v1 AS
SELECT n.product_code AS channel_key,n.observation_period AS month_key,
       n.calendar_year,n.calendar_month,n.fiscal_year,n.fiscal_year_start,n.fiscal_month_no,
       n.banks_live_count,n.banks_measurement_basis,
       n.transaction_volume_mn,n.transaction_volume_basis,
       n.transaction_value_cr,n.transaction_value_basis,
       n.tag_issuance_nos_btd,n.tag_issuance_basis,
       n.annual_pass_volume_mn_reported,n.annual_pass_volume_basis,
       n.volume_mom_pct,n.value_mom_pct,n.volume_yoy_pct,n.value_yoy_pct,
       n.average_transaction_value_rs,s.volume_share_pct,s.value_share_pct,s.market_share_scope,n.is_current_partial,
       'NPCI' AS source_system,'UPI_IMPS_NETC_MONTHLY' AS fact_scope,
       n.source_file,n.source_sheet,n.representative_source_row
FROM vw_npci_monthly_analytics_v1 n
JOIN vw_npci_market_share_v1 s
  ON s.product_code=n.product_code AND s.observation_period=n.observation_period;

-- Forecast feed is NPCI-only in v1: one regular monthly series per product/metric.
-- The last 12 observed months are explicitly marked as a backtest holdout.
CREATE VIEW vw_dpa_forecast_monthly_v1 AS
SELECT f.source_system,f.channel_key,f.month_key,f.metric_key,f.actual_value,f.unit,
       f.series_key,f.source_file,f.source_sheet,f.is_current_partial,
       CASE WHEN f.month_key>=DATE_SUB(f.series_last_month,INTERVAL 11 MONTH) THEN 'HOLDOUT' ELSE 'TRAIN' END AS temporal_partition,
       'OBSERVED_ACTUAL_WITH_NO_FUTURE_DERIVED_FEATURES' AS leakage_guard
FROM (
  SELECT 'NPCI' AS source_system,n.product_code AS channel_key,n.observation_period AS month_key,
         'TRANSACTION_VOLUME' AS metric_key,n.transaction_volume_mn AS actual_value,'million' AS unit,
         CONCAT('NPCI:',n.product_code,':TRANSACTION_VOLUME') AS series_key,
         n.source_file,n.source_sheet,n.is_current_partial,
         MAX(n.observation_period) OVER (PARTITION BY n.product_code) AS series_last_month
  FROM vw_npci_monthly_analytics_v1 n
  WHERE n.transaction_volume_mn IS NOT NULL AND n.is_current_partial=0
  UNION ALL
  SELECT 'NPCI',n.product_code,n.observation_period,'TRANSACTION_VALUE',n.transaction_value_cr,'crore',
         CONCAT('NPCI:',n.product_code,':TRANSACTION_VALUE'),n.source_file,n.source_sheet,n.is_current_partial,
         MAX(n.observation_period) OVER (PARTITION BY n.product_code) AS series_last_month
  FROM vw_npci_monthly_analytics_v1 n
  WHERE n.transaction_value_cr IS NOT NULL AND n.is_current_partial=0
) f;
