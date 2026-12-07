-- PROPOSAL ONLY. MySQL 8.0+ reporting-view migration. DO NOT EXECUTE yet.
-- Adds versioned views only; raw table and vw_rbi_numeric are unchanged.
-- Release identity is source_file + source_sheet + reporting_period.
-- FLOW8/STOCK4 release-to-release changes are retained as historical versions;
-- latest snapshot picks a unique latest release only after within-release consensus.
-- INTERNATIONAL4/FRAUD_MONTHLY disagreements across releases remain quarantined.

CREATE VIEW vw_rbi_lineage_v1 AS
SELECT r.*,
       NULLIF(TRIM(r.canonical_observation_key),'') AS canonical_key_clean,
       SHA2(CONCAT_WS(CHAR(31),r.layout,COALESCE(r.source_file,''),
           COALESCE(r.source_sheet,''),COALESCE(CAST(r.reporting_period AS CHAR),'')),256) AS release_key_v1,
       CASE
         WHEN r.layout IN ('FLOW8','STOCK4') THEN SHA2(CONCAT_WS(CHAR(31),r.layout,
           COALESCE(r.part_id,''),COALESCE(r.section_label,''),
           COALESCE(NULLIF(TRIM(r.category_code),''),CONCAT('LABEL:',COALESCE(NULLIF(TRIM(r.category_name),''),NULLIF(TRIM(r.row_label_raw),''),'~'))),
           COALESCE(r.metric,''),COALESCE(r.unit,''),COALESCE(r.observation_type,''),COALESCE(r.observation_period,'')),256)
         WHEN r.layout IN ('INTERNATIONAL4','FRAUD_MONTHLY') THEN SHA2(CONCAT_WS(CHAR(31),r.layout,
           COALESCE(NULLIF(TRIM(r.category_code),''),CONCAT('LABEL:',COALESCE(NULLIF(TRIM(r.category_name),''),NULLIF(TRIM(r.row_label_raw),''),'~'))),
           COALESCE(r.metric,''),COALESCE(r.unit,''),COALESCE(r.observation_type,''),COALESCE(r.observation_period,'')),256)
         ELSE SHA2(CONCAT_WS(CHAR(31),'UNSUPPORTED',r.observation_key),256)
       END AS business_key_v1,
       CASE
         WHEN r.layout IN ('FLOW8','STOCK4') THEN SHA2(CONCAT_WS(CHAR(31),r.layout,
           COALESCE(r.part_id,''),COALESCE(r.section_label,''),
           COALESCE(NULLIF(TRIM(r.category_code),''),CONCAT('LABEL:',COALESCE(NULLIF(TRIM(r.category_name),''),NULLIF(TRIM(r.row_label_raw),''),'~'))),
           COALESCE(r.metric,''),COALESCE(r.unit,''),COALESCE(r.observation_type,''),COALESCE(r.observation_period,''),
           COALESCE(r.source_file,''),COALESCE(r.source_sheet,''),COALESCE(CAST(r.reporting_period AS CHAR),'')),256)
         WHEN r.layout IN ('INTERNATIONAL4','FRAUD_MONTHLY') THEN SHA2(CONCAT_WS(CHAR(31),r.layout,
           COALESCE(NULLIF(TRIM(r.category_code),''),CONCAT('LABEL:',COALESCE(NULLIF(TRIM(r.category_name),''),NULLIF(TRIM(r.row_label_raw),''),'~'))),
           COALESCE(r.metric,''),COALESCE(r.unit,''),COALESCE(r.observation_type,''),COALESCE(r.observation_period,''),
           COALESCE(r.source_file,''),COALESCE(r.source_sheet,''),COALESCE(CAST(r.reporting_period AS CHAR),'')),256)
         ELSE SHA2(CONCAT_WS(CHAR(31),'UNSUPPORTED',r.observation_key),256)
       END AS reporting_key_v1,
       CASE WHEN NULLIF(TRIM(r.canonical_observation_key),'') IS NULL THEN 'DERIVED_KEY'
            ELSE 'SOURCE_CANONICAL_KEY' END AS key_origin_v1,
       CASE WHEN r.value_status IN ('ok','text_ok') AND NULLIF(TRIM(r.value),'') IS NOT NULL
            THEN CAST(TRIM(r.value) AS DECIMAL(30,18)) ELSE NULL END AS numeric_value_v1
FROM rbi_payment_indicators_raw r;

-- Candidate duplicates/conflicts are evaluated within one identifiable release.
-- Release-level differences are not conflated for FLOW8/STOCK4.
CREATE VIEW vw_rbi_reporting_profile_v1 AS
SELECT p.reporting_key_v1, p.business_key_v1, p.release_key_v1, p.layout,
       COUNT(*) AS candidate_rows,
       SUM(p.numeric_value_v1 IS NOT NULL) AS numeric_candidate_rows,
       MIN(CASE WHEN p.numeric_value_v1 IS NOT NULL THEN p.observation_key END) AS representative_observation_key_v1,
       COUNT(DISTINCT COALESCE(CONCAT('V:',CAST(p.numeric_value_v1 AS CHAR)),'N:')) AS distinct_numeric_values,
       CASE WHEN COUNT(DISTINCT COALESCE(CONCAT('V:',CAST(p.numeric_value_v1 AS CHAR)),'N:'))=1
            THEN 'CONSENSUS' ELSE 'WITHIN_RELEASE_CONFLICT' END AS resolution_status
FROM vw_rbi_lineage_v1 p
GROUP BY p.reporting_key_v1, p.business_key_v1, p.release_key_v1, p.layout;

