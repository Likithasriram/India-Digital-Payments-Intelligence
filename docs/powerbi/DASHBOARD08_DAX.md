# Dashboard 08 DAX measures

Add each block separately as a model measure after importing the two SQL views. The four month measures are used by charts; card and matrix wrappers provide separate filter behavior.

Format for **Fraud Anchor Month** is `MMM yyyy`.

```dax
Fraud Anchor Month =
MAXX (
    FILTER (
        VALUES ( 'vw_dpa_dim_month_v1'[month_key] ),
        'vw_dpa_dim_month_v1'[month_key] >= DATE ( 2022, 9, 1 ) && 'vw_dpa_dim_month_v1'[month_key] <= DATE ( 2026, 3, 1 )
    ),
    'vw_dpa_dim_month_v1'[month_key]
)
```

Format for **Fraud Volume (Lakh) Monthly** is `#,0.00`.

```dax
Fraud Volume (Lakh) Monthly =
VAR Accepted =
    CALCULATETABLE (
        'vw_dpa_rbi_fraud_monthly_status_v1',
        KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[metric_key] = "FRAUD_VOLUME" ),
        KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[coverage_status] = "AVAILABLE" )
    )
RETURN
    IF (
        HASONEVALUE ( 'vw_dpa_dim_month_v1'[month_key] ) && COUNTROWS ( Accepted ) = 1,
        MAXX ( Accepted, 'vw_dpa_rbi_fraud_monthly_status_v1'[standardized_value] ) * 10
    )
```

Format for **Fraud Volume (Lakh) Card** is `#,0.00`.

```dax
Fraud Volume (Lakh) Card =
VAR Anchor = [Fraud Anchor Month]
RETURN
    IF (
        NOT ISBLANK ( Anchor ),
        CALCULATE ( [Fraud Volume (Lakh) Monthly], KEEPFILTERS ( 'vw_dpa_dim_month_v1'[month_key] = Anchor ) )
    )
```

Format for **Fraud Value (Crore) Monthly** is `#,0.00`.

```dax
Fraud Value (Crore) Monthly =
VAR Accepted =
    CALCULATETABLE (
        'vw_dpa_rbi_fraud_monthly_status_v1',
        KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[metric_key] = "FRAUD_VALUE" ),
        KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[coverage_status] = "AVAILABLE" )
    )
RETURN
    IF (
        HASONEVALUE ( 'vw_dpa_dim_month_v1'[month_key] ) && COUNTROWS ( Accepted ) = 1,
        MAXX ( Accepted, 'vw_dpa_rbi_fraud_monthly_status_v1'[standardized_value] )
    )
```

Format for **Fraud Value (Crore) Card** is `#,0.00`.

```dax
Fraud Value (Crore) Card =
VAR Anchor = [Fraud Anchor Month]
RETURN
    IF (
        NOT ISBLANK ( Anchor ),
        CALCULATE ( [Fraud Value (Crore) Monthly], KEEPFILTERS ( 'vw_dpa_dim_month_v1'[month_key] = Anchor ) )
    )
```

Format for **RBI Frequency Monthly** is `#,0`.

```dax
RBI Frequency Monthly =
VAR Accepted =
    CALCULATETABLE (
        'vw_dpa_rbi_fraud_monthly_status_v1',
        KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[metric_key] = "FRAUD_FREQUENCY" ),
        KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[coverage_status] = "AVAILABLE" )
    )
RETURN
    IF (
        HASONEVALUE ( 'vw_dpa_dim_month_v1'[month_key] ) && COUNTROWS ( Accepted ) = 1,
        MAXX ( Accepted, 'vw_dpa_rbi_fraud_monthly_status_v1'[standardized_value] )
    )
```

Format for **RBI Frequency Card** is `#,0`.

```dax
RBI Frequency Card =
VAR Anchor = [Fraud Anchor Month]
RETURN
    IF (
        NOT ISBLANK ( Anchor ),
        CALCULATE ( [RBI Frequency Monthly], KEEPFILTERS ( 'vw_dpa_dim_month_v1'[month_key] = Anchor ) )
    )
```

Format for **RBI FTS (bps) Monthly** is `0.000`.

```dax
RBI FTS (bps) Monthly =
VAR Accepted =
    CALCULATETABLE (
        'vw_dpa_rbi_fraud_monthly_status_v1',
        KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[metric_key] = "FRAUD_TO_PAYMENT_BPS" ),
        KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[coverage_status] = "AVAILABLE" )
    )
RETURN
    IF (
        HASONEVALUE ( 'vw_dpa_dim_month_v1'[month_key] ) && COUNTROWS ( Accepted ) = 1,
        MAXX ( Accepted, 'vw_dpa_rbi_fraud_monthly_status_v1'[standardized_value] )
    )
```

