-- Dashboard 09 only. Apply in the intended database before importing the frozen release.
CREATE TABLE dpa_ml_release_v1 (
    release_id TINYINT UNSIGNED PRIMARY KEY CHECK (release_id = 1),
    model_version CHAR(64) NOT NULL,
    release_sha256 CHAR(64) NOT NULL,
    source_system VARCHAR(16) NOT NULL CHECK (source_system = 'LIVE_MYSQL'),
    provenance JSON NOT NULL
) ENGINE=InnoDB;

CREATE TABLE dpa_ml_series_v1 (
    series_key VARCHAR(64) PRIMARY KEY,
    release_id TINYINT UNSIGNED NOT NULL,
    channel_key VARCHAR(8) NOT NULL CHECK (channel_key IN ('UPI','IMPS','NETC')),
    metric_key VARCHAR(32) NOT NULL,
    unit VARCHAR(12) NOT NULL,
    selected_model VARCHAR(24) NOT NULL,
    parameters_json JSON NOT NULL,
    selection_criterion VARCHAR(40) NOT NULL,
    selection_origin DATE NOT NULL,
    prior_baseline VARCHAR(24) NOT NULL,
    baseline_improvement_pct DECIMAL(38,18) NULL,
    residual_status VARCHAR(32) NOT NULL,
    ljung_box_p_value DECIMAL(38,18) NULL,
    final_fit_status VARCHAR(32) NOT NULL,
    fit_optimizer VARCHAR(24) NULL,
    warning_codes VARCHAR(512) NULL,
    diagnostics_json JSON NOT NULL,
    UNIQUE (channel_key, metric_key),
    FOREIGN KEY (release_id) REFERENCES dpa_ml_release_v1(release_id),
    CHECK ((metric_key = 'TRANSACTION_VOLUME' AND unit = 'million') OR
           (metric_key = 'TRANSACTION_VALUE' AND unit = 'crore'))
) ENGINE=InnoDB;

CREATE TABLE dpa_ml_evaluation_v1 (
    series_key VARCHAR(64) NOT NULL,
    evaluation_scope ENUM('BACKTEST','HOLDOUT') NOT NULL,
    model_name VARCHAR(24) NOT NULL,
    evaluation_start DATE NOT NULL,
    evaluation_end DATE NOT NULL,
    expected_forecasts SMALLINT UNSIGNED NOT NULL,
    valid_forecasts SMALLINT UNSIGNED NOT NULL,
    mae DECIMAL(38,18) NULL,
    rmse DECIMAL(38,18) NULL,
    mape_pct DECIMAL(38,18) NULL,
    smape_pct DECIMAL(38,18) NULL,
    wape_pct DECIMAL(38,18) NULL,
    bias DECIMAL(38,18) NULL,
    interval_count SMALLINT UNSIGNED NOT NULL,
    hits_80 SMALLINT UNSIGNED NOT NULL,
    hits_95 SMALLINT UNSIGNED NOT NULL,
    PRIMARY KEY (series_key, evaluation_scope, model_name),
    FOREIGN KEY (series_key) REFERENCES dpa_ml_series_v1(series_key),
    CHECK (valid_forecasts <= expected_forecasts AND hits_80 <= hits_95 AND hits_95 <= interval_count
           AND interval_count <= valid_forecasts AND evaluation_start <= evaluation_end)
) ENGINE=InnoDB;

