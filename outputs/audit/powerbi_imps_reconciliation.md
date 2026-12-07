# Beyond UPI - IMPS reconciliation

Run time (IST) 2026-11-30T12:34:03+05:30.
MySQL source `india_digital_payments_db.vw_dpa_npci_monthly_fact_v1`, filtered to IMPS for April 2021 through March 2026.
Monthly volume and bank targets come from the packaged NPCI IMPS clean extract. Monthly ticket targets divide extract value by volume and are compared with the view's monthly ticket column.
For each selected range, volume and value are summed, the weighted ticket uses total value and volume, and the bank count comes from the last selected month.
Selected-period YoY uses the same months a year earlier. An em dash for YoY represents a blank when the full prior period falls outside the snapshot.
Differences are MySQL actual minus expected at the displayed precision. YoY differences are percentage points.

## Dashboard targets

| Metric | Expected | MySQL actual | Difference | Status | NPCI extract | Extract difference | Extract status |
| --- | ---: | ---: | ---: | --- | ---: | ---: | --- |
| Total transactions (crore) | 2,688.52 | 2,688.52 | 0.00 | PASS | 2,688.52 | 0.00 | PASS |
| Total transaction value (lakh crore) | 310.58 | 310.58 | 0.00 | PASS | 310.58 | 0.00 | PASS |
| FY 2025–26 vs FY 2024–25 transaction YoY (%) | -12.12 | -12.12 | 0.00 | PASS | -12.12 | 0.00 | PASS |
| Weighted average transfer value (INR) | 11,551.98 | 11,551.98 | 0.00 | PASS | 11,551.98 | 0.00 | PASS |
| Latest live banks (March 2026) | 971 | 971 | 0 | PASS | 971 | 0 | PASS |

## Monthly trends

