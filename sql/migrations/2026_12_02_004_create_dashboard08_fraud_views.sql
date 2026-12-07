-- Dashboard 08 coverage and release history. Run in india_digital_payments_db.
-- These statements add two views. Existing production objects are preserved.
CREATE SQL SECURITY INVOKER VIEW vw_dpa_rbi_fraud_monthly_status_v1 AS
SELECT m.month_key, d.metric_key, d.standard_unit,
       CASE WHEN q.month_key IS NOT NULL THEN 'QUARANTINED'
            WHEN t.observation_key IS NOT NULL THEN 'AVAILABLE'
            ELSE 'UNAVAILABLE' END AS coverage_status,
       CASE WHEN q.month_key IS NULL THEN t.standardized_value END AS standardized_value,
       CASE WHEN q.month_key IS NULL THEN t.observation_key END AS observation_key,
       CASE WHEN q.month_key IS NULL THEN t.reporting_period END AS reporting_period,
       CASE WHEN q.month_key IS NULL THEN t.source_file END AS source_file,
       CASE WHEN q.month_key IS NULL THEN t.source_sheet END AS source_sheet,
       CASE WHEN q.month_key IS NULL THEN t.source_row END AS source_row,
       CASE WHEN q.month_key IS NULL THEN t.source_unit END AS source_unit
FROM vw_dpa_dim_month_v1 m
CROSS JOIN vw_dpa_dim_metric_v1 d
LEFT JOIN vw_dpa_rbi_monthly_fact_v1 t
  ON t.month_key = m.month_key AND CAST(t.metric_key AS BINARY) = CAST(d.metric_key AS BINARY)
 AND t.layout = 'FRAUD_MONTHLY'
 AND t.category_key = 'b06ac06a9f7b686e8bd44e7a3d51306aa5fd2b60026b7df8cfd4ce00cba18b62'
 AND t.reporting_period <= '2026-03'
LEFT JOIN (
    SELECT CONCAT(SUBSTR(observation_period, 1, 7), '-01') AS month_key,
           UPPER(metric) AS metric_key
    FROM vw_rbi_unresolved_conflicts_v1
    WHERE layout = 'FRAUD_MONTHLY' AND category_name = 'Domestic payment fraud'
      AND reporting_period <= '2026-03'
    GROUP BY CONCAT(SUBSTR(observation_period, 1, 7), '-01'), UPPER(metric)
) q ON q.month_key = m.month_key AND CAST(q.metric_key AS BINARY) = CAST(d.metric_key AS BINARY)
WHERE m.month_key BETWEEN '2022-09-01' AND '2026-03-01'
  AND d.metric_key IN ('FRAUD_VOLUME', 'FRAUD_VALUE', 'FRAUD_FREQUENCY', 'FRAUD_TO_PAYMENT_BPS');

CREATE SQL SECURITY INVOKER VIEW vw_dpa_rbi_fraud_release_history_v1 AS
SELECT l.observation_key,
       CAST(CONCAT(SUBSTR(l.observation_period, 1, 7), '-01') AS DATE) AS month_key,
       UPPER(l.metric) AS metric_key,
       l.reporting_period, l.part_id, l.source_file, l.source_sheet, l.source_row,
       l.column_position, l.row_label_raw, l.unit AS source_unit, l.value_raw,
       l.numeric_value_v1, l.preferred_release, l.release_revised,
       CASE WHEN q.observation_key IS NOT NULL THEN 'QUARANTINED'
            WHEN t.observation_key IS NOT NULL THEN 'ACCEPTED'
            ELSE 'HISTORICAL' END AS release_status,
       q.resolution_status_v1 AS conflict_reason
FROM vw_rbi_lineage_v1 l
LEFT JOIN (
    SELECT observation_key, MAX(resolution_status_v1) AS resolution_status_v1
    FROM vw_rbi_unresolved_conflicts_v1
    WHERE layout = 'FRAUD_MONTHLY' AND reporting_period <= '2026-03'
    GROUP BY observation_key
) q ON q.observation_key = l.observation_key
LEFT JOIN (
    SELECT DISTINCT observation_key
    FROM vw_rbi_trusted_observations_v1
    WHERE layout = 'FRAUD_MONTHLY' AND reporting_period <= '2026-03'
) t ON t.observation_key = l.observation_key
WHERE l.layout = 'FRAUD_MONTHLY' AND l.category_name = 'Domestic payment fraud'
  AND l.observation_period BETWEEN '2022-09' AND '2026-03'
  AND l.reporting_period <= '2026-03';