Format for **RBI FTS (bps) Card** is `0.000`.

```dax
RBI FTS (bps) Card =
VAR Anchor = [Fraud Anchor Month]
RETURN
    IF (
        NOT ISBLANK ( Anchor ),
        CALCULATE ( [RBI FTS (bps) Monthly], KEEPFILTERS ( 'vw_dpa_dim_month_v1'[month_key] = Anchor ) )
    )
```

Format for **Fraud Volume (Lakh) Matrix** is `#,0.00`.

```dax
Fraud Volume (Lakh) Matrix =
VAR EligibleMonths =
    FILTER (
        VALUES ( 'vw_dpa_dim_month_v1'[month_key] ),
        'vw_dpa_dim_month_v1'[month_key] >= DATE ( 2022, 9, 1 ) && 'vw_dpa_dim_month_v1'[month_key] <= DATE ( 2026, 3, 1 )
    )
VAR MonthsWithValues =
    FILTER ( EligibleMonths, NOT ISBLANK ( CALCULATE ( [Fraud Volume (Lakh) Monthly] ) ) )
RETURN
    SWITCH (
        TRUE (),
        ISINSCOPE ( 'vw_dpa_dim_month_v1'[month_key] ), [Fraud Volume (Lakh) Monthly],
        ISINSCOPE ( 'vw_dpa_dim_fiscal_year_v1'[fiscal_year_label] ) && COUNTROWS ( MonthsWithValues ) = 12,
            SUMX ( MonthsWithValues, CALCULATE ( [Fraud Volume (Lakh) Monthly] ) ),
        BLANK ()
    )
```

Format for **Fraud Value (Crore) Matrix** is `#,0.00`.

```dax
Fraud Value (Crore) Matrix =
VAR EligibleMonths =
    FILTER (
        VALUES ( 'vw_dpa_dim_month_v1'[month_key] ),
        'vw_dpa_dim_month_v1'[month_key] >= DATE ( 2022, 9, 1 ) && 'vw_dpa_dim_month_v1'[month_key] <= DATE ( 2026, 3, 1 )
    )
VAR MonthsWithValues =
    FILTER ( EligibleMonths, NOT ISBLANK ( CALCULATE ( [Fraud Value (Crore) Monthly] ) ) )
RETURN
    SWITCH (
        TRUE (),
        ISINSCOPE ( 'vw_dpa_dim_month_v1'[month_key] ), [Fraud Value (Crore) Monthly],
        ISINSCOPE ( 'vw_dpa_dim_fiscal_year_v1'[fiscal_year_label] ) && COUNTROWS ( MonthsWithValues ) = 12,
            SUMX ( MonthsWithValues, CALCULATE ( [Fraud Value (Crore) Monthly] ) ),
        BLANK ()
    )
```

Format for **RBI Frequency Matrix** is `#,0`.

```dax
RBI Frequency Matrix =
IF (
    ISINSCOPE ( 'vw_dpa_dim_month_v1'[month_key] ),
    [RBI Frequency Monthly]
)
```

Format for **RBI FTS (bps) Matrix** is `0.000`.

```dax
RBI FTS (bps) Matrix =
IF (
    ISINSCOPE ( 'vw_dpa_dim_month_v1'[month_key] ),
    [RBI FTS (bps) Monthly]
)
```

```dax
Fraud Coverage =
VAR Available =
    CALCULATE ( COUNTROWS ( 'vw_dpa_rbi_fraud_monthly_status_v1' ), KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[coverage_status] = "AVAILABLE" ) )
VAR Slots = COUNTROWS ( 'vw_dpa_rbi_fraud_monthly_status_v1' )
VAR Quarantined =
    CALCULATE ( COUNTROWS ( 'vw_dpa_rbi_fraud_monthly_status_v1' ), KEEPFILTERS ( 'vw_dpa_rbi_fraud_monthly_status_v1'[coverage_status] = "QUARANTINED" ) )
RETURN
    IF (
        Slots > 0,
        FORMAT ( COALESCE ( Available, 0 ), "0" ) & "/" & FORMAT ( Slots, "0" ) & " available; "
            & FORMAT ( COALESCE ( Quarantined, 0 ), "0" ) & " quarantined"
    )
```

```dax
Fraud Card Coverage =
VAR Anchor = [Fraud Anchor Month]
RETURN
    IF (
        ISBLANK ( Anchor ),
        "No eligible observation month",
        FORMAT ( Anchor, "MMM yyyy" ) & " | " &
            CALCULATE ( [Fraud Coverage], KEEPFILTERS ( 'vw_dpa_dim_month_v1'[month_key] = Anchor ) )
    )
```
