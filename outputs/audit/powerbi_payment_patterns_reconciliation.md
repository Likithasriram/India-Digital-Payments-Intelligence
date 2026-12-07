# Power BI payment patterns reconciliation

Run time (IST) 2026-12-02T10:58:03+05:30.
Source NPCI cleaned CSVs and MySQL `india_digital_payments_db.vw_dpa_npci_monthly_fact_v1`.
Scope April 2021 to March 2026, UPI, IMPS, NETC and the combined channel total.
Known Power BI targets cover five unfiltered cards. Other calculations are source-to-MySQL checks.
FULL and FY MoM use the last selected month's rate. FULL YoY uses FY 2025–26 versus FY 2024–25. FY YoY uses the preceding FY, and month YoY uses the same month one year earlier.
CAGR uses the first and last complete FY totals and elapsed fiscal years. It is blank with fewer than two complete years.
Peak volume uses the maximum selected monthly total and lists all tied months. Daily averages divide summed transactions by actual selected calendar days, including leap days.
Rolling averages use the selected month and two preceding calendar months, including history outside the selection. Seasonality uses the arithmetic mean of volume by calendar month. Heatmaps use monthly MoM and YoY growth cells.
Incomplete historical windows and growth with a zero baseline remain blank. Decimal comparisons use half-up rounding to two places. Differences are actual minus expected.

## Observed Power BI targets

| Card | Power BI | Extract | Difference | Extract status | MySQL | Difference | MySQL status |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- |
| MoM (%) | 10.86 | 10.86 | 0.00 | PASS | 10.86 | 0.00 | PASS |
| Financial-year CAGR (%) | 47.47 | 47.47 | 0.00 | PASS | 47.47 | 0.00 | PASS |
| YoY (%) | 28.26 | 28.26 | 0.00 | PASS | 28.26 | 0.00 | PASS |
| Peak month | 2026-03 | 2026-03 | — | PASS | 2026-03 | — | PASS |
| Average daily transactions (crore) | 40.17 | 40.17 | 0.00 | PASS | 40.17 | 0.00 | PASS |

## Source-to-MySQL checks

