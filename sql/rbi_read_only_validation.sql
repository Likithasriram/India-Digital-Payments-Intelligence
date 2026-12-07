-- Read-only validation queries for india_digital_payments_db.
-- No DDL or DML is present. Run in a MySQL 8 session with SELECT access.
SET TRANSACTION READ ONLY;
START TRANSACTION READ ONLY;

SHOW COLUMNS FROM rbi_payment_indicators_raw;
SHOW COLUMNS FROM vw_rbi_numeric;
SHOW CREATE VIEW vw_rbi_numeric;

SELECT COUNT(*) AS raw_rows,
       COUNT(DISTINCT observation_key) AS distinct_observation_keys,
       SUM(observation_key IS NULL) AS null_observation_keys,
       SUM(canonical_observation_key IS NULL) AS null_canonical_keys,
       SUM(value IS NULL) AS null_values
FROM rbi_payment_indicators_raw;

SELECT COUNT(*) AS numeric_view_rows FROM vw_rbi_numeric;

-- Expected: numeric view includes ok + text_ok; the three marker rows stay out.
SELECT value_status, COUNT(*) AS row_count
FROM rbi_payment_indicators_raw
GROUP BY value_status
ORDER BY value_status;

SELECT
    SUM(value_status IN ('ok', 'text_ok')) AS expected_numeric_rows,
    SUM(value_status = 'ok') AS ok_rows,
    SUM(value_status = 'text_ok') AS text_ok_rows,
    SUM(value_status = 'marker') AS excluded_marker_rows
FROM rbi_payment_indicators_raw;

-- View values should equal the normalized raw value at the view's scale.
-- This also reports any eligible source row missing from the view.
SELECT
    SUM(r.value_status IN ('ok', 'text_ok')) AS eligible_source_rows,
    COUNT(v.observation_key) AS matched_numeric_view_rows,
    SUM(r.value_status IN ('ok', 'text_ok') AND v.observation_key IS NULL) AS missing_from_view,
    SUM(r.value_status = 'marker' AND v.observation_key IS NOT NULL) AS markers_in_view,
    SUM(v.observation_key IS NOT NULL AND NOT
        (v.numeric_value <=> CAST(TRIM(r.value) AS DECIMAL(30,18)))) AS conversion_mismatches
FROM rbi_payment_indicators_raw AS r
LEFT JOIN vw_rbi_numeric AS v ON v.observation_key = r.observation_key;

-- Per-period coverage catches missing releases even when total row counts match.
SELECT r.reporting_period,
       SUM(r.value_status IN ('ok', 'text_ok')) AS eligible_source_rows,
       COUNT(v.observation_key) AS matched_view_rows,
       SUM(r.value_status IN ('ok', 'text_ok') AND v.observation_key IS NULL) AS missing_from_view
FROM rbi_payment_indicators_raw AS r
LEFT JOIN vw_rbi_numeric AS v ON v.observation_key = r.observation_key
GROUP BY r.reporting_period
ORDER BY r.reporting_period;

-- These are precision-loss diagnostics, separate from view accuracy checks.
SELECT
    SUM(CAST(TRIM(value) AS DECIMAL(30,6)) <> CAST(TRIM(value) AS DECIMAL(30,12))) AS scale_6_vs_12,
    SUM(CAST(TRIM(value) AS DECIMAL(30,6)) <> CAST(TRIM(value) AS DECIMAL(30,18))) AS scale_6_vs_18,
    SUM(CAST(TRIM(value) AS DECIMAL(30,12)) <> CAST(TRIM(value) AS DECIMAL(30,18))) AS scale_12_vs_18
FROM rbi_payment_indicators_raw
WHERE value_status IN ('ok', 'text_ok');

SELECT release_revised, COUNT(*) AS row_count
FROM rbi_payment_indicators_raw
GROUP BY release_revised
ORDER BY release_revised;

SELECT reporting_period, COUNT(*) AS row_count
FROM rbi_payment_indicators_raw
GROUP BY reporting_period
ORDER BY reporting_period;

SELECT value_status, COUNT(*) AS row_count, SUM(value IS NULL) AS null_values
FROM rbi_payment_indicators_raw
GROUP BY value_status
ORDER BY value_status;

SELECT COUNT(*) AS repeated_canonical_key_groups
FROM (
    SELECT canonical_observation_key
    FROM rbi_payment_indicators_raw
    WHERE canonical_observation_key IS NOT NULL
    GROUP BY canonical_observation_key
    HAVING COUNT(*) > 1
) AS repeated_keys;

SELECT canonical_observation_key,
       COUNT(*) AS source_rows,
       COUNT(DISTINCT COALESCE(CONCAT('V:', CAST(value AS CHAR)), 'N:')) AS distinct_values
FROM rbi_payment_indicators_raw
WHERE canonical_observation_key IS NOT NULL
GROUP BY canonical_observation_key
HAVING distinct_values > 1
ORDER BY canonical_observation_key;

ROLLBACK;
