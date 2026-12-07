-- POST-MIGRATION READ-ONLY checks for proposed v1 views.
-- Run only after a separately approved migration. No DDL/DML in this file.
START TRANSACTION READ ONLY;

-- Existing database objects remain intact.
SELECT (SELECT COUNT(*) FROM rbi_payment_indicators_raw) AS raw_rows,
       (SELECT COUNT(*) FROM vw_rbi_numeric) AS numeric_view_rows;
-- Expected: 33420 and 33417.

-- NULL, empty and whitespace canonical keys are excluded before grouping.
SELECT COUNT(*) AS populated_canonical_conflict_groups
FROM (
  SELECT NULLIF(TRIM(r.canonical_observation_key),'') AS clean_key
  FROM rbi_payment_indicators_raw r
  WHERE NULLIF(TRIM(r.canonical_observation_key),'') IS NOT NULL
  GROUP BY NULLIF(TRIM(r.canonical_observation_key),'')
  HAVING COUNT(DISTINCT CASE
    WHEN r.value_status IN ('ok','text_ok') AND NULLIF(TRIM(r.value),'') IS NOT NULL
    THEN CONCAT('V:',CAST(CAST(r.value AS DECIMAL(30,18)) AS CHAR)) ELSE 'N:' END)>1
) conflict_groups;
-- Expected: 51.

-- Expected source snapshot view counts: release observations=33007, current trusted=10720,
-- unresolved candidate rows=410, all-row lineage=33420.
SELECT 'release_observations' AS view_name, COUNT(*) AS row_count FROM vw_rbi_release_observations_v1
UNION ALL SELECT 'trusted_current', COUNT(*) FROM vw_rbi_trusted_observations_v1
UNION ALL SELECT 'unresolved', COUNT(*) FROM vw_rbi_unresolved_conflicts_v1
UNION ALL SELECT 'lineage', COUNT(*) FROM vw_rbi_lineage_v1
UNION ALL SELECT 'source_lineage', COUNT(*) FROM vw_rbi_source_lineage_v1;

-- Per-layout classifications; rows must reconcile to raw_rows.
SELECT r.layout, COUNT(*) AS raw_rows,
       SUM(t.observation_key IS NOT NULL) AS trusted_rows,
       SUM(u.observation_key IS NOT NULL) AS unresolved_rows,
       SUM(h.observation_key IS NOT NULL AND t.observation_key IS NULL AND u.observation_key IS NULL) AS historical_rows,
       SUM(r.value_status NOT IN ('ok','text_ok') AND u.observation_key IS NULL) AS nonnumeric_rows
FROM rbi_payment_indicators_raw r
LEFT JOIN vw_rbi_trusted_observations_v1 t ON t.observation_key=r.observation_key
LEFT JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=r.observation_key
LEFT JOIN vw_rbi_release_observations_v1 h ON h.observation_key=r.observation_key
GROUP BY r.layout;
-- Expected FLOW8: 24640=8384 trusted+0 unresolved+16256 historical.
-- STOCK4: 2912=985 trusted+0 unresolved+1924 historical+3 nonnumeric.
-- INTERNATIONAL4: 2280=1193 trusted+74 unresolved+1013 historical.
-- FRAUD_MONTHLY: 3588=158 trusted+336 unresolved+3094 historical.

