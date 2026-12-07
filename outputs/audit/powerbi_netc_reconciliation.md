# NETC Power BI reconciliation

Run time (IST) 2026-11-30T16:53:01+05:30.
Live source `india_digital_payments_db.vw_dpa_npci_monthly_fact_v1` filtered to NETC, April 2021 through March 2026.
Reference source `outputs/clean/npci_netc_monthly.csv`. The NETC source volume field includes toll and parking.
Comparisons use half-up display rounding to two decimals for displayed KPIs and exact integer comparisons for counts. Monthly toll volume and annual pass volume use six decimal places in millions.
Differences are actual minus expected. YoY differences are percentage points.
Period calculations sum volume and value, recompute the weighted toll payment, and compare transaction volume with the same months a year earlier. YoY stays blank when the full prior period is unavailable. Issuance uses the last reported observation in the filter window. Annual pass blanks remain blank.

## FASTag metadata discrepancy

The extract labels issuance `BTD`. The unified SQL definition carries `FY_TO_DATE`, but each observed April issuance count is higher than the preceding March count. For example, March 2025 reports 107,227,494 tags and April 2025 reports 108,544,984 tags. The reconciliation treats issuance as cumulative, as reported, and never sums it.

Live issuance basis counts `FY_TO_DATE` (60).

## Dashboard KPIs and coverage

| Metric | Expected | MySQL actual | Difference | Live status | NPCI extract | Extract difference | Extract status |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- |
| Toll transactions (crore) | 1,833.68 | 1,833.68 | 0.00 | PASS | 1,833.68 | 0.00 | PASS |
| Toll value (lakh crore) | 3.13 | 3.13 | 0.00 | PASS | 3.13 | 0.00 | PASS |
| FY 2025–26 vs FY 2024–25 transaction YoY (%) | 5.70 | 5.70 | 0.00 | PASS | 5.70 | 0.00 | PASS |
| Weighted average toll payment (INR) | 170.62 | 170.62 | 0.00 | PASS | 170.62 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 122,452,408 | 122,452,408 | 0 | PASS | 122,452,408 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 12.25 | 12.25 | 0.00 | PASS | 12.25 | 0.00 | PASS |
| Monthly observations | 60 | 60 | 0 | PASS | 60 | 0 | PASS |
| Annual pass reported months | 8 | 8 | 0 | PASS | 8 | 0 | PASS |
| Annual pass missing months | 52 | 52 | 0 | PASS | 52 | 0 | PASS |
| Months with FASTag issuance | 60 | 60 | 0 | PASS | 60 | 0 | PASS |
| March 2026 issuance present (1 = yes) | 1 | 1 | 0 | PASS | 1 | 0 | PASS |

## Monthly trends and annual pass