CREATE TABLE dpa_ml_monthly_v1 (
    series_key VARCHAR(64) NOT NULL,
    month_key DATE NOT NULL CHECK (DAYOFMONTH(month_key) = 1),
    record_type ENUM('ACTUAL','HOLDOUT','FUTURE') NOT NULL,
    forecast_origin DATE NULL,
    forecast_horizon TINYINT UNSIGNED NULL,
    point_value DECIMAL(38,18) NULL,
    forecast_status VARCHAR(32) NULL,
    fit_converged BOOLEAN NULL,
    lower_80 DECIMAL(38,18) NULL,
    upper_80 DECIMAL(38,18) NULL,
    lower_95 DECIMAL(38,18) NULL,
    upper_95 DECIMAL(38,18) NULL,
    interval_method VARCHAR(40) NULL,
    calibration_n SMALLINT UNSIGNED NULL,
    source_artifact VARCHAR(100) NOT NULL,
    source_file VARCHAR(255) NULL,
    source_sheet VARCHAR(128) NULL,
    PRIMARY KEY (series_key, month_key, record_type),
    FOREIGN KEY (series_key) REFERENCES dpa_ml_series_v1(series_key),
    CHECK ((record_type = 'ACTUAL' AND forecast_origin IS NULL AND forecast_horizon IS NULL
            AND point_value IS NOT NULL AND source_file IS NOT NULL AND source_sheet IS NOT NULL
            AND lower_80 IS NULL AND lower_95 IS NULL) OR
           (record_type <> 'ACTUAL' AND forecast_origin IS NOT NULL AND forecast_horizon IS NOT NULL
            AND DAYOFMONTH(forecast_origin) = 1 AND forecast_horizon BETWEEN 1 AND 12
            AND TIMESTAMPDIFF(MONTH, forecast_origin, month_key) = forecast_horizon)),
    CHECK ((lower_80 IS NULL AND upper_80 IS NULL) OR
           (lower_80 IS NOT NULL AND upper_80 IS NOT NULL AND point_value IS NOT NULL
            AND lower_80 <= point_value AND point_value <= upper_80 AND lower_80 < upper_80)),
    CHECK ((lower_95 IS NULL AND upper_95 IS NULL) OR
           (lower_95 IS NOT NULL AND upper_95 IS NOT NULL AND lower_80 IS NOT NULL AND upper_80 IS NOT NULL
            AND lower_95 <= lower_80 AND upper_80 <= upper_95))
) ENGINE=InnoDB;

CREATE TABLE dpa_ml_anomaly_v1 (
    series_key VARCHAR(64) NOT NULL,
    month_key DATE NOT NULL CHECK (DAYOFMONTH(month_key) = 1),
    method ENUM('ROLLING_YOY_MAD','ONE_STEP_FORECAST_ERROR') NOT NULL,
    temporal_partition ENUM('TRAIN','HOLDOUT') NOT NULL,
    status VARCHAR(40) NOT NULL,
    anomaly_score DECIMAL(38,18) NULL,
    threshold_score DECIMAL(38,18) NULL,
    direction VARCHAR(12) NULL,
    severity VARCHAR(12) NULL,
    forecast_origin DATE NULL,
    forecast_value DECIMAL(38,18) NULL,
    transformed_value_log_pct DECIMAL(38,18) NULL,
    reference_log_pct DECIMAL(38,18) NULL,
    scaled_mad_log_pct DECIMAL(38,18) NULL,
    history_n SMALLINT UNSIGNED NULL,
    calibration_n SMALLINT UNSIGNED NULL,
    explanation TEXT NOT NULL,
    PRIMARY KEY (series_key, month_key, method),
    FOREIGN KEY (series_key) REFERENCES dpa_ml_series_v1(series_key),
    CHECK ((status = 'FLAGGED' AND anomaly_score IS NOT NULL AND threshold_score IS NOT NULL
            AND anomaly_score > threshold_score) OR
           (status = 'WITHIN_THRESHOLD' AND anomaly_score IS NOT NULL AND threshold_score IS NOT NULL
            AND anomaly_score <= threshold_score) OR
           (status = 'INSUFFICIENT_CALIBRATION' AND anomaly_score IS NOT NULL AND threshold_score IS NULL) OR
           (status NOT IN ('FLAGGED','WITHIN_THRESHOLD','INSUFFICIENT_CALIBRATION') AND anomaly_score IS NULL)),
    CHECK (forecast_origin IS NULL OR (method = 'ONE_STEP_FORECAST_ERROR'
           AND DAYOFMONTH(forecast_origin) = 1 AND TIMESTAMPDIFF(MONTH, forecast_origin, month_key) = 1))
) ENGINE=InnoDB;

