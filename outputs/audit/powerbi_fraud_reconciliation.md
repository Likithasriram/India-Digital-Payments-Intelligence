# Dashboard 08 fraud reconciliation

Observation and release cutoff 2026-03.

## Original RBI workbooks and MySQL

Original RBI workbook and local consensus reconstruction **PASS**.
Expected 3,588 source cells, 158 trusted observations and 14 conflicting metric-months covering 336 source candidates. February 2024 retains four blanks.
Fresh source-to-MySQL **PASS**.

| Comparison | Expected | Actual | Missing/different | Extra/different | Status |
| --- | ---: | ---: | ---: | ---: | --- |
| RBI lineage | 3588 | 3588 | 0 | 0 | PASS |
| Trusted RBI snapshot | 158 | 158 | 0 | 0 | PASS |
| Quarantined lineage | 336 | 336 | 0 | 0 | PASS |
| Unified monthly fact | 158 | 158 | 0 | 0 | PASS |
| Dashboard 08 monthly status | 172 | 172 | 0 | 0 | PASS |
| Dashboard 08 release history | 3588 | 3588 | 0 | 0 | PASS |

## Expected Power BI values

The cards use the latest eligible observation month in the selection. Monthly rows also give the expected trend values. FY subtotals for volume and value require 12 accepted months per metric. Frequency, FTS and matrix grand totals remain blank.
June 2022 is outside the approved page date range and represents an empty selection.

| Filter | Card anchor | Volume (lakh) | Value (crore) | Frequency (payments per fraud) | FTS (bps) | Card coverage |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| All financial years and months | 2026-03 | 2.59 | 337.21 | 103,466 | 0.097 | 4/4 available, 0 quarantined |
| March 2026 | 2026-03 | 2.59 | 337.21 | 103,466 | 0.097 | 4/4 available, 0 quarantined |
| February 2024 | 2024-02 | Blank | Blank | Blank | Blank | 0/4 available, 4 quarantined |
| June 2022 | Blank | Blank | Blank | Blank | Blank | No eligible observation month |
| November 2022 | 2022-11 | 2.06 | 257.04 | Blank | 0.143 | 3/4 available, 1 quarantined |
| FY 2024–25, all months | 2025-03 | 1.84 | 290.91 | 121,303 | 0.094 | 4/4 available, 0 quarantined |

### All financial years and months

