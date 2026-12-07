# Dashboard 02 — The Rise of UPI

Run time (IST) 2026-11-30T09:24:15+05:30.
MySQL source `india_digital_payments_db.vw_dpa_npci_monthly_fact_v1`, filtered to UPI for April 2021 through March 2026.
Monthly volume and bank targets come from the packaged NPCI UPI clean extract. Monthly ticket targets divide extract value by volume and are compared with the view's monthly ticket column.
For each selected range, volume and value are summed, the weighted ticket uses total value and volume, and the bank count comes from the last selected month.
Selected-period YoY uses the same months a year earlier. An em dash for YoY represents a blank when the full prior period falls outside the snapshot.
Differences are MySQL actual minus expected at the displayed precision. YoY differences are percentage points.

## Dashboard targets

| Metric | Expected | MySQL actual | Difference | Status | NPCI extract |
| --- | ---: | ---: | ---: | --- | ---: |
| Total transactions (crore) | 68,833.14 | 68,833.14 | 0.00 | PASS | 68,833.14 |
| Total transaction value (lakh crore) | 998.14 | 998.14 | 0.00 | PASS | 998.14 |
| FY 2025–26 vs FY 2024–25 transaction YoY (%) | 30.00 | 30.00 | 0.00 | PASS | 30.00 |
| Weighted average transaction value (INR) | 1,450.08 | 1,450.08 | 0.00 | PASS | 1,450.08 |
| Latest live banks (March 2026) | 705 | 705 | 0 | PASS | 705 |

## Monthly trends