| Month | Metric | Expected | MySQL actual | Difference | Live status |
| --- | --- | ---: | ---: | ---: | --- |
| 2021-04 | Toll transactions (million) | 164.320000 | 164.320000 | 0.000000 | PASS |
| 2021-04 | Average toll payment (INR) | 168.99 | 168.99 | 0.00 | PASS |
| 2021-04 | Cumulative FASTag issuance (tags) | 32,716,094 | 32,716,094 | 0 | PASS |
| 2021-04 | Annual pass volume (million) | — | — | — | PASS |
| 2021-05 | Toll transactions (million) | 116.480000 | 116.480000 | 0.000000 | PASS |
| 2021-05 | Average toll payment (INR) | 182.45 | 182.45 | 0.00 | PASS |
| 2021-05 | Cumulative FASTag issuance (tags) | 33,448,613 | 33,448,613 | 0 | PASS |
| 2021-05 | Annual pass volume (million) | — | — | — | PASS |
| 2021-06 | Toll transactions (million) | 157.860000 | 157.860000 | 0.000000 | PASS |
| 2021-06 | Average toll payment (INR) | 163.20 | 163.20 | 0.00 | PASS |
| 2021-06 | Cumulative FASTag issuance (tags) | 34,734,802 | 34,734,802 | 0 | PASS |
| 2021-06 | Annual pass volume (million) | — | — | — | PASS |
| 2021-07 | Toll transactions (million) | 192.330000 | 192.330000 | 0.000000 | PASS |
| 2021-07 | Average toll payment (INR) | 154.75 | 154.75 | 0.00 | PASS |
| 2021-07 | Cumulative FASTag issuance (tags) | 36,337,603 | 36,337,603 | 0 | PASS |
| 2021-07 | Annual pass volume (million) | — | — | — | PASS |
| 2021-08 | Toll transactions (million) | 201.200000 | 201.200000 | 0.000000 | PASS |
| 2021-08 | Average toll payment (INR) | 152.91 | 152.91 | 0.00 | PASS |
| 2021-08 | Cumulative FASTag issuance (tags) | 37,969,696 | 37,969,696 | 0 | PASS |
| 2021-08 | Annual pass volume (million) | — | — | — | PASS |
| 2021-09 | Toll transactions (million) | 193.610000 | 193.610000 | 0.000000 | PASS |
| 2021-09 | Average toll payment (INR) | 155.43 | 155.43 | 0.00 | PASS |
| 2021-09 | Cumulative FASTag issuance (tags) | 39,410,089 | 39,410,089 | 0 | PASS |
| 2021-09 | Annual pass volume (million) | — | — | — | PASS |
| 2021-10 | Toll transactions (million) | 214.230000 | 214.230000 | 0.000000 | PASS |
| 2021-10 | Average toll payment (INR) | 156.69 | 156.69 | 0.00 | PASS |
| 2021-10 | Cumulative FASTag issuance (tags) | 40,905,674 | 40,905,674 | 0 | PASS |
| 2021-10 | Annual pass volume (million) | — | — | — | PASS |
| 2021-11 | Toll transactions (million) | 214.130000 | 214.130000 | 0.000000 | PASS |
| 2021-11 | Average toll payment (INR) | 148.38 | 148.38 | 0.00 | PASS |
| 2021-11 | Cumulative FASTag issuance (tags) | 42,441,673 | 42,441,673 | 0 | PASS |
| 2021-11 | Annual pass volume (million) | — | — | — | PASS |
| 2021-12 | Toll transactions (million) | 242.070000 | 242.070000 | 0.000000 | PASS |
| 2021-12 | Average toll payment (INR) | 152.00 | 152.00 | 0.00 | PASS |
| 2021-12 | Cumulative FASTag issuance (tags) | 44,223,583 | 44,223,583 | 0 | PASS |
| 2021-12 | Annual pass volume (million) | — | — | — | PASS |
| 2022-01 | Toll transactions (million) | 231.010000 | 231.010000 | 0.000000 | PASS |
| 2022-01 | Average toll payment (INR) | 156.00 | 156.00 | 0.00 | PASS |
| 2022-01 | Cumulative FASTag issuance (tags) | 45,968,411 | 45,968,411 | 0 | PASS |
| 2022-01 | Annual pass volume (million) | — | — | — | PASS |
| 2022-02 | Toll transactions (million) | 243.640000 | 243.640000 | 0.000000 | PASS |
| 2022-02 | Average toll payment (INR) | 149.04 | 149.04 | 0.00 | PASS |
| 2022-02 | Cumulative FASTag issuance (tags) | 47,774,655 | 47,774,655 | 0 | PASS |
| 2022-02 | Annual pass volume (million) | — | — | — | PASS |
| 2022-03 | Toll transactions (million) | 270.410000 | 270.410000 | 0.000000 | PASS |
| 2022-03 | Average toll payment (INR) | 151.45 | 151.45 | 0.00 | PASS |
| 2022-03 | Cumulative FASTag issuance (tags) | 49,585,840 | 49,585,840 | 0 | PASS |
| 2022-03 | Annual pass volume (million) | — | — | — | PASS |
| 2022-04 | Toll transactions (million) | 265.390000 | 265.390000 | 0.000000 | PASS |
| 2022-04 | Average toll payment (INR) | 158.95 | 158.95 | 0.00 | PASS |
| 2022-04 | Cumulative FASTag issuance (tags) | 51,189,695 | 51,189,695 | 0 | PASS |
| 2022-04 | Annual pass volume (million) | — | — | — | PASS |
| 2022-05 | Toll transactions (million) | 285.370000 | 285.370000 | 0.000000 | PASS |
| 2022-05 | Average toll payment (INR) | 153.11 | 153.11 | 0.00 | PASS |
| 2022-05 | Cumulative FASTag issuance (tags) | 52,856,885 | 52,856,885 | 0 | PASS |
| 2022-05 | Annual pass volume (million) | — | — | — | PASS |
| 2022-06 | Toll transactions (million) | 277.940000 | 277.940000 | 0.000000 | PASS |
| 2022-06 | Average toll payment (INR) | 154.81 | 154.81 | 0.00 | PASS |
| 2022-06 | Cumulative FASTag issuance (tags) | 54,454,707 | 54,454,707 | 0 | PASS |
| 2022-06 | Annual pass volume (million) | — | — | — | PASS |
| 2022-07 | Toll transactions (million) | 265.150000 | 265.150000 | 0.000000 | PASS |
| 2022-07 | Average toll payment (INR) | 156.98 | 156.98 | 0.00 | PASS |
| 2022-07 | Cumulative FASTag issuance (tags) | 55,941,348 | 55,941,348 | 0 | PASS |
| 2022-07 | Annual pass volume (million) | — | — | — | PASS |
| 2022-08 | Toll transactions (million) | 271.970000 | 271.970000 | 0.000000 | PASS |
| 2022-08 | Average toll payment (INR) | 156.09 | 156.09 | 0.00 | PASS |
| 2022-08 | Cumulative FASTag issuance (tags) | 57,421,576 | 57,421,576 | 0 | PASS |
| 2022-08 | Annual pass volume (million) | — | — | — | PASS |
| 2022-09 | Toll transactions (million) | 259.150000 | 259.150000 | 0.000000 | PASS |
| 2022-09 | Average toll payment (INR) | 163.79 | 163.79 | 0.00 | PASS |
| 2022-09 | Cumulative FASTag issuance (tags) | 58,784,387 | 58,784,387 | 0 | PASS |
| 2022-09 | Annual pass volume (million) | — | — | — | PASS |
| 2022-10 | Toll transactions (million) | 282.990000 | 282.990000 | 0.000000 | PASS |
| 2022-10 | Average toll payment (INR) | 157.32 | 157.32 | 0.00 | PASS |
| 2022-10 | Cumulative FASTag issuance (tags) | 60,322,454 | 60,322,454 | 0 | PASS |
| 2022-10 | Annual pass volume (million) | — | — | — | PASS |
| 2022-11 | Toll transactions (million) | 285.640000 | 285.640000 | 0.000000 | PASS |
| 2022-11 | Average toll payment (INR) | 162.64 | 162.64 | 0.00 | PASS |
| 2022-11 | Cumulative FASTag issuance (tags) | 61,773,702 | 61,773,702 | 0 | PASS |
| 2022-11 | Annual pass volume (million) | — | — | — | PASS |
| 2022-12 | Toll transactions (million) | 308.000000 | 308.000000 | 0.000000 | PASS |
| 2022-12 | Average toll payment (INR) | 160.38 | 160.38 | 0.00 | PASS |
| 2022-12 | Cumulative FASTag issuance (tags) | 63,305,104 | 63,305,104 | 0 | PASS |
| 2022-12 | Annual pass volume (million) | — | — | — | PASS |
| 2023-01 | Toll transactions (million) | 300.840000 | 300.840000 | 0.000000 | PASS |
| 2023-01 | Average toll payment (INR) | 160.00 | 160.00 | 0.00 | PASS |
| 2023-01 | Cumulative FASTag issuance (tags) | 64,784,398 | 64,784,398 | 0 | PASS |
| 2023-01 | Annual pass volume (million) | — | — | — | PASS |
| 2023-02 | Toll transactions (million) | 288.390000 | 288.390000 | 0.000000 | PASS |
| 2023-02 | Average toll payment (INR) | 162.39 | 162.39 | 0.00 | PASS |
| 2023-02 | Cumulative FASTag issuance (tags) | 66,180,419 | 66,180,419 | 0 | PASS |
| 2023-02 | Annual pass volume (million) | — | — | — | PASS |
| 2023-03 | Toll transactions (million) | 306.290000 | 306.290000 | 0.000000 | PASS |
| 2023-03 | Average toll payment (INR) | 165.44 | 165.44 | 0.00 | PASS |
| 2023-03 | Cumulative FASTag issuance (tags) | 67,679,632 | 67,679,632 | 0 | PASS |
| 2023-03 | Annual pass volume (million) | — | — | — | PASS |
| 2023-04 | Toll transactions (million) | 305.010000 | 305.010000 | 0.000000 | PASS |
| 2023-04 | Average toll payment (INR) | 168.82 | 168.82 | 0.00 | PASS |
| 2023-04 | Cumulative FASTag issuance (tags) | 69,111,820 | 69,111,820 | 0 | PASS |
| 2023-04 | Annual pass volume (million) | — | — | — | PASS |
| 2023-05 | Toll transactions (million) | 335.250000 | 335.250000 | 0.000000 | PASS |
| 2023-05 | Average toll payment (INR) | 162.16 | 162.16 | 0.00 | PASS |
| 2023-05 | Cumulative FASTag issuance (tags) | 70,651,760 | 70,651,760 | 0 | PASS |
| 2023-05 | Annual pass volume (million) | — | — | — | PASS |
| 2023-06 | Toll transactions (million) | 316.120000 | 316.120000 | 0.000000 | PASS |
| 2023-06 | Average toll payment (INR) | 164.36 | 164.36 | 0.00 | PASS |
| 2023-06 | Cumulative FASTag issuance (tags) | 72,611,927 | 72,611,927 | 0 | PASS |
| 2023-06 | Annual pass volume (million) | — | — | — | PASS |
| 2023-07 | Toll transactions (million) | 295.030000 | 295.030000 | 0.000000 | PASS |
| 2023-07 | Average toll payment (INR) | 168.82 | 168.82 | 0.00 | PASS |
| 2023-07 | Cumulative FASTag issuance (tags) | 73,995,321 | 73,995,321 | 0 | PASS |
| 2023-07 | Annual pass volume (million) | — | — | — | PASS |
| 2023-08 | Toll transactions (million) | 308.040000 | 308.040000 | 0.000000 | PASS |
| 2023-08 | Average toll payment (INR) | 168.02 | 168.02 | 0.00 | PASS |
| 2023-08 | Cumulative FASTag issuance (tags) | 75,448,494 | 75,448,494 | 0 | PASS |
| 2023-08 | Annual pass volume (million) | — | — | — | PASS |
| 2023-09 | Toll transactions (million) | 298.950000 | 298.950000 | 0.000000 | PASS |
| 2023-09 | Average toll payment (INR) | 170.22 | 170.22 | 0.00 | PASS |
| 2023-09 | Cumulative FASTag issuance (tags) | 76,831,483 | 76,831,483 | 0 | PASS |
| 2023-09 | Annual pass volume (million) | — | — | — | PASS |
| 2023-10 | Toll transactions (million) | 319.690000 | 319.690000 | 0.000000 | PASS |
| 2023-10 | Average toll payment (INR) | 173.27 | 173.27 | 0.00 | PASS |
| 2023-10 | Cumulative FASTag issuance (tags) | 78,226,391 | 78,226,391 | 0 | PASS |
| 2023-10 | Annual pass volume (million) | — | — | — | PASS |
| 2023-11 | Toll transactions (million) | 320.800000 | 320.800000 | 0.000000 | PASS |
| 2023-11 | Average toll payment (INR) | 165.30 | 165.30 | 0.00 | PASS |
| 2023-11 | Cumulative FASTag issuance (tags) | 79,731,778 | 79,731,778 | 0 | PASS |
| 2023-11 | Annual pass volume (million) | — | — | — | PASS |
| 2023-12 | Toll transactions (million) | 347.960000 | 347.960000 | 0.000000 | PASS |
| 2023-12 | Average toll payment (INR) | 168.43 | 168.43 | 0.00 | PASS |
| 2023-12 | Cumulative FASTag issuance (tags) | 81,241,577 | 81,241,577 | 0 | PASS |
| 2023-12 | Annual pass volume (million) | — | — | — | PASS |
| 2024-01 | Toll transactions (million) | 331.380000 | 331.380000 | 0.000000 | PASS |
| 2024-01 | Average toll payment (INR) | 167.78 | 167.78 | 0.00 | PASS |
| 2024-01 | Cumulative FASTag issuance (tags) | 82,708,086 | 82,708,086 | 0 | PASS |
| 2024-01 | Annual pass volume (million) | — | — | — | PASS |
| 2024-02 | Toll transactions (million) | 323.430000 | 323.430000 | 0.000000 | PASS |
| 2024-02 | Average toll payment (INR) | 172.57 | 172.57 | 0.00 | PASS |
| 2024-02 | Cumulative FASTag issuance (tags) | 84,652,413 | 84,652,413 | 0 | PASS |
| 2024-02 | Annual pass volume (million) | — | — | — | PASS |
| 2024-03 | Toll transactions (million) | 338.730000 | 338.730000 | 0.000000 | PASS |
| 2024-03 | Average toll payment (INR) | 175.33 | 175.33 | 0.00 | PASS |
| 2024-03 | Cumulative FASTag issuance (tags) | 88,185,021 | 88,185,021 | 0 | PASS |
| 2024-03 | Annual pass volume (million) | — | — | — | PASS |
| 2024-04 | Toll transactions (million) | 328.100000 | 328.100000 | 0.000000 | PASS |
| 2024-04 | Average toll payment (INR) | 170.45 | 170.45 | 0.00 | PASS |
| 2024-04 | Cumulative FASTag issuance (tags) | 90,953,324 | 90,953,324 | 0 | PASS |
| 2024-04 | Annual pass volume (million) | — | — | — | PASS |
| 2024-05 | Toll transactions (million) | 347.360000 | 347.360000 | 0.000000 | PASS |
| 2024-05 | Average toll payment (INR) | 170.07 | 170.07 | 0.00 | PASS |
| 2024-05 | Cumulative FASTag issuance (tags) | 92,916,217 | 92,916,217 | 0 | PASS |
| 2024-05 | Annual pass volume (million) | — | — | — | PASS |
| 2024-06 | Toll transactions (million) | 334.410000 | 334.410000 | 0.000000 | PASS |
| 2024-06 | Average toll payment (INR) | 172.84 | 172.84 | 0.00 | PASS |
| 2024-06 | Cumulative FASTag issuance (tags) | 94,563,944 | 94,563,944 | 0 | PASS |
| 2024-06 | Annual pass volume (million) | — | — | — | PASS |
| 2024-07 | Toll transactions (million) | 322.740000 | 322.740000 | 0.000000 | PASS |
| 2024-07 | Average toll payment (INR) | 172.83 | 172.83 | 0.00 | PASS |
| 2024-07 | Cumulative FASTag issuance (tags) | 96,054,634 | 96,054,634 | 0 | PASS |
| 2024-07 | Annual pass volume (million) | — | — | — | PASS |
| 2024-08 | Toll transactions (million) | 328.990000 | 328.990000 | 0.000000 | PASS |
| 2024-08 | Average toll payment (INR) | 170.54 | 170.54 | 0.00 | PASS |
| 2024-08 | Cumulative FASTag issuance (tags) | 97,474,064 | 97,474,064 | 0 | PASS |
| 2024-08 | Annual pass volume (million) | — | — | — | PASS |
| 2024-09 | Toll transactions (million) | 318.400000 | 318.400000 | 0.000000 | PASS |
| 2024-09 | Average toll payment (INR) | 176.52 | 176.52 | 0.00 | PASS |
| 2024-09 | Cumulative FASTag issuance (tags) | 98,792,864 | 98,792,864 | 0 | PASS |
| 2024-09 | Annual pass volume (million) | — | — | — | PASS |
| 2024-10 | Toll transactions (million) | 344.960000 | 344.960000 | 0.000000 | PASS |
| 2024-10 | Average toll payment (INR) | 177.26 | 177.26 | 0.00 | PASS |
| 2024-10 | Cumulative FASTag issuance (tags) | 100,319,978 | 100,319,978 | 0 | PASS |
| 2024-10 | Annual pass volume (million) | — | — | — | PASS |
| 2024-11 | Toll transactions (million) | 358.840000 | 358.840000 | 0.000000 | PASS |
| 2024-11 | Average toll payment (INR) | 169.17 | 169.17 | 0.00 | PASS |
| 2024-11 | Cumulative FASTag issuance (tags) | 101,752,520 | 101,752,520 | 0 | PASS |
| 2024-11 | Annual pass volume (million) | — | — | — | PASS |
| 2024-12 | Toll transactions (million) | 381.980000 | 381.980000 | 0.000000 | PASS |
| 2024-12 | Average toll payment (INR) | 173.89 | 173.89 | 0.00 | PASS |
| 2024-12 | Cumulative FASTag issuance (tags) | 103,174,571 | 103,174,571 | 0 | PASS |
| 2024-12 | Annual pass volume (million) | — | — | — | PASS |
| 2025-01 | Toll transactions (million) | 380.320000 | 380.320000 | 0.000000 | PASS |
| 2025-01 | Average toll payment (INR) | 173.90 | 173.90 | 0.00 | PASS |
| 2025-01 | Cumulative FASTag issuance (tags) | 103,174,571 | 103,174,571 | 0 | PASS |
| 2025-01 | Annual pass volume (million) | — | — | — | PASS |
| 2025-02 | Toll transactions (million) | 383.900000 | 383.900000 | 0.000000 | PASS |
| 2025-02 | Average toll payment (INR) | 171.95 | 171.95 | 0.00 | PASS |
| 2025-02 | Cumulative FASTag issuance (tags) | 105,972,646 | 105,972,646 | 0 | PASS |
| 2025-02 | Annual pass volume (million) | — | — | — | PASS |
| 2025-03 | Toll transactions (million) | 379.100000 | 379.100000 | 0.000000 | PASS |
| 2025-03 | Average toll payment (INR) | 179.36 | 179.36 | 0.00 | PASS |
| 2025-03 | Cumulative FASTag issuance (tags) | 107,227,494 | 107,227,494 | 0 | PASS |
| 2025-03 | Annual pass volume (million) | — | — | — | PASS |
| 2025-04 | Toll transactions (million) | 382.580000 | 382.580000 | 0.000000 | PASS |
| 2025-04 | Average toll payment (INR) | 177.78 | 177.78 | 0.00 | PASS |
| 2025-04 | Cumulative FASTag issuance (tags) | 108,544,984 | 108,544,984 | 0 | PASS |
| 2025-04 | Annual pass volume (million) | — | — | — | PASS |
| 2025-05 | Toll transactions (million) | 404.430000 | 404.430000 | 0.000000 | PASS |
| 2025-05 | Average toll payment (INR) | 175.24 | 175.24 | 0.00 | PASS |
| 2025-05 | Cumulative FASTag issuance (tags) | 109,852,901 | 109,852,901 | 0 | PASS |
| 2025-05 | Annual pass volume (million) | — | — | — | PASS |
| 2025-06 | Toll transactions (million) | 386.280000 | 386.280000 | 0.000000 | PASS |
| 2025-06 | Average toll payment (INR) | 175.87 | 175.87 | 0.00 | PASS |
| 2025-06 | Cumulative FASTag issuance (tags) | 111,121,787 | 111,121,787 | 0 | PASS |
| 2025-06 | Annual pass volume (million) | — | — | — | PASS |
| 2025-07 | Toll transactions (million) | 370.600000 | 370.600000 | 0.000000 | PASS |
| 2025-07 | Average toll payment (INR) | 179.95 | 179.95 | 0.00 | PASS |
| 2025-07 | Cumulative FASTag issuance (tags) | 112,351,689 | 112,351,689 | 0 | PASS |
| 2025-07 | Annual pass volume (million) | — | — | — | PASS |
| 2025-08 | Toll transactions (million) | 370.670000 | 370.670000 | 0.000000 | PASS |
| 2025-08 | Average toll payment (INR) | 179.70 | 179.70 | 0.00 | PASS |
| 2025-08 | Cumulative FASTag issuance (tags) | 113,606,570 | 113,606,570 | 0 | PASS |
| 2025-08 | Annual pass volume (million) | 10.040000 | 10.040000 | 0.000000 | PASS |
| 2025-09 | Toll transactions (million) | 332.750000 | 332.750000 | 0.000000 | PASS |
| 2025-09 | Average toll payment (INR) | 192.98 | 192.98 | 0.00 | PASS |
| 2025-09 | Cumulative FASTag issuance (tags) | 114,699,272 | 114,699,272 | 0 | PASS |
| 2025-09 | Annual pass volume (million) | 28.800000 | 28.800000 | 0.000000 | PASS |
| 2025-10 | Toll transactions (million) | 360.940000 | 360.940000 | 0.000000 | PASS |
| 2025-10 | Average toll payment (INR) | 185.23 | 185.23 | 0.00 | PASS |
| 2025-10 | Cumulative FASTag issuance (tags) | 116,105,838 | 116,105,838 | 0 | PASS |
| 2025-10 | Annual pass volume (million) | 43.330000 | 43.330000 | 0.000000 | PASS |
| 2025-11 | Toll transactions (million) | 369.400000 | 369.400000 | 0.000000 | PASS |
| 2025-11 | Average toll payment (INR) | 190.75 | 190.75 | 0.00 | PASS |
| 2025-11 | Cumulative FASTag issuance (tags) | 117,400,975 | 117,400,975 | 0 | PASS |
| 2025-11 | Annual pass volume (million) | 50.770000 | 50.770000 | 0.000000 | PASS |
| 2025-12 | Toll transactions (million) | 383.680000 | 383.680000 | 0.000000 | PASS |
| 2025-12 | Average toll payment (INR) | 192.48 | 192.48 | 0.00 | PASS |
| 2025-12 | Cumulative FASTag issuance (tags) | 118,668,479 | 118,668,479 | 0 | PASS |
| 2025-12 | Annual pass volume (million) | 58.470000 | 58.470000 | 0.000000 | PASS |
| 2026-01 | Toll transactions (million) | 373.410000 | 373.410000 | 0.000000 | PASS |
| 2026-01 | Average toll payment (INR) | 193.68 | 193.68 | 0.00 | PASS |
| 2026-01 | Cumulative FASTag issuance (tags) | 119,993,809 | 119,993,809 | 0 | PASS |
| 2026-01 | Annual pass volume (million) | 65.780000 | 65.780000 | 0.000000 | PASS |
| 2026-02 | Toll transactions (million) | 350.430000 | 350.430000 | 0.000000 | PASS |
| 2026-02 | Average toll payment (INR) | 197.60 | 197.60 | 0.00 | PASS |
| 2026-02 | Cumulative FASTag issuance (tags) | 121,203,946 | 121,203,946 | 0 | PASS |
| 2026-02 | Annual pass volume (million) | 63.110000 | 63.110000 | 0.000000 | PASS |
| 2026-03 | Toll transactions (million) | 363.760000 | 363.760000 | 0.000000 | PASS |
| 2026-03 | Average toll payment (INR) | 197.75 | 197.75 | 0.00 | PASS |
| 2026-03 | Cumulative FASTag issuance (tags) | 122,452,408 | 122,452,408 | 0 | PASS |
| 2026-03 | Annual pass volume (million) | 68.600000 | 68.600000 | 0.000000 | PASS |

