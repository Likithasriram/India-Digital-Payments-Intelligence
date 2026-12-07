# Dashboard 05 - Payment Landscape reconciliation

Run time (IST) 2026-12-01T16:21:06+05:30.
MySQL source `india_digital_payments_db.vw_dpa_npci_monthly_fact_v1`, filtered to UPI, IMPS and NETC, April 2021 through March 2026.
Matrix metrics are independently computed from extract and MySQL base values. Monthly comparisons also check the MySQL view's published shares, weighted payment and YoY.
Shares use the selected period's three-channel totals. Weighted payment uses aggregate value and volume.
Ranks use unrounded totals and dense descending ranks. Every tied leader is listed alphabetically.
FULL volume YoY compares the latest complete financial year with the preceding financial year. Other YoY measures compare the selected months with the same months one year earlier. YoY stays blank if the applicable prior window is incomplete or its total is zero.
Numeric differences use two-decimal display rounding, with exact integer ranks. Share sum checks use unrounded shares within 0.000001 percentage point of 100.
Dashboard targets are independent. Supply a flat JSON object keyed by the report's check IDs with numeric values, comma-separated alphabetical leader names, or null for a visible blank.

## FULL

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| FULL.volume_leaders | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| FULL.value_leaders | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| FULL.UPI.volume_crore | 68833.14 | 68833.14 | 0.00 | PASS | 68833.14 | 0.00 | PASS | 0.00 | PASS |
| FULL.UPI.value_lakh_crore | 998.14 | 998.14 | 0.00 | PASS | 998.14 | 0.00 | PASS | 0.00 | PASS |
| FULL.UPI.weighted_payment_inr | 1450.08 | 1450.08 | 0.00 | PASS | 1450.08 | 0.00 | PASS | 0.00 | PASS |
| FULL.UPI.volume_share_pct | 93.84 | 93.84 | 0.00 | PASS | 93.84 | 0.00 | PASS | 0.00 | PASS |
| FULL.UPI.value_share_pct | 76.09 | 76.09 | 0.00 | PASS | 76.09 | 0.00 | PASS | 0.00 | PASS |
| FULL.UPI.volume_yoy_pct | 30.00 | 30.00 | 0.00 | PASS | 30.00 | 0.00 | PASS | 0.00 | PASS |
| FULL.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.IMPS.volume_crore | 2688.52 | 2688.52 | 0.00 | PASS | 2688.52 | 0.00 | PASS | 0.00 | PASS |
| FULL.IMPS.value_lakh_crore | 310.58 | 310.58 | 0.00 | PASS | 310.58 | 0.00 | PASS | 0.00 | PASS |
| FULL.IMPS.weighted_payment_inr | 11551.98 | 11551.98 | 0.00 | PASS | 11551.98 | 0.00 | PASS | 0.00 | PASS |
| FULL.IMPS.volume_share_pct | 3.67 | 3.67 | 0.00 | PASS | 3.67 | 0.00 | PASS | 0.00 | PASS |
| FULL.IMPS.value_share_pct | 23.67 | 23.67 | 0.00 | PASS | 23.67 | 0.00 | PASS | 0.00 | PASS |
| FULL.IMPS.volume_yoy_pct | -12.12 | -12.12 | 0.00 | PASS | -12.12 | 0.00 | PASS | 0.00 | PASS |
| FULL.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.NETC.volume_crore | 1833.68 | 1833.68 | 0.00 | PASS | 1833.68 | 0.00 | PASS | 0.00 | PASS |
| FULL.NETC.value_lakh_crore | 3.13 | 3.13 | 0.00 | PASS | 3.13 | 0.00 | PASS | 0.00 | PASS |
| FULL.NETC.weighted_payment_inr | 170.62 | 170.62 | 0.00 | PASS | 170.62 | 0.00 | PASS | 0.00 | PASS |
| FULL.NETC.volume_share_pct | 2.50 | 2.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS | 0.24 | 0.00 | PASS | 0.00 | PASS |
| FULL.NETC.volume_yoy_pct | 5.70 | 5.70 | 0.00 | PASS | 5.70 | 0.00 | PASS | 0.00 | PASS |
| FULL.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.volume_crore | 73355.34 | 73355.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.value_lakh_crore | 1311.84 | 1311.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.weighted_payment_inr | 1788.34 | 1788.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.volume_yoy_pct | 28.26 | 28.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FULL.fastest_growing_channel | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| FULL.highest_average_payment_channel | IMPS | IMPS | — | PASS | IMPS | — | PASS | — | PASS |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

## FY2021-22

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| FY2021-22.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.volume_crore | 4596.75 | 4596.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.value_lakh_crore | 84.18 | 84.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.weighted_payment_inr | 1831.20 | 1831.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.volume_share_pct | 86.62 | 86.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.value_share_pct | 66.68 | 66.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.volume_crore | 465.97 | 465.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.value_lakh_crore | 41.69 | 41.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.weighted_payment_inr | 8946.21 | 8946.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.volume_share_pct | 8.78 | 8.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.value_share_pct | 33.02 | 33.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.volume_crore | 244.13 | 244.13 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.value_lakh_crore | 0.38 | 0.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.weighted_payment_inr | 156.00 | 156.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.volume_share_pct | 4.60 | 4.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.value_share_pct | 0.30 | 0.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.volume_crore | 5306.85 | 5306.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.value_lakh_crore | 126.24 | 126.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.weighted_payment_inr | 2378.87 | 2378.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2021-22.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

## FY2022-23

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| FY2022-23.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.volume_crore | 8375.11 | 8375.11 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.value_lakh_crore | 139.21 | 139.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.weighted_payment_inr | 1662.15 | 1662.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.volume_share_pct | 90.25 | 90.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.value_share_pct | 71.17 | 71.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.volume_yoy_pct | 82.20 | 82.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.value_yoy_pct | 65.38 | 65.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.volume_crore | 565.37 | 565.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.value_lakh_crore | 55.86 | 55.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.weighted_payment_inr | 9880.46 | 9880.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.volume_share_pct | 6.09 | 6.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.value_share_pct | 28.56 | 28.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.volume_yoy_pct | 21.33 | 21.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.value_yoy_pct | 34.00 | 34.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.volume_crore | 339.71 | 339.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.value_lakh_crore | 0.54 | 0.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.weighted_payment_inr | 159.38 | 159.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.volume_share_pct | 3.66 | 3.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.volume_yoy_pct | 39.15 | 39.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.value_yoy_pct | 42.17 | 42.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.volume_crore | 9280.20 | 9280.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.value_lakh_crore | 195.61 | 195.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.weighted_payment_inr | 2107.82 | 2107.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.volume_yoy_pct | 74.87 | 74.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.value_yoy_pct | 54.95 | 54.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2022-23.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

## FY2023-24

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| FY2023-24.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.volume_crore | 13112.98 | 13112.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.value_lakh_crore | 199.95 | 199.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.weighted_payment_inr | 1524.83 | 1524.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.volume_share_pct | 93.02 | 93.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.value_share_pct | 75.30 | 75.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.volume_yoy_pct | 56.57 | 56.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.value_yoy_pct | 43.64 | 43.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.volume_crore | 600.38 | 600.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.value_lakh_crore | 64.94 | 64.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.weighted_payment_inr | 10816.39 | 10816.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.volume_share_pct | 4.26 | 4.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.value_share_pct | 24.46 | 24.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.volume_yoy_pct | 6.19 | 6.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.value_yoy_pct | 16.25 | 16.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.volume_crore | 384.04 | 384.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.value_lakh_crore | 0.65 | 0.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.weighted_payment_inr | 168.76 | 168.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.volume_share_pct | 2.72 | 2.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.volume_yoy_pct | 13.05 | 13.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.value_yoy_pct | 19.70 | 19.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.volume_crore | 14097.40 | 14097.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.value_lakh_crore | 265.54 | 265.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.weighted_payment_inr | 1883.60 | 1883.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.volume_yoy_pct | 51.91 | 51.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.value_yoy_pct | 35.75 | 35.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2023-24.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

## FY2024-25

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| FY2024-25.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.volume_crore | 18586.60 | 18586.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.value_lakh_crore | 260.57 | 260.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.weighted_payment_inr | 1401.92 | 1401.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.volume_share_pct | 94.97 | 94.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.value_share_pct | 78.32 | 78.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.volume_yoy_pct | 41.74 | 41.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.value_yoy_pct | 30.32 | 30.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.volume_crore | 562.49 | 562.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.value_lakh_crore | 71.39 | 71.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.weighted_payment_inr | 12691.89 | 12691.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.volume_share_pct | 2.87 | 2.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.value_share_pct | 21.46 | 21.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.volume_yoy_pct | -6.31 | -6.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.value_yoy_pct | 9.94 | 9.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.volume_crore | 420.91 | 420.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.value_lakh_crore | 0.73 | 0.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.weighted_payment_inr | 173.27 | 173.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.volume_share_pct | 2.15 | 2.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.volume_yoy_pct | 9.60 | 9.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.value_yoy_pct | 12.53 | 12.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.volume_crore | 19570.01 | 19570.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.value_lakh_crore | 332.69 | 332.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.weighted_payment_inr | 1700.00 | 1700.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.volume_yoy_pct | 38.82 | 38.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.value_yoy_pct | 25.29 | 25.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2024-25.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

## FY2025-26

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| FY2025-26.volume_leaders | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| FY2025-26.value_leaders | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| FY2025-26.UPI.volume_crore | 24161.69 | 24161.69 | 0.00 | PASS | 24161.69 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.UPI.value_lakh_crore | 314.23 | 314.23 | 0.00 | PASS | 314.23 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.UPI.weighted_payment_inr | 1300.54 | 1300.54 | 0.00 | PASS | 1300.54 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.UPI.volume_share_pct | 96.26 | 96.26 | 0.00 | PASS | 96.26 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.UPI.value_share_pct | 80.21 | 80.21 | 0.00 | PASS | 80.21 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.UPI.volume_yoy_pct | 30.00 | 30.00 | 0.00 | PASS | 30.00 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.UPI.value_yoy_pct | 20.59 | 20.59 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.IMPS.volume_crore | 494.31 | 494.31 | 0.00 | PASS | 494.31 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.IMPS.value_lakh_crore | 76.70 | 76.70 | 0.00 | PASS | 76.70 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.IMPS.weighted_payment_inr | 15516.43 | 15516.43 | 0.00 | PASS | 15516.43 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.IMPS.volume_share_pct | 1.97 | 1.97 | 0.00 | PASS | 1.97 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.IMPS.value_share_pct | 19.58 | 19.58 | 0.00 | PASS | 19.58 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.IMPS.volume_yoy_pct | -12.12 | -12.12 | 0.00 | PASS | -12.12 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.IMPS.value_yoy_pct | 7.44 | 7.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.NETC.volume_crore | 444.89 | 444.89 | 0.00 | PASS | 444.89 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.NETC.value_lakh_crore | 0.83 | 0.83 | 0.00 | PASS | 0.83 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.NETC.weighted_payment_inr | 186.34 | 186.34 | 0.00 | PASS | 186.34 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.NETC.volume_share_pct | 1.77 | 1.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | 0.21 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.NETC.volume_yoy_pct | 5.70 | 5.70 | 0.00 | PASS | 5.70 | 0.00 | PASS | 0.00 | PASS |
| FY2025-26.NETC.value_yoy_pct | 13.67 | 13.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.volume_crore | 25100.89 | 25100.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.value_lakh_crore | 391.76 | 391.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.weighted_payment_inr | 1560.74 | 1560.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.volume_yoy_pct | 28.26 | 28.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.value_yoy_pct | 17.76 | 17.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| FY2025-26.fastest_growing_channel | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| FY2025-26.highest_average_payment_channel | IMPS | IMPS | — | PASS | IMPS | — | PASS | — | PASS |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