| Month | Metric | Expected | MySQL actual | Difference | Status |
| --- | --- | ---: | ---: | ---: | --- |
| 2021-04 | Transactions (crore) | 264.11 | 264.11 | 0.00 | PASS |
| 2021-04 | Participating banks | 220 | 220 | 0 | PASS |
| 2021-04 | Average transaction value (INR) | 1,869.19 | 1,869.19 | 0.00 | PASS |
| 2021-05 | Transactions (crore) | 253.96 | 253.96 | 0.00 | PASS |
| 2021-05 | Participating banks | 224 | 224 | 0 | PASS |
| 2021-05 | Average transaction value (INR) | 1,931.98 | 1,931.98 | 0.00 | PASS |
| 2021-06 | Transactions (crore) | 280.75 | 280.75 | 0.00 | PASS |
| 2021-06 | Participating banks | 229 | 229 | 0 | PASS |
| 2021-06 | Average transaction value (INR) | 1,949.67 | 1,949.67 | 0.00 | PASS |
| 2021-07 | Transactions (crore) | 324.78 | 324.78 | 0.00 | PASS |
| 2021-07 | Participating banks | 235 | 235 | 0 | PASS |
| 2021-07 | Average transaction value (INR) | 1,866.73 | 1,866.73 | 0.00 | PASS |
| 2021-08 | Transactions (crore) | 355.56 | 355.56 | 0.00 | PASS |
| 2021-08 | Participating banks | 249 | 249 | 0 | PASS |
| 2021-08 | Average transaction value (INR) | 1,797.52 | 1,797.52 | 0.00 | PASS |
| 2021-09 | Transactions (crore) | 365.43 | 365.43 | 0.00 | PASS |
| 2021-09 | Participating banks | 259 | 259 | 0 | PASS |
| 2021-09 | Average transaction value (INR) | 1,790.64 | 1,790.64 | 0.00 | PASS |
| 2021-10 | Transactions (crore) | 421.87 | 421.87 | 0.00 | PASS |
| 2021-10 | Participating banks | 261 | 261 | 0 | PASS |
| 2021-10 | Average transaction value (INR) | 1,828.65 | 1,828.65 | 0.00 | PASS |
| 2021-11 | Transactions (crore) | 418.65 | 418.65 | 0.00 | PASS |
| 2021-11 | Participating banks | 274 | 274 | 0 | PASS |
| 2021-11 | Average transaction value (INR) | 1,835.52 | 1,835.52 | 0.00 | PASS |
| 2021-12 | Transactions (crore) | 456.63 | 456.63 | 0.00 | PASS |
| 2021-12 | Participating banks | 282 | 282 | 0 | PASS |
| 2021-12 | Average transaction value (INR) | 1,810.76 | 1,810.76 | 0.00 | PASS |
| 2022-01 | Transactions (crore) | 461.72 | 461.72 | 0.00 | PASS |
| 2022-01 | Participating banks | 297 | 297 | 0 | PASS |
| 2022-01 | Average transaction value (INR) | 1,801.96 | 1,801.96 | 0.00 | PASS |
| 2022-02 | Transactions (crore) | 452.75 | 452.75 | 0.00 | PASS |
| 2022-02 | Participating banks | 304 | 304 | 0 | PASS |
| 2022-02 | Average transaction value (INR) | 1,826.27 | 1,826.27 | 0.00 | PASS |
| 2022-03 | Transactions (crore) | 540.57 | 540.57 | 0.00 | PASS |
| 2022-03 | Participating banks | 314 | 314 | 0 | PASS |
| 2022-03 | Average transaction value (INR) | 1,777.00 | 1,777.00 | 0.00 | PASS |
| 2022-04 | Transactions (crore) | 558.31 | 558.31 | 0.00 | PASS |
| 2022-04 | Participating banks | 316 | 316 | 0 | PASS |
| 2022-04 | Average transaction value (INR) | 1,761.23 | 1,761.23 | 0.00 | PASS |
| 2022-05 | Transactions (crore) | 595.52 | 595.52 | 0.00 | PASS |
| 2022-05 | Participating banks | 323 | 323 | 0 | PASS |
| 2022-05 | Average transaction value (INR) | 1,748.93 | 1,748.93 | 0.00 | PASS |
| 2022-06 | Transactions (crore) | 586.28 | 586.28 | 0.00 | PASS |
| 2022-06 | Participating banks | 330 | 330 | 0 | PASS |
| 2022-06 | Average transaction value (INR) | 1,730.22 | 1,730.22 | 0.00 | PASS |
| 2022-07 | Transactions (crore) | 628.84 | 628.84 | 0.00 | PASS |
| 2022-07 | Participating banks | 338 | 338 | 0 | PASS |
| 2022-07 | Average transaction value (INR) | 1,690.40 | 1,690.40 | 0.00 | PASS |
| 2022-08 | Transactions (crore) | 657.96 | 657.96 | 0.00 | PASS |
| 2022-08 | Participating banks | 346 | 346 | 0 | PASS |
| 2022-08 | Average transaction value (INR) | 1,630.48 | 1,630.48 | 0.00 | PASS |
| 2022-09 | Transactions (crore) | 678.08 | 678.08 | 0.00 | PASS |
| 2022-09 | Participating banks | 358 | 358 | 0 | PASS |
| 2022-09 | Average transaction value (INR) | 1,646.47 | 1,646.47 | 0.00 | PASS |
| 2022-10 | Transactions (crore) | 730.54 | 730.54 | 0.00 | PASS |
| 2022-10 | Participating banks | 365 | 365 | 0 | PASS |
| 2022-10 | Average transaction value (INR) | 1,658.47 | 1,658.47 | 0.00 | PASS |
| 2022-11 | Transactions (crore) | 730.95 | 730.95 | 0.00 | PASS |
| 2022-11 | Participating banks | 376 | 376 | 0 | PASS |
| 2022-11 | Average transaction value (INR) | 1,628.84 | 1,628.84 | 0.00 | PASS |
| 2022-12 | Transactions (crore) | 782.95 | 782.95 | 0.00 | PASS |
| 2022-12 | Participating banks | 382 | 382 | 0 | PASS |
| 2022-12 | Average transaction value (INR) | 1,637.47 | 1,637.47 | 0.00 | PASS |
| 2023-01 | Transactions (crore) | 803.69 | 803.69 | 0.00 | PASS |
| 2023-01 | Participating banks | 385 | 385 | 0 | PASS |
| 2023-01 | Average transaction value (INR) | 1,615.96 | 1,615.96 | 0.00 | PASS |
| 2023-02 | Transactions (crore) | 753.48 | 753.48 | 0.00 | PASS |
| 2023-02 | Participating banks | 390 | 390 | 0 | PASS |
| 2023-02 | Average transaction value (INR) | 1,640.19 | 1,640.19 | 0.00 | PASS |
| 2023-03 | Transactions (crore) | 868.53 | 868.53 | 0.00 | PASS |
| 2023-03 | Participating banks | 399 | 399 | 0 | PASS |
| 2023-03 | Average transaction value (INR) | 1,623.94 | 1,623.94 | 0.00 | PASS |
| 2023-04 | Transactions (crore) | 886.33 | 886.33 | 0.00 | PASS |
| 2023-04 | Participating banks | 414 | 414 | 0 | PASS |
| 2023-04 | Average transaction value (INR) | 1,597.05 | 1,597.05 | 0.00 | PASS |
| 2023-05 | Transactions (crore) | 941.52 | 941.52 | 0.00 | PASS |
| 2023-05 | Participating banks | 445 | 445 | 0 | PASS |
| 2023-05 | Average transaction value (INR) | 1,581.64 | 1,581.64 | 0.00 | PASS |
| 2023-06 | Transactions (crore) | 933.51 | 933.51 | 0.00 | PASS |
| 2023-06 | Participating banks | 458 | 458 | 0 | PASS |
| 2023-06 | Average transaction value (INR) | 1,580.56 | 1,580.56 | 0.00 | PASS |
| 2023-07 | Transactions (crore) | 996.46 | 996.46 | 0.00 | PASS |
| 2023-07 | Participating banks | 473 | 473 | 0 | PASS |
| 2023-07 | Average transaction value (INR) | 1,538.98 | 1,538.98 | 0.00 | PASS |
| 2023-08 | Transactions (crore) | 1,058.60 | 1,058.60 | 0.00 | PASS |
| 2023-08 | Participating banks | 484 | 484 | 0 | PASS |
| 2023-08 | Average transaction value (INR) | 1,489.26 | 1,489.26 | 0.00 | PASS |
| 2023-09 | Transactions (crore) | 1,055.57 | 1,055.57 | 0.00 | PASS |
| 2023-09 | Participating banks | 492 | 492 | 0 | PASS |
| 2023-09 | Average transaction value (INR) | 1,496.00 | 1,496.00 | 0.00 | PASS |
| 2023-10 | Transactions (crore) | 1,140.88 | 1,140.88 | 0.00 | PASS |
| 2023-10 | Participating banks | 505 | 505 | 0 | PASS |
| 2023-10 | Average transaction value (INR) | 1,503.90 | 1,503.90 | 0.00 | PASS |
| 2023-11 | Transactions (crore) | 1,123.53 | 1,123.53 | 0.00 | PASS |
| 2023-11 | Participating banks | 516 | 516 | 0 | PASS |
| 2023-11 | Average transaction value (INR) | 1,548.46 | 1,548.46 | 0.00 | PASS |
| 2023-12 | Transactions (crore) | 1,202.02 | 1,202.02 | 0.00 | PASS |
| 2023-12 | Participating banks | 522 | 522 | 0 | PASS |
| 2023-12 | Average transaction value (INR) | 1,516.57 | 1,516.57 | 0.00 | PASS |
| 2024-01 | Transactions (crore) | 1,220.30 | 1,220.30 | 0.00 | PASS |
| 2024-01 | Participating banks | 550 | 550 | 0 | PASS |
| 2024-01 | Average transaction value (INR) | 1,508.71 | 1,508.71 | 0.00 | PASS |
| 2024-02 | Transactions (crore) | 1,210.27 | 1,210.27 | 0.00 | PASS |
| 2024-02 | Participating banks | 560 | 560 | 0 | PASS |
| 2024-02 | Average transaction value (INR) | 1,510.30 | 1,510.30 | 0.00 | PASS |
| 2024-03 | Transactions (crore) | 1,344.00 | 1,344.00 | 0.00 | PASS |
| 2024-03 | Participating banks | 572 | 572 | 0 | PASS |
| 2024-03 | Average transaction value (INR) | 1,471.99 | 1,471.99 | 0.00 | PASS |
| 2024-04 | Transactions (crore) | 1,330.40 | 1,330.40 | 0.00 | PASS |
| 2024-04 | Participating banks | 583 | 583 | 0 | PASS |
| 2024-04 | Average transaction value (INR) | 1,476.60 | 1,476.60 | 0.00 | PASS |
| 2024-05 | Transactions (crore) | 1,403.58 | 1,403.58 | 0.00 | PASS |
| 2024-05 | Participating banks | 598 | 598 | 0 | PASS |
| 2024-05 | Average transaction value (INR) | 1,456.94 | 1,456.94 | 0.00 | PASS |
| 2024-06 | Transactions (crore) | 1,388.51 | 1,388.51 | 0.00 | PASS |
| 2024-06 | Participating banks | 602 | 602 | 0 | PASS |
| 2024-06 | Average transaction value (INR) | 1,445.49 | 1,445.49 | 0.00 | PASS |
| 2024-07 | Transactions (crore) | 1,443.56 | 1,443.56 | 0.00 | PASS |
| 2024-07 | Participating banks | 605 | 605 | 0 | PASS |
| 2024-07 | Average transaction value (INR) | 1,430.01 | 1,430.01 | 0.00 | PASS |
| 2024-08 | Transactions (crore) | 1,496.31 | 1,496.31 | 0.00 | PASS |
| 2024-08 | Participating banks | 608 | 608 | 0 | PASS |
| 2024-08 | Average transaction value (INR) | 1,377.22 | 1,377.22 | 0.00 | PASS |
| 2024-09 | Transactions (crore) | 1,504.18 | 1,504.18 | 0.00 | PASS |
| 2024-09 | Participating banks | 622 | 622 | 0 | PASS |
| 2024-09 | Average transaction value (INR) | 1,372.18 | 1,372.18 | 0.00 | PASS |
| 2024-10 | Transactions (crore) | 1,658.50 | 1,658.50 | 0.00 | PASS |
| 2024-10 | Participating banks | 632 | 632 | 0 | PASS |
| 2024-10 | Average transaction value (INR) | 1,416.84 | 1,416.84 | 0.00 | PASS |
| 2024-11 | Transactions (crore) | 1,548.20 | 1,548.20 | 0.00 | PASS |
| 2024-11 | Participating banks | 637 | 637 | 0 | PASS |
| 2024-11 | Average transaction value (INR) | 1,392.06 | 1,392.06 | 0.00 | PASS |
| 2024-12 | Transactions (crore) | 1,673.00 | 1,673.00 | 0.00 | PASS |
| 2024-12 | Participating banks | 641 | 641 | 0 | PASS |
| 2024-12 | Average transaction value (INR) | 1,389.54 | 1,389.54 | 0.00 | PASS |
| 2025-01 | Transactions (crore) | 1,699.60 | 1,699.60 | 0.00 | PASS |
| 2025-01 | Participating banks | 647 | 647 | 0 | PASS |
| 2025-01 | Average transaction value (INR) | 1,381.52 | 1,381.52 | 0.00 | PASS |
| 2025-02 | Transactions (crore) | 1,610.62 | 1,610.62 | 0.00 | PASS |
| 2025-02 | Participating banks | 653 | 653 | 0 | PASS |
| 2025-02 | Average transaction value (INR) | 1,363.75 | 1,363.75 | 0.00 | PASS |
| 2025-03 | Transactions (crore) | 1,830.15 | 1,830.15 | 0.00 | PASS |
| 2025-03 | Participating banks | 661 | 661 | 0 | PASS |
| 2025-03 | Average transaction value (INR) | 1,353.56 | 1,353.56 | 0.00 | PASS |
| 2025-04 | Transactions (crore) | 1,789.34 | 1,789.34 | 0.00 | PASS |
| 2025-04 | Participating banks | 668 | 668 | 0 | PASS |
| 2025-04 | Average transaction value (INR) | 1,338.44 | 1,338.44 | 0.00 | PASS |
| 2025-05 | Transactions (crore) | 1,867.75 | 1,867.75 | 0.00 | PASS |
| 2025-05 | Participating banks | 673 | 673 | 0 | PASS |
| 2025-05 | Average transaction value (INR) | 1,346.17 | 1,346.17 | 0.00 | PASS |
| 2025-06 | Transactions (crore) | 1,839.50 | 1,839.50 | 0.00 | PASS |
| 2025-06 | Participating banks | 675 | 675 | 0 | PASS |
| 2025-06 | Average transaction value (INR) | 1,306.84 | 1,306.84 | 0.00 | PASS |
| 2025-07 | Transactions (crore) | 1,946.80 | 1,946.80 | 0.00 | PASS |
| 2025-07 | Participating banks | 684 | 684 | 0 | PASS |
| 2025-07 | Average transaction value (INR) | 1,288.53 | 1,288.53 | 0.00 | PASS |
| 2025-08 | Transactions (crore) | 2,000.83 | 2,000.83 | 0.00 | PASS |
| 2025-08 | Participating banks | 688 | 688 | 0 | PASS |
| 2025-08 | Average transaction value (INR) | 1,242.22 | 1,242.22 | 0.00 | PASS |
| 2025-09 | Transactions (crore) | 1,963.34 | 1,963.34 | 0.00 | PASS |
| 2025-09 | Participating banks | 686 | 686 | 0 | PASS |
| 2025-09 | Average transaction value (INR) | 1,268.11 | 1,268.11 | 0.00 | PASS |
| 2025-10 | Transactions (crore) | 2,070.09 | 2,070.09 | 0.00 | PASS |
| 2025-10 | Participating banks | 683 | 683 | 0 | PASS |
| 2025-10 | Average transaction value (INR) | 1,317.71 | 1,317.71 | 0.00 | PASS |
| 2025-11 | Transactions (crore) | 2,046.70 | 2,046.70 | 0.00 | PASS |
| 2025-11 | Participating banks | 684 | 684 | 0 | PASS |
| 2025-11 | Average transaction value (INR) | 1,285.79 | 1,285.79 | 0.00 | PASS |
| 2025-12 | Transactions (crore) | 2,163.47 | 2,163.47 | 0.00 | PASS |
| 2025-12 | Participating banks | 685 | 685 | 0 | PASS |
| 2025-12 | Average transaction value (INR) | 1,292.70 | 1,292.70 | 0.00 | PASS |
| 2026-01 | Transactions (crore) | 2,170.34 | 2,170.34 | 0.00 | PASS |
| 2026-01 | Participating banks | 691 | 691 | 0 | PASS |
| 2026-01 | Average transaction value (INR) | 1,305.54 | 1,305.54 | 0.00 | PASS |
| 2026-02 | Transactions (crore) | 2,039.42 | 2,039.42 | 0.00 | PASS |
| 2026-02 | Participating banks | 694 | 694 | 0 | PASS |
| 2026-02 | Average transaction value (INR) | 1,316.17 | 1,316.17 | 0.00 | PASS |
| 2026-03 | Transactions (crore) | 2,264.11 | 2,264.11 | 0.00 | PASS |
| 2026-03 | Participating banks | 705 | 705 | 0 | PASS |
| 2026-03 | Average transaction value (INR) | 1,304.06 | 1,304.06 | 0.00 | PASS |