## Filter 2021-04 through 2022-03

| Metric | Expected | MySQL actual | Difference | Live status |
| --- | ---: | ---: | ---: | --- |
| Toll transactions (crore) | 244.13 | 244.13 | 0.00 | PASS |
| Toll value (lakh crore) | 0.38 | 0.38 | 0.00 | PASS |
| Transaction YoY growth (%) | — | — | — | PASS |
| Weighted average toll payment (INR) | 156.00 | 156.00 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 49,585,840 | 49,585,840 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 4.96 | 4.96 | 0.00 | PASS |

## Filter 2022-04 through 2023-03

| Metric | Expected | MySQL actual | Difference | Live status |
| --- | ---: | ---: | ---: | --- |
| Toll transactions (crore) | 339.71 | 339.71 | 0.00 | PASS |
| Toll value (lakh crore) | 0.54 | 0.54 | 0.00 | PASS |
| Transaction YoY growth (%) | 39.15 | 39.15 | 0.00 | PASS |
| Weighted average toll payment (INR) | 159.38 | 159.38 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 67,679,632 | 67,679,632 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 6.77 | 6.77 | 0.00 | PASS |

## Filter 2023-04 through 2024-03

| Metric | Expected | MySQL actual | Difference | Live status |
| --- | ---: | ---: | ---: | --- |
| Toll transactions (crore) | 384.04 | 384.04 | 0.00 | PASS |
| Toll value (lakh crore) | 0.65 | 0.65 | 0.00 | PASS |
| Transaction YoY growth (%) | 13.05 | 13.05 | 0.00 | PASS |
| Weighted average toll payment (INR) | 168.76 | 168.76 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 88,185,021 | 88,185,021 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 8.82 | 8.82 | 0.00 | PASS |

