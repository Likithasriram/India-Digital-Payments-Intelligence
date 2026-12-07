/*
STEP 16C REVIEW POINTER / NO DDL
The versioned implementation proposal is:
  sql/migrations/2026_11_24_001_create_rbi_reporting_layer_v1.sql
Rollback proposal:
  sql/rollback/2026_11_24_001_create_rbi_reporting_layer_v1_rollback.sql
Post-migration read-only checks:
  sql/rbi_step16c_reporting_validation.sql

The migration adds only versioned views. It does not change rbi_payment_indicators_raw
or vw_rbi_numeric. Every row retains source lineage and a release-specific key. FLOW8/STOCK4
release versions remain available in vw_rbi_release_observations_v1; the current snapshot
selects one unique latest release per business key only after within-release consensus.
INTERNATIONAL4/FRAUD_MONTHLY values must also agree across releases; the 51 known canonical
conflict groups remain unresolved. STOCK4 remains non-additive over time. Parent/child
categories remain at source grain; metric, unit, observation type, and period are keyed.

Source-only dry run (2026-11-24):
  raw/lineage candidates: 33,420
  canonical conflict groups after blank-key exclusion: 51
  prior broad profile: 2,318 groups (8,952 candidates); after release-aware review, 51 groups (410 candidates) remain unresolved
  trusted latest-snapshot observations: 10,720; release-history observations: 33,007
  historical release candidates outside current snapshot: 22,287; duplicate extras: 0
  numeric view baseline: 33,417 (must remain unchanged)

The previous 2,318-group profile incorrectly treated all releases as one candidate set.
Release-aware profiling reclassifies FLOW8/STOCK4 differences as valid release versions: no
within-release conflicts and no latest-release ties were found. International/fraud
conflicts remain quarantined. Counts are source dry-run expectations; this proposal has
not been executed.
*/

-- Read-only source/database canonical conflict preflight. Empty keys are excluded.
SELECT COUNT(*) AS populated_canonical_conflict_groups FROM (
  SELECT NULLIF(TRIM(canonical_observation_key),'') AS clean_key
  FROM rbi_payment_indicators_raw
  WHERE NULLIF(TRIM(canonical_observation_key),'') IS NOT NULL
  GROUP BY NULLIF(TRIM(canonical_observation_key),'')
  HAVING COUNT(DISTINCT CASE WHEN value_status IN ('ok','text_ok') AND NULLIF(TRIM(value),'') IS NOT NULL
      THEN CONCAT('V:',CAST(CAST(value AS DECIMAL(30,18)) AS CHAR)) ELSE 'N:' END)>1
) AS populated_conflicts;
-- Expected from the current source snapshot: 51.
