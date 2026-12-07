-- PROPOSAL ONLY. Rollback for 2026_11_24_001_create_rbi_reporting_layer_v1.sql.
-- Drops only versioned reporting views introduced by that proposal.
-- Does not touch rbi_payment_indicators_raw or vw_rbi_numeric.
DROP VIEW IF EXISTS vw_rbi_source_lineage_v1;
DROP VIEW IF EXISTS vw_rbi_unresolved_conflicts_v1;
DROP VIEW IF EXISTS vw_rbi_trusted_observations_v1;
DROP VIEW IF EXISTS vw_rbi_release_observations_v1;
DROP VIEW IF EXISTS vw_rbi_latest_release_v1;
DROP VIEW IF EXISTS vw_rbi_business_profile_v1;
DROP VIEW IF EXISTS vw_rbi_reporting_profile_v1;
DROP VIEW IF EXISTS vw_rbi_lineage_v1;