| Month | Metric | Expected | MySQL actual | Difference | Status |
| --- | --- | ---: | ---: | ---: | --- |
| 2021-04 | Transactions (crore) | 32.30 | 32.30 | 0.00 | PASS |
| 2021-04 | Participating banks | 639 | 639 | 0 | PASS |
| 2021-04 | Average transfer value (INR) | 9,274.43 | 9,274.43 | 0.00 | PASS |
| 2021-05 | Transactions (crore) | 27.98 | 27.98 | 0.00 | PASS |
| 2021-05 | Participating banks | 642 | 642 | 0 | PASS |
| 2021-05 | Average transfer value (INR) | 9,515.08 | 9,515.08 | 0.00 | PASS |
| 2021-06 | Transactions (crore) | 30.38 | 30.38 | 0.00 | PASS |
| 2021-06 | Participating banks | 647 | 647 | 0 | PASS |
| 2021-06 | Average transfer value (INR) | 9,350.58 | 9,350.58 | 0.00 | PASS |
| 2021-07 | Transactions (crore) | 34.98 | 34.98 | 0.00 | PASS |
| 2021-07 | Participating banks | 639 | 639 | 0 | PASS |
| 2021-07 | Average transfer value (INR) | 8,836.18 | 8,836.18 | 0.00 | PASS |
| 2021-08 | Transactions (crore) | 37.97 | 37.97 | 0.00 | PASS |
| 2021-08 | Participating banks | 641 | 641 | 0 | PASS |
| 2021-08 | Average transfer value (INR) | 8,432.83 | 8,432.83 | 0.00 | PASS |
| 2021-09 | Transactions (crore) | 38.49 | 38.49 | 0.00 | PASS |
| 2021-09 | Participating banks | 644 | 644 | 0 | PASS |
| 2021-09 | Average transfer value (INR) | 8,420.66 | 8,420.66 | 0.00 | PASS |
| 2021-10 | Transactions (crore) | 43.07 | 43.07 | 0.00 | PASS |
| 2021-10 | Participating banks | 649 | 649 | 0 | PASS |
| 2021-10 | Average transfer value (INR) | 8,607.81 | 8,607.81 | 0.00 | PASS |
| 2021-11 | Transactions (crore) | 41.21 | 41.21 | 0.00 | PASS |
| 2021-11 | Participating banks | 637 | 637 | 0 | PASS |
| 2021-11 | Average transfer value (INR) | 8,850.38 | 8,850.38 | 0.00 | PASS |
| 2021-12 | Transactions (crore) | 44.30 | 44.30 | 0.00 | PASS |
| 2021-12 | Participating banks | 643 | 643 | 0 | PASS |
| 2021-12 | Average transfer value (INR) | 8,948.74 | 8,948.74 | 0.00 | PASS |
| 2022-01 | Transactions (crore) | 44.02 | 44.02 | 0.00 | PASS |
| 2022-01 | Participating banks | 645 | 645 | 0 | PASS |
| 2022-01 | Average transfer value (INR) | 8,792.21 | 8,792.21 | 0.00 | PASS |
| 2022-02 | Transactions (crore) | 42.09 | 42.09 | 0.00 | PASS |
| 2022-02 | Participating banks | 644 | 644 | 0 | PASS |
| 2022-02 | Average transfer value (INR) | 9,132.26 | 9,132.26 | 0.00 | PASS |
| 2022-03 | Transactions (crore) | 49.20 | 49.20 | 0.00 | PASS |
| 2022-03 | Participating banks | 644 | 644 | 0 | PASS |
| 2022-03 | Average transfer value (INR) | 9,395.91 | 9,395.91 | 0.00 | PASS |
| 2022-04 | Transactions (crore) | 47.16 | 47.16 | 0.00 | PASS |
| 2022-04 | Participating banks | 647 | 647 | 0 | PASS |
| 2022-04 | Average transfer value (INR) | 9,428.56 | 9,428.56 | 0.00 | PASS |
| 2022-05 | Transactions (crore) | 48.48 | 48.48 | 0.00 | PASS |
| 2022-05 | Participating banks | 647 | 647 | 0 | PASS |
| 2022-05 | Average transfer value (INR) | 9,330.01 | 9,330.01 | 0.00 | PASS |
| 2022-06 | Transactions (crore) | 45.57 | 45.57 | 0.00 | PASS |
| 2022-06 | Participating banks | 647 | 647 | 0 | PASS |
| 2022-06 | Average transfer value (INR) | 9,738.34 | 9,738.34 | 0.00 | PASS |
| 2022-07 | Transactions (crore) | 46.08 | 46.08 | 0.00 | PASS |
| 2022-07 | Participating banks | 647 | 647 | 0 | PASS |
| 2022-07 | Average transfer value (INR) | 9,646.53 | 9,646.53 | 0.00 | PASS |
| 2022-08 | Transactions (crore) | 46.69 | 46.69 | 0.00 | PASS |
| 2022-08 | Participating banks | 652 | 652 | 0 | PASS |
| 2022-08 | Average transfer value (INR) | 9,551.93 | 9,551.93 | 0.00 | PASS |
| 2022-09 | Transactions (crore) | 46.27 | 46.27 | 0.00 | PASS |
| 2022-09 | Participating banks | 666 | 666 | 0 | PASS |
| 2022-09 | Average transfer value (INR) | 9,835.03 | 9,835.03 | 0.00 | PASS |
| 2022-10 | Transactions (crore) | 48.25 | 48.25 | 0.00 | PASS |
| 2022-10 | Participating banks | 674 | 674 | 0 | PASS |
| 2022-10 | Average transfer value (INR) | 9,660.53 | 9,660.53 | 0.00 | PASS |
| 2022-11 | Transactions (crore) | 46.35 | 46.35 | 0.00 | PASS |
| 2022-11 | Participating banks | 677 | 677 | 0 | PASS |
| 2022-11 | Average transfer value (INR) | 9,810.10 | 9,810.10 | 0.00 | PASS |
| 2022-12 | Transactions (crore) | 48.58 | 48.58 | 0.00 | PASS |
| 2022-12 | Participating banks | 684 | 684 | 0 | PASS |
| 2022-12 | Average transfer value (INR) | 10,014.66 | 10,014.66 | 0.00 | PASS |
| 2023-01 | Transactions (crore) | 47.45 | 47.45 | 0.00 | PASS |
| 2023-01 | Participating banks | 694 | 694 | 0 | PASS |
| 2023-01 | Average transfer value (INR) | 10,064.95 | 10,064.95 | 0.00 | PASS |
| 2023-02 | Transactions (crore) | 44.78 | 44.78 | 0.00 | PASS |
| 2023-02 | Participating banks | 706 | 706 | 0 | PASS |
| 2023-02 | Average transfer value (INR) | 10,465.08 | 10,465.08 | 0.00 | PASS |
| 2023-03 | Transactions (crore) | 49.71 | 49.71 | 0.00 | PASS |
| 2023-03 | Participating banks | 713 | 713 | 0 | PASS |
| 2023-03 | Average transfer value (INR) | 10,989.33 | 10,989.33 | 0.00 | PASS |
| 2023-04 | Transactions (crore) | 49.58 | 49.58 | 0.00 | PASS |
| 2023-04 | Participating banks | 717 | 717 | 0 | PASS |
| 2023-04 | Average transfer value (INR) | 10,509.28 | 10,509.28 | 0.00 | PASS |
| 2023-05 | Transactions (crore) | 50.00 | 50.00 | 0.00 | PASS |
| 2023-05 | Participating banks | 749 | 749 | 0 | PASS |
| 2023-05 | Average transfer value (INR) | 10,516.62 | 10,516.62 | 0.00 | PASS |
| 2023-06 | Transactions (crore) | 46.81 | 46.81 | 0.00 | PASS |
| 2023-06 | Participating banks | 777 | 777 | 0 | PASS |
| 2023-06 | Average transfer value (INR) | 10,691.76 | 10,691.76 | 0.00 | PASS |
| 2023-07 | Transactions (crore) | 48.97 | 48.97 | 0.00 | PASS |
| 2023-07 | Participating banks | 788 | 788 | 0 | PASS |
| 2023-07 | Average transfer value (INR) | 10,461.54 | 10,461.54 | 0.00 | PASS |
| 2023-08 | Transactions (crore) | 48.92 | 48.92 | 0.00 | PASS |
| 2023-08 | Participating banks | 797 | 797 | 0 | PASS |
| 2023-08 | Average transfer value (INR) | 10,513.52 | 10,513.52 | 0.00 | PASS |
| 2023-09 | Transactions (crore) | 47.29 | 47.29 | 0.00 | PASS |
| 2023-09 | Participating banks | 807 | 807 | 0 | PASS |
| 2023-09 | Average transfer value (INR) | 10,731.60 | 10,731.60 | 0.00 | PASS |
| 2023-10 | Transactions (crore) | 49.29 | 49.29 | 0.00 | PASS |
| 2023-10 | Participating banks | 816 | 816 | 0 | PASS |
| 2023-10 | Average transfer value (INR) | 10,920.27 | 10,920.27 | 0.00 | PASS |
| 2023-11 | Transactions (crore) | 47.24 | 47.24 | 0.00 | PASS |
| 2023-11 | Participating banks | 821 | 821 | 0 | PASS |
| 2023-11 | Average transfer value (INR) | 11,325.66 | 11,325.66 | 0.00 | PASS |
| 2023-12 | Transactions (crore) | 49.88 | 49.88 | 0.00 | PASS |
| 2023-12 | Participating banks | 827 | 827 | 0 | PASS |
| 2023-12 | Average transfer value (INR) | 11,430.18 | 11,430.18 | 0.00 | PASS |
| 2024-01 | Transactions (crore) | 50.88 | 50.88 | 0.00 | PASS |
| 2024-01 | Participating banks | 845 | 845 | 0 | PASS |
| 2024-01 | Average transfer value (INR) | 11,130.52 | 11,130.52 | 0.00 | PASS |
| 2024-02 | Transactions (crore) | 53.46 | 53.46 | 0.00 | PASS |
| 2024-02 | Participating banks | 856 | 856 | 0 | PASS |
| 2024-02 | Average transfer value (INR) | 10,625.89 | 10,625.89 | 0.00 | PASS |
| 2024-03 | Transactions (crore) | 58.06 | 58.06 | 0.00 | PASS |
| 2024-03 | Participating banks | 867 | 867 | 0 | PASS |
| 2024-03 | Average transfer value (INR) | 10,931.14 | 10,931.14 | 0.00 | PASS |
| 2024-04 | Transactions (crore) | 55.04 | 55.04 | 0.00 | PASS |
| 2024-04 | Participating banks | 871 | 871 | 0 | PASS |
| 2024-04 | Average transfer value (INR) | 10,761.66 | 10,761.66 | 0.00 | PASS |
| 2024-05 | Transactions (crore) | 55.77 | 55.77 | 0.00 | PASS |
| 2024-05 | Participating banks | 875 | 875 | 0 | PASS |
| 2024-05 | Average transfer value (INR) | 10,869.05 | 10,869.05 | 0.00 | PASS |
| 2024-06 | Transactions (crore) | 51.68 | 51.68 | 0.00 | PASS |
| 2024-06 | Participating banks | 886 | 886 | 0 | PASS |
| 2024-06 | Average transfer value (INR) | 11,181.31 | 11,181.31 | 0.00 | PASS |
| 2024-07 | Transactions (crore) | 49.03 | 49.03 | 0.00 | PASS |
| 2024-07 | Participating banks | 888 | 888 | 0 | PASS |
| 2024-07 | Average transfer value (INR) | 12,098.73 | 12,098.73 | 0.00 | PASS |
| 2024-08 | Transactions (crore) | 45.33 | 45.33 | 0.00 | PASS |
| 2024-08 | Participating banks | 892 | 892 | 0 | PASS |
| 2024-08 | Average transfer value (INR) | 12,747.62 | 12,747.62 | 0.00 | PASS |
| 2024-09 | Transactions (crore) | 42.99 | 42.99 | 0.00 | PASS |
| 2024-09 | Participating banks | 902 | 902 | 0 | PASS |
| 2024-09 | Average transfer value (INR) | 13,147.09 | 13,147.09 | 0.00 | PASS |
| 2024-10 | Transactions (crore) | 46.68 | 46.68 | 0.00 | PASS |
| 2024-10 | Participating banks | 909 | 909 | 0 | PASS |
| 2024-10 | Average transfer value (INR) | 13,482.32 | 13,482.32 | 0.00 | PASS |
| 2024-11 | Transactions (crore) | 40.79 | 40.79 | 0.00 | PASS |
| 2024-11 | Participating banks | 912 | 912 | 0 | PASS |
| 2024-11 | Average transfer value (INR) | 13,687.18 | 13,687.18 | 0.00 | PASS |
| 2024-12 | Transactions (crore) | 44.12 | 44.12 | 0.00 | PASS |
| 2024-12 | Participating banks | 919 | 919 | 0 | PASS |
| 2024-12 | Average transfer value (INR) | 13,635.62 | 13,635.62 | 0.00 | PASS |
| 2025-01 | Transactions (crore) | 44.42 | 44.42 | 0.00 | PASS |
| 2025-01 | Participating banks | 936 | 936 | 0 | PASS |
| 2025-01 | Average transfer value (INR) | 13,651.35 | 13,651.35 | 0.00 | PASS |
| 2025-02 | Transactions (crore) | 40.48 | 40.48 | 0.00 | PASS |
| 2025-02 | Participating banks | 937 | 937 | 0 | PASS |
| 2025-02 | Average transfer value (INR) | 13,909.09 | 13,909.09 | 0.00 | PASS |
| 2025-03 | Transactions (crore) | 46.16 | 46.16 | 0.00 | PASS |
| 2025-03 | Participating banks | 945 | 945 | 0 | PASS |
| 2025-03 | Average transfer value (INR) | 14,466.10 | 14,466.10 | 0.00 | PASS |
| 2025-04 | Transactions (crore) | 44.93 | 44.93 | 0.00 | PASS |
| 2025-04 | Participating banks | 947 | 947 | 0 | PASS |
| 2025-04 | Average transfer value (INR) | 13,837.87 | 13,837.87 | 0.00 | PASS |
| 2025-05 | Transactions (crore) | 46.37 | 46.37 | 0.00 | PASS |
| 2025-05 | Participating banks | 954 | 954 | 0 | PASS |
| 2025-05 | Average transfer value (INR) | 13,821.93 | 13,821.93 | 0.00 | PASS |
| 2025-06 | Transactions (crore) | 44.81 | 44.81 | 0.00 | PASS |
| 2025-06 | Participating banks | 958 | 958 | 0 | PASS |
| 2025-06 | Average transfer value (INR) | 13,531.72 | 13,531.72 | 0.00 | PASS |
| 2025-07 | Transactions (crore) | 48.22 | 48.22 | 0.00 | PASS |
| 2025-07 | Participating banks | 965 | 965 | 0 | PASS |
| 2025-07 | Average transfer value (INR) | 13,094.66 | 13,094.66 | 0.00 | PASS |
| 2025-08 | Transactions (crore) | 47.73 | 47.73 | 0.00 | PASS |
| 2025-08 | Participating banks | 969 | 969 | 0 | PASS |
| 2025-08 | Average transfer value (INR) | 12,520.40 | 12,520.40 | 0.00 | PASS |
| 2025-09 | Transactions (crore) | 39.44 | 39.44 | 0.00 | PASS |
| 2025-09 | Participating banks | 963 | 963 | 0 | PASS |
| 2025-09 | Average transfer value (INR) | 15,133.81 | 15,133.81 | 0.00 | PASS |
| 2025-10 | Transactions (crore) | 40.36 | 40.36 | 0.00 | PASS |
| 2025-10 | Participating banks | 960 | 960 | 0 | PASS |
| 2025-10 | Average transfer value (INR) | 15,906.33 | 15,906.33 | 0.00 | PASS |
| 2025-11 | Transactions (crore) | 36.89 | 36.89 | 0.00 | PASS |
| 2025-11 | Participating banks | 959 | 959 | 0 | PASS |
| 2025-11 | Average transfer value (INR) | 16,674.62 | 16,674.62 | 0.00 | PASS |
| 2025-12 | Transactions (crore) | 37.99 | 37.99 | 0.00 | PASS |
| 2025-12 | Participating banks | 962 | 962 | 0 | PASS |
| 2025-12 | Average transfer value (INR) | 17,435.70 | 17,435.70 | 0.00 | PASS |
| 2026-01 | Transactions (crore) | 37.40 | 37.40 | 0.00 | PASS |
| 2026-01 | Participating banks | 962 | 962 | 0 | PASS |
| 2026-01 | Average transfer value (INR) | 17,992.93 | 17,992.93 | 0.00 | PASS |
| 2026-02 | Transactions (crore) | 33.61 | 33.61 | 0.00 | PASS |
| 2026-02 | Participating banks | 967 | 967 | 0 | PASS |
| 2026-02 | Average transfer value (INR) | 19,116.13 | 19,116.13 | 0.00 | PASS |
| 2026-03 | Transactions (crore) | 36.57 | 36.57 | 0.00 | PASS |
| 2026-03 | Participating banks | 971 | 971 | 0 | PASS |
| 2026-03 | Average transfer value (INR) | 20,241.09 | 20,241.09 | 0.00 | PASS |