| Matrix row | Volume (lakh) | Value (crore) | Frequency | FTS (bps) | Coverage |
| --- | ---: | ---: | ---: | ---: | --- |
| FY 2022-23 subtotal | Blank | Blank | Blank | Blank | 27/28 available, 1 quarantined |
| 2022-09 | 1.71 | 249.42 | 58,177 | 0.127 | 4/4 available, 0 quarantined |
| 2022-10 | 1.79 | 219.73 | 59,533 | 0.127 | 4/4 available, 0 quarantined |
| 2022-11 | 2.06 | 257.04 | Blank | 0.143 | 3/4 available, 1 quarantined |
| 2022-12 | 1.54 | 204.26 | 72,427 | 0.103 | 4/4 available, 0 quarantined |
| 2023-01 | 1.57 | 194.96 | 71,681 | 0.106 | 4/4 available, 0 quarantined |
| 2023-02 | 2.29 | 316.66 | 47,018 | 0.177 | 4/4 available, 0 quarantined |
| 2023-03 | 2.25 | 333.01 | 53,907 | 0.142 | 4/4 available, 0 quarantined |
| FY 2023-24 subtotal | Blank | Blank | Blank | Blank | 40/48 available, 8 quarantined |
| 2023-04 | 1.75 | 272.84 | Blank | 0.152 | 3/4 available, 1 quarantined |
| 2023-05 | 2.03 | 285.00 | 63,052 | 0.147 | 4/4 available, 0 quarantined |
| 2023-06 | 1.74 | 264.59 | 72,555 | 0.128 | 4/4 available, 0 quarantined |
| 2023-07 | 2.24 | 285.96 | 59,899 | 0.146 | 4/4 available, 0 quarantined |
| 2023-08 | 2.40 | 320.02 | 58,392 | 0.157 | 4/4 available, 0 quarantined |
| 2023-09 | 2.52 | 366.44 | Blank | 0.174 | 3/4 available, 1 quarantined |
| 2023-10 | 2.23 | 334.77 | 66,950 | 0.164 | 4/4 available, 0 quarantined |
| 2023-11 | 2.57 | 428.41 | 57,619 | 0.209 | 4/4 available, 0 quarantined |
| 2023-12 | 2.92 | 431.58 | 53,327 | 0.187 | 4/4 available, 0 quarantined |
| 2024-01 | 2.69 | 435.15 | Blank | Blank | 2/4 available, 2 quarantined |
| 2024-02 | Blank | Blank | Blank | Blank | 0/4 available, 4 quarantined |
| 2024-03 | 2.57 | 471.45 | 67,394 | 0.177 | 4/4 available, 0 quarantined |
| FY 2024-25 subtotal | 27.56 | 4,824.10 | Blank | Blank | 44/48 available, 4 quarantined |
| 2024-04 | 2.38 | 413.78 | 70,682 | 0.191 | 4/4 available, 0 quarantined |
| 2024-05 | 2.81 | 545.04 | Blank | 0.240 | 3/4 available, 1 quarantined |
| 2024-06 | 2.36 | 480.13 | 73,786 | 0.206 | 4/4 available, 0 quarantined |
| 2024-07 | 2.54 | 461.59 | 71,157 | Blank | 3/4 available, 1 quarantined |
| 2024-08 | 2.34 | 401.17 | 79,284 | 0.170 | 4/4 available, 0 quarantined |
| 2024-09 | 2.19 | 401.48 | 84,751 | 0.158 | 4/4 available, 0 quarantined |
| 2024-10 | 2.35 | 411.34 | Blank | 0.159 | 3/4 available, 1 quarantined |
| 2024-11 | 2.03 | 344.82 | 93,299 | 0.155 | 4/4 available, 0 quarantined |
| 2024-12 | 2.59 | 424.96 | Blank | 0.155 | 3/4 available, 1 quarantined |
| 2025-01 | 2.30 | 361.08 | 90,183 | 0.140 | 4/4 available, 0 quarantined |
| 2025-02 | 1.83 | 287.79 | 107,459 | 0.121 | 4/4 available, 0 quarantined |
| 2025-03 | 1.84 | 290.91 | 121,303 | 0.094 | 4/4 available, 0 quarantined |
| FY 2025-26 subtotal | 29.38 | 4,494.39 | Blank | Blank | 47/48 available, 1 quarantined |
| 2025-04 | 1.80 | 306.82 | 119,660 | 0.121 | 4/4 available, 0 quarantined |
| 2025-05 | 1.87 | 329.01 | 120,406 | 0.129 | 4/4 available, 0 quarantined |
| 2025-06 | 1.87 | 303.47 | 118,068 | 0.111 | 4/4 available, 0 quarantined |
| 2025-07 | 2.87 | 440.18 | 81,445 | 0.160 | 4/4 available, 0 quarantined |
| 2025-08 | 2.40 | 410.64 | Blank | 0.166 | 3/4 available, 1 quarantined |
| 2025-09 | 3.03 | 430.70 | 77,798 | 0.150 | 4/4 available, 0 quarantined |
| 2025-10 | 2.81 | 407.44 | 88,210 | 0.146 | 4/4 available, 0 quarantined |
| 2025-11 | 2.42 | 355.64 | 101,244 | 0.139 | 4/4 available, 0 quarantined |
| 2025-12 | 2.54 | 407.93 | 101,153 | 0.130 | 4/4 available, 0 quarantined |
| 2026-01 | 2.57 | 382.83 | 100,143 | 0.134 | 4/4 available, 0 quarantined |
| 2026-02 | 2.61 | 382.52 | 92,435 | 0.137 | 4/4 available, 0 quarantined |
| 2026-03 | 2.59 | 337.21 | 103,466 | 0.097 | 4/4 available, 0 quarantined |

### March 2026

| Matrix row | Volume (lakh) | Value (crore) | Frequency | FTS (bps) | Coverage |
| --- | ---: | ---: | ---: | ---: | --- |
| FY 2025-26 subtotal | Blank | Blank | Blank | Blank | 4/4 available, 0 quarantined |
| 2026-03 | 2.59 | 337.21 | 103,466 | 0.097 | 4/4 available, 0 quarantined |

### February 2024

| Matrix row | Volume (lakh) | Value (crore) | Frequency | FTS (bps) | Coverage |
| --- | ---: | ---: | ---: | ---: | --- |
| FY 2023-24 subtotal | Blank | Blank | Blank | Blank | 0/4 available, 4 quarantined |
| 2024-02 | Blank | Blank | Blank | Blank | 0/4 available, 4 quarantined |

### June 2022

