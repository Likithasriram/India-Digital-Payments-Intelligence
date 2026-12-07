-- READ ONLY MySQL checks for Step 16. No DDL/DML; use SELECT privileges.
START TRANSACTION READ ONLY;

-- Empty strings are non-NULL and must not be treated as one canonical identity.
SELECT CASE WHEN NULLIF(TRIM(canonical_observation_key),'') IS NULL
            THEN 'UNKEYED' ELSE 'KEYED' END key_status,
       COUNT(*) rows,
       COUNT(DISTINCT CAST(value AS DECIMAL(30,18))) numeric_values
FROM rbi_payment_indicators_raw
GROUP BY key_status;

-- Canonical conflict counts excluding blank keys; compare with source-only 51.
SELECT COUNT(*) AS populated_conflict_groups FROM (
 SELECT NULLIF(TRIM(canonical_observation_key),'') k
 FROM rbi_payment_indicators_raw
 WHERE NULLIF(TRIM(canonical_observation_key),'') IS NOT NULL
 GROUP BY k
 HAVING COUNT(DISTINCT COALESCE(CONCAT('V:',CAST(CAST(value AS DECIMAL(30,18)) AS CHAR)),'N:'))>1
) x;

-- Inspect all unresolved populated-key candidates with full source lineage.
SELECT canonical_observation_key, layout, observation_period, metric, unit, value,
       release_revised, preferred_release, source_file, source_sheet, source_row,
       observation_key
FROM rbi_payment_indicators_raw
WHERE NULLIF(TRIM(canonical_observation_key),'') IN (
 SELECT NULLIF(TRIM(canonical_observation_key),'')
 FROM rbi_payment_indicators_raw
 WHERE NULLIF(TRIM(canonical_observation_key),'') IS NOT NULL
 GROUP BY NULLIF(TRIM(canonical_observation_key),'')
 HAVING COUNT(DISTINCT COALESCE(CONCAT('V:',CAST(CAST(value AS DECIMAL(30,18)) AS CHAR)),'N:'))>1
)
ORDER BY canonical_observation_key, reporting_period, source_file, source_row;

-- Preferred fraud rows must be exactly one and belong to latest reporting release.
WITH f AS (
 SELECT canonical_observation_key, MAX(reporting_period) latest_release,
        SUM(preferred_release='TRUE') preferred_count,
        MAX(CASE WHEN preferred_release='TRUE' THEN reporting_period END) preferred_period
 FROM rbi_payment_indicators_raw
 WHERE layout='FRAUD_MONTHLY'
 GROUP BY canonical_observation_key
)
SELECT * FROM f
WHERE preferred_count<>1 OR preferred_period<>latest_release;

ROLLBACK;