## Selected period 2026-03 through 2026-03

| Metric | Expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| Total transactions (crore) | 36.57 | 36.57 | 0.00 | PASS |
| Total transaction value (lakh crore) | 7.40 | 7.40 | 0.00 | PASS |
| Transaction YoY growth (%) | -20.79 | -20.79 | 0.00 | PASS |
| Weighted average transfer value (INR) | 20,241.09 | 20,241.09 | 0.00 | PASS |
| Latest live banks | 971 | 971 | 0 | PASS |

## Selected period 2025-04 through 2026-03

| Metric | Expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| Total transactions (crore) | 494.31 | 494.31 | 0.00 | PASS |
| Total transaction value (lakh crore) | 76.70 | 76.70 | 0.00 | PASS |
| Transaction YoY growth (%) | -12.12 | -12.12 | 0.00 | PASS |
| Weighted average transfer value (INR) | 15,516.43 | 15,516.43 | 0.00 | PASS |
| Latest live banks | 971 | 971 | 0 | PASS |

## Selected period 2024-12 through 2025-02

| Metric | Expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| Total transactions (crore) | 129.02 | 129.02 | 0.00 | PASS |
| Total transaction value (lakh crore) | 17.71 | 17.71 | 0.00 | PASS |
| Transaction YoY growth (%) | -16.34 | -16.34 | 0.00 | PASS |
| Weighted average transfer value (INR) | 13,726.84 | 13,726.84 | 0.00 | PASS |
| Latest live banks | 937 | 937 | 0 | PASS |

## Selected period 2021-04 through 2021-06

| Metric | Expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| Total transactions (crore) | 90.65 | 90.65 | 0.00 | PASS |
| Total transaction value (lakh crore) | 8.50 | 8.50 | 0.00 | PASS |
| Transaction YoY growth (%) | — | — | — | PASS |
| Weighted average transfer value (INR) | 9,374.22 | 9,374.22 | 0.00 | PASS |
| Latest live banks | 647 | 647 | 0 | PASS |

**Live checks**  205 PASS · 0 FAIL · 0 UNVERIFIED