## Filter 2024-04 through 2025-03

| Metric | Expected | MySQL actual | Difference | Live status |
| --- | ---: | ---: | ---: | --- |
| Toll transactions (crore) | 420.91 | 420.91 | 0.00 | PASS |
| Toll value (lakh crore) | 0.73 | 0.73 | 0.00 | PASS |
| Transaction YoY growth (%) | 9.60 | 9.60 | 0.00 | PASS |
| Weighted average toll payment (INR) | 173.27 | 173.27 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 107,227,494 | 107,227,494 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 10.72 | 10.72 | 0.00 | PASS |

## Filter 2025-04 through 2026-03

| Metric | Expected | MySQL actual | Difference | Live status |
| --- | ---: | ---: | ---: | --- |
| Toll transactions (crore) | 444.89 | 444.89 | 0.00 | PASS |
| Toll value (lakh crore) | 0.83 | 0.83 | 0.00 | PASS |
| Transaction YoY growth (%) | 5.70 | 5.70 | 0.00 | PASS |
| Weighted average toll payment (INR) | 186.34 | 186.34 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 122,452,408 | 122,452,408 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 12.25 | 12.25 | 0.00 | PASS |

## Filter 2021-04 through 2021-04

| Metric | Expected | MySQL actual | Difference | Live status |
| --- | ---: | ---: | ---: | --- |
| Toll transactions (crore) | 16.43 | 16.43 | 0.00 | PASS |
| Toll value (lakh crore) | 0.03 | 0.03 | 0.00 | PASS |
| Transaction YoY growth (%) | — | — | — | PASS |
| Weighted average toll payment (INR) | 168.99 | 168.99 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 32,716,094 | 32,716,094 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 3.27 | 3.27 | 0.00 | PASS |