## Selected period 2026-03 through 2026-03

| Metric | Expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| Total transactions (crore) | 2,264.11 | 2,264.11 | 0.00 | PASS |
| Total transaction value (lakh crore) | 29.53 | 29.53 | 0.00 | PASS |
| Transaction YoY growth (%) | 23.71 | 23.71 | 0.00 | PASS |
| Weighted average transaction value (INR) | 1,304.06 | 1,304.06 | 0.00 | PASS |
| Latest live banks | 705 | 705 | 0 | PASS |

## Selected period 2025-04 through 2026-03

| Metric | Expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| Total transactions (crore) | 24,161.69 | 24,161.69 | 0.00 | PASS |
| Total transaction value (lakh crore) | 314.23 | 314.23 | 0.00 | PASS |
| Transaction YoY growth (%) | 30.00 | 30.00 | 0.00 | PASS |
| Weighted average transaction value (INR) | 1,300.54 | 1,300.54 | 0.00 | PASS |
| Latest live banks | 705 | 705 | 0 | PASS |

## Selected period 2024-12 through 2025-02

| Metric | Expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| Total transactions (crore) | 4,983.22 | 4,983.22 | 0.00 | PASS |
| Total transaction value (lakh crore) | 68.69 | 68.69 | 0.00 | PASS |
| Transaction YoY growth (%) | 37.18 | 37.18 | 0.00 | PASS |
| Weighted average transaction value (INR) | 1,378.47 | 1,378.47 | 0.00 | PASS |
| Latest live banks | 653 | 653 | 0 | PASS |

## Selected period 2021-04 through 2021-06

| Metric | Expected | MySQL actual | Difference | Status |
| --- | ---: | ---: | ---: | --- |
| Total transactions (crore) | 798.81 | 798.81 | 0.00 | PASS |
| Total transaction value (lakh crore) | 15.32 | 15.32 | 0.00 | PASS |
| Transaction YoY growth (%) | — | — | — | PASS |
| Weighted average transaction value (INR) | 1,917.44 | 1,917.44 | 0.00 | PASS |
| Latest live banks | 229 | 229 | 0 | PASS |

**Checks**  205 PASS · 0 FAIL · 0 UNVERIFIED