## 2021-04

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-04.volume_leaders | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| 2021-04.value_leaders | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| 2021-04.UPI.volume_crore | 264.11 | 264.11 | 0.00 | PASS | 264.11 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.UPI.value_lakh_crore | 4.94 | 4.94 | 0.00 | PASS | 4.94 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.UPI.weighted_payment_inr | 1869.19 | 1869.19 | 0.00 | PASS | 1869.19 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.UPI.volume_share_pct | 84.42 | 84.42 | 0.00 | PASS | 84.42 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.UPI.value_share_pct | 62.02 | 62.02 | 0.00 | PASS | 62.02 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | BLANK | — | PASS | — | PASS |
| 2021-04.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.IMPS.volume_crore | 32.30 | 32.30 | 0.00 | PASS | 32.30 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.IMPS.value_lakh_crore | 3.00 | 3.00 | 0.00 | PASS | 3.00 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.IMPS.weighted_payment_inr | 9274.43 | 9274.43 | 0.00 | PASS | 9274.43 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.IMPS.volume_share_pct | 10.32 | 10.32 | 0.00 | PASS | 10.32 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.IMPS.value_share_pct | 37.63 | 37.63 | 0.00 | PASS | 37.63 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | BLANK | — | PASS | — | PASS |
| 2021-04.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.NETC.volume_crore | 16.43 | 16.43 | 0.00 | PASS | 16.43 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.NETC.value_lakh_crore | 0.03 | 0.03 | 0.00 | PASS | 0.03 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.NETC.weighted_payment_inr | 168.99 | 168.99 | 0.00 | PASS | 168.99 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.NETC.volume_share_pct | 5.25 | 5.25 | 0.00 | PASS | 5.25 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.NETC.value_share_pct | 0.35 | 0.35 | 0.00 | PASS | 0.35 | 0.00 | PASS | 0.00 | PASS |
| 2021-04.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | BLANK | — | PASS | — | PASS |
| 2021-04.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.volume_crore | 312.83 | 312.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.value_lakh_crore | 7.96 | 7.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.weighted_payment_inr | 2544.38 | 2544.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-04.fastest_growing_channel | BLANK | BLANK | — | PASS | BLANK | — | PASS | — | PASS |
| 2021-04.highest_average_payment_channel | IMPS | IMPS | — | PASS | IMPS | — | PASS | — | PASS |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1869.19 | 1869.19 | 0.00 | PASS |
| UPI.volume_share_pct | 84.42 | 84.42 | 0.00 | PASS |
| UPI.value_share_pct | 62.02 | 62.02 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 9274.43 | 9274.43 | 0.00 | PASS |
| IMPS.volume_share_pct | 10.32 | 10.32 | 0.00 | PASS |
| IMPS.value_share_pct | 37.63 | 37.63 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 168.99 | 168.99 | 0.00 | PASS |
| NETC.volume_share_pct | 5.25 | 5.25 | 0.00 | PASS |
| NETC.value_share_pct | 0.35 | 0.35 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2021-05

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-05.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.volume_crore | 253.96 | 253.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.value_lakh_crore | 4.91 | 4.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.weighted_payment_inr | 1931.98 | 1931.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.volume_share_pct | 86.50 | 86.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.value_share_pct | 64.64 | 64.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.volume_crore | 27.98 | 27.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.value_lakh_crore | 2.66 | 2.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.weighted_payment_inr | 9515.08 | 9515.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.volume_share_pct | 9.53 | 9.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.value_share_pct | 35.08 | 35.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.volume_crore | 11.65 | 11.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.value_lakh_crore | 0.02 | 0.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.weighted_payment_inr | 182.45 | 182.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.volume_share_pct | 3.97 | 3.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.volume_crore | 293.59 | 293.59 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.value_lakh_crore | 7.59 | 7.59 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.weighted_payment_inr | 2585.29 | 2585.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-05.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1931.98 | 1931.98 | 0.00 | PASS |
| UPI.volume_share_pct | 86.50 | 86.50 | 0.00 | PASS |
| UPI.value_share_pct | 64.64 | 64.64 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 9515.08 | 9515.08 | 0.00 | PASS |
| IMPS.volume_share_pct | 9.53 | 9.53 | 0.00 | PASS |
| IMPS.value_share_pct | 35.08 | 35.08 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 182.45 | 182.45 | 0.00 | PASS |
| NETC.volume_share_pct | 3.97 | 3.97 | 0.00 | PASS |
| NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2021-06

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-06.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.volume_crore | 280.75 | 280.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.value_lakh_crore | 5.47 | 5.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.weighted_payment_inr | 1949.67 | 1949.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.volume_share_pct | 85.88 | 85.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.value_share_pct | 65.63 | 65.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.volume_crore | 30.38 | 30.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.value_lakh_crore | 2.84 | 2.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.weighted_payment_inr | 9350.58 | 9350.58 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.volume_share_pct | 9.29 | 9.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.value_share_pct | 34.06 | 34.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.volume_crore | 15.79 | 15.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.value_lakh_crore | 0.03 | 0.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.weighted_payment_inr | 163.20 | 163.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.volume_share_pct | 4.83 | 4.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.value_share_pct | 0.31 | 0.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.volume_crore | 326.91 | 326.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.value_lakh_crore | 8.34 | 8.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.weighted_payment_inr | 2551.08 | 2551.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-06.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1949.67 | 1949.67 | 0.00 | PASS |
| UPI.volume_share_pct | 85.88 | 85.88 | 0.00 | PASS |
| UPI.value_share_pct | 65.63 | 65.63 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 9350.58 | 9350.58 | 0.00 | PASS |
| IMPS.volume_share_pct | 9.29 | 9.29 | 0.00 | PASS |
| IMPS.value_share_pct | 34.06 | 34.06 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 163.20 | 163.20 | 0.00 | PASS |
| NETC.volume_share_pct | 4.83 | 4.83 | 0.00 | PASS |
| NETC.value_share_pct | 0.31 | 0.31 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2021-07

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-07.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.volume_crore | 324.78 | 324.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.value_lakh_crore | 6.06 | 6.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.weighted_payment_inr | 1866.73 | 1866.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.volume_share_pct | 85.70 | 85.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.value_share_pct | 66.02 | 66.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.volume_crore | 34.98 | 34.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.value_lakh_crore | 3.09 | 3.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.weighted_payment_inr | 8836.18 | 8836.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.volume_share_pct | 9.23 | 9.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.value_share_pct | 33.65 | 33.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.volume_crore | 19.23 | 19.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.value_lakh_crore | 0.03 | 0.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.weighted_payment_inr | 154.75 | 154.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.volume_share_pct | 5.07 | 5.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.value_share_pct | 0.32 | 0.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.volume_crore | 378.99 | 378.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.value_lakh_crore | 9.18 | 9.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.weighted_payment_inr | 2423.04 | 2423.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-07.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1866.73 | 1866.73 | 0.00 | PASS |
| UPI.volume_share_pct | 85.70 | 85.70 | 0.00 | PASS |
| UPI.value_share_pct | 66.02 | 66.02 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 8836.18 | 8836.18 | 0.00 | PASS |
| IMPS.volume_share_pct | 9.23 | 9.23 | 0.00 | PASS |
| IMPS.value_share_pct | 33.65 | 33.65 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 154.75 | 154.75 | 0.00 | PASS |
| NETC.volume_share_pct | 5.07 | 5.07 | 0.00 | PASS |
| NETC.value_share_pct | 0.32 | 0.32 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2021-08

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-08.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.volume_crore | 355.56 | 355.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.value_lakh_crore | 6.39 | 6.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.weighted_payment_inr | 1797.52 | 1797.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.volume_share_pct | 85.96 | 85.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.value_share_pct | 66.41 | 66.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.volume_crore | 37.97 | 37.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.value_lakh_crore | 3.20 | 3.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.weighted_payment_inr | 8432.83 | 8432.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.volume_share_pct | 9.18 | 9.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.value_share_pct | 33.27 | 33.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.volume_crore | 20.12 | 20.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.value_lakh_crore | 0.03 | 0.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.weighted_payment_inr | 152.91 | 152.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.volume_share_pct | 4.86 | 4.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.value_share_pct | 0.32 | 0.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.volume_crore | 413.65 | 413.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.value_lakh_crore | 9.62 | 9.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.weighted_payment_inr | 2326.62 | 2326.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-08.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1797.52 | 1797.52 | 0.00 | PASS |
| UPI.volume_share_pct | 85.96 | 85.96 | 0.00 | PASS |
| UPI.value_share_pct | 66.41 | 66.41 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 8432.83 | 8432.83 | 0.00 | PASS |
| IMPS.volume_share_pct | 9.18 | 9.18 | 0.00 | PASS |
| IMPS.value_share_pct | 33.27 | 33.27 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 152.91 | 152.91 | 0.00 | PASS |
| NETC.volume_share_pct | 4.86 | 4.86 | 0.00 | PASS |
| NETC.value_share_pct | 0.32 | 0.32 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2021-09

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-09.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.volume_crore | 365.43 | 365.43 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.value_lakh_crore | 6.54 | 6.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.weighted_payment_inr | 1790.64 | 1790.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.volume_share_pct | 86.33 | 86.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.value_share_pct | 66.67 | 66.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.volume_crore | 38.49 | 38.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.value_lakh_crore | 3.24 | 3.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.weighted_payment_inr | 8420.66 | 8420.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.volume_share_pct | 9.09 | 9.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.value_share_pct | 33.02 | 33.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.volume_crore | 19.36 | 19.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.value_lakh_crore | 0.03 | 0.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.weighted_payment_inr | 155.43 | 155.43 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.volume_share_pct | 4.57 | 4.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.value_share_pct | 0.31 | 0.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.volume_crore | 423.28 | 423.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.value_lakh_crore | 9.81 | 9.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.weighted_payment_inr | 2318.70 | 2318.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-09.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1790.64 | 1790.64 | 0.00 | PASS |
| UPI.volume_share_pct | 86.33 | 86.33 | 0.00 | PASS |
| UPI.value_share_pct | 66.67 | 66.67 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 8420.66 | 8420.66 | 0.00 | PASS |
| IMPS.volume_share_pct | 9.09 | 9.09 | 0.00 | PASS |
| IMPS.value_share_pct | 33.02 | 33.02 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 155.43 | 155.43 | 0.00 | PASS |
| NETC.volume_share_pct | 4.57 | 4.57 | 0.00 | PASS |
| NETC.value_share_pct | 0.31 | 0.31 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2021-10

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-10.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.volume_crore | 421.87 | 421.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.value_lakh_crore | 7.71 | 7.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.weighted_payment_inr | 1828.65 | 1828.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.volume_share_pct | 86.74 | 86.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.value_share_pct | 67.34 | 67.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.volume_crore | 43.07 | 43.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.value_lakh_crore | 3.71 | 3.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.weighted_payment_inr | 8607.81 | 8607.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.volume_share_pct | 8.86 | 8.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.value_share_pct | 32.36 | 32.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.volume_crore | 21.42 | 21.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.value_lakh_crore | 0.03 | 0.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.weighted_payment_inr | 156.69 | 156.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.volume_share_pct | 4.40 | 4.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.volume_crore | 486.36 | 486.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.value_lakh_crore | 11.46 | 11.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.weighted_payment_inr | 2355.30 | 2355.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-10.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1828.65 | 1828.65 | 0.00 | PASS |
| UPI.volume_share_pct | 86.74 | 86.74 | 0.00 | PASS |
| UPI.value_share_pct | 67.34 | 67.34 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 8607.81 | 8607.81 | 0.00 | PASS |
| IMPS.volume_share_pct | 8.86 | 8.86 | 0.00 | PASS |
| IMPS.value_share_pct | 32.36 | 32.36 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 156.69 | 156.69 | 0.00 | PASS |
| NETC.volume_share_pct | 4.40 | 4.40 | 0.00 | PASS |
| NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2021-11

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-11.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.volume_crore | 418.65 | 418.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.value_lakh_crore | 7.68 | 7.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.weighted_payment_inr | 1835.52 | 1835.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.volume_share_pct | 86.99 | 86.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.value_share_pct | 67.63 | 67.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.volume_crore | 41.21 | 41.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.value_lakh_crore | 3.65 | 3.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.weighted_payment_inr | 8850.38 | 8850.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.volume_share_pct | 8.56 | 8.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.value_share_pct | 32.09 | 32.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.volume_crore | 21.41 | 21.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.value_lakh_crore | 0.03 | 0.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.weighted_payment_inr | 148.38 | 148.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.volume_share_pct | 4.45 | 4.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.volume_crore | 481.27 | 481.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.value_lakh_crore | 11.36 | 11.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.weighted_payment_inr | 2361.05 | 2361.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-11.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1835.52 | 1835.52 | 0.00 | PASS |
| UPI.volume_share_pct | 86.99 | 86.99 | 0.00 | PASS |
| UPI.value_share_pct | 67.63 | 67.63 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 8850.38 | 8850.38 | 0.00 | PASS |
| IMPS.volume_share_pct | 8.56 | 8.56 | 0.00 | PASS |
| IMPS.value_share_pct | 32.09 | 32.09 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 148.38 | 148.38 | 0.00 | PASS |
| NETC.volume_share_pct | 4.45 | 4.45 | 0.00 | PASS |
| NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2021-12

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2021-12.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.volume_crore | 456.63 | 456.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.value_lakh_crore | 8.27 | 8.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.weighted_payment_inr | 1810.76 | 1810.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.volume_share_pct | 86.95 | 86.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.value_share_pct | 67.39 | 67.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.volume_crore | 44.30 | 44.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.value_lakh_crore | 3.96 | 3.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.weighted_payment_inr | 8948.74 | 8948.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.volume_share_pct | 8.44 | 8.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.value_share_pct | 32.31 | 32.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.volume_crore | 24.21 | 24.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.weighted_payment_inr | 152.00 | 152.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.volume_share_pct | 4.61 | 4.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.value_share_pct | 0.30 | 0.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.volume_crore | 525.14 | 525.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.value_lakh_crore | 12.27 | 12.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.weighted_payment_inr | 2336.43 | 2336.43 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2021-12.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1810.76 | 1810.76 | 0.00 | PASS |
| UPI.volume_share_pct | 86.95 | 86.95 | 0.00 | PASS |
| UPI.value_share_pct | 67.39 | 67.39 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 8948.74 | 8948.74 | 0.00 | PASS |
| IMPS.volume_share_pct | 8.44 | 8.44 | 0.00 | PASS |
| IMPS.value_share_pct | 32.31 | 32.31 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 152.00 | 152.00 | 0.00 | PASS |
| NETC.volume_share_pct | 4.61 | 4.61 | 0.00 | PASS |
| NETC.value_share_pct | 0.30 | 0.30 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-01

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-01.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.volume_crore | 461.72 | 461.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.value_lakh_crore | 8.32 | 8.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.weighted_payment_inr | 1801.96 | 1801.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.volume_share_pct | 87.31 | 87.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.value_share_pct | 68.05 | 68.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.volume_crore | 44.02 | 44.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.value_lakh_crore | 3.87 | 3.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.weighted_payment_inr | 8792.21 | 8792.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.volume_share_pct | 8.32 | 8.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.value_share_pct | 31.65 | 31.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.volume_crore | 23.10 | 23.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.weighted_payment_inr | 156.00 | 156.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.volume_share_pct | 4.37 | 4.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.volume_crore | 528.83 | 528.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.value_lakh_crore | 12.23 | 12.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.weighted_payment_inr | 2311.89 | 2311.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-01.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1801.96 | 1801.96 | 0.00 | PASS |
| UPI.volume_share_pct | 87.31 | 87.31 | 0.00 | PASS |
| UPI.value_share_pct | 68.05 | 68.05 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 8792.21 | 8792.21 | 0.00 | PASS |
| IMPS.volume_share_pct | 8.32 | 8.32 | 0.00 | PASS |
| IMPS.value_share_pct | 31.65 | 31.65 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 156.00 | 156.00 | 0.00 | PASS |
| NETC.volume_share_pct | 4.37 | 4.37 | 0.00 | PASS |
| NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-02

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-02.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.volume_crore | 452.75 | 452.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.value_lakh_crore | 8.27 | 8.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.weighted_payment_inr | 1826.27 | 1826.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.volume_share_pct | 87.20 | 87.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.value_share_pct | 68.06 | 68.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.volume_crore | 42.09 | 42.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.value_lakh_crore | 3.84 | 3.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.weighted_payment_inr | 9132.26 | 9132.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.volume_share_pct | 8.11 | 8.11 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.value_share_pct | 31.64 | 31.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.volume_crore | 24.36 | 24.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.weighted_payment_inr | 149.04 | 149.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.volume_share_pct | 4.69 | 4.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.value_share_pct | 0.30 | 0.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.volume_crore | 519.21 | 519.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.value_lakh_crore | 12.15 | 12.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.weighted_payment_inr | 2339.88 | 2339.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-02.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1826.27 | 1826.27 | 0.00 | PASS |
| UPI.volume_share_pct | 87.20 | 87.20 | 0.00 | PASS |
| UPI.value_share_pct | 68.06 | 68.06 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 9132.26 | 9132.26 | 0.00 | PASS |
| IMPS.volume_share_pct | 8.11 | 8.11 | 0.00 | PASS |
| IMPS.value_share_pct | 31.64 | 31.64 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 149.04 | 149.04 | 0.00 | PASS |
| NETC.volume_share_pct | 4.69 | 4.69 | 0.00 | PASS |
| NETC.value_share_pct | 0.30 | 0.30 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-03

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-03.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.volume_crore | 540.57 | 540.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.value_lakh_crore | 9.61 | 9.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.weighted_payment_inr | 1777.00 | 1777.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.volume_share_pct | 87.64 | 87.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.value_share_pct | 67.32 | 67.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.volume_crore | 49.20 | 49.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.value_lakh_crore | 4.62 | 4.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.weighted_payment_inr | 9395.91 | 9395.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.volume_share_pct | 7.98 | 7.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.value_share_pct | 32.40 | 32.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.volume_crore | 27.04 | 27.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.weighted_payment_inr | 151.45 | 151.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.volume_share_pct | 4.38 | 4.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.volume_crore | 616.81 | 616.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.value_lakh_crore | 14.27 | 14.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.weighted_payment_inr | 2313.46 | 2313.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.volume_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.value_yoy_pct | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.fastest_growing_channel | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-03.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1777.00 | 1777.00 | 0.00 | PASS |
| UPI.volume_share_pct | 87.64 | 87.64 | 0.00 | PASS |
| UPI.value_share_pct | 67.32 | 67.32 | 0.00 | PASS |
| UPI.volume_yoy_pct | BLANK | BLANK | — | PASS |
| UPI.value_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.weighted_payment_inr | 9395.91 | 9395.91 | 0.00 | PASS |
| IMPS.volume_share_pct | 7.98 | 7.98 | 0.00 | PASS |
| IMPS.value_share_pct | 32.40 | 32.40 | 0.00 | PASS |
| IMPS.volume_yoy_pct | BLANK | BLANK | — | PASS |
| IMPS.value_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.weighted_payment_inr | 151.45 | 151.45 | 0.00 | PASS |
| NETC.volume_share_pct | 4.38 | 4.38 | 0.00 | PASS |
| NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS |
| NETC.volume_yoy_pct | BLANK | BLANK | — | PASS |
| NETC.value_yoy_pct | BLANK | BLANK | — | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-04

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-04.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.volume_crore | 558.31 | 558.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.value_lakh_crore | 9.83 | 9.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.weighted_payment_inr | 1761.23 | 1761.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.volume_share_pct | 88.34 | 88.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.value_share_pct | 68.66 | 68.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.volume_yoy_pct | 111.39 | 111.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.value_yoy_pct | 99.18 | 99.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.volume_crore | 47.16 | 47.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.value_lakh_crore | 4.45 | 4.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.weighted_payment_inr | 9428.56 | 9428.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.volume_share_pct | 7.46 | 7.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.value_share_pct | 31.05 | 31.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.volume_yoy_pct | 46.03 | 46.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.value_yoy_pct | 48.46 | 48.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.volume_crore | 26.54 | 26.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.weighted_payment_inr | 158.95 | 158.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.volume_share_pct | 4.20 | 4.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.volume_yoy_pct | 61.51 | 61.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.value_yoy_pct | 51.91 | 51.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.volume_crore | 632.01 | 632.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.value_lakh_crore | 14.32 | 14.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.weighted_payment_inr | 2266.10 | 2266.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.volume_yoy_pct | 102.03 | 102.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.value_yoy_pct | 79.93 | 79.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-04.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1761.23 | 1761.23 | 0.00 | PASS |
| UPI.volume_share_pct | 88.34 | 88.34 | 0.00 | PASS |
| UPI.value_share_pct | 68.66 | 68.66 | 0.00 | PASS |
| UPI.volume_yoy_pct | 111.39 | 111.39 | 0.00 | PASS |
| UPI.value_yoy_pct | 99.18 | 99.18 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 9428.56 | 9428.56 | 0.00 | PASS |
| IMPS.volume_share_pct | 7.46 | 7.46 | 0.00 | PASS |
| IMPS.value_share_pct | 31.05 | 31.05 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 46.03 | 46.03 | 0.00 | PASS |
| IMPS.value_yoy_pct | 48.46 | 48.46 | 0.00 | PASS |
| NETC.weighted_payment_inr | 158.95 | 158.95 | 0.00 | PASS |
| NETC.volume_share_pct | 4.20 | 4.20 | 0.00 | PASS |
| NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS |
| NETC.volume_yoy_pct | 61.51 | 61.51 | 0.00 | PASS |
| NETC.value_yoy_pct | 51.91 | 51.91 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-05

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-05.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.volume_crore | 595.52 | 595.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.value_lakh_crore | 10.42 | 10.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.weighted_payment_inr | 1748.93 | 1748.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.volume_share_pct | 88.55 | 88.55 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.value_share_pct | 69.52 | 69.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.volume_yoy_pct | 134.50 | 134.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.value_yoy_pct | 112.28 | 112.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.volume_crore | 48.48 | 48.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.value_lakh_crore | 4.52 | 4.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.weighted_payment_inr | 9330.01 | 9330.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.volume_share_pct | 7.21 | 7.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.value_share_pct | 30.19 | 30.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.volume_yoy_pct | 73.26 | 73.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.value_yoy_pct | 69.89 | 69.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.volume_crore | 28.54 | 28.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.weighted_payment_inr | 153.11 | 153.11 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.volume_share_pct | 4.24 | 4.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.volume_yoy_pct | 144.99 | 144.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.value_yoy_pct | 105.60 | 105.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.volume_crore | 672.54 | 672.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.value_lakh_crore | 14.98 | 14.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.weighted_payment_inr | 2227.71 | 2227.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.volume_yoy_pct | 129.08 | 129.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.value_yoy_pct | 97.39 | 97.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.fastest_growing_channel | NETC | NETC | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-05.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1748.93 | 1748.93 | 0.00 | PASS |
| UPI.volume_share_pct | 88.55 | 88.55 | 0.00 | PASS |
| UPI.value_share_pct | 69.52 | 69.52 | 0.00 | PASS |
| UPI.volume_yoy_pct | 134.50 | 134.50 | 0.00 | PASS |
| UPI.value_yoy_pct | 112.28 | 112.28 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 9330.01 | 9330.01 | 0.00 | PASS |
| IMPS.volume_share_pct | 7.21 | 7.21 | 0.00 | PASS |
| IMPS.value_share_pct | 30.19 | 30.19 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 73.26 | 73.26 | 0.00 | PASS |
| IMPS.value_yoy_pct | 69.89 | 69.89 | 0.00 | PASS |
| NETC.weighted_payment_inr | 153.11 | 153.11 | 0.00 | PASS |
| NETC.volume_share_pct | 4.24 | 4.24 | 0.00 | PASS |
| NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS |
| NETC.volume_yoy_pct | 144.99 | 144.99 | 0.00 | PASS |
| NETC.value_yoy_pct | 105.60 | 105.60 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-06

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-06.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.volume_crore | 586.28 | 586.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.value_lakh_crore | 10.14 | 10.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.weighted_payment_inr | 1730.22 | 1730.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.volume_share_pct | 88.88 | 88.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.value_share_pct | 69.36 | 69.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.volume_yoy_pct | 108.82 | 108.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.value_yoy_pct | 85.32 | 85.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.volume_crore | 45.57 | 45.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.value_lakh_crore | 4.44 | 4.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.weighted_payment_inr | 9738.34 | 9738.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.volume_share_pct | 6.91 | 6.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.value_share_pct | 30.34 | 30.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.volume_yoy_pct | 50.02 | 50.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.value_yoy_pct | 56.24 | 56.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.volume_crore | 27.79 | 27.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.weighted_payment_inr | 154.81 | 154.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.volume_share_pct | 4.21 | 4.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.volume_yoy_pct | 76.07 | 76.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.value_yoy_pct | 67.01 | 67.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.volume_crore | 659.64 | 659.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.value_lakh_crore | 14.62 | 14.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.weighted_payment_inr | 2217.07 | 2217.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.volume_yoy_pct | 101.78 | 101.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.value_yoy_pct | 75.36 | 75.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-06.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1730.22 | 1730.22 | 0.00 | PASS |
| UPI.volume_share_pct | 88.88 | 88.88 | 0.00 | PASS |
| UPI.value_share_pct | 69.36 | 69.36 | 0.00 | PASS |
| UPI.volume_yoy_pct | 108.82 | 108.82 | 0.00 | PASS |
| UPI.value_yoy_pct | 85.32 | 85.32 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 9738.34 | 9738.34 | 0.00 | PASS |
| IMPS.volume_share_pct | 6.91 | 6.91 | 0.00 | PASS |
| IMPS.value_share_pct | 30.34 | 30.34 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 50.02 | 50.02 | 0.00 | PASS |
| IMPS.value_yoy_pct | 56.24 | 56.24 | 0.00 | PASS |
| NETC.weighted_payment_inr | 154.81 | 154.81 | 0.00 | PASS |
| NETC.volume_share_pct | 4.21 | 4.21 | 0.00 | PASS |
| NETC.value_share_pct | 0.29 | 0.29 | 0.00 | PASS |
| NETC.volume_yoy_pct | 76.07 | 76.07 | 0.00 | PASS |
| NETC.value_yoy_pct | 67.01 | 67.01 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-07

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-07.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.volume_crore | 628.84 | 628.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.value_lakh_crore | 10.63 | 10.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.weighted_payment_inr | 1690.40 | 1690.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.volume_share_pct | 89.65 | 89.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.value_share_pct | 70.32 | 70.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.volume_yoy_pct | 93.62 | 93.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.value_yoy_pct | 75.33 | 75.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.volume_crore | 46.08 | 46.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.value_lakh_crore | 4.45 | 4.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.weighted_payment_inr | 9646.53 | 9646.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.volume_share_pct | 6.57 | 6.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.value_share_pct | 29.41 | 29.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.volume_yoy_pct | 31.76 | 31.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.value_yoy_pct | 43.84 | 43.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.volume_crore | 26.52 | 26.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.weighted_payment_inr | 156.98 | 156.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.volume_share_pct | 3.78 | 3.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.volume_yoy_pct | 37.86 | 37.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.value_yoy_pct | 39.85 | 39.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.volume_crore | 701.44 | 701.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.value_lakh_crore | 15.12 | 15.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.weighted_payment_inr | 2155.14 | 2155.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.volume_yoy_pct | 85.08 | 85.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.value_yoy_pct | 64.62 | 64.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-07.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1690.40 | 1690.40 | 0.00 | PASS |
| UPI.volume_share_pct | 89.65 | 89.65 | 0.00 | PASS |
| UPI.value_share_pct | 70.32 | 70.32 | 0.00 | PASS |
| UPI.volume_yoy_pct | 93.62 | 93.62 | 0.00 | PASS |
| UPI.value_yoy_pct | 75.33 | 75.33 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 9646.53 | 9646.53 | 0.00 | PASS |
| IMPS.volume_share_pct | 6.57 | 6.57 | 0.00 | PASS |
| IMPS.value_share_pct | 29.41 | 29.41 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 31.76 | 31.76 | 0.00 | PASS |
| IMPS.value_yoy_pct | 43.84 | 43.84 | 0.00 | PASS |
| NETC.weighted_payment_inr | 156.98 | 156.98 | 0.00 | PASS |
| NETC.volume_share_pct | 3.78 | 3.78 | 0.00 | PASS |
| NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS |
| NETC.volume_yoy_pct | 37.86 | 37.86 | 0.00 | PASS |
| NETC.value_yoy_pct | 39.85 | 39.85 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-08

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-08.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.volume_crore | 657.96 | 657.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.value_lakh_crore | 10.73 | 10.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.weighted_payment_inr | 1630.48 | 1630.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.volume_share_pct | 89.90 | 89.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.value_share_pct | 70.44 | 70.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.volume_yoy_pct | 85.05 | 85.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.value_yoy_pct | 67.86 | 67.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.volume_crore | 46.69 | 46.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.value_lakh_crore | 4.46 | 4.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.weighted_payment_inr | 9551.93 | 9551.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.volume_share_pct | 6.38 | 6.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.value_share_pct | 29.28 | 29.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.volume_yoy_pct | 22.96 | 22.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.value_yoy_pct | 39.28 | 39.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.volume_crore | 27.20 | 27.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.weighted_payment_inr | 156.09 | 156.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.volume_share_pct | 3.72 | 3.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.volume_yoy_pct | 35.17 | 35.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.value_yoy_pct | 37.98 | 37.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.volume_crore | 731.85 | 731.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.value_lakh_crore | 15.23 | 15.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.weighted_payment_inr | 2081.06 | 2081.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.volume_yoy_pct | 76.93 | 76.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.value_yoy_pct | 58.25 | 58.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-08.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1630.48 | 1630.48 | 0.00 | PASS |
| UPI.volume_share_pct | 89.90 | 89.90 | 0.00 | PASS |
| UPI.value_share_pct | 70.44 | 70.44 | 0.00 | PASS |
| UPI.volume_yoy_pct | 85.05 | 85.05 | 0.00 | PASS |
| UPI.value_yoy_pct | 67.86 | 67.86 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 9551.93 | 9551.93 | 0.00 | PASS |
| IMPS.volume_share_pct | 6.38 | 6.38 | 0.00 | PASS |
| IMPS.value_share_pct | 29.28 | 29.28 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 22.96 | 22.96 | 0.00 | PASS |
| IMPS.value_yoy_pct | 39.28 | 39.28 | 0.00 | PASS |
| NETC.weighted_payment_inr | 156.09 | 156.09 | 0.00 | PASS |
| NETC.volume_share_pct | 3.72 | 3.72 | 0.00 | PASS |
| NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS |
| NETC.volume_yoy_pct | 35.17 | 35.17 | 0.00 | PASS |
| NETC.value_yoy_pct | 37.98 | 37.98 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-09

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-09.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.volume_crore | 678.08 | 678.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.value_lakh_crore | 11.16 | 11.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.weighted_payment_inr | 1646.47 | 1646.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.volume_share_pct | 90.38 | 90.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.value_share_pct | 70.85 | 70.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.volume_yoy_pct | 85.56 | 85.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.value_yoy_pct | 70.62 | 70.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.volume_crore | 46.27 | 46.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.value_lakh_crore | 4.55 | 4.55 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.weighted_payment_inr | 9835.03 | 9835.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.volume_share_pct | 6.17 | 6.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.value_share_pct | 28.88 | 28.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.volume_yoy_pct | 20.22 | 20.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.value_yoy_pct | 40.41 | 40.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.volume_crore | 25.92 | 25.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.weighted_payment_inr | 163.79 | 163.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.volume_share_pct | 3.45 | 3.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.volume_yoy_pct | 33.85 | 33.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.value_yoy_pct | 41.05 | 41.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.volume_crore | 750.26 | 750.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.value_lakh_crore | 15.76 | 15.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.weighted_payment_inr | 2100.25 | 2100.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.volume_yoy_pct | 77.25 | 77.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.value_yoy_pct | 60.55 | 60.55 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-09.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1646.47 | 1646.47 | 0.00 | PASS |
| UPI.volume_share_pct | 90.38 | 90.38 | 0.00 | PASS |
| UPI.value_share_pct | 70.85 | 70.85 | 0.00 | PASS |
| UPI.volume_yoy_pct | 85.56 | 85.56 | 0.00 | PASS |
| UPI.value_yoy_pct | 70.62 | 70.62 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 9835.03 | 9835.03 | 0.00 | PASS |
| IMPS.volume_share_pct | 6.17 | 6.17 | 0.00 | PASS |
| IMPS.value_share_pct | 28.88 | 28.88 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 20.22 | 20.22 | 0.00 | PASS |
| IMPS.value_yoy_pct | 40.41 | 40.41 | 0.00 | PASS |
| NETC.weighted_payment_inr | 163.79 | 163.79 | 0.00 | PASS |
| NETC.volume_share_pct | 3.45 | 3.45 | 0.00 | PASS |
| NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS |
| NETC.volume_yoy_pct | 33.85 | 33.85 | 0.00 | PASS |
| NETC.value_yoy_pct | 41.05 | 41.05 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-10

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-10.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.volume_crore | 730.54 | 730.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.value_lakh_crore | 12.12 | 12.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.weighted_payment_inr | 1658.47 | 1658.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.volume_share_pct | 90.52 | 90.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.value_share_pct | 72.03 | 72.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.volume_yoy_pct | 73.17 | 73.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.value_yoy_pct | 57.05 | 57.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.volume_crore | 48.25 | 48.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.value_lakh_crore | 4.66 | 4.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.weighted_payment_inr | 9660.53 | 9660.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.volume_share_pct | 5.98 | 5.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.value_share_pct | 27.71 | 27.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.volume_yoy_pct | 12.03 | 12.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.value_yoy_pct | 25.73 | 25.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.volume_crore | 28.30 | 28.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.value_lakh_crore | 0.04 | 0.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.weighted_payment_inr | 157.32 | 157.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.volume_share_pct | 3.51 | 3.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.value_share_pct | 0.26 | 0.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.volume_yoy_pct | 32.10 | 32.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.value_yoy_pct | 32.63 | 32.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.volume_crore | 807.09 | 807.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.value_lakh_crore | 16.82 | 16.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.weighted_payment_inr | 2084.18 | 2084.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.volume_yoy_pct | 65.95 | 65.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.value_yoy_pct | 46.84 | 46.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-10.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1658.47 | 1658.47 | 0.00 | PASS |
| UPI.volume_share_pct | 90.52 | 90.52 | 0.00 | PASS |
| UPI.value_share_pct | 72.03 | 72.03 | 0.00 | PASS |
| UPI.volume_yoy_pct | 73.17 | 73.17 | 0.00 | PASS |
| UPI.value_yoy_pct | 57.05 | 57.05 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 9660.53 | 9660.53 | 0.00 | PASS |
| IMPS.volume_share_pct | 5.98 | 5.98 | 0.00 | PASS |
| IMPS.value_share_pct | 27.71 | 27.71 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 12.03 | 12.03 | 0.00 | PASS |
| IMPS.value_yoy_pct | 25.73 | 25.73 | 0.00 | PASS |
| NETC.weighted_payment_inr | 157.32 | 157.32 | 0.00 | PASS |
| NETC.volume_share_pct | 3.51 | 3.51 | 0.00 | PASS |
| NETC.value_share_pct | 0.26 | 0.26 | 0.00 | PASS |
| NETC.volume_yoy_pct | 32.10 | 32.10 | 0.00 | PASS |
| NETC.value_yoy_pct | 32.63 | 32.63 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-11

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-11.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.volume_crore | 730.95 | 730.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.value_lakh_crore | 11.91 | 11.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.weighted_payment_inr | 1628.84 | 1628.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.volume_share_pct | 90.70 | 90.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.value_share_pct | 72.16 | 72.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.volume_yoy_pct | 74.60 | 74.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.value_yoy_pct | 54.94 | 54.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.volume_crore | 46.35 | 46.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.value_lakh_crore | 4.55 | 4.55 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.weighted_payment_inr | 9810.10 | 9810.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.volume_share_pct | 5.75 | 5.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.value_share_pct | 27.56 | 27.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.volume_yoy_pct | 12.48 | 12.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.value_yoy_pct | 24.68 | 24.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.volume_crore | 28.56 | 28.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.weighted_payment_inr | 162.64 | 162.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.volume_share_pct | 3.54 | 3.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.volume_yoy_pct | 33.40 | 33.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.value_yoy_pct | 46.22 | 46.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.volume_crore | 805.86 | 805.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.value_lakh_crore | 16.50 | 16.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.weighted_payment_inr | 2047.41 | 2047.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.volume_yoy_pct | 67.45 | 67.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.value_yoy_pct | 45.20 | 45.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-11.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1628.84 | 1628.84 | 0.00 | PASS |
| UPI.volume_share_pct | 90.70 | 90.70 | 0.00 | PASS |
| UPI.value_share_pct | 72.16 | 72.16 | 0.00 | PASS |
| UPI.volume_yoy_pct | 74.60 | 74.60 | 0.00 | PASS |
| UPI.value_yoy_pct | 54.94 | 54.94 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 9810.10 | 9810.10 | 0.00 | PASS |
| IMPS.volume_share_pct | 5.75 | 5.75 | 0.00 | PASS |
| IMPS.value_share_pct | 27.56 | 27.56 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 12.48 | 12.48 | 0.00 | PASS |
| IMPS.value_yoy_pct | 24.68 | 24.68 | 0.00 | PASS |
| NETC.weighted_payment_inr | 162.64 | 162.64 | 0.00 | PASS |
| NETC.volume_share_pct | 3.54 | 3.54 | 0.00 | PASS |
| NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS |
| NETC.volume_yoy_pct | 33.40 | 33.40 | 0.00 | PASS |
| NETC.value_yoy_pct | 46.22 | 46.22 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2022-12

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2022-12.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.volume_crore | 782.95 | 782.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.value_lakh_crore | 12.82 | 12.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.weighted_payment_inr | 1637.47 | 1637.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.volume_share_pct | 90.79 | 90.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.value_share_pct | 72.29 | 72.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.volume_yoy_pct | 71.46 | 71.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.value_yoy_pct | 55.05 | 55.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.volume_crore | 48.58 | 48.58 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.value_lakh_crore | 4.87 | 4.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.weighted_payment_inr | 10014.66 | 10014.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.volume_share_pct | 5.63 | 5.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.value_share_pct | 27.43 | 27.43 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.volume_yoy_pct | 9.68 | 9.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.value_yoy_pct | 22.74 | 22.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.volume_crore | 30.80 | 30.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.weighted_payment_inr | 160.38 | 160.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.volume_share_pct | 3.57 | 3.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.volume_yoy_pct | 27.24 | 27.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.value_yoy_pct | 34.25 | 34.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.volume_crore | 862.33 | 862.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.value_lakh_crore | 17.74 | 17.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.weighted_payment_inr | 2056.68 | 2056.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.volume_yoy_pct | 64.21 | 64.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.value_yoy_pct | 44.55 | 44.55 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2022-12.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1637.47 | 1637.47 | 0.00 | PASS |
| UPI.volume_share_pct | 90.79 | 90.79 | 0.00 | PASS |
| UPI.value_share_pct | 72.29 | 72.29 | 0.00 | PASS |
| UPI.volume_yoy_pct | 71.46 | 71.46 | 0.00 | PASS |
| UPI.value_yoy_pct | 55.05 | 55.05 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10014.66 | 10014.66 | 0.00 | PASS |
| IMPS.volume_share_pct | 5.63 | 5.63 | 0.00 | PASS |
| IMPS.value_share_pct | 27.43 | 27.43 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 9.68 | 9.68 | 0.00 | PASS |
| IMPS.value_yoy_pct | 22.74 | 22.74 | 0.00 | PASS |
| NETC.weighted_payment_inr | 160.38 | 160.38 | 0.00 | PASS |
| NETC.volume_share_pct | 3.57 | 3.57 | 0.00 | PASS |
| NETC.value_share_pct | 0.28 | 0.28 | 0.00 | PASS |
| NETC.volume_yoy_pct | 27.24 | 27.24 | 0.00 | PASS |
| NETC.value_yoy_pct | 34.25 | 34.25 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-01

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-01.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.volume_crore | 803.69 | 803.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.value_lakh_crore | 12.99 | 12.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.weighted_payment_inr | 1615.96 | 1615.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.volume_share_pct | 91.20 | 91.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.value_share_pct | 72.92 | 72.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.volume_yoy_pct | 74.07 | 74.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.value_yoy_pct | 56.10 | 56.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.volume_crore | 47.45 | 47.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.value_lakh_crore | 4.78 | 4.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.weighted_payment_inr | 10064.95 | 10064.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.volume_share_pct | 5.38 | 5.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.value_share_pct | 26.81 | 26.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.volume_yoy_pct | 7.80 | 7.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.value_yoy_pct | 23.41 | 23.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.volume_crore | 30.08 | 30.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.weighted_payment_inr | 160.00 | 160.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.volume_share_pct | 3.41 | 3.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.volume_yoy_pct | 30.23 | 30.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.value_yoy_pct | 33.57 | 33.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.volume_crore | 881.22 | 881.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.value_lakh_crore | 17.81 | 17.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.weighted_payment_inr | 2021.20 | 2021.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.volume_yoy_pct | 66.64 | 66.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.value_yoy_pct | 45.68 | 45.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-01.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1615.96 | 1615.96 | 0.00 | PASS |
| UPI.volume_share_pct | 91.20 | 91.20 | 0.00 | PASS |
| UPI.value_share_pct | 72.92 | 72.92 | 0.00 | PASS |
| UPI.volume_yoy_pct | 74.07 | 74.07 | 0.00 | PASS |
| UPI.value_yoy_pct | 56.10 | 56.10 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10064.95 | 10064.95 | 0.00 | PASS |
| IMPS.volume_share_pct | 5.38 | 5.38 | 0.00 | PASS |
| IMPS.value_share_pct | 26.81 | 26.81 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 7.80 | 7.80 | 0.00 | PASS |
| IMPS.value_yoy_pct | 23.41 | 23.41 | 0.00 | PASS |
| NETC.weighted_payment_inr | 160.00 | 160.00 | 0.00 | PASS |
| NETC.volume_share_pct | 3.41 | 3.41 | 0.00 | PASS |
| NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS |
| NETC.volume_yoy_pct | 30.23 | 30.23 | 0.00 | PASS |
| NETC.value_yoy_pct | 33.57 | 33.57 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-02

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-02.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.volume_crore | 753.48 | 753.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.value_lakh_crore | 12.36 | 12.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.weighted_payment_inr | 1640.19 | 1640.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.volume_share_pct | 91.10 | 91.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.value_share_pct | 72.31 | 72.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.volume_yoy_pct | 66.42 | 66.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.value_yoy_pct | 49.47 | 49.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.volume_crore | 44.78 | 44.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.value_lakh_crore | 4.69 | 4.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.weighted_payment_inr | 10465.08 | 10465.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.volume_share_pct | 5.41 | 5.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.value_share_pct | 27.42 | 27.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.volume_yoy_pct | 6.39 | 6.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.value_yoy_pct | 21.92 | 21.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.volume_crore | 28.84 | 28.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.weighted_payment_inr | 162.39 | 162.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.volume_share_pct | 3.49 | 3.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.volume_yoy_pct | 18.37 | 18.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.value_yoy_pct | 28.97 | 28.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.volume_crore | 827.10 | 827.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.value_lakh_crore | 17.09 | 17.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.weighted_payment_inr | 2066.48 | 2066.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.volume_yoy_pct | 59.30 | 59.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.value_yoy_pct | 40.69 | 40.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-02.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1640.19 | 1640.19 | 0.00 | PASS |
| UPI.volume_share_pct | 91.10 | 91.10 | 0.00 | PASS |
| UPI.value_share_pct | 72.31 | 72.31 | 0.00 | PASS |
| UPI.volume_yoy_pct | 66.42 | 66.42 | 0.00 | PASS |
| UPI.value_yoy_pct | 49.47 | 49.47 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10465.08 | 10465.08 | 0.00 | PASS |
| IMPS.volume_share_pct | 5.41 | 5.41 | 0.00 | PASS |
| IMPS.value_share_pct | 27.42 | 27.42 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 6.39 | 6.39 | 0.00 | PASS |
| IMPS.value_yoy_pct | 21.92 | 21.92 | 0.00 | PASS |
| NETC.weighted_payment_inr | 162.39 | 162.39 | 0.00 | PASS |
| NETC.volume_share_pct | 3.49 | 3.49 | 0.00 | PASS |
| NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS |
| NETC.volume_yoy_pct | 18.37 | 18.37 | 0.00 | PASS |
| NETC.value_yoy_pct | 28.97 | 28.97 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-03

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-03.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.volume_crore | 868.53 | 868.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.value_lakh_crore | 14.10 | 14.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.weighted_payment_inr | 1623.94 | 1623.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.volume_share_pct | 91.53 | 91.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.value_share_pct | 71.90 | 71.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.volume_yoy_pct | 60.67 | 60.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.value_yoy_pct | 46.83 | 46.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.volume_crore | 49.71 | 49.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.value_lakh_crore | 5.46 | 5.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.weighted_payment_inr | 10989.33 | 10989.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.volume_share_pct | 5.24 | 5.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.value_share_pct | 27.84 | 27.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.volume_yoy_pct | 1.03 | 1.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.value_yoy_pct | 18.16 | 18.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.volume_crore | 30.63 | 30.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.weighted_payment_inr | 165.44 | 165.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.volume_share_pct | 3.23 | 3.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.value_share_pct | 0.26 | 0.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.volume_yoy_pct | 13.27 | 13.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.value_yoy_pct | 23.73 | 23.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.volume_crore | 948.87 | 948.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.value_lakh_crore | 19.62 | 19.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.weighted_payment_inr | 2067.47 | 2067.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.volume_yoy_pct | 53.84 | 53.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.value_yoy_pct | 37.48 | 37.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-03.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1623.94 | 1623.94 | 0.00 | PASS |
| UPI.volume_share_pct | 91.53 | 91.53 | 0.00 | PASS |
| UPI.value_share_pct | 71.90 | 71.90 | 0.00 | PASS |
| UPI.volume_yoy_pct | 60.67 | 60.67 | 0.00 | PASS |
| UPI.value_yoy_pct | 46.83 | 46.83 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10989.33 | 10989.33 | 0.00 | PASS |
| IMPS.volume_share_pct | 5.24 | 5.24 | 0.00 | PASS |
| IMPS.value_share_pct | 27.84 | 27.84 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 1.03 | 1.03 | 0.00 | PASS |
| IMPS.value_yoy_pct | 18.16 | 18.16 | 0.00 | PASS |
| NETC.weighted_payment_inr | 165.44 | 165.44 | 0.00 | PASS |
| NETC.volume_share_pct | 3.23 | 3.23 | 0.00 | PASS |
| NETC.value_share_pct | 0.26 | 0.26 | 0.00 | PASS |
| NETC.volume_yoy_pct | 13.27 | 13.27 | 0.00 | PASS |
| NETC.value_yoy_pct | 23.73 | 23.73 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-04

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-04.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.volume_crore | 886.33 | 886.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.value_lakh_crore | 14.16 | 14.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.weighted_payment_inr | 1597.05 | 1597.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.volume_share_pct | 91.71 | 91.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.value_share_pct | 72.90 | 72.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.volume_yoy_pct | 58.75 | 58.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.value_yoy_pct | 43.95 | 43.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.volume_crore | 49.58 | 49.58 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.value_lakh_crore | 5.21 | 5.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.weighted_payment_inr | 10509.28 | 10509.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.volume_share_pct | 5.13 | 5.13 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.value_share_pct | 26.83 | 26.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.volume_yoy_pct | 5.13 | 5.13 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.value_yoy_pct | 17.18 | 17.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.volume_crore | 30.50 | 30.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.weighted_payment_inr | 168.82 | 168.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.volume_share_pct | 3.16 | 3.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.volume_yoy_pct | 14.93 | 14.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.value_yoy_pct | 22.07 | 22.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.volume_crore | 966.41 | 966.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.value_lakh_crore | 19.42 | 19.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.weighted_payment_inr | 2009.20 | 2009.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.volume_yoy_pct | 52.91 | 52.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.value_yoy_pct | 35.58 | 35.58 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-04.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1597.05 | 1597.05 | 0.00 | PASS |
| UPI.volume_share_pct | 91.71 | 91.71 | 0.00 | PASS |
| UPI.value_share_pct | 72.90 | 72.90 | 0.00 | PASS |
| UPI.volume_yoy_pct | 58.75 | 58.75 | 0.00 | PASS |
| UPI.value_yoy_pct | 43.95 | 43.95 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10509.28 | 10509.28 | 0.00 | PASS |
| IMPS.volume_share_pct | 5.13 | 5.13 | 0.00 | PASS |
| IMPS.value_share_pct | 26.83 | 26.83 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 5.13 | 5.13 | 0.00 | PASS |
| IMPS.value_yoy_pct | 17.18 | 17.18 | 0.00 | PASS |
| NETC.weighted_payment_inr | 168.82 | 168.82 | 0.00 | PASS |
| NETC.volume_share_pct | 3.16 | 3.16 | 0.00 | PASS |
| NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS |
| NETC.volume_yoy_pct | 14.93 | 14.93 | 0.00 | PASS |
| NETC.value_yoy_pct | 22.07 | 22.07 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-05

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-05.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.volume_crore | 941.52 | 941.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.value_lakh_crore | 14.89 | 14.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.weighted_payment_inr | 1581.64 | 1581.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.volume_share_pct | 91.85 | 91.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.value_share_pct | 73.71 | 73.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.volume_yoy_pct | 58.10 | 58.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.value_yoy_pct | 42.98 | 42.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.volume_crore | 50.00 | 50.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.value_lakh_crore | 5.26 | 5.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.weighted_payment_inr | 10516.62 | 10516.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.volume_share_pct | 4.88 | 4.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.value_share_pct | 26.03 | 26.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.volume_yoy_pct | 3.13 | 3.13 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.value_yoy_pct | 16.25 | 16.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.volume_crore | 33.53 | 33.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.weighted_payment_inr | 162.16 | 162.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.volume_share_pct | 3.27 | 3.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.volume_yoy_pct | 17.48 | 17.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.value_yoy_pct | 24.42 | 24.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.volume_crore | 1025.04 | 1025.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.value_lakh_crore | 20.20 | 20.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.weighted_payment_inr | 1971.03 | 1971.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.volume_yoy_pct | 52.41 | 52.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.value_yoy_pct | 34.85 | 34.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-05.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1581.64 | 1581.64 | 0.00 | PASS |
| UPI.volume_share_pct | 91.85 | 91.85 | 0.00 | PASS |
| UPI.value_share_pct | 73.71 | 73.71 | 0.00 | PASS |
| UPI.volume_yoy_pct | 58.10 | 58.10 | 0.00 | PASS |
| UPI.value_yoy_pct | 42.98 | 42.98 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10516.62 | 10516.62 | 0.00 | PASS |
| IMPS.volume_share_pct | 4.88 | 4.88 | 0.00 | PASS |
| IMPS.value_share_pct | 26.03 | 26.03 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 3.13 | 3.13 | 0.00 | PASS |
| IMPS.value_yoy_pct | 16.25 | 16.25 | 0.00 | PASS |
| NETC.weighted_payment_inr | 162.16 | 162.16 | 0.00 | PASS |
| NETC.volume_share_pct | 3.27 | 3.27 | 0.00 | PASS |
| NETC.value_share_pct | 0.27 | 0.27 | 0.00 | PASS |
| NETC.volume_yoy_pct | 17.48 | 17.48 | 0.00 | PASS |
| NETC.value_yoy_pct | 24.42 | 24.42 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-06

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-06.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.volume_crore | 933.51 | 933.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.value_lakh_crore | 14.75 | 14.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.weighted_payment_inr | 1580.56 | 1580.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.volume_share_pct | 92.25 | 92.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.value_share_pct | 74.48 | 74.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.volume_yoy_pct | 59.23 | 59.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.value_yoy_pct | 45.45 | 45.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.volume_crore | 46.81 | 46.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.value_lakh_crore | 5.00 | 5.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.weighted_payment_inr | 10691.76 | 10691.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.volume_share_pct | 4.63 | 4.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.value_share_pct | 25.26 | 25.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.volume_yoy_pct | 2.72 | 2.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.value_yoy_pct | 12.78 | 12.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.volume_crore | 31.61 | 31.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.weighted_payment_inr | 164.36 | 164.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.volume_share_pct | 3.12 | 3.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.value_share_pct | 0.26 | 0.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.volume_yoy_pct | 13.74 | 13.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.value_yoy_pct | 20.76 | 20.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.volume_crore | 1011.93 | 1011.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.value_lakh_crore | 19.81 | 19.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.weighted_payment_inr | 1957.79 | 1957.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.volume_yoy_pct | 53.41 | 53.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.value_yoy_pct | 35.47 | 35.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-06.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1580.56 | 1580.56 | 0.00 | PASS |
| UPI.volume_share_pct | 92.25 | 92.25 | 0.00 | PASS |
| UPI.value_share_pct | 74.48 | 74.48 | 0.00 | PASS |
| UPI.volume_yoy_pct | 59.23 | 59.23 | 0.00 | PASS |
| UPI.value_yoy_pct | 45.45 | 45.45 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10691.76 | 10691.76 | 0.00 | PASS |
| IMPS.volume_share_pct | 4.63 | 4.63 | 0.00 | PASS |
| IMPS.value_share_pct | 25.26 | 25.26 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 2.72 | 2.72 | 0.00 | PASS |
| IMPS.value_yoy_pct | 12.78 | 12.78 | 0.00 | PASS |
| NETC.weighted_payment_inr | 164.36 | 164.36 | 0.00 | PASS |
| NETC.volume_share_pct | 3.12 | 3.12 | 0.00 | PASS |
| NETC.value_share_pct | 0.26 | 0.26 | 0.00 | PASS |
| NETC.volume_yoy_pct | 13.74 | 13.74 | 0.00 | PASS |
| NETC.value_yoy_pct | 20.76 | 20.76 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-07

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-07.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.volume_crore | 996.46 | 996.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.value_lakh_crore | 15.34 | 15.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.weighted_payment_inr | 1538.98 | 1538.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.volume_share_pct | 92.70 | 92.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.value_share_pct | 74.78 | 74.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.volume_yoy_pct | 58.46 | 58.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.value_yoy_pct | 44.27 | 44.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.volume_crore | 48.97 | 48.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.value_lakh_crore | 5.12 | 5.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.weighted_payment_inr | 10461.54 | 10461.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.volume_share_pct | 4.56 | 4.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.value_share_pct | 24.98 | 24.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.volume_yoy_pct | 6.27 | 6.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.value_yoy_pct | 15.25 | 15.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.volume_crore | 29.50 | 29.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.weighted_payment_inr | 168.82 | 168.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.volume_share_pct | 2.74 | 2.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.volume_yoy_pct | 11.27 | 11.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.value_yoy_pct | 19.66 | 19.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.volume_crore | 1074.94 | 1074.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.value_lakh_crore | 20.51 | 20.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.weighted_payment_inr | 1907.86 | 1907.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.volume_yoy_pct | 53.25 | 53.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.value_yoy_pct | 35.66 | 35.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-07.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1538.98 | 1538.98 | 0.00 | PASS |
| UPI.volume_share_pct | 92.70 | 92.70 | 0.00 | PASS |
| UPI.value_share_pct | 74.78 | 74.78 | 0.00 | PASS |
| UPI.volume_yoy_pct | 58.46 | 58.46 | 0.00 | PASS |
| UPI.value_yoy_pct | 44.27 | 44.27 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10461.54 | 10461.54 | 0.00 | PASS |
| IMPS.volume_share_pct | 4.56 | 4.56 | 0.00 | PASS |
| IMPS.value_share_pct | 24.98 | 24.98 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 6.27 | 6.27 | 0.00 | PASS |
| IMPS.value_yoy_pct | 15.25 | 15.25 | 0.00 | PASS |
| NETC.weighted_payment_inr | 168.82 | 168.82 | 0.00 | PASS |
| NETC.volume_share_pct | 2.74 | 2.74 | 0.00 | PASS |
| NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS |
| NETC.volume_yoy_pct | 11.27 | 11.27 | 0.00 | PASS |
| NETC.value_yoy_pct | 19.66 | 19.66 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-08

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-08.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.volume_crore | 1058.60 | 1058.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.value_lakh_crore | 15.77 | 15.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.weighted_payment_inr | 1489.26 | 1489.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.volume_share_pct | 93.00 | 93.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.value_share_pct | 75.22 | 75.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.volume_yoy_pct | 60.89 | 60.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.value_yoy_pct | 46.96 | 46.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.volume_crore | 48.92 | 48.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.value_lakh_crore | 5.14 | 5.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.weighted_payment_inr | 10513.52 | 10513.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.volume_share_pct | 4.30 | 4.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.value_share_pct | 24.54 | 24.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.volume_yoy_pct | 4.77 | 4.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.value_yoy_pct | 15.31 | 15.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.volume_crore | 30.80 | 30.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.weighted_payment_inr | 168.02 | 168.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.volume_share_pct | 2.71 | 2.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.value_share_pct | 0.25 | 0.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.volume_yoy_pct | 13.26 | 13.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.value_yoy_pct | 21.92 | 21.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.volume_crore | 1138.32 | 1138.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.value_lakh_crore | 20.96 | 20.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.weighted_payment_inr | 1841.30 | 1841.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.volume_yoy_pct | 55.54 | 55.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.value_yoy_pct | 37.62 | 37.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-08.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1489.26 | 1489.26 | 0.00 | PASS |
| UPI.volume_share_pct | 93.00 | 93.00 | 0.00 | PASS |
| UPI.value_share_pct | 75.22 | 75.22 | 0.00 | PASS |
| UPI.volume_yoy_pct | 60.89 | 60.89 | 0.00 | PASS |
| UPI.value_yoy_pct | 46.96 | 46.96 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10513.52 | 10513.52 | 0.00 | PASS |
| IMPS.volume_share_pct | 4.30 | 4.30 | 0.00 | PASS |
| IMPS.value_share_pct | 24.54 | 24.54 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 4.77 | 4.77 | 0.00 | PASS |
| IMPS.value_yoy_pct | 15.31 | 15.31 | 0.00 | PASS |
| NETC.weighted_payment_inr | 168.02 | 168.02 | 0.00 | PASS |
| NETC.volume_share_pct | 2.71 | 2.71 | 0.00 | PASS |
| NETC.value_share_pct | 0.25 | 0.25 | 0.00 | PASS |
| NETC.volume_yoy_pct | 13.26 | 13.26 | 0.00 | PASS |
| NETC.value_yoy_pct | 21.92 | 21.92 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-09

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-09.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.volume_crore | 1055.57 | 1055.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.value_lakh_crore | 15.79 | 15.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.weighted_payment_inr | 1496.00 | 1496.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.volume_share_pct | 93.19 | 93.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.value_share_pct | 75.49 | 75.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.volume_yoy_pct | 55.67 | 55.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.value_yoy_pct | 41.44 | 41.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.volume_crore | 47.29 | 47.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.value_lakh_crore | 5.07 | 5.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.weighted_payment_inr | 10731.60 | 10731.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.volume_share_pct | 4.17 | 4.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.value_share_pct | 24.26 | 24.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.volume_yoy_pct | 2.21 | 2.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.value_yoy_pct | 11.52 | 11.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.volume_crore | 29.90 | 29.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.weighted_payment_inr | 170.22 | 170.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.volume_share_pct | 2.64 | 2.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.volume_yoy_pct | 15.36 | 15.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.value_yoy_pct | 19.88 | 19.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.volume_crore | 1132.75 | 1132.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.value_lakh_crore | 20.92 | 20.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.weighted_payment_inr | 1846.58 | 1846.58 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.volume_yoy_pct | 50.98 | 50.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.value_yoy_pct | 32.75 | 32.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-09.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1496.00 | 1496.00 | 0.00 | PASS |
| UPI.volume_share_pct | 93.19 | 93.19 | 0.00 | PASS |
| UPI.value_share_pct | 75.49 | 75.49 | 0.00 | PASS |
| UPI.volume_yoy_pct | 55.67 | 55.67 | 0.00 | PASS |
| UPI.value_yoy_pct | 41.44 | 41.44 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10731.60 | 10731.60 | 0.00 | PASS |
| IMPS.volume_share_pct | 4.17 | 4.17 | 0.00 | PASS |
| IMPS.value_share_pct | 24.26 | 24.26 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 2.21 | 2.21 | 0.00 | PASS |
| IMPS.value_yoy_pct | 11.52 | 11.52 | 0.00 | PASS |
| NETC.weighted_payment_inr | 170.22 | 170.22 | 0.00 | PASS |
| NETC.volume_share_pct | 2.64 | 2.64 | 0.00 | PASS |
| NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS |
| NETC.volume_yoy_pct | 15.36 | 15.36 | 0.00 | PASS |
| NETC.value_yoy_pct | 19.88 | 19.88 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-10

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-10.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.volume_crore | 1140.88 | 1140.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.value_lakh_crore | 17.16 | 17.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.weighted_payment_inr | 1503.90 | 1503.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.volume_share_pct | 93.35 | 93.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.value_share_pct | 75.93 | 75.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.volume_yoy_pct | 56.17 | 56.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.value_yoy_pct | 41.61 | 41.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.volume_crore | 49.29 | 49.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.value_lakh_crore | 5.38 | 5.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.weighted_payment_inr | 10920.27 | 10920.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.volume_share_pct | 4.03 | 4.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.value_share_pct | 23.82 | 23.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.volume_yoy_pct | 2.16 | 2.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.value_yoy_pct | 15.48 | 15.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.volume_crore | 31.97 | 31.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.weighted_payment_inr | 173.27 | 173.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.volume_share_pct | 2.62 | 2.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.value_share_pct | 0.25 | 0.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.volume_yoy_pct | 12.97 | 12.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.value_yoy_pct | 24.42 | 24.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.volume_crore | 1222.14 | 1222.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.value_lakh_crore | 22.60 | 22.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.weighted_payment_inr | 1848.85 | 1848.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.volume_yoy_pct | 51.43 | 51.43 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.value_yoy_pct | 34.33 | 34.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-10.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1503.90 | 1503.90 | 0.00 | PASS |
| UPI.volume_share_pct | 93.35 | 93.35 | 0.00 | PASS |
| UPI.value_share_pct | 75.93 | 75.93 | 0.00 | PASS |
| UPI.volume_yoy_pct | 56.17 | 56.17 | 0.00 | PASS |
| UPI.value_yoy_pct | 41.61 | 41.61 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10920.27 | 10920.27 | 0.00 | PASS |
| IMPS.volume_share_pct | 4.03 | 4.03 | 0.00 | PASS |
| IMPS.value_share_pct | 23.82 | 23.82 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 2.16 | 2.16 | 0.00 | PASS |
| IMPS.value_yoy_pct | 15.48 | 15.48 | 0.00 | PASS |
| NETC.weighted_payment_inr | 173.27 | 173.27 | 0.00 | PASS |
| NETC.volume_share_pct | 2.62 | 2.62 | 0.00 | PASS |
| NETC.value_share_pct | 0.25 | 0.25 | 0.00 | PASS |
| NETC.volume_yoy_pct | 12.97 | 12.97 | 0.00 | PASS |
| NETC.value_yoy_pct | 24.42 | 24.42 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-11

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-11.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.volume_crore | 1123.53 | 1123.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.value_lakh_crore | 17.40 | 17.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.weighted_payment_inr | 1548.46 | 1548.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.volume_share_pct | 93.41 | 93.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.value_share_pct | 76.30 | 76.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.volume_yoy_pct | 53.71 | 53.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.value_yoy_pct | 46.12 | 46.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.volume_crore | 47.24 | 47.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.value_lakh_crore | 5.35 | 5.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.weighted_payment_inr | 11325.66 | 11325.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.volume_share_pct | 3.93 | 3.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.value_share_pct | 23.46 | 23.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.volume_yoy_pct | 1.92 | 1.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.value_yoy_pct | 17.67 | 17.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.volume_crore | 32.08 | 32.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.value_lakh_crore | 0.05 | 0.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.weighted_payment_inr | 165.30 | 165.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.volume_share_pct | 2.67 | 2.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.volume_yoy_pct | 12.31 | 12.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.value_yoy_pct | 14.15 | 14.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.volume_crore | 1202.85 | 1202.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.value_lakh_crore | 22.80 | 22.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.weighted_payment_inr | 1895.54 | 1895.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.volume_yoy_pct | 49.26 | 49.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.value_yoy_pct | 38.19 | 38.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-11.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1548.46 | 1548.46 | 0.00 | PASS |
| UPI.volume_share_pct | 93.41 | 93.41 | 0.00 | PASS |
| UPI.value_share_pct | 76.30 | 76.30 | 0.00 | PASS |
| UPI.volume_yoy_pct | 53.71 | 53.71 | 0.00 | PASS |
| UPI.value_yoy_pct | 46.12 | 46.12 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 11325.66 | 11325.66 | 0.00 | PASS |
| IMPS.volume_share_pct | 3.93 | 3.93 | 0.00 | PASS |
| IMPS.value_share_pct | 23.46 | 23.46 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 1.92 | 1.92 | 0.00 | PASS |
| IMPS.value_yoy_pct | 17.67 | 17.67 | 0.00 | PASS |
| NETC.weighted_payment_inr | 165.30 | 165.30 | 0.00 | PASS |
| NETC.volume_share_pct | 2.67 | 2.67 | 0.00 | PASS |
| NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS |
| NETC.volume_yoy_pct | 12.31 | 12.31 | 0.00 | PASS |
| NETC.value_yoy_pct | 14.15 | 14.15 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2023-12

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2023-12.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.volume_crore | 1202.02 | 1202.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.value_lakh_crore | 18.23 | 18.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.weighted_payment_inr | 1516.57 | 1516.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.volume_share_pct | 93.42 | 93.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.value_share_pct | 75.99 | 75.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.volume_yoy_pct | 53.53 | 53.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.value_yoy_pct | 42.19 | 42.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.volume_crore | 49.88 | 49.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.value_lakh_crore | 5.70 | 5.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.weighted_payment_inr | 11430.18 | 11430.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.volume_share_pct | 3.88 | 3.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.value_share_pct | 23.77 | 23.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.volume_yoy_pct | 2.67 | 2.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.value_yoy_pct | 17.18 | 17.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.volume_crore | 34.80 | 34.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.weighted_payment_inr | 168.43 | 168.43 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.volume_share_pct | 2.70 | 2.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.volume_yoy_pct | 12.97 | 12.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.value_yoy_pct | 18.65 | 18.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.volume_crore | 1286.70 | 1286.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.value_lakh_crore | 23.99 | 23.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.weighted_payment_inr | 1864.41 | 1864.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.volume_yoy_pct | 49.21 | 49.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.value_yoy_pct | 35.26 | 35.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2023-12.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1516.57 | 1516.57 | 0.00 | PASS |
| UPI.volume_share_pct | 93.42 | 93.42 | 0.00 | PASS |
| UPI.value_share_pct | 75.99 | 75.99 | 0.00 | PASS |
| UPI.volume_yoy_pct | 53.53 | 53.53 | 0.00 | PASS |
| UPI.value_yoy_pct | 42.19 | 42.19 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 11430.18 | 11430.18 | 0.00 | PASS |
| IMPS.volume_share_pct | 3.88 | 3.88 | 0.00 | PASS |
| IMPS.value_share_pct | 23.77 | 23.77 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 2.67 | 2.67 | 0.00 | PASS |
| IMPS.value_yoy_pct | 17.18 | 17.18 | 0.00 | PASS |
| NETC.weighted_payment_inr | 168.43 | 168.43 | 0.00 | PASS |
| NETC.volume_share_pct | 2.70 | 2.70 | 0.00 | PASS |
| NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS |
| NETC.volume_yoy_pct | 12.97 | 12.97 | 0.00 | PASS |
| NETC.value_yoy_pct | 18.65 | 18.65 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-01

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-01.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.volume_crore | 1220.30 | 1220.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.value_lakh_crore | 18.41 | 18.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.weighted_payment_inr | 1508.71 | 1508.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.volume_share_pct | 93.56 | 93.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.value_share_pct | 76.30 | 76.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.volume_yoy_pct | 51.84 | 51.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.value_yoy_pct | 41.76 | 41.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.volume_crore | 50.88 | 50.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.value_lakh_crore | 5.66 | 5.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.weighted_payment_inr | 11130.52 | 11130.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.volume_share_pct | 3.90 | 3.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.value_share_pct | 23.47 | 23.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.volume_yoy_pct | 7.22 | 7.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.value_yoy_pct | 18.58 | 18.58 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.volume_crore | 33.14 | 33.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.weighted_payment_inr | 167.78 | 167.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.volume_share_pct | 2.54 | 2.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.volume_yoy_pct | 10.15 | 10.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.value_yoy_pct | 15.51 | 15.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.volume_crore | 1304.32 | 1304.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.value_lakh_crore | 24.13 | 24.13 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.weighted_payment_inr | 1849.97 | 1849.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.volume_yoy_pct | 48.01 | 48.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.value_yoy_pct | 35.47 | 35.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-01.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1508.71 | 1508.71 | 0.00 | PASS |
| UPI.volume_share_pct | 93.56 | 93.56 | 0.00 | PASS |
| UPI.value_share_pct | 76.30 | 76.30 | 0.00 | PASS |
| UPI.volume_yoy_pct | 51.84 | 51.84 | 0.00 | PASS |
| UPI.value_yoy_pct | 41.76 | 41.76 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 11130.52 | 11130.52 | 0.00 | PASS |
| IMPS.volume_share_pct | 3.90 | 3.90 | 0.00 | PASS |
| IMPS.value_share_pct | 23.47 | 23.47 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 7.22 | 7.22 | 0.00 | PASS |
| IMPS.value_yoy_pct | 18.58 | 18.58 | 0.00 | PASS |
| NETC.weighted_payment_inr | 167.78 | 167.78 | 0.00 | PASS |
| NETC.volume_share_pct | 2.54 | 2.54 | 0.00 | PASS |
| NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS |
| NETC.volume_yoy_pct | 10.15 | 10.15 | 0.00 | PASS |
| NETC.value_yoy_pct | 15.51 | 15.51 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-02

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-02.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.volume_crore | 1210.27 | 1210.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.value_lakh_crore | 18.28 | 18.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.weighted_payment_inr | 1510.30 | 1510.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.volume_share_pct | 93.38 | 93.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.value_share_pct | 76.11 | 76.11 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.volume_yoy_pct | 60.62 | 60.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.value_yoy_pct | 47.90 | 47.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.volume_crore | 53.46 | 53.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.value_lakh_crore | 5.68 | 5.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.weighted_payment_inr | 10625.89 | 10625.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.volume_share_pct | 4.12 | 4.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.value_share_pct | 23.66 | 23.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.volume_yoy_pct | 19.39 | 19.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.value_yoy_pct | 21.22 | 21.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.volume_crore | 32.34 | 32.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.weighted_payment_inr | 172.57 | 172.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.volume_share_pct | 2.50 | 2.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.volume_yoy_pct | 12.15 | 12.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.value_yoy_pct | 19.18 | 19.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.volume_crore | 1296.07 | 1296.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.value_lakh_crore | 24.02 | 24.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.weighted_payment_inr | 1852.94 | 1852.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.volume_yoy_pct | 56.70 | 56.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.value_yoy_pct | 40.51 | 40.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-02.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1510.30 | 1510.30 | 0.00 | PASS |
| UPI.volume_share_pct | 93.38 | 93.38 | 0.00 | PASS |
| UPI.value_share_pct | 76.11 | 76.11 | 0.00 | PASS |
| UPI.volume_yoy_pct | 60.62 | 60.62 | 0.00 | PASS |
| UPI.value_yoy_pct | 47.90 | 47.90 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10625.89 | 10625.89 | 0.00 | PASS |
| IMPS.volume_share_pct | 4.12 | 4.12 | 0.00 | PASS |
| IMPS.value_share_pct | 23.66 | 23.66 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 19.39 | 19.39 | 0.00 | PASS |
| IMPS.value_yoy_pct | 21.22 | 21.22 | 0.00 | PASS |
| NETC.weighted_payment_inr | 172.57 | 172.57 | 0.00 | PASS |
| NETC.volume_share_pct | 2.50 | 2.50 | 0.00 | PASS |
| NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS |
| NETC.volume_yoy_pct | 12.15 | 12.15 | 0.00 | PASS |
| NETC.value_yoy_pct | 19.18 | 19.18 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-03

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-03.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.volume_crore | 1344.00 | 1344.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.value_lakh_crore | 19.78 | 19.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.weighted_payment_inr | 1471.99 | 1471.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.volume_share_pct | 93.60 | 93.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.value_share_pct | 75.54 | 75.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.volume_yoy_pct | 54.74 | 54.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.value_yoy_pct | 40.26 | 40.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.volume_crore | 58.06 | 58.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.value_lakh_crore | 6.35 | 6.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.weighted_payment_inr | 10931.14 | 10931.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.volume_share_pct | 4.04 | 4.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.value_share_pct | 24.23 | 24.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.volume_yoy_pct | 16.81 | 16.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.value_yoy_pct | 16.20 | 16.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.volume_crore | 33.87 | 33.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.weighted_payment_inr | 175.33 | 175.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.volume_share_pct | 2.36 | 2.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.volume_yoy_pct | 10.59 | 10.59 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.value_yoy_pct | 17.20 | 17.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.volume_crore | 1435.94 | 1435.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.value_lakh_crore | 26.19 | 26.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.weighted_payment_inr | 1823.89 | 1823.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.volume_yoy_pct | 51.33 | 51.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.value_yoy_pct | 33.50 | 33.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-03.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1471.99 | 1471.99 | 0.00 | PASS |
| UPI.volume_share_pct | 93.60 | 93.60 | 0.00 | PASS |
| UPI.value_share_pct | 75.54 | 75.54 | 0.00 | PASS |
| UPI.volume_yoy_pct | 54.74 | 54.74 | 0.00 | PASS |
| UPI.value_yoy_pct | 40.26 | 40.26 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10931.14 | 10931.14 | 0.00 | PASS |
| IMPS.volume_share_pct | 4.04 | 4.04 | 0.00 | PASS |
| IMPS.value_share_pct | 24.23 | 24.23 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 16.81 | 16.81 | 0.00 | PASS |
| IMPS.value_yoy_pct | 16.20 | 16.20 | 0.00 | PASS |
| NETC.weighted_payment_inr | 175.33 | 175.33 | 0.00 | PASS |
| NETC.volume_share_pct | 2.36 | 2.36 | 0.00 | PASS |
| NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS |
| NETC.volume_yoy_pct | 10.59 | 10.59 | 0.00 | PASS |
| NETC.value_yoy_pct | 17.20 | 17.20 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-04

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-04.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.volume_crore | 1330.40 | 1330.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.value_lakh_crore | 19.64 | 19.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.weighted_payment_inr | 1476.60 | 1476.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.volume_share_pct | 93.81 | 93.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.value_share_pct | 76.67 | 76.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.volume_yoy_pct | 50.10 | 50.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.value_yoy_pct | 38.78 | 38.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.volume_crore | 55.04 | 55.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.value_lakh_crore | 5.92 | 5.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.weighted_payment_inr | 10761.66 | 10761.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.volume_share_pct | 3.88 | 3.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.value_share_pct | 23.11 | 23.11 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.volume_yoy_pct | 11.00 | 11.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.value_yoy_pct | 13.67 | 13.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.volume_crore | 32.81 | 32.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.weighted_payment_inr | 170.45 | 170.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.volume_share_pct | 2.31 | 2.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.volume_yoy_pct | 7.57 | 7.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.value_yoy_pct | 8.61 | 8.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.volume_crore | 1418.25 | 1418.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.value_lakh_crore | 25.62 | 25.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.weighted_payment_inr | 1806.69 | 1806.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.volume_yoy_pct | 46.75 | 46.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.value_yoy_pct | 31.96 | 31.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-04.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1476.60 | 1476.60 | 0.00 | PASS |
| UPI.volume_share_pct | 93.81 | 93.81 | 0.00 | PASS |
| UPI.value_share_pct | 76.67 | 76.67 | 0.00 | PASS |
| UPI.volume_yoy_pct | 50.10 | 50.10 | 0.00 | PASS |
| UPI.value_yoy_pct | 38.78 | 38.78 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10761.66 | 10761.66 | 0.00 | PASS |
| IMPS.volume_share_pct | 3.88 | 3.88 | 0.00 | PASS |
| IMPS.value_share_pct | 23.11 | 23.11 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 11.00 | 11.00 | 0.00 | PASS |
| IMPS.value_yoy_pct | 13.67 | 13.67 | 0.00 | PASS |
| NETC.weighted_payment_inr | 170.45 | 170.45 | 0.00 | PASS |
| NETC.volume_share_pct | 2.31 | 2.31 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 7.57 | 7.57 | 0.00 | PASS |
| NETC.value_yoy_pct | 8.61 | 8.61 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-05

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-05.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.volume_crore | 1403.58 | 1403.58 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.value_lakh_crore | 20.45 | 20.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.weighted_payment_inr | 1456.94 | 1456.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.volume_share_pct | 93.94 | 93.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.value_share_pct | 76.96 | 76.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.volume_yoy_pct | 49.08 | 49.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.value_yoy_pct | 37.32 | 37.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.volume_crore | 55.77 | 55.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.value_lakh_crore | 6.06 | 6.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.weighted_payment_inr | 10869.05 | 10869.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.volume_share_pct | 3.73 | 3.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.value_share_pct | 22.81 | 22.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.volume_yoy_pct | 11.54 | 11.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.value_yoy_pct | 15.28 | 15.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.volume_crore | 34.74 | 34.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.weighted_payment_inr | 170.07 | 170.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.volume_share_pct | 2.32 | 2.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.volume_yoy_pct | 3.61 | 3.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.value_yoy_pct | 8.67 | 8.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.volume_crore | 1494.09 | 1494.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.value_lakh_crore | 26.57 | 26.57 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.weighted_payment_inr | 1778.35 | 1778.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.volume_yoy_pct | 45.76 | 45.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.value_yoy_pct | 31.51 | 31.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-05.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1456.94 | 1456.94 | 0.00 | PASS |
| UPI.volume_share_pct | 93.94 | 93.94 | 0.00 | PASS |
| UPI.value_share_pct | 76.96 | 76.96 | 0.00 | PASS |
| UPI.volume_yoy_pct | 49.08 | 49.08 | 0.00 | PASS |
| UPI.value_yoy_pct | 37.32 | 37.32 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 10869.05 | 10869.05 | 0.00 | PASS |
| IMPS.volume_share_pct | 3.73 | 3.73 | 0.00 | PASS |
| IMPS.value_share_pct | 22.81 | 22.81 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 11.54 | 11.54 | 0.00 | PASS |
| IMPS.value_yoy_pct | 15.28 | 15.28 | 0.00 | PASS |
| NETC.weighted_payment_inr | 170.07 | 170.07 | 0.00 | PASS |
| NETC.volume_share_pct | 2.32 | 2.32 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 3.61 | 3.61 | 0.00 | PASS |
| NETC.value_yoy_pct | 8.67 | 8.67 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-06

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-06.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.volume_crore | 1388.51 | 1388.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.value_lakh_crore | 20.07 | 20.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.weighted_payment_inr | 1445.49 | 1445.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.volume_share_pct | 94.22 | 94.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.value_share_pct | 77.47 | 77.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.volume_yoy_pct | 48.74 | 48.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.value_yoy_pct | 36.03 | 36.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.volume_crore | 51.68 | 51.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.value_lakh_crore | 5.78 | 5.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.weighted_payment_inr | 11181.31 | 11181.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.volume_share_pct | 3.51 | 3.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.value_share_pct | 22.30 | 22.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.volume_yoy_pct | 10.39 | 10.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.value_yoy_pct | 15.45 | 15.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.volume_crore | 33.44 | 33.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.weighted_payment_inr | 172.84 | 172.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.volume_share_pct | 2.27 | 2.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.volume_yoy_pct | 5.79 | 5.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.value_yoy_pct | 11.24 | 11.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.volume_crore | 1473.63 | 1473.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.value_lakh_crore | 25.91 | 25.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.weighted_payment_inr | 1758.01 | 1758.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.volume_yoy_pct | 45.63 | 45.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.value_yoy_pct | 30.77 | 30.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-06.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1445.49 | 1445.49 | 0.00 | PASS |
| UPI.volume_share_pct | 94.22 | 94.22 | 0.00 | PASS |
| UPI.value_share_pct | 77.47 | 77.47 | 0.00 | PASS |
| UPI.volume_yoy_pct | 48.74 | 48.74 | 0.00 | PASS |
| UPI.value_yoy_pct | 36.03 | 36.03 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 11181.31 | 11181.31 | 0.00 | PASS |
| IMPS.volume_share_pct | 3.51 | 3.51 | 0.00 | PASS |
| IMPS.value_share_pct | 22.30 | 22.30 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 10.39 | 10.39 | 0.00 | PASS |
| IMPS.value_yoy_pct | 15.45 | 15.45 | 0.00 | PASS |
| NETC.weighted_payment_inr | 172.84 | 172.84 | 0.00 | PASS |
| NETC.volume_share_pct | 2.27 | 2.27 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 5.79 | 5.79 | 0.00 | PASS |
| NETC.value_yoy_pct | 11.24 | 11.24 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-07

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-07.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.volume_crore | 1443.56 | 1443.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.value_lakh_crore | 20.64 | 20.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.weighted_payment_inr | 1430.01 | 1430.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.volume_share_pct | 94.67 | 94.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.value_share_pct | 77.52 | 77.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.volume_yoy_pct | 44.87 | 44.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.value_yoy_pct | 34.61 | 34.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.volume_crore | 49.03 | 49.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.value_lakh_crore | 5.93 | 5.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.weighted_payment_inr | 12098.73 | 12098.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.volume_share_pct | 3.22 | 3.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.value_share_pct | 22.27 | 22.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.volume_yoy_pct | 0.12 | 0.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.value_yoy_pct | 15.78 | 15.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.volume_crore | 32.27 | 32.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.weighted_payment_inr | 172.83 | 172.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.volume_share_pct | 2.12 | 2.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.volume_yoy_pct | 9.39 | 9.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.value_yoy_pct | 11.99 | 11.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.volume_crore | 1524.86 | 1524.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.value_lakh_crore | 26.63 | 26.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.weighted_payment_inr | 1746.42 | 1746.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.volume_yoy_pct | 41.86 | 41.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.value_yoy_pct | 29.85 | 29.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-07.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1430.01 | 1430.01 | 0.00 | PASS |
| UPI.volume_share_pct | 94.67 | 94.67 | 0.00 | PASS |
| UPI.value_share_pct | 77.52 | 77.52 | 0.00 | PASS |
| UPI.volume_yoy_pct | 44.87 | 44.87 | 0.00 | PASS |
| UPI.value_yoy_pct | 34.61 | 34.61 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 12098.73 | 12098.73 | 0.00 | PASS |
| IMPS.volume_share_pct | 3.22 | 3.22 | 0.00 | PASS |
| IMPS.value_share_pct | 22.27 | 22.27 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 0.12 | 0.12 | 0.00 | PASS |
| IMPS.value_yoy_pct | 15.78 | 15.78 | 0.00 | PASS |
| NETC.weighted_payment_inr | 172.83 | 172.83 | 0.00 | PASS |
| NETC.volume_share_pct | 2.12 | 2.12 | 0.00 | PASS |
| NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS |
| NETC.volume_yoy_pct | 9.39 | 9.39 | 0.00 | PASS |
| NETC.value_yoy_pct | 11.99 | 11.99 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-08

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-08.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.volume_crore | 1496.31 | 1496.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.value_lakh_crore | 20.61 | 20.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.weighted_payment_inr | 1377.22 | 1377.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.volume_share_pct | 95.03 | 95.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.value_share_pct | 77.93 | 77.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.volume_yoy_pct | 41.35 | 41.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.value_yoy_pct | 30.71 | 30.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.volume_crore | 45.33 | 45.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.value_lakh_crore | 5.78 | 5.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.weighted_payment_inr | 12747.62 | 12747.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.volume_share_pct | 2.88 | 2.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.value_share_pct | 21.85 | 21.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.volume_yoy_pct | -7.32 | -7.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.value_yoy_pct | 12.37 | 12.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.volume_crore | 32.90 | 32.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.weighted_payment_inr | 170.54 | 170.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.volume_share_pct | 2.09 | 2.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.volume_yoy_pct | 6.80 | 6.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.value_yoy_pct | 8.40 | 8.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.volume_crore | 1574.54 | 1574.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.value_lakh_crore | 26.44 | 26.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.weighted_payment_inr | 1679.37 | 1679.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.volume_yoy_pct | 38.32 | 38.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.value_yoy_pct | 26.16 | 26.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-08.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1377.22 | 1377.22 | 0.00 | PASS |
| UPI.volume_share_pct | 95.03 | 95.03 | 0.00 | PASS |
| UPI.value_share_pct | 77.93 | 77.93 | 0.00 | PASS |
| UPI.volume_yoy_pct | 41.35 | 41.35 | 0.00 | PASS |
| UPI.value_yoy_pct | 30.71 | 30.71 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 12747.62 | 12747.62 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.88 | 2.88 | 0.00 | PASS |
| IMPS.value_share_pct | 21.85 | 21.85 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -7.32 | -7.32 | 0.00 | PASS |
| IMPS.value_yoy_pct | 12.37 | 12.37 | 0.00 | PASS |
| NETC.weighted_payment_inr | 170.54 | 170.54 | 0.00 | PASS |
| NETC.volume_share_pct | 2.09 | 2.09 | 0.00 | PASS |
| NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS |
| NETC.volume_yoy_pct | 6.80 | 6.80 | 0.00 | PASS |
| NETC.value_yoy_pct | 8.40 | 8.40 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-09

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-09.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.volume_crore | 1504.18 | 1504.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.value_lakh_crore | 20.64 | 20.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.weighted_payment_inr | 1372.18 | 1372.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.volume_share_pct | 95.26 | 95.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.value_share_pct | 78.33 | 78.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.volume_yoy_pct | 42.50 | 42.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.value_yoy_pct | 30.70 | 30.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.volume_crore | 42.99 | 42.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.value_lakh_crore | 5.65 | 5.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.weighted_payment_inr | 13147.09 | 13147.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.volume_share_pct | 2.72 | 2.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.value_share_pct | 21.45 | 21.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.volume_yoy_pct | -9.09 | -9.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.value_yoy_pct | 11.38 | 11.38 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.volume_crore | 31.84 | 31.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.weighted_payment_inr | 176.52 | 176.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.volume_share_pct | 2.02 | 2.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.volume_yoy_pct | 6.51 | 6.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.value_yoy_pct | 10.45 | 10.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.volume_crore | 1579.01 | 1579.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.value_lakh_crore | 26.35 | 26.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.weighted_payment_inr | 1668.67 | 1668.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.volume_yoy_pct | 39.40 | 39.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.value_yoy_pct | 25.97 | 25.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-09.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1372.18 | 1372.18 | 0.00 | PASS |
| UPI.volume_share_pct | 95.26 | 95.26 | 0.00 | PASS |
| UPI.value_share_pct | 78.33 | 78.33 | 0.00 | PASS |
| UPI.volume_yoy_pct | 42.50 | 42.50 | 0.00 | PASS |
| UPI.value_yoy_pct | 30.70 | 30.70 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13147.09 | 13147.09 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.72 | 2.72 | 0.00 | PASS |
| IMPS.value_share_pct | 21.45 | 21.45 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -9.09 | -9.09 | 0.00 | PASS |
| IMPS.value_yoy_pct | 11.38 | 11.38 | 0.00 | PASS |
| NETC.weighted_payment_inr | 176.52 | 176.52 | 0.00 | PASS |
| NETC.volume_share_pct | 2.02 | 2.02 | 0.00 | PASS |
| NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS |
| NETC.volume_yoy_pct | 6.51 | 6.51 | 0.00 | PASS |
| NETC.value_yoy_pct | 10.45 | 10.45 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-10

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-10.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.volume_crore | 1658.50 | 1658.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.value_lakh_crore | 23.50 | 23.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.weighted_payment_inr | 1416.84 | 1416.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.volume_share_pct | 95.33 | 95.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.value_share_pct | 78.71 | 78.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.volume_yoy_pct | 45.37 | 45.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.value_yoy_pct | 36.95 | 36.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.volume_crore | 46.68 | 46.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.value_lakh_crore | 6.29 | 6.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.weighted_payment_inr | 13482.32 | 13482.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.volume_share_pct | 2.68 | 2.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.value_share_pct | 21.08 | 21.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.volume_yoy_pct | -5.29 | -5.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.value_yoy_pct | 16.93 | 16.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.volume_crore | 34.50 | 34.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.weighted_payment_inr | 177.26 | 177.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.volume_share_pct | 1.98 | 1.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.value_share_pct | 0.20 | 0.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.volume_yoy_pct | 7.90 | 7.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.value_yoy_pct | 10.39 | 10.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.volume_crore | 1739.68 | 1739.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.value_lakh_crore | 29.85 | 29.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.weighted_payment_inr | 1716.02 | 1716.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.volume_yoy_pct | 42.35 | 42.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.value_yoy_pct | 32.12 | 32.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-10.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1416.84 | 1416.84 | 0.00 | PASS |
| UPI.volume_share_pct | 95.33 | 95.33 | 0.00 | PASS |
| UPI.value_share_pct | 78.71 | 78.71 | 0.00 | PASS |
| UPI.volume_yoy_pct | 45.37 | 45.37 | 0.00 | PASS |
| UPI.value_yoy_pct | 36.95 | 36.95 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13482.32 | 13482.32 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.68 | 2.68 | 0.00 | PASS |
| IMPS.value_share_pct | 21.08 | 21.08 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -5.29 | -5.29 | 0.00 | PASS |
| IMPS.value_yoy_pct | 16.93 | 16.93 | 0.00 | PASS |
| NETC.weighted_payment_inr | 177.26 | 177.26 | 0.00 | PASS |
| NETC.volume_share_pct | 1.98 | 1.98 | 0.00 | PASS |
| NETC.value_share_pct | 0.20 | 0.20 | 0.00 | PASS |
| NETC.volume_yoy_pct | 7.90 | 7.90 | 0.00 | PASS |
| NETC.value_yoy_pct | 10.39 | 10.39 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-11

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-11.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.volume_crore | 1548.20 | 1548.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.value_lakh_crore | 21.55 | 21.55 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.weighted_payment_inr | 1392.06 | 1392.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.volume_share_pct | 95.28 | 95.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.value_share_pct | 79.25 | 79.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.volume_yoy_pct | 37.80 | 37.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.value_yoy_pct | 23.88 | 23.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.volume_crore | 40.79 | 40.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.value_lakh_crore | 5.58 | 5.58 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.weighted_payment_inr | 13687.18 | 13687.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.volume_share_pct | 2.51 | 2.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.value_share_pct | 20.53 | 20.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.volume_yoy_pct | -13.65 | -13.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.value_yoy_pct | 4.36 | 4.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.volume_crore | 35.88 | 35.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.weighted_payment_inr | 169.17 | 169.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.volume_share_pct | 2.21 | 2.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.volume_yoy_pct | 11.86 | 11.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.value_yoy_pct | 14.47 | 14.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.volume_crore | 1624.88 | 1624.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.value_lakh_crore | 27.20 | 27.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.weighted_payment_inr | 1673.72 | 1673.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.volume_yoy_pct | 35.09 | 35.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.value_yoy_pct | 19.28 | 19.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-11.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1392.06 | 1392.06 | 0.00 | PASS |
| UPI.volume_share_pct | 95.28 | 95.28 | 0.00 | PASS |
| UPI.value_share_pct | 79.25 | 79.25 | 0.00 | PASS |
| UPI.volume_yoy_pct | 37.80 | 37.80 | 0.00 | PASS |
| UPI.value_yoy_pct | 23.88 | 23.88 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13687.18 | 13687.18 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.51 | 2.51 | 0.00 | PASS |
| IMPS.value_share_pct | 20.53 | 20.53 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -13.65 | -13.65 | 0.00 | PASS |
| IMPS.value_yoy_pct | 4.36 | 4.36 | 0.00 | PASS |
| NETC.weighted_payment_inr | 169.17 | 169.17 | 0.00 | PASS |
| NETC.volume_share_pct | 2.21 | 2.21 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 11.86 | 11.86 | 0.00 | PASS |
| NETC.value_yoy_pct | 14.47 | 14.47 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2024-12

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2024-12.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.volume_crore | 1673.00 | 1673.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.value_lakh_crore | 23.25 | 23.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.weighted_payment_inr | 1389.54 | 1389.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.volume_share_pct | 95.31 | 95.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.value_share_pct | 79.26 | 79.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.volume_yoy_pct | 39.18 | 39.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.value_yoy_pct | 27.52 | 27.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.volume_crore | 44.12 | 44.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.value_lakh_crore | 6.02 | 6.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.weighted_payment_inr | 13635.62 | 13635.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.volume_share_pct | 2.51 | 2.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.value_share_pct | 20.51 | 20.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.volume_yoy_pct | -11.55 | -11.55 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.value_yoy_pct | 5.51 | 5.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.volume_crore | 38.20 | 38.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.weighted_payment_inr | 173.89 | 173.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.volume_share_pct | 2.18 | 2.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.volume_yoy_pct | 9.78 | 9.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.value_yoy_pct | 13.33 | 13.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.volume_crore | 1755.32 | 1755.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.value_lakh_crore | 29.33 | 29.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.weighted_payment_inr | 1670.86 | 1670.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.volume_yoy_pct | 36.42 | 36.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.value_yoy_pct | 22.26 | 22.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2024-12.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1389.54 | 1389.54 | 0.00 | PASS |
| UPI.volume_share_pct | 95.31 | 95.31 | 0.00 | PASS |
| UPI.value_share_pct | 79.26 | 79.26 | 0.00 | PASS |
| UPI.volume_yoy_pct | 39.18 | 39.18 | 0.00 | PASS |
| UPI.value_yoy_pct | 27.52 | 27.52 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13635.62 | 13635.62 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.51 | 2.51 | 0.00 | PASS |
| IMPS.value_share_pct | 20.51 | 20.51 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -11.55 | -11.55 | 0.00 | PASS |
| IMPS.value_yoy_pct | 5.51 | 5.51 | 0.00 | PASS |
| NETC.weighted_payment_inr | 173.89 | 173.89 | 0.00 | PASS |
| NETC.volume_share_pct | 2.18 | 2.18 | 0.00 | PASS |
| NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS |
| NETC.volume_yoy_pct | 9.78 | 9.78 | 0.00 | PASS |
| NETC.value_yoy_pct | 13.33 | 13.33 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-01

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-01.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.volume_crore | 1699.60 | 1699.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.value_lakh_crore | 23.48 | 23.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.weighted_payment_inr | 1381.52 | 1381.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.volume_share_pct | 95.37 | 95.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.value_share_pct | 79.30 | 79.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.volume_yoy_pct | 39.28 | 39.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.value_yoy_pct | 27.54 | 27.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.volume_crore | 44.42 | 44.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.value_lakh_crore | 6.06 | 6.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.weighted_payment_inr | 13651.35 | 13651.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.volume_share_pct | 2.49 | 2.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.value_share_pct | 20.48 | 20.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.volume_yoy_pct | -12.69 | -12.69 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.value_yoy_pct | 7.08 | 7.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.volume_crore | 38.03 | 38.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.weighted_payment_inr | 173.90 | 173.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.volume_share_pct | 2.13 | 2.13 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.volume_yoy_pct | 14.77 | 14.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.value_yoy_pct | 18.95 | 18.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.volume_crore | 1782.05 | 1782.05 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.value_lakh_crore | 29.61 | 29.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.weighted_payment_inr | 1661.61 | 1661.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.volume_yoy_pct | 36.63 | 36.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.value_yoy_pct | 22.72 | 22.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-01.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1381.52 | 1381.52 | 0.00 | PASS |
| UPI.volume_share_pct | 95.37 | 95.37 | 0.00 | PASS |
| UPI.value_share_pct | 79.30 | 79.30 | 0.00 | PASS |
| UPI.volume_yoy_pct | 39.28 | 39.28 | 0.00 | PASS |
| UPI.value_yoy_pct | 27.54 | 27.54 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13651.35 | 13651.35 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.49 | 2.49 | 0.00 | PASS |
| IMPS.value_share_pct | 20.48 | 20.48 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -12.69 | -12.69 | 0.00 | PASS |
| IMPS.value_yoy_pct | 7.08 | 7.08 | 0.00 | PASS |
| NETC.weighted_payment_inr | 173.90 | 173.90 | 0.00 | PASS |
| NETC.volume_share_pct | 2.13 | 2.13 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 14.77 | 14.77 | 0.00 | PASS |
| NETC.value_yoy_pct | 18.95 | 18.95 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-02

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-02.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.volume_crore | 1610.62 | 1610.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.value_lakh_crore | 21.96 | 21.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.weighted_payment_inr | 1363.75 | 1363.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.volume_share_pct | 95.33 | 95.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.value_share_pct | 79.41 | 79.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.volume_yoy_pct | 33.08 | 33.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.value_yoy_pct | 20.17 | 20.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.volume_crore | 40.48 | 40.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.value_lakh_crore | 5.63 | 5.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.weighted_payment_inr | 13909.09 | 13909.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.volume_share_pct | 2.40 | 2.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.value_share_pct | 20.36 | 20.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.volume_yoy_pct | -24.28 | -24.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.value_yoy_pct | -0.88 | -0.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.volume_crore | 38.39 | 38.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.weighted_payment_inr | 171.95 | 171.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.volume_share_pct | 2.27 | 2.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.volume_yoy_pct | 18.70 | 18.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.value_yoy_pct | 18.27 | 18.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.volume_crore | 1689.49 | 1689.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.value_lakh_crore | 27.66 | 27.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.weighted_payment_inr | 1637.28 | 1637.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.volume_yoy_pct | 30.35 | 30.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.value_yoy_pct | 15.18 | 15.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-02.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1363.75 | 1363.75 | 0.00 | PASS |
| UPI.volume_share_pct | 95.33 | 95.33 | 0.00 | PASS |
| UPI.value_share_pct | 79.41 | 79.41 | 0.00 | PASS |
| UPI.volume_yoy_pct | 33.08 | 33.08 | 0.00 | PASS |
| UPI.value_yoy_pct | 20.17 | 20.17 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13909.09 | 13909.09 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.40 | 2.40 | 0.00 | PASS |
| IMPS.value_share_pct | 20.36 | 20.36 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -24.28 | -24.28 | 0.00 | PASS |
| IMPS.value_yoy_pct | -0.88 | -0.88 | 0.00 | PASS |
| NETC.weighted_payment_inr | 171.95 | 171.95 | 0.00 | PASS |
| NETC.volume_share_pct | 2.27 | 2.27 | 0.00 | PASS |
| NETC.value_share_pct | 0.24 | 0.24 | 0.00 | PASS |
| NETC.volume_yoy_pct | 18.70 | 18.70 | 0.00 | PASS |
| NETC.value_yoy_pct | 18.27 | 18.27 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-03

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-03.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.volume_crore | 1830.15 | 1830.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.value_lakh_crore | 24.77 | 24.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.weighted_payment_inr | 1353.56 | 1353.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.volume_share_pct | 95.61 | 95.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.value_share_pct | 78.60 | 78.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.volume_yoy_pct | 36.17 | 36.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.value_yoy_pct | 25.22 | 25.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.volume_crore | 46.16 | 46.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.value_lakh_crore | 6.68 | 6.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.weighted_payment_inr | 14466.10 | 14466.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.volume_share_pct | 2.41 | 2.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.value_share_pct | 21.19 | 21.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.volume_yoy_pct | -20.49 | -20.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.value_yoy_pct | 5.22 | 5.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.volume_crore | 37.91 | 37.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.weighted_payment_inr | 179.36 | 179.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.volume_share_pct | 1.98 | 1.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.volume_yoy_pct | 11.92 | 11.92 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.value_yoy_pct | 14.49 | 14.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.volume_crore | 1914.23 | 1914.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.value_lakh_crore | 31.52 | 31.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.weighted_payment_inr | 1646.53 | 1646.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.volume_yoy_pct | 33.31 | 33.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.value_yoy_pct | 20.35 | 20.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-03.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1353.56 | 1353.56 | 0.00 | PASS |
| UPI.volume_share_pct | 95.61 | 95.61 | 0.00 | PASS |
| UPI.value_share_pct | 78.60 | 78.60 | 0.00 | PASS |
| UPI.volume_yoy_pct | 36.17 | 36.17 | 0.00 | PASS |
| UPI.value_yoy_pct | 25.22 | 25.22 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 14466.10 | 14466.10 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.41 | 2.41 | 0.00 | PASS |
| IMPS.value_share_pct | 21.19 | 21.19 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -20.49 | -20.49 | 0.00 | PASS |
| IMPS.value_yoy_pct | 5.22 | 5.22 | 0.00 | PASS |
| NETC.weighted_payment_inr | 179.36 | 179.36 | 0.00 | PASS |
| NETC.volume_share_pct | 1.98 | 1.98 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 11.92 | 11.92 | 0.00 | PASS |
| NETC.value_yoy_pct | 14.49 | 14.49 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-04

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-04.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.volume_crore | 1789.34 | 1789.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.value_lakh_crore | 23.95 | 23.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.weighted_payment_inr | 1338.44 | 1338.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.volume_share_pct | 95.56 | 95.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.value_share_pct | 79.21 | 79.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.volume_yoy_pct | 34.50 | 34.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.value_yoy_pct | 21.91 | 21.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.volume_crore | 44.93 | 44.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.value_lakh_crore | 6.22 | 6.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.weighted_payment_inr | 13837.87 | 13837.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.volume_share_pct | 2.40 | 2.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.value_share_pct | 20.56 | 20.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.volume_yoy_pct | -18.37 | -18.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.value_yoy_pct | 4.96 | 4.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.volume_crore | 38.26 | 38.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.weighted_payment_inr | 177.78 | 177.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.volume_share_pct | 2.04 | 2.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.volume_yoy_pct | 16.60 | 16.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.value_yoy_pct | 21.62 | 21.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.volume_crore | 1872.53 | 1872.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.value_lakh_crore | 30.23 | 30.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.weighted_payment_inr | 1614.61 | 1614.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.volume_yoy_pct | 32.03 | 32.03 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.value_yoy_pct | 17.99 | 17.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-04.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1338.44 | 1338.44 | 0.00 | PASS |
| UPI.volume_share_pct | 95.56 | 95.56 | 0.00 | PASS |
| UPI.value_share_pct | 79.21 | 79.21 | 0.00 | PASS |
| UPI.volume_yoy_pct | 34.50 | 34.50 | 0.00 | PASS |
| UPI.value_yoy_pct | 21.91 | 21.91 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13837.87 | 13837.87 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.40 | 2.40 | 0.00 | PASS |
| IMPS.value_share_pct | 20.56 | 20.56 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -18.37 | -18.37 | 0.00 | PASS |
| IMPS.value_yoy_pct | 4.96 | 4.96 | 0.00 | PASS |
| NETC.weighted_payment_inr | 177.78 | 177.78 | 0.00 | PASS |
| NETC.volume_share_pct | 2.04 | 2.04 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 16.60 | 16.60 | 0.00 | PASS |
| NETC.value_yoy_pct | 21.62 | 21.62 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-05

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-05.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.volume_crore | 1867.75 | 1867.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.value_lakh_crore | 25.14 | 25.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.weighted_payment_inr | 1346.17 | 1346.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.volume_share_pct | 95.56 | 95.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.value_share_pct | 79.51 | 79.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.volume_yoy_pct | 33.07 | 33.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.value_yoy_pct | 22.95 | 22.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.volume_crore | 46.37 | 46.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.value_lakh_crore | 6.41 | 6.41 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.weighted_payment_inr | 13821.93 | 13821.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.volume_share_pct | 2.37 | 2.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.value_share_pct | 20.27 | 20.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.volume_yoy_pct | -16.86 | -16.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.value_yoy_pct | 5.72 | 5.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.volume_crore | 40.44 | 40.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.weighted_payment_inr | 175.24 | 175.24 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.volume_share_pct | 2.07 | 2.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.volume_yoy_pct | 16.43 | 16.43 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.value_yoy_pct | 19.96 | 19.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.volume_crore | 1954.56 | 1954.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.value_lakh_crore | 31.62 | 31.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.weighted_payment_inr | 1617.89 | 1617.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.volume_yoy_pct | 30.82 | 30.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.value_yoy_pct | 19.02 | 19.02 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-05.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1346.17 | 1346.17 | 0.00 | PASS |
| UPI.volume_share_pct | 95.56 | 95.56 | 0.00 | PASS |
| UPI.value_share_pct | 79.51 | 79.51 | 0.00 | PASS |
| UPI.volume_yoy_pct | 33.07 | 33.07 | 0.00 | PASS |
| UPI.value_yoy_pct | 22.95 | 22.95 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13821.93 | 13821.93 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.37 | 2.37 | 0.00 | PASS |
| IMPS.value_share_pct | 20.27 | 20.27 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -16.86 | -16.86 | 0.00 | PASS |
| IMPS.value_yoy_pct | 5.72 | 5.72 | 0.00 | PASS |
| NETC.weighted_payment_inr | 175.24 | 175.24 | 0.00 | PASS |
| NETC.volume_share_pct | 2.07 | 2.07 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 16.43 | 16.43 | 0.00 | PASS |
| NETC.value_yoy_pct | 19.96 | 19.96 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-06

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-06.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.volume_crore | 1839.50 | 1839.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.value_lakh_crore | 24.04 | 24.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.weighted_payment_inr | 1306.84 | 1306.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.volume_share_pct | 95.66 | 95.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.value_share_pct | 79.68 | 79.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.volume_yoy_pct | 32.48 | 32.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.value_yoy_pct | 19.77 | 19.77 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.volume_crore | 44.81 | 44.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.value_lakh_crore | 6.06 | 6.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.weighted_payment_inr | 13531.72 | 13531.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.volume_share_pct | 2.33 | 2.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.value_share_pct | 20.10 | 20.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.volume_yoy_pct | -13.28 | -13.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.value_yoy_pct | 4.94 | 4.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.volume_crore | 38.63 | 38.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.weighted_payment_inr | 175.87 | 175.87 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.volume_share_pct | 2.01 | 2.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.volume_yoy_pct | 15.51 | 15.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.value_yoy_pct | 17.54 | 17.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.volume_crore | 1922.94 | 1922.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.value_lakh_crore | 30.17 | 30.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.weighted_payment_inr | 1568.99 | 1568.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.volume_yoy_pct | 30.49 | 30.49 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.value_yoy_pct | 16.46 | 16.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-06.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1306.84 | 1306.84 | 0.00 | PASS |
| UPI.volume_share_pct | 95.66 | 95.66 | 0.00 | PASS |
| UPI.value_share_pct | 79.68 | 79.68 | 0.00 | PASS |
| UPI.volume_yoy_pct | 32.48 | 32.48 | 0.00 | PASS |
| UPI.value_yoy_pct | 19.77 | 19.77 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13531.72 | 13531.72 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.33 | 2.33 | 0.00 | PASS |
| IMPS.value_share_pct | 20.10 | 20.10 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -13.28 | -13.28 | 0.00 | PASS |
| IMPS.value_yoy_pct | 4.94 | 4.94 | 0.00 | PASS |
| NETC.weighted_payment_inr | 175.87 | 175.87 | 0.00 | PASS |
| NETC.volume_share_pct | 2.01 | 2.01 | 0.00 | PASS |
| NETC.value_share_pct | 0.23 | 0.23 | 0.00 | PASS |
| NETC.volume_yoy_pct | 15.51 | 15.51 | 0.00 | PASS |
| NETC.value_yoy_pct | 17.54 | 17.54 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-07

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-07.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.volume_crore | 1946.80 | 1946.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.value_lakh_crore | 25.08 | 25.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.weighted_payment_inr | 1288.53 | 1288.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.volume_share_pct | 95.80 | 95.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.value_share_pct | 79.72 | 79.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.volume_yoy_pct | 34.86 | 34.86 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.value_yoy_pct | 21.52 | 21.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.volume_crore | 48.22 | 48.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.value_lakh_crore | 6.31 | 6.31 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.weighted_payment_inr | 13094.66 | 13094.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.volume_share_pct | 2.37 | 2.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.value_share_pct | 20.07 | 20.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.volume_yoy_pct | -1.65 | -1.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.value_yoy_pct | 6.45 | 6.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.volume_crore | 37.06 | 37.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.weighted_payment_inr | 179.95 | 179.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.volume_share_pct | 1.82 | 1.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.volume_yoy_pct | 14.83 | 14.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.value_yoy_pct | 19.56 | 19.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.volume_crore | 2032.07 | 2032.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.value_lakh_crore | 31.47 | 31.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.weighted_payment_inr | 1548.46 | 1548.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.volume_yoy_pct | 33.26 | 33.26 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.value_yoy_pct | 18.16 | 18.16 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-07.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1288.53 | 1288.53 | 0.00 | PASS |
| UPI.volume_share_pct | 95.80 | 95.80 | 0.00 | PASS |
| UPI.value_share_pct | 79.72 | 79.72 | 0.00 | PASS |
| UPI.volume_yoy_pct | 34.86 | 34.86 | 0.00 | PASS |
| UPI.value_yoy_pct | 21.52 | 21.52 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 13094.66 | 13094.66 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.37 | 2.37 | 0.00 | PASS |
| IMPS.value_share_pct | 20.07 | 20.07 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -1.65 | -1.65 | 0.00 | PASS |
| IMPS.value_yoy_pct | 6.45 | 6.45 | 0.00 | PASS |
| NETC.weighted_payment_inr | 179.95 | 179.95 | 0.00 | PASS |
| NETC.volume_share_pct | 1.82 | 1.82 | 0.00 | PASS |
| NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS |
| NETC.volume_yoy_pct | 14.83 | 14.83 | 0.00 | PASS |
| NETC.value_yoy_pct | 19.56 | 19.56 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-08

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-08.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.volume_crore | 2000.83 | 2000.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.value_lakh_crore | 24.85 | 24.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.weighted_payment_inr | 1242.22 | 1242.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.volume_share_pct | 95.93 | 95.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.value_share_pct | 80.44 | 80.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.volume_yoy_pct | 33.72 | 33.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.value_yoy_pct | 20.61 | 20.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.volume_crore | 47.73 | 47.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.value_lakh_crore | 5.98 | 5.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.weighted_payment_inr | 12520.40 | 12520.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.volume_share_pct | 2.29 | 2.29 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.value_share_pct | 19.34 | 19.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.volume_yoy_pct | 5.28 | 5.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.value_yoy_pct | 3.40 | 3.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.volume_crore | 37.07 | 37.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.weighted_payment_inr | 179.70 | 179.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.volume_share_pct | 1.78 | 1.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.volume_yoy_pct | 12.67 | 12.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.value_yoy_pct | 18.72 | 18.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.volume_crore | 2085.62 | 2085.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.value_lakh_crore | 30.90 | 30.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.weighted_payment_inr | 1481.42 | 1481.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.volume_yoy_pct | 32.46 | 32.46 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.value_yoy_pct | 16.85 | 16.85 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-08.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1242.22 | 1242.22 | 0.00 | PASS |
| UPI.volume_share_pct | 95.93 | 95.93 | 0.00 | PASS |
| UPI.value_share_pct | 80.44 | 80.44 | 0.00 | PASS |
| UPI.volume_yoy_pct | 33.72 | 33.72 | 0.00 | PASS |
| UPI.value_yoy_pct | 20.61 | 20.61 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 12520.40 | 12520.40 | 0.00 | PASS |
| IMPS.volume_share_pct | 2.29 | 2.29 | 0.00 | PASS |
| IMPS.value_share_pct | 19.34 | 19.34 | 0.00 | PASS |
| IMPS.volume_yoy_pct | 5.28 | 5.28 | 0.00 | PASS |
| IMPS.value_yoy_pct | 3.40 | 3.40 | 0.00 | PASS |
| NETC.weighted_payment_inr | 179.70 | 179.70 | 0.00 | PASS |
| NETC.volume_share_pct | 1.78 | 1.78 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 12.67 | 12.67 | 0.00 | PASS |
| NETC.value_yoy_pct | 18.72 | 18.72 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-09

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-09.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.volume_crore | 1963.34 | 1963.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.value_lakh_crore | 24.90 | 24.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.weighted_payment_inr | 1268.11 | 1268.11 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.volume_share_pct | 96.43 | 96.43 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.value_share_pct | 80.50 | 80.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.volume_yoy_pct | 30.53 | 30.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.value_yoy_pct | 20.63 | 20.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.volume_crore | 39.44 | 39.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.value_lakh_crore | 5.97 | 5.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.weighted_payment_inr | 15133.81 | 15133.81 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.volume_share_pct | 1.94 | 1.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.value_share_pct | 19.30 | 19.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.volume_yoy_pct | -8.27 | -8.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.value_yoy_pct | 5.59 | 5.59 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.volume_crore | 33.28 | 33.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.value_lakh_crore | 0.06 | 0.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.weighted_payment_inr | 192.98 | 192.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.volume_share_pct | 1.63 | 1.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.volume_yoy_pct | 4.51 | 4.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.value_yoy_pct | 14.25 | 14.25 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.volume_crore | 2036.06 | 2036.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.value_lakh_crore | 30.93 | 30.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.weighted_payment_inr | 1519.12 | 1519.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.volume_yoy_pct | 28.95 | 28.95 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.value_yoy_pct | 17.39 | 17.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-09.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1268.11 | 1268.11 | 0.00 | PASS |
| UPI.volume_share_pct | 96.43 | 96.43 | 0.00 | PASS |
| UPI.value_share_pct | 80.50 | 80.50 | 0.00 | PASS |
| UPI.volume_yoy_pct | 30.53 | 30.53 | 0.00 | PASS |
| UPI.value_yoy_pct | 20.63 | 20.63 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 15133.81 | 15133.81 | 0.00 | PASS |
| IMPS.volume_share_pct | 1.94 | 1.94 | 0.00 | PASS |
| IMPS.value_share_pct | 19.30 | 19.30 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -8.27 | -8.27 | 0.00 | PASS |
| IMPS.value_yoy_pct | 5.59 | 5.59 | 0.00 | PASS |
| NETC.weighted_payment_inr | 192.98 | 192.98 | 0.00 | PASS |
| NETC.volume_share_pct | 1.63 | 1.63 | 0.00 | PASS |
| NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS |
| NETC.volume_yoy_pct | 4.51 | 4.51 | 0.00 | PASS |
| NETC.value_yoy_pct | 14.25 | 14.25 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-10

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-10.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.volume_crore | 2070.09 | 2070.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.value_lakh_crore | 27.28 | 27.28 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.weighted_payment_inr | 1317.71 | 1317.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.volume_share_pct | 96.44 | 96.44 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.value_share_pct | 80.79 | 80.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.volume_yoy_pct | 24.82 | 24.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.value_yoy_pct | 16.09 | 16.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.volume_crore | 40.36 | 40.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.value_lakh_crore | 6.42 | 6.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.weighted_payment_inr | 15906.33 | 15906.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.volume_share_pct | 1.88 | 1.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.value_share_pct | 19.01 | 19.01 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.volume_yoy_pct | -13.54 | -13.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.value_yoy_pct | 2.00 | 2.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.volume_crore | 36.09 | 36.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.weighted_payment_inr | 185.23 | 185.23 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.volume_share_pct | 1.68 | 1.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.value_share_pct | 0.20 | 0.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.volume_yoy_pct | 4.63 | 4.63 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.value_yoy_pct | 9.33 | 9.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.volume_crore | 2146.55 | 2146.55 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.value_lakh_crore | 33.76 | 33.76 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.weighted_payment_inr | 1572.96 | 1572.96 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.volume_yoy_pct | 23.39 | 23.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.value_yoy_pct | 13.10 | 13.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-10.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1317.71 | 1317.71 | 0.00 | PASS |
| UPI.volume_share_pct | 96.44 | 96.44 | 0.00 | PASS |
| UPI.value_share_pct | 80.79 | 80.79 | 0.00 | PASS |
| UPI.volume_yoy_pct | 24.82 | 24.82 | 0.00 | PASS |
| UPI.value_yoy_pct | 16.09 | 16.09 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 15906.33 | 15906.33 | 0.00 | PASS |
| IMPS.volume_share_pct | 1.88 | 1.88 | 0.00 | PASS |
| IMPS.value_share_pct | 19.01 | 19.01 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -13.54 | -13.54 | 0.00 | PASS |
| IMPS.value_yoy_pct | 2.00 | 2.00 | 0.00 | PASS |
| NETC.weighted_payment_inr | 185.23 | 185.23 | 0.00 | PASS |
| NETC.volume_share_pct | 1.68 | 1.68 | 0.00 | PASS |
| NETC.value_share_pct | 0.20 | 0.20 | 0.00 | PASS |
| NETC.volume_yoy_pct | 4.63 | 4.63 | 0.00 | PASS |
| NETC.value_yoy_pct | 9.33 | 9.33 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-11

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-11.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.volume_crore | 2046.70 | 2046.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.value_lakh_crore | 26.32 | 26.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.weighted_payment_inr | 1285.79 | 1285.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.volume_share_pct | 96.52 | 96.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.value_share_pct | 80.88 | 80.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.volume_yoy_pct | 32.20 | 32.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.value_yoy_pct | 22.11 | 22.11 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.volume_crore | 36.89 | 36.89 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.value_lakh_crore | 6.15 | 6.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.weighted_payment_inr | 16674.62 | 16674.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.volume_share_pct | 1.74 | 1.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.value_share_pct | 18.91 | 18.91 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.volume_yoy_pct | -9.56 | -9.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.value_yoy_pct | 10.18 | 10.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.volume_crore | 36.94 | 36.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.weighted_payment_inr | 190.75 | 190.75 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.volume_share_pct | 1.74 | 1.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.volume_yoy_pct | 2.94 | 2.94 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.value_yoy_pct | 16.08 | 16.08 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.volume_crore | 2120.53 | 2120.53 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.value_lakh_crore | 32.54 | 32.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.weighted_payment_inr | 1534.45 | 1534.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.volume_yoy_pct | 30.50 | 30.50 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.value_yoy_pct | 19.65 | 19.65 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-11.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1285.79 | 1285.79 | 0.00 | PASS |
| UPI.volume_share_pct | 96.52 | 96.52 | 0.00 | PASS |
| UPI.value_share_pct | 80.88 | 80.88 | 0.00 | PASS |
| UPI.volume_yoy_pct | 32.20 | 32.20 | 0.00 | PASS |
| UPI.value_yoy_pct | 22.11 | 22.11 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 16674.62 | 16674.62 | 0.00 | PASS |
| IMPS.volume_share_pct | 1.74 | 1.74 | 0.00 | PASS |
| IMPS.value_share_pct | 18.91 | 18.91 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -9.56 | -9.56 | 0.00 | PASS |
| IMPS.value_yoy_pct | 10.18 | 10.18 | 0.00 | PASS |
| NETC.weighted_payment_inr | 190.75 | 190.75 | 0.00 | PASS |
| NETC.volume_share_pct | 1.74 | 1.74 | 0.00 | PASS |
| NETC.value_share_pct | 0.22 | 0.22 | 0.00 | PASS |
| NETC.volume_yoy_pct | 2.94 | 2.94 | 0.00 | PASS |
| NETC.value_yoy_pct | 16.08 | 16.08 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2025-12

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2025-12.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.volume_crore | 2163.47 | 2163.47 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.value_lakh_crore | 27.97 | 27.97 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.weighted_payment_inr | 1292.70 | 1292.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.volume_share_pct | 96.59 | 96.59 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.value_share_pct | 80.68 | 80.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.volume_yoy_pct | 29.32 | 29.32 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.value_yoy_pct | 20.30 | 20.30 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.volume_crore | 37.99 | 37.99 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.value_lakh_crore | 6.62 | 6.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.weighted_payment_inr | 17435.70 | 17435.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.volume_share_pct | 1.70 | 1.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.value_share_pct | 19.11 | 19.11 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.volume_yoy_pct | -13.88 | -13.88 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.value_yoy_pct | 10.12 | 10.12 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.volume_crore | 38.37 | 38.37 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.weighted_payment_inr | 192.48 | 192.48 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.volume_share_pct | 1.71 | 1.71 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.volume_yoy_pct | 0.45 | 0.45 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.value_yoy_pct | 11.18 | 11.18 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.volume_crore | 2239.83 | 2239.83 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.value_lakh_crore | 34.67 | 34.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.weighted_payment_inr | 1547.68 | 1547.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.volume_yoy_pct | 27.60 | 27.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.value_yoy_pct | 18.20 | 18.20 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2025-12.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1292.70 | 1292.70 | 0.00 | PASS |
| UPI.volume_share_pct | 96.59 | 96.59 | 0.00 | PASS |
| UPI.value_share_pct | 80.68 | 80.68 | 0.00 | PASS |
| UPI.volume_yoy_pct | 29.32 | 29.32 | 0.00 | PASS |
| UPI.value_yoy_pct | 20.30 | 20.30 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 17435.70 | 17435.70 | 0.00 | PASS |
| IMPS.volume_share_pct | 1.70 | 1.70 | 0.00 | PASS |
| IMPS.value_share_pct | 19.11 | 19.11 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -13.88 | -13.88 | 0.00 | PASS |
| IMPS.value_yoy_pct | 10.12 | 10.12 | 0.00 | PASS |
| NETC.weighted_payment_inr | 192.48 | 192.48 | 0.00 | PASS |
| NETC.volume_share_pct | 1.71 | 1.71 | 0.00 | PASS |
| NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS |
| NETC.volume_yoy_pct | 0.45 | 0.45 | 0.00 | PASS |
| NETC.value_yoy_pct | 11.18 | 11.18 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2026-01

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2026-01.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.volume_crore | 2170.34 | 2170.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.value_lakh_crore | 28.33 | 28.33 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.weighted_payment_inr | 1305.54 | 1305.54 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.volume_share_pct | 96.67 | 96.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.value_share_pct | 80.64 | 80.64 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.volume_yoy_pct | 27.70 | 27.70 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.value_yoy_pct | 20.67 | 20.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.volume_crore | 37.40 | 37.40 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.value_lakh_crore | 6.73 | 6.73 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.weighted_payment_inr | 17992.93 | 17992.93 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.volume_share_pct | 1.67 | 1.67 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.value_share_pct | 19.15 | 19.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.volume_yoy_pct | -15.80 | -15.80 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.value_yoy_pct | 10.98 | 10.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.volume_crore | 37.34 | 37.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.weighted_payment_inr | 193.68 | 193.68 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.volume_share_pct | 1.66 | 1.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.volume_yoy_pct | -1.82 | -1.82 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.value_yoy_pct | 9.35 | 9.35 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.volume_crore | 2245.09 | 2245.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.value_lakh_crore | 35.14 | 35.14 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.weighted_payment_inr | 1565.06 | 1565.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.volume_yoy_pct | 25.98 | 25.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.value_yoy_pct | 18.66 | 18.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-01.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1305.54 | 1305.54 | 0.00 | PASS |
| UPI.volume_share_pct | 96.67 | 96.67 | 0.00 | PASS |
| UPI.value_share_pct | 80.64 | 80.64 | 0.00 | PASS |
| UPI.volume_yoy_pct | 27.70 | 27.70 | 0.00 | PASS |
| UPI.value_yoy_pct | 20.67 | 20.67 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 17992.93 | 17992.93 | 0.00 | PASS |
| IMPS.volume_share_pct | 1.67 | 1.67 | 0.00 | PASS |
| IMPS.value_share_pct | 19.15 | 19.15 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -15.80 | -15.80 | 0.00 | PASS |
| IMPS.value_yoy_pct | 10.98 | 10.98 | 0.00 | PASS |
| NETC.weighted_payment_inr | 193.68 | 193.68 | 0.00 | PASS |
| NETC.volume_share_pct | 1.66 | 1.66 | 0.00 | PASS |
| NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS |
| NETC.volume_yoy_pct | -1.82 | -1.82 | 0.00 | PASS |
| NETC.value_yoy_pct | 9.35 | 9.35 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2026-02

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2026-02.volume_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.value_leaders | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.volume_crore | 2039.42 | 2039.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.value_lakh_crore | 26.84 | 26.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.weighted_payment_inr | 1316.17 | 1316.17 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.volume_share_pct | 96.74 | 96.74 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.value_share_pct | 80.52 | 80.52 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.volume_yoy_pct | 26.62 | 26.62 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.value_yoy_pct | 22.21 | 22.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.volume_crore | 33.61 | 33.61 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.value_lakh_crore | 6.42 | 6.42 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.weighted_payment_inr | 19116.13 | 19116.13 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.volume_share_pct | 1.59 | 1.59 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.value_share_pct | 19.27 | 19.27 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.volume_yoy_pct | -16.98 | -16.98 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.value_yoy_pct | 14.10 | 14.10 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.volume_crore | 35.04 | 35.04 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.weighted_payment_inr | 197.60 | 197.60 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.volume_share_pct | 1.66 | 1.66 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.volume_yoy_pct | -8.72 | -8.72 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.value_yoy_pct | 4.90 | 4.90 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.volume_crore | 2108.07 | 2108.07 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.value_lakh_crore | 33.34 | 33.34 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.weighted_payment_inr | 1581.36 | 1581.36 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.volume_yoy_pct | 24.78 | 24.78 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.value_yoy_pct | 20.51 | 20.51 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.fastest_growing_channel | UPI | UPI | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-02.highest_average_payment_channel | IMPS | IMPS | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1316.17 | 1316.17 | 0.00 | PASS |
| UPI.volume_share_pct | 96.74 | 96.74 | 0.00 | PASS |
| UPI.value_share_pct | 80.52 | 80.52 | 0.00 | PASS |
| UPI.volume_yoy_pct | 26.62 | 26.62 | 0.00 | PASS |
| UPI.value_yoy_pct | 22.21 | 22.21 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 19116.13 | 19116.13 | 0.00 | PASS |
| IMPS.volume_share_pct | 1.59 | 1.59 | 0.00 | PASS |
| IMPS.value_share_pct | 19.27 | 19.27 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -16.98 | -16.98 | 0.00 | PASS |
| IMPS.value_yoy_pct | 14.10 | 14.10 | 0.00 | PASS |
| NETC.weighted_payment_inr | 197.60 | 197.60 | 0.00 | PASS |
| NETC.volume_share_pct | 1.66 | 1.66 | 0.00 | PASS |
| NETC.value_share_pct | 0.21 | 0.21 | 0.00 | PASS |
| NETC.volume_yoy_pct | -8.72 | -8.72 | 0.00 | PASS |
| NETC.value_yoy_pct | 4.90 | 4.90 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## 2026-03