| Channel | Filter | Metric | Extract | MySQL | Difference | Status |
| --- | --- | --- | ---: | ---: | ---: | --- |
| ALL | FULL | MoM (%) | 10.86 | 10.86 | 0.00 | PASS |
| ALL | FULL | Financial-year CAGR (%) | 47.47 | 47.47 | 0.00 | PASS |
| ALL | FULL | YoY (%) | 28.26 | 28.26 | 0.00 | PASS |
| ALL | FULL | Peak month | 2026-03 | 2026-03 | — | PASS |
| ALL | FULL | Peak volume (crore) | 2337.06 | 2337.06 | 0.00 | PASS |
| ALL | FULL | Average daily transactions (crore) | 40.17 | 40.17 | 0.00 | PASS |
| ALL | FULL | Calendar days | 1826 | 1826 | 0 | PASS |
| ALL | FULL | Seasonality 01 mean volume (crore) | 1348.30 | 1348.30 | 0.00 | PASS |
| ALL | FULL | Seasonality 02 mean volume (crore) | 1287.99 | 1287.99 | 0.00 | PASS |
| ALL | FULL | Seasonality 03 mean volume (crore) | 1450.58 | 1450.58 | 0.00 | PASS |
| ALL | FULL | Seasonality 04 mean volume (crore) | 1040.40 | 1040.40 | 0.00 | PASS |
| ALL | FULL | Seasonality 05 mean volume (crore) | 1087.96 | 1087.96 | 0.00 | PASS |
| ALL | FULL | Seasonality 06 mean volume (crore) | 1079.01 | 1079.01 | 0.00 | PASS |
| ALL | FULL | Seasonality 07 mean volume (crore) | 1142.46 | 1142.46 | 0.00 | PASS |
| ALL | FULL | Seasonality 08 mean volume (crore) | 1188.80 | 1188.80 | 0.00 | PASS |
| ALL | FULL | Seasonality 09 mean volume (crore) | 1184.27 | 1184.27 | 0.00 | PASS |
| ALL | FULL | Seasonality 10 mean volume (crore) | 1280.36 | 1280.36 | 0.00 | PASS |
| ALL | FULL | Seasonality 11 mean volume (crore) | 1247.08 | 1247.08 | 0.00 | PASS |
| ALL | FULL | Seasonality 12 mean volume (crore) | 1333.86 | 1333.86 | 0.00 | PASS |
| ALL | FY2021-22 | MoM (%) | 18.80 | 18.80 | 0.00 | PASS |
| ALL | FY2021-22 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | FY2021-22 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | FY2021-22 | Peak month | 2022-03 | 2022-03 | — | PASS |
| ALL | FY2021-22 | Peak volume (crore) | 616.81 | 616.81 | 0.00 | PASS |
| ALL | FY2021-22 | Average daily transactions (crore) | 14.54 | 14.54 | 0.00 | PASS |
| ALL | FY2021-22 | Calendar days | 365 | 365 | 0 | PASS |
| ALL | FY2021-22 | Seasonality 01 mean volume (crore) | 528.83 | 528.83 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 02 mean volume (crore) | 519.21 | 519.21 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 03 mean volume (crore) | 616.81 | 616.81 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 04 mean volume (crore) | 312.83 | 312.83 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 05 mean volume (crore) | 293.59 | 293.59 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 06 mean volume (crore) | 326.91 | 326.91 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 07 mean volume (crore) | 378.99 | 378.99 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 08 mean volume (crore) | 413.65 | 413.65 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 09 mean volume (crore) | 423.28 | 423.28 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 10 mean volume (crore) | 486.36 | 486.36 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 11 mean volume (crore) | 481.27 | 481.27 | 0.00 | PASS |
| ALL | FY2021-22 | Seasonality 12 mean volume (crore) | 525.14 | 525.14 | 0.00 | PASS |
| ALL | FY2022-23 | MoM (%) | 14.72 | 14.72 | 0.00 | PASS |
| ALL | FY2022-23 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | FY2022-23 | YoY (%) | 74.87 | 74.87 | 0.00 | PASS |
| ALL | FY2022-23 | Peak month | 2023-03 | 2023-03 | — | PASS |
| ALL | FY2022-23 | Peak volume (crore) | 948.87 | 948.87 | 0.00 | PASS |
| ALL | FY2022-23 | Average daily transactions (crore) | 25.43 | 25.43 | 0.00 | PASS |
| ALL | FY2022-23 | Calendar days | 365 | 365 | 0 | PASS |
| ALL | FY2022-23 | Seasonality 01 mean volume (crore) | 881.22 | 881.22 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 02 mean volume (crore) | 827.10 | 827.10 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 03 mean volume (crore) | 948.87 | 948.87 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 04 mean volume (crore) | 632.01 | 632.01 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 05 mean volume (crore) | 672.54 | 672.54 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 06 mean volume (crore) | 659.64 | 659.64 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 07 mean volume (crore) | 701.44 | 701.44 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 08 mean volume (crore) | 731.85 | 731.85 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 09 mean volume (crore) | 750.26 | 750.26 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 10 mean volume (crore) | 807.09 | 807.09 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 11 mean volume (crore) | 805.86 | 805.86 | 0.00 | PASS |
| ALL | FY2022-23 | Seasonality 12 mean volume (crore) | 862.33 | 862.33 | 0.00 | PASS |
| ALL | FY2023-24 | MoM (%) | 10.79 | 10.79 | 0.00 | PASS |
| ALL | FY2023-24 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | FY2023-24 | YoY (%) | 51.91 | 51.91 | 0.00 | PASS |
| ALL | FY2023-24 | Peak month | 2024-03 | 2024-03 | — | PASS |
| ALL | FY2023-24 | Peak volume (crore) | 1435.94 | 1435.94 | 0.00 | PASS |
| ALL | FY2023-24 | Average daily transactions (crore) | 38.52 | 38.52 | 0.00 | PASS |
| ALL | FY2023-24 | Calendar days | 366 | 366 | 0 | PASS |
| ALL | FY2023-24 | Seasonality 01 mean volume (crore) | 1304.32 | 1304.32 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 02 mean volume (crore) | 1296.07 | 1296.07 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 03 mean volume (crore) | 1435.94 | 1435.94 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 04 mean volume (crore) | 966.41 | 966.41 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 05 mean volume (crore) | 1025.04 | 1025.04 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 06 mean volume (crore) | 1011.93 | 1011.93 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 07 mean volume (crore) | 1074.94 | 1074.94 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 08 mean volume (crore) | 1138.32 | 1138.32 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 09 mean volume (crore) | 1132.75 | 1132.75 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 10 mean volume (crore) | 1222.14 | 1222.14 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 11 mean volume (crore) | 1202.85 | 1202.85 | 0.00 | PASS |
| ALL | FY2023-24 | Seasonality 12 mean volume (crore) | 1286.70 | 1286.70 | 0.00 | PASS |
| ALL | FY2024-25 | MoM (%) | 13.30 | 13.30 | 0.00 | PASS |
| ALL | FY2024-25 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | FY2024-25 | YoY (%) | 38.82 | 38.82 | 0.00 | PASS |
| ALL | FY2024-25 | Peak month | 2025-03 | 2025-03 | — | PASS |
| ALL | FY2024-25 | Peak volume (crore) | 1914.23 | 1914.23 | 0.00 | PASS |
| ALL | FY2024-25 | Average daily transactions (crore) | 53.62 | 53.62 | 0.00 | PASS |
| ALL | FY2024-25 | Calendar days | 365 | 365 | 0 | PASS |
| ALL | FY2024-25 | Seasonality 01 mean volume (crore) | 1782.05 | 1782.05 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 02 mean volume (crore) | 1689.49 | 1689.49 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 03 mean volume (crore) | 1914.23 | 1914.23 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 04 mean volume (crore) | 1418.25 | 1418.25 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 05 mean volume (crore) | 1494.09 | 1494.09 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 06 mean volume (crore) | 1473.63 | 1473.63 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 07 mean volume (crore) | 1524.86 | 1524.86 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 08 mean volume (crore) | 1574.54 | 1574.54 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 09 mean volume (crore) | 1579.01 | 1579.01 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 10 mean volume (crore) | 1739.68 | 1739.68 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 11 mean volume (crore) | 1624.88 | 1624.88 | 0.00 | PASS |
| ALL | FY2024-25 | Seasonality 12 mean volume (crore) | 1755.32 | 1755.32 | 0.00 | PASS |
| ALL | FY2025-26 | MoM (%) | 10.86 | 10.86 | 0.00 | PASS |
| ALL | FY2025-26 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | FY2025-26 | YoY (%) | 28.26 | 28.26 | 0.00 | PASS |
| ALL | FY2025-26 | Peak month | 2026-03 | 2026-03 | — | PASS |
| ALL | FY2025-26 | Peak volume (crore) | 2337.06 | 2337.06 | 0.00 | PASS |
| ALL | FY2025-26 | Average daily transactions (crore) | 68.77 | 68.77 | 0.00 | PASS |
| ALL | FY2025-26 | Calendar days | 365 | 365 | 0 | PASS |
| ALL | FY2025-26 | Seasonality 01 mean volume (crore) | 2245.09 | 2245.09 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 02 mean volume (crore) | 2108.07 | 2108.07 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 03 mean volume (crore) | 2337.06 | 2337.06 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 04 mean volume (crore) | 1872.53 | 1872.53 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 05 mean volume (crore) | 1954.56 | 1954.56 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 06 mean volume (crore) | 1922.94 | 1922.94 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 07 mean volume (crore) | 2032.07 | 2032.07 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 08 mean volume (crore) | 2085.62 | 2085.62 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 09 mean volume (crore) | 2036.06 | 2036.06 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 10 mean volume (crore) | 2146.55 | 2146.55 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 11 mean volume (crore) | 2120.53 | 2120.53 | 0.00 | PASS |
| ALL | FY2025-26 | Seasonality 12 mean volume (crore) | 2239.83 | 2239.83 | 0.00 | PASS |
| ALL | 2021-04 | MoM (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-04 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-04 | Peak month | 2021-04 | 2021-04 | — | PASS |
| ALL | 2021-04 | Peak volume (crore) | 312.83 | 312.83 | 0.00 | PASS |
| ALL | 2021-04 | Average daily transactions (crore) | 10.43 | 10.43 | 0.00 | PASS |
| ALL | 2021-04 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2021-04 | Rolling three-month average (crore) | BLANK | BLANK | — | PASS |
| ALL | 2021-04 | Heatmap MoM (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-04 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-05 | MoM (%) | -6.15 | -6.15 | 0.00 | PASS |
| ALL | 2021-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-05 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-05 | Peak month | 2021-05 | 2021-05 | — | PASS |
| ALL | 2021-05 | Peak volume (crore) | 293.59 | 293.59 | 0.00 | PASS |
| ALL | 2021-05 | Average daily transactions (crore) | 9.47 | 9.47 | 0.00 | PASS |
| ALL | 2021-05 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2021-05 | Rolling three-month average (crore) | BLANK | BLANK | — | PASS |
| ALL | 2021-05 | Heatmap MoM (%) | -6.15 | -6.15 | 0.00 | PASS |
| ALL | 2021-05 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-06 | MoM (%) | 11.35 | 11.35 | 0.00 | PASS |
| ALL | 2021-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-06 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-06 | Peak month | 2021-06 | 2021-06 | — | PASS |
| ALL | 2021-06 | Peak volume (crore) | 326.91 | 326.91 | 0.00 | PASS |
| ALL | 2021-06 | Average daily transactions (crore) | 10.90 | 10.90 | 0.00 | PASS |
| ALL | 2021-06 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2021-06 | Rolling three-month average (crore) | 311.11 | 311.11 | 0.00 | PASS |
| ALL | 2021-06 | Heatmap MoM (%) | 11.35 | 11.35 | 0.00 | PASS |
| ALL | 2021-06 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-07 | MoM (%) | 15.93 | 15.93 | 0.00 | PASS |
| ALL | 2021-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-07 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-07 | Peak month | 2021-07 | 2021-07 | — | PASS |
| ALL | 2021-07 | Peak volume (crore) | 378.99 | 378.99 | 0.00 | PASS |
| ALL | 2021-07 | Average daily transactions (crore) | 12.23 | 12.23 | 0.00 | PASS |
| ALL | 2021-07 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2021-07 | Rolling three-month average (crore) | 333.16 | 333.16 | 0.00 | PASS |
| ALL | 2021-07 | Heatmap MoM (%) | 15.93 | 15.93 | 0.00 | PASS |
| ALL | 2021-07 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-08 | MoM (%) | 9.14 | 9.14 | 0.00 | PASS |
| ALL | 2021-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-08 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-08 | Peak month | 2021-08 | 2021-08 | — | PASS |
| ALL | 2021-08 | Peak volume (crore) | 413.65 | 413.65 | 0.00 | PASS |
| ALL | 2021-08 | Average daily transactions (crore) | 13.34 | 13.34 | 0.00 | PASS |
| ALL | 2021-08 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2021-08 | Rolling three-month average (crore) | 373.18 | 373.18 | 0.00 | PASS |
| ALL | 2021-08 | Heatmap MoM (%) | 9.14 | 9.14 | 0.00 | PASS |
| ALL | 2021-08 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-09 | MoM (%) | 2.33 | 2.33 | 0.00 | PASS |
| ALL | 2021-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-09 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-09 | Peak month | 2021-09 | 2021-09 | — | PASS |
| ALL | 2021-09 | Peak volume (crore) | 423.28 | 423.28 | 0.00 | PASS |
| ALL | 2021-09 | Average daily transactions (crore) | 14.11 | 14.11 | 0.00 | PASS |
| ALL | 2021-09 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2021-09 | Rolling three-month average (crore) | 405.31 | 405.31 | 0.00 | PASS |
| ALL | 2021-09 | Heatmap MoM (%) | 2.33 | 2.33 | 0.00 | PASS |
| ALL | 2021-09 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-10 | MoM (%) | 14.90 | 14.90 | 0.00 | PASS |
| ALL | 2021-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-10 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-10 | Peak month | 2021-10 | 2021-10 | — | PASS |
| ALL | 2021-10 | Peak volume (crore) | 486.36 | 486.36 | 0.00 | PASS |
| ALL | 2021-10 | Average daily transactions (crore) | 15.69 | 15.69 | 0.00 | PASS |
| ALL | 2021-10 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2021-10 | Rolling three-month average (crore) | 441.09 | 441.09 | 0.00 | PASS |
| ALL | 2021-10 | Heatmap MoM (%) | 14.90 | 14.90 | 0.00 | PASS |
| ALL | 2021-10 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-11 | MoM (%) | -1.05 | -1.05 | 0.00 | PASS |
| ALL | 2021-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-11 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-11 | Peak month | 2021-11 | 2021-11 | — | PASS |
| ALL | 2021-11 | Peak volume (crore) | 481.27 | 481.27 | 0.00 | PASS |
| ALL | 2021-11 | Average daily transactions (crore) | 16.04 | 16.04 | 0.00 | PASS |
| ALL | 2021-11 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2021-11 | Rolling three-month average (crore) | 463.63 | 463.63 | 0.00 | PASS |
| ALL | 2021-11 | Heatmap MoM (%) | -1.05 | -1.05 | 0.00 | PASS |
| ALL | 2021-11 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-12 | MoM (%) | 9.12 | 9.12 | 0.00 | PASS |
| ALL | 2021-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-12 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2021-12 | Peak month | 2021-12 | 2021-12 | — | PASS |
| ALL | 2021-12 | Peak volume (crore) | 525.14 | 525.14 | 0.00 | PASS |
| ALL | 2021-12 | Average daily transactions (crore) | 16.94 | 16.94 | 0.00 | PASS |
| ALL | 2021-12 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2021-12 | Rolling three-month average (crore) | 497.59 | 497.59 | 0.00 | PASS |
| ALL | 2021-12 | Heatmap MoM (%) | 9.12 | 9.12 | 0.00 | PASS |
| ALL | 2021-12 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-01 | MoM (%) | 0.70 | 0.70 | 0.00 | PASS |
| ALL | 2022-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-01 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-01 | Peak month | 2022-01 | 2022-01 | — | PASS |
| ALL | 2022-01 | Peak volume (crore) | 528.83 | 528.83 | 0.00 | PASS |
| ALL | 2022-01 | Average daily transactions (crore) | 17.06 | 17.06 | 0.00 | PASS |
| ALL | 2022-01 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2022-01 | Rolling three-month average (crore) | 511.74 | 511.74 | 0.00 | PASS |
| ALL | 2022-01 | Heatmap MoM (%) | 0.70 | 0.70 | 0.00 | PASS |
| ALL | 2022-01 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-02 | MoM (%) | -1.82 | -1.82 | 0.00 | PASS |
| ALL | 2022-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-02 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-02 | Peak month | 2022-02 | 2022-02 | — | PASS |
| ALL | 2022-02 | Peak volume (crore) | 519.21 | 519.21 | 0.00 | PASS |
| ALL | 2022-02 | Average daily transactions (crore) | 18.54 | 18.54 | 0.00 | PASS |
| ALL | 2022-02 | Calendar days | 28 | 28 | 0 | PASS |
| ALL | 2022-02 | Rolling three-month average (crore) | 524.39 | 524.39 | 0.00 | PASS |
| ALL | 2022-02 | Heatmap MoM (%) | -1.82 | -1.82 | 0.00 | PASS |
| ALL | 2022-02 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-03 | MoM (%) | 18.80 | 18.80 | 0.00 | PASS |
| ALL | 2022-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-03 | YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-03 | Peak month | 2022-03 | 2022-03 | — | PASS |
| ALL | 2022-03 | Peak volume (crore) | 616.81 | 616.81 | 0.00 | PASS |
| ALL | 2022-03 | Average daily transactions (crore) | 19.90 | 19.90 | 0.00 | PASS |
| ALL | 2022-03 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2022-03 | Rolling three-month average (crore) | 554.95 | 554.95 | 0.00 | PASS |
| ALL | 2022-03 | Heatmap MoM (%) | 18.80 | 18.80 | 0.00 | PASS |
| ALL | 2022-03 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-04 | MoM (%) | 2.46 | 2.46 | 0.00 | PASS |
| ALL | 2022-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-04 | YoY (%) | 102.03 | 102.03 | 0.00 | PASS |
| ALL | 2022-04 | Peak month | 2022-04 | 2022-04 | — | PASS |
| ALL | 2022-04 | Peak volume (crore) | 632.01 | 632.01 | 0.00 | PASS |
| ALL | 2022-04 | Average daily transactions (crore) | 21.07 | 21.07 | 0.00 | PASS |
| ALL | 2022-04 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2022-04 | Rolling three-month average (crore) | 589.34 | 589.34 | 0.00 | PASS |
| ALL | 2022-04 | Heatmap MoM (%) | 2.46 | 2.46 | 0.00 | PASS |
| ALL | 2022-04 | Heatmap YoY (%) | 102.03 | 102.03 | 0.00 | PASS |
| ALL | 2022-05 | MoM (%) | 6.41 | 6.41 | 0.00 | PASS |
| ALL | 2022-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-05 | YoY (%) | 129.08 | 129.08 | 0.00 | PASS |
| ALL | 2022-05 | Peak month | 2022-05 | 2022-05 | — | PASS |
| ALL | 2022-05 | Peak volume (crore) | 672.54 | 672.54 | 0.00 | PASS |
| ALL | 2022-05 | Average daily transactions (crore) | 21.69 | 21.69 | 0.00 | PASS |
| ALL | 2022-05 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2022-05 | Rolling three-month average (crore) | 640.45 | 640.45 | 0.00 | PASS |
| ALL | 2022-05 | Heatmap MoM (%) | 6.41 | 6.41 | 0.00 | PASS |
| ALL | 2022-05 | Heatmap YoY (%) | 129.08 | 129.08 | 0.00 | PASS |
| ALL | 2022-06 | MoM (%) | -1.92 | -1.92 | 0.00 | PASS |
| ALL | 2022-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-06 | YoY (%) | 101.78 | 101.78 | 0.00 | PASS |
| ALL | 2022-06 | Peak month | 2022-06 | 2022-06 | — | PASS |
| ALL | 2022-06 | Peak volume (crore) | 659.64 | 659.64 | 0.00 | PASS |
| ALL | 2022-06 | Average daily transactions (crore) | 21.99 | 21.99 | 0.00 | PASS |
| ALL | 2022-06 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2022-06 | Rolling three-month average (crore) | 654.73 | 654.73 | 0.00 | PASS |
| ALL | 2022-06 | Heatmap MoM (%) | -1.92 | -1.92 | 0.00 | PASS |
| ALL | 2022-06 | Heatmap YoY (%) | 101.78 | 101.78 | 0.00 | PASS |
| ALL | 2022-07 | MoM (%) | 6.34 | 6.34 | 0.00 | PASS |
| ALL | 2022-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-07 | YoY (%) | 85.08 | 85.08 | 0.00 | PASS |
| ALL | 2022-07 | Peak month | 2022-07 | 2022-07 | — | PASS |
| ALL | 2022-07 | Peak volume (crore) | 701.44 | 701.44 | 0.00 | PASS |
| ALL | 2022-07 | Average daily transactions (crore) | 22.63 | 22.63 | 0.00 | PASS |
| ALL | 2022-07 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2022-07 | Rolling three-month average (crore) | 677.87 | 677.87 | 0.00 | PASS |
| ALL | 2022-07 | Heatmap MoM (%) | 6.34 | 6.34 | 0.00 | PASS |
| ALL | 2022-07 | Heatmap YoY (%) | 85.08 | 85.08 | 0.00 | PASS |
| ALL | 2022-08 | MoM (%) | 4.34 | 4.34 | 0.00 | PASS |
| ALL | 2022-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-08 | YoY (%) | 76.93 | 76.93 | 0.00 | PASS |
| ALL | 2022-08 | Peak month | 2022-08 | 2022-08 | — | PASS |
| ALL | 2022-08 | Peak volume (crore) | 731.85 | 731.85 | 0.00 | PASS |
| ALL | 2022-08 | Average daily transactions (crore) | 23.61 | 23.61 | 0.00 | PASS |
| ALL | 2022-08 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2022-08 | Rolling three-month average (crore) | 697.64 | 697.64 | 0.00 | PASS |
| ALL | 2022-08 | Heatmap MoM (%) | 4.34 | 4.34 | 0.00 | PASS |
| ALL | 2022-08 | Heatmap YoY (%) | 76.93 | 76.93 | 0.00 | PASS |
| ALL | 2022-09 | MoM (%) | 2.52 | 2.52 | 0.00 | PASS |
| ALL | 2022-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-09 | YoY (%) | 77.25 | 77.25 | 0.00 | PASS |
| ALL | 2022-09 | Peak month | 2022-09 | 2022-09 | — | PASS |
| ALL | 2022-09 | Peak volume (crore) | 750.26 | 750.26 | 0.00 | PASS |
| ALL | 2022-09 | Average daily transactions (crore) | 25.01 | 25.01 | 0.00 | PASS |
| ALL | 2022-09 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2022-09 | Rolling three-month average (crore) | 727.85 | 727.85 | 0.00 | PASS |
| ALL | 2022-09 | Heatmap MoM (%) | 2.52 | 2.52 | 0.00 | PASS |
| ALL | 2022-09 | Heatmap YoY (%) | 77.25 | 77.25 | 0.00 | PASS |
| ALL | 2022-10 | MoM (%) | 7.57 | 7.57 | 0.00 | PASS |
| ALL | 2022-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-10 | YoY (%) | 65.95 | 65.95 | 0.00 | PASS |
| ALL | 2022-10 | Peak month | 2022-10 | 2022-10 | — | PASS |
| ALL | 2022-10 | Peak volume (crore) | 807.09 | 807.09 | 0.00 | PASS |
| ALL | 2022-10 | Average daily transactions (crore) | 26.04 | 26.04 | 0.00 | PASS |
| ALL | 2022-10 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2022-10 | Rolling three-month average (crore) | 763.07 | 763.07 | 0.00 | PASS |
| ALL | 2022-10 | Heatmap MoM (%) | 7.57 | 7.57 | 0.00 | PASS |
| ALL | 2022-10 | Heatmap YoY (%) | 65.95 | 65.95 | 0.00 | PASS |
| ALL | 2022-11 | MoM (%) | -0.15 | -0.15 | 0.00 | PASS |
| ALL | 2022-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-11 | YoY (%) | 67.45 | 67.45 | 0.00 | PASS |
| ALL | 2022-11 | Peak month | 2022-11 | 2022-11 | — | PASS |
| ALL | 2022-11 | Peak volume (crore) | 805.86 | 805.86 | 0.00 | PASS |
| ALL | 2022-11 | Average daily transactions (crore) | 26.86 | 26.86 | 0.00 | PASS |
| ALL | 2022-11 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2022-11 | Rolling three-month average (crore) | 787.74 | 787.74 | 0.00 | PASS |
| ALL | 2022-11 | Heatmap MoM (%) | -0.15 | -0.15 | 0.00 | PASS |
| ALL | 2022-11 | Heatmap YoY (%) | 67.45 | 67.45 | 0.00 | PASS |
| ALL | 2022-12 | MoM (%) | 7.01 | 7.01 | 0.00 | PASS |
| ALL | 2022-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2022-12 | YoY (%) | 64.21 | 64.21 | 0.00 | PASS |
| ALL | 2022-12 | Peak month | 2022-12 | 2022-12 | — | PASS |
| ALL | 2022-12 | Peak volume (crore) | 862.33 | 862.33 | 0.00 | PASS |
| ALL | 2022-12 | Average daily transactions (crore) | 27.82 | 27.82 | 0.00 | PASS |
| ALL | 2022-12 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2022-12 | Rolling three-month average (crore) | 825.09 | 825.09 | 0.00 | PASS |
| ALL | 2022-12 | Heatmap MoM (%) | 7.01 | 7.01 | 0.00 | PASS |
| ALL | 2022-12 | Heatmap YoY (%) | 64.21 | 64.21 | 0.00 | PASS |
| ALL | 2023-01 | MoM (%) | 2.19 | 2.19 | 0.00 | PASS |
| ALL | 2023-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-01 | YoY (%) | 66.64 | 66.64 | 0.00 | PASS |
| ALL | 2023-01 | Peak month | 2023-01 | 2023-01 | — | PASS |
| ALL | 2023-01 | Peak volume (crore) | 881.22 | 881.22 | 0.00 | PASS |
| ALL | 2023-01 | Average daily transactions (crore) | 28.43 | 28.43 | 0.00 | PASS |
| ALL | 2023-01 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2023-01 | Rolling three-month average (crore) | 849.80 | 849.80 | 0.00 | PASS |
| ALL | 2023-01 | Heatmap MoM (%) | 2.19 | 2.19 | 0.00 | PASS |
| ALL | 2023-01 | Heatmap YoY (%) | 66.64 | 66.64 | 0.00 | PASS |
| ALL | 2023-02 | MoM (%) | -6.14 | -6.14 | 0.00 | PASS |
| ALL | 2023-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-02 | YoY (%) | 59.30 | 59.30 | 0.00 | PASS |
| ALL | 2023-02 | Peak month | 2023-02 | 2023-02 | — | PASS |
| ALL | 2023-02 | Peak volume (crore) | 827.10 | 827.10 | 0.00 | PASS |
| ALL | 2023-02 | Average daily transactions (crore) | 29.54 | 29.54 | 0.00 | PASS |
| ALL | 2023-02 | Calendar days | 28 | 28 | 0 | PASS |
| ALL | 2023-02 | Rolling three-month average (crore) | 856.88 | 856.88 | 0.00 | PASS |
| ALL | 2023-02 | Heatmap MoM (%) | -6.14 | -6.14 | 0.00 | PASS |
| ALL | 2023-02 | Heatmap YoY (%) | 59.30 | 59.30 | 0.00 | PASS |
| ALL | 2023-03 | MoM (%) | 14.72 | 14.72 | 0.00 | PASS |
| ALL | 2023-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-03 | YoY (%) | 53.84 | 53.84 | 0.00 | PASS |
| ALL | 2023-03 | Peak month | 2023-03 | 2023-03 | — | PASS |
| ALL | 2023-03 | Peak volume (crore) | 948.87 | 948.87 | 0.00 | PASS |
| ALL | 2023-03 | Average daily transactions (crore) | 30.61 | 30.61 | 0.00 | PASS |
| ALL | 2023-03 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2023-03 | Rolling three-month average (crore) | 885.73 | 885.73 | 0.00 | PASS |
| ALL | 2023-03 | Heatmap MoM (%) | 14.72 | 14.72 | 0.00 | PASS |
| ALL | 2023-03 | Heatmap YoY (%) | 53.84 | 53.84 | 0.00 | PASS |
| ALL | 2023-04 | MoM (%) | 1.85 | 1.85 | 0.00 | PASS |
| ALL | 2023-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-04 | YoY (%) | 52.91 | 52.91 | 0.00 | PASS |
| ALL | 2023-04 | Peak month | 2023-04 | 2023-04 | — | PASS |
| ALL | 2023-04 | Peak volume (crore) | 966.41 | 966.41 | 0.00 | PASS |
| ALL | 2023-04 | Average daily transactions (crore) | 32.21 | 32.21 | 0.00 | PASS |
| ALL | 2023-04 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2023-04 | Rolling three-month average (crore) | 914.12 | 914.12 | 0.00 | PASS |
| ALL | 2023-04 | Heatmap MoM (%) | 1.85 | 1.85 | 0.00 | PASS |
| ALL | 2023-04 | Heatmap YoY (%) | 52.91 | 52.91 | 0.00 | PASS |
| ALL | 2023-05 | MoM (%) | 6.07 | 6.07 | 0.00 | PASS |
| ALL | 2023-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-05 | YoY (%) | 52.41 | 52.41 | 0.00 | PASS |
| ALL | 2023-05 | Peak month | 2023-05 | 2023-05 | — | PASS |
| ALL | 2023-05 | Peak volume (crore) | 1025.04 | 1025.04 | 0.00 | PASS |
| ALL | 2023-05 | Average daily transactions (crore) | 33.07 | 33.07 | 0.00 | PASS |
| ALL | 2023-05 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2023-05 | Rolling three-month average (crore) | 980.10 | 980.10 | 0.00 | PASS |
| ALL | 2023-05 | Heatmap MoM (%) | 6.07 | 6.07 | 0.00 | PASS |
| ALL | 2023-05 | Heatmap YoY (%) | 52.41 | 52.41 | 0.00 | PASS |
| ALL | 2023-06 | MoM (%) | -1.28 | -1.28 | 0.00 | PASS |
| ALL | 2023-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-06 | YoY (%) | 53.41 | 53.41 | 0.00 | PASS |
| ALL | 2023-06 | Peak month | 2023-06 | 2023-06 | — | PASS |
| ALL | 2023-06 | Peak volume (crore) | 1011.93 | 1011.93 | 0.00 | PASS |
| ALL | 2023-06 | Average daily transactions (crore) | 33.73 | 33.73 | 0.00 | PASS |
| ALL | 2023-06 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2023-06 | Rolling three-month average (crore) | 1001.13 | 1001.13 | 0.00 | PASS |
| ALL | 2023-06 | Heatmap MoM (%) | -1.28 | -1.28 | 0.00 | PASS |
| ALL | 2023-06 | Heatmap YoY (%) | 53.41 | 53.41 | 0.00 | PASS |
| ALL | 2023-07 | MoM (%) | 6.23 | 6.23 | 0.00 | PASS |
| ALL | 2023-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-07 | YoY (%) | 53.25 | 53.25 | 0.00 | PASS |
| ALL | 2023-07 | Peak month | 2023-07 | 2023-07 | — | PASS |
| ALL | 2023-07 | Peak volume (crore) | 1074.94 | 1074.94 | 0.00 | PASS |
| ALL | 2023-07 | Average daily transactions (crore) | 34.68 | 34.68 | 0.00 | PASS |
| ALL | 2023-07 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2023-07 | Rolling three-month average (crore) | 1037.30 | 1037.30 | 0.00 | PASS |
| ALL | 2023-07 | Heatmap MoM (%) | 6.23 | 6.23 | 0.00 | PASS |
| ALL | 2023-07 | Heatmap YoY (%) | 53.25 | 53.25 | 0.00 | PASS |
| ALL | 2023-08 | MoM (%) | 5.90 | 5.90 | 0.00 | PASS |
| ALL | 2023-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-08 | YoY (%) | 55.54 | 55.54 | 0.00 | PASS |
| ALL | 2023-08 | Peak month | 2023-08 | 2023-08 | — | PASS |
| ALL | 2023-08 | Peak volume (crore) | 1138.32 | 1138.32 | 0.00 | PASS |
| ALL | 2023-08 | Average daily transactions (crore) | 36.72 | 36.72 | 0.00 | PASS |
| ALL | 2023-08 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2023-08 | Rolling three-month average (crore) | 1075.06 | 1075.06 | 0.00 | PASS |
| ALL | 2023-08 | Heatmap MoM (%) | 5.90 | 5.90 | 0.00 | PASS |
| ALL | 2023-08 | Heatmap YoY (%) | 55.54 | 55.54 | 0.00 | PASS |
| ALL | 2023-09 | MoM (%) | -0.49 | -0.49 | 0.00 | PASS |
| ALL | 2023-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-09 | YoY (%) | 50.98 | 50.98 | 0.00 | PASS |
| ALL | 2023-09 | Peak month | 2023-09 | 2023-09 | — | PASS |
| ALL | 2023-09 | Peak volume (crore) | 1132.75 | 1132.75 | 0.00 | PASS |
| ALL | 2023-09 | Average daily transactions (crore) | 37.76 | 37.76 | 0.00 | PASS |
| ALL | 2023-09 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2023-09 | Rolling three-month average (crore) | 1115.34 | 1115.34 | 0.00 | PASS |
| ALL | 2023-09 | Heatmap MoM (%) | -0.49 | -0.49 | 0.00 | PASS |
| ALL | 2023-09 | Heatmap YoY (%) | 50.98 | 50.98 | 0.00 | PASS |
| ALL | 2023-10 | MoM (%) | 7.89 | 7.89 | 0.00 | PASS |
| ALL | 2023-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-10 | YoY (%) | 51.43 | 51.43 | 0.00 | PASS |
| ALL | 2023-10 | Peak month | 2023-10 | 2023-10 | — | PASS |
| ALL | 2023-10 | Peak volume (crore) | 1222.14 | 1222.14 | 0.00 | PASS |
| ALL | 2023-10 | Average daily transactions (crore) | 39.42 | 39.42 | 0.00 | PASS |
| ALL | 2023-10 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2023-10 | Rolling three-month average (crore) | 1164.40 | 1164.40 | 0.00 | PASS |
| ALL | 2023-10 | Heatmap MoM (%) | 7.89 | 7.89 | 0.00 | PASS |
| ALL | 2023-10 | Heatmap YoY (%) | 51.43 | 51.43 | 0.00 | PASS |
| ALL | 2023-11 | MoM (%) | -1.58 | -1.58 | 0.00 | PASS |
| ALL | 2023-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-11 | YoY (%) | 49.26 | 49.26 | 0.00 | PASS |
| ALL | 2023-11 | Peak month | 2023-11 | 2023-11 | — | PASS |
| ALL | 2023-11 | Peak volume (crore) | 1202.85 | 1202.85 | 0.00 | PASS |
| ALL | 2023-11 | Average daily transactions (crore) | 40.09 | 40.09 | 0.00 | PASS |
| ALL | 2023-11 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2023-11 | Rolling three-month average (crore) | 1185.91 | 1185.91 | 0.00 | PASS |
| ALL | 2023-11 | Heatmap MoM (%) | -1.58 | -1.58 | 0.00 | PASS |
| ALL | 2023-11 | Heatmap YoY (%) | 49.26 | 49.26 | 0.00 | PASS |
| ALL | 2023-12 | MoM (%) | 6.97 | 6.97 | 0.00 | PASS |
| ALL | 2023-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2023-12 | YoY (%) | 49.21 | 49.21 | 0.00 | PASS |
| ALL | 2023-12 | Peak month | 2023-12 | 2023-12 | — | PASS |
| ALL | 2023-12 | Peak volume (crore) | 1286.70 | 1286.70 | 0.00 | PASS |
| ALL | 2023-12 | Average daily transactions (crore) | 41.51 | 41.51 | 0.00 | PASS |
| ALL | 2023-12 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2023-12 | Rolling three-month average (crore) | 1237.23 | 1237.23 | 0.00 | PASS |
| ALL | 2023-12 | Heatmap MoM (%) | 6.97 | 6.97 | 0.00 | PASS |
| ALL | 2023-12 | Heatmap YoY (%) | 49.21 | 49.21 | 0.00 | PASS |
| ALL | 2024-01 | MoM (%) | 1.37 | 1.37 | 0.00 | PASS |
| ALL | 2024-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-01 | YoY (%) | 48.01 | 48.01 | 0.00 | PASS |
| ALL | 2024-01 | Peak month | 2024-01 | 2024-01 | — | PASS |
| ALL | 2024-01 | Peak volume (crore) | 1304.32 | 1304.32 | 0.00 | PASS |
| ALL | 2024-01 | Average daily transactions (crore) | 42.07 | 42.07 | 0.00 | PASS |
| ALL | 2024-01 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2024-01 | Rolling three-month average (crore) | 1264.62 | 1264.62 | 0.00 | PASS |
| ALL | 2024-01 | Heatmap MoM (%) | 1.37 | 1.37 | 0.00 | PASS |
| ALL | 2024-01 | Heatmap YoY (%) | 48.01 | 48.01 | 0.00 | PASS |
| ALL | 2024-02 | MoM (%) | -0.63 | -0.63 | 0.00 | PASS |
| ALL | 2024-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-02 | YoY (%) | 56.70 | 56.70 | 0.00 | PASS |
| ALL | 2024-02 | Peak month | 2024-02 | 2024-02 | — | PASS |
| ALL | 2024-02 | Peak volume (crore) | 1296.07 | 1296.07 | 0.00 | PASS |
| ALL | 2024-02 | Average daily transactions (crore) | 44.69 | 44.69 | 0.00 | PASS |
| ALL | 2024-02 | Calendar days | 29 | 29 | 0 | PASS |
| ALL | 2024-02 | Rolling three-month average (crore) | 1295.70 | 1295.70 | 0.00 | PASS |
| ALL | 2024-02 | Heatmap MoM (%) | -0.63 | -0.63 | 0.00 | PASS |
| ALL | 2024-02 | Heatmap YoY (%) | 56.70 | 56.70 | 0.00 | PASS |
| ALL | 2024-03 | MoM (%) | 10.79 | 10.79 | 0.00 | PASS |
| ALL | 2024-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-03 | YoY (%) | 51.33 | 51.33 | 0.00 | PASS |
| ALL | 2024-03 | Peak month | 2024-03 | 2024-03 | — | PASS |
| ALL | 2024-03 | Peak volume (crore) | 1435.94 | 1435.94 | 0.00 | PASS |
| ALL | 2024-03 | Average daily transactions (crore) | 46.32 | 46.32 | 0.00 | PASS |
| ALL | 2024-03 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2024-03 | Rolling three-month average (crore) | 1345.44 | 1345.44 | 0.00 | PASS |
| ALL | 2024-03 | Heatmap MoM (%) | 10.79 | 10.79 | 0.00 | PASS |
| ALL | 2024-03 | Heatmap YoY (%) | 51.33 | 51.33 | 0.00 | PASS |
| ALL | 2024-04 | MoM (%) | -1.23 | -1.23 | 0.00 | PASS |
| ALL | 2024-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-04 | YoY (%) | 46.75 | 46.75 | 0.00 | PASS |
| ALL | 2024-04 | Peak month | 2024-04 | 2024-04 | — | PASS |
| ALL | 2024-04 | Peak volume (crore) | 1418.25 | 1418.25 | 0.00 | PASS |
| ALL | 2024-04 | Average daily transactions (crore) | 47.27 | 47.27 | 0.00 | PASS |
| ALL | 2024-04 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2024-04 | Rolling three-month average (crore) | 1383.42 | 1383.42 | 0.00 | PASS |
| ALL | 2024-04 | Heatmap MoM (%) | -1.23 | -1.23 | 0.00 | PASS |
| ALL | 2024-04 | Heatmap YoY (%) | 46.75 | 46.75 | 0.00 | PASS |
| ALL | 2024-05 | MoM (%) | 5.35 | 5.35 | 0.00 | PASS |
| ALL | 2024-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-05 | YoY (%) | 45.76 | 45.76 | 0.00 | PASS |
| ALL | 2024-05 | Peak month | 2024-05 | 2024-05 | — | PASS |
| ALL | 2024-05 | Peak volume (crore) | 1494.09 | 1494.09 | 0.00 | PASS |
| ALL | 2024-05 | Average daily transactions (crore) | 48.20 | 48.20 | 0.00 | PASS |
| ALL | 2024-05 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2024-05 | Rolling three-month average (crore) | 1449.42 | 1449.42 | 0.00 | PASS |
| ALL | 2024-05 | Heatmap MoM (%) | 5.35 | 5.35 | 0.00 | PASS |
| ALL | 2024-05 | Heatmap YoY (%) | 45.76 | 45.76 | 0.00 | PASS |
| ALL | 2024-06 | MoM (%) | -1.37 | -1.37 | 0.00 | PASS |
| ALL | 2024-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-06 | YoY (%) | 45.63 | 45.63 | 0.00 | PASS |
| ALL | 2024-06 | Peak month | 2024-06 | 2024-06 | — | PASS |
| ALL | 2024-06 | Peak volume (crore) | 1473.63 | 1473.63 | 0.00 | PASS |
| ALL | 2024-06 | Average daily transactions (crore) | 49.12 | 49.12 | 0.00 | PASS |
| ALL | 2024-06 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2024-06 | Rolling three-month average (crore) | 1461.99 | 1461.99 | 0.00 | PASS |
| ALL | 2024-06 | Heatmap MoM (%) | -1.37 | -1.37 | 0.00 | PASS |
| ALL | 2024-06 | Heatmap YoY (%) | 45.63 | 45.63 | 0.00 | PASS |
| ALL | 2024-07 | MoM (%) | 3.48 | 3.48 | 0.00 | PASS |
| ALL | 2024-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-07 | YoY (%) | 41.86 | 41.86 | 0.00 | PASS |
| ALL | 2024-07 | Peak month | 2024-07 | 2024-07 | — | PASS |
| ALL | 2024-07 | Peak volume (crore) | 1524.86 | 1524.86 | 0.00 | PASS |
| ALL | 2024-07 | Average daily transactions (crore) | 49.19 | 49.19 | 0.00 | PASS |
| ALL | 2024-07 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2024-07 | Rolling three-month average (crore) | 1497.53 | 1497.53 | 0.00 | PASS |
| ALL | 2024-07 | Heatmap MoM (%) | 3.48 | 3.48 | 0.00 | PASS |
| ALL | 2024-07 | Heatmap YoY (%) | 41.86 | 41.86 | 0.00 | PASS |
| ALL | 2024-08 | MoM (%) | 3.26 | 3.26 | 0.00 | PASS |
| ALL | 2024-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-08 | YoY (%) | 38.32 | 38.32 | 0.00 | PASS |
| ALL | 2024-08 | Peak month | 2024-08 | 2024-08 | — | PASS |
| ALL | 2024-08 | Peak volume (crore) | 1574.54 | 1574.54 | 0.00 | PASS |
| ALL | 2024-08 | Average daily transactions (crore) | 50.79 | 50.79 | 0.00 | PASS |
| ALL | 2024-08 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2024-08 | Rolling three-month average (crore) | 1524.34 | 1524.34 | 0.00 | PASS |
| ALL | 2024-08 | Heatmap MoM (%) | 3.26 | 3.26 | 0.00 | PASS |
| ALL | 2024-08 | Heatmap YoY (%) | 38.32 | 38.32 | 0.00 | PASS |
| ALL | 2024-09 | MoM (%) | 0.28 | 0.28 | 0.00 | PASS |
| ALL | 2024-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-09 | YoY (%) | 39.40 | 39.40 | 0.00 | PASS |
| ALL | 2024-09 | Peak month | 2024-09 | 2024-09 | — | PASS |
| ALL | 2024-09 | Peak volume (crore) | 1579.01 | 1579.01 | 0.00 | PASS |
| ALL | 2024-09 | Average daily transactions (crore) | 52.63 | 52.63 | 0.00 | PASS |
| ALL | 2024-09 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2024-09 | Rolling three-month average (crore) | 1559.47 | 1559.47 | 0.00 | PASS |
| ALL | 2024-09 | Heatmap MoM (%) | 0.28 | 0.28 | 0.00 | PASS |
| ALL | 2024-09 | Heatmap YoY (%) | 39.40 | 39.40 | 0.00 | PASS |
| ALL | 2024-10 | MoM (%) | 10.18 | 10.18 | 0.00 | PASS |
| ALL | 2024-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-10 | YoY (%) | 42.35 | 42.35 | 0.00 | PASS |
| ALL | 2024-10 | Peak month | 2024-10 | 2024-10 | — | PASS |
| ALL | 2024-10 | Peak volume (crore) | 1739.68 | 1739.68 | 0.00 | PASS |
| ALL | 2024-10 | Average daily transactions (crore) | 56.12 | 56.12 | 0.00 | PASS |
| ALL | 2024-10 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2024-10 | Rolling three-month average (crore) | 1631.07 | 1631.07 | 0.00 | PASS |
| ALL | 2024-10 | Heatmap MoM (%) | 10.18 | 10.18 | 0.00 | PASS |
| ALL | 2024-10 | Heatmap YoY (%) | 42.35 | 42.35 | 0.00 | PASS |
| ALL | 2024-11 | MoM (%) | -6.60 | -6.60 | 0.00 | PASS |
| ALL | 2024-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-11 | YoY (%) | 35.09 | 35.09 | 0.00 | PASS |
| ALL | 2024-11 | Peak month | 2024-11 | 2024-11 | — | PASS |
| ALL | 2024-11 | Peak volume (crore) | 1624.88 | 1624.88 | 0.00 | PASS |
| ALL | 2024-11 | Average daily transactions (crore) | 54.16 | 54.16 | 0.00 | PASS |
| ALL | 2024-11 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2024-11 | Rolling three-month average (crore) | 1647.85 | 1647.85 | 0.00 | PASS |
| ALL | 2024-11 | Heatmap MoM (%) | -6.60 | -6.60 | 0.00 | PASS |
| ALL | 2024-11 | Heatmap YoY (%) | 35.09 | 35.09 | 0.00 | PASS |
| ALL | 2024-12 | MoM (%) | 8.03 | 8.03 | 0.00 | PASS |
| ALL | 2024-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2024-12 | YoY (%) | 36.42 | 36.42 | 0.00 | PASS |
| ALL | 2024-12 | Peak month | 2024-12 | 2024-12 | — | PASS |
| ALL | 2024-12 | Peak volume (crore) | 1755.32 | 1755.32 | 0.00 | PASS |
| ALL | 2024-12 | Average daily transactions (crore) | 56.62 | 56.62 | 0.00 | PASS |
| ALL | 2024-12 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2024-12 | Rolling three-month average (crore) | 1706.62 | 1706.62 | 0.00 | PASS |
| ALL | 2024-12 | Heatmap MoM (%) | 8.03 | 8.03 | 0.00 | PASS |
| ALL | 2024-12 | Heatmap YoY (%) | 36.42 | 36.42 | 0.00 | PASS |
| ALL | 2025-01 | MoM (%) | 1.52 | 1.52 | 0.00 | PASS |
| ALL | 2025-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-01 | YoY (%) | 36.63 | 36.63 | 0.00 | PASS |
| ALL | 2025-01 | Peak month | 2025-01 | 2025-01 | — | PASS |
| ALL | 2025-01 | Peak volume (crore) | 1782.05 | 1782.05 | 0.00 | PASS |
| ALL | 2025-01 | Average daily transactions (crore) | 57.49 | 57.49 | 0.00 | PASS |
| ALL | 2025-01 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2025-01 | Rolling three-month average (crore) | 1720.75 | 1720.75 | 0.00 | PASS |
| ALL | 2025-01 | Heatmap MoM (%) | 1.52 | 1.52 | 0.00 | PASS |
| ALL | 2025-01 | Heatmap YoY (%) | 36.63 | 36.63 | 0.00 | PASS |
| ALL | 2025-02 | MoM (%) | -5.19 | -5.19 | 0.00 | PASS |
| ALL | 2025-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-02 | YoY (%) | 30.35 | 30.35 | 0.00 | PASS |
| ALL | 2025-02 | Peak month | 2025-02 | 2025-02 | — | PASS |
| ALL | 2025-02 | Peak volume (crore) | 1689.49 | 1689.49 | 0.00 | PASS |
| ALL | 2025-02 | Average daily transactions (crore) | 60.34 | 60.34 | 0.00 | PASS |
| ALL | 2025-02 | Calendar days | 28 | 28 | 0 | PASS |
| ALL | 2025-02 | Rolling three-month average (crore) | 1742.29 | 1742.29 | 0.00 | PASS |
| ALL | 2025-02 | Heatmap MoM (%) | -5.19 | -5.19 | 0.00 | PASS |
| ALL | 2025-02 | Heatmap YoY (%) | 30.35 | 30.35 | 0.00 | PASS |
| ALL | 2025-03 | MoM (%) | 13.30 | 13.30 | 0.00 | PASS |
| ALL | 2025-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-03 | YoY (%) | 33.31 | 33.31 | 0.00 | PASS |
| ALL | 2025-03 | Peak month | 2025-03 | 2025-03 | — | PASS |
| ALL | 2025-03 | Peak volume (crore) | 1914.23 | 1914.23 | 0.00 | PASS |
| ALL | 2025-03 | Average daily transactions (crore) | 61.75 | 61.75 | 0.00 | PASS |
| ALL | 2025-03 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2025-03 | Rolling three-month average (crore) | 1795.26 | 1795.26 | 0.00 | PASS |
| ALL | 2025-03 | Heatmap MoM (%) | 13.30 | 13.30 | 0.00 | PASS |
| ALL | 2025-03 | Heatmap YoY (%) | 33.31 | 33.31 | 0.00 | PASS |
| ALL | 2025-04 | MoM (%) | -2.18 | -2.18 | 0.00 | PASS |
| ALL | 2025-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-04 | YoY (%) | 32.03 | 32.03 | 0.00 | PASS |
| ALL | 2025-04 | Peak month | 2025-04 | 2025-04 | — | PASS |
| ALL | 2025-04 | Peak volume (crore) | 1872.53 | 1872.53 | 0.00 | PASS |
| ALL | 2025-04 | Average daily transactions (crore) | 62.42 | 62.42 | 0.00 | PASS |
| ALL | 2025-04 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2025-04 | Rolling three-month average (crore) | 1825.41 | 1825.41 | 0.00 | PASS |
| ALL | 2025-04 | Heatmap MoM (%) | -2.18 | -2.18 | 0.00 | PASS |
| ALL | 2025-04 | Heatmap YoY (%) | 32.03 | 32.03 | 0.00 | PASS |
| ALL | 2025-05 | MoM (%) | 4.38 | 4.38 | 0.00 | PASS |
| ALL | 2025-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-05 | YoY (%) | 30.82 | 30.82 | 0.00 | PASS |
| ALL | 2025-05 | Peak month | 2025-05 | 2025-05 | — | PASS |
| ALL | 2025-05 | Peak volume (crore) | 1954.56 | 1954.56 | 0.00 | PASS |
| ALL | 2025-05 | Average daily transactions (crore) | 63.05 | 63.05 | 0.00 | PASS |
| ALL | 2025-05 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2025-05 | Rolling three-month average (crore) | 1913.77 | 1913.77 | 0.00 | PASS |
| ALL | 2025-05 | Heatmap MoM (%) | 4.38 | 4.38 | 0.00 | PASS |
| ALL | 2025-05 | Heatmap YoY (%) | 30.82 | 30.82 | 0.00 | PASS |
| ALL | 2025-06 | MoM (%) | -1.62 | -1.62 | 0.00 | PASS |
| ALL | 2025-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-06 | YoY (%) | 30.49 | 30.49 | 0.00 | PASS |
| ALL | 2025-06 | Peak month | 2025-06 | 2025-06 | — | PASS |
| ALL | 2025-06 | Peak volume (crore) | 1922.94 | 1922.94 | 0.00 | PASS |
| ALL | 2025-06 | Average daily transactions (crore) | 64.10 | 64.10 | 0.00 | PASS |
| ALL | 2025-06 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2025-06 | Rolling three-month average (crore) | 1916.67 | 1916.67 | 0.00 | PASS |
| ALL | 2025-06 | Heatmap MoM (%) | -1.62 | -1.62 | 0.00 | PASS |
| ALL | 2025-06 | Heatmap YoY (%) | 30.49 | 30.49 | 0.00 | PASS |
| ALL | 2025-07 | MoM (%) | 5.68 | 5.68 | 0.00 | PASS |
| ALL | 2025-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-07 | YoY (%) | 33.26 | 33.26 | 0.00 | PASS |
| ALL | 2025-07 | Peak month | 2025-07 | 2025-07 | — | PASS |
| ALL | 2025-07 | Peak volume (crore) | 2032.07 | 2032.07 | 0.00 | PASS |
| ALL | 2025-07 | Average daily transactions (crore) | 65.55 | 65.55 | 0.00 | PASS |
| ALL | 2025-07 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2025-07 | Rolling three-month average (crore) | 1969.86 | 1969.86 | 0.00 | PASS |
| ALL | 2025-07 | Heatmap MoM (%) | 5.68 | 5.68 | 0.00 | PASS |
| ALL | 2025-07 | Heatmap YoY (%) | 33.26 | 33.26 | 0.00 | PASS |
| ALL | 2025-08 | MoM (%) | 2.64 | 2.64 | 0.00 | PASS |
| ALL | 2025-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-08 | YoY (%) | 32.46 | 32.46 | 0.00 | PASS |
| ALL | 2025-08 | Peak month | 2025-08 | 2025-08 | — | PASS |
| ALL | 2025-08 | Peak volume (crore) | 2085.62 | 2085.62 | 0.00 | PASS |
| ALL | 2025-08 | Average daily transactions (crore) | 67.28 | 67.28 | 0.00 | PASS |
| ALL | 2025-08 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2025-08 | Rolling three-month average (crore) | 2013.55 | 2013.55 | 0.00 | PASS |
| ALL | 2025-08 | Heatmap MoM (%) | 2.64 | 2.64 | 0.00 | PASS |
| ALL | 2025-08 | Heatmap YoY (%) | 32.46 | 32.46 | 0.00 | PASS |
| ALL | 2025-09 | MoM (%) | -2.38 | -2.38 | 0.00 | PASS |
| ALL | 2025-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-09 | YoY (%) | 28.95 | 28.95 | 0.00 | PASS |
| ALL | 2025-09 | Peak month | 2025-09 | 2025-09 | — | PASS |
| ALL | 2025-09 | Peak volume (crore) | 2036.06 | 2036.06 | 0.00 | PASS |
| ALL | 2025-09 | Average daily transactions (crore) | 67.87 | 67.87 | 0.00 | PASS |
| ALL | 2025-09 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2025-09 | Rolling three-month average (crore) | 2051.25 | 2051.25 | 0.00 | PASS |
| ALL | 2025-09 | Heatmap MoM (%) | -2.38 | -2.38 | 0.00 | PASS |
| ALL | 2025-09 | Heatmap YoY (%) | 28.95 | 28.95 | 0.00 | PASS |
| ALL | 2025-10 | MoM (%) | 5.43 | 5.43 | 0.00 | PASS |
| ALL | 2025-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-10 | YoY (%) | 23.39 | 23.39 | 0.00 | PASS |
| ALL | 2025-10 | Peak month | 2025-10 | 2025-10 | — | PASS |
| ALL | 2025-10 | Peak volume (crore) | 2146.55 | 2146.55 | 0.00 | PASS |
| ALL | 2025-10 | Average daily transactions (crore) | 69.24 | 69.24 | 0.00 | PASS |
| ALL | 2025-10 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2025-10 | Rolling three-month average (crore) | 2089.41 | 2089.41 | 0.00 | PASS |
| ALL | 2025-10 | Heatmap MoM (%) | 5.43 | 5.43 | 0.00 | PASS |
| ALL | 2025-10 | Heatmap YoY (%) | 23.39 | 23.39 | 0.00 | PASS |
| ALL | 2025-11 | MoM (%) | -1.21 | -1.21 | 0.00 | PASS |
| ALL | 2025-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-11 | YoY (%) | 30.50 | 30.50 | 0.00 | PASS |
| ALL | 2025-11 | Peak month | 2025-11 | 2025-11 | — | PASS |
| ALL | 2025-11 | Peak volume (crore) | 2120.53 | 2120.53 | 0.00 | PASS |
| ALL | 2025-11 | Average daily transactions (crore) | 70.68 | 70.68 | 0.00 | PASS |
| ALL | 2025-11 | Calendar days | 30 | 30 | 0 | PASS |
| ALL | 2025-11 | Rolling three-month average (crore) | 2101.04 | 2101.04 | 0.00 | PASS |
| ALL | 2025-11 | Heatmap MoM (%) | -1.21 | -1.21 | 0.00 | PASS |
| ALL | 2025-11 | Heatmap YoY (%) | 30.50 | 30.50 | 0.00 | PASS |
| ALL | 2025-12 | MoM (%) | 5.63 | 5.63 | 0.00 | PASS |
| ALL | 2025-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2025-12 | YoY (%) | 27.60 | 27.60 | 0.00 | PASS |
| ALL | 2025-12 | Peak month | 2025-12 | 2025-12 | — | PASS |
| ALL | 2025-12 | Peak volume (crore) | 2239.83 | 2239.83 | 0.00 | PASS |
| ALL | 2025-12 | Average daily transactions (crore) | 72.25 | 72.25 | 0.00 | PASS |
| ALL | 2025-12 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2025-12 | Rolling three-month average (crore) | 2168.97 | 2168.97 | 0.00 | PASS |
| ALL | 2025-12 | Heatmap MoM (%) | 5.63 | 5.63 | 0.00 | PASS |
| ALL | 2025-12 | Heatmap YoY (%) | 27.60 | 27.60 | 0.00 | PASS |
| ALL | 2026-01 | MoM (%) | 0.23 | 0.23 | 0.00 | PASS |
| ALL | 2026-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2026-01 | YoY (%) | 25.98 | 25.98 | 0.00 | PASS |
| ALL | 2026-01 | Peak month | 2026-01 | 2026-01 | — | PASS |
| ALL | 2026-01 | Peak volume (crore) | 2245.09 | 2245.09 | 0.00 | PASS |
| ALL | 2026-01 | Average daily transactions (crore) | 72.42 | 72.42 | 0.00 | PASS |
| ALL | 2026-01 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2026-01 | Rolling three-month average (crore) | 2201.82 | 2201.82 | 0.00 | PASS |
| ALL | 2026-01 | Heatmap MoM (%) | 0.23 | 0.23 | 0.00 | PASS |
| ALL | 2026-01 | Heatmap YoY (%) | 25.98 | 25.98 | 0.00 | PASS |
| ALL | 2026-02 | MoM (%) | -6.10 | -6.10 | 0.00 | PASS |
| ALL | 2026-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2026-02 | YoY (%) | 24.78 | 24.78 | 0.00 | PASS |
| ALL | 2026-02 | Peak month | 2026-02 | 2026-02 | — | PASS |
| ALL | 2026-02 | Peak volume (crore) | 2108.07 | 2108.07 | 0.00 | PASS |
| ALL | 2026-02 | Average daily transactions (crore) | 75.29 | 75.29 | 0.00 | PASS |
| ALL | 2026-02 | Calendar days | 28 | 28 | 0 | PASS |
| ALL | 2026-02 | Rolling three-month average (crore) | 2197.66 | 2197.66 | 0.00 | PASS |
| ALL | 2026-02 | Heatmap MoM (%) | -6.10 | -6.10 | 0.00 | PASS |
| ALL | 2026-02 | Heatmap YoY (%) | 24.78 | 24.78 | 0.00 | PASS |
| ALL | 2026-03 | MoM (%) | 10.86 | 10.86 | 0.00 | PASS |
| ALL | 2026-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| ALL | 2026-03 | YoY (%) | 22.09 | 22.09 | 0.00 | PASS |
| ALL | 2026-03 | Peak month | 2026-03 | 2026-03 | — | PASS |
| ALL | 2026-03 | Peak volume (crore) | 2337.06 | 2337.06 | 0.00 | PASS |
| ALL | 2026-03 | Average daily transactions (crore) | 75.39 | 75.39 | 0.00 | PASS |
| ALL | 2026-03 | Calendar days | 31 | 31 | 0 | PASS |
| ALL | 2026-03 | Rolling three-month average (crore) | 2230.07 | 2230.07 | 0.00 | PASS |
| ALL | 2026-03 | Heatmap MoM (%) | 10.86 | 10.86 | 0.00 | PASS |
| ALL | 2026-03 | Heatmap YoY (%) | 22.09 | 22.09 | 0.00 | PASS |
| UPI | FULL | MoM (%) | 11.02 | 11.02 | 0.00 | PASS |
| UPI | FULL | Financial-year CAGR (%) | 51.42 | 51.42 | 0.00 | PASS |
| UPI | FULL | YoY (%) | 30.00 | 30.00 | 0.00 | PASS |
| UPI | FULL | Peak month | 2026-03 | 2026-03 | — | PASS |
| UPI | FULL | Peak volume (crore) | 2264.11 | 2264.11 | 0.00 | PASS |
| UPI | FULL | Average daily transactions (crore) | 37.70 | 37.70 | 0.00 | PASS |
| UPI | FULL | Calendar days | 1826 | 1826 | 0 | PASS |
| UPI | FULL | Seasonality 01 mean volume (crore) | 1271.13 | 1271.13 | 0.00 | PASS |
| UPI | FULL | Seasonality 02 mean volume (crore) | 1213.31 | 1213.31 | 0.00 | PASS |
| UPI | FULL | Seasonality 03 mean volume (crore) | 1369.47 | 1369.47 | 0.00 | PASS |
| UPI | FULL | Seasonality 04 mean volume (crore) | 965.70 | 965.70 | 0.00 | PASS |
| UPI | FULL | Seasonality 05 mean volume (crore) | 1012.47 | 1012.47 | 0.00 | PASS |
| UPI | FULL | Seasonality 06 mean volume (crore) | 1005.71 | 1005.71 | 0.00 | PASS |
| UPI | FULL | Seasonality 07 mean volume (crore) | 1068.09 | 1068.09 | 0.00 | PASS |
| UPI | FULL | Seasonality 08 mean volume (crore) | 1113.85 | 1113.85 | 0.00 | PASS |
| UPI | FULL | Seasonality 09 mean volume (crore) | 1113.32 | 1113.32 | 0.00 | PASS |
| UPI | FULL | Seasonality 10 mean volume (crore) | 1204.38 | 1204.38 | 0.00 | PASS |
| UPI | FULL | Seasonality 11 mean volume (crore) | 1173.60 | 1173.60 | 0.00 | PASS |
| UPI | FULL | Seasonality 12 mean volume (crore) | 1255.61 | 1255.61 | 0.00 | PASS |
| UPI | FY2021-22 | MoM (%) | 19.40 | 19.40 | 0.00 | PASS |
| UPI | FY2021-22 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | FY2021-22 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | FY2021-22 | Peak month | 2022-03 | 2022-03 | — | PASS |
| UPI | FY2021-22 | Peak volume (crore) | 540.57 | 540.57 | 0.00 | PASS |
| UPI | FY2021-22 | Average daily transactions (crore) | 12.59 | 12.59 | 0.00 | PASS |
| UPI | FY2021-22 | Calendar days | 365 | 365 | 0 | PASS |
| UPI | FY2021-22 | Seasonality 01 mean volume (crore) | 461.72 | 461.72 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 02 mean volume (crore) | 452.75 | 452.75 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 03 mean volume (crore) | 540.57 | 540.57 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 04 mean volume (crore) | 264.11 | 264.11 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 05 mean volume (crore) | 253.96 | 253.96 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 06 mean volume (crore) | 280.75 | 280.75 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 07 mean volume (crore) | 324.78 | 324.78 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 08 mean volume (crore) | 355.56 | 355.56 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 09 mean volume (crore) | 365.43 | 365.43 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 10 mean volume (crore) | 421.87 | 421.87 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 11 mean volume (crore) | 418.65 | 418.65 | 0.00 | PASS |
| UPI | FY2021-22 | Seasonality 12 mean volume (crore) | 456.63 | 456.63 | 0.00 | PASS |
| UPI | FY2022-23 | MoM (%) | 15.27 | 15.27 | 0.00 | PASS |
| UPI | FY2022-23 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | FY2022-23 | YoY (%) | 82.20 | 82.20 | 0.00 | PASS |
| UPI | FY2022-23 | Peak month | 2023-03 | 2023-03 | — | PASS |
| UPI | FY2022-23 | Peak volume (crore) | 868.53 | 868.53 | 0.00 | PASS |
| UPI | FY2022-23 | Average daily transactions (crore) | 22.95 | 22.95 | 0.00 | PASS |
| UPI | FY2022-23 | Calendar days | 365 | 365 | 0 | PASS |
| UPI | FY2022-23 | Seasonality 01 mean volume (crore) | 803.69 | 803.69 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 02 mean volume (crore) | 753.48 | 753.48 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 03 mean volume (crore) | 868.53 | 868.53 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 04 mean volume (crore) | 558.31 | 558.31 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 05 mean volume (crore) | 595.52 | 595.52 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 06 mean volume (crore) | 586.28 | 586.28 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 07 mean volume (crore) | 628.84 | 628.84 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 08 mean volume (crore) | 657.96 | 657.96 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 09 mean volume (crore) | 678.08 | 678.08 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 10 mean volume (crore) | 730.54 | 730.54 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 11 mean volume (crore) | 730.95 | 730.95 | 0.00 | PASS |
| UPI | FY2022-23 | Seasonality 12 mean volume (crore) | 782.95 | 782.95 | 0.00 | PASS |
| UPI | FY2023-24 | MoM (%) | 11.05 | 11.05 | 0.00 | PASS |
| UPI | FY2023-24 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | FY2023-24 | YoY (%) | 56.57 | 56.57 | 0.00 | PASS |
| UPI | FY2023-24 | Peak month | 2024-03 | 2024-03 | — | PASS |
| UPI | FY2023-24 | Peak volume (crore) | 1344.00 | 1344.00 | 0.00 | PASS |
| UPI | FY2023-24 | Average daily transactions (crore) | 35.83 | 35.83 | 0.00 | PASS |
| UPI | FY2023-24 | Calendar days | 366 | 366 | 0 | PASS |
| UPI | FY2023-24 | Seasonality 01 mean volume (crore) | 1220.30 | 1220.30 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 02 mean volume (crore) | 1210.27 | 1210.27 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 03 mean volume (crore) | 1344.00 | 1344.00 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 04 mean volume (crore) | 886.33 | 886.33 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 05 mean volume (crore) | 941.52 | 941.52 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 06 mean volume (crore) | 933.51 | 933.51 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 07 mean volume (crore) | 996.46 | 996.46 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 08 mean volume (crore) | 1058.60 | 1058.60 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 09 mean volume (crore) | 1055.57 | 1055.57 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 10 mean volume (crore) | 1140.88 | 1140.88 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 11 mean volume (crore) | 1123.53 | 1123.53 | 0.00 | PASS |
| UPI | FY2023-24 | Seasonality 12 mean volume (crore) | 1202.02 | 1202.02 | 0.00 | PASS |
| UPI | FY2024-25 | MoM (%) | 13.63 | 13.63 | 0.00 | PASS |
| UPI | FY2024-25 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | FY2024-25 | YoY (%) | 41.74 | 41.74 | 0.00 | PASS |
| UPI | FY2024-25 | Peak month | 2025-03 | 2025-03 | — | PASS |
| UPI | FY2024-25 | Peak volume (crore) | 1830.15 | 1830.15 | 0.00 | PASS |
| UPI | FY2024-25 | Average daily transactions (crore) | 50.92 | 50.92 | 0.00 | PASS |
| UPI | FY2024-25 | Calendar days | 365 | 365 | 0 | PASS |
| UPI | FY2024-25 | Seasonality 01 mean volume (crore) | 1699.60 | 1699.60 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 02 mean volume (crore) | 1610.62 | 1610.62 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 03 mean volume (crore) | 1830.15 | 1830.15 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 04 mean volume (crore) | 1330.40 | 1330.40 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 05 mean volume (crore) | 1403.58 | 1403.58 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 06 mean volume (crore) | 1388.51 | 1388.51 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 07 mean volume (crore) | 1443.56 | 1443.56 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 08 mean volume (crore) | 1496.31 | 1496.31 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 09 mean volume (crore) | 1504.18 | 1504.18 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 10 mean volume (crore) | 1658.50 | 1658.50 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 11 mean volume (crore) | 1548.20 | 1548.20 | 0.00 | PASS |
| UPI | FY2024-25 | Seasonality 12 mean volume (crore) | 1673.00 | 1673.00 | 0.00 | PASS |
| UPI | FY2025-26 | MoM (%) | 11.02 | 11.02 | 0.00 | PASS |
| UPI | FY2025-26 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | FY2025-26 | YoY (%) | 30.00 | 30.00 | 0.00 | PASS |
| UPI | FY2025-26 | Peak month | 2026-03 | 2026-03 | — | PASS |
| UPI | FY2025-26 | Peak volume (crore) | 2264.11 | 2264.11 | 0.00 | PASS |
| UPI | FY2025-26 | Average daily transactions (crore) | 66.20 | 66.20 | 0.00 | PASS |
| UPI | FY2025-26 | Calendar days | 365 | 365 | 0 | PASS |
| UPI | FY2025-26 | Seasonality 01 mean volume (crore) | 2170.34 | 2170.34 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 02 mean volume (crore) | 2039.42 | 2039.42 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 03 mean volume (crore) | 2264.11 | 2264.11 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 04 mean volume (crore) | 1789.34 | 1789.34 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 05 mean volume (crore) | 1867.75 | 1867.75 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 06 mean volume (crore) | 1839.50 | 1839.50 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 07 mean volume (crore) | 1946.80 | 1946.80 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 08 mean volume (crore) | 2000.83 | 2000.83 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 09 mean volume (crore) | 1963.34 | 1963.34 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 10 mean volume (crore) | 2070.09 | 2070.09 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 11 mean volume (crore) | 2046.70 | 2046.70 | 0.00 | PASS |
| UPI | FY2025-26 | Seasonality 12 mean volume (crore) | 2163.47 | 2163.47 | 0.00 | PASS |
| UPI | 2021-04 | MoM (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-04 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-04 | Peak month | 2021-04 | 2021-04 | — | PASS |
| UPI | 2021-04 | Peak volume (crore) | 264.11 | 264.11 | 0.00 | PASS |
| UPI | 2021-04 | Average daily transactions (crore) | 8.80 | 8.80 | 0.00 | PASS |
| UPI | 2021-04 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2021-04 | Rolling three-month average (crore) | BLANK | BLANK | — | PASS |
| UPI | 2021-04 | Heatmap MoM (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-04 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-05 | MoM (%) | -3.84 | -3.84 | 0.00 | PASS |
| UPI | 2021-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-05 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-05 | Peak month | 2021-05 | 2021-05 | — | PASS |
| UPI | 2021-05 | Peak volume (crore) | 253.96 | 253.96 | 0.00 | PASS |
| UPI | 2021-05 | Average daily transactions (crore) | 8.19 | 8.19 | 0.00 | PASS |
| UPI | 2021-05 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2021-05 | Rolling three-month average (crore) | BLANK | BLANK | — | PASS |
| UPI | 2021-05 | Heatmap MoM (%) | -3.84 | -3.84 | 0.00 | PASS |
| UPI | 2021-05 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-06 | MoM (%) | 10.55 | 10.55 | 0.00 | PASS |
| UPI | 2021-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-06 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-06 | Peak month | 2021-06 | 2021-06 | — | PASS |
| UPI | 2021-06 | Peak volume (crore) | 280.75 | 280.75 | 0.00 | PASS |
| UPI | 2021-06 | Average daily transactions (crore) | 9.36 | 9.36 | 0.00 | PASS |
| UPI | 2021-06 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2021-06 | Rolling three-month average (crore) | 266.27 | 266.27 | 0.00 | PASS |
| UPI | 2021-06 | Heatmap MoM (%) | 10.55 | 10.55 | 0.00 | PASS |
| UPI | 2021-06 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-07 | MoM (%) | 15.68 | 15.68 | 0.00 | PASS |
| UPI | 2021-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-07 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-07 | Peak month | 2021-07 | 2021-07 | — | PASS |
| UPI | 2021-07 | Peak volume (crore) | 324.78 | 324.78 | 0.00 | PASS |
| UPI | 2021-07 | Average daily transactions (crore) | 10.48 | 10.48 | 0.00 | PASS |
| UPI | 2021-07 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2021-07 | Rolling three-month average (crore) | 286.50 | 286.50 | 0.00 | PASS |
| UPI | 2021-07 | Heatmap MoM (%) | 15.68 | 15.68 | 0.00 | PASS |
| UPI | 2021-07 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-08 | MoM (%) | 9.47 | 9.47 | 0.00 | PASS |
| UPI | 2021-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-08 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-08 | Peak month | 2021-08 | 2021-08 | — | PASS |
| UPI | 2021-08 | Peak volume (crore) | 355.56 | 355.56 | 0.00 | PASS |
| UPI | 2021-08 | Average daily transactions (crore) | 11.47 | 11.47 | 0.00 | PASS |
| UPI | 2021-08 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2021-08 | Rolling three-month average (crore) | 320.36 | 320.36 | 0.00 | PASS |
| UPI | 2021-08 | Heatmap MoM (%) | 9.47 | 9.47 | 0.00 | PASS |
| UPI | 2021-08 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-09 | MoM (%) | 2.78 | 2.78 | 0.00 | PASS |
| UPI | 2021-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-09 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-09 | Peak month | 2021-09 | 2021-09 | — | PASS |
| UPI | 2021-09 | Peak volume (crore) | 365.43 | 365.43 | 0.00 | PASS |
| UPI | 2021-09 | Average daily transactions (crore) | 12.18 | 12.18 | 0.00 | PASS |
| UPI | 2021-09 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2021-09 | Rolling three-month average (crore) | 348.59 | 348.59 | 0.00 | PASS |
| UPI | 2021-09 | Heatmap MoM (%) | 2.78 | 2.78 | 0.00 | PASS |
| UPI | 2021-09 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-10 | MoM (%) | 15.44 | 15.44 | 0.00 | PASS |
| UPI | 2021-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-10 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-10 | Peak month | 2021-10 | 2021-10 | — | PASS |
| UPI | 2021-10 | Peak volume (crore) | 421.87 | 421.87 | 0.00 | PASS |
| UPI | 2021-10 | Average daily transactions (crore) | 13.61 | 13.61 | 0.00 | PASS |
| UPI | 2021-10 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2021-10 | Rolling three-month average (crore) | 380.95 | 380.95 | 0.00 | PASS |
| UPI | 2021-10 | Heatmap MoM (%) | 15.44 | 15.44 | 0.00 | PASS |
| UPI | 2021-10 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-11 | MoM (%) | -0.76 | -0.76 | 0.00 | PASS |
| UPI | 2021-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-11 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-11 | Peak month | 2021-11 | 2021-11 | — | PASS |
| UPI | 2021-11 | Peak volume (crore) | 418.65 | 418.65 | 0.00 | PASS |
| UPI | 2021-11 | Average daily transactions (crore) | 13.95 | 13.95 | 0.00 | PASS |
| UPI | 2021-11 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2021-11 | Rolling three-month average (crore) | 401.98 | 401.98 | 0.00 | PASS |
| UPI | 2021-11 | Heatmap MoM (%) | -0.76 | -0.76 | 0.00 | PASS |
| UPI | 2021-11 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-12 | MoM (%) | 9.07 | 9.07 | 0.00 | PASS |
| UPI | 2021-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-12 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-12 | Peak month | 2021-12 | 2021-12 | — | PASS |
| UPI | 2021-12 | Peak volume (crore) | 456.63 | 456.63 | 0.00 | PASS |
| UPI | 2021-12 | Average daily transactions (crore) | 14.73 | 14.73 | 0.00 | PASS |
| UPI | 2021-12 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2021-12 | Rolling three-month average (crore) | 432.38 | 432.38 | 0.00 | PASS |
| UPI | 2021-12 | Heatmap MoM (%) | 9.07 | 9.07 | 0.00 | PASS |
| UPI | 2021-12 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-01 | MoM (%) | 1.11 | 1.11 | 0.00 | PASS |
| UPI | 2022-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-01 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-01 | Peak month | 2022-01 | 2022-01 | — | PASS |
| UPI | 2022-01 | Peak volume (crore) | 461.72 | 461.72 | 0.00 | PASS |
| UPI | 2022-01 | Average daily transactions (crore) | 14.89 | 14.89 | 0.00 | PASS |
| UPI | 2022-01 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2022-01 | Rolling three-month average (crore) | 445.66 | 445.66 | 0.00 | PASS |
| UPI | 2022-01 | Heatmap MoM (%) | 1.11 | 1.11 | 0.00 | PASS |
| UPI | 2022-01 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-02 | MoM (%) | -1.94 | -1.94 | 0.00 | PASS |
| UPI | 2022-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-02 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-02 | Peak month | 2022-02 | 2022-02 | — | PASS |
| UPI | 2022-02 | Peak volume (crore) | 452.75 | 452.75 | 0.00 | PASS |
| UPI | 2022-02 | Average daily transactions (crore) | 16.17 | 16.17 | 0.00 | PASS |
| UPI | 2022-02 | Calendar days | 28 | 28 | 0 | PASS |
| UPI | 2022-02 | Rolling three-month average (crore) | 457.03 | 457.03 | 0.00 | PASS |
| UPI | 2022-02 | Heatmap MoM (%) | -1.94 | -1.94 | 0.00 | PASS |
| UPI | 2022-02 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-03 | MoM (%) | 19.40 | 19.40 | 0.00 | PASS |
| UPI | 2022-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-03 | YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-03 | Peak month | 2022-03 | 2022-03 | — | PASS |
| UPI | 2022-03 | Peak volume (crore) | 540.57 | 540.57 | 0.00 | PASS |
| UPI | 2022-03 | Average daily transactions (crore) | 17.44 | 17.44 | 0.00 | PASS |
| UPI | 2022-03 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2022-03 | Rolling three-month average (crore) | 485.01 | 485.01 | 0.00 | PASS |
| UPI | 2022-03 | Heatmap MoM (%) | 19.40 | 19.40 | 0.00 | PASS |
| UPI | 2022-03 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-04 | MoM (%) | 3.28 | 3.28 | 0.00 | PASS |
| UPI | 2022-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-04 | YoY (%) | 111.39 | 111.39 | 0.00 | PASS |
| UPI | 2022-04 | Peak month | 2022-04 | 2022-04 | — | PASS |
| UPI | 2022-04 | Peak volume (crore) | 558.31 | 558.31 | 0.00 | PASS |
| UPI | 2022-04 | Average daily transactions (crore) | 18.61 | 18.61 | 0.00 | PASS |
| UPI | 2022-04 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2022-04 | Rolling three-month average (crore) | 517.21 | 517.21 | 0.00 | PASS |
| UPI | 2022-04 | Heatmap MoM (%) | 3.28 | 3.28 | 0.00 | PASS |
| UPI | 2022-04 | Heatmap YoY (%) | 111.39 | 111.39 | 0.00 | PASS |
| UPI | 2022-05 | MoM (%) | 6.67 | 6.67 | 0.00 | PASS |
| UPI | 2022-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-05 | YoY (%) | 134.50 | 134.50 | 0.00 | PASS |
| UPI | 2022-05 | Peak month | 2022-05 | 2022-05 | — | PASS |
| UPI | 2022-05 | Peak volume (crore) | 595.52 | 595.52 | 0.00 | PASS |
| UPI | 2022-05 | Average daily transactions (crore) | 19.21 | 19.21 | 0.00 | PASS |
| UPI | 2022-05 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2022-05 | Rolling three-month average (crore) | 564.80 | 564.80 | 0.00 | PASS |
| UPI | 2022-05 | Heatmap MoM (%) | 6.67 | 6.67 | 0.00 | PASS |
| UPI | 2022-05 | Heatmap YoY (%) | 134.50 | 134.50 | 0.00 | PASS |
| UPI | 2022-06 | MoM (%) | -1.55 | -1.55 | 0.00 | PASS |
| UPI | 2022-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-06 | YoY (%) | 108.82 | 108.82 | 0.00 | PASS |
| UPI | 2022-06 | Peak month | 2022-06 | 2022-06 | — | PASS |
| UPI | 2022-06 | Peak volume (crore) | 586.28 | 586.28 | 0.00 | PASS |
| UPI | 2022-06 | Average daily transactions (crore) | 19.54 | 19.54 | 0.00 | PASS |
| UPI | 2022-06 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2022-06 | Rolling three-month average (crore) | 580.03 | 580.03 | 0.00 | PASS |
| UPI | 2022-06 | Heatmap MoM (%) | -1.55 | -1.55 | 0.00 | PASS |
| UPI | 2022-06 | Heatmap YoY (%) | 108.82 | 108.82 | 0.00 | PASS |
| UPI | 2022-07 | MoM (%) | 7.26 | 7.26 | 0.00 | PASS |
| UPI | 2022-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-07 | YoY (%) | 93.62 | 93.62 | 0.00 | PASS |
| UPI | 2022-07 | Peak month | 2022-07 | 2022-07 | — | PASS |
| UPI | 2022-07 | Peak volume (crore) | 628.84 | 628.84 | 0.00 | PASS |
| UPI | 2022-07 | Average daily transactions (crore) | 20.29 | 20.29 | 0.00 | PASS |
| UPI | 2022-07 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2022-07 | Rolling three-month average (crore) | 603.55 | 603.55 | 0.00 | PASS |
| UPI | 2022-07 | Heatmap MoM (%) | 7.26 | 7.26 | 0.00 | PASS |
| UPI | 2022-07 | Heatmap YoY (%) | 93.62 | 93.62 | 0.00 | PASS |
| UPI | 2022-08 | MoM (%) | 4.63 | 4.63 | 0.00 | PASS |
| UPI | 2022-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-08 | YoY (%) | 85.05 | 85.05 | 0.00 | PASS |
| UPI | 2022-08 | Peak month | 2022-08 | 2022-08 | — | PASS |
| UPI | 2022-08 | Peak volume (crore) | 657.96 | 657.96 | 0.00 | PASS |
| UPI | 2022-08 | Average daily transactions (crore) | 21.22 | 21.22 | 0.00 | PASS |
| UPI | 2022-08 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2022-08 | Rolling three-month average (crore) | 624.36 | 624.36 | 0.00 | PASS |
| UPI | 2022-08 | Heatmap MoM (%) | 4.63 | 4.63 | 0.00 | PASS |
| UPI | 2022-08 | Heatmap YoY (%) | 85.05 | 85.05 | 0.00 | PASS |
| UPI | 2022-09 | MoM (%) | 3.06 | 3.06 | 0.00 | PASS |
| UPI | 2022-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-09 | YoY (%) | 85.56 | 85.56 | 0.00 | PASS |
| UPI | 2022-09 | Peak month | 2022-09 | 2022-09 | — | PASS |
| UPI | 2022-09 | Peak volume (crore) | 678.08 | 678.08 | 0.00 | PASS |
| UPI | 2022-09 | Average daily transactions (crore) | 22.60 | 22.60 | 0.00 | PASS |
| UPI | 2022-09 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2022-09 | Rolling three-month average (crore) | 654.96 | 654.96 | 0.00 | PASS |
| UPI | 2022-09 | Heatmap MoM (%) | 3.06 | 3.06 | 0.00 | PASS |
| UPI | 2022-09 | Heatmap YoY (%) | 85.56 | 85.56 | 0.00 | PASS |
| UPI | 2022-10 | MoM (%) | 7.74 | 7.74 | 0.00 | PASS |
| UPI | 2022-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-10 | YoY (%) | 73.17 | 73.17 | 0.00 | PASS |
| UPI | 2022-10 | Peak month | 2022-10 | 2022-10 | — | PASS |
| UPI | 2022-10 | Peak volume (crore) | 730.54 | 730.54 | 0.00 | PASS |
| UPI | 2022-10 | Average daily transactions (crore) | 23.57 | 23.57 | 0.00 | PASS |
| UPI | 2022-10 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2022-10 | Rolling three-month average (crore) | 688.86 | 688.86 | 0.00 | PASS |
| UPI | 2022-10 | Heatmap MoM (%) | 7.74 | 7.74 | 0.00 | PASS |
| UPI | 2022-10 | Heatmap YoY (%) | 73.17 | 73.17 | 0.00 | PASS |
| UPI | 2022-11 | MoM (%) | 0.06 | 0.06 | 0.00 | PASS |
| UPI | 2022-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-11 | YoY (%) | 74.60 | 74.60 | 0.00 | PASS |
| UPI | 2022-11 | Peak month | 2022-11 | 2022-11 | — | PASS |
| UPI | 2022-11 | Peak volume (crore) | 730.95 | 730.95 | 0.00 | PASS |
| UPI | 2022-11 | Average daily transactions (crore) | 24.36 | 24.36 | 0.00 | PASS |
| UPI | 2022-11 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2022-11 | Rolling three-month average (crore) | 713.19 | 713.19 | 0.00 | PASS |
| UPI | 2022-11 | Heatmap MoM (%) | 0.06 | 0.06 | 0.00 | PASS |
| UPI | 2022-11 | Heatmap YoY (%) | 74.60 | 74.60 | 0.00 | PASS |
| UPI | 2022-12 | MoM (%) | 7.11 | 7.11 | 0.00 | PASS |
| UPI | 2022-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-12 | YoY (%) | 71.46 | 71.46 | 0.00 | PASS |
| UPI | 2022-12 | Peak month | 2022-12 | 2022-12 | — | PASS |
| UPI | 2022-12 | Peak volume (crore) | 782.95 | 782.95 | 0.00 | PASS |
| UPI | 2022-12 | Average daily transactions (crore) | 25.26 | 25.26 | 0.00 | PASS |
| UPI | 2022-12 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2022-12 | Rolling three-month average (crore) | 748.15 | 748.15 | 0.00 | PASS |
| UPI | 2022-12 | Heatmap MoM (%) | 7.11 | 7.11 | 0.00 | PASS |
| UPI | 2022-12 | Heatmap YoY (%) | 71.46 | 71.46 | 0.00 | PASS |
| UPI | 2023-01 | MoM (%) | 2.65 | 2.65 | 0.00 | PASS |
| UPI | 2023-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-01 | YoY (%) | 74.07 | 74.07 | 0.00 | PASS |
| UPI | 2023-01 | Peak month | 2023-01 | 2023-01 | — | PASS |
| UPI | 2023-01 | Peak volume (crore) | 803.69 | 803.69 | 0.00 | PASS |
| UPI | 2023-01 | Average daily transactions (crore) | 25.93 | 25.93 | 0.00 | PASS |
| UPI | 2023-01 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2023-01 | Rolling three-month average (crore) | 772.53 | 772.53 | 0.00 | PASS |
| UPI | 2023-01 | Heatmap MoM (%) | 2.65 | 2.65 | 0.00 | PASS |
| UPI | 2023-01 | Heatmap YoY (%) | 74.07 | 74.07 | 0.00 | PASS |
| UPI | 2023-02 | MoM (%) | -6.25 | -6.25 | 0.00 | PASS |
| UPI | 2023-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-02 | YoY (%) | 66.42 | 66.42 | 0.00 | PASS |
| UPI | 2023-02 | Peak month | 2023-02 | 2023-02 | — | PASS |
| UPI | 2023-02 | Peak volume (crore) | 753.48 | 753.48 | 0.00 | PASS |
| UPI | 2023-02 | Average daily transactions (crore) | 26.91 | 26.91 | 0.00 | PASS |
| UPI | 2023-02 | Calendar days | 28 | 28 | 0 | PASS |
| UPI | 2023-02 | Rolling three-month average (crore) | 780.04 | 780.04 | 0.00 | PASS |
| UPI | 2023-02 | Heatmap MoM (%) | -6.25 | -6.25 | 0.00 | PASS |
| UPI | 2023-02 | Heatmap YoY (%) | 66.42 | 66.42 | 0.00 | PASS |
| UPI | 2023-03 | MoM (%) | 15.27 | 15.27 | 0.00 | PASS |
| UPI | 2023-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-03 | YoY (%) | 60.67 | 60.67 | 0.00 | PASS |
| UPI | 2023-03 | Peak month | 2023-03 | 2023-03 | — | PASS |
| UPI | 2023-03 | Peak volume (crore) | 868.53 | 868.53 | 0.00 | PASS |
| UPI | 2023-03 | Average daily transactions (crore) | 28.02 | 28.02 | 0.00 | PASS |
| UPI | 2023-03 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2023-03 | Rolling three-month average (crore) | 808.57 | 808.57 | 0.00 | PASS |
| UPI | 2023-03 | Heatmap MoM (%) | 15.27 | 15.27 | 0.00 | PASS |
| UPI | 2023-03 | Heatmap YoY (%) | 60.67 | 60.67 | 0.00 | PASS |
| UPI | 2023-04 | MoM (%) | 2.05 | 2.05 | 0.00 | PASS |
| UPI | 2023-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-04 | YoY (%) | 58.75 | 58.75 | 0.00 | PASS |
| UPI | 2023-04 | Peak month | 2023-04 | 2023-04 | — | PASS |
| UPI | 2023-04 | Peak volume (crore) | 886.33 | 886.33 | 0.00 | PASS |
| UPI | 2023-04 | Average daily transactions (crore) | 29.54 | 29.54 | 0.00 | PASS |
| UPI | 2023-04 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2023-04 | Rolling three-month average (crore) | 836.11 | 836.11 | 0.00 | PASS |
| UPI | 2023-04 | Heatmap MoM (%) | 2.05 | 2.05 | 0.00 | PASS |
| UPI | 2023-04 | Heatmap YoY (%) | 58.75 | 58.75 | 0.00 | PASS |
| UPI | 2023-05 | MoM (%) | 6.23 | 6.23 | 0.00 | PASS |
| UPI | 2023-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-05 | YoY (%) | 58.10 | 58.10 | 0.00 | PASS |
| UPI | 2023-05 | Peak month | 2023-05 | 2023-05 | — | PASS |
| UPI | 2023-05 | Peak volume (crore) | 941.52 | 941.52 | 0.00 | PASS |
| UPI | 2023-05 | Average daily transactions (crore) | 30.37 | 30.37 | 0.00 | PASS |
| UPI | 2023-05 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2023-05 | Rolling three-month average (crore) | 898.79 | 898.79 | 0.00 | PASS |
| UPI | 2023-05 | Heatmap MoM (%) | 6.23 | 6.23 | 0.00 | PASS |
| UPI | 2023-05 | Heatmap YoY (%) | 58.10 | 58.10 | 0.00 | PASS |
| UPI | 2023-06 | MoM (%) | -0.85 | -0.85 | 0.00 | PASS |
| UPI | 2023-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-06 | YoY (%) | 59.23 | 59.23 | 0.00 | PASS |
| UPI | 2023-06 | Peak month | 2023-06 | 2023-06 | — | PASS |
| UPI | 2023-06 | Peak volume (crore) | 933.51 | 933.51 | 0.00 | PASS |
| UPI | 2023-06 | Average daily transactions (crore) | 31.12 | 31.12 | 0.00 | PASS |
| UPI | 2023-06 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2023-06 | Rolling three-month average (crore) | 920.45 | 920.45 | 0.00 | PASS |
| UPI | 2023-06 | Heatmap MoM (%) | -0.85 | -0.85 | 0.00 | PASS |
| UPI | 2023-06 | Heatmap YoY (%) | 59.23 | 59.23 | 0.00 | PASS |
| UPI | 2023-07 | MoM (%) | 6.74 | 6.74 | 0.00 | PASS |
| UPI | 2023-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-07 | YoY (%) | 58.46 | 58.46 | 0.00 | PASS |
| UPI | 2023-07 | Peak month | 2023-07 | 2023-07 | — | PASS |
| UPI | 2023-07 | Peak volume (crore) | 996.46 | 996.46 | 0.00 | PASS |
| UPI | 2023-07 | Average daily transactions (crore) | 32.14 | 32.14 | 0.00 | PASS |
| UPI | 2023-07 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2023-07 | Rolling three-month average (crore) | 957.16 | 957.16 | 0.00 | PASS |
| UPI | 2023-07 | Heatmap MoM (%) | 6.74 | 6.74 | 0.00 | PASS |
| UPI | 2023-07 | Heatmap YoY (%) | 58.46 | 58.46 | 0.00 | PASS |
| UPI | 2023-08 | MoM (%) | 6.24 | 6.24 | 0.00 | PASS |
| UPI | 2023-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-08 | YoY (%) | 60.89 | 60.89 | 0.00 | PASS |
| UPI | 2023-08 | Peak month | 2023-08 | 2023-08 | — | PASS |
| UPI | 2023-08 | Peak volume (crore) | 1058.60 | 1058.60 | 0.00 | PASS |
| UPI | 2023-08 | Average daily transactions (crore) | 34.15 | 34.15 | 0.00 | PASS |
| UPI | 2023-08 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2023-08 | Rolling three-month average (crore) | 996.19 | 996.19 | 0.00 | PASS |
| UPI | 2023-08 | Heatmap MoM (%) | 6.24 | 6.24 | 0.00 | PASS |
| UPI | 2023-08 | Heatmap YoY (%) | 60.89 | 60.89 | 0.00 | PASS |
| UPI | 2023-09 | MoM (%) | -0.29 | -0.29 | 0.00 | PASS |
| UPI | 2023-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-09 | YoY (%) | 55.67 | 55.67 | 0.00 | PASS |
| UPI | 2023-09 | Peak month | 2023-09 | 2023-09 | — | PASS |
| UPI | 2023-09 | Peak volume (crore) | 1055.57 | 1055.57 | 0.00 | PASS |
| UPI | 2023-09 | Average daily transactions (crore) | 35.19 | 35.19 | 0.00 | PASS |
| UPI | 2023-09 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2023-09 | Rolling three-month average (crore) | 1036.88 | 1036.88 | 0.00 | PASS |
| UPI | 2023-09 | Heatmap MoM (%) | -0.29 | -0.29 | 0.00 | PASS |
| UPI | 2023-09 | Heatmap YoY (%) | 55.67 | 55.67 | 0.00 | PASS |
| UPI | 2023-10 | MoM (%) | 8.08 | 8.08 | 0.00 | PASS |
| UPI | 2023-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-10 | YoY (%) | 56.17 | 56.17 | 0.00 | PASS |
| UPI | 2023-10 | Peak month | 2023-10 | 2023-10 | — | PASS |
| UPI | 2023-10 | Peak volume (crore) | 1140.88 | 1140.88 | 0.00 | PASS |
| UPI | 2023-10 | Average daily transactions (crore) | 36.80 | 36.80 | 0.00 | PASS |
| UPI | 2023-10 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2023-10 | Rolling three-month average (crore) | 1085.02 | 1085.02 | 0.00 | PASS |
| UPI | 2023-10 | Heatmap MoM (%) | 8.08 | 8.08 | 0.00 | PASS |
| UPI | 2023-10 | Heatmap YoY (%) | 56.17 | 56.17 | 0.00 | PASS |
| UPI | 2023-11 | MoM (%) | -1.52 | -1.52 | 0.00 | PASS |
| UPI | 2023-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-11 | YoY (%) | 53.71 | 53.71 | 0.00 | PASS |
| UPI | 2023-11 | Peak month | 2023-11 | 2023-11 | — | PASS |
| UPI | 2023-11 | Peak volume (crore) | 1123.53 | 1123.53 | 0.00 | PASS |
| UPI | 2023-11 | Average daily transactions (crore) | 37.45 | 37.45 | 0.00 | PASS |
| UPI | 2023-11 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2023-11 | Rolling three-month average (crore) | 1106.66 | 1106.66 | 0.00 | PASS |
| UPI | 2023-11 | Heatmap MoM (%) | -1.52 | -1.52 | 0.00 | PASS |
| UPI | 2023-11 | Heatmap YoY (%) | 53.71 | 53.71 | 0.00 | PASS |
| UPI | 2023-12 | MoM (%) | 6.99 | 6.99 | 0.00 | PASS |
| UPI | 2023-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2023-12 | YoY (%) | 53.53 | 53.53 | 0.00 | PASS |
| UPI | 2023-12 | Peak month | 2023-12 | 2023-12 | — | PASS |
| UPI | 2023-12 | Peak volume (crore) | 1202.02 | 1202.02 | 0.00 | PASS |
| UPI | 2023-12 | Average daily transactions (crore) | 38.77 | 38.77 | 0.00 | PASS |
| UPI | 2023-12 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2023-12 | Rolling three-month average (crore) | 1155.48 | 1155.48 | 0.00 | PASS |
| UPI | 2023-12 | Heatmap MoM (%) | 6.99 | 6.99 | 0.00 | PASS |
| UPI | 2023-12 | Heatmap YoY (%) | 53.53 | 53.53 | 0.00 | PASS |
| UPI | 2024-01 | MoM (%) | 1.52 | 1.52 | 0.00 | PASS |
| UPI | 2024-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-01 | YoY (%) | 51.84 | 51.84 | 0.00 | PASS |
| UPI | 2024-01 | Peak month | 2024-01 | 2024-01 | — | PASS |
| UPI | 2024-01 | Peak volume (crore) | 1220.30 | 1220.30 | 0.00 | PASS |
| UPI | 2024-01 | Average daily transactions (crore) | 39.36 | 39.36 | 0.00 | PASS |
| UPI | 2024-01 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2024-01 | Rolling three-month average (crore) | 1181.95 | 1181.95 | 0.00 | PASS |
| UPI | 2024-01 | Heatmap MoM (%) | 1.52 | 1.52 | 0.00 | PASS |
| UPI | 2024-01 | Heatmap YoY (%) | 51.84 | 51.84 | 0.00 | PASS |
| UPI | 2024-02 | MoM (%) | -0.82 | -0.82 | 0.00 | PASS |
| UPI | 2024-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-02 | YoY (%) | 60.62 | 60.62 | 0.00 | PASS |
| UPI | 2024-02 | Peak month | 2024-02 | 2024-02 | — | PASS |
| UPI | 2024-02 | Peak volume (crore) | 1210.27 | 1210.27 | 0.00 | PASS |
| UPI | 2024-02 | Average daily transactions (crore) | 41.73 | 41.73 | 0.00 | PASS |
| UPI | 2024-02 | Calendar days | 29 | 29 | 0 | PASS |
| UPI | 2024-02 | Rolling three-month average (crore) | 1210.86 | 1210.86 | 0.00 | PASS |
| UPI | 2024-02 | Heatmap MoM (%) | -0.82 | -0.82 | 0.00 | PASS |
| UPI | 2024-02 | Heatmap YoY (%) | 60.62 | 60.62 | 0.00 | PASS |
| UPI | 2024-03 | MoM (%) | 11.05 | 11.05 | 0.00 | PASS |
| UPI | 2024-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-03 | YoY (%) | 54.74 | 54.74 | 0.00 | PASS |
| UPI | 2024-03 | Peak month | 2024-03 | 2024-03 | — | PASS |
| UPI | 2024-03 | Peak volume (crore) | 1344.00 | 1344.00 | 0.00 | PASS |
| UPI | 2024-03 | Average daily transactions (crore) | 43.35 | 43.35 | 0.00 | PASS |
| UPI | 2024-03 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2024-03 | Rolling three-month average (crore) | 1258.19 | 1258.19 | 0.00 | PASS |
| UPI | 2024-03 | Heatmap MoM (%) | 11.05 | 11.05 | 0.00 | PASS |
| UPI | 2024-03 | Heatmap YoY (%) | 54.74 | 54.74 | 0.00 | PASS |
| UPI | 2024-04 | MoM (%) | -1.01 | -1.01 | 0.00 | PASS |
| UPI | 2024-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-04 | YoY (%) | 50.10 | 50.10 | 0.00 | PASS |
| UPI | 2024-04 | Peak month | 2024-04 | 2024-04 | — | PASS |
| UPI | 2024-04 | Peak volume (crore) | 1330.40 | 1330.40 | 0.00 | PASS |
| UPI | 2024-04 | Average daily transactions (crore) | 44.35 | 44.35 | 0.00 | PASS |
| UPI | 2024-04 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2024-04 | Rolling three-month average (crore) | 1294.89 | 1294.89 | 0.00 | PASS |
| UPI | 2024-04 | Heatmap MoM (%) | -1.01 | -1.01 | 0.00 | PASS |
| UPI | 2024-04 | Heatmap YoY (%) | 50.10 | 50.10 | 0.00 | PASS |
| UPI | 2024-05 | MoM (%) | 5.50 | 5.50 | 0.00 | PASS |
| UPI | 2024-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-05 | YoY (%) | 49.08 | 49.08 | 0.00 | PASS |
| UPI | 2024-05 | Peak month | 2024-05 | 2024-05 | — | PASS |
| UPI | 2024-05 | Peak volume (crore) | 1403.58 | 1403.58 | 0.00 | PASS |
| UPI | 2024-05 | Average daily transactions (crore) | 45.28 | 45.28 | 0.00 | PASS |
| UPI | 2024-05 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2024-05 | Rolling three-month average (crore) | 1359.33 | 1359.33 | 0.00 | PASS |
| UPI | 2024-05 | Heatmap MoM (%) | 5.50 | 5.50 | 0.00 | PASS |
| UPI | 2024-05 | Heatmap YoY (%) | 49.08 | 49.08 | 0.00 | PASS |
| UPI | 2024-06 | MoM (%) | -1.07 | -1.07 | 0.00 | PASS |
| UPI | 2024-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-06 | YoY (%) | 48.74 | 48.74 | 0.00 | PASS |
| UPI | 2024-06 | Peak month | 2024-06 | 2024-06 | — | PASS |
| UPI | 2024-06 | Peak volume (crore) | 1388.51 | 1388.51 | 0.00 | PASS |
| UPI | 2024-06 | Average daily transactions (crore) | 46.28 | 46.28 | 0.00 | PASS |
| UPI | 2024-06 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2024-06 | Rolling three-month average (crore) | 1374.17 | 1374.17 | 0.00 | PASS |
| UPI | 2024-06 | Heatmap MoM (%) | -1.07 | -1.07 | 0.00 | PASS |
| UPI | 2024-06 | Heatmap YoY (%) | 48.74 | 48.74 | 0.00 | PASS |
| UPI | 2024-07 | MoM (%) | 3.96 | 3.96 | 0.00 | PASS |
| UPI | 2024-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-07 | YoY (%) | 44.87 | 44.87 | 0.00 | PASS |
| UPI | 2024-07 | Peak month | 2024-07 | 2024-07 | — | PASS |
| UPI | 2024-07 | Peak volume (crore) | 1443.56 | 1443.56 | 0.00 | PASS |
| UPI | 2024-07 | Average daily transactions (crore) | 46.57 | 46.57 | 0.00 | PASS |
| UPI | 2024-07 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2024-07 | Rolling three-month average (crore) | 1411.88 | 1411.88 | 0.00 | PASS |
| UPI | 2024-07 | Heatmap MoM (%) | 3.96 | 3.96 | 0.00 | PASS |
| UPI | 2024-07 | Heatmap YoY (%) | 44.87 | 44.87 | 0.00 | PASS |
| UPI | 2024-08 | MoM (%) | 3.65 | 3.65 | 0.00 | PASS |
| UPI | 2024-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-08 | YoY (%) | 41.35 | 41.35 | 0.00 | PASS |
| UPI | 2024-08 | Peak month | 2024-08 | 2024-08 | — | PASS |
| UPI | 2024-08 | Peak volume (crore) | 1496.31 | 1496.31 | 0.00 | PASS |
| UPI | 2024-08 | Average daily transactions (crore) | 48.27 | 48.27 | 0.00 | PASS |
| UPI | 2024-08 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2024-08 | Rolling three-month average (crore) | 1442.79 | 1442.79 | 0.00 | PASS |
| UPI | 2024-08 | Heatmap MoM (%) | 3.65 | 3.65 | 0.00 | PASS |
| UPI | 2024-08 | Heatmap YoY (%) | 41.35 | 41.35 | 0.00 | PASS |
| UPI | 2024-09 | MoM (%) | 0.53 | 0.53 | 0.00 | PASS |
| UPI | 2024-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-09 | YoY (%) | 42.50 | 42.50 | 0.00 | PASS |
| UPI | 2024-09 | Peak month | 2024-09 | 2024-09 | — | PASS |
| UPI | 2024-09 | Peak volume (crore) | 1504.18 | 1504.18 | 0.00 | PASS |
| UPI | 2024-09 | Average daily transactions (crore) | 50.14 | 50.14 | 0.00 | PASS |
| UPI | 2024-09 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2024-09 | Rolling three-month average (crore) | 1481.35 | 1481.35 | 0.00 | PASS |
| UPI | 2024-09 | Heatmap MoM (%) | 0.53 | 0.53 | 0.00 | PASS |
| UPI | 2024-09 | Heatmap YoY (%) | 42.50 | 42.50 | 0.00 | PASS |
| UPI | 2024-10 | MoM (%) | 10.26 | 10.26 | 0.00 | PASS |
| UPI | 2024-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-10 | YoY (%) | 45.37 | 45.37 | 0.00 | PASS |
| UPI | 2024-10 | Peak month | 2024-10 | 2024-10 | — | PASS |
| UPI | 2024-10 | Peak volume (crore) | 1658.50 | 1658.50 | 0.00 | PASS |
| UPI | 2024-10 | Average daily transactions (crore) | 53.50 | 53.50 | 0.00 | PASS |
| UPI | 2024-10 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2024-10 | Rolling three-month average (crore) | 1552.99 | 1552.99 | 0.00 | PASS |
| UPI | 2024-10 | Heatmap MoM (%) | 10.26 | 10.26 | 0.00 | PASS |
| UPI | 2024-10 | Heatmap YoY (%) | 45.37 | 45.37 | 0.00 | PASS |
| UPI | 2024-11 | MoM (%) | -6.65 | -6.65 | 0.00 | PASS |
| UPI | 2024-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-11 | YoY (%) | 37.80 | 37.80 | 0.00 | PASS |
| UPI | 2024-11 | Peak month | 2024-11 | 2024-11 | — | PASS |
| UPI | 2024-11 | Peak volume (crore) | 1548.20 | 1548.20 | 0.00 | PASS |
| UPI | 2024-11 | Average daily transactions (crore) | 51.61 | 51.61 | 0.00 | PASS |
| UPI | 2024-11 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2024-11 | Rolling three-month average (crore) | 1570.29 | 1570.29 | 0.00 | PASS |
| UPI | 2024-11 | Heatmap MoM (%) | -6.65 | -6.65 | 0.00 | PASS |
| UPI | 2024-11 | Heatmap YoY (%) | 37.80 | 37.80 | 0.00 | PASS |
| UPI | 2024-12 | MoM (%) | 8.06 | 8.06 | 0.00 | PASS |
| UPI | 2024-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2024-12 | YoY (%) | 39.18 | 39.18 | 0.00 | PASS |
| UPI | 2024-12 | Peak month | 2024-12 | 2024-12 | — | PASS |
| UPI | 2024-12 | Peak volume (crore) | 1673.00 | 1673.00 | 0.00 | PASS |
| UPI | 2024-12 | Average daily transactions (crore) | 53.97 | 53.97 | 0.00 | PASS |
| UPI | 2024-12 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2024-12 | Rolling three-month average (crore) | 1626.57 | 1626.57 | 0.00 | PASS |
| UPI | 2024-12 | Heatmap MoM (%) | 8.06 | 8.06 | 0.00 | PASS |
| UPI | 2024-12 | Heatmap YoY (%) | 39.18 | 39.18 | 0.00 | PASS |
| UPI | 2025-01 | MoM (%) | 1.59 | 1.59 | 0.00 | PASS |
| UPI | 2025-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-01 | YoY (%) | 39.28 | 39.28 | 0.00 | PASS |
| UPI | 2025-01 | Peak month | 2025-01 | 2025-01 | — | PASS |
| UPI | 2025-01 | Peak volume (crore) | 1699.60 | 1699.60 | 0.00 | PASS |
| UPI | 2025-01 | Average daily transactions (crore) | 54.83 | 54.83 | 0.00 | PASS |
| UPI | 2025-01 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2025-01 | Rolling three-month average (crore) | 1640.27 | 1640.27 | 0.00 | PASS |
| UPI | 2025-01 | Heatmap MoM (%) | 1.59 | 1.59 | 0.00 | PASS |
| UPI | 2025-01 | Heatmap YoY (%) | 39.28 | 39.28 | 0.00 | PASS |
| UPI | 2025-02 | MoM (%) | -5.24 | -5.24 | 0.00 | PASS |
| UPI | 2025-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-02 | YoY (%) | 33.08 | 33.08 | 0.00 | PASS |
| UPI | 2025-02 | Peak month | 2025-02 | 2025-02 | — | PASS |
| UPI | 2025-02 | Peak volume (crore) | 1610.62 | 1610.62 | 0.00 | PASS |
| UPI | 2025-02 | Average daily transactions (crore) | 57.52 | 57.52 | 0.00 | PASS |
| UPI | 2025-02 | Calendar days | 28 | 28 | 0 | PASS |
| UPI | 2025-02 | Rolling three-month average (crore) | 1661.07 | 1661.07 | 0.00 | PASS |
| UPI | 2025-02 | Heatmap MoM (%) | -5.24 | -5.24 | 0.00 | PASS |
| UPI | 2025-02 | Heatmap YoY (%) | 33.08 | 33.08 | 0.00 | PASS |
| UPI | 2025-03 | MoM (%) | 13.63 | 13.63 | 0.00 | PASS |
| UPI | 2025-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-03 | YoY (%) | 36.17 | 36.17 | 0.00 | PASS |
| UPI | 2025-03 | Peak month | 2025-03 | 2025-03 | — | PASS |
| UPI | 2025-03 | Peak volume (crore) | 1830.15 | 1830.15 | 0.00 | PASS |
| UPI | 2025-03 | Average daily transactions (crore) | 59.04 | 59.04 | 0.00 | PASS |
| UPI | 2025-03 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2025-03 | Rolling three-month average (crore) | 1713.46 | 1713.46 | 0.00 | PASS |
| UPI | 2025-03 | Heatmap MoM (%) | 13.63 | 13.63 | 0.00 | PASS |
| UPI | 2025-03 | Heatmap YoY (%) | 36.17 | 36.17 | 0.00 | PASS |
| UPI | 2025-04 | MoM (%) | -2.23 | -2.23 | 0.00 | PASS |
| UPI | 2025-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-04 | YoY (%) | 34.50 | 34.50 | 0.00 | PASS |
| UPI | 2025-04 | Peak month | 2025-04 | 2025-04 | — | PASS |
| UPI | 2025-04 | Peak volume (crore) | 1789.34 | 1789.34 | 0.00 | PASS |
| UPI | 2025-04 | Average daily transactions (crore) | 59.64 | 59.64 | 0.00 | PASS |
| UPI | 2025-04 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2025-04 | Rolling three-month average (crore) | 1743.37 | 1743.37 | 0.00 | PASS |
| UPI | 2025-04 | Heatmap MoM (%) | -2.23 | -2.23 | 0.00 | PASS |
| UPI | 2025-04 | Heatmap YoY (%) | 34.50 | 34.50 | 0.00 | PASS |
| UPI | 2025-05 | MoM (%) | 4.38 | 4.38 | 0.00 | PASS |
| UPI | 2025-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-05 | YoY (%) | 33.07 | 33.07 | 0.00 | PASS |
| UPI | 2025-05 | Peak month | 2025-05 | 2025-05 | — | PASS |
| UPI | 2025-05 | Peak volume (crore) | 1867.75 | 1867.75 | 0.00 | PASS |
| UPI | 2025-05 | Average daily transactions (crore) | 60.25 | 60.25 | 0.00 | PASS |
| UPI | 2025-05 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2025-05 | Rolling three-month average (crore) | 1829.08 | 1829.08 | 0.00 | PASS |
| UPI | 2025-05 | Heatmap MoM (%) | 4.38 | 4.38 | 0.00 | PASS |
| UPI | 2025-05 | Heatmap YoY (%) | 33.07 | 33.07 | 0.00 | PASS |
| UPI | 2025-06 | MoM (%) | -1.51 | -1.51 | 0.00 | PASS |
| UPI | 2025-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-06 | YoY (%) | 32.48 | 32.48 | 0.00 | PASS |
| UPI | 2025-06 | Peak month | 2025-06 | 2025-06 | — | PASS |
| UPI | 2025-06 | Peak volume (crore) | 1839.50 | 1839.50 | 0.00 | PASS |
| UPI | 2025-06 | Average daily transactions (crore) | 61.32 | 61.32 | 0.00 | PASS |
| UPI | 2025-06 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2025-06 | Rolling three-month average (crore) | 1832.20 | 1832.20 | 0.00 | PASS |
| UPI | 2025-06 | Heatmap MoM (%) | -1.51 | -1.51 | 0.00 | PASS |
| UPI | 2025-06 | Heatmap YoY (%) | 32.48 | 32.48 | 0.00 | PASS |
| UPI | 2025-07 | MoM (%) | 5.83 | 5.83 | 0.00 | PASS |
| UPI | 2025-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-07 | YoY (%) | 34.86 | 34.86 | 0.00 | PASS |
| UPI | 2025-07 | Peak month | 2025-07 | 2025-07 | — | PASS |
| UPI | 2025-07 | Peak volume (crore) | 1946.80 | 1946.80 | 0.00 | PASS |
| UPI | 2025-07 | Average daily transactions (crore) | 62.80 | 62.80 | 0.00 | PASS |
| UPI | 2025-07 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2025-07 | Rolling three-month average (crore) | 1884.68 | 1884.68 | 0.00 | PASS |
| UPI | 2025-07 | Heatmap MoM (%) | 5.83 | 5.83 | 0.00 | PASS |
| UPI | 2025-07 | Heatmap YoY (%) | 34.86 | 34.86 | 0.00 | PASS |
| UPI | 2025-08 | MoM (%) | 2.78 | 2.78 | 0.00 | PASS |
| UPI | 2025-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-08 | YoY (%) | 33.72 | 33.72 | 0.00 | PASS |
| UPI | 2025-08 | Peak month | 2025-08 | 2025-08 | — | PASS |
| UPI | 2025-08 | Peak volume (crore) | 2000.83 | 2000.83 | 0.00 | PASS |
| UPI | 2025-08 | Average daily transactions (crore) | 64.54 | 64.54 | 0.00 | PASS |
| UPI | 2025-08 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2025-08 | Rolling three-month average (crore) | 1929.04 | 1929.04 | 0.00 | PASS |
| UPI | 2025-08 | Heatmap MoM (%) | 2.78 | 2.78 | 0.00 | PASS |
| UPI | 2025-08 | Heatmap YoY (%) | 33.72 | 33.72 | 0.00 | PASS |
| UPI | 2025-09 | MoM (%) | -1.87 | -1.87 | 0.00 | PASS |
| UPI | 2025-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-09 | YoY (%) | 30.53 | 30.53 | 0.00 | PASS |
| UPI | 2025-09 | Peak month | 2025-09 | 2025-09 | — | PASS |
| UPI | 2025-09 | Peak volume (crore) | 1963.34 | 1963.34 | 0.00 | PASS |
| UPI | 2025-09 | Average daily transactions (crore) | 65.44 | 65.44 | 0.00 | PASS |
| UPI | 2025-09 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2025-09 | Rolling three-month average (crore) | 1970.32 | 1970.32 | 0.00 | PASS |
| UPI | 2025-09 | Heatmap MoM (%) | -1.87 | -1.87 | 0.00 | PASS |
| UPI | 2025-09 | Heatmap YoY (%) | 30.53 | 30.53 | 0.00 | PASS |
| UPI | 2025-10 | MoM (%) | 5.44 | 5.44 | 0.00 | PASS |
| UPI | 2025-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-10 | YoY (%) | 24.82 | 24.82 | 0.00 | PASS |
| UPI | 2025-10 | Peak month | 2025-10 | 2025-10 | — | PASS |
| UPI | 2025-10 | Peak volume (crore) | 2070.09 | 2070.09 | 0.00 | PASS |
| UPI | 2025-10 | Average daily transactions (crore) | 66.78 | 66.78 | 0.00 | PASS |
| UPI | 2025-10 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2025-10 | Rolling three-month average (crore) | 2011.42 | 2011.42 | 0.00 | PASS |
| UPI | 2025-10 | Heatmap MoM (%) | 5.44 | 5.44 | 0.00 | PASS |
| UPI | 2025-10 | Heatmap YoY (%) | 24.82 | 24.82 | 0.00 | PASS |
| UPI | 2025-11 | MoM (%) | -1.13 | -1.13 | 0.00 | PASS |
| UPI | 2025-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-11 | YoY (%) | 32.20 | 32.20 | 0.00 | PASS |
| UPI | 2025-11 | Peak month | 2025-11 | 2025-11 | — | PASS |
| UPI | 2025-11 | Peak volume (crore) | 2046.70 | 2046.70 | 0.00 | PASS |
| UPI | 2025-11 | Average daily transactions (crore) | 68.22 | 68.22 | 0.00 | PASS |
| UPI | 2025-11 | Calendar days | 30 | 30 | 0 | PASS |
| UPI | 2025-11 | Rolling three-month average (crore) | 2026.71 | 2026.71 | 0.00 | PASS |
| UPI | 2025-11 | Heatmap MoM (%) | -1.13 | -1.13 | 0.00 | PASS |
| UPI | 2025-11 | Heatmap YoY (%) | 32.20 | 32.20 | 0.00 | PASS |
| UPI | 2025-12 | MoM (%) | 5.71 | 5.71 | 0.00 | PASS |
| UPI | 2025-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2025-12 | YoY (%) | 29.32 | 29.32 | 0.00 | PASS |
| UPI | 2025-12 | Peak month | 2025-12 | 2025-12 | — | PASS |
| UPI | 2025-12 | Peak volume (crore) | 2163.47 | 2163.47 | 0.00 | PASS |
| UPI | 2025-12 | Average daily transactions (crore) | 69.79 | 69.79 | 0.00 | PASS |
| UPI | 2025-12 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2025-12 | Rolling three-month average (crore) | 2093.42 | 2093.42 | 0.00 | PASS |
| UPI | 2025-12 | Heatmap MoM (%) | 5.71 | 5.71 | 0.00 | PASS |
| UPI | 2025-12 | Heatmap YoY (%) | 29.32 | 29.32 | 0.00 | PASS |
| UPI | 2026-01 | MoM (%) | 0.32 | 0.32 | 0.00 | PASS |
| UPI | 2026-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2026-01 | YoY (%) | 27.70 | 27.70 | 0.00 | PASS |
| UPI | 2026-01 | Peak month | 2026-01 | 2026-01 | — | PASS |
| UPI | 2026-01 | Peak volume (crore) | 2170.34 | 2170.34 | 0.00 | PASS |
| UPI | 2026-01 | Average daily transactions (crore) | 70.01 | 70.01 | 0.00 | PASS |
| UPI | 2026-01 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2026-01 | Rolling three-month average (crore) | 2126.84 | 2126.84 | 0.00 | PASS |
| UPI | 2026-01 | Heatmap MoM (%) | 0.32 | 0.32 | 0.00 | PASS |
| UPI | 2026-01 | Heatmap YoY (%) | 27.70 | 27.70 | 0.00 | PASS |
| UPI | 2026-02 | MoM (%) | -6.03 | -6.03 | 0.00 | PASS |
| UPI | 2026-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2026-02 | YoY (%) | 26.62 | 26.62 | 0.00 | PASS |
| UPI | 2026-02 | Peak month | 2026-02 | 2026-02 | — | PASS |
| UPI | 2026-02 | Peak volume (crore) | 2039.42 | 2039.42 | 0.00 | PASS |
| UPI | 2026-02 | Average daily transactions (crore) | 72.84 | 72.84 | 0.00 | PASS |
| UPI | 2026-02 | Calendar days | 28 | 28 | 0 | PASS |
| UPI | 2026-02 | Rolling three-month average (crore) | 2124.41 | 2124.41 | 0.00 | PASS |
| UPI | 2026-02 | Heatmap MoM (%) | -6.03 | -6.03 | 0.00 | PASS |
| UPI | 2026-02 | Heatmap YoY (%) | 26.62 | 26.62 | 0.00 | PASS |
| UPI | 2026-03 | MoM (%) | 11.02 | 11.02 | 0.00 | PASS |
| UPI | 2026-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| UPI | 2026-03 | YoY (%) | 23.71 | 23.71 | 0.00 | PASS |
| UPI | 2026-03 | Peak month | 2026-03 | 2026-03 | — | PASS |
| UPI | 2026-03 | Peak volume (crore) | 2264.11 | 2264.11 | 0.00 | PASS |
| UPI | 2026-03 | Average daily transactions (crore) | 73.04 | 73.04 | 0.00 | PASS |
| UPI | 2026-03 | Calendar days | 31 | 31 | 0 | PASS |
| UPI | 2026-03 | Rolling three-month average (crore) | 2157.96 | 2157.96 | 0.00 | PASS |
| UPI | 2026-03 | Heatmap MoM (%) | 11.02 | 11.02 | 0.00 | PASS |
| UPI | 2026-03 | Heatmap YoY (%) | 23.71 | 23.71 | 0.00 | PASS |
| IMPS | FULL | MoM (%) | 8.80 | 8.80 | 0.00 | PASS |
| IMPS | FULL | Financial-year CAGR (%) | 1.49 | 1.49 | 0.00 | PASS |
| IMPS | FULL | YoY (%) | -12.12 | -12.12 | 0.00 | PASS |
| IMPS | FULL | Peak month | 2024-03 | 2024-03 | — | PASS |
| IMPS | FULL | Peak volume (crore) | 58.06 | 58.06 | 0.00 | PASS |
| IMPS | FULL | Average daily transactions (crore) | 1.47 | 1.47 | 0.00 | PASS |
| IMPS | FULL | Calendar days | 1826 | 1826 | 0 | PASS |
| IMPS | FULL | Seasonality 01 mean volume (crore) | 44.83 | 44.83 | 0.00 | PASS |
| IMPS | FULL | Seasonality 02 mean volume (crore) | 42.89 | 42.89 | 0.00 | PASS |
| IMPS | FULL | Seasonality 03 mean volume (crore) | 47.94 | 47.94 | 0.00 | PASS |
| IMPS | FULL | Seasonality 04 mean volume (crore) | 45.80 | 45.80 | 0.00 | PASS |
| IMPS | FULL | Seasonality 05 mean volume (crore) | 45.72 | 45.72 | 0.00 | PASS |
| IMPS | FULL | Seasonality 06 mean volume (crore) | 43.85 | 43.85 | 0.00 | PASS |
| IMPS | FULL | Seasonality 07 mean volume (crore) | 45.46 | 45.46 | 0.00 | PASS |
| IMPS | FULL | Seasonality 08 mean volume (crore) | 45.33 | 45.33 | 0.00 | PASS |
| IMPS | FULL | Seasonality 09 mean volume (crore) | 42.90 | 42.90 | 0.00 | PASS |
| IMPS | FULL | Seasonality 10 mean volume (crore) | 45.53 | 45.53 | 0.00 | PASS |
| IMPS | FULL | Seasonality 11 mean volume (crore) | 42.50 | 42.50 | 0.00 | PASS |
| IMPS | FULL | Seasonality 12 mean volume (crore) | 44.97 | 44.97 | 0.00 | PASS |
| IMPS | FY2021-22 | MoM (%) | 16.88 | 16.88 | 0.00 | PASS |
| IMPS | FY2021-22 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | FY2021-22 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | FY2021-22 | Peak month | 2022-03 | 2022-03 | — | PASS |
| IMPS | FY2021-22 | Peak volume (crore) | 49.20 | 49.20 | 0.00 | PASS |
| IMPS | FY2021-22 | Average daily transactions (crore) | 1.28 | 1.28 | 0.00 | PASS |
| IMPS | FY2021-22 | Calendar days | 365 | 365 | 0 | PASS |
| IMPS | FY2021-22 | Seasonality 01 mean volume (crore) | 44.02 | 44.02 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 02 mean volume (crore) | 42.09 | 42.09 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 03 mean volume (crore) | 49.20 | 49.20 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 04 mean volume (crore) | 32.30 | 32.30 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 05 mean volume (crore) | 27.98 | 27.98 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 06 mean volume (crore) | 30.38 | 30.38 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 07 mean volume (crore) | 34.98 | 34.98 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 08 mean volume (crore) | 37.97 | 37.97 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 09 mean volume (crore) | 38.49 | 38.49 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 10 mean volume (crore) | 43.07 | 43.07 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 11 mean volume (crore) | 41.21 | 41.21 | 0.00 | PASS |
| IMPS | FY2021-22 | Seasonality 12 mean volume (crore) | 44.30 | 44.30 | 0.00 | PASS |
| IMPS | FY2022-23 | MoM (%) | 11.00 | 11.00 | 0.00 | PASS |
| IMPS | FY2022-23 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | FY2022-23 | YoY (%) | 21.33 | 21.33 | 0.00 | PASS |
| IMPS | FY2022-23 | Peak month | 2023-03 | 2023-03 | — | PASS |
| IMPS | FY2022-23 | Peak volume (crore) | 49.71 | 49.71 | 0.00 | PASS |
| IMPS | FY2022-23 | Average daily transactions (crore) | 1.55 | 1.55 | 0.00 | PASS |
| IMPS | FY2022-23 | Calendar days | 365 | 365 | 0 | PASS |
| IMPS | FY2022-23 | Seasonality 01 mean volume (crore) | 47.45 | 47.45 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 02 mean volume (crore) | 44.78 | 44.78 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 03 mean volume (crore) | 49.71 | 49.71 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 04 mean volume (crore) | 47.16 | 47.16 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 05 mean volume (crore) | 48.48 | 48.48 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 06 mean volume (crore) | 45.57 | 45.57 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 07 mean volume (crore) | 46.08 | 46.08 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 08 mean volume (crore) | 46.69 | 46.69 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 09 mean volume (crore) | 46.27 | 46.27 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 10 mean volume (crore) | 48.25 | 48.25 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 11 mean volume (crore) | 46.35 | 46.35 | 0.00 | PASS |
| IMPS | FY2022-23 | Seasonality 12 mean volume (crore) | 48.58 | 48.58 | 0.00 | PASS |
| IMPS | FY2023-24 | MoM (%) | 8.61 | 8.61 | 0.00 | PASS |
| IMPS | FY2023-24 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | FY2023-24 | YoY (%) | 6.19 | 6.19 | 0.00 | PASS |
| IMPS | FY2023-24 | Peak month | 2024-03 | 2024-03 | — | PASS |
| IMPS | FY2023-24 | Peak volume (crore) | 58.06 | 58.06 | 0.00 | PASS |
| IMPS | FY2023-24 | Average daily transactions (crore) | 1.64 | 1.64 | 0.00 | PASS |
| IMPS | FY2023-24 | Calendar days | 366 | 366 | 0 | PASS |
| IMPS | FY2023-24 | Seasonality 01 mean volume (crore) | 50.88 | 50.88 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 02 mean volume (crore) | 53.46 | 53.46 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 03 mean volume (crore) | 58.06 | 58.06 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 04 mean volume (crore) | 49.58 | 49.58 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 05 mean volume (crore) | 50.00 | 50.00 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 06 mean volume (crore) | 46.81 | 46.81 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 07 mean volume (crore) | 48.97 | 48.97 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 08 mean volume (crore) | 48.92 | 48.92 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 09 mean volume (crore) | 47.29 | 47.29 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 10 mean volume (crore) | 49.29 | 49.29 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 11 mean volume (crore) | 47.24 | 47.24 | 0.00 | PASS |
| IMPS | FY2023-24 | Seasonality 12 mean volume (crore) | 49.88 | 49.88 | 0.00 | PASS |
| IMPS | FY2024-25 | MoM (%) | 14.03 | 14.03 | 0.00 | PASS |
| IMPS | FY2024-25 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | FY2024-25 | YoY (%) | -6.31 | -6.31 | 0.00 | PASS |
| IMPS | FY2024-25 | Peak month | 2024-05 | 2024-05 | — | PASS |
| IMPS | FY2024-25 | Peak volume (crore) | 55.77 | 55.77 | 0.00 | PASS |
| IMPS | FY2024-25 | Average daily transactions (crore) | 1.54 | 1.54 | 0.00 | PASS |
| IMPS | FY2024-25 | Calendar days | 365 | 365 | 0 | PASS |
| IMPS | FY2024-25 | Seasonality 01 mean volume (crore) | 44.42 | 44.42 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 02 mean volume (crore) | 40.48 | 40.48 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 03 mean volume (crore) | 46.16 | 46.16 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 04 mean volume (crore) | 55.04 | 55.04 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 05 mean volume (crore) | 55.77 | 55.77 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 06 mean volume (crore) | 51.68 | 51.68 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 07 mean volume (crore) | 49.03 | 49.03 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 08 mean volume (crore) | 45.33 | 45.33 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 09 mean volume (crore) | 42.99 | 42.99 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 10 mean volume (crore) | 46.68 | 46.68 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 11 mean volume (crore) | 40.79 | 40.79 | 0.00 | PASS |
| IMPS | FY2024-25 | Seasonality 12 mean volume (crore) | 44.12 | 44.12 | 0.00 | PASS |
| IMPS | FY2025-26 | MoM (%) | 8.80 | 8.80 | 0.00 | PASS |
| IMPS | FY2025-26 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | FY2025-26 | YoY (%) | -12.12 | -12.12 | 0.00 | PASS |
| IMPS | FY2025-26 | Peak month | 2025-07 | 2025-07 | — | PASS |
| IMPS | FY2025-26 | Peak volume (crore) | 48.22 | 48.22 | 0.00 | PASS |
| IMPS | FY2025-26 | Average daily transactions (crore) | 1.35 | 1.35 | 0.00 | PASS |
| IMPS | FY2025-26 | Calendar days | 365 | 365 | 0 | PASS |
| IMPS | FY2025-26 | Seasonality 01 mean volume (crore) | 37.40 | 37.40 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 02 mean volume (crore) | 33.61 | 33.61 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 03 mean volume (crore) | 36.57 | 36.57 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 04 mean volume (crore) | 44.93 | 44.93 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 05 mean volume (crore) | 46.37 | 46.37 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 06 mean volume (crore) | 44.81 | 44.81 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 07 mean volume (crore) | 48.22 | 48.22 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 08 mean volume (crore) | 47.73 | 47.73 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 09 mean volume (crore) | 39.44 | 39.44 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 10 mean volume (crore) | 40.36 | 40.36 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 11 mean volume (crore) | 36.89 | 36.89 | 0.00 | PASS |
| IMPS | FY2025-26 | Seasonality 12 mean volume (crore) | 37.99 | 37.99 | 0.00 | PASS |
| IMPS | 2021-04 | MoM (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-04 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-04 | Peak month | 2021-04 | 2021-04 | — | PASS |
| IMPS | 2021-04 | Peak volume (crore) | 32.30 | 32.30 | 0.00 | PASS |
| IMPS | 2021-04 | Average daily transactions (crore) | 1.08 | 1.08 | 0.00 | PASS |
| IMPS | 2021-04 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2021-04 | Rolling three-month average (crore) | BLANK | BLANK | — | PASS |
| IMPS | 2021-04 | Heatmap MoM (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-04 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-05 | MoM (%) | -13.36 | -13.36 | 0.00 | PASS |
| IMPS | 2021-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-05 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-05 | Peak month | 2021-05 | 2021-05 | — | PASS |
| IMPS | 2021-05 | Peak volume (crore) | 27.98 | 27.98 | 0.00 | PASS |
| IMPS | 2021-05 | Average daily transactions (crore) | 0.90 | 0.90 | 0.00 | PASS |
| IMPS | 2021-05 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2021-05 | Rolling three-month average (crore) | BLANK | BLANK | — | PASS |
| IMPS | 2021-05 | Heatmap MoM (%) | -13.36 | -13.36 | 0.00 | PASS |
| IMPS | 2021-05 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-06 | MoM (%) | 8.56 | 8.56 | 0.00 | PASS |
| IMPS | 2021-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-06 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-06 | Peak month | 2021-06 | 2021-06 | — | PASS |
| IMPS | 2021-06 | Peak volume (crore) | 30.38 | 30.38 | 0.00 | PASS |
| IMPS | 2021-06 | Average daily transactions (crore) | 1.01 | 1.01 | 0.00 | PASS |
| IMPS | 2021-06 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2021-06 | Rolling three-month average (crore) | 30.22 | 30.22 | 0.00 | PASS |
| IMPS | 2021-06 | Heatmap MoM (%) | 8.56 | 8.56 | 0.00 | PASS |
| IMPS | 2021-06 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-07 | MoM (%) | 15.14 | 15.14 | 0.00 | PASS |
| IMPS | 2021-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-07 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-07 | Peak month | 2021-07 | 2021-07 | — | PASS |
| IMPS | 2021-07 | Peak volume (crore) | 34.98 | 34.98 | 0.00 | PASS |
| IMPS | 2021-07 | Average daily transactions (crore) | 1.13 | 1.13 | 0.00 | PASS |
| IMPS | 2021-07 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2021-07 | Rolling three-month average (crore) | 31.11 | 31.11 | 0.00 | PASS |
| IMPS | 2021-07 | Heatmap MoM (%) | 15.14 | 15.14 | 0.00 | PASS |
| IMPS | 2021-07 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-08 | MoM (%) | 8.56 | 8.56 | 0.00 | PASS |
| IMPS | 2021-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-08 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-08 | Peak month | 2021-08 | 2021-08 | — | PASS |
| IMPS | 2021-08 | Peak volume (crore) | 37.97 | 37.97 | 0.00 | PASS |
| IMPS | 2021-08 | Average daily transactions (crore) | 1.22 | 1.22 | 0.00 | PASS |
| IMPS | 2021-08 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2021-08 | Rolling three-month average (crore) | 34.44 | 34.44 | 0.00 | PASS |
| IMPS | 2021-08 | Heatmap MoM (%) | 8.56 | 8.56 | 0.00 | PASS |
| IMPS | 2021-08 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-09 | MoM (%) | 1.36 | 1.36 | 0.00 | PASS |
| IMPS | 2021-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-09 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-09 | Peak month | 2021-09 | 2021-09 | — | PASS |
| IMPS | 2021-09 | Peak volume (crore) | 38.49 | 38.49 | 0.00 | PASS |
| IMPS | 2021-09 | Average daily transactions (crore) | 1.28 | 1.28 | 0.00 | PASS |
| IMPS | 2021-09 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2021-09 | Rolling three-month average (crore) | 37.15 | 37.15 | 0.00 | PASS |
| IMPS | 2021-09 | Heatmap MoM (%) | 1.36 | 1.36 | 0.00 | PASS |
| IMPS | 2021-09 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-10 | MoM (%) | 11.90 | 11.90 | 0.00 | PASS |
| IMPS | 2021-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-10 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-10 | Peak month | 2021-10 | 2021-10 | — | PASS |
| IMPS | 2021-10 | Peak volume (crore) | 43.07 | 43.07 | 0.00 | PASS |
| IMPS | 2021-10 | Average daily transactions (crore) | 1.39 | 1.39 | 0.00 | PASS |
| IMPS | 2021-10 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2021-10 | Rolling three-month average (crore) | 39.84 | 39.84 | 0.00 | PASS |
| IMPS | 2021-10 | Heatmap MoM (%) | 11.90 | 11.90 | 0.00 | PASS |
| IMPS | 2021-10 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-11 | MoM (%) | -4.32 | -4.32 | 0.00 | PASS |
| IMPS | 2021-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-11 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-11 | Peak month | 2021-11 | 2021-11 | — | PASS |
| IMPS | 2021-11 | Peak volume (crore) | 41.21 | 41.21 | 0.00 | PASS |
| IMPS | 2021-11 | Average daily transactions (crore) | 1.37 | 1.37 | 0.00 | PASS |
| IMPS | 2021-11 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2021-11 | Rolling three-month average (crore) | 40.92 | 40.92 | 0.00 | PASS |
| IMPS | 2021-11 | Heatmap MoM (%) | -4.32 | -4.32 | 0.00 | PASS |
| IMPS | 2021-11 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-12 | MoM (%) | 7.51 | 7.51 | 0.00 | PASS |
| IMPS | 2021-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-12 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-12 | Peak month | 2021-12 | 2021-12 | — | PASS |
| IMPS | 2021-12 | Peak volume (crore) | 44.30 | 44.30 | 0.00 | PASS |
| IMPS | 2021-12 | Average daily transactions (crore) | 1.43 | 1.43 | 0.00 | PASS |
| IMPS | 2021-12 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2021-12 | Rolling three-month average (crore) | 42.86 | 42.86 | 0.00 | PASS |
| IMPS | 2021-12 | Heatmap MoM (%) | 7.51 | 7.51 | 0.00 | PASS |
| IMPS | 2021-12 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-01 | MoM (%) | -0.63 | -0.63 | 0.00 | PASS |
| IMPS | 2022-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-01 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-01 | Peak month | 2022-01 | 2022-01 | — | PASS |
| IMPS | 2022-01 | Peak volume (crore) | 44.02 | 44.02 | 0.00 | PASS |
| IMPS | 2022-01 | Average daily transactions (crore) | 1.42 | 1.42 | 0.00 | PASS |
| IMPS | 2022-01 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2022-01 | Rolling three-month average (crore) | 43.17 | 43.17 | 0.00 | PASS |
| IMPS | 2022-01 | Heatmap MoM (%) | -0.63 | -0.63 | 0.00 | PASS |
| IMPS | 2022-01 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-02 | MoM (%) | -4.37 | -4.37 | 0.00 | PASS |
| IMPS | 2022-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-02 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-02 | Peak month | 2022-02 | 2022-02 | — | PASS |
| IMPS | 2022-02 | Peak volume (crore) | 42.09 | 42.09 | 0.00 | PASS |
| IMPS | 2022-02 | Average daily transactions (crore) | 1.50 | 1.50 | 0.00 | PASS |
| IMPS | 2022-02 | Calendar days | 28 | 28 | 0 | PASS |
| IMPS | 2022-02 | Rolling three-month average (crore) | 43.47 | 43.47 | 0.00 | PASS |
| IMPS | 2022-02 | Heatmap MoM (%) | -4.37 | -4.37 | 0.00 | PASS |
| IMPS | 2022-02 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-03 | MoM (%) | 16.88 | 16.88 | 0.00 | PASS |
| IMPS | 2022-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-03 | YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-03 | Peak month | 2022-03 | 2022-03 | — | PASS |
| IMPS | 2022-03 | Peak volume (crore) | 49.20 | 49.20 | 0.00 | PASS |
| IMPS | 2022-03 | Average daily transactions (crore) | 1.59 | 1.59 | 0.00 | PASS |
| IMPS | 2022-03 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2022-03 | Rolling three-month average (crore) | 45.10 | 45.10 | 0.00 | PASS |
| IMPS | 2022-03 | Heatmap MoM (%) | 16.88 | 16.88 | 0.00 | PASS |
| IMPS | 2022-03 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-04 | MoM (%) | -4.14 | -4.14 | 0.00 | PASS |
| IMPS | 2022-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-04 | YoY (%) | 46.03 | 46.03 | 0.00 | PASS |
| IMPS | 2022-04 | Peak month | 2022-04 | 2022-04 | — | PASS |
| IMPS | 2022-04 | Peak volume (crore) | 47.16 | 47.16 | 0.00 | PASS |
| IMPS | 2022-04 | Average daily transactions (crore) | 1.57 | 1.57 | 0.00 | PASS |
| IMPS | 2022-04 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2022-04 | Rolling three-month average (crore) | 46.15 | 46.15 | 0.00 | PASS |
| IMPS | 2022-04 | Heatmap MoM (%) | -4.14 | -4.14 | 0.00 | PASS |
| IMPS | 2022-04 | Heatmap YoY (%) | 46.03 | 46.03 | 0.00 | PASS |
| IMPS | 2022-05 | MoM (%) | 2.80 | 2.80 | 0.00 | PASS |
| IMPS | 2022-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-05 | YoY (%) | 73.26 | 73.26 | 0.00 | PASS |
| IMPS | 2022-05 | Peak month | 2022-05 | 2022-05 | — | PASS |
| IMPS | 2022-05 | Peak volume (crore) | 48.48 | 48.48 | 0.00 | PASS |
| IMPS | 2022-05 | Average daily transactions (crore) | 1.56 | 1.56 | 0.00 | PASS |
| IMPS | 2022-05 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2022-05 | Rolling three-month average (crore) | 48.28 | 48.28 | 0.00 | PASS |
| IMPS | 2022-05 | Heatmap MoM (%) | 2.80 | 2.80 | 0.00 | PASS |
| IMPS | 2022-05 | Heatmap YoY (%) | 73.26 | 73.26 | 0.00 | PASS |
| IMPS | 2022-06 | MoM (%) | -6.00 | -6.00 | 0.00 | PASS |
| IMPS | 2022-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-06 | YoY (%) | 50.02 | 50.02 | 0.00 | PASS |
| IMPS | 2022-06 | Peak month | 2022-06 | 2022-06 | — | PASS |
| IMPS | 2022-06 | Peak volume (crore) | 45.57 | 45.57 | 0.00 | PASS |
| IMPS | 2022-06 | Average daily transactions (crore) | 1.52 | 1.52 | 0.00 | PASS |
| IMPS | 2022-06 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2022-06 | Rolling three-month average (crore) | 47.07 | 47.07 | 0.00 | PASS |
| IMPS | 2022-06 | Heatmap MoM (%) | -6.00 | -6.00 | 0.00 | PASS |
| IMPS | 2022-06 | Heatmap YoY (%) | 50.02 | 50.02 | 0.00 | PASS |
| IMPS | 2022-07 | MoM (%) | 1.13 | 1.13 | 0.00 | PASS |
| IMPS | 2022-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-07 | YoY (%) | 31.76 | 31.76 | 0.00 | PASS |
| IMPS | 2022-07 | Peak month | 2022-07 | 2022-07 | — | PASS |
| IMPS | 2022-07 | Peak volume (crore) | 46.08 | 46.08 | 0.00 | PASS |
| IMPS | 2022-07 | Average daily transactions (crore) | 1.49 | 1.49 | 0.00 | PASS |
| IMPS | 2022-07 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2022-07 | Rolling three-month average (crore) | 46.71 | 46.71 | 0.00 | PASS |
| IMPS | 2022-07 | Heatmap MoM (%) | 1.13 | 1.13 | 0.00 | PASS |
| IMPS | 2022-07 | Heatmap YoY (%) | 31.76 | 31.76 | 0.00 | PASS |
| IMPS | 2022-08 | MoM (%) | 1.32 | 1.32 | 0.00 | PASS |
| IMPS | 2022-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-08 | YoY (%) | 22.96 | 22.96 | 0.00 | PASS |
| IMPS | 2022-08 | Peak month | 2022-08 | 2022-08 | — | PASS |
| IMPS | 2022-08 | Peak volume (crore) | 46.69 | 46.69 | 0.00 | PASS |
| IMPS | 2022-08 | Average daily transactions (crore) | 1.51 | 1.51 | 0.00 | PASS |
| IMPS | 2022-08 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2022-08 | Rolling three-month average (crore) | 46.11 | 46.11 | 0.00 | PASS |
| IMPS | 2022-08 | Heatmap MoM (%) | 1.32 | 1.32 | 0.00 | PASS |
| IMPS | 2022-08 | Heatmap YoY (%) | 22.96 | 22.96 | 0.00 | PASS |
| IMPS | 2022-09 | MoM (%) | -0.90 | -0.90 | 0.00 | PASS |
| IMPS | 2022-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-09 | YoY (%) | 20.22 | 20.22 | 0.00 | PASS |
| IMPS | 2022-09 | Peak month | 2022-09 | 2022-09 | — | PASS |
| IMPS | 2022-09 | Peak volume (crore) | 46.27 | 46.27 | 0.00 | PASS |
| IMPS | 2022-09 | Average daily transactions (crore) | 1.54 | 1.54 | 0.00 | PASS |
| IMPS | 2022-09 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2022-09 | Rolling three-month average (crore) | 46.35 | 46.35 | 0.00 | PASS |
| IMPS | 2022-09 | Heatmap MoM (%) | -0.90 | -0.90 | 0.00 | PASS |
| IMPS | 2022-09 | Heatmap YoY (%) | 20.22 | 20.22 | 0.00 | PASS |
| IMPS | 2022-10 | MoM (%) | 4.27 | 4.27 | 0.00 | PASS |
| IMPS | 2022-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-10 | YoY (%) | 12.03 | 12.03 | 0.00 | PASS |
| IMPS | 2022-10 | Peak month | 2022-10 | 2022-10 | — | PASS |
| IMPS | 2022-10 | Peak volume (crore) | 48.25 | 48.25 | 0.00 | PASS |
| IMPS | 2022-10 | Average daily transactions (crore) | 1.56 | 1.56 | 0.00 | PASS |
| IMPS | 2022-10 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2022-10 | Rolling three-month average (crore) | 47.07 | 47.07 | 0.00 | PASS |
| IMPS | 2022-10 | Heatmap MoM (%) | 4.27 | 4.27 | 0.00 | PASS |
| IMPS | 2022-10 | Heatmap YoY (%) | 12.03 | 12.03 | 0.00 | PASS |
| IMPS | 2022-11 | MoM (%) | -3.93 | -3.93 | 0.00 | PASS |
| IMPS | 2022-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-11 | YoY (%) | 12.48 | 12.48 | 0.00 | PASS |
| IMPS | 2022-11 | Peak month | 2022-11 | 2022-11 | — | PASS |
| IMPS | 2022-11 | Peak volume (crore) | 46.35 | 46.35 | 0.00 | PASS |
| IMPS | 2022-11 | Average daily transactions (crore) | 1.54 | 1.54 | 0.00 | PASS |
| IMPS | 2022-11 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2022-11 | Rolling three-month average (crore) | 46.95 | 46.95 | 0.00 | PASS |
| IMPS | 2022-11 | Heatmap MoM (%) | -3.93 | -3.93 | 0.00 | PASS |
| IMPS | 2022-11 | Heatmap YoY (%) | 12.48 | 12.48 | 0.00 | PASS |
| IMPS | 2022-12 | MoM (%) | 4.82 | 4.82 | 0.00 | PASS |
| IMPS | 2022-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-12 | YoY (%) | 9.68 | 9.68 | 0.00 | PASS |
| IMPS | 2022-12 | Peak month | 2022-12 | 2022-12 | — | PASS |
| IMPS | 2022-12 | Peak volume (crore) | 48.58 | 48.58 | 0.00 | PASS |
| IMPS | 2022-12 | Average daily transactions (crore) | 1.57 | 1.57 | 0.00 | PASS |
| IMPS | 2022-12 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2022-12 | Rolling three-month average (crore) | 47.73 | 47.73 | 0.00 | PASS |
| IMPS | 2022-12 | Heatmap MoM (%) | 4.82 | 4.82 | 0.00 | PASS |
| IMPS | 2022-12 | Heatmap YoY (%) | 9.68 | 9.68 | 0.00 | PASS |
| IMPS | 2023-01 | MoM (%) | -2.33 | -2.33 | 0.00 | PASS |
| IMPS | 2023-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-01 | YoY (%) | 7.80 | 7.80 | 0.00 | PASS |
| IMPS | 2023-01 | Peak month | 2023-01 | 2023-01 | — | PASS |
| IMPS | 2023-01 | Peak volume (crore) | 47.45 | 47.45 | 0.00 | PASS |
| IMPS | 2023-01 | Average daily transactions (crore) | 1.53 | 1.53 | 0.00 | PASS |
| IMPS | 2023-01 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2023-01 | Rolling three-month average (crore) | 47.46 | 47.46 | 0.00 | PASS |
| IMPS | 2023-01 | Heatmap MoM (%) | -2.33 | -2.33 | 0.00 | PASS |
| IMPS | 2023-01 | Heatmap YoY (%) | 7.80 | 7.80 | 0.00 | PASS |
| IMPS | 2023-02 | MoM (%) | -5.62 | -5.62 | 0.00 | PASS |
| IMPS | 2023-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-02 | YoY (%) | 6.39 | 6.39 | 0.00 | PASS |
| IMPS | 2023-02 | Peak month | 2023-02 | 2023-02 | — | PASS |
| IMPS | 2023-02 | Peak volume (crore) | 44.78 | 44.78 | 0.00 | PASS |
| IMPS | 2023-02 | Average daily transactions (crore) | 1.60 | 1.60 | 0.00 | PASS |
| IMPS | 2023-02 | Calendar days | 28 | 28 | 0 | PASS |
| IMPS | 2023-02 | Rolling three-month average (crore) | 46.94 | 46.94 | 0.00 | PASS |
| IMPS | 2023-02 | Heatmap MoM (%) | -5.62 | -5.62 | 0.00 | PASS |
| IMPS | 2023-02 | Heatmap YoY (%) | 6.39 | 6.39 | 0.00 | PASS |
| IMPS | 2023-03 | MoM (%) | 11.00 | 11.00 | 0.00 | PASS |
| IMPS | 2023-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-03 | YoY (%) | 1.03 | 1.03 | 0.00 | PASS |
| IMPS | 2023-03 | Peak month | 2023-03 | 2023-03 | — | PASS |
| IMPS | 2023-03 | Peak volume (crore) | 49.71 | 49.71 | 0.00 | PASS |
| IMPS | 2023-03 | Average daily transactions (crore) | 1.60 | 1.60 | 0.00 | PASS |
| IMPS | 2023-03 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2023-03 | Rolling three-month average (crore) | 47.31 | 47.31 | 0.00 | PASS |
| IMPS | 2023-03 | Heatmap MoM (%) | 11.00 | 11.00 | 0.00 | PASS |
| IMPS | 2023-03 | Heatmap YoY (%) | 1.03 | 1.03 | 0.00 | PASS |
| IMPS | 2023-04 | MoM (%) | -0.25 | -0.25 | 0.00 | PASS |
| IMPS | 2023-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-04 | YoY (%) | 5.13 | 5.13 | 0.00 | PASS |
| IMPS | 2023-04 | Peak month | 2023-04 | 2023-04 | — | PASS |
| IMPS | 2023-04 | Peak volume (crore) | 49.58 | 49.58 | 0.00 | PASS |
| IMPS | 2023-04 | Average daily transactions (crore) | 1.65 | 1.65 | 0.00 | PASS |
| IMPS | 2023-04 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2023-04 | Rolling three-month average (crore) | 48.02 | 48.02 | 0.00 | PASS |
| IMPS | 2023-04 | Heatmap MoM (%) | -0.25 | -0.25 | 0.00 | PASS |
| IMPS | 2023-04 | Heatmap YoY (%) | 5.13 | 5.13 | 0.00 | PASS |
| IMPS | 2023-05 | MoM (%) | 0.84 | 0.84 | 0.00 | PASS |
| IMPS | 2023-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-05 | YoY (%) | 3.13 | 3.13 | 0.00 | PASS |
| IMPS | 2023-05 | Peak month | 2023-05 | 2023-05 | — | PASS |
| IMPS | 2023-05 | Peak volume (crore) | 50.00 | 50.00 | 0.00 | PASS |
| IMPS | 2023-05 | Average daily transactions (crore) | 1.61 | 1.61 | 0.00 | PASS |
| IMPS | 2023-05 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2023-05 | Rolling three-month average (crore) | 49.76 | 49.76 | 0.00 | PASS |
| IMPS | 2023-05 | Heatmap MoM (%) | 0.84 | 0.84 | 0.00 | PASS |
| IMPS | 2023-05 | Heatmap YoY (%) | 3.13 | 3.13 | 0.00 | PASS |
| IMPS | 2023-06 | MoM (%) | -6.38 | -6.38 | 0.00 | PASS |
| IMPS | 2023-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-06 | YoY (%) | 2.72 | 2.72 | 0.00 | PASS |
| IMPS | 2023-06 | Peak month | 2023-06 | 2023-06 | — | PASS |
| IMPS | 2023-06 | Peak volume (crore) | 46.81 | 46.81 | 0.00 | PASS |
| IMPS | 2023-06 | Average daily transactions (crore) | 1.56 | 1.56 | 0.00 | PASS |
| IMPS | 2023-06 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2023-06 | Rolling three-month average (crore) | 48.80 | 48.80 | 0.00 | PASS |
| IMPS | 2023-06 | Heatmap MoM (%) | -6.38 | -6.38 | 0.00 | PASS |
| IMPS | 2023-06 | Heatmap YoY (%) | 2.72 | 2.72 | 0.00 | PASS |
| IMPS | 2023-07 | MoM (%) | 4.62 | 4.62 | 0.00 | PASS |
| IMPS | 2023-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-07 | YoY (%) | 6.27 | 6.27 | 0.00 | PASS |
| IMPS | 2023-07 | Peak month | 2023-07 | 2023-07 | — | PASS |
| IMPS | 2023-07 | Peak volume (crore) | 48.97 | 48.97 | 0.00 | PASS |
| IMPS | 2023-07 | Average daily transactions (crore) | 1.58 | 1.58 | 0.00 | PASS |
| IMPS | 2023-07 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2023-07 | Rolling three-month average (crore) | 48.59 | 48.59 | 0.00 | PASS |
| IMPS | 2023-07 | Heatmap MoM (%) | 4.62 | 4.62 | 0.00 | PASS |
| IMPS | 2023-07 | Heatmap YoY (%) | 6.27 | 6.27 | 0.00 | PASS |
| IMPS | 2023-08 | MoM (%) | -0.11 | -0.11 | 0.00 | PASS |
| IMPS | 2023-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-08 | YoY (%) | 4.77 | 4.77 | 0.00 | PASS |
| IMPS | 2023-08 | Peak month | 2023-08 | 2023-08 | — | PASS |
| IMPS | 2023-08 | Peak volume (crore) | 48.92 | 48.92 | 0.00 | PASS |
| IMPS | 2023-08 | Average daily transactions (crore) | 1.58 | 1.58 | 0.00 | PASS |
| IMPS | 2023-08 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2023-08 | Rolling three-month average (crore) | 48.23 | 48.23 | 0.00 | PASS |
| IMPS | 2023-08 | Heatmap MoM (%) | -0.11 | -0.11 | 0.00 | PASS |
| IMPS | 2023-08 | Heatmap YoY (%) | 4.77 | 4.77 | 0.00 | PASS |
| IMPS | 2023-09 | MoM (%) | -3.32 | -3.32 | 0.00 | PASS |
| IMPS | 2023-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-09 | YoY (%) | 2.21 | 2.21 | 0.00 | PASS |
| IMPS | 2023-09 | Peak month | 2023-09 | 2023-09 | — | PASS |
| IMPS | 2023-09 | Peak volume (crore) | 47.29 | 47.29 | 0.00 | PASS |
| IMPS | 2023-09 | Average daily transactions (crore) | 1.58 | 1.58 | 0.00 | PASS |
| IMPS | 2023-09 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2023-09 | Rolling three-month average (crore) | 48.39 | 48.39 | 0.00 | PASS |
| IMPS | 2023-09 | Heatmap MoM (%) | -3.32 | -3.32 | 0.00 | PASS |
| IMPS | 2023-09 | Heatmap YoY (%) | 2.21 | 2.21 | 0.00 | PASS |
| IMPS | 2023-10 | MoM (%) | 4.22 | 4.22 | 0.00 | PASS |
| IMPS | 2023-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-10 | YoY (%) | 2.16 | 2.16 | 0.00 | PASS |
| IMPS | 2023-10 | Peak month | 2023-10 | 2023-10 | — | PASS |
| IMPS | 2023-10 | Peak volume (crore) | 49.29 | 49.29 | 0.00 | PASS |
| IMPS | 2023-10 | Average daily transactions (crore) | 1.59 | 1.59 | 0.00 | PASS |
| IMPS | 2023-10 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2023-10 | Rolling three-month average (crore) | 48.50 | 48.50 | 0.00 | PASS |
| IMPS | 2023-10 | Heatmap MoM (%) | 4.22 | 4.22 | 0.00 | PASS |
| IMPS | 2023-10 | Heatmap YoY (%) | 2.16 | 2.16 | 0.00 | PASS |
| IMPS | 2023-11 | MoM (%) | -4.16 | -4.16 | 0.00 | PASS |
| IMPS | 2023-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-11 | YoY (%) | 1.92 | 1.92 | 0.00 | PASS |
| IMPS | 2023-11 | Peak month | 2023-11 | 2023-11 | — | PASS |
| IMPS | 2023-11 | Peak volume (crore) | 47.24 | 47.24 | 0.00 | PASS |
| IMPS | 2023-11 | Average daily transactions (crore) | 1.57 | 1.57 | 0.00 | PASS |
| IMPS | 2023-11 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2023-11 | Rolling three-month average (crore) | 47.94 | 47.94 | 0.00 | PASS |
| IMPS | 2023-11 | Heatmap MoM (%) | -4.16 | -4.16 | 0.00 | PASS |
| IMPS | 2023-11 | Heatmap YoY (%) | 1.92 | 1.92 | 0.00 | PASS |
| IMPS | 2023-12 | MoM (%) | 5.59 | 5.59 | 0.00 | PASS |
| IMPS | 2023-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2023-12 | YoY (%) | 2.67 | 2.67 | 0.00 | PASS |
| IMPS | 2023-12 | Peak month | 2023-12 | 2023-12 | — | PASS |
| IMPS | 2023-12 | Peak volume (crore) | 49.88 | 49.88 | 0.00 | PASS |
| IMPS | 2023-12 | Average daily transactions (crore) | 1.61 | 1.61 | 0.00 | PASS |
| IMPS | 2023-12 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2023-12 | Rolling three-month average (crore) | 48.80 | 48.80 | 0.00 | PASS |
| IMPS | 2023-12 | Heatmap MoM (%) | 5.59 | 5.59 | 0.00 | PASS |
| IMPS | 2023-12 | Heatmap YoY (%) | 2.67 | 2.67 | 0.00 | PASS |
| IMPS | 2024-01 | MoM (%) | 2.00 | 2.00 | 0.00 | PASS |
| IMPS | 2024-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-01 | YoY (%) | 7.22 | 7.22 | 0.00 | PASS |
| IMPS | 2024-01 | Peak month | 2024-01 | 2024-01 | — | PASS |
| IMPS | 2024-01 | Peak volume (crore) | 50.88 | 50.88 | 0.00 | PASS |
| IMPS | 2024-01 | Average daily transactions (crore) | 1.64 | 1.64 | 0.00 | PASS |
| IMPS | 2024-01 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2024-01 | Rolling three-month average (crore) | 49.33 | 49.33 | 0.00 | PASS |
| IMPS | 2024-01 | Heatmap MoM (%) | 2.00 | 2.00 | 0.00 | PASS |
| IMPS | 2024-01 | Heatmap YoY (%) | 7.22 | 7.22 | 0.00 | PASS |
| IMPS | 2024-02 | MoM (%) | 5.08 | 5.08 | 0.00 | PASS |
| IMPS | 2024-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-02 | YoY (%) | 19.39 | 19.39 | 0.00 | PASS |
| IMPS | 2024-02 | Peak month | 2024-02 | 2024-02 | — | PASS |
| IMPS | 2024-02 | Peak volume (crore) | 53.46 | 53.46 | 0.00 | PASS |
| IMPS | 2024-02 | Average daily transactions (crore) | 1.84 | 1.84 | 0.00 | PASS |
| IMPS | 2024-02 | Calendar days | 29 | 29 | 0 | PASS |
| IMPS | 2024-02 | Rolling three-month average (crore) | 51.41 | 51.41 | 0.00 | PASS |
| IMPS | 2024-02 | Heatmap MoM (%) | 5.08 | 5.08 | 0.00 | PASS |
| IMPS | 2024-02 | Heatmap YoY (%) | 19.39 | 19.39 | 0.00 | PASS |
| IMPS | 2024-03 | MoM (%) | 8.61 | 8.61 | 0.00 | PASS |
| IMPS | 2024-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-03 | YoY (%) | 16.81 | 16.81 | 0.00 | PASS |
| IMPS | 2024-03 | Peak month | 2024-03 | 2024-03 | — | PASS |
| IMPS | 2024-03 | Peak volume (crore) | 58.06 | 58.06 | 0.00 | PASS |
| IMPS | 2024-03 | Average daily transactions (crore) | 1.87 | 1.87 | 0.00 | PASS |
| IMPS | 2024-03 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2024-03 | Rolling three-month average (crore) | 54.14 | 54.14 | 0.00 | PASS |
| IMPS | 2024-03 | Heatmap MoM (%) | 8.61 | 8.61 | 0.00 | PASS |
| IMPS | 2024-03 | Heatmap YoY (%) | 16.81 | 16.81 | 0.00 | PASS |
| IMPS | 2024-04 | MoM (%) | -5.21 | -5.21 | 0.00 | PASS |
| IMPS | 2024-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-04 | YoY (%) | 11.00 | 11.00 | 0.00 | PASS |
| IMPS | 2024-04 | Peak month | 2024-04 | 2024-04 | — | PASS |
| IMPS | 2024-04 | Peak volume (crore) | 55.04 | 55.04 | 0.00 | PASS |
| IMPS | 2024-04 | Average daily transactions (crore) | 1.83 | 1.83 | 0.00 | PASS |
| IMPS | 2024-04 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2024-04 | Rolling three-month average (crore) | 55.52 | 55.52 | 0.00 | PASS |
| IMPS | 2024-04 | Heatmap MoM (%) | -5.21 | -5.21 | 0.00 | PASS |
| IMPS | 2024-04 | Heatmap YoY (%) | 11.00 | 11.00 | 0.00 | PASS |
| IMPS | 2024-05 | MoM (%) | 1.33 | 1.33 | 0.00 | PASS |
| IMPS | 2024-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-05 | YoY (%) | 11.54 | 11.54 | 0.00 | PASS |
| IMPS | 2024-05 | Peak month | 2024-05 | 2024-05 | — | PASS |
| IMPS | 2024-05 | Peak volume (crore) | 55.77 | 55.77 | 0.00 | PASS |
| IMPS | 2024-05 | Average daily transactions (crore) | 1.80 | 1.80 | 0.00 | PASS |
| IMPS | 2024-05 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2024-05 | Rolling three-month average (crore) | 56.29 | 56.29 | 0.00 | PASS |
| IMPS | 2024-05 | Heatmap MoM (%) | 1.33 | 1.33 | 0.00 | PASS |
| IMPS | 2024-05 | Heatmap YoY (%) | 11.54 | 11.54 | 0.00 | PASS |
| IMPS | 2024-06 | MoM (%) | -7.34 | -7.34 | 0.00 | PASS |
| IMPS | 2024-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-06 | YoY (%) | 10.39 | 10.39 | 0.00 | PASS |
| IMPS | 2024-06 | Peak month | 2024-06 | 2024-06 | — | PASS |
| IMPS | 2024-06 | Peak volume (crore) | 51.68 | 51.68 | 0.00 | PASS |
| IMPS | 2024-06 | Average daily transactions (crore) | 1.72 | 1.72 | 0.00 | PASS |
| IMPS | 2024-06 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2024-06 | Rolling three-month average (crore) | 54.16 | 54.16 | 0.00 | PASS |
| IMPS | 2024-06 | Heatmap MoM (%) | -7.34 | -7.34 | 0.00 | PASS |
| IMPS | 2024-06 | Heatmap YoY (%) | 10.39 | 10.39 | 0.00 | PASS |
| IMPS | 2024-07 | MoM (%) | -5.12 | -5.12 | 0.00 | PASS |
| IMPS | 2024-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-07 | YoY (%) | 0.12 | 0.12 | 0.00 | PASS |
| IMPS | 2024-07 | Peak month | 2024-07 | 2024-07 | — | PASS |
| IMPS | 2024-07 | Peak volume (crore) | 49.03 | 49.03 | 0.00 | PASS |
| IMPS | 2024-07 | Average daily transactions (crore) | 1.58 | 1.58 | 0.00 | PASS |
| IMPS | 2024-07 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2024-07 | Rolling three-month average (crore) | 52.16 | 52.16 | 0.00 | PASS |
| IMPS | 2024-07 | Heatmap MoM (%) | -5.12 | -5.12 | 0.00 | PASS |
| IMPS | 2024-07 | Heatmap YoY (%) | 0.12 | 0.12 | 0.00 | PASS |
| IMPS | 2024-08 | MoM (%) | -7.54 | -7.54 | 0.00 | PASS |
| IMPS | 2024-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-08 | YoY (%) | -7.32 | -7.32 | 0.00 | PASS |
| IMPS | 2024-08 | Peak month | 2024-08 | 2024-08 | — | PASS |
| IMPS | 2024-08 | Peak volume (crore) | 45.33 | 45.33 | 0.00 | PASS |
| IMPS | 2024-08 | Average daily transactions (crore) | 1.46 | 1.46 | 0.00 | PASS |
| IMPS | 2024-08 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2024-08 | Rolling three-month average (crore) | 48.68 | 48.68 | 0.00 | PASS |
| IMPS | 2024-08 | Heatmap MoM (%) | -7.54 | -7.54 | 0.00 | PASS |
| IMPS | 2024-08 | Heatmap YoY (%) | -7.32 | -7.32 | 0.00 | PASS |
| IMPS | 2024-09 | MoM (%) | -5.16 | -5.16 | 0.00 | PASS |
| IMPS | 2024-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-09 | YoY (%) | -9.09 | -9.09 | 0.00 | PASS |
| IMPS | 2024-09 | Peak month | 2024-09 | 2024-09 | — | PASS |
| IMPS | 2024-09 | Peak volume (crore) | 42.99 | 42.99 | 0.00 | PASS |
| IMPS | 2024-09 | Average daily transactions (crore) | 1.43 | 1.43 | 0.00 | PASS |
| IMPS | 2024-09 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2024-09 | Rolling three-month average (crore) | 45.78 | 45.78 | 0.00 | PASS |
| IMPS | 2024-09 | Heatmap MoM (%) | -5.16 | -5.16 | 0.00 | PASS |
| IMPS | 2024-09 | Heatmap YoY (%) | -9.09 | -9.09 | 0.00 | PASS |
| IMPS | 2024-10 | MoM (%) | 8.58 | 8.58 | 0.00 | PASS |
| IMPS | 2024-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-10 | YoY (%) | -5.29 | -5.29 | 0.00 | PASS |
| IMPS | 2024-10 | Peak month | 2024-10 | 2024-10 | — | PASS |
| IMPS | 2024-10 | Peak volume (crore) | 46.68 | 46.68 | 0.00 | PASS |
| IMPS | 2024-10 | Average daily transactions (crore) | 1.51 | 1.51 | 0.00 | PASS |
| IMPS | 2024-10 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2024-10 | Rolling three-month average (crore) | 45.00 | 45.00 | 0.00 | PASS |
| IMPS | 2024-10 | Heatmap MoM (%) | 8.58 | 8.58 | 0.00 | PASS |
| IMPS | 2024-10 | Heatmap YoY (%) | -5.29 | -5.29 | 0.00 | PASS |
| IMPS | 2024-11 | MoM (%) | -12.62 | -12.62 | 0.00 | PASS |
| IMPS | 2024-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-11 | YoY (%) | -13.65 | -13.65 | 0.00 | PASS |
| IMPS | 2024-11 | Peak month | 2024-11 | 2024-11 | — | PASS |
| IMPS | 2024-11 | Peak volume (crore) | 40.79 | 40.79 | 0.00 | PASS |
| IMPS | 2024-11 | Average daily transactions (crore) | 1.36 | 1.36 | 0.00 | PASS |
| IMPS | 2024-11 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2024-11 | Rolling three-month average (crore) | 43.49 | 43.49 | 0.00 | PASS |
| IMPS | 2024-11 | Heatmap MoM (%) | -12.62 | -12.62 | 0.00 | PASS |
| IMPS | 2024-11 | Heatmap YoY (%) | -13.65 | -13.65 | 0.00 | PASS |
| IMPS | 2024-12 | MoM (%) | 8.15 | 8.15 | 0.00 | PASS |
| IMPS | 2024-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2024-12 | YoY (%) | -11.55 | -11.55 | 0.00 | PASS |
| IMPS | 2024-12 | Peak month | 2024-12 | 2024-12 | — | PASS |
| IMPS | 2024-12 | Peak volume (crore) | 44.12 | 44.12 | 0.00 | PASS |
| IMPS | 2024-12 | Average daily transactions (crore) | 1.42 | 1.42 | 0.00 | PASS |
| IMPS | 2024-12 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2024-12 | Rolling three-month average (crore) | 43.86 | 43.86 | 0.00 | PASS |
| IMPS | 2024-12 | Heatmap MoM (%) | 8.15 | 8.15 | 0.00 | PASS |
| IMPS | 2024-12 | Heatmap YoY (%) | -11.55 | -11.55 | 0.00 | PASS |
| IMPS | 2025-01 | MoM (%) | 0.69 | 0.69 | 0.00 | PASS |
| IMPS | 2025-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-01 | YoY (%) | -12.69 | -12.69 | 0.00 | PASS |
| IMPS | 2025-01 | Peak month | 2025-01 | 2025-01 | — | PASS |
| IMPS | 2025-01 | Peak volume (crore) | 44.42 | 44.42 | 0.00 | PASS |
| IMPS | 2025-01 | Average daily transactions (crore) | 1.43 | 1.43 | 0.00 | PASS |
| IMPS | 2025-01 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2025-01 | Rolling three-month average (crore) | 43.11 | 43.11 | 0.00 | PASS |
| IMPS | 2025-01 | Heatmap MoM (%) | 0.69 | 0.69 | 0.00 | PASS |
| IMPS | 2025-01 | Heatmap YoY (%) | -12.69 | -12.69 | 0.00 | PASS |
| IMPS | 2025-02 | MoM (%) | -8.87 | -8.87 | 0.00 | PASS |
| IMPS | 2025-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-02 | YoY (%) | -24.28 | -24.28 | 0.00 | PASS |
| IMPS | 2025-02 | Peak month | 2025-02 | 2025-02 | — | PASS |
| IMPS | 2025-02 | Peak volume (crore) | 40.48 | 40.48 | 0.00 | PASS |
| IMPS | 2025-02 | Average daily transactions (crore) | 1.45 | 1.45 | 0.00 | PASS |
| IMPS | 2025-02 | Calendar days | 28 | 28 | 0 | PASS |
| IMPS | 2025-02 | Rolling three-month average (crore) | 43.01 | 43.01 | 0.00 | PASS |
| IMPS | 2025-02 | Heatmap MoM (%) | -8.87 | -8.87 | 0.00 | PASS |
| IMPS | 2025-02 | Heatmap YoY (%) | -24.28 | -24.28 | 0.00 | PASS |
| IMPS | 2025-03 | MoM (%) | 14.03 | 14.03 | 0.00 | PASS |
| IMPS | 2025-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-03 | YoY (%) | -20.49 | -20.49 | 0.00 | PASS |
| IMPS | 2025-03 | Peak month | 2025-03 | 2025-03 | — | PASS |
| IMPS | 2025-03 | Peak volume (crore) | 46.16 | 46.16 | 0.00 | PASS |
| IMPS | 2025-03 | Average daily transactions (crore) | 1.49 | 1.49 | 0.00 | PASS |
| IMPS | 2025-03 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2025-03 | Rolling three-month average (crore) | 43.69 | 43.69 | 0.00 | PASS |
| IMPS | 2025-03 | Heatmap MoM (%) | 14.03 | 14.03 | 0.00 | PASS |
| IMPS | 2025-03 | Heatmap YoY (%) | -20.49 | -20.49 | 0.00 | PASS |
| IMPS | 2025-04 | MoM (%) | -2.68 | -2.68 | 0.00 | PASS |
| IMPS | 2025-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-04 | YoY (%) | -18.37 | -18.37 | 0.00 | PASS |
| IMPS | 2025-04 | Peak month | 2025-04 | 2025-04 | — | PASS |
| IMPS | 2025-04 | Peak volume (crore) | 44.93 | 44.93 | 0.00 | PASS |
| IMPS | 2025-04 | Average daily transactions (crore) | 1.50 | 1.50 | 0.00 | PASS |
| IMPS | 2025-04 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2025-04 | Rolling three-month average (crore) | 43.86 | 43.86 | 0.00 | PASS |
| IMPS | 2025-04 | Heatmap MoM (%) | -2.68 | -2.68 | 0.00 | PASS |
| IMPS | 2025-04 | Heatmap YoY (%) | -18.37 | -18.37 | 0.00 | PASS |
| IMPS | 2025-05 | MoM (%) | 3.21 | 3.21 | 0.00 | PASS |
| IMPS | 2025-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-05 | YoY (%) | -16.86 | -16.86 | 0.00 | PASS |
| IMPS | 2025-05 | Peak month | 2025-05 | 2025-05 | — | PASS |
| IMPS | 2025-05 | Peak volume (crore) | 46.37 | 46.37 | 0.00 | PASS |
| IMPS | 2025-05 | Average daily transactions (crore) | 1.50 | 1.50 | 0.00 | PASS |
| IMPS | 2025-05 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2025-05 | Rolling three-month average (crore) | 45.82 | 45.82 | 0.00 | PASS |
| IMPS | 2025-05 | Heatmap MoM (%) | 3.21 | 3.21 | 0.00 | PASS |
| IMPS | 2025-05 | Heatmap YoY (%) | -16.86 | -16.86 | 0.00 | PASS |
| IMPS | 2025-06 | MoM (%) | -3.36 | -3.36 | 0.00 | PASS |
| IMPS | 2025-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-06 | YoY (%) | -13.28 | -13.28 | 0.00 | PASS |
| IMPS | 2025-06 | Peak month | 2025-06 | 2025-06 | — | PASS |
| IMPS | 2025-06 | Peak volume (crore) | 44.81 | 44.81 | 0.00 | PASS |
| IMPS | 2025-06 | Average daily transactions (crore) | 1.49 | 1.49 | 0.00 | PASS |
| IMPS | 2025-06 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2025-06 | Rolling three-month average (crore) | 45.37 | 45.37 | 0.00 | PASS |
| IMPS | 2025-06 | Heatmap MoM (%) | -3.36 | -3.36 | 0.00 | PASS |
| IMPS | 2025-06 | Heatmap YoY (%) | -13.28 | -13.28 | 0.00 | PASS |
| IMPS | 2025-07 | MoM (%) | 7.61 | 7.61 | 0.00 | PASS |
| IMPS | 2025-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-07 | YoY (%) | -1.65 | -1.65 | 0.00 | PASS |
| IMPS | 2025-07 | Peak month | 2025-07 | 2025-07 | — | PASS |
| IMPS | 2025-07 | Peak volume (crore) | 48.22 | 48.22 | 0.00 | PASS |
| IMPS | 2025-07 | Average daily transactions (crore) | 1.56 | 1.56 | 0.00 | PASS |
| IMPS | 2025-07 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2025-07 | Rolling three-month average (crore) | 46.47 | 46.47 | 0.00 | PASS |
| IMPS | 2025-07 | Heatmap MoM (%) | 7.61 | 7.61 | 0.00 | PASS |
| IMPS | 2025-07 | Heatmap YoY (%) | -1.65 | -1.65 | 0.00 | PASS |
| IMPS | 2025-08 | MoM (%) | -1.02 | -1.02 | 0.00 | PASS |
| IMPS | 2025-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-08 | YoY (%) | 5.28 | 5.28 | 0.00 | PASS |
| IMPS | 2025-08 | Peak month | 2025-08 | 2025-08 | — | PASS |
| IMPS | 2025-08 | Peak volume (crore) | 47.73 | 47.73 | 0.00 | PASS |
| IMPS | 2025-08 | Average daily transactions (crore) | 1.54 | 1.54 | 0.00 | PASS |
| IMPS | 2025-08 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2025-08 | Rolling three-month average (crore) | 46.92 | 46.92 | 0.00 | PASS |
| IMPS | 2025-08 | Heatmap MoM (%) | -1.02 | -1.02 | 0.00 | PASS |
| IMPS | 2025-08 | Heatmap YoY (%) | 5.28 | 5.28 | 0.00 | PASS |
| IMPS | 2025-09 | MoM (%) | -17.37 | -17.37 | 0.00 | PASS |
| IMPS | 2025-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-09 | YoY (%) | -8.27 | -8.27 | 0.00 | PASS |
| IMPS | 2025-09 | Peak month | 2025-09 | 2025-09 | — | PASS |
| IMPS | 2025-09 | Peak volume (crore) | 39.44 | 39.44 | 0.00 | PASS |
| IMPS | 2025-09 | Average daily transactions (crore) | 1.31 | 1.31 | 0.00 | PASS |
| IMPS | 2025-09 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2025-09 | Rolling three-month average (crore) | 45.13 | 45.13 | 0.00 | PASS |
| IMPS | 2025-09 | Heatmap MoM (%) | -17.37 | -17.37 | 0.00 | PASS |
| IMPS | 2025-09 | Heatmap YoY (%) | -8.27 | -8.27 | 0.00 | PASS |
| IMPS | 2025-10 | MoM (%) | 2.34 | 2.34 | 0.00 | PASS |
| IMPS | 2025-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-10 | YoY (%) | -13.54 | -13.54 | 0.00 | PASS |
| IMPS | 2025-10 | Peak month | 2025-10 | 2025-10 | — | PASS |
| IMPS | 2025-10 | Peak volume (crore) | 40.36 | 40.36 | 0.00 | PASS |
| IMPS | 2025-10 | Average daily transactions (crore) | 1.30 | 1.30 | 0.00 | PASS |
| IMPS | 2025-10 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2025-10 | Rolling three-month average (crore) | 42.51 | 42.51 | 0.00 | PASS |
| IMPS | 2025-10 | Heatmap MoM (%) | 2.34 | 2.34 | 0.00 | PASS |
| IMPS | 2025-10 | Heatmap YoY (%) | -13.54 | -13.54 | 0.00 | PASS |
| IMPS | 2025-11 | MoM (%) | -8.59 | -8.59 | 0.00 | PASS |
| IMPS | 2025-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-11 | YoY (%) | -9.56 | -9.56 | 0.00 | PASS |
| IMPS | 2025-11 | Peak month | 2025-11 | 2025-11 | — | PASS |
| IMPS | 2025-11 | Peak volume (crore) | 36.89 | 36.89 | 0.00 | PASS |
| IMPS | 2025-11 | Average daily transactions (crore) | 1.23 | 1.23 | 0.00 | PASS |
| IMPS | 2025-11 | Calendar days | 30 | 30 | 0 | PASS |
| IMPS | 2025-11 | Rolling three-month average (crore) | 38.90 | 38.90 | 0.00 | PASS |
| IMPS | 2025-11 | Heatmap MoM (%) | -8.59 | -8.59 | 0.00 | PASS |
| IMPS | 2025-11 | Heatmap YoY (%) | -9.56 | -9.56 | 0.00 | PASS |
| IMPS | 2025-12 | MoM (%) | 2.98 | 2.98 | 0.00 | PASS |
| IMPS | 2025-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2025-12 | YoY (%) | -13.88 | -13.88 | 0.00 | PASS |
| IMPS | 2025-12 | Peak month | 2025-12 | 2025-12 | — | PASS |
| IMPS | 2025-12 | Peak volume (crore) | 37.99 | 37.99 | 0.00 | PASS |
| IMPS | 2025-12 | Average daily transactions (crore) | 1.23 | 1.23 | 0.00 | PASS |
| IMPS | 2025-12 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2025-12 | Rolling three-month average (crore) | 38.42 | 38.42 | 0.00 | PASS |
| IMPS | 2025-12 | Heatmap MoM (%) | 2.98 | 2.98 | 0.00 | PASS |
| IMPS | 2025-12 | Heatmap YoY (%) | -13.88 | -13.88 | 0.00 | PASS |
| IMPS | 2026-01 | MoM (%) | -1.56 | -1.56 | 0.00 | PASS |
| IMPS | 2026-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2026-01 | YoY (%) | -15.80 | -15.80 | 0.00 | PASS |
| IMPS | 2026-01 | Peak month | 2026-01 | 2026-01 | — | PASS |
| IMPS | 2026-01 | Peak volume (crore) | 37.40 | 37.40 | 0.00 | PASS |
| IMPS | 2026-01 | Average daily transactions (crore) | 1.21 | 1.21 | 0.00 | PASS |
| IMPS | 2026-01 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2026-01 | Rolling three-month average (crore) | 37.43 | 37.43 | 0.00 | PASS |
| IMPS | 2026-01 | Heatmap MoM (%) | -1.56 | -1.56 | 0.00 | PASS |
| IMPS | 2026-01 | Heatmap YoY (%) | -15.80 | -15.80 | 0.00 | PASS |
| IMPS | 2026-02 | MoM (%) | -10.14 | -10.14 | 0.00 | PASS |
| IMPS | 2026-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2026-02 | YoY (%) | -16.98 | -16.98 | 0.00 | PASS |
| IMPS | 2026-02 | Peak month | 2026-02 | 2026-02 | — | PASS |
| IMPS | 2026-02 | Peak volume (crore) | 33.61 | 33.61 | 0.00 | PASS |
| IMPS | 2026-02 | Average daily transactions (crore) | 1.20 | 1.20 | 0.00 | PASS |
| IMPS | 2026-02 | Calendar days | 28 | 28 | 0 | PASS |
| IMPS | 2026-02 | Rolling three-month average (crore) | 36.34 | 36.34 | 0.00 | PASS |
| IMPS | 2026-02 | Heatmap MoM (%) | -10.14 | -10.14 | 0.00 | PASS |
| IMPS | 2026-02 | Heatmap YoY (%) | -16.98 | -16.98 | 0.00 | PASS |
| IMPS | 2026-03 | MoM (%) | 8.80 | 8.80 | 0.00 | PASS |
| IMPS | 2026-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| IMPS | 2026-03 | YoY (%) | -20.79 | -20.79 | 0.00 | PASS |
| IMPS | 2026-03 | Peak month | 2026-03 | 2026-03 | — | PASS |
| IMPS | 2026-03 | Peak volume (crore) | 36.57 | 36.57 | 0.00 | PASS |
| IMPS | 2026-03 | Average daily transactions (crore) | 1.18 | 1.18 | 0.00 | PASS |
| IMPS | 2026-03 | Calendar days | 31 | 31 | 0 | PASS |
| IMPS | 2026-03 | Rolling three-month average (crore) | 35.86 | 35.86 | 0.00 | PASS |
| IMPS | 2026-03 | Heatmap MoM (%) | 8.80 | 8.80 | 0.00 | PASS |
| IMPS | 2026-03 | Heatmap YoY (%) | -20.79 | -20.79 | 0.00 | PASS |
| NETC | FULL | MoM (%) | 3.80 | 3.80 | 0.00 | PASS |
| NETC | FULL | Financial-year CAGR (%) | 16.19 | 16.19 | 0.00 | PASS |
| NETC | FULL | YoY (%) | 5.70 | 5.70 | 0.00 | PASS |
| NETC | FULL | Peak month | 2025-05 | 2025-05 | — | PASS |
| NETC | FULL | Peak volume (crore) | 40.44 | 40.44 | 0.00 | PASS |
| NETC | FULL | Average daily transactions (crore) | 1.00 | 1.00 | 0.00 | PASS |
| NETC | FULL | Calendar days | 1826 | 1826 | 0 | PASS |
| NETC | FULL | Seasonality 01 mean volume (crore) | 32.34 | 32.34 | 0.00 | PASS |
| NETC | FULL | Seasonality 02 mean volume (crore) | 31.80 | 31.80 | 0.00 | PASS |
| NETC | FULL | Seasonality 03 mean volume (crore) | 33.17 | 33.17 | 0.00 | PASS |
| NETC | FULL | Seasonality 04 mean volume (crore) | 28.91 | 28.91 | 0.00 | PASS |
| NETC | FULL | Seasonality 05 mean volume (crore) | 29.78 | 29.78 | 0.00 | PASS |
| NETC | FULL | Seasonality 06 mean volume (crore) | 29.45 | 29.45 | 0.00 | PASS |
| NETC | FULL | Seasonality 07 mean volume (crore) | 28.92 | 28.92 | 0.00 | PASS |
| NETC | FULL | Seasonality 08 mean volume (crore) | 29.62 | 29.62 | 0.00 | PASS |
| NETC | FULL | Seasonality 09 mean volume (crore) | 28.06 | 28.06 | 0.00 | PASS |
| NETC | FULL | Seasonality 10 mean volume (crore) | 30.46 | 30.46 | 0.00 | PASS |
| NETC | FULL | Seasonality 11 mean volume (crore) | 30.98 | 30.98 | 0.00 | PASS |
| NETC | FULL | Seasonality 12 mean volume (crore) | 33.27 | 33.27 | 0.00 | PASS |
| NETC | FY2021-22 | MoM (%) | 10.99 | 10.99 | 0.00 | PASS |
| NETC | FY2021-22 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | FY2021-22 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | FY2021-22 | Peak month | 2022-03 | 2022-03 | — | PASS |
| NETC | FY2021-22 | Peak volume (crore) | 27.04 | 27.04 | 0.00 | PASS |
| NETC | FY2021-22 | Average daily transactions (crore) | 0.67 | 0.67 | 0.00 | PASS |
| NETC | FY2021-22 | Calendar days | 365 | 365 | 0 | PASS |
| NETC | FY2021-22 | Seasonality 01 mean volume (crore) | 23.10 | 23.10 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 02 mean volume (crore) | 24.36 | 24.36 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 03 mean volume (crore) | 27.04 | 27.04 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 04 mean volume (crore) | 16.43 | 16.43 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 05 mean volume (crore) | 11.65 | 11.65 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 06 mean volume (crore) | 15.79 | 15.79 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 07 mean volume (crore) | 19.23 | 19.23 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 08 mean volume (crore) | 20.12 | 20.12 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 09 mean volume (crore) | 19.36 | 19.36 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 10 mean volume (crore) | 21.42 | 21.42 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 11 mean volume (crore) | 21.41 | 21.41 | 0.00 | PASS |
| NETC | FY2021-22 | Seasonality 12 mean volume (crore) | 24.21 | 24.21 | 0.00 | PASS |
| NETC | FY2022-23 | MoM (%) | 6.21 | 6.21 | 0.00 | PASS |
| NETC | FY2022-23 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | FY2022-23 | YoY (%) | 39.15 | 39.15 | 0.00 | PASS |
| NETC | FY2022-23 | Peak month | 2022-12 | 2022-12 | — | PASS |
| NETC | FY2022-23 | Peak volume (crore) | 30.80 | 30.80 | 0.00 | PASS |
| NETC | FY2022-23 | Average daily transactions (crore) | 0.93 | 0.93 | 0.00 | PASS |
| NETC | FY2022-23 | Calendar days | 365 | 365 | 0 | PASS |
| NETC | FY2022-23 | Seasonality 01 mean volume (crore) | 30.08 | 30.08 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 02 mean volume (crore) | 28.84 | 28.84 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 03 mean volume (crore) | 30.63 | 30.63 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 04 mean volume (crore) | 26.54 | 26.54 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 05 mean volume (crore) | 28.54 | 28.54 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 06 mean volume (crore) | 27.79 | 27.79 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 07 mean volume (crore) | 26.52 | 26.52 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 08 mean volume (crore) | 27.20 | 27.20 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 09 mean volume (crore) | 25.92 | 25.92 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 10 mean volume (crore) | 28.30 | 28.30 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 11 mean volume (crore) | 28.56 | 28.56 | 0.00 | PASS |
| NETC | FY2022-23 | Seasonality 12 mean volume (crore) | 30.80 | 30.80 | 0.00 | PASS |
| NETC | FY2023-24 | MoM (%) | 4.73 | 4.73 | 0.00 | PASS |
| NETC | FY2023-24 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | FY2023-24 | YoY (%) | 13.05 | 13.05 | 0.00 | PASS |
| NETC | FY2023-24 | Peak month | 2023-12 | 2023-12 | — | PASS |
| NETC | FY2023-24 | Peak volume (crore) | 34.80 | 34.80 | 0.00 | PASS |
| NETC | FY2023-24 | Average daily transactions (crore) | 1.05 | 1.05 | 0.00 | PASS |
| NETC | FY2023-24 | Calendar days | 366 | 366 | 0 | PASS |
| NETC | FY2023-24 | Seasonality 01 mean volume (crore) | 33.14 | 33.14 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 02 mean volume (crore) | 32.34 | 32.34 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 03 mean volume (crore) | 33.87 | 33.87 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 04 mean volume (crore) | 30.50 | 30.50 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 05 mean volume (crore) | 33.53 | 33.53 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 06 mean volume (crore) | 31.61 | 31.61 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 07 mean volume (crore) | 29.50 | 29.50 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 08 mean volume (crore) | 30.80 | 30.80 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 09 mean volume (crore) | 29.90 | 29.90 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 10 mean volume (crore) | 31.97 | 31.97 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 11 mean volume (crore) | 32.08 | 32.08 | 0.00 | PASS |
| NETC | FY2023-24 | Seasonality 12 mean volume (crore) | 34.80 | 34.80 | 0.00 | PASS |
| NETC | FY2024-25 | MoM (%) | -1.25 | -1.25 | 0.00 | PASS |
| NETC | FY2024-25 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | FY2024-25 | YoY (%) | 9.60 | 9.60 | 0.00 | PASS |
| NETC | FY2024-25 | Peak month | 2025-02 | 2025-02 | — | PASS |
| NETC | FY2024-25 | Peak volume (crore) | 38.39 | 38.39 | 0.00 | PASS |
| NETC | FY2024-25 | Average daily transactions (crore) | 1.15 | 1.15 | 0.00 | PASS |
| NETC | FY2024-25 | Calendar days | 365 | 365 | 0 | PASS |
| NETC | FY2024-25 | Seasonality 01 mean volume (crore) | 38.03 | 38.03 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 02 mean volume (crore) | 38.39 | 38.39 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 03 mean volume (crore) | 37.91 | 37.91 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 04 mean volume (crore) | 32.81 | 32.81 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 05 mean volume (crore) | 34.74 | 34.74 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 06 mean volume (crore) | 33.44 | 33.44 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 07 mean volume (crore) | 32.27 | 32.27 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 08 mean volume (crore) | 32.90 | 32.90 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 09 mean volume (crore) | 31.84 | 31.84 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 10 mean volume (crore) | 34.50 | 34.50 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 11 mean volume (crore) | 35.88 | 35.88 | 0.00 | PASS |
| NETC | FY2024-25 | Seasonality 12 mean volume (crore) | 38.20 | 38.20 | 0.00 | PASS |
| NETC | FY2025-26 | MoM (%) | 3.80 | 3.80 | 0.00 | PASS |
| NETC | FY2025-26 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | FY2025-26 | YoY (%) | 5.70 | 5.70 | 0.00 | PASS |
| NETC | FY2025-26 | Peak month | 2025-05 | 2025-05 | — | PASS |
| NETC | FY2025-26 | Peak volume (crore) | 40.44 | 40.44 | 0.00 | PASS |
| NETC | FY2025-26 | Average daily transactions (crore) | 1.22 | 1.22 | 0.00 | PASS |
| NETC | FY2025-26 | Calendar days | 365 | 365 | 0 | PASS |
| NETC | FY2025-26 | Seasonality 01 mean volume (crore) | 37.34 | 37.34 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 02 mean volume (crore) | 35.04 | 35.04 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 03 mean volume (crore) | 36.38 | 36.38 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 04 mean volume (crore) | 38.26 | 38.26 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 05 mean volume (crore) | 40.44 | 40.44 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 06 mean volume (crore) | 38.63 | 38.63 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 07 mean volume (crore) | 37.06 | 37.06 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 08 mean volume (crore) | 37.07 | 37.07 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 09 mean volume (crore) | 33.28 | 33.28 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 10 mean volume (crore) | 36.09 | 36.09 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 11 mean volume (crore) | 36.94 | 36.94 | 0.00 | PASS |
| NETC | FY2025-26 | Seasonality 12 mean volume (crore) | 38.37 | 38.37 | 0.00 | PASS |
| NETC | 2021-04 | MoM (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-04 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-04 | Peak month | 2021-04 | 2021-04 | — | PASS |
| NETC | 2021-04 | Peak volume (crore) | 16.43 | 16.43 | 0.00 | PASS |
| NETC | 2021-04 | Average daily transactions (crore) | 0.55 | 0.55 | 0.00 | PASS |
| NETC | 2021-04 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2021-04 | Rolling three-month average (crore) | BLANK | BLANK | — | PASS |
| NETC | 2021-04 | Heatmap MoM (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-04 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-05 | MoM (%) | -29.11 | -29.11 | 0.00 | PASS |
| NETC | 2021-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-05 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-05 | Peak month | 2021-05 | 2021-05 | — | PASS |
| NETC | 2021-05 | Peak volume (crore) | 11.65 | 11.65 | 0.00 | PASS |
| NETC | 2021-05 | Average daily transactions (crore) | 0.38 | 0.38 | 0.00 | PASS |
| NETC | 2021-05 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2021-05 | Rolling three-month average (crore) | BLANK | BLANK | — | PASS |
| NETC | 2021-05 | Heatmap MoM (%) | -29.11 | -29.11 | 0.00 | PASS |
| NETC | 2021-05 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-06 | MoM (%) | 35.53 | 35.53 | 0.00 | PASS |
| NETC | 2021-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-06 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-06 | Peak month | 2021-06 | 2021-06 | — | PASS |
| NETC | 2021-06 | Peak volume (crore) | 15.79 | 15.79 | 0.00 | PASS |
| NETC | 2021-06 | Average daily transactions (crore) | 0.53 | 0.53 | 0.00 | PASS |
| NETC | 2021-06 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2021-06 | Rolling three-month average (crore) | 14.62 | 14.62 | 0.00 | PASS |
| NETC | 2021-06 | Heatmap MoM (%) | 35.53 | 35.53 | 0.00 | PASS |
| NETC | 2021-06 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-07 | MoM (%) | 21.84 | 21.84 | 0.00 | PASS |
| NETC | 2021-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-07 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-07 | Peak month | 2021-07 | 2021-07 | — | PASS |
| NETC | 2021-07 | Peak volume (crore) | 19.23 | 19.23 | 0.00 | PASS |
| NETC | 2021-07 | Average daily transactions (crore) | 0.62 | 0.62 | 0.00 | PASS |
| NETC | 2021-07 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2021-07 | Rolling three-month average (crore) | 15.56 | 15.56 | 0.00 | PASS |
| NETC | 2021-07 | Heatmap MoM (%) | 21.84 | 21.84 | 0.00 | PASS |
| NETC | 2021-07 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-08 | MoM (%) | 4.61 | 4.61 | 0.00 | PASS |
| NETC | 2021-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-08 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-08 | Peak month | 2021-08 | 2021-08 | — | PASS |
| NETC | 2021-08 | Peak volume (crore) | 20.12 | 20.12 | 0.00 | PASS |
| NETC | 2021-08 | Average daily transactions (crore) | 0.65 | 0.65 | 0.00 | PASS |
| NETC | 2021-08 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2021-08 | Rolling three-month average (crore) | 18.38 | 18.38 | 0.00 | PASS |
| NETC | 2021-08 | Heatmap MoM (%) | 4.61 | 4.61 | 0.00 | PASS |
| NETC | 2021-08 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-09 | MoM (%) | -3.77 | -3.77 | 0.00 | PASS |
| NETC | 2021-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-09 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-09 | Peak month | 2021-09 | 2021-09 | — | PASS |
| NETC | 2021-09 | Peak volume (crore) | 19.36 | 19.36 | 0.00 | PASS |
| NETC | 2021-09 | Average daily transactions (crore) | 0.65 | 0.65 | 0.00 | PASS |
| NETC | 2021-09 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2021-09 | Rolling three-month average (crore) | 19.57 | 19.57 | 0.00 | PASS |
| NETC | 2021-09 | Heatmap MoM (%) | -3.77 | -3.77 | 0.00 | PASS |
| NETC | 2021-09 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-10 | MoM (%) | 10.65 | 10.65 | 0.00 | PASS |
| NETC | 2021-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-10 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-10 | Peak month | 2021-10 | 2021-10 | — | PASS |
| NETC | 2021-10 | Peak volume (crore) | 21.42 | 21.42 | 0.00 | PASS |
| NETC | 2021-10 | Average daily transactions (crore) | 0.69 | 0.69 | 0.00 | PASS |
| NETC | 2021-10 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2021-10 | Rolling three-month average (crore) | 20.30 | 20.30 | 0.00 | PASS |
| NETC | 2021-10 | Heatmap MoM (%) | 10.65 | 10.65 | 0.00 | PASS |
| NETC | 2021-10 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-11 | MoM (%) | -0.05 | -0.05 | 0.00 | PASS |
| NETC | 2021-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-11 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-11 | Peak month | 2021-11 | 2021-11 | — | PASS |
| NETC | 2021-11 | Peak volume (crore) | 21.41 | 21.41 | 0.00 | PASS |
| NETC | 2021-11 | Average daily transactions (crore) | 0.71 | 0.71 | 0.00 | PASS |
| NETC | 2021-11 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2021-11 | Rolling three-month average (crore) | 20.73 | 20.73 | 0.00 | PASS |
| NETC | 2021-11 | Heatmap MoM (%) | -0.05 | -0.05 | 0.00 | PASS |
| NETC | 2021-11 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-12 | MoM (%) | 13.05 | 13.05 | 0.00 | PASS |
| NETC | 2021-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-12 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-12 | Peak month | 2021-12 | 2021-12 | — | PASS |
| NETC | 2021-12 | Peak volume (crore) | 24.21 | 24.21 | 0.00 | PASS |
| NETC | 2021-12 | Average daily transactions (crore) | 0.78 | 0.78 | 0.00 | PASS |
| NETC | 2021-12 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2021-12 | Rolling three-month average (crore) | 22.35 | 22.35 | 0.00 | PASS |
| NETC | 2021-12 | Heatmap MoM (%) | 13.05 | 13.05 | 0.00 | PASS |
| NETC | 2021-12 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-01 | MoM (%) | -4.57 | -4.57 | 0.00 | PASS |
| NETC | 2022-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-01 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-01 | Peak month | 2022-01 | 2022-01 | — | PASS |
| NETC | 2022-01 | Peak volume (crore) | 23.10 | 23.10 | 0.00 | PASS |
| NETC | 2022-01 | Average daily transactions (crore) | 0.75 | 0.75 | 0.00 | PASS |
| NETC | 2022-01 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2022-01 | Rolling three-month average (crore) | 22.91 | 22.91 | 0.00 | PASS |
| NETC | 2022-01 | Heatmap MoM (%) | -4.57 | -4.57 | 0.00 | PASS |
| NETC | 2022-01 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-02 | MoM (%) | 5.47 | 5.47 | 0.00 | PASS |
| NETC | 2022-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-02 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-02 | Peak month | 2022-02 | 2022-02 | — | PASS |
| NETC | 2022-02 | Peak volume (crore) | 24.36 | 24.36 | 0.00 | PASS |
| NETC | 2022-02 | Average daily transactions (crore) | 0.87 | 0.87 | 0.00 | PASS |
| NETC | 2022-02 | Calendar days | 28 | 28 | 0 | PASS |
| NETC | 2022-02 | Rolling three-month average (crore) | 23.89 | 23.89 | 0.00 | PASS |
| NETC | 2022-02 | Heatmap MoM (%) | 5.47 | 5.47 | 0.00 | PASS |
| NETC | 2022-02 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-03 | MoM (%) | 10.99 | 10.99 | 0.00 | PASS |
| NETC | 2022-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-03 | YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-03 | Peak month | 2022-03 | 2022-03 | — | PASS |
| NETC | 2022-03 | Peak volume (crore) | 27.04 | 27.04 | 0.00 | PASS |
| NETC | 2022-03 | Average daily transactions (crore) | 0.87 | 0.87 | 0.00 | PASS |
| NETC | 2022-03 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2022-03 | Rolling three-month average (crore) | 24.84 | 24.84 | 0.00 | PASS |
| NETC | 2022-03 | Heatmap MoM (%) | 10.99 | 10.99 | 0.00 | PASS |
| NETC | 2022-03 | Heatmap YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-04 | MoM (%) | -1.86 | -1.86 | 0.00 | PASS |
| NETC | 2022-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-04 | YoY (%) | 61.51 | 61.51 | 0.00 | PASS |
| NETC | 2022-04 | Peak month | 2022-04 | 2022-04 | — | PASS |
| NETC | 2022-04 | Peak volume (crore) | 26.54 | 26.54 | 0.00 | PASS |
| NETC | 2022-04 | Average daily transactions (crore) | 0.88 | 0.88 | 0.00 | PASS |
| NETC | 2022-04 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2022-04 | Rolling three-month average (crore) | 25.98 | 25.98 | 0.00 | PASS |
| NETC | 2022-04 | Heatmap MoM (%) | -1.86 | -1.86 | 0.00 | PASS |
| NETC | 2022-04 | Heatmap YoY (%) | 61.51 | 61.51 | 0.00 | PASS |
| NETC | 2022-05 | MoM (%) | 7.53 | 7.53 | 0.00 | PASS |
| NETC | 2022-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-05 | YoY (%) | 144.99 | 144.99 | 0.00 | PASS |
| NETC | 2022-05 | Peak month | 2022-05 | 2022-05 | — | PASS |
| NETC | 2022-05 | Peak volume (crore) | 28.54 | 28.54 | 0.00 | PASS |
| NETC | 2022-05 | Average daily transactions (crore) | 0.92 | 0.92 | 0.00 | PASS |
| NETC | 2022-05 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2022-05 | Rolling three-month average (crore) | 27.37 | 27.37 | 0.00 | PASS |
| NETC | 2022-05 | Heatmap MoM (%) | 7.53 | 7.53 | 0.00 | PASS |
| NETC | 2022-05 | Heatmap YoY (%) | 144.99 | 144.99 | 0.00 | PASS |
| NETC | 2022-06 | MoM (%) | -2.60 | -2.60 | 0.00 | PASS |
| NETC | 2022-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-06 | YoY (%) | 76.07 | 76.07 | 0.00 | PASS |
| NETC | 2022-06 | Peak month | 2022-06 | 2022-06 | — | PASS |
| NETC | 2022-06 | Peak volume (crore) | 27.79 | 27.79 | 0.00 | PASS |
| NETC | 2022-06 | Average daily transactions (crore) | 0.93 | 0.93 | 0.00 | PASS |
| NETC | 2022-06 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2022-06 | Rolling three-month average (crore) | 27.62 | 27.62 | 0.00 | PASS |
| NETC | 2022-06 | Heatmap MoM (%) | -2.60 | -2.60 | 0.00 | PASS |
| NETC | 2022-06 | Heatmap YoY (%) | 76.07 | 76.07 | 0.00 | PASS |
| NETC | 2022-07 | MoM (%) | -4.60 | -4.60 | 0.00 | PASS |
| NETC | 2022-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-07 | YoY (%) | 37.86 | 37.86 | 0.00 | PASS |
| NETC | 2022-07 | Peak month | 2022-07 | 2022-07 | — | PASS |
| NETC | 2022-07 | Peak volume (crore) | 26.52 | 26.52 | 0.00 | PASS |
| NETC | 2022-07 | Average daily transactions (crore) | 0.86 | 0.86 | 0.00 | PASS |
| NETC | 2022-07 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2022-07 | Rolling three-month average (crore) | 27.62 | 27.62 | 0.00 | PASS |
| NETC | 2022-07 | Heatmap MoM (%) | -4.60 | -4.60 | 0.00 | PASS |
| NETC | 2022-07 | Heatmap YoY (%) | 37.86 | 37.86 | 0.00 | PASS |
| NETC | 2022-08 | MoM (%) | 2.57 | 2.57 | 0.00 | PASS |
| NETC | 2022-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-08 | YoY (%) | 35.17 | 35.17 | 0.00 | PASS |
| NETC | 2022-08 | Peak month | 2022-08 | 2022-08 | — | PASS |
| NETC | 2022-08 | Peak volume (crore) | 27.20 | 27.20 | 0.00 | PASS |
| NETC | 2022-08 | Average daily transactions (crore) | 0.88 | 0.88 | 0.00 | PASS |
| NETC | 2022-08 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2022-08 | Rolling three-month average (crore) | 27.17 | 27.17 | 0.00 | PASS |
| NETC | 2022-08 | Heatmap MoM (%) | 2.57 | 2.57 | 0.00 | PASS |
| NETC | 2022-08 | Heatmap YoY (%) | 35.17 | 35.17 | 0.00 | PASS |
| NETC | 2022-09 | MoM (%) | -4.71 | -4.71 | 0.00 | PASS |
| NETC | 2022-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-09 | YoY (%) | 33.85 | 33.85 | 0.00 | PASS |
| NETC | 2022-09 | Peak month | 2022-09 | 2022-09 | — | PASS |
| NETC | 2022-09 | Peak volume (crore) | 25.92 | 25.92 | 0.00 | PASS |
| NETC | 2022-09 | Average daily transactions (crore) | 0.86 | 0.86 | 0.00 | PASS |
| NETC | 2022-09 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2022-09 | Rolling three-month average (crore) | 26.54 | 26.54 | 0.00 | PASS |
| NETC | 2022-09 | Heatmap MoM (%) | -4.71 | -4.71 | 0.00 | PASS |
| NETC | 2022-09 | Heatmap YoY (%) | 33.85 | 33.85 | 0.00 | PASS |
| NETC | 2022-10 | MoM (%) | 9.20 | 9.20 | 0.00 | PASS |
| NETC | 2022-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-10 | YoY (%) | 32.10 | 32.10 | 0.00 | PASS |
| NETC | 2022-10 | Peak month | 2022-10 | 2022-10 | — | PASS |
| NETC | 2022-10 | Peak volume (crore) | 28.30 | 28.30 | 0.00 | PASS |
| NETC | 2022-10 | Average daily transactions (crore) | 0.91 | 0.91 | 0.00 | PASS |
| NETC | 2022-10 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2022-10 | Rolling three-month average (crore) | 27.14 | 27.14 | 0.00 | PASS |
| NETC | 2022-10 | Heatmap MoM (%) | 9.20 | 9.20 | 0.00 | PASS |
| NETC | 2022-10 | Heatmap YoY (%) | 32.10 | 32.10 | 0.00 | PASS |
| NETC | 2022-11 | MoM (%) | 0.94 | 0.94 | 0.00 | PASS |
| NETC | 2022-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-11 | YoY (%) | 33.40 | 33.40 | 0.00 | PASS |
| NETC | 2022-11 | Peak month | 2022-11 | 2022-11 | — | PASS |
| NETC | 2022-11 | Peak volume (crore) | 28.56 | 28.56 | 0.00 | PASS |
| NETC | 2022-11 | Average daily transactions (crore) | 0.95 | 0.95 | 0.00 | PASS |
| NETC | 2022-11 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2022-11 | Rolling three-month average (crore) | 27.59 | 27.59 | 0.00 | PASS |
| NETC | 2022-11 | Heatmap MoM (%) | 0.94 | 0.94 | 0.00 | PASS |
| NETC | 2022-11 | Heatmap YoY (%) | 33.40 | 33.40 | 0.00 | PASS |
| NETC | 2022-12 | MoM (%) | 7.83 | 7.83 | 0.00 | PASS |
| NETC | 2022-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-12 | YoY (%) | 27.24 | 27.24 | 0.00 | PASS |
| NETC | 2022-12 | Peak month | 2022-12 | 2022-12 | — | PASS |
| NETC | 2022-12 | Peak volume (crore) | 30.80 | 30.80 | 0.00 | PASS |
| NETC | 2022-12 | Average daily transactions (crore) | 0.99 | 0.99 | 0.00 | PASS |
| NETC | 2022-12 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2022-12 | Rolling three-month average (crore) | 29.22 | 29.22 | 0.00 | PASS |
| NETC | 2022-12 | Heatmap MoM (%) | 7.83 | 7.83 | 0.00 | PASS |
| NETC | 2022-12 | Heatmap YoY (%) | 27.24 | 27.24 | 0.00 | PASS |
| NETC | 2023-01 | MoM (%) | -2.32 | -2.32 | 0.00 | PASS |
| NETC | 2023-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-01 | YoY (%) | 30.23 | 30.23 | 0.00 | PASS |
| NETC | 2023-01 | Peak month | 2023-01 | 2023-01 | — | PASS |
| NETC | 2023-01 | Peak volume (crore) | 30.08 | 30.08 | 0.00 | PASS |
| NETC | 2023-01 | Average daily transactions (crore) | 0.97 | 0.97 | 0.00 | PASS |
| NETC | 2023-01 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2023-01 | Rolling three-month average (crore) | 29.82 | 29.82 | 0.00 | PASS |
| NETC | 2023-01 | Heatmap MoM (%) | -2.32 | -2.32 | 0.00 | PASS |
| NETC | 2023-01 | Heatmap YoY (%) | 30.23 | 30.23 | 0.00 | PASS |
| NETC | 2023-02 | MoM (%) | -4.14 | -4.14 | 0.00 | PASS |
| NETC | 2023-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-02 | YoY (%) | 18.37 | 18.37 | 0.00 | PASS |
| NETC | 2023-02 | Peak month | 2023-02 | 2023-02 | — | PASS |
| NETC | 2023-02 | Peak volume (crore) | 28.84 | 28.84 | 0.00 | PASS |
| NETC | 2023-02 | Average daily transactions (crore) | 1.03 | 1.03 | 0.00 | PASS |
| NETC | 2023-02 | Calendar days | 28 | 28 | 0 | PASS |
| NETC | 2023-02 | Rolling three-month average (crore) | 29.91 | 29.91 | 0.00 | PASS |
| NETC | 2023-02 | Heatmap MoM (%) | -4.14 | -4.14 | 0.00 | PASS |
| NETC | 2023-02 | Heatmap YoY (%) | 18.37 | 18.37 | 0.00 | PASS |
| NETC | 2023-03 | MoM (%) | 6.21 | 6.21 | 0.00 | PASS |
| NETC | 2023-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-03 | YoY (%) | 13.27 | 13.27 | 0.00 | PASS |
| NETC | 2023-03 | Peak month | 2023-03 | 2023-03 | — | PASS |
| NETC | 2023-03 | Peak volume (crore) | 30.63 | 30.63 | 0.00 | PASS |
| NETC | 2023-03 | Average daily transactions (crore) | 0.99 | 0.99 | 0.00 | PASS |
| NETC | 2023-03 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2023-03 | Rolling three-month average (crore) | 29.85 | 29.85 | 0.00 | PASS |
| NETC | 2023-03 | Heatmap MoM (%) | 6.21 | 6.21 | 0.00 | PASS |
| NETC | 2023-03 | Heatmap YoY (%) | 13.27 | 13.27 | 0.00 | PASS |
| NETC | 2023-04 | MoM (%) | -0.42 | -0.42 | 0.00 | PASS |
| NETC | 2023-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-04 | YoY (%) | 14.93 | 14.93 | 0.00 | PASS |
| NETC | 2023-04 | Peak month | 2023-04 | 2023-04 | — | PASS |
| NETC | 2023-04 | Peak volume (crore) | 30.50 | 30.50 | 0.00 | PASS |
| NETC | 2023-04 | Average daily transactions (crore) | 1.02 | 1.02 | 0.00 | PASS |
| NETC | 2023-04 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2023-04 | Rolling three-month average (crore) | 29.99 | 29.99 | 0.00 | PASS |
| NETC | 2023-04 | Heatmap MoM (%) | -0.42 | -0.42 | 0.00 | PASS |
| NETC | 2023-04 | Heatmap YoY (%) | 14.93 | 14.93 | 0.00 | PASS |
| NETC | 2023-05 | MoM (%) | 9.91 | 9.91 | 0.00 | PASS |
| NETC | 2023-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-05 | YoY (%) | 17.48 | 17.48 | 0.00 | PASS |
| NETC | 2023-05 | Peak month | 2023-05 | 2023-05 | — | PASS |
| NETC | 2023-05 | Peak volume (crore) | 33.53 | 33.53 | 0.00 | PASS |
| NETC | 2023-05 | Average daily transactions (crore) | 1.08 | 1.08 | 0.00 | PASS |
| NETC | 2023-05 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2023-05 | Rolling three-month average (crore) | 31.55 | 31.55 | 0.00 | PASS |
| NETC | 2023-05 | Heatmap MoM (%) | 9.91 | 9.91 | 0.00 | PASS |
| NETC | 2023-05 | Heatmap YoY (%) | 17.48 | 17.48 | 0.00 | PASS |
| NETC | 2023-06 | MoM (%) | -5.71 | -5.71 | 0.00 | PASS |
| NETC | 2023-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-06 | YoY (%) | 13.74 | 13.74 | 0.00 | PASS |
| NETC | 2023-06 | Peak month | 2023-06 | 2023-06 | — | PASS |
| NETC | 2023-06 | Peak volume (crore) | 31.61 | 31.61 | 0.00 | PASS |
| NETC | 2023-06 | Average daily transactions (crore) | 1.05 | 1.05 | 0.00 | PASS |
| NETC | 2023-06 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2023-06 | Rolling three-month average (crore) | 31.88 | 31.88 | 0.00 | PASS |
| NETC | 2023-06 | Heatmap MoM (%) | -5.71 | -5.71 | 0.00 | PASS |
| NETC | 2023-06 | Heatmap YoY (%) | 13.74 | 13.74 | 0.00 | PASS |
| NETC | 2023-07 | MoM (%) | -6.67 | -6.67 | 0.00 | PASS |
| NETC | 2023-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-07 | YoY (%) | 11.27 | 11.27 | 0.00 | PASS |
| NETC | 2023-07 | Peak month | 2023-07 | 2023-07 | — | PASS |
| NETC | 2023-07 | Peak volume (crore) | 29.50 | 29.50 | 0.00 | PASS |
| NETC | 2023-07 | Average daily transactions (crore) | 0.95 | 0.95 | 0.00 | PASS |
| NETC | 2023-07 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2023-07 | Rolling three-month average (crore) | 31.55 | 31.55 | 0.00 | PASS |
| NETC | 2023-07 | Heatmap MoM (%) | -6.67 | -6.67 | 0.00 | PASS |
| NETC | 2023-07 | Heatmap YoY (%) | 11.27 | 11.27 | 0.00 | PASS |
| NETC | 2023-08 | MoM (%) | 4.41 | 4.41 | 0.00 | PASS |
| NETC | 2023-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-08 | YoY (%) | 13.26 | 13.26 | 0.00 | PASS |
| NETC | 2023-08 | Peak month | 2023-08 | 2023-08 | — | PASS |
| NETC | 2023-08 | Peak volume (crore) | 30.80 | 30.80 | 0.00 | PASS |
| NETC | 2023-08 | Average daily transactions (crore) | 0.99 | 0.99 | 0.00 | PASS |
| NETC | 2023-08 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2023-08 | Rolling three-month average (crore) | 30.64 | 30.64 | 0.00 | PASS |
| NETC | 2023-08 | Heatmap MoM (%) | 4.41 | 4.41 | 0.00 | PASS |
| NETC | 2023-08 | Heatmap YoY (%) | 13.26 | 13.26 | 0.00 | PASS |
| NETC | 2023-09 | MoM (%) | -2.95 | -2.95 | 0.00 | PASS |
| NETC | 2023-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-09 | YoY (%) | 15.36 | 15.36 | 0.00 | PASS |
| NETC | 2023-09 | Peak month | 2023-09 | 2023-09 | — | PASS |
| NETC | 2023-09 | Peak volume (crore) | 29.90 | 29.90 | 0.00 | PASS |
| NETC | 2023-09 | Average daily transactions (crore) | 1.00 | 1.00 | 0.00 | PASS |
| NETC | 2023-09 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2023-09 | Rolling three-month average (crore) | 30.07 | 30.07 | 0.00 | PASS |
| NETC | 2023-09 | Heatmap MoM (%) | -2.95 | -2.95 | 0.00 | PASS |
| NETC | 2023-09 | Heatmap YoY (%) | 15.36 | 15.36 | 0.00 | PASS |
| NETC | 2023-10 | MoM (%) | 6.94 | 6.94 | 0.00 | PASS |
| NETC | 2023-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-10 | YoY (%) | 12.97 | 12.97 | 0.00 | PASS |
| NETC | 2023-10 | Peak month | 2023-10 | 2023-10 | — | PASS |
| NETC | 2023-10 | Peak volume (crore) | 31.97 | 31.97 | 0.00 | PASS |
| NETC | 2023-10 | Average daily transactions (crore) | 1.03 | 1.03 | 0.00 | PASS |
| NETC | 2023-10 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2023-10 | Rolling three-month average (crore) | 30.89 | 30.89 | 0.00 | PASS |
| NETC | 2023-10 | Heatmap MoM (%) | 6.94 | 6.94 | 0.00 | PASS |
| NETC | 2023-10 | Heatmap YoY (%) | 12.97 | 12.97 | 0.00 | PASS |
| NETC | 2023-11 | MoM (%) | 0.35 | 0.35 | 0.00 | PASS |
| NETC | 2023-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-11 | YoY (%) | 12.31 | 12.31 | 0.00 | PASS |
| NETC | 2023-11 | Peak month | 2023-11 | 2023-11 | — | PASS |
| NETC | 2023-11 | Peak volume (crore) | 32.08 | 32.08 | 0.00 | PASS |
| NETC | 2023-11 | Average daily transactions (crore) | 1.07 | 1.07 | 0.00 | PASS |
| NETC | 2023-11 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2023-11 | Rolling three-month average (crore) | 31.31 | 31.31 | 0.00 | PASS |
| NETC | 2023-11 | Heatmap MoM (%) | 0.35 | 0.35 | 0.00 | PASS |
| NETC | 2023-11 | Heatmap YoY (%) | 12.31 | 12.31 | 0.00 | PASS |
| NETC | 2023-12 | MoM (%) | 8.47 | 8.47 | 0.00 | PASS |
| NETC | 2023-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2023-12 | YoY (%) | 12.97 | 12.97 | 0.00 | PASS |
| NETC | 2023-12 | Peak month | 2023-12 | 2023-12 | — | PASS |
| NETC | 2023-12 | Peak volume (crore) | 34.80 | 34.80 | 0.00 | PASS |
| NETC | 2023-12 | Average daily transactions (crore) | 1.12 | 1.12 | 0.00 | PASS |
| NETC | 2023-12 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2023-12 | Rolling three-month average (crore) | 32.95 | 32.95 | 0.00 | PASS |
| NETC | 2023-12 | Heatmap MoM (%) | 8.47 | 8.47 | 0.00 | PASS |
| NETC | 2023-12 | Heatmap YoY (%) | 12.97 | 12.97 | 0.00 | PASS |
| NETC | 2024-01 | MoM (%) | -4.76 | -4.76 | 0.00 | PASS |
| NETC | 2024-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-01 | YoY (%) | 10.15 | 10.15 | 0.00 | PASS |
| NETC | 2024-01 | Peak month | 2024-01 | 2024-01 | — | PASS |
| NETC | 2024-01 | Peak volume (crore) | 33.14 | 33.14 | 0.00 | PASS |
| NETC | 2024-01 | Average daily transactions (crore) | 1.07 | 1.07 | 0.00 | PASS |
| NETC | 2024-01 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2024-01 | Rolling three-month average (crore) | 33.34 | 33.34 | 0.00 | PASS |
| NETC | 2024-01 | Heatmap MoM (%) | -4.76 | -4.76 | 0.00 | PASS |
| NETC | 2024-01 | Heatmap YoY (%) | 10.15 | 10.15 | 0.00 | PASS |
| NETC | 2024-02 | MoM (%) | -2.40 | -2.40 | 0.00 | PASS |
| NETC | 2024-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-02 | YoY (%) | 12.15 | 12.15 | 0.00 | PASS |
| NETC | 2024-02 | Peak month | 2024-02 | 2024-02 | — | PASS |
| NETC | 2024-02 | Peak volume (crore) | 32.34 | 32.34 | 0.00 | PASS |
| NETC | 2024-02 | Average daily transactions (crore) | 1.12 | 1.12 | 0.00 | PASS |
| NETC | 2024-02 | Calendar days | 29 | 29 | 0 | PASS |
| NETC | 2024-02 | Rolling three-month average (crore) | 33.43 | 33.43 | 0.00 | PASS |
| NETC | 2024-02 | Heatmap MoM (%) | -2.40 | -2.40 | 0.00 | PASS |
| NETC | 2024-02 | Heatmap YoY (%) | 12.15 | 12.15 | 0.00 | PASS |
| NETC | 2024-03 | MoM (%) | 4.73 | 4.73 | 0.00 | PASS |
| NETC | 2024-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-03 | YoY (%) | 10.59 | 10.59 | 0.00 | PASS |
| NETC | 2024-03 | Peak month | 2024-03 | 2024-03 | — | PASS |
| NETC | 2024-03 | Peak volume (crore) | 33.87 | 33.87 | 0.00 | PASS |
| NETC | 2024-03 | Average daily transactions (crore) | 1.09 | 1.09 | 0.00 | PASS |
| NETC | 2024-03 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2024-03 | Rolling three-month average (crore) | 33.12 | 33.12 | 0.00 | PASS |
| NETC | 2024-03 | Heatmap MoM (%) | 4.73 | 4.73 | 0.00 | PASS |
| NETC | 2024-03 | Heatmap YoY (%) | 10.59 | 10.59 | 0.00 | PASS |
| NETC | 2024-04 | MoM (%) | -3.14 | -3.14 | 0.00 | PASS |
| NETC | 2024-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-04 | YoY (%) | 7.57 | 7.57 | 0.00 | PASS |
| NETC | 2024-04 | Peak month | 2024-04 | 2024-04 | — | PASS |
| NETC | 2024-04 | Peak volume (crore) | 32.81 | 32.81 | 0.00 | PASS |
| NETC | 2024-04 | Average daily transactions (crore) | 1.09 | 1.09 | 0.00 | PASS |
| NETC | 2024-04 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2024-04 | Rolling three-month average (crore) | 33.01 | 33.01 | 0.00 | PASS |
| NETC | 2024-04 | Heatmap MoM (%) | -3.14 | -3.14 | 0.00 | PASS |
| NETC | 2024-04 | Heatmap YoY (%) | 7.57 | 7.57 | 0.00 | PASS |
| NETC | 2024-05 | MoM (%) | 5.87 | 5.87 | 0.00 | PASS |
| NETC | 2024-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-05 | YoY (%) | 3.61 | 3.61 | 0.00 | PASS |
| NETC | 2024-05 | Peak month | 2024-05 | 2024-05 | — | PASS |
| NETC | 2024-05 | Peak volume (crore) | 34.74 | 34.74 | 0.00 | PASS |
| NETC | 2024-05 | Average daily transactions (crore) | 1.12 | 1.12 | 0.00 | PASS |
| NETC | 2024-05 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2024-05 | Rolling three-month average (crore) | 33.81 | 33.81 | 0.00 | PASS |
| NETC | 2024-05 | Heatmap MoM (%) | 5.87 | 5.87 | 0.00 | PASS |
| NETC | 2024-05 | Heatmap YoY (%) | 3.61 | 3.61 | 0.00 | PASS |
| NETC | 2024-06 | MoM (%) | -3.73 | -3.73 | 0.00 | PASS |
| NETC | 2024-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-06 | YoY (%) | 5.79 | 5.79 | 0.00 | PASS |
| NETC | 2024-06 | Peak month | 2024-06 | 2024-06 | — | PASS |
| NETC | 2024-06 | Peak volume (crore) | 33.44 | 33.44 | 0.00 | PASS |
| NETC | 2024-06 | Average daily transactions (crore) | 1.11 | 1.11 | 0.00 | PASS |
| NETC | 2024-06 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2024-06 | Rolling three-month average (crore) | 33.66 | 33.66 | 0.00 | PASS |
| NETC | 2024-06 | Heatmap MoM (%) | -3.73 | -3.73 | 0.00 | PASS |
| NETC | 2024-06 | Heatmap YoY (%) | 5.79 | 5.79 | 0.00 | PASS |
| NETC | 2024-07 | MoM (%) | -3.49 | -3.49 | 0.00 | PASS |
| NETC | 2024-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-07 | YoY (%) | 9.39 | 9.39 | 0.00 | PASS |
| NETC | 2024-07 | Peak month | 2024-07 | 2024-07 | — | PASS |
| NETC | 2024-07 | Peak volume (crore) | 32.27 | 32.27 | 0.00 | PASS |
| NETC | 2024-07 | Average daily transactions (crore) | 1.04 | 1.04 | 0.00 | PASS |
| NETC | 2024-07 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2024-07 | Rolling three-month average (crore) | 33.48 | 33.48 | 0.00 | PASS |
| NETC | 2024-07 | Heatmap MoM (%) | -3.49 | -3.49 | 0.00 | PASS |
| NETC | 2024-07 | Heatmap YoY (%) | 9.39 | 9.39 | 0.00 | PASS |
| NETC | 2024-08 | MoM (%) | 1.94 | 1.94 | 0.00 | PASS |
| NETC | 2024-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-08 | YoY (%) | 6.80 | 6.80 | 0.00 | PASS |
| NETC | 2024-08 | Peak month | 2024-08 | 2024-08 | — | PASS |
| NETC | 2024-08 | Peak volume (crore) | 32.90 | 32.90 | 0.00 | PASS |
| NETC | 2024-08 | Average daily transactions (crore) | 1.06 | 1.06 | 0.00 | PASS |
| NETC | 2024-08 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2024-08 | Rolling three-month average (crore) | 32.87 | 32.87 | 0.00 | PASS |
| NETC | 2024-08 | Heatmap MoM (%) | 1.94 | 1.94 | 0.00 | PASS |
| NETC | 2024-08 | Heatmap YoY (%) | 6.80 | 6.80 | 0.00 | PASS |
| NETC | 2024-09 | MoM (%) | -3.22 | -3.22 | 0.00 | PASS |
| NETC | 2024-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-09 | YoY (%) | 6.51 | 6.51 | 0.00 | PASS |
| NETC | 2024-09 | Peak month | 2024-09 | 2024-09 | — | PASS |
| NETC | 2024-09 | Peak volume (crore) | 31.84 | 31.84 | 0.00 | PASS |
| NETC | 2024-09 | Average daily transactions (crore) | 1.06 | 1.06 | 0.00 | PASS |
| NETC | 2024-09 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2024-09 | Rolling three-month average (crore) | 32.34 | 32.34 | 0.00 | PASS |
| NETC | 2024-09 | Heatmap MoM (%) | -3.22 | -3.22 | 0.00 | PASS |
| NETC | 2024-09 | Heatmap YoY (%) | 6.51 | 6.51 | 0.00 | PASS |
| NETC | 2024-10 | MoM (%) | 8.34 | 8.34 | 0.00 | PASS |
| NETC | 2024-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-10 | YoY (%) | 7.90 | 7.90 | 0.00 | PASS |
| NETC | 2024-10 | Peak month | 2024-10 | 2024-10 | — | PASS |
| NETC | 2024-10 | Peak volume (crore) | 34.50 | 34.50 | 0.00 | PASS |
| NETC | 2024-10 | Average daily transactions (crore) | 1.11 | 1.11 | 0.00 | PASS |
| NETC | 2024-10 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2024-10 | Rolling three-month average (crore) | 33.08 | 33.08 | 0.00 | PASS |
| NETC | 2024-10 | Heatmap MoM (%) | 8.34 | 8.34 | 0.00 | PASS |
| NETC | 2024-10 | Heatmap YoY (%) | 7.90 | 7.90 | 0.00 | PASS |
| NETC | 2024-11 | MoM (%) | 4.02 | 4.02 | 0.00 | PASS |
| NETC | 2024-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-11 | YoY (%) | 11.86 | 11.86 | 0.00 | PASS |
| NETC | 2024-11 | Peak month | 2024-11 | 2024-11 | — | PASS |
| NETC | 2024-11 | Peak volume (crore) | 35.88 | 35.88 | 0.00 | PASS |
| NETC | 2024-11 | Average daily transactions (crore) | 1.20 | 1.20 | 0.00 | PASS |
| NETC | 2024-11 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2024-11 | Rolling three-month average (crore) | 34.07 | 34.07 | 0.00 | PASS |
| NETC | 2024-11 | Heatmap MoM (%) | 4.02 | 4.02 | 0.00 | PASS |
| NETC | 2024-11 | Heatmap YoY (%) | 11.86 | 11.86 | 0.00 | PASS |
| NETC | 2024-12 | MoM (%) | 6.45 | 6.45 | 0.00 | PASS |
| NETC | 2024-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2024-12 | YoY (%) | 9.78 | 9.78 | 0.00 | PASS |
| NETC | 2024-12 | Peak month | 2024-12 | 2024-12 | — | PASS |
| NETC | 2024-12 | Peak volume (crore) | 38.20 | 38.20 | 0.00 | PASS |
| NETC | 2024-12 | Average daily transactions (crore) | 1.23 | 1.23 | 0.00 | PASS |
| NETC | 2024-12 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2024-12 | Rolling three-month average (crore) | 36.19 | 36.19 | 0.00 | PASS |
| NETC | 2024-12 | Heatmap MoM (%) | 6.45 | 6.45 | 0.00 | PASS |
| NETC | 2024-12 | Heatmap YoY (%) | 9.78 | 9.78 | 0.00 | PASS |
| NETC | 2025-01 | MoM (%) | -0.43 | -0.43 | 0.00 | PASS |
| NETC | 2025-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-01 | YoY (%) | 14.77 | 14.77 | 0.00 | PASS |
| NETC | 2025-01 | Peak month | 2025-01 | 2025-01 | — | PASS |
| NETC | 2025-01 | Peak volume (crore) | 38.03 | 38.03 | 0.00 | PASS |
| NETC | 2025-01 | Average daily transactions (crore) | 1.23 | 1.23 | 0.00 | PASS |
| NETC | 2025-01 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2025-01 | Rolling three-month average (crore) | 37.37 | 37.37 | 0.00 | PASS |
| NETC | 2025-01 | Heatmap MoM (%) | -0.43 | -0.43 | 0.00 | PASS |
| NETC | 2025-01 | Heatmap YoY (%) | 14.77 | 14.77 | 0.00 | PASS |
| NETC | 2025-02 | MoM (%) | 0.94 | 0.94 | 0.00 | PASS |
| NETC | 2025-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-02 | YoY (%) | 18.70 | 18.70 | 0.00 | PASS |
| NETC | 2025-02 | Peak month | 2025-02 | 2025-02 | — | PASS |
| NETC | 2025-02 | Peak volume (crore) | 38.39 | 38.39 | 0.00 | PASS |
| NETC | 2025-02 | Average daily transactions (crore) | 1.37 | 1.37 | 0.00 | PASS |
| NETC | 2025-02 | Calendar days | 28 | 28 | 0 | PASS |
| NETC | 2025-02 | Rolling three-month average (crore) | 38.21 | 38.21 | 0.00 | PASS |
| NETC | 2025-02 | Heatmap MoM (%) | 0.94 | 0.94 | 0.00 | PASS |
| NETC | 2025-02 | Heatmap YoY (%) | 18.70 | 18.70 | 0.00 | PASS |
| NETC | 2025-03 | MoM (%) | -1.25 | -1.25 | 0.00 | PASS |
| NETC | 2025-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-03 | YoY (%) | 11.92 | 11.92 | 0.00 | PASS |
| NETC | 2025-03 | Peak month | 2025-03 | 2025-03 | — | PASS |
| NETC | 2025-03 | Peak volume (crore) | 37.91 | 37.91 | 0.00 | PASS |
| NETC | 2025-03 | Average daily transactions (crore) | 1.22 | 1.22 | 0.00 | PASS |
| NETC | 2025-03 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2025-03 | Rolling three-month average (crore) | 38.11 | 38.11 | 0.00 | PASS |
| NETC | 2025-03 | Heatmap MoM (%) | -1.25 | -1.25 | 0.00 | PASS |
| NETC | 2025-03 | Heatmap YoY (%) | 11.92 | 11.92 | 0.00 | PASS |
| NETC | 2025-04 | MoM (%) | 0.92 | 0.92 | 0.00 | PASS |
| NETC | 2025-04 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-04 | YoY (%) | 16.60 | 16.60 | 0.00 | PASS |
| NETC | 2025-04 | Peak month | 2025-04 | 2025-04 | — | PASS |
| NETC | 2025-04 | Peak volume (crore) | 38.26 | 38.26 | 0.00 | PASS |
| NETC | 2025-04 | Average daily transactions (crore) | 1.28 | 1.28 | 0.00 | PASS |
| NETC | 2025-04 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2025-04 | Rolling three-month average (crore) | 38.19 | 38.19 | 0.00 | PASS |
| NETC | 2025-04 | Heatmap MoM (%) | 0.92 | 0.92 | 0.00 | PASS |
| NETC | 2025-04 | Heatmap YoY (%) | 16.60 | 16.60 | 0.00 | PASS |
| NETC | 2025-05 | MoM (%) | 5.71 | 5.71 | 0.00 | PASS |
| NETC | 2025-05 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-05 | YoY (%) | 16.43 | 16.43 | 0.00 | PASS |
| NETC | 2025-05 | Peak month | 2025-05 | 2025-05 | — | PASS |
| NETC | 2025-05 | Peak volume (crore) | 40.44 | 40.44 | 0.00 | PASS |
| NETC | 2025-05 | Average daily transactions (crore) | 1.30 | 1.30 | 0.00 | PASS |
| NETC | 2025-05 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2025-05 | Rolling three-month average (crore) | 38.87 | 38.87 | 0.00 | PASS |
| NETC | 2025-05 | Heatmap MoM (%) | 5.71 | 5.71 | 0.00 | PASS |
| NETC | 2025-05 | Heatmap YoY (%) | 16.43 | 16.43 | 0.00 | PASS |
| NETC | 2025-06 | MoM (%) | -4.49 | -4.49 | 0.00 | PASS |
| NETC | 2025-06 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-06 | YoY (%) | 15.51 | 15.51 | 0.00 | PASS |
| NETC | 2025-06 | Peak month | 2025-06 | 2025-06 | — | PASS |
| NETC | 2025-06 | Peak volume (crore) | 38.63 | 38.63 | 0.00 | PASS |
| NETC | 2025-06 | Average daily transactions (crore) | 1.29 | 1.29 | 0.00 | PASS |
| NETC | 2025-06 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2025-06 | Rolling three-month average (crore) | 39.11 | 39.11 | 0.00 | PASS |
| NETC | 2025-06 | Heatmap MoM (%) | -4.49 | -4.49 | 0.00 | PASS |
| NETC | 2025-06 | Heatmap YoY (%) | 15.51 | 15.51 | 0.00 | PASS |
| NETC | 2025-07 | MoM (%) | -4.06 | -4.06 | 0.00 | PASS |
| NETC | 2025-07 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-07 | YoY (%) | 14.83 | 14.83 | 0.00 | PASS |
| NETC | 2025-07 | Peak month | 2025-07 | 2025-07 | — | PASS |
| NETC | 2025-07 | Peak volume (crore) | 37.06 | 37.06 | 0.00 | PASS |
| NETC | 2025-07 | Average daily transactions (crore) | 1.20 | 1.20 | 0.00 | PASS |
| NETC | 2025-07 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2025-07 | Rolling three-month average (crore) | 38.71 | 38.71 | 0.00 | PASS |
| NETC | 2025-07 | Heatmap MoM (%) | -4.06 | -4.06 | 0.00 | PASS |
| NETC | 2025-07 | Heatmap YoY (%) | 14.83 | 14.83 | 0.00 | PASS |
| NETC | 2025-08 | MoM (%) | 0.02 | 0.02 | 0.00 | PASS |
| NETC | 2025-08 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-08 | YoY (%) | 12.67 | 12.67 | 0.00 | PASS |
| NETC | 2025-08 | Peak month | 2025-08 | 2025-08 | — | PASS |
| NETC | 2025-08 | Peak volume (crore) | 37.07 | 37.07 | 0.00 | PASS |
| NETC | 2025-08 | Average daily transactions (crore) | 1.20 | 1.20 | 0.00 | PASS |
| NETC | 2025-08 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2025-08 | Rolling three-month average (crore) | 37.59 | 37.59 | 0.00 | PASS |
| NETC | 2025-08 | Heatmap MoM (%) | 0.02 | 0.02 | 0.00 | PASS |
| NETC | 2025-08 | Heatmap YoY (%) | 12.67 | 12.67 | 0.00 | PASS |
| NETC | 2025-09 | MoM (%) | -10.23 | -10.23 | 0.00 | PASS |
| NETC | 2025-09 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-09 | YoY (%) | 4.51 | 4.51 | 0.00 | PASS |
| NETC | 2025-09 | Peak month | 2025-09 | 2025-09 | — | PASS |
| NETC | 2025-09 | Peak volume (crore) | 33.28 | 33.28 | 0.00 | PASS |
| NETC | 2025-09 | Average daily transactions (crore) | 1.11 | 1.11 | 0.00 | PASS |
| NETC | 2025-09 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2025-09 | Rolling three-month average (crore) | 35.80 | 35.80 | 0.00 | PASS |
| NETC | 2025-09 | Heatmap MoM (%) | -10.23 | -10.23 | 0.00 | PASS |
| NETC | 2025-09 | Heatmap YoY (%) | 4.51 | 4.51 | 0.00 | PASS |
| NETC | 2025-10 | MoM (%) | 8.47 | 8.47 | 0.00 | PASS |
| NETC | 2025-10 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-10 | YoY (%) | 4.63 | 4.63 | 0.00 | PASS |
| NETC | 2025-10 | Peak month | 2025-10 | 2025-10 | — | PASS |
| NETC | 2025-10 | Peak volume (crore) | 36.09 | 36.09 | 0.00 | PASS |
| NETC | 2025-10 | Average daily transactions (crore) | 1.16 | 1.16 | 0.00 | PASS |
| NETC | 2025-10 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2025-10 | Rolling three-month average (crore) | 35.48 | 35.48 | 0.00 | PASS |
| NETC | 2025-10 | Heatmap MoM (%) | 8.47 | 8.47 | 0.00 | PASS |
| NETC | 2025-10 | Heatmap YoY (%) | 4.63 | 4.63 | 0.00 | PASS |
| NETC | 2025-11 | MoM (%) | 2.34 | 2.34 | 0.00 | PASS |
| NETC | 2025-11 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-11 | YoY (%) | 2.94 | 2.94 | 0.00 | PASS |
| NETC | 2025-11 | Peak month | 2025-11 | 2025-11 | — | PASS |
| NETC | 2025-11 | Peak volume (crore) | 36.94 | 36.94 | 0.00 | PASS |
| NETC | 2025-11 | Average daily transactions (crore) | 1.23 | 1.23 | 0.00 | PASS |
| NETC | 2025-11 | Calendar days | 30 | 30 | 0 | PASS |
| NETC | 2025-11 | Rolling three-month average (crore) | 35.44 | 35.44 | 0.00 | PASS |
| NETC | 2025-11 | Heatmap MoM (%) | 2.34 | 2.34 | 0.00 | PASS |
| NETC | 2025-11 | Heatmap YoY (%) | 2.94 | 2.94 | 0.00 | PASS |
| NETC | 2025-12 | MoM (%) | 3.87 | 3.87 | 0.00 | PASS |
| NETC | 2025-12 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2025-12 | YoY (%) | 0.45 | 0.45 | 0.00 | PASS |
| NETC | 2025-12 | Peak month | 2025-12 | 2025-12 | — | PASS |
| NETC | 2025-12 | Peak volume (crore) | 38.37 | 38.37 | 0.00 | PASS |
| NETC | 2025-12 | Average daily transactions (crore) | 1.24 | 1.24 | 0.00 | PASS |
| NETC | 2025-12 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2025-12 | Rolling three-month average (crore) | 37.13 | 37.13 | 0.00 | PASS |
| NETC | 2025-12 | Heatmap MoM (%) | 3.87 | 3.87 | 0.00 | PASS |
| NETC | 2025-12 | Heatmap YoY (%) | 0.45 | 0.45 | 0.00 | PASS |
| NETC | 2026-01 | MoM (%) | -2.68 | -2.68 | 0.00 | PASS |
| NETC | 2026-01 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2026-01 | YoY (%) | -1.82 | -1.82 | 0.00 | PASS |
| NETC | 2026-01 | Peak month | 2026-01 | 2026-01 | — | PASS |
| NETC | 2026-01 | Peak volume (crore) | 37.34 | 37.34 | 0.00 | PASS |
| NETC | 2026-01 | Average daily transactions (crore) | 1.20 | 1.20 | 0.00 | PASS |
| NETC | 2026-01 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2026-01 | Rolling three-month average (crore) | 37.55 | 37.55 | 0.00 | PASS |
| NETC | 2026-01 | Heatmap MoM (%) | -2.68 | -2.68 | 0.00 | PASS |
| NETC | 2026-01 | Heatmap YoY (%) | -1.82 | -1.82 | 0.00 | PASS |
| NETC | 2026-02 | MoM (%) | -6.15 | -6.15 | 0.00 | PASS |
| NETC | 2026-02 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2026-02 | YoY (%) | -8.72 | -8.72 | 0.00 | PASS |
| NETC | 2026-02 | Peak month | 2026-02 | 2026-02 | — | PASS |
| NETC | 2026-02 | Peak volume (crore) | 35.04 | 35.04 | 0.00 | PASS |
| NETC | 2026-02 | Average daily transactions (crore) | 1.25 | 1.25 | 0.00 | PASS |
| NETC | 2026-02 | Calendar days | 28 | 28 | 0 | PASS |
| NETC | 2026-02 | Rolling three-month average (crore) | 36.92 | 36.92 | 0.00 | PASS |
| NETC | 2026-02 | Heatmap MoM (%) | -6.15 | -6.15 | 0.00 | PASS |
| NETC | 2026-02 | Heatmap YoY (%) | -8.72 | -8.72 | 0.00 | PASS |
| NETC | 2026-03 | MoM (%) | 3.80 | 3.80 | 0.00 | PASS |
| NETC | 2026-03 | Financial-year CAGR (%) | BLANK | BLANK | — | PASS |
| NETC | 2026-03 | YoY (%) | -4.05 | -4.05 | 0.00 | PASS |
| NETC | 2026-03 | Peak month | 2026-03 | 2026-03 | — | PASS |
| NETC | 2026-03 | Peak volume (crore) | 36.38 | 36.38 | 0.00 | PASS |
| NETC | 2026-03 | Average daily transactions (crore) | 1.17 | 1.17 | 0.00 | PASS |
| NETC | 2026-03 | Calendar days | 31 | 31 | 0 | PASS |
| NETC | 2026-03 | Rolling three-month average (crore) | 36.25 | 36.25 | 0.00 | PASS |
| NETC | 2026-03 | Heatmap MoM (%) | 3.80 | 3.80 | 0.00 | PASS |
| NETC | 2026-03 | Heatmap YoY (%) | -4.05 | -4.05 | 0.00 | PASS |
| IMPS | 2021-04 | Published MySQL MoM (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-04 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-04 | Published MySQL MoM (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-04 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-04 | Published MySQL MoM (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-04 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-05 | Published MySQL MoM (%) | -13.36 | -13.36 | 0.00 | PASS |
| IMPS | 2021-05 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-05 | Published MySQL MoM (%) | -29.11 | -29.11 | 0.00 | PASS |
| NETC | 2021-05 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-05 | Published MySQL MoM (%) | -3.84 | -3.84 | 0.00 | PASS |
| UPI | 2021-05 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-06 | Published MySQL MoM (%) | 8.56 | 8.56 | 0.00 | PASS |
| IMPS | 2021-06 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-06 | Published MySQL MoM (%) | 35.53 | 35.53 | 0.00 | PASS |
| NETC | 2021-06 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-06 | Published MySQL MoM (%) | 10.55 | 10.55 | 0.00 | PASS |
| UPI | 2021-06 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-07 | Published MySQL MoM (%) | 15.14 | 15.14 | 0.00 | PASS |
| IMPS | 2021-07 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-07 | Published MySQL MoM (%) | 21.84 | 21.84 | 0.00 | PASS |
| NETC | 2021-07 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-07 | Published MySQL MoM (%) | 15.68 | 15.68 | 0.00 | PASS |
| UPI | 2021-07 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-08 | Published MySQL MoM (%) | 8.56 | 8.56 | 0.00 | PASS |
| IMPS | 2021-08 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-08 | Published MySQL MoM (%) | 4.61 | 4.61 | 0.00 | PASS |
| NETC | 2021-08 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-08 | Published MySQL MoM (%) | 9.47 | 9.47 | 0.00 | PASS |
| UPI | 2021-08 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-09 | Published MySQL MoM (%) | 1.36 | 1.36 | 0.00 | PASS |
| IMPS | 2021-09 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-09 | Published MySQL MoM (%) | -3.77 | -3.77 | 0.00 | PASS |
| NETC | 2021-09 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-09 | Published MySQL MoM (%) | 2.78 | 2.78 | 0.00 | PASS |
| UPI | 2021-09 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-10 | Published MySQL MoM (%) | 11.90 | 11.90 | 0.00 | PASS |
| IMPS | 2021-10 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-10 | Published MySQL MoM (%) | 10.65 | 10.65 | 0.00 | PASS |
| NETC | 2021-10 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-10 | Published MySQL MoM (%) | 15.44 | 15.44 | 0.00 | PASS |
| UPI | 2021-10 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-11 | Published MySQL MoM (%) | -4.32 | -4.32 | 0.00 | PASS |
| IMPS | 2021-11 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-11 | Published MySQL MoM (%) | -0.05 | -0.05 | 0.00 | PASS |
| NETC | 2021-11 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-11 | Published MySQL MoM (%) | -0.76 | -0.76 | 0.00 | PASS |
| UPI | 2021-11 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2021-12 | Published MySQL MoM (%) | 7.51 | 7.51 | 0.00 | PASS |
| IMPS | 2021-12 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2021-12 | Published MySQL MoM (%) | 13.05 | 13.05 | 0.00 | PASS |
| NETC | 2021-12 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2021-12 | Published MySQL MoM (%) | 9.07 | 9.07 | 0.00 | PASS |
| UPI | 2021-12 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-01 | Published MySQL MoM (%) | -0.63 | -0.63 | 0.00 | PASS |
| IMPS | 2022-01 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-01 | Published MySQL MoM (%) | -4.57 | -4.57 | 0.00 | PASS |
| NETC | 2022-01 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-01 | Published MySQL MoM (%) | 1.11 | 1.11 | 0.00 | PASS |
| UPI | 2022-01 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-02 | Published MySQL MoM (%) | -4.37 | -4.37 | 0.00 | PASS |
| IMPS | 2022-02 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-02 | Published MySQL MoM (%) | 5.47 | 5.47 | 0.00 | PASS |
| NETC | 2022-02 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-02 | Published MySQL MoM (%) | -1.94 | -1.94 | 0.00 | PASS |
| UPI | 2022-02 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-03 | Published MySQL MoM (%) | 16.88 | 16.88 | 0.00 | PASS |
| IMPS | 2022-03 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| NETC | 2022-03 | Published MySQL MoM (%) | 10.99 | 10.99 | 0.00 | PASS |
| NETC | 2022-03 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| UPI | 2022-03 | Published MySQL MoM (%) | 19.40 | 19.40 | 0.00 | PASS |
| UPI | 2022-03 | Published MySQL YoY (%) | BLANK | BLANK | — | PASS |
| IMPS | 2022-04 | Published MySQL MoM (%) | -4.14 | -4.14 | 0.00 | PASS |
| IMPS | 2022-04 | Published MySQL YoY (%) | 46.03 | 46.03 | 0.00 | PASS |
| NETC | 2022-04 | Published MySQL MoM (%) | -1.86 | -1.86 | 0.00 | PASS |
| NETC | 2022-04 | Published MySQL YoY (%) | 61.51 | 61.51 | 0.00 | PASS |
| UPI | 2022-04 | Published MySQL MoM (%) | 3.28 | 3.28 | 0.00 | PASS |
| UPI | 2022-04 | Published MySQL YoY (%) | 111.39 | 111.39 | 0.00 | PASS |
| IMPS | 2022-05 | Published MySQL MoM (%) | 2.80 | 2.80 | 0.00 | PASS |
| IMPS | 2022-05 | Published MySQL YoY (%) | 73.26 | 73.26 | 0.00 | PASS |
| NETC | 2022-05 | Published MySQL MoM (%) | 7.53 | 7.53 | 0.00 | PASS |
| NETC | 2022-05 | Published MySQL YoY (%) | 144.99 | 144.99 | 0.00 | PASS |
| UPI | 2022-05 | Published MySQL MoM (%) | 6.67 | 6.67 | 0.00 | PASS |
| UPI | 2022-05 | Published MySQL YoY (%) | 134.50 | 134.50 | 0.00 | PASS |
| IMPS | 2022-06 | Published MySQL MoM (%) | -6.00 | -6.00 | 0.00 | PASS |
| IMPS | 2022-06 | Published MySQL YoY (%) | 50.02 | 50.02 | 0.00 | PASS |
| NETC | 2022-06 | Published MySQL MoM (%) | -2.60 | -2.60 | 0.00 | PASS |
| NETC | 2022-06 | Published MySQL YoY (%) | 76.07 | 76.07 | 0.00 | PASS |
| UPI | 2022-06 | Published MySQL MoM (%) | -1.55 | -1.55 | 0.00 | PASS |
| UPI | 2022-06 | Published MySQL YoY (%) | 108.82 | 108.82 | 0.00 | PASS |
| IMPS | 2022-07 | Published MySQL MoM (%) | 1.13 | 1.13 | 0.00 | PASS |
| IMPS | 2022-07 | Published MySQL YoY (%) | 31.76 | 31.76 | 0.00 | PASS |
| NETC | 2022-07 | Published MySQL MoM (%) | -4.60 | -4.60 | 0.00 | PASS |
| NETC | 2022-07 | Published MySQL YoY (%) | 37.86 | 37.86 | 0.00 | PASS |
| UPI | 2022-07 | Published MySQL MoM (%) | 7.26 | 7.26 | 0.00 | PASS |
| UPI | 2022-07 | Published MySQL YoY (%) | 93.62 | 93.62 | 0.00 | PASS |
| IMPS | 2022-08 | Published MySQL MoM (%) | 1.32 | 1.32 | 0.00 | PASS |
| IMPS | 2022-08 | Published MySQL YoY (%) | 22.96 | 22.96 | 0.00 | PASS |
| NETC | 2022-08 | Published MySQL MoM (%) | 2.57 | 2.57 | 0.00 | PASS |
| NETC | 2022-08 | Published MySQL YoY (%) | 35.17 | 35.17 | 0.00 | PASS |
| UPI | 2022-08 | Published MySQL MoM (%) | 4.63 | 4.63 | 0.00 | PASS |
| UPI | 2022-08 | Published MySQL YoY (%) | 85.05 | 85.05 | 0.00 | PASS |
| IMPS | 2022-09 | Published MySQL MoM (%) | -0.90 | -0.90 | 0.00 | PASS |
| IMPS | 2022-09 | Published MySQL YoY (%) | 20.22 | 20.22 | 0.00 | PASS |
| NETC | 2022-09 | Published MySQL MoM (%) | -4.71 | -4.71 | 0.00 | PASS |
| NETC | 2022-09 | Published MySQL YoY (%) | 33.85 | 33.85 | 0.00 | PASS |
| UPI | 2022-09 | Published MySQL MoM (%) | 3.06 | 3.06 | 0.00 | PASS |
| UPI | 2022-09 | Published MySQL YoY (%) | 85.56 | 85.56 | 0.00 | PASS |
| IMPS | 2022-10 | Published MySQL MoM (%) | 4.27 | 4.27 | 0.00 | PASS |
| IMPS | 2022-10 | Published MySQL YoY (%) | 12.03 | 12.03 | 0.00 | PASS |
| NETC | 2022-10 | Published MySQL MoM (%) | 9.20 | 9.20 | 0.00 | PASS |
| NETC | 2022-10 | Published MySQL YoY (%) | 32.10 | 32.10 | 0.00 | PASS |
| UPI | 2022-10 | Published MySQL MoM (%) | 7.74 | 7.74 | 0.00 | PASS |
| UPI | 2022-10 | Published MySQL YoY (%) | 73.17 | 73.17 | 0.00 | PASS |
| IMPS | 2022-11 | Published MySQL MoM (%) | -3.93 | -3.93 | 0.00 | PASS |
| IMPS | 2022-11 | Published MySQL YoY (%) | 12.48 | 12.48 | 0.00 | PASS |
| NETC | 2022-11 | Published MySQL MoM (%) | 0.94 | 0.94 | 0.00 | PASS |
| NETC | 2022-11 | Published MySQL YoY (%) | 33.40 | 33.40 | 0.00 | PASS |
| UPI | 2022-11 | Published MySQL MoM (%) | 0.06 | 0.06 | 0.00 | PASS |
| UPI | 2022-11 | Published MySQL YoY (%) | 74.60 | 74.60 | 0.00 | PASS |
| IMPS | 2022-12 | Published MySQL MoM (%) | 4.82 | 4.82 | 0.00 | PASS |
| IMPS | 2022-12 | Published MySQL YoY (%) | 9.68 | 9.68 | 0.00 | PASS |
| NETC | 2022-12 | Published MySQL MoM (%) | 7.83 | 7.83 | 0.00 | PASS |
| NETC | 2022-12 | Published MySQL YoY (%) | 27.24 | 27.24 | 0.00 | PASS |
| UPI | 2022-12 | Published MySQL MoM (%) | 7.11 | 7.11 | 0.00 | PASS |
| UPI | 2022-12 | Published MySQL YoY (%) | 71.46 | 71.46 | 0.00 | PASS |
| IMPS | 2023-01 | Published MySQL MoM (%) | -2.33 | -2.33 | 0.00 | PASS |
| IMPS | 2023-01 | Published MySQL YoY (%) | 7.80 | 7.80 | 0.00 | PASS |
| NETC | 2023-01 | Published MySQL MoM (%) | -2.32 | -2.32 | 0.00 | PASS |
| NETC | 2023-01 | Published MySQL YoY (%) | 30.23 | 30.23 | 0.00 | PASS |
| UPI | 2023-01 | Published MySQL MoM (%) | 2.65 | 2.65 | 0.00 | PASS |
| UPI | 2023-01 | Published MySQL YoY (%) | 74.07 | 74.07 | 0.00 | PASS |
| IMPS | 2023-02 | Published MySQL MoM (%) | -5.62 | -5.62 | 0.00 | PASS |
| IMPS | 2023-02 | Published MySQL YoY (%) | 6.39 | 6.39 | 0.00 | PASS |
| NETC | 2023-02 | Published MySQL MoM (%) | -4.14 | -4.14 | 0.00 | PASS |
| NETC | 2023-02 | Published MySQL YoY (%) | 18.37 | 18.37 | 0.00 | PASS |
| UPI | 2023-02 | Published MySQL MoM (%) | -6.25 | -6.25 | 0.00 | PASS |
| UPI | 2023-02 | Published MySQL YoY (%) | 66.42 | 66.42 | 0.00 | PASS |
| IMPS | 2023-03 | Published MySQL MoM (%) | 11.00 | 11.00 | 0.00 | PASS |
| IMPS | 2023-03 | Published MySQL YoY (%) | 1.03 | 1.03 | 0.00 | PASS |
| NETC | 2023-03 | Published MySQL MoM (%) | 6.21 | 6.21 | 0.00 | PASS |
| NETC | 2023-03 | Published MySQL YoY (%) | 13.27 | 13.27 | 0.00 | PASS |
| UPI | 2023-03 | Published MySQL MoM (%) | 15.27 | 15.27 | 0.00 | PASS |
| UPI | 2023-03 | Published MySQL YoY (%) | 60.67 | 60.67 | 0.00 | PASS |
| IMPS | 2023-04 | Published MySQL MoM (%) | -0.25 | -0.25 | 0.00 | PASS |
| IMPS | 2023-04 | Published MySQL YoY (%) | 5.13 | 5.13 | 0.00 | PASS |
| NETC | 2023-04 | Published MySQL MoM (%) | -0.42 | -0.42 | 0.00 | PASS |
| NETC | 2023-04 | Published MySQL YoY (%) | 14.93 | 14.93 | 0.00 | PASS |
| UPI | 2023-04 | Published MySQL MoM (%) | 2.05 | 2.05 | 0.00 | PASS |
| UPI | 2023-04 | Published MySQL YoY (%) | 58.75 | 58.75 | 0.00 | PASS |
| IMPS | 2023-05 | Published MySQL MoM (%) | 0.84 | 0.84 | 0.00 | PASS |
| IMPS | 2023-05 | Published MySQL YoY (%) | 3.13 | 3.13 | 0.00 | PASS |
| NETC | 2023-05 | Published MySQL MoM (%) | 9.91 | 9.91 | 0.00 | PASS |
| NETC | 2023-05 | Published MySQL YoY (%) | 17.48 | 17.48 | 0.00 | PASS |
| UPI | 2023-05 | Published MySQL MoM (%) | 6.23 | 6.23 | 0.00 | PASS |
| UPI | 2023-05 | Published MySQL YoY (%) | 58.10 | 58.10 | 0.00 | PASS |
| IMPS | 2023-06 | Published MySQL MoM (%) | -6.38 | -6.38 | 0.00 | PASS |
| IMPS | 2023-06 | Published MySQL YoY (%) | 2.72 | 2.72 | 0.00 | PASS |
| NETC | 2023-06 | Published MySQL MoM (%) | -5.71 | -5.71 | 0.00 | PASS |
| NETC | 2023-06 | Published MySQL YoY (%) | 13.74 | 13.74 | 0.00 | PASS |
| UPI | 2023-06 | Published MySQL MoM (%) | -0.85 | -0.85 | 0.00 | PASS |
| UPI | 2023-06 | Published MySQL YoY (%) | 59.23 | 59.23 | 0.00 | PASS |
| IMPS | 2023-07 | Published MySQL MoM (%) | 4.62 | 4.62 | 0.00 | PASS |
| IMPS | 2023-07 | Published MySQL YoY (%) | 6.27 | 6.27 | 0.00 | PASS |
| NETC | 2023-07 | Published MySQL MoM (%) | -6.67 | -6.67 | 0.00 | PASS |
| NETC | 2023-07 | Published MySQL YoY (%) | 11.27 | 11.27 | 0.00 | PASS |
| UPI | 2023-07 | Published MySQL MoM (%) | 6.74 | 6.74 | 0.00 | PASS |
| UPI | 2023-07 | Published MySQL YoY (%) | 58.46 | 58.46 | 0.00 | PASS |
| IMPS | 2023-08 | Published MySQL MoM (%) | -0.11 | -0.11 | 0.00 | PASS |
| IMPS | 2023-08 | Published MySQL YoY (%) | 4.77 | 4.77 | 0.00 | PASS |
| NETC | 2023-08 | Published MySQL MoM (%) | 4.41 | 4.41 | 0.00 | PASS |
| NETC | 2023-08 | Published MySQL YoY (%) | 13.26 | 13.26 | 0.00 | PASS |
| UPI | 2023-08 | Published MySQL MoM (%) | 6.24 | 6.24 | 0.00 | PASS |
| UPI | 2023-08 | Published MySQL YoY (%) | 60.89 | 60.89 | 0.00 | PASS |
| IMPS | 2023-09 | Published MySQL MoM (%) | -3.32 | -3.32 | 0.00 | PASS |
| IMPS | 2023-09 | Published MySQL YoY (%) | 2.21 | 2.21 | 0.00 | PASS |
| NETC | 2023-09 | Published MySQL MoM (%) | -2.95 | -2.95 | 0.00 | PASS |
| NETC | 2023-09 | Published MySQL YoY (%) | 15.36 | 15.36 | 0.00 | PASS |
| UPI | 2023-09 | Published MySQL MoM (%) | -0.29 | -0.29 | 0.00 | PASS |
| UPI | 2023-09 | Published MySQL YoY (%) | 55.67 | 55.67 | 0.00 | PASS |
| IMPS | 2023-10 | Published MySQL MoM (%) | 4.22 | 4.22 | 0.00 | PASS |
| IMPS | 2023-10 | Published MySQL YoY (%) | 2.16 | 2.16 | 0.00 | PASS |
| NETC | 2023-10 | Published MySQL MoM (%) | 6.94 | 6.94 | 0.00 | PASS |
| NETC | 2023-10 | Published MySQL YoY (%) | 12.97 | 12.97 | 0.00 | PASS |
| UPI | 2023-10 | Published MySQL MoM (%) | 8.08 | 8.08 | 0.00 | PASS |
| UPI | 2023-10 | Published MySQL YoY (%) | 56.17 | 56.17 | 0.00 | PASS |
| IMPS | 2023-11 | Published MySQL MoM (%) | -4.16 | -4.16 | 0.00 | PASS |
| IMPS | 2023-11 | Published MySQL YoY (%) | 1.92 | 1.92 | 0.00 | PASS |
| NETC | 2023-11 | Published MySQL MoM (%) | 0.35 | 0.35 | 0.00 | PASS |
| NETC | 2023-11 | Published MySQL YoY (%) | 12.31 | 12.31 | 0.00 | PASS |
| UPI | 2023-11 | Published MySQL MoM (%) | -1.52 | -1.52 | 0.00 | PASS |
| UPI | 2023-11 | Published MySQL YoY (%) | 53.71 | 53.71 | 0.00 | PASS |
| IMPS | 2023-12 | Published MySQL MoM (%) | 5.59 | 5.59 | 0.00 | PASS |
| IMPS | 2023-12 | Published MySQL YoY (%) | 2.67 | 2.67 | 0.00 | PASS |
| NETC | 2023-12 | Published MySQL MoM (%) | 8.47 | 8.47 | 0.00 | PASS |
| NETC | 2023-12 | Published MySQL YoY (%) | 12.97 | 12.97 | 0.00 | PASS |
| UPI | 2023-12 | Published MySQL MoM (%) | 6.99 | 6.99 | 0.00 | PASS |
| UPI | 2023-12 | Published MySQL YoY (%) | 53.53 | 53.53 | 0.00 | PASS |
| IMPS | 2024-01 | Published MySQL MoM (%) | 2.00 | 2.00 | 0.00 | PASS |
| IMPS | 2024-01 | Published MySQL YoY (%) | 7.22 | 7.22 | 0.00 | PASS |
| NETC | 2024-01 | Published MySQL MoM (%) | -4.76 | -4.76 | 0.00 | PASS |
| NETC | 2024-01 | Published MySQL YoY (%) | 10.15 | 10.15 | 0.00 | PASS |
| UPI | 2024-01 | Published MySQL MoM (%) | 1.52 | 1.52 | 0.00 | PASS |
| UPI | 2024-01 | Published MySQL YoY (%) | 51.84 | 51.84 | 0.00 | PASS |
| IMPS | 2024-02 | Published MySQL MoM (%) | 5.08 | 5.08 | 0.00 | PASS |
| IMPS | 2024-02 | Published MySQL YoY (%) | 19.39 | 19.39 | 0.00 | PASS |
| NETC | 2024-02 | Published MySQL MoM (%) | -2.40 | -2.40 | 0.00 | PASS |
| NETC | 2024-02 | Published MySQL YoY (%) | 12.15 | 12.15 | 0.00 | PASS |
| UPI | 2024-02 | Published MySQL MoM (%) | -0.82 | -0.82 | 0.00 | PASS |
| UPI | 2024-02 | Published MySQL YoY (%) | 60.62 | 60.62 | 0.00 | PASS |
| IMPS | 2024-03 | Published MySQL MoM (%) | 8.61 | 8.61 | 0.00 | PASS |
| IMPS | 2024-03 | Published MySQL YoY (%) | 16.81 | 16.81 | 0.00 | PASS |
| NETC | 2024-03 | Published MySQL MoM (%) | 4.73 | 4.73 | 0.00 | PASS |
| NETC | 2024-03 | Published MySQL YoY (%) | 10.59 | 10.59 | 0.00 | PASS |
| UPI | 2024-03 | Published MySQL MoM (%) | 11.05 | 11.05 | 0.00 | PASS |
| UPI | 2024-03 | Published MySQL YoY (%) | 54.74 | 54.74 | 0.00 | PASS |
| IMPS | 2024-04 | Published MySQL MoM (%) | -5.21 | -5.21 | 0.00 | PASS |
| IMPS | 2024-04 | Published MySQL YoY (%) | 11.00 | 11.00 | 0.00 | PASS |
| NETC | 2024-04 | Published MySQL MoM (%) | -3.14 | -3.14 | 0.00 | PASS |
| NETC | 2024-04 | Published MySQL YoY (%) | 7.57 | 7.57 | 0.00 | PASS |
| UPI | 2024-04 | Published MySQL MoM (%) | -1.01 | -1.01 | 0.00 | PASS |
| UPI | 2024-04 | Published MySQL YoY (%) | 50.10 | 50.10 | 0.00 | PASS |
| IMPS | 2024-05 | Published MySQL MoM (%) | 1.33 | 1.33 | 0.00 | PASS |
| IMPS | 2024-05 | Published MySQL YoY (%) | 11.54 | 11.54 | 0.00 | PASS |
| NETC | 2024-05 | Published MySQL MoM (%) | 5.87 | 5.87 | 0.00 | PASS |
| NETC | 2024-05 | Published MySQL YoY (%) | 3.61 | 3.61 | 0.00 | PASS |
| UPI | 2024-05 | Published MySQL MoM (%) | 5.50 | 5.50 | 0.00 | PASS |
| UPI | 2024-05 | Published MySQL YoY (%) | 49.08 | 49.08 | 0.00 | PASS |
| IMPS | 2024-06 | Published MySQL MoM (%) | -7.34 | -7.34 | 0.00 | PASS |
| IMPS | 2024-06 | Published MySQL YoY (%) | 10.39 | 10.39 | 0.00 | PASS |
| NETC | 2024-06 | Published MySQL MoM (%) | -3.73 | -3.73 | 0.00 | PASS |
| NETC | 2024-06 | Published MySQL YoY (%) | 5.79 | 5.79 | 0.00 | PASS |
| UPI | 2024-06 | Published MySQL MoM (%) | -1.07 | -1.07 | 0.00 | PASS |
| UPI | 2024-06 | Published MySQL YoY (%) | 48.74 | 48.74 | 0.00 | PASS |
| IMPS | 2024-07 | Published MySQL MoM (%) | -5.12 | -5.12 | 0.00 | PASS |
| IMPS | 2024-07 | Published MySQL YoY (%) | 0.12 | 0.12 | 0.00 | PASS |
| NETC | 2024-07 | Published MySQL MoM (%) | -3.49 | -3.49 | 0.00 | PASS |
| NETC | 2024-07 | Published MySQL YoY (%) | 9.39 | 9.39 | 0.00 | PASS |
| UPI | 2024-07 | Published MySQL MoM (%) | 3.96 | 3.96 | 0.00 | PASS |
| UPI | 2024-07 | Published MySQL YoY (%) | 44.87 | 44.87 | 0.00 | PASS |
| IMPS | 2024-08 | Published MySQL MoM (%) | -7.54 | -7.54 | 0.00 | PASS |
| IMPS | 2024-08 | Published MySQL YoY (%) | -7.32 | -7.32 | 0.00 | PASS |
| NETC | 2024-08 | Published MySQL MoM (%) | 1.94 | 1.94 | 0.00 | PASS |
| NETC | 2024-08 | Published MySQL YoY (%) | 6.80 | 6.80 | 0.00 | PASS |
| UPI | 2024-08 | Published MySQL MoM (%) | 3.65 | 3.65 | 0.00 | PASS |
| UPI | 2024-08 | Published MySQL YoY (%) | 41.35 | 41.35 | 0.00 | PASS |
| IMPS | 2024-09 | Published MySQL MoM (%) | -5.16 | -5.16 | 0.00 | PASS |
| IMPS | 2024-09 | Published MySQL YoY (%) | -9.09 | -9.09 | 0.00 | PASS |
| NETC | 2024-09 | Published MySQL MoM (%) | -3.22 | -3.22 | 0.00 | PASS |
| NETC | 2024-09 | Published MySQL YoY (%) | 6.51 | 6.51 | 0.00 | PASS |
| UPI | 2024-09 | Published MySQL MoM (%) | 0.53 | 0.53 | 0.00 | PASS |
| UPI | 2024-09 | Published MySQL YoY (%) | 42.50 | 42.50 | 0.00 | PASS |
| IMPS | 2024-10 | Published MySQL MoM (%) | 8.58 | 8.58 | 0.00 | PASS |
| IMPS | 2024-10 | Published MySQL YoY (%) | -5.29 | -5.29 | 0.00 | PASS |
| NETC | 2024-10 | Published MySQL MoM (%) | 8.34 | 8.34 | 0.00 | PASS |
| NETC | 2024-10 | Published MySQL YoY (%) | 7.90 | 7.90 | 0.00 | PASS |
| UPI | 2024-10 | Published MySQL MoM (%) | 10.26 | 10.26 | 0.00 | PASS |
| UPI | 2024-10 | Published MySQL YoY (%) | 45.37 | 45.37 | 0.00 | PASS |
| IMPS | 2024-11 | Published MySQL MoM (%) | -12.62 | -12.62 | 0.00 | PASS |
| IMPS | 2024-11 | Published MySQL YoY (%) | -13.65 | -13.65 | 0.00 | PASS |
| NETC | 2024-11 | Published MySQL MoM (%) | 4.02 | 4.02 | 0.00 | PASS |
| NETC | 2024-11 | Published MySQL YoY (%) | 11.86 | 11.86 | 0.00 | PASS |
| UPI | 2024-11 | Published MySQL MoM (%) | -6.65 | -6.65 | 0.00 | PASS |
| UPI | 2024-11 | Published MySQL YoY (%) | 37.80 | 37.80 | 0.00 | PASS |
| IMPS | 2024-12 | Published MySQL MoM (%) | 8.15 | 8.15 | 0.00 | PASS |
| IMPS | 2024-12 | Published MySQL YoY (%) | -11.55 | -11.55 | 0.00 | PASS |
| NETC | 2024-12 | Published MySQL MoM (%) | 6.45 | 6.45 | 0.00 | PASS |
| NETC | 2024-12 | Published MySQL YoY (%) | 9.78 | 9.78 | 0.00 | PASS |
| UPI | 2024-12 | Published MySQL MoM (%) | 8.06 | 8.06 | 0.00 | PASS |
| UPI | 2024-12 | Published MySQL YoY (%) | 39.18 | 39.18 | 0.00 | PASS |
| IMPS | 2025-01 | Published MySQL MoM (%) | 0.69 | 0.69 | 0.00 | PASS |
| IMPS | 2025-01 | Published MySQL YoY (%) | -12.69 | -12.69 | 0.00 | PASS |
| NETC | 2025-01 | Published MySQL MoM (%) | -0.43 | -0.43 | 0.00 | PASS |
| NETC | 2025-01 | Published MySQL YoY (%) | 14.77 | 14.77 | 0.00 | PASS |
| UPI | 2025-01 | Published MySQL MoM (%) | 1.59 | 1.59 | 0.00 | PASS |
| UPI | 2025-01 | Published MySQL YoY (%) | 39.28 | 39.28 | 0.00 | PASS |
| IMPS | 2025-02 | Published MySQL MoM (%) | -8.87 | -8.87 | 0.00 | PASS |
| IMPS | 2025-02 | Published MySQL YoY (%) | -24.28 | -24.28 | 0.00 | PASS |
| NETC | 2025-02 | Published MySQL MoM (%) | 0.94 | 0.94 | 0.00 | PASS |
| NETC | 2025-02 | Published MySQL YoY (%) | 18.70 | 18.70 | 0.00 | PASS |
| UPI | 2025-02 | Published MySQL MoM (%) | -5.24 | -5.24 | 0.00 | PASS |
| UPI | 2025-02 | Published MySQL YoY (%) | 33.08 | 33.08 | 0.00 | PASS |
| IMPS | 2025-03 | Published MySQL MoM (%) | 14.03 | 14.03 | 0.00 | PASS |
| IMPS | 2025-03 | Published MySQL YoY (%) | -20.49 | -20.49 | 0.00 | PASS |
| NETC | 2025-03 | Published MySQL MoM (%) | -1.25 | -1.25 | 0.00 | PASS |
| NETC | 2025-03 | Published MySQL YoY (%) | 11.92 | 11.92 | 0.00 | PASS |
| UPI | 2025-03 | Published MySQL MoM (%) | 13.63 | 13.63 | 0.00 | PASS |
| UPI | 2025-03 | Published MySQL YoY (%) | 36.17 | 36.17 | 0.00 | PASS |
| IMPS | 2025-04 | Published MySQL MoM (%) | -2.68 | -2.68 | 0.00 | PASS |
| IMPS | 2025-04 | Published MySQL YoY (%) | -18.37 | -18.37 | 0.00 | PASS |
| NETC | 2025-04 | Published MySQL MoM (%) | 0.92 | 0.92 | 0.00 | PASS |
| NETC | 2025-04 | Published MySQL YoY (%) | 16.60 | 16.60 | 0.00 | PASS |
| UPI | 2025-04 | Published MySQL MoM (%) | -2.23 | -2.23 | 0.00 | PASS |
| UPI | 2025-04 | Published MySQL YoY (%) | 34.50 | 34.50 | 0.00 | PASS |
| IMPS | 2025-05 | Published MySQL MoM (%) | 3.21 | 3.21 | 0.00 | PASS |
| IMPS | 2025-05 | Published MySQL YoY (%) | -16.86 | -16.86 | 0.00 | PASS |
| NETC | 2025-05 | Published MySQL MoM (%) | 5.71 | 5.71 | 0.00 | PASS |
| NETC | 2025-05 | Published MySQL YoY (%) | 16.43 | 16.43 | 0.00 | PASS |
| UPI | 2025-05 | Published MySQL MoM (%) | 4.38 | 4.38 | 0.00 | PASS |
| UPI | 2025-05 | Published MySQL YoY (%) | 33.07 | 33.07 | 0.00 | PASS |
| IMPS | 2025-06 | Published MySQL MoM (%) | -3.36 | -3.36 | 0.00 | PASS |
| IMPS | 2025-06 | Published MySQL YoY (%) | -13.28 | -13.28 | 0.00 | PASS |
| NETC | 2025-06 | Published MySQL MoM (%) | -4.49 | -4.49 | 0.00 | PASS |
| NETC | 2025-06 | Published MySQL YoY (%) | 15.51 | 15.51 | 0.00 | PASS |
| UPI | 2025-06 | Published MySQL MoM (%) | -1.51 | -1.51 | 0.00 | PASS |
| UPI | 2025-06 | Published MySQL YoY (%) | 32.48 | 32.48 | 0.00 | PASS |
| IMPS | 2025-07 | Published MySQL MoM (%) | 7.61 | 7.61 | 0.00 | PASS |
| IMPS | 2025-07 | Published MySQL YoY (%) | -1.65 | -1.65 | 0.00 | PASS |
| NETC | 2025-07 | Published MySQL MoM (%) | -4.06 | -4.06 | 0.00 | PASS |
| NETC | 2025-07 | Published MySQL YoY (%) | 14.83 | 14.83 | 0.00 | PASS |
| UPI | 2025-07 | Published MySQL MoM (%) | 5.83 | 5.83 | 0.00 | PASS |
| UPI | 2025-07 | Published MySQL YoY (%) | 34.86 | 34.86 | 0.00 | PASS |
| IMPS | 2025-08 | Published MySQL MoM (%) | -1.02 | -1.02 | 0.00 | PASS |
| IMPS | 2025-08 | Published MySQL YoY (%) | 5.28 | 5.28 | 0.00 | PASS |
| NETC | 2025-08 | Published MySQL MoM (%) | 0.02 | 0.02 | 0.00 | PASS |
| NETC | 2025-08 | Published MySQL YoY (%) | 12.67 | 12.67 | 0.00 | PASS |
| UPI | 2025-08 | Published MySQL MoM (%) | 2.78 | 2.78 | 0.00 | PASS |
| UPI | 2025-08 | Published MySQL YoY (%) | 33.72 | 33.72 | 0.00 | PASS |
| IMPS | 2025-09 | Published MySQL MoM (%) | -17.37 | -17.37 | 0.00 | PASS |
| IMPS | 2025-09 | Published MySQL YoY (%) | -8.27 | -8.27 | 0.00 | PASS |
| NETC | 2025-09 | Published MySQL MoM (%) | -10.23 | -10.23 | 0.00 | PASS |
| NETC | 2025-09 | Published MySQL YoY (%) | 4.51 | 4.51 | 0.00 | PASS |
| UPI | 2025-09 | Published MySQL MoM (%) | -1.87 | -1.87 | 0.00 | PASS |
| UPI | 2025-09 | Published MySQL YoY (%) | 30.53 | 30.53 | 0.00 | PASS |
| IMPS | 2025-10 | Published MySQL MoM (%) | 2.34 | 2.34 | 0.00 | PASS |
| IMPS | 2025-10 | Published MySQL YoY (%) | -13.54 | -13.54 | 0.00 | PASS |
| NETC | 2025-10 | Published MySQL MoM (%) | 8.47 | 8.47 | 0.00 | PASS |
| NETC | 2025-10 | Published MySQL YoY (%) | 4.63 | 4.63 | 0.00 | PASS |
| UPI | 2025-10 | Published MySQL MoM (%) | 5.44 | 5.44 | 0.00 | PASS |
| UPI | 2025-10 | Published MySQL YoY (%) | 24.82 | 24.82 | 0.00 | PASS |
| IMPS | 2025-11 | Published MySQL MoM (%) | -8.59 | -8.59 | 0.00 | PASS |
| IMPS | 2025-11 | Published MySQL YoY (%) | -9.56 | -9.56 | 0.00 | PASS |
| NETC | 2025-11 | Published MySQL MoM (%) | 2.34 | 2.34 | 0.00 | PASS |
| NETC | 2025-11 | Published MySQL YoY (%) | 2.94 | 2.94 | 0.00 | PASS |
| UPI | 2025-11 | Published MySQL MoM (%) | -1.13 | -1.13 | 0.00 | PASS |
| UPI | 2025-11 | Published MySQL YoY (%) | 32.20 | 32.20 | 0.00 | PASS |
| IMPS | 2025-12 | Published MySQL MoM (%) | 2.98 | 2.98 | 0.00 | PASS |
| IMPS | 2025-12 | Published MySQL YoY (%) | -13.88 | -13.88 | 0.00 | PASS |
| NETC | 2025-12 | Published MySQL MoM (%) | 3.87 | 3.87 | 0.00 | PASS |
| NETC | 2025-12 | Published MySQL YoY (%) | 0.45 | 0.45 | 0.00 | PASS |
| UPI | 2025-12 | Published MySQL MoM (%) | 5.71 | 5.71 | 0.00 | PASS |
| UPI | 2025-12 | Published MySQL YoY (%) | 29.32 | 29.32 | 0.00 | PASS |
| IMPS | 2026-01 | Published MySQL MoM (%) | -1.56 | -1.56 | 0.00 | PASS |
| IMPS | 2026-01 | Published MySQL YoY (%) | -15.80 | -15.80 | 0.00 | PASS |
| NETC | 2026-01 | Published MySQL MoM (%) | -2.68 | -2.68 | 0.00 | PASS |
| NETC | 2026-01 | Published MySQL YoY (%) | -1.82 | -1.82 | 0.00 | PASS |
| UPI | 2026-01 | Published MySQL MoM (%) | 0.32 | 0.32 | 0.00 | PASS |
| UPI | 2026-01 | Published MySQL YoY (%) | 27.70 | 27.70 | 0.00 | PASS |
| IMPS | 2026-02 | Published MySQL MoM (%) | -10.14 | -10.14 | 0.00 | PASS |
| IMPS | 2026-02 | Published MySQL YoY (%) | -16.98 | -16.98 | 0.00 | PASS |
| NETC | 2026-02 | Published MySQL MoM (%) | -6.15 | -6.15 | 0.00 | PASS |
| NETC | 2026-02 | Published MySQL YoY (%) | -8.72 | -8.72 | 0.00 | PASS |
| UPI | 2026-02 | Published MySQL MoM (%) | -6.03 | -6.03 | 0.00 | PASS |
| UPI | 2026-02 | Published MySQL YoY (%) | 26.62 | 26.62 | 0.00 | PASS |
| IMPS | 2026-03 | Published MySQL MoM (%) | 8.80 | 8.80 | 0.00 | PASS |
| IMPS | 2026-03 | Published MySQL YoY (%) | -20.79 | -20.79 | 0.00 | PASS |
| NETC | 2026-03 | Published MySQL MoM (%) | 3.80 | 3.80 | 0.00 | PASS |
| NETC | 2026-03 | Published MySQL YoY (%) | -4.05 | -4.05 | 0.00 | PASS |
| UPI | 2026-03 | Published MySQL MoM (%) | 11.02 | 11.02 | 0.00 | PASS |
| UPI | 2026-03 | Published MySQL YoY (%) | 23.71 | 23.71 | 0.00 | PASS |

## Status

- Source-to-MySQL reconciliation **PASS**. 3,216 PASS · 0 FAIL · 0 UNVERIFIED.
- Observed Power BI verification **PASS** across 5 supplied cards.
  - Extract versus observed 5 PASS · 0 FAIL · 0 UNVERIFIED.
  - MySQL versus observed 5 PASS · 0 FAIL · 0 UNVERIFIED.