-- Row accounting is disjoint; unaccounted_rows must be zero.
SELECT
 (SELECT COUNT(*) FROM rbi_payment_indicators_raw) AS raw_rows,
 (SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1) AS trusted_rows,
 (SELECT COUNT(*) FROM vw_rbi_unresolved_conflicts_v1) AS unresolved_rows,
 (SELECT COUNT(*) FROM vw_rbi_release_observations_v1 h
   LEFT JOIN vw_rbi_trusted_observations_v1 t ON t.observation_key=h.observation_key
   LEFT JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=h.observation_key
   WHERE t.observation_key IS NULL AND u.observation_key IS NULL) AS historical_rows,
 (SELECT COALESCE(SUM(p.numeric_candidate_rows-1),0)
   FROM vw_rbi_reporting_profile_v1 p
   WHERE p.resolution_status='CONSENSUS' AND p.numeric_candidate_rows>1) AS duplicate_numeric_rows,
 (SELECT COUNT(*) FROM rbi_payment_indicators_raw r
   LEFT JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=r.observation_key
   WHERE r.value_status NOT IN ('ok','text_ok') AND u.observation_key IS NULL) AS nonnumeric_rows,
 (SELECT COUNT(*) FROM rbi_payment_indicators_raw)
  - (SELECT COUNT(*) FROM vw_rbi_trusted_observations_v1)
  - (SELECT COUNT(*) FROM vw_rbi_unresolved_conflicts_v1)
  - (SELECT COUNT(*) FROM vw_rbi_release_observations_v1 h
      LEFT JOIN vw_rbi_trusted_observations_v1 t ON t.observation_key=h.observation_key
      LEFT JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=h.observation_key
      WHERE t.observation_key IS NULL AND u.observation_key IS NULL)
  - (SELECT COALESCE(SUM(p.numeric_candidate_rows-1),0)
      FROM vw_rbi_reporting_profile_v1 p
      WHERE p.resolution_status='CONSENSUS' AND p.numeric_candidate_rows>1)
  - (SELECT COUNT(*) FROM rbi_payment_indicators_raw r
      LEFT JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=r.observation_key
      WHERE r.value_status NOT IN ('ok','text_ok') AND u.observation_key IS NULL) AS unaccounted_rows;
-- Expected unaccounted_rows: 0.

-- Trusted and release-history keys are unique at their declared grains: zero rows expected.
SELECT r.reporting_key_v1, COUNT(*) AS rows_per_release_key
FROM vw_rbi_release_observations_v1 r
GROUP BY r.reporting_key_v1 HAVING COUNT(*)<>1;
SELECT t.business_key_v1, COUNT(*) AS rows_per_business_key
FROM vw_rbi_trusted_observations_v1 t
GROUP BY t.business_key_v1 HAVING COUNT(*)<>1;

-- Source conflict rows are all quarantined; trusted and unresolved are disjoint.
SELECT COUNT(*) AS trusted_unresolved_overlap
FROM vw_rbi_trusted_observations_v1 t
JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=t.observation_key;
SELECT COUNT(*) AS canonical_conflict_rows_missing_from_quarantine
FROM rbi_payment_indicators_raw r
JOIN (
  SELECT NULLIF(TRIM(c.canonical_observation_key),'') AS clean_key
  FROM rbi_payment_indicators_raw c
  WHERE NULLIF(TRIM(c.canonical_observation_key),'') IS NOT NULL
  GROUP BY NULLIF(TRIM(c.canonical_observation_key),'')
  HAVING COUNT(DISTINCT CASE
    WHEN c.value_status IN ('ok','text_ok') AND NULLIF(TRIM(c.value),'') IS NOT NULL
    THEN CONCAT('V:',CAST(CAST(c.value AS DECIMAL(30,18)) AS CHAR)) ELSE 'N:' END)>1
) conflict_groups ON NULLIF(TRIM(r.canonical_observation_key),'')=conflict_groups.clean_key
LEFT JOIN vw_rbi_unresolved_conflicts_v1 u ON u.observation_key=r.observation_key
WHERE u.observation_key IS NULL;
-- Both expected zero.

-- Every release-history/current/unresolved row traces to a raw source observation.
SELECT COUNT(*) AS missing_release_source_rows
FROM vw_rbi_release_observations_v1 h
LEFT JOIN rbi_payment_indicators_raw r ON r.observation_key=h.observation_key
WHERE r.observation_key IS NULL;
SELECT COUNT(*) AS missing_unresolved_source_rows
FROM vw_rbi_unresolved_conflicts_v1 u
LEFT JOIN rbi_payment_indicators_raw r ON r.observation_key=u.observation_key
WHERE r.observation_key IS NULL;

-- Current trusted rows use a unique latest release; no values are pooled across releases.
SELECT t.business_key_v1,t.reporting_period,lr.latest_reporting_period,lr.latest_release_count
FROM vw_rbi_trusted_observations_v1 t
JOIN vw_rbi_latest_release_v1 lr ON lr.business_key_v1=t.business_key_v1
WHERE t.reporting_period<>lr.latest_reporting_period OR lr.latest_release_count<>1;

ROLLBACK;