| Check ID | Extract | MySQL | MySQL − extract | Live status | Dashboard expected | Extract − dashboard | Extract vs dashboard | MySQL − dashboard | MySQL vs dashboard |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- | ---: | --- |
| 2026-03.volume_leaders | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| 2026-03.value_leaders | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| 2026-03.UPI.volume_crore | 2264.11 | 2264.11 | 0.00 | PASS | 2264.11 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.UPI.value_lakh_crore | 29.53 | 29.53 | 0.00 | PASS | 29.53 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.UPI.weighted_payment_inr | 1304.06 | 1304.06 | 0.00 | PASS | 1304.06 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.UPI.volume_share_pct | 96.88 | 96.88 | 0.00 | PASS | 96.88 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.UPI.value_share_pct | 79.80 | 79.80 | 0.00 | PASS | 79.80 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.UPI.volume_yoy_pct | 23.71 | 23.71 | 0.00 | PASS | 23.71 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.UPI.value_yoy_pct | 19.19 | 19.19 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.UPI.volume_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.UPI.value_rank | 1 | 1 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.IMPS.volume_crore | 36.57 | 36.57 | 0.00 | PASS | 36.57 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.IMPS.value_lakh_crore | 7.40 | 7.40 | 0.00 | PASS | 7.40 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.IMPS.weighted_payment_inr | 20241.09 | 20241.09 | 0.00 | PASS | 20241.09 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.IMPS.volume_share_pct | 1.56 | 1.56 | 0.00 | PASS | 1.56 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.IMPS.value_share_pct | 20.01 | 20.01 | 0.00 | PASS | 20.01 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.IMPS.volume_yoy_pct | -20.79 | -20.79 | 0.00 | PASS | -20.79 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.IMPS.value_yoy_pct | 10.84 | 10.84 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.IMPS.volume_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.IMPS.value_rank | 2 | 2 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.NETC.volume_crore | 36.38 | 36.38 | 0.00 | PASS | 36.38 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.NETC.value_lakh_crore | 0.07 | 0.07 | 0.00 | PASS | 0.07 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.NETC.weighted_payment_inr | 197.75 | 197.75 | 0.00 | PASS | 197.75 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.NETC.volume_share_pct | 1.56 | 1.56 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.NETC.value_share_pct | 0.19 | 0.19 | 0.00 | PASS | 0.19 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.NETC.volume_yoy_pct | -4.05 | -4.05 | 0.00 | PASS | -4.05 | 0.00 | PASS | 0.00 | PASS |
| 2026-03.NETC.value_yoy_pct | 5.79 | 5.79 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.NETC.volume_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.NETC.value_rank | 3 | 3 | 0 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.volume_crore | 2337.06 | 2337.06 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.value_lakh_crore | 37.00 | 37.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.weighted_payment_inr | 1583.15 | 1583.15 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.volume_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.value_share_pct | 100.00 | 100.00 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.volume_yoy_pct | 22.09 | 22.09 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.value_yoy_pct | 17.39 | 17.39 | 0.00 | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.volume_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.TOTAL.value_rank | BLANK | BLANK | — | PASS | — | — | UNVERIFIED | — | UNVERIFIED |
| 2026-03.fastest_growing_channel | UPI | UPI | — | PASS | UPI | — | PASS | — | PASS |
| 2026-03.highest_average_payment_channel | IMPS | IMPS | — | PASS | IMPS | — | PASS | — | PASS |