| Matrix row | Volume (lakh) | Value (crore) | Frequency | FTS (bps) | Coverage |
| --- | ---: | ---: | ---: | ---: | --- |
| No eligible observation month | Blank | Blank | Blank | Blank | Blank |

### November 2022

| Matrix row | Volume (lakh) | Value (crore) | Frequency | FTS (bps) | Coverage |
| --- | ---: | ---: | ---: | ---: | --- |
| FY 2022-23 subtotal | Blank | Blank | Blank | Blank | 3/4 available, 1 quarantined |
| 2022-11 | 2.06 | 257.04 | Blank | 0.143 | 3/4 available, 1 quarantined |

### FY 2024–25, all months

| Matrix row | Volume (lakh) | Value (crore) | Frequency | FTS (bps) | Coverage |
| --- | ---: | ---: | ---: | ---: | --- |
| FY 2024-25 subtotal | 27.56 | 4,824.10 | Blank | Blank | 44/48 available, 4 quarantined |
| 2024-04 | 2.38 | 413.78 | 70,682 | 0.191 | 4/4 available, 0 quarantined |
| 2024-05 | 2.81 | 545.04 | Blank | 0.240 | 3/4 available, 1 quarantined |
| 2024-06 | 2.36 | 480.13 | 73,786 | 0.206 | 4/4 available, 0 quarantined |
| 2024-07 | 2.54 | 461.59 | 71,157 | Blank | 3/4 available, 1 quarantined |
| 2024-08 | 2.34 | 401.17 | 79,284 | 0.170 | 4/4 available, 0 quarantined |
| 2024-09 | 2.19 | 401.48 | 84,751 | 0.158 | 4/4 available, 0 quarantined |
| 2024-10 | 2.35 | 411.34 | Blank | 0.159 | 3/4 available, 1 quarantined |
| 2024-11 | 2.03 | 344.82 | 93,299 | 0.155 | 4/4 available, 0 quarantined |
| 2024-12 | 2.59 | 424.96 | Blank | 0.155 | 3/4 available, 1 quarantined |
| 2025-01 | 2.30 | 361.08 | 90,183 | 0.140 | 4/4 available, 0 quarantined |
| 2025-02 | 1.83 | 287.79 | 107,459 | 0.121 | 4/4 available, 0 quarantined |
| 2025-03 | 1.84 | 290.91 | 121,303 | 0.094 | 4/4 available, 0 quarantined |

## Observed Power BI verification

These are representative visual checks based on the supplied screenshot verification and user confirmations. The workbook and live MySQL reconciliation above covers all 172 monthly metric records. Other Power BI chart points, matrix cells, fiscal-year subtotals, and interactions remain **UNVERIFIED** unless explicitly listed below.

Expected transaction counts were calculated from the full-precision RBI-derived volume in lakh multiplied by 100,000. Fraud value, FTS, and frequency were compared at the displayed precision of two, three, and zero decimal places, respectively.

| Filter or action | Observed Power BI result | Calculated expectation | Evidence | Result |
| --- | --- | --- | --- | --- |
| Full selection | 259,380 transactions, ₹337.21 Cr, 0.097 bps, 103,466 payments per fraud | March 2026 card values match all four numbers | Screenshot verified | PASS |
| March 2026 | 259,380 transactions, ₹337.21 Cr, 0.097 bps, 103,466 payments per fraud | March 2026 card values match all four numbers | User confirmed | PASS |
| February 2024 | Four blank KPIs, all four metrics QUARANTINED, empty charts, insight shows N/A | 0/4 metrics available, four quarantined, and no values for cards, trends, or the insight | Screenshot verified | PASS |
| June 2022 | No reporting period, blank KPIs, empty charts and matrix | No eligible observation month and no values for cards, trends, or matrix | Screenshot verified | PASS |
| November 2022 | 205,952 transactions, ₹257.04 Cr, 0.143 bps, frequency blank and QUARANTINED | November 2022 card values match all three numbers, with frequency blank and quarantined | Screenshot verified | PASS |
| FY 2024–25, all months | Latest reporting month March 2025, 184,165 transactions, ₹290.91 Cr, 0.094 bps, 121,303 payments per fraud. All four metrics AVAILABLE at the March 2025 anchor. | March 2025 is the latest eligible month, all four numbers match, and 4/4 metrics are available at that anchor | Reported observation. March 2025 fraud value verified in the matrix and insight. | PASS |
| Reset button | Reset passed | Restores the full selection | User confirmed | PASS |
