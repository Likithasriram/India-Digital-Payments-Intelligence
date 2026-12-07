# Suggested Power BI measures

Mark `vw_dpa_dim_month_v1` as the date table using `month_key`. Keep all relationships single direction. These measures intentionally do not combine RBI and NPCI facts.

```DAX
NPCI Transaction Volume (Mn) =
SUM ( vw_dpa_npci_monthly_fact_v1[transaction_volume_mn] )

NPCI Transaction Value (Cr) =
SUM ( vw_dpa_npci_monthly_fact_v1[transaction_value_cr] )

NPCI Average Transaction Value (Rs) =
DIVIDE ( [NPCI Transaction Value (Cr)] * 10, [NPCI Transaction Volume (Mn)] )

NPCI Volume MoM % =
VAR PreviousMonth =
    CALCULATE ( [NPCI Transaction Volume (Mn)], DATEADD ( vw_dpa_dim_month_v1[month_key], -1, MONTH ) )
RETURN DIVIDE ( [NPCI Transaction Volume (Mn)] - PreviousMonth, PreviousMonth )

NPCI Volume YoY % =
VAR PreviousYear =
    CALCULATE ( [NPCI Transaction Volume (Mn)], DATEADD ( vw_dpa_dim_month_v1[month_key], -1, YEAR ) )
RETURN DIVIDE ( [NPCI Transaction Volume (Mn)] - PreviousYear, PreviousYear )

NPCI Volume CAGR % =
VAR FirstMonth = MIN ( vw_dpa_dim_month_v1[month_key] )
VAR LastMonth = MAX ( vw_dpa_dim_month_v1[month_key] )
VAR ElapsedMonths = DATEDIFF ( FirstMonth, LastMonth, MONTH )
VAR StartValue = CALCULATE ( [NPCI Transaction Volume (Mn)], REMOVEFILTERS ( vw_dpa_dim_month_v1 ), vw_dpa_dim_month_v1[month_key] = FirstMonth )
VAR EndValue = CALCULATE ( [NPCI Transaction Volume (Mn)], REMOVEFILTERS ( vw_dpa_dim_month_v1 ), vw_dpa_dim_month_v1[month_key] = LastMonth )
RETURN IF ( ElapsedMonths > 0 && StartValue > 0 && EndValue > 0, POWER ( DIVIDE ( EndValue, StartValue ), 12 / ElapsedMonths ) - 1 )

NPCI Volume Share % = MAX ( vw_dpa_npci_monthly_fact_v1[volume_share_pct] ) / 100
```

Format growth, CAGR, and share measures as percentages. Average transaction value is a ratio of aggregated value to aggregated volume; do not average row-level average-ticket values. The share measure is scoped by the source view to UPI+IMPS+NETC only.