volume_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

value_share_pct sum to 100% — extract **PASS**, MySQL **PASS**.

| MySQL view field | Extract expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| UPI.weighted_payment_inr | 1304.06 | 1304.06 | 0.00 | PASS |
| UPI.volume_share_pct | 96.88 | 96.88 | 0.00 | PASS |
| UPI.value_share_pct | 79.80 | 79.80 | 0.00 | PASS |
| UPI.volume_yoy_pct | 23.71 | 23.71 | 0.00 | PASS |
| UPI.value_yoy_pct | 19.19 | 19.19 | 0.00 | PASS |
| IMPS.weighted_payment_inr | 20241.09 | 20241.09 | 0.00 | PASS |
| IMPS.volume_share_pct | 1.56 | 1.56 | 0.00 | PASS |
| IMPS.value_share_pct | 20.01 | 20.01 | 0.00 | PASS |
| IMPS.volume_yoy_pct | -20.79 | -20.79 | 0.00 | PASS |
| IMPS.value_yoy_pct | 10.84 | 10.84 | 0.00 | PASS |
| NETC.weighted_payment_inr | 197.75 | 197.75 | 0.00 | PASS |
| NETC.volume_share_pct | 1.56 | 1.56 | 0.00 | PASS |
| NETC.value_share_pct | 0.19 | 0.19 | 0.00 | PASS |
| NETC.volume_yoy_pct | -4.05 | -4.05 | 0.00 | PASS |
| NETC.value_yoy_pct | 5.79 | 5.79 | 0.00 | PASS |