## Filter 2025-08 through 2025-08

| Metric | Expected | MySQL actual | Difference | Live status |
| --- | ---: | ---: | ---: | --- |
| Toll transactions (crore) | 37.07 | 37.07 | 0.00 | PASS |
| Toll value (lakh crore) | 0.07 | 0.07 | 0.00 | PASS |
| Transaction YoY growth (%) | 12.67 | 12.67 | 0.00 | PASS |
| Weighted average toll payment (INR) | 179.70 | 179.70 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 113,606,570 | 113,606,570 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 11.36 | 11.36 | 0.00 | PASS |

## Filter 2026-03 through 2026-03

| Metric | Expected | MySQL actual | Difference | Live status |
| --- | ---: | ---: | ---: | --- |
| Toll transactions (crore) | 36.38 | 36.38 | 0.00 | PASS |
| Toll value (lakh crore) | 0.07 | 0.07 | 0.00 | PASS |
| Transaction YoY growth (%) | -4.05 | -4.05 | 0.00 | PASS |
| Weighted average toll payment (INR) | 197.75 | 197.75 | 0.00 | PASS |
| Latest cumulative FASTag issuance (tags) | 122,452,408 | 122,452,408 | 0 | PASS |
| Latest cumulative FASTag issuance (crore tags) | 12.25 | 12.25 | 0.00 | PASS |

**Extract checks**  11 PASS · 0 FAIL · 0 UNVERIFIED

**Live checks**  299 PASS · 0 FAIL · 0 UNVERIFIED