-- Cross-release business-grain profile is authoritative for the monthly layouts;
-- it deliberately does not resolve the 51 known canonical conflicts.
CREATE VIEW vw_rbi_business_profile_v1 AS
SELECT b.business_key_v1, b.layout,
       COUNT(*) AS candidate_rows,
       COUNT(DISTINCT COALESCE(CONCAT('V:',CAST(b.numeric_value_v1 AS CHAR)),'N:')) AS distinct_numeric_values,
       CASE WHEN COUNT(DISTINCT COALESCE(CONCAT('V:',CAST(b.numeric_value_v1 AS CHAR)),'N:'))=1
            THEN 'CONSENSUS' ELSE 'UNRESOLVED_CONFLICT' END AS resolution_status
FROM vw_rbi_lineage_v1 b
WHERE b.layout IN ('INTERNATIONAL4','FRAUD_MONTHLY')
GROUP BY b.business_key_v1, b.layout;

-- Identifies the latest reporting period and counts distinct release instances at
-- that period. A same-date multi-release tie is withheld instead of ranked arbitrarily.
CREATE VIEW vw_rbi_latest_release_v1 AS
SELECT latest_rows.business_key_v1,
       latest_rows.reporting_period AS latest_reporting_period,
       COUNT(DISTINCT latest_rows.release_key_v1) AS latest_release_count
FROM vw_rbi_lineage_v1 latest_rows
JOIN (
  SELECT m.business_key_v1, MAX(m.reporting_period) AS latest_reporting_period
  FROM vw_rbi_lineage_v1 m
  GROUP BY m.business_key_v1
) maxima
  ON maxima.business_key_v1=latest_rows.business_key_v1
 AND maxima.latest_reporting_period=latest_rows.reporting_period
GROUP BY latest_rows.business_key_v1, latest_rows.reporting_period;

-- Release history: one numeric consensus observation per release-specific key.
-- FLOW8/STOCK4 retain all reporting versions here. International/fraud business
-- conflicts are held out across releases. All candidates remain in lineage.
CREATE VIEW vw_rbi_release_observations_v1 AS
SELECT l.*, p.candidate_rows AS release_candidate_rows,
       'RELEASE_GRAIN_NUMERIC_CONSENSUS' AS release_trust_basis_v1
FROM vw_rbi_lineage_v1 l
JOIN vw_rbi_reporting_profile_v1 p
  ON p.reporting_key_v1=l.reporting_key_v1
LEFT JOIN vw_rbi_business_profile_v1 b
  ON b.business_key_v1=l.business_key_v1 AND b.layout=l.layout
WHERE p.resolution_status='CONSENSUS'
  AND l.numeric_value_v1 IS NOT NULL
  AND (l.layout IN ('FLOW8','STOCK4') OR b.resolution_status='CONSENSUS')
  AND l.observation_key=p.representative_observation_key_v1;

-- Current trusted snapshot: one latest-release fact per business key. Flow/stock
-- values may differ from older releases; that is version history, not a same-release
-- conflict. Tied latest releases are excluded pending review. STOCK4 is non-additive
-- across observation periods; categories remain at source grain with no rollups.
CREATE VIEW vw_rbi_trusted_observations_v1 AS
SELECT l.*, lr.latest_reporting_period, lr.latest_release_count,
       'LATEST_UNIQUE_RELEASE' AS trust_basis_v1,
       'CATEGORY_GRAIN_ONLY; STOCK4_NON_ADDITIVE_OVER_TIME' AS aggregation_guard_v1
FROM vw_rbi_release_observations_v1 l
JOIN vw_rbi_latest_release_v1 lr
  ON lr.business_key_v1=l.business_key_v1
WHERE l.reporting_period=lr.latest_reporting_period
  AND lr.latest_release_count=1;

-- Review set: all rows from within-release conflicts; all releases for an
-- International/Fraud business-grain conflict; and all candidates in an ambiguous
-- latest-release tie. No winner is assigned.
CREATE VIEW vw_rbi_unresolved_conflicts_v1 AS
SELECT l.*,
       CASE WHEN p.resolution_status='WITHIN_RELEASE_CONFLICT' THEN 'WITHIN_RELEASE_CONFLICT'
            WHEN b.resolution_status='UNRESOLVED_CONFLICT' THEN 'CROSS_RELEASE_BUSINESS_CONFLICT'
            ELSE 'LATEST_RELEASE_TIE' END AS resolution_status_v1
FROM vw_rbi_lineage_v1 l
LEFT JOIN vw_rbi_reporting_profile_v1 p
  ON p.reporting_key_v1=l.reporting_key_v1
LEFT JOIN vw_rbi_business_profile_v1 b
  ON b.business_key_v1=l.business_key_v1 AND b.layout=l.layout
LEFT JOIN vw_rbi_latest_release_v1 lr
  ON lr.business_key_v1=l.business_key_v1
WHERE p.resolution_status='WITHIN_RELEASE_CONFLICT'
   OR b.resolution_status='UNRESOLVED_CONFLICT'
   OR (l.reporting_period=lr.latest_reporting_period AND lr.latest_release_count>1);

CREATE VIEW vw_rbi_source_lineage_v1 AS
SELECT observation_key, source_file, source_sheet, source_row, reporting_period,
       reporting_fy, layout, part_id, part_number, section_key, section_label,
       category_code, category_name, category_level, parent_code, has_children,
       metric_id, metric, unit, observation_type, observation_period,
       value, value_raw, value_status, release_revised, preferred_release,
       canonical_observation_key, canonical_key_clean, release_key_v1,
       business_key_v1, reporting_key_v1, key_origin_v1
FROM vw_rbi_lineage_v1;

