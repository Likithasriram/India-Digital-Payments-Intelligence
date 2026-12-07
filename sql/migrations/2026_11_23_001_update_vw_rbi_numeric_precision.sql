-- PROPOSED MIGRATION — REVIEW ONLY. DO NOT RUN UNTIL APPROVED.
-- Updates the numeric type and includes ETL-validated numeric text cells.
-- It does not modify the raw table or any source CSV.
-- Existing view columns and names are preserved in their existing order.

CREATE OR REPLACE
    ALGORITHM=UNDEFINED
    DEFINER=`root`@`localhost`
    SQL SECURITY DEFINER
VIEW `vw_rbi_numeric` AS
SELECT
    `observation_key`,
    `source_file`,
    `reporting_period`,
    `reporting_fy`,
    `category_name`,
    `metric`,
    `unit`,
    `observation_period`,
    CAST(TRIM(`value`) AS DECIMAL(30,18)) AS `numeric_value`
FROM `rbi_payment_indicators_raw`
WHERE `value_status` IN ('ok', 'text_ok');