CREATE SQL SECURITY INVOKER VIEW vw_dpa_ml_month_v1 AS
SELECT DISTINCT month_key, YEAR(month_key) AS calendar_year, MONTH(month_key) AS calendar_month,
       YEAR(month_key) - (MONTH(month_key) < 4) AS fiscal_year_start,
       CONCAT(YEAR(month_key) - (MONTH(month_key) < 4), '-',
              LPAD(MOD(YEAR(month_key) + (MONTH(month_key) >= 4),100),2,'0')) AS fiscal_year,
       MOD(MONTH(month_key) + 8,12) + 1 AS fiscal_month_number
FROM dpa_ml_monthly_v1;

CREATE SQL SECURITY INVOKER VIEW vw_dpa_ml_series_v1 AS
SELECT s.*, r.model_version, r.release_sha256, r.source_system, r.provenance
FROM dpa_ml_series_v1 s JOIN dpa_ml_release_v1 r USING (release_id);

CREATE SQL SECURITY INVOKER VIEW vw_dpa_ml_evaluation_v1 AS
SELECT e.*, s.channel_key, s.metric_key, s.unit, s.model_version,
       (e.model_name = s.selected_model) AS is_selected_model,
       (e.expected_forecasts = e.valid_forecasts) AS is_complete,
       100.0 * e.hits_80 / NULLIF(e.interval_count, 0) AS interval_coverage_80_pct,
       100.0 * e.hits_95 / NULLIF(e.interval_count, 0) AS interval_coverage_95_pct
FROM dpa_ml_evaluation_v1 e JOIN vw_dpa_ml_series_v1 s USING (series_key);

CREATE SQL SECURITY INVOKER VIEW vw_dpa_ml_monthly_v1 AS
SELECT f.series_key, f.month_key, f.record_type, s.channel_key, s.metric_key, s.unit,
       s.model_version, CASE WHEN f.record_type <> 'ACTUAL' THEN s.selected_model END AS model_name,
       f.forecast_origin, f.forecast_horizon, f.point_value, f.forecast_status, f.fit_converged,
       f.source_artifact, f.source_file, f.source_sheet, s.release_sha256
FROM dpa_ml_monthly_v1 f JOIN vw_dpa_ml_series_v1 s USING (series_key);

-- Bounds are deliberately separate and at native series-month-record-type grain.
CREATE SQL SECURITY INVOKER VIEW vw_dpa_ml_monthly_interval_v1 AS
SELECT f.series_key, f.month_key, f.record_type, s.channel_key, s.metric_key, s.unit, s.model_version,
       s.selected_model AS model_name, f.forecast_origin, f.forecast_horizon,
       f.lower_80, f.upper_80, f.lower_95, f.upper_95, f.interval_method, f.calibration_n
FROM dpa_ml_monthly_v1 f JOIN vw_dpa_ml_series_v1 s USING (series_key)
WHERE f.record_type <> 'ACTUAL';

CREATE SQL SECURITY INVOKER VIEW vw_dpa_ml_anomaly_score_v1 AS
SELECT a.*, s.channel_key, s.metric_key, s.unit, s.model_version, f.point_value AS actual_value,
       CASE a.status WHEN 'FLAGGED' THEN 1 WHEN 'WITHIN_THRESHOLD' THEN 0 END AS method_decision
FROM dpa_ml_anomaly_v1 a JOIN vw_dpa_ml_series_v1 s USING (series_key)
LEFT JOIN dpa_ml_monthly_v1 f ON f.series_key=a.series_key AND f.month_key=a.month_key AND f.record_type='ACTUAL';

CREATE SQL SECURITY INVOKER VIEW vw_dpa_ml_anomaly_month_v1 AS
SELECT series_key, month_key, channel_key, metric_key, unit, model_version, temporal_partition,
       COUNT(*) AS methods_expected, COUNT(anomaly_score) AS methods_scored, COUNT(method_decision) AS methods_decided,
       MAX(method_decision) AS event_flag
FROM vw_dpa_ml_anomaly_score_v1
GROUP BY series_key, month_key, channel_key, metric_key, unit, model_version, temporal_partition;

CREATE SQL SECURITY INVOKER VIEW vw_dpa_ml_anomaly_event_v1 AS
SELECT m.*, 'STATISTICAL_FLAG_UNCONFIRMED' AS event_classification
FROM vw_dpa_ml_anomaly_month_v1 m WHERE event_flag = 1;