MySQL view volume_share_pct sums to 100% — **PASS**.

MySQL view value_share_pct sums to 100% — **PASS**.

## Validation status

**Source-to-MySQL reconciliation — PASS**

- Extract share total checks 132 PASS · 0 FAIL · 0 UNVERIFIED
- Live checks 3792 PASS · 0 FAIL · 0 UNVERIFIED

**Power BI dashboard verification — INCOMPLETE**

- Dashboard comparisons 170 PASS · 0 FAIL · 5110 UNVERIFIED
- Target coverage 85 of 2,640 eligible check IDs. Each supplied ID is compared with the extract and MySQL.

## Representative Power BI screenshot verification

| Filter | Observed targets | Comparisons | Status |
| --- | ---: | --- | --- |
| FULL | 21 | 42 PASS · 0 FAIL · 0 UNVERIFIED | PASS |
| FY2025-26 | 21 | 42 PASS · 0 FAIL · 0 UNVERIFIED | PASS |
| 2026-03 | 21 | 42 PASS · 0 FAIL · 0 UNVERIFIED | PASS |
| 2021-04 | 22 | 44 PASS · 0 FAIL · 0 UNVERIFIED | PASS |

The representative summary covers supplied fields. The exhaustive coverage above includes unobserved fields.

## Manual Power BI capture

| Power BI filter | Report check ID prefix |
| --- | --- |
| All financial years and months | FULL |
| FY 2025–26, all months | FY2025-26 |
| March 2026 only | 2026-03 |
| April 2021 only | 2021-04 |

For each filter, record the volume and value leaders, fastest-growing channel and highest average payment channel. For UPI, IMPS, NETC and TOTAL, capture transaction volume in crore, transaction value in lakh crore, weighted payment in INR, volume and value shares in percent, volume and value YoY in percent, and both ranks where displayed. Use the matching check IDs in the period tables above. Those tables show extract and MySQL reference values.
Capture the Power BI value as displayed, keeping percent values in percentage points (for example, 28.26% is JSON 28.26). Use null only for a displayed blank; omit an unobserved field. April 2021 has no prior-year data and should show blank YoY. FULL volume YoY uses the latest complete financial year and its preceding financial year.
