# Dashboard 07 — Banking & Infrastructure reconciliation

Observation and release cutoff March 2026. Stock cards and matrix use the end month of each selection. FULL ends March 2026; FY2024-25 ends March 2025.
The five KPI mappings are UPI banks, IMPS banks, ATM/CRM, POS and UPI QR. The matrix uses the five exact RBI category keys listed below.
Matrix counts display in crore for credit cards, debit cards and PPIs, and lakh for Micro ATMs and Bharat QR. YoY stays blank if either stock is missing or conflicted, or the prior-year stock is zero.
Stock counts use lakh × 100,000. Stocks are never summed across months or across overlapping parent and child categories. Matching duplicate observation roles collapse to one value. Conflicting roles return blank, including the March 2023 PPI total and both children. Missing values remain blank.
ATM/CRM growth excludes pre-December 2021 baseline observations. Stock YoY uses the same month a year earlier. Monthly indices have a fixed April 2021 denominator. Transactions per bank uses same-channel, same-month volume in units divided by that month's bank count.
Shown percentages, indices and ratios use two decimal places. Stock display allows a one-millionth-count Excel precision artifact. Raw reconciliation retains the fact's source precision.

## Original RBI workbook evidence — UPI QR

| Observation month | Release | Workbook / sheet / cell | Excel (lakh) | Extract (lakh) | Status |
| --- | --- | --- | ---: | ---: | --- |
| 2021-11 | 2021-11 | PAYMENTNOVEMBER202110557582EEF946AB8DBA2A8442DA8DDF.XLSX / Nov 2021 / F92 | 1373.3266799999999 | 1373.32668 | PASS |
| 2024-03 | 2024-03 | PAYMENTSYSTEM032024A6C398A83D8E480CBCB72A8567367DF0.XLSX / March 2024 / F95 | 3462.0297 | 3462.0297 | PASS |
| 2024-03 | 2025-03 | PSIMARCH24042025B392941E3F7346759B014AEEC4E572DB.XLSX / March 2025 / D95 | 3434.9258399999999 | 3434.92584 | PASS |
| 2024-04 | 2024-04 | PAYMENTSYSTEM0420243D9567C358A043ED96A62DB027D37A51.XLSX / April 2024 / F94 | 3195.0111299999999 | 3195.01113 | PASS |
| 2024-04 | 2025-04 | PSIAPRIL22052025865581C238FB4B5780610A00492F7BF7.XLSX / April 2025 / D94 | 5597.2040699999998 | 5597.20407 | PASS |
| 2024-08 | 2024-08 | PSIAUGUST2024CABBF8FD4CCA4FE5921272E69277E399.XLSX / August 2024 / F93 | 3412.1025399999999 | 3412.10254 | PASS |
| 2024-08 | 2024-09 | PSISEPT2024865F4E2621B5457E910500A118FCC69F.XLSX / September 2024 / E94 | 5912.1025399999999 | 5912.10254 | PASS |
| 2024-08 | 2025-08 | PSIAUGUST20253E4CD7C42FAE4896B92ABF9DD425B33D.XLSX / August 2025 / D95 | 5912.9258600000003 | 5912.92586 | PASS |
| 2024-09 | 2024-09 | PSISEPT2024865F4E2621B5457E910500A118FCC69F.XLSX / September 2024 / F94 | 6069.9536099999996 | 6069.95361 | PASS |
| 2026-03 | 2026-03 | PSIMARCH202607B1CD7C13AA4A41A7A0B1443D1DFBE2.XLSX / March 2026 / F94 | 7612.1739399999997 | 7612.17394 | PASS |

The August 2024 workbook originally reported 3,412.10254 lakh for August. The September 2024 release revised that same observation up by 2,500 lakh. Later releases also revised April 2024 up from 3,195.01113 to 5,597.20407 lakh. The latest-release series therefore places a large break between March and April 2024 even though the contemporaneous April release showed a decline.
The workbook evidence supports a revision or reporting discontinuity. The available footnotes do not establish a new UPI QR definition or explain the cause of the revision.

- 2021-11 workbook footnote, B93 — *: New inclusion w.e.f. September 2020; Includes only static UPI QR Code
- 2026-03 workbook footnote, B163 — *: New inclusion w.e.f. September 2020; Includes only static UPI QR Code

## Source-to-MySQL reconciliation

- RBI trusted stock rows and unit conversions **PASS**. 0 missing/different; 0 extra/different
- NPCI participating banks, stock basis and monthly volume **PASS**. 0 missing/different; 0 extra/different
- RBI release exclusions **PASS**. {'non-numeric': 3} withheld source keys

## Calculated Dashboard 07 expectations

| Group | Filter or month | Metric | Extract expected | MySQL actual | Difference | Status |
| --- | --- | --- | ---: | ---: | ---: | --- |
| Monthly | 2021-04 | IMPS participating banks | 639 | 639 | 0 | PASS |
| Monthly | 2021-04 | IMPS transactions per bank | 505,414.71 | 505,414.71 | 0.00 | PASS |
| Monthly | 2021-04 | UPI participating banks | 220 | 220 | 0 | PASS |
| Monthly | 2021-04 | UPI transactions per bank | 12,004,818.18 | 12,004,818.18 | 0.00 | PASS |
| Monthly | 2021-05 | IMPS participating banks | 642 | 642 | 0 | PASS |
| Monthly | 2021-05 | IMPS transactions per bank | 435,841.12 | 435,841.12 | 0.00 | PASS |
| Monthly | 2021-05 | UPI participating banks | 224 | 224 | 0 | PASS |
| Monthly | 2021-05 | UPI transactions per bank | 11,337,366.07 | 11,337,366.07 | 0.00 | PASS |
| Monthly | 2021-06 | IMPS participating banks | 647 | 647 | 0 | PASS |
| Monthly | 2021-06 | IMPS transactions per bank | 469,489.95 | 469,489.95 | 0.00 | PASS |
| Monthly | 2021-06 | UPI participating banks | 229 | 229 | 0 | PASS |
| Monthly | 2021-06 | UPI transactions per bank | 12,259,869.00 | 12,259,869.00 | 0.00 | PASS |
| Monthly | 2021-07 | IMPS participating banks | 639 | 639 | 0 | PASS |
| Monthly | 2021-07 | IMPS transactions per bank | 547,355.24 | 547,355.24 | 0.00 | PASS |
| Monthly | 2021-07 | UPI participating banks | 235 | 235 | 0 | PASS |
| Monthly | 2021-07 | UPI transactions per bank | 13,820,510.64 | 13,820,510.64 | 0.00 | PASS |
| Monthly | 2021-08 | IMPS participating banks | 641 | 641 | 0 | PASS |
| Monthly | 2021-08 | IMPS transactions per bank | 592,371.29 | 592,371.29 | 0.00 | PASS |
| Monthly | 2021-08 | UPI participating banks | 249 | 249 | 0 | PASS |
| Monthly | 2021-08 | UPI transactions per bank | 14,279,317.27 | 14,279,317.27 | 0.00 | PASS |
| Monthly | 2021-09 | IMPS participating banks | 644 | 644 | 0 | PASS |
| Monthly | 2021-09 | IMPS transactions per bank | 597,639.75 | 597,639.75 | 0.00 | PASS |
| Monthly | 2021-09 | UPI participating banks | 259 | 259 | 0 | PASS |
| Monthly | 2021-09 | UPI transactions per bank | 14,109,266.41 | 14,109,266.41 | 0.00 | PASS |
| Monthly | 2021-10 | IMPS participating banks | 649 | 649 | 0 | PASS |
| Monthly | 2021-10 | IMPS transactions per bank | 663,590.14 | 663,590.14 | 0.00 | PASS |
| Monthly | 2021-10 | UPI participating banks | 261 | 261 | 0 | PASS |
| Monthly | 2021-10 | UPI transactions per bank | 16,163,409.96 | 16,163,409.96 | 0.00 | PASS |
| Monthly | 2021-11 | IMPS participating banks | 637 | 637 | 0 | PASS |
| Monthly | 2021-11 | IMPS transactions per bank | 646,860.28 | 646,860.28 | 0.00 | PASS |
| Monthly | 2021-11 | UPI participating banks | 274 | 274 | 0 | PASS |
| Monthly | 2021-11 | UPI transactions per bank | 15,279,124.09 | 15,279,124.09 | 0.00 | PASS |
| Monthly | 2021-12 | IMPS participating banks | 643 | 643 | 0 | PASS |
| Monthly | 2021-12 | IMPS transactions per bank | 688,926.91 | 688,926.91 | 0.00 | PASS |
| Monthly | 2021-12 | UPI participating banks | 282 | 282 | 0 | PASS |
| Monthly | 2021-12 | UPI transactions per bank | 16,192,553.19 | 16,192,553.19 | 0.00 | PASS |
| Monthly | 2022-01 | IMPS participating banks | 645 | 645 | 0 | PASS |
| Monthly | 2022-01 | IMPS transactions per bank | 682,434.11 | 682,434.11 | 0.00 | PASS |
| Monthly | 2022-01 | UPI participating banks | 297 | 297 | 0 | PASS |
| Monthly | 2022-01 | UPI transactions per bank | 15,545,959.60 | 15,545,959.60 | 0.00 | PASS |
| Monthly | 2022-02 | IMPS participating banks | 644 | 644 | 0 | PASS |
| Monthly | 2022-02 | IMPS transactions per bank | 653,618.01 | 653,618.01 | 0.00 | PASS |
| Monthly | 2022-02 | UPI participating banks | 304 | 304 | 0 | PASS |
| Monthly | 2022-02 | UPI transactions per bank | 14,893,059.21 | 14,893,059.21 | 0.00 | PASS |
| Monthly | 2022-03 | IMPS participating banks | 644 | 644 | 0 | PASS |
| Monthly | 2022-03 | IMPS transactions per bank | 763,975.16 | 763,975.16 | 0.00 | PASS |
| Monthly | 2022-03 | UPI participating banks | 314 | 314 | 0 | PASS |
| Monthly | 2022-03 | UPI transactions per bank | 17,215,445.86 | 17,215,445.86 | 0.00 | PASS |
| Monthly | 2022-04 | IMPS participating banks | 647 | 647 | 0 | PASS |
| Monthly | 2022-04 | IMPS transactions per bank | 728,933.54 | 728,933.54 | 0.00 | PASS |
| Monthly | 2022-04 | UPI participating banks | 316 | 316 | 0 | PASS |
| Monthly | 2022-04 | UPI transactions per bank | 17,667,879.75 | 17,667,879.75 | 0.00 | PASS |
| Monthly | 2022-05 | IMPS participating banks | 647 | 647 | 0 | PASS |
| Monthly | 2022-05 | IMPS transactions per bank | 749,319.94 | 749,319.94 | 0.00 | PASS |
| Monthly | 2022-05 | UPI participating banks | 323 | 323 | 0 | PASS |
| Monthly | 2022-05 | UPI transactions per bank | 18,437,151.70 | 18,437,151.70 | 0.00 | PASS |
| Monthly | 2022-06 | IMPS participating banks | 647 | 647 | 0 | PASS |
| Monthly | 2022-06 | IMPS transactions per bank | 704,327.67 | 704,327.67 | 0.00 | PASS |
| Monthly | 2022-06 | UPI participating banks | 330 | 330 | 0 | PASS |
| Monthly | 2022-06 | UPI transactions per bank | 17,765,909.09 | 17,765,909.09 | 0.00 | PASS |
| Monthly | 2022-07 | IMPS participating banks | 647 | 647 | 0 | PASS |
| Monthly | 2022-07 | IMPS transactions per bank | 712,256.57 | 712,256.57 | 0.00 | PASS |
| Monthly | 2022-07 | UPI participating banks | 338 | 338 | 0 | PASS |
| Monthly | 2022-07 | UPI transactions per bank | 18,604,733.73 | 18,604,733.73 | 0.00 | PASS |
| Monthly | 2022-08 | IMPS participating banks | 652 | 652 | 0 | PASS |
| Monthly | 2022-08 | IMPS transactions per bank | 716,119.63 | 716,119.63 | 0.00 | PASS |
| Monthly | 2022-08 | UPI participating banks | 346 | 346 | 0 | PASS |
| Monthly | 2022-08 | UPI transactions per bank | 19,016,271.68 | 19,016,271.68 | 0.00 | PASS |
| Monthly | 2022-09 | IMPS participating banks | 666 | 666 | 0 | PASS |
| Monthly | 2022-09 | IMPS transactions per bank | 694,729.73 | 694,729.73 | 0.00 | PASS |
| Monthly | 2022-09 | UPI participating banks | 358 | 358 | 0 | PASS |
| Monthly | 2022-09 | UPI transactions per bank | 18,940,782.12 | 18,940,782.12 | 0.00 | PASS |
| Monthly | 2022-10 | IMPS participating banks | 674 | 674 | 0 | PASS |
| Monthly | 2022-10 | IMPS transactions per bank | 715,816.02 | 715,816.02 | 0.00 | PASS |
| Monthly | 2022-10 | UPI participating banks | 365 | 365 | 0 | PASS |
| Monthly | 2022-10 | UPI transactions per bank | 20,014,849.32 | 20,014,849.32 | 0.00 | PASS |
| Monthly | 2022-11 | IMPS participating banks | 677 | 677 | 0 | PASS |
| Monthly | 2022-11 | IMPS transactions per bank | 684,608.57 | 684,608.57 | 0.00 | PASS |
| Monthly | 2022-11 | UPI participating banks | 376 | 376 | 0 | PASS |
| Monthly | 2022-11 | UPI transactions per bank | 19,440,026.60 | 19,440,026.60 | 0.00 | PASS |
| Monthly | 2022-12 | IMPS participating banks | 684 | 684 | 0 | PASS |
| Monthly | 2022-12 | IMPS transactions per bank | 710,292.40 | 710,292.40 | 0.00 | PASS |
| Monthly | 2022-12 | UPI participating banks | 382 | 382 | 0 | PASS |
| Monthly | 2022-12 | UPI transactions per bank | 20,496,047.12 | 20,496,047.12 | 0.00 | PASS |
| Monthly | 2023-01 | IMPS participating banks | 694 | 694 | 0 | PASS |
| Monthly | 2023-01 | IMPS transactions per bank | 683,731.99 | 683,731.99 | 0.00 | PASS |
| Monthly | 2023-01 | UPI participating banks | 385 | 385 | 0 | PASS |
| Monthly | 2023-01 | UPI transactions per bank | 20,875,038.96 | 20,875,038.96 | 0.00 | PASS |
| Monthly | 2023-02 | IMPS participating banks | 706 | 706 | 0 | PASS |
| Monthly | 2023-02 | IMPS transactions per bank | 634,305.95 | 634,305.95 | 0.00 | PASS |
| Monthly | 2023-02 | UPI participating banks | 390 | 390 | 0 | PASS |
| Monthly | 2023-02 | UPI transactions per bank | 19,319,897.44 | 19,319,897.44 | 0.00 | PASS |
| Monthly | 2023-03 | IMPS participating banks | 713 | 713 | 0 | PASS |
| Monthly | 2023-03 | IMPS transactions per bank | 697,138.85 | 697,138.85 | 0.00 | PASS |
| Monthly | 2023-03 | UPI participating banks | 399 | 399 | 0 | PASS |
| Monthly | 2023-03 | UPI transactions per bank | 21,767,669.17 | 21,767,669.17 | 0.00 | PASS |
| Monthly | 2023-04 | IMPS participating banks | 717 | 717 | 0 | PASS |
| Monthly | 2023-04 | IMPS transactions per bank | 691,492.33 | 691,492.33 | 0.00 | PASS |
| Monthly | 2023-04 | UPI participating banks | 414 | 414 | 0 | PASS |
| Monthly | 2023-04 | UPI transactions per bank | 21,408,840.58 | 21,408,840.58 | 0.00 | PASS |
| Monthly | 2023-05 | IMPS participating banks | 749 | 749 | 0 | PASS |
| Monthly | 2023-05 | IMPS transactions per bank | 667,530.04 | 667,530.04 | 0.00 | PASS |
| Monthly | 2023-05 | UPI participating banks | 445 | 445 | 0 | PASS |
| Monthly | 2023-05 | UPI transactions per bank | 21,157,730.34 | 21,157,730.34 | 0.00 | PASS |
| Monthly | 2023-06 | IMPS participating banks | 777 | 777 | 0 | PASS |
| Monthly | 2023-06 | IMPS transactions per bank | 602,445.30 | 602,445.30 | 0.00 | PASS |
| Monthly | 2023-06 | UPI participating banks | 458 | 458 | 0 | PASS |
| Monthly | 2023-06 | UPI transactions per bank | 20,382,227.07 | 20,382,227.07 | 0.00 | PASS |
| Monthly | 2023-07 | IMPS participating banks | 788 | 788 | 0 | PASS |
| Monthly | 2023-07 | IMPS transactions per bank | 621,459.39 | 621,459.39 | 0.00 | PASS |
| Monthly | 2023-07 | UPI participating banks | 473 | 473 | 0 | PASS |
| Monthly | 2023-07 | UPI transactions per bank | 21,066,828.75 | 21,066,828.75 | 0.00 | PASS |
| Monthly | 2023-08 | IMPS participating banks | 797 | 797 | 0 | PASS |
| Monthly | 2023-08 | IMPS transactions per bank | 613,751.57 | 613,751.57 | 0.00 | PASS |
| Monthly | 2023-08 | UPI participating banks | 484 | 484 | 0 | PASS |
| Monthly | 2023-08 | UPI transactions per bank | 21,871,942.15 | 21,871,942.15 | 0.00 | PASS |
| Monthly | 2023-09 | IMPS participating banks | 807 | 807 | 0 | PASS |
| Monthly | 2023-09 | IMPS transactions per bank | 585,997.52 | 585,997.52 | 0.00 | PASS |
| Monthly | 2023-09 | UPI participating banks | 492 | 492 | 0 | PASS |
| Monthly | 2023-09 | UPI transactions per bank | 21,454,654.47 | 21,454,654.47 | 0.00 | PASS |
| Monthly | 2023-10 | IMPS participating banks | 816 | 816 | 0 | PASS |
| Monthly | 2023-10 | IMPS transactions per bank | 604,019.61 | 604,019.61 | 0.00 | PASS |
| Monthly | 2023-10 | UPI participating banks | 505 | 505 | 0 | PASS |
| Monthly | 2023-10 | UPI transactions per bank | 22,591,663.37 | 22,591,663.37 | 0.00 | PASS |
| Monthly | 2023-11 | IMPS participating banks | 821 | 821 | 0 | PASS |
| Monthly | 2023-11 | IMPS transactions per bank | 575,371.50 | 575,371.50 | 0.00 | PASS |
| Monthly | 2023-11 | UPI participating banks | 516 | 516 | 0 | PASS |
| Monthly | 2023-11 | UPI transactions per bank | 21,773,817.83 | 21,773,817.83 | 0.00 | PASS |
| Monthly | 2023-12 | IMPS participating banks | 827 | 827 | 0 | PASS |
| Monthly | 2023-12 | IMPS transactions per bank | 603,131.80 | 603,131.80 | 0.00 | PASS |
| Monthly | 2023-12 | UPI participating banks | 522 | 522 | 0 | PASS |
| Monthly | 2023-12 | UPI transactions per bank | 23,027,260.54 | 23,027,260.54 | 0.00 | PASS |
| Monthly | 2024-01 | IMPS participating banks | 845 | 845 | 0 | PASS |
| Monthly | 2024-01 | IMPS transactions per bank | 602,118.34 | 602,118.34 | 0.00 | PASS |
| Monthly | 2024-01 | UPI participating banks | 550 | 550 | 0 | PASS |
| Monthly | 2024-01 | UPI transactions per bank | 22,187,309.09 | 22,187,309.09 | 0.00 | PASS |
| Monthly | 2024-02 | IMPS participating banks | 856 | 856 | 0 | PASS |
| Monthly | 2024-02 | IMPS transactions per bank | 624,567.76 | 624,567.76 | 0.00 | PASS |
| Monthly | 2024-02 | UPI participating banks | 560 | 560 | 0 | PASS |
| Monthly | 2024-02 | UPI transactions per bank | 21,611,910.71 | 21,611,910.71 | 0.00 | PASS |
| Monthly | 2024-03 | IMPS participating banks | 867 | 867 | 0 | PASS |
| Monthly | 2024-03 | IMPS transactions per bank | 669,711.65 | 669,711.65 | 0.00 | PASS |
| Monthly | 2024-03 | UPI participating banks | 572 | 572 | 0 | PASS |
| Monthly | 2024-03 | UPI transactions per bank | 23,496,503.50 | 23,496,503.50 | 0.00 | PASS |
| Monthly | 2024-04 | IMPS participating banks | 871 | 871 | 0 | PASS |
| Monthly | 2024-04 | IMPS transactions per bank | 631,871.41 | 631,871.41 | 0.00 | PASS |
| Monthly | 2024-04 | UPI participating banks | 583 | 583 | 0 | PASS |
| Monthly | 2024-04 | UPI transactions per bank | 22,819,879.93 | 22,819,879.93 | 0.00 | PASS |
| Monthly | 2024-05 | IMPS participating banks | 875 | 875 | 0 | PASS |
| Monthly | 2024-05 | IMPS transactions per bank | 637,371.43 | 637,371.43 | 0.00 | PASS |
| Monthly | 2024-05 | UPI participating banks | 598 | 598 | 0 | PASS |
| Monthly | 2024-05 | UPI transactions per bank | 23,471,304.35 | 23,471,304.35 | 0.00 | PASS |
| Monthly | 2024-06 | IMPS participating banks | 886 | 886 | 0 | PASS |
| Monthly | 2024-06 | IMPS transactions per bank | 583,239.28 | 583,239.28 | 0.00 | PASS |
| Monthly | 2024-06 | UPI participating banks | 602 | 602 | 0 | PASS |
| Monthly | 2024-06 | UPI transactions per bank | 23,065,016.61 | 23,065,016.61 | 0.00 | PASS |
| Monthly | 2024-07 | IMPS participating banks | 888 | 888 | 0 | PASS |
| Monthly | 2024-07 | IMPS transactions per bank | 552,117.12 | 552,117.12 | 0.00 | PASS |
| Monthly | 2024-07 | UPI participating banks | 605 | 605 | 0 | PASS |
| Monthly | 2024-07 | UPI transactions per bank | 23,860,413.22 | 23,860,413.22 | 0.00 | PASS |
| Monthly | 2024-08 | IMPS participating banks | 892 | 892 | 0 | PASS |
| Monthly | 2024-08 | IMPS transactions per bank | 508,217.49 | 508,217.49 | 0.00 | PASS |
| Monthly | 2024-08 | UPI participating banks | 608 | 608 | 0 | PASS |
| Monthly | 2024-08 | UPI transactions per bank | 24,610,279.61 | 24,610,279.61 | 0.00 | PASS |
| Monthly | 2024-09 | IMPS participating banks | 902 | 902 | 0 | PASS |
| Monthly | 2024-09 | IMPS transactions per bank | 476,640.80 | 476,640.80 | 0.00 | PASS |
| Monthly | 2024-09 | UPI participating banks | 622 | 622 | 0 | PASS |
| Monthly | 2024-09 | UPI transactions per bank | 24,182,877.81 | 24,182,877.81 | 0.00 | PASS |
| Monthly | 2024-10 | IMPS participating banks | 909 | 909 | 0 | PASS |
| Monthly | 2024-10 | IMPS transactions per bank | 513,553.36 | 513,553.36 | 0.00 | PASS |
| Monthly | 2024-10 | UPI participating banks | 632 | 632 | 0 | PASS |
| Monthly | 2024-10 | UPI transactions per bank | 26,242,041.14 | 26,242,041.14 | 0.00 | PASS |
| Monthly | 2024-11 | IMPS participating banks | 912 | 912 | 0 | PASS |
| Monthly | 2024-11 | IMPS transactions per bank | 447,280.70 | 447,280.70 | 0.00 | PASS |
| Monthly | 2024-11 | UPI participating banks | 637 | 637 | 0 | PASS |
| Monthly | 2024-11 | UPI transactions per bank | 24,304,583.99 | 24,304,583.99 | 0.00 | PASS |
| Monthly | 2024-12 | IMPS participating banks | 919 | 919 | 0 | PASS |
| Monthly | 2024-12 | IMPS transactions per bank | 480,043.53 | 480,043.53 | 0.00 | PASS |
| Monthly | 2024-12 | UPI participating banks | 641 | 641 | 0 | PASS |
| Monthly | 2024-12 | UPI transactions per bank | 26,099,859.59 | 26,099,859.59 | 0.00 | PASS |
| Monthly | 2025-01 | IMPS participating banks | 936 | 936 | 0 | PASS |
| Monthly | 2025-01 | IMPS transactions per bank | 474,594.02 | 474,594.02 | 0.00 | PASS |
| Monthly | 2025-01 | UPI participating banks | 647 | 647 | 0 | PASS |
| Monthly | 2025-01 | UPI transactions per bank | 26,268,933.54 | 26,268,933.54 | 0.00 | PASS |
| Monthly | 2025-02 | IMPS participating banks | 937 | 937 | 0 | PASS |
| Monthly | 2025-02 | IMPS transactions per bank | 432,049.09 | 432,049.09 | 0.00 | PASS |
| Monthly | 2025-02 | UPI participating banks | 653 | 653 | 0 | PASS |
| Monthly | 2025-02 | UPI transactions per bank | 24,664,915.77 | 24,664,915.77 | 0.00 | PASS |
| Monthly | 2025-03 | IMPS participating banks | 945 | 945 | 0 | PASS |
| Monthly | 2025-03 | IMPS transactions per bank | 488,507.94 | 488,507.94 | 0.00 | PASS |
| Monthly | 2025-03 | UPI participating banks | 661 | 661 | 0 | PASS |
| Monthly | 2025-03 | UPI transactions per bank | 27,687,609.68 | 27,687,609.68 | 0.00 | PASS |
| Monthly | 2025-04 | IMPS participating banks | 947 | 947 | 0 | PASS |
| Monthly | 2025-04 | IMPS transactions per bank | 474,392.82 | 474,392.82 | 0.00 | PASS |
| Monthly | 2025-04 | UPI participating banks | 668 | 668 | 0 | PASS |
| Monthly | 2025-04 | UPI transactions per bank | 26,786,556.89 | 26,786,556.89 | 0.00 | PASS |
| Monthly | 2025-05 | IMPS participating banks | 954 | 954 | 0 | PASS |
| Monthly | 2025-05 | IMPS transactions per bank | 486,016.77 | 486,016.77 | 0.00 | PASS |
| Monthly | 2025-05 | UPI participating banks | 673 | 673 | 0 | PASS |
| Monthly | 2025-05 | UPI transactions per bank | 27,752,540.86 | 27,752,540.86 | 0.00 | PASS |
| Monthly | 2025-06 | IMPS participating banks | 958 | 958 | 0 | PASS |
| Monthly | 2025-06 | IMPS transactions per bank | 467,745.30 | 467,745.30 | 0.00 | PASS |
| Monthly | 2025-06 | UPI participating banks | 675 | 675 | 0 | PASS |
| Monthly | 2025-06 | UPI transactions per bank | 27,251,866.67 | 27,251,866.67 | 0.00 | PASS |
| Monthly | 2025-07 | IMPS participating banks | 965 | 965 | 0 | PASS |
| Monthly | 2025-07 | IMPS transactions per bank | 499,678.76 | 499,678.76 | 0.00 | PASS |
| Monthly | 2025-07 | UPI participating banks | 684 | 684 | 0 | PASS |
| Monthly | 2025-07 | UPI transactions per bank | 28,461,915.20 | 28,461,915.20 | 0.00 | PASS |
| Monthly | 2025-08 | IMPS participating banks | 969 | 969 | 0 | PASS |
| Monthly | 2025-08 | IMPS transactions per bank | 492,528.38 | 492,528.38 | 0.00 | PASS |
| Monthly | 2025-08 | UPI participating banks | 688 | 688 | 0 | PASS |
| Monthly | 2025-08 | UPI transactions per bank | 29,081,845.93 | 29,081,845.93 | 0.00 | PASS |
| Monthly | 2025-09 | IMPS participating banks | 963 | 963 | 0 | PASS |
| Monthly | 2025-09 | IMPS transactions per bank | 409,532.71 | 409,532.71 | 0.00 | PASS |
| Monthly | 2025-09 | UPI participating banks | 686 | 686 | 0 | PASS |
| Monthly | 2025-09 | UPI transactions per bank | 28,620,160.35 | 28,620,160.35 | 0.00 | PASS |
| Monthly | 2025-10 | IMPS participating banks | 960 | 960 | 0 | PASS |
| Monthly | 2025-10 | IMPS transactions per bank | 420,406.25 | 420,406.25 | 0.00 | PASS |
| Monthly | 2025-10 | UPI participating banks | 683 | 683 | 0 | PASS |
| Monthly | 2025-10 | UPI transactions per bank | 30,308,814.06 | 30,308,814.06 | 0.00 | PASS |
| Monthly | 2025-11 | IMPS participating banks | 959 | 959 | 0 | PASS |
| Monthly | 2025-11 | IMPS transactions per bank | 384,702.82 | 384,702.82 | 0.00 | PASS |
| Monthly | 2025-11 | UPI participating banks | 684 | 684 | 0 | PASS |
| Monthly | 2025-11 | UPI transactions per bank | 29,922,485.38 | 29,922,485.38 | 0.00 | PASS |
| Monthly | 2025-12 | IMPS participating banks | 962 | 962 | 0 | PASS |
| Monthly | 2025-12 | IMPS transactions per bank | 394,948.02 | 394,948.02 | 0.00 | PASS |
| Monthly | 2025-12 | UPI participating banks | 685 | 685 | 0 | PASS |
| Monthly | 2025-12 | UPI transactions per bank | 31,583,459.85 | 31,583,459.85 | 0.00 | PASS |
| Monthly | 2026-01 | IMPS participating banks | 962 | 962 | 0 | PASS |
| Monthly | 2026-01 | IMPS transactions per bank | 388,804.57 | 388,804.57 | 0.00 | PASS |
| Monthly | 2026-01 | UPI participating banks | 691 | 691 | 0 | PASS |
| Monthly | 2026-01 | UPI transactions per bank | 31,408,740.96 | 31,408,740.96 | 0.00 | PASS |
| Monthly | 2026-02 | IMPS participating banks | 967 | 967 | 0 | PASS |
| Monthly | 2026-02 | IMPS transactions per bank | 347,559.46 | 347,559.46 | 0.00 | PASS |
| Monthly | 2026-02 | UPI participating banks | 694 | 694 | 0 | PASS |
| Monthly | 2026-02 | UPI transactions per bank | 29,386,426.51 | 29,386,426.51 | 0.00 | PASS |
| Monthly | 2026-03 | IMPS participating banks | 971 | 971 | 0 | PASS |
| Monthly | 2026-03 | IMPS transactions per bank | 376,601.44 | 376,601.44 | 0.00 | PASS |
| Monthly | 2026-03 | UPI participating banks | 705 | 705 | 0 | PASS |
| Monthly | 2026-03 | UPI transactions per bank | 32,115,049.65 | 32,115,049.65 | 0.00 | PASS |
| Monthly | 2021-04 | UPI QR index (April 2021 = 100) | 100.00 | 100.00 | 0.00 | PASS |
| Monthly | 2021-04 | POS index (April 2021 = 100) | 100.00 | 100.00 | 0.00 | PASS |
| Monthly | 2021-04 | Bharat QR @ index (April 2021 = 100) | 100.00 | 100.00 | 0.00 | PASS |
| Monthly | 2021-05 | UPI QR index (April 2021 = 100) | 101.23 | 101.23 | 0.00 | PASS |
| Monthly | 2021-05 | POS index (April 2021 = 100) | 99.90 | 99.90 | 0.00 | PASS |
| Monthly | 2021-05 | Bharat QR @ index (April 2021 = 100) | 99.85 | 99.85 | 0.00 | PASS |
| Monthly | 2021-06 | UPI QR index (April 2021 = 100) | 104.97 | 104.97 | 0.00 | PASS |
| Monthly | 2021-06 | POS index (April 2021 = 100) | 101.51 | 101.51 | 0.00 | PASS |
| Monthly | 2021-06 | Bharat QR @ index (April 2021 = 100) | 101.37 | 101.37 | 0.00 | PASS |
| Monthly | 2021-07 | UPI QR index (April 2021 = 100) | 110.29 | 110.29 | 0.00 | PASS |
| Monthly | 2021-07 | POS index (April 2021 = 100) | 101.83 | 101.83 | 0.00 | PASS |
| Monthly | 2021-07 | Bharat QR @ index (April 2021 = 100) | 105.54 | 105.54 | 0.00 | PASS |
| Monthly | 2021-08 | UPI QR index (April 2021 = 100) | 116.75 | 116.75 | 0.00 | PASS |
| Monthly | 2021-08 | POS index (April 2021 = 100) | 106.44 | 106.44 | 0.00 | PASS |
| Monthly | 2021-08 | Bharat QR @ index (April 2021 = 100) | 108.04 | 108.04 | 0.00 | PASS |
| Monthly | 2021-09 | UPI QR index (April 2021 = 100) | 123.21 | 123.21 | 0.00 | PASS |
| Monthly | 2021-09 | POS index (April 2021 = 100) | 109.99 | 109.99 | 0.00 | PASS |
| Monthly | 2021-09 | Bharat QR @ index (April 2021 = 100) | 108.59 | 108.59 | 0.00 | PASS |
| Monthly | 2021-10 | UPI QR index (April 2021 = 100) | 131.37 | 131.37 | 0.00 | PASS |
| Monthly | 2021-10 | POS index (April 2021 = 100) | 113.93 | 113.93 | 0.00 | PASS |
| Monthly | 2021-10 | Bharat QR @ index (April 2021 = 100) | 110.10 | 110.10 | 0.00 | PASS |
| Monthly | 2021-11 | UPI QR index (April 2021 = 100) | 140.40 | 140.40 | 0.00 | PASS |
| Monthly | 2021-11 | POS index (April 2021 = 100) | 116.96 | 116.96 | 0.00 | PASS |
| Monthly | 2021-11 | Bharat QR @ index (April 2021 = 100) | 112.74 | 112.74 | 0.00 | PASS |
| Monthly | 2021-12 | UPI QR index (April 2021 = 100) | 147.22 | 147.22 | 0.00 | PASS |
| Monthly | 2021-12 | POS index (April 2021 = 100) | 121.52 | 121.52 | 0.00 | PASS |
| Monthly | 2021-12 | Bharat QR @ index (April 2021 = 100) | 115.37 | 115.37 | 0.00 | PASS |
| Monthly | 2022-01 | UPI QR index (April 2021 = 100) | 155.50 | 155.50 | 0.00 | PASS |
| Monthly | 2022-01 | POS index (April 2021 = 100) | 124.21 | 124.21 | 0.00 | PASS |
| Monthly | 2022-01 | Bharat QR @ index (April 2021 = 100) | 116.60 | 116.60 | 0.00 | PASS |
| Monthly | 2022-02 | UPI QR index (April 2021 = 100) | 163.59 | 163.59 | 0.00 | PASS |
| Monthly | 2022-02 | POS index (April 2021 = 100) | 128.93 | 128.93 | 0.00 | PASS |
| Monthly | 2022-02 | Bharat QR @ index (April 2021 = 100) | 119.84 | 119.84 | 0.00 | PASS |
| Monthly | 2022-03 | UPI QR index (April 2021 = 100) | 176.59 | 176.59 | 0.00 | PASS |
| Monthly | 2022-03 | POS index (April 2021 = 100) | 134.15 | 134.15 | 0.00 | PASS |
| Monthly | 2022-03 | Bharat QR @ index (April 2021 = 100) | 123.43 | 123.43 | 0.00 | PASS |
| Monthly | 2022-04 | UPI QR index (April 2021 = 100) | 184.75 | 184.75 | 0.00 | PASS |
| Monthly | 2022-04 | POS index (April 2021 = 100) | 135.39 | 135.39 | 0.00 | PASS |
| Monthly | 2022-04 | Bharat QR @ index (April 2021 = 100) | 101.54 | 101.54 | 0.00 | PASS |
| Monthly | 2022-05 | UPI QR index (April 2021 = 100) | 192.21 | 192.21 | 0.00 | PASS |
| Monthly | 2022-05 | POS index (April 2021 = 100) | 136.34 | 136.34 | 0.00 | PASS |
| Monthly | 2022-05 | Bharat QR @ index (April 2021 = 100) | 102.73 | 102.73 | 0.00 | PASS |
| Monthly | 2022-06 | UPI QR index (April 2021 = 100) | 199.65 | 199.65 | 0.00 | PASS |
| Monthly | 2022-06 | POS index (April 2021 = 100) | 145.66 | 145.66 | 0.00 | PASS |
| Monthly | 2022-06 | Bharat QR @ index (April 2021 = 100) | 106.27 | 106.27 | 0.00 | PASS |
| Monthly | 2022-07 | UPI QR index (April 2021 = 100) | 205.79 | 205.79 | 0.00 | PASS |
| Monthly | 2022-07 | POS index (April 2021 = 100) | 150.72 | 150.72 | 0.00 | PASS |
| Monthly | 2022-07 | Bharat QR @ index (April 2021 = 100) | 112.24 | 112.24 | 0.00 | PASS |
| Monthly | 2022-08 | UPI QR index (April 2021 = 100) | 213.92 | 213.92 | 0.00 | PASS |
| Monthly | 2022-08 | POS index (April 2021 = 100) | 155.98 | 155.98 | 0.00 | PASS |
| Monthly | 2022-08 | Bharat QR @ index (April 2021 = 100) | 117.90 | 117.90 | 0.00 | PASS |
| Monthly | 2022-09 | UPI QR index (April 2021 = 100) | 221.26 | 221.26 | 0.00 | PASS |
| Monthly | 2022-09 | POS index (April 2021 = 100) | 155.48 | 155.48 | 0.00 | PASS |
| Monthly | 2022-09 | Bharat QR @ index (April 2021 = 100) | 120.76 | 120.76 | 0.00 | PASS |
| Monthly | 2022-10 | UPI QR index (April 2021 = 100) | 230.35 | 230.35 | 0.00 | PASS |
| Monthly | 2022-10 | POS index (April 2021 = 100) | 159.37 | 159.37 | 0.00 | PASS |
| Monthly | 2022-10 | Bharat QR @ index (April 2021 = 100) | 117.15 | 117.15 | 0.00 | PASS |
| Monthly | 2022-11 | UPI QR index (April 2021 = 100) | 235.42 | 235.42 | 0.00 | PASS |
| Monthly | 2022-11 | POS index (April 2021 = 100) | 162.48 | 162.48 | 0.00 | PASS |
| Monthly | 2022-11 | Bharat QR @ index (April 2021 = 100) | 119.78 | 119.78 | 0.00 | PASS |
| Monthly | 2022-12 | UPI QR index (April 2021 = 100) | 241.45 | 241.45 | 0.00 | PASS |
| Monthly | 2022-12 | POS index (April 2021 = 100) | 166.86 | 166.86 | 0.00 | PASS |
| Monthly | 2022-12 | Bharat QR @ index (April 2021 = 100) | 123.10 | 123.10 | 0.00 | PASS |
| Monthly | 2023-01 | UPI QR index (April 2021 = 100) | 249.68 | 249.68 | 0.00 | PASS |
| Monthly | 2023-01 | POS index (April 2021 = 100) | 169.23 | 169.23 | 0.00 | PASS |
| Monthly | 2023-01 | Bharat QR @ index (April 2021 = 100) | 125.56 | 125.56 | 0.00 | PASS |
| Monthly | 2023-02 | UPI QR index (April 2021 = 100) | 255.67 | 255.67 | 0.00 | PASS |
| Monthly | 2023-02 | POS index (April 2021 = 100) | 171.46 | 171.46 | 0.00 | PASS |
| Monthly | 2023-02 | Bharat QR @ index (April 2021 = 100) | 129.65 | 129.65 | 0.00 | PASS |
| Monthly | 2023-03 | UPI QR index (April 2021 = 100) | 262.09 | 262.09 | 0.00 | PASS |
| Monthly | 2023-03 | POS index (April 2021 = 100) | 172.15 | 172.15 | 0.00 | PASS |
| Monthly | 2023-03 | Bharat QR @ index (April 2021 = 100) | 133.62 | 133.62 | 0.00 | PASS |
| Monthly | 2023-04 | UPI QR index (April 2021 = 100) | 266.73 | 266.73 | 0.00 | PASS |
| Monthly | 2023-04 | POS index (April 2021 = 100) | 173.21 | 173.21 | 0.00 | PASS |
| Monthly | 2023-04 | Bharat QR @ index (April 2021 = 100) | 134.94 | 134.94 | 0.00 | PASS |
| Monthly | 2023-05 | UPI QR index (April 2021 = 100) | 272.71 | 272.71 | 0.00 | PASS |
| Monthly | 2023-05 | POS index (April 2021 = 100) | 175.94 | 175.94 | 0.00 | PASS |
| Monthly | 2023-05 | Bharat QR @ index (April 2021 = 100) | 137.67 | 137.67 | 0.00 | PASS |
| Monthly | 2023-06 | UPI QR index (April 2021 = 100) | 278.08 | 278.08 | 0.00 | PASS |
| Monthly | 2023-06 | POS index (April 2021 = 100) | 178.88 | 178.88 | 0.00 | PASS |
| Monthly | 2023-06 | Bharat QR @ index (April 2021 = 100) | 141.22 | 141.22 | 0.00 | PASS |
| Monthly | 2023-07 | UPI QR index (April 2021 = 100) | 286.99 | 286.99 | 0.00 | PASS |
| Monthly | 2023-07 | POS index (April 2021 = 100) | 179.52 | 179.52 | 0.00 | PASS |
| Monthly | 2023-07 | Bharat QR @ index (April 2021 = 100) | 144.13 | 144.13 | 0.00 | PASS |
| Monthly | 2023-08 | UPI QR index (April 2021 = 100) | 294.59 | 294.59 | 0.00 | PASS |
| Monthly | 2023-08 | POS index (April 2021 = 100) | 182.26 | 182.26 | 0.00 | PASS |
| Monthly | 2023-08 | Bharat QR @ index (April 2021 = 100) | 146.46 | 146.46 | 0.00 | PASS |
| Monthly | 2023-09 | UPI QR index (April 2021 = 100) | 301.58 | 301.58 | 0.00 | PASS |
| Monthly | 2023-09 | POS index (April 2021 = 100) | 183.51 | 183.51 | 0.00 | PASS |
| Monthly | 2023-09 | Bharat QR @ index (April 2021 = 100) | 148.50 | 148.50 | 0.00 | PASS |
| Monthly | 2023-10 | UPI QR index (April 2021 = 100) | 308.45 | 308.45 | 0.00 | PASS |
| Monthly | 2023-10 | POS index (April 2021 = 100) | 184.50 | 184.50 | 0.00 | PASS |
| Monthly | 2023-10 | Bharat QR @ index (April 2021 = 100) | 148.33 | 148.33 | 0.00 | PASS |
| Monthly | 2023-11 | UPI QR index (April 2021 = 100) | 315.62 | 315.62 | 0.00 | PASS |
| Monthly | 2023-11 | POS index (April 2021 = 100) | 186.36 | 186.36 | 0.00 | PASS |
| Monthly | 2023-11 | Bharat QR @ index (April 2021 = 100) | 145.83 | 145.83 | 0.00 | PASS |
| Monthly | 2023-12 | UPI QR index (April 2021 = 100) | 324.14 | 324.14 | 0.00 | PASS |
| Monthly | 2023-12 | POS index (April 2021 = 100) | 189.35 | 189.35 | 0.00 | PASS |
| Monthly | 2023-12 | Bharat QR @ index (April 2021 = 100) | 147.89 | 147.89 | 0.00 | PASS |
| Monthly | 2024-01 | UPI QR index (April 2021 = 100) | 328.55 | 328.55 | 0.00 | PASS |
| Monthly | 2024-01 | POS index (April 2021 = 100) | 189.92 | 189.92 | 0.00 | PASS |
| Monthly | 2024-01 | Bharat QR @ index (April 2021 = 100) | 149.05 | 149.05 | 0.00 | PASS |
| Monthly | 2024-02 | UPI QR index (April 2021 = 100) | 344.70 | 344.70 | 0.00 | PASS |
| Monthly | 2024-02 | POS index (April 2021 = 100) | 193.89 | 193.89 | 0.00 | PASS |
| Monthly | 2024-02 | Bharat QR @ index (April 2021 = 100) | 152.67 | 152.67 | 0.00 | PASS |
| Monthly | 2024-03 | UPI QR index (April 2021 = 100) | 351.15 | 351.15 | 0.00 | PASS |
| Monthly | 2024-03 | POS index (April 2021 = 100) | 196.76 | 196.76 | 0.00 | PASS |
| Monthly | 2024-03 | Bharat QR @ index (April 2021 = 100) | 155.17 | 155.17 | 0.00 | PASS |
| Monthly | 2024-04 | UPI QR index (April 2021 = 100) | 572.20 | 572.20 | 0.00 | PASS |
| Monthly | 2024-04 | POS index (April 2021 = 100) | 195.34 | 195.34 | 0.00 | PASS |
| Monthly | 2024-04 | Bharat QR @ index (April 2021 = 100) | 150.76 | 150.76 | 0.00 | PASS |
| Monthly | 2024-05 | UPI QR index (April 2021 = 100) | 581.77 | 581.77 | 0.00 | PASS |
| Monthly | 2024-05 | POS index (April 2021 = 100) | 194.58 | 194.58 | 0.00 | PASS |
| Monthly | 2024-05 | Bharat QR @ index (April 2021 = 100) | 151.95 | 151.95 | 0.00 | PASS |
| Monthly | 2024-06 | UPI QR index (April 2021 = 100) | 589.88 | 589.88 | 0.00 | PASS |
| Monthly | 2024-06 | POS index (April 2021 = 100) | 198.18 | 198.18 | 0.00 | PASS |
| Monthly | 2024-06 | Bharat QR @ index (April 2021 = 100) | 153.04 | 153.04 | 0.00 | PASS |
| Monthly | 2024-07 | UPI QR index (April 2021 = 100) | 598.16 | 598.16 | 0.00 | PASS |
| Monthly | 2024-07 | POS index (April 2021 = 100) | 198.28 | 198.28 | 0.00 | PASS |
| Monthly | 2024-07 | Bharat QR @ index (April 2021 = 100) | 153.60 | 153.60 | 0.00 | PASS |
| Monthly | 2024-08 | UPI QR index (April 2021 = 100) | 604.48 | 604.48 | 0.00 | PASS |
| Monthly | 2024-08 | POS index (April 2021 = 100) | 205.55 | 205.55 | 0.00 | PASS |
| Monthly | 2024-08 | Bharat QR @ index (April 2021 = 100) | 158.81 | 158.81 | 0.00 | PASS |
| Monthly | 2024-09 | UPI QR index (April 2021 = 100) | 620.62 | 620.62 | 0.00 | PASS |
| Monthly | 2024-09 | POS index (April 2021 = 100) | 206.48 | 206.48 | 0.00 | PASS |
| Monthly | 2024-09 | Bharat QR @ index (April 2021 = 100) | 159.29 | 159.29 | 0.00 | PASS |
| Monthly | 2024-10 | UPI QR index (April 2021 = 100) | 630.61 | 630.61 | 0.00 | PASS |
| Monthly | 2024-10 | POS index (April 2021 = 100) | 210.16 | 210.16 | 0.00 | PASS |
| Monthly | 2024-10 | Bharat QR @ index (April 2021 = 100) | 159.66 | 159.66 | 0.00 | PASS |
| Monthly | 2024-11 | UPI QR index (April 2021 = 100) | 640.05 | 640.05 | 0.00 | PASS |
| Monthly | 2024-11 | POS index (April 2021 = 100) | 214.18 | 214.18 | 0.00 | PASS |
| Monthly | 2024-11 | Bharat QR @ index (April 2021 = 100) | 157.89 | 157.89 | 0.00 | PASS |
| Monthly | 2024-12 | UPI QR index (April 2021 = 100) | 647.66 | 647.66 | 0.00 | PASS |
| Monthly | 2024-12 | POS index (April 2021 = 100) | 221.02 | 221.02 | 0.00 | PASS |
| Monthly | 2024-12 | Bharat QR @ index (April 2021 = 100) | 158.46 | 158.46 | 0.00 | PASS |
| Monthly | 2025-01 | UPI QR index (April 2021 = 100) | 654.44 | 654.44 | 0.00 | PASS |
| Monthly | 2025-01 | POS index (April 2021 = 100) | 228.80 | 228.80 | 0.00 | PASS |
| Monthly | 2025-01 | Bharat QR @ index (April 2021 = 100) | 159.96 | 159.96 | 0.00 | PASS |
| Monthly | 2025-02 | UPI QR index (April 2021 = 100) | 664.18 | 664.18 | 0.00 | PASS |
| Monthly | 2025-02 | POS index (April 2021 = 100) | 236.87 | 236.87 | 0.00 | PASS |
| Monthly | 2025-02 | Bharat QR @ index (April 2021 = 100) | 162.57 | 162.57 | 0.00 | PASS |
| Monthly | 2025-03 | UPI QR index (April 2021 = 100) | 672.60 | 672.60 | 0.00 | PASS |
| Monthly | 2025-03 | POS index (April 2021 = 100) | 245.28 | 245.28 | 0.00 | PASS |
| Monthly | 2025-03 | Bharat QR @ index (April 2021 = 100) | 166.78 | 166.78 | 0.00 | PASS |
| Monthly | 2025-04 | UPI QR index (April 2021 = 100) | 677.25 | 677.25 | 0.00 | PASS |
| Monthly | 2025-04 | POS index (April 2021 = 100) | 249.55 | 249.55 | 0.00 | PASS |
| Monthly | 2025-04 | Bharat QR @ index (April 2021 = 100) | 165.95 | 165.95 | 0.00 | PASS |
| Monthly | 2025-05 | UPI QR index (April 2021 = 100) | 684.76 | 684.76 | 0.00 | PASS |
| Monthly | 2025-05 | POS index (April 2021 = 100) | 256.13 | 256.13 | 0.00 | PASS |
| Monthly | 2025-05 | Bharat QR @ index (April 2021 = 100) | 165.43 | 165.43 | 0.00 | PASS |
| Monthly | 2025-06 | UPI QR index (April 2021 = 100) | 693.38 | 693.38 | 0.00 | PASS |
| Monthly | 2025-06 | POS index (April 2021 = 100) | 260.59 | 260.59 | 0.00 | PASS |
| Monthly | 2025-06 | Bharat QR @ index (April 2021 = 100) | 166.86 | 166.86 | 0.00 | PASS |
| Monthly | 2025-07 | UPI QR index (April 2021 = 100) | 703.47 | 703.47 | 0.00 | PASS |
| Monthly | 2025-07 | POS index (April 2021 = 100) | 263.47 | 263.47 | 0.00 | PASS |
| Monthly | 2025-07 | Bharat QR @ index (April 2021 = 100) | 165.45 | 165.45 | 0.00 | PASS |
| Monthly | 2025-08 | UPI QR index (April 2021 = 100) | 713.40 | 713.40 | 0.00 | PASS |
| Monthly | 2025-08 | POS index (April 2021 = 100) | 264.61 | 264.61 | 0.00 | PASS |
| Monthly | 2025-08 | Bharat QR @ index (April 2021 = 100) | 163.78 | 163.78 | 0.00 | PASS |
| Monthly | 2025-09 | UPI QR index (April 2021 = 100) | 724.88 | 724.88 | 0.00 | PASS |
| Monthly | 2025-09 | POS index (April 2021 = 100) | 267.96 | 267.96 | 0.00 | PASS |
| Monthly | 2025-09 | Bharat QR @ index (April 2021 = 100) | 151.33 | 151.33 | 0.00 | PASS |
| Monthly | 2025-10 | UPI QR index (April 2021 = 100) | 733.53 | 733.53 | 0.00 | PASS |
| Monthly | 2025-10 | POS index (April 2021 = 100) | 272.21 | 272.21 | 0.00 | PASS |
| Monthly | 2025-10 | Bharat QR @ index (April 2021 = 100) | 150.78 | 150.78 | 0.00 | PASS |
| Monthly | 2025-11 | UPI QR index (April 2021 = 100) | 744.44 | 744.44 | 0.00 | PASS |
| Monthly | 2025-11 | POS index (April 2021 = 100) | 248.71 | 248.71 | 0.00 | PASS |
| Monthly | 2025-11 | Bharat QR @ index (April 2021 = 100) | 147.78 | 147.78 | 0.00 | PASS |
| Monthly | 2025-12 | UPI QR index (April 2021 = 100) | 747.67 | 747.67 | 0.00 | PASS |
| Monthly | 2025-12 | POS index (April 2021 = 100) | 253.60 | 253.60 | 0.00 | PASS |
| Monthly | 2025-12 | Bharat QR @ index (April 2021 = 100) | 146.23 | 146.23 | 0.00 | PASS |
| Monthly | 2026-01 | UPI QR index (April 2021 = 100) | 754.85 | 754.85 | 0.00 | PASS |
| Monthly | 2026-01 | POS index (April 2021 = 100) | 255.16 | 255.16 | 0.00 | PASS |
| Monthly | 2026-01 | Bharat QR @ index (April 2021 = 100) | 145.08 | 145.08 | 0.00 | PASS |
| Monthly | 2026-02 | UPI QR index (April 2021 = 100) | 771.02 | 771.02 | 0.00 | PASS |
| Monthly | 2026-02 | POS index (April 2021 = 100) | 257.80 | 257.80 | 0.00 | PASS |
| Monthly | 2026-02 | Bharat QR @ index (April 2021 = 100) | 146.41 | 146.41 | 0.00 | PASS |
| Monthly | 2026-03 | UPI QR index (April 2021 = 100) | 778.19 | 778.19 | 0.00 | PASS |
| Monthly | 2026-03 | POS index (April 2021 = 100) | 260.11 | 260.11 | 0.00 | PASS |
| Monthly | 2026-03 | Bharat QR @ index (April 2021 = 100) | 139.85 | 139.85 | 0.00 | PASS |
| KPI | FULL | UPI participating banks | 705 | 705 | 0 | PASS |
| KPI | FULL | IMPS participating banks | 971 | 971 | 0 | PASS |
| KPI | FULL | ATM/CRM | 253,568 | 253,568 | 0 | PASS |
| KPI | FULL | POS | 11,769,361 | 11,769,361 | 0 | PASS |
| KPI | FULL | UPI QR | 761,217,394 | 761,217,394 | 0 | PASS |
| Matrix | FULL | Credit Cards count (crore) | 11.86 | 11.86 | 0.00 | PASS |
| Matrix | FULL | Credit Cards YoY (%) | 7.96 | 7.96 | 0.00 | PASS |
| Matrix | FULL | Debit Cards count (crore) | 104.48 | 104.48 | 0.00 | PASS |
| Matrix | FULL | Debit Cards YoY (%) | 5.44 | 5.44 | 0.00 | PASS |
| Matrix | FULL | Number of Micro ATMs @ count (lakh) | 13.90 | 13.90 | 0.00 | PASS |
| Matrix | FULL | Number of Micro ATMs @ YoY (%) | -6.21 | -6.21 | 0.00 | PASS |
| Matrix | FULL | Bharat QR @ count (lakh) | 56.33 | 56.33 | 0.00 | PASS |
| Matrix | FULL | Bharat QR @ YoY (%) | -16.15 | -16.15 | 0.00 | PASS |
| Matrix | FULL | Number of PPIs @ count (crore) | 229.93 | 229.93 | 0.00 | PASS |
| Matrix | FULL | Number of PPIs @ YoY (%) | 71.57 | 71.57 | 0.00 | PASS |
| Stock guard | FULL | ATM/CRM YoY (%) | -0.91 | -0.91 | 0.00 | PASS |
| Filter | FULL | UPI transactions per bank (lakh) | 321.15 | 321.15 | 0.00 | PASS |
| Filter | FULL | IMPS transactions per bank (lakh) | 3.77 | 3.77 | 0.00 | PASS |
| Filter | FULL | UPI QR index (April 2021 = 100) | 778.19 | 778.19 | 0.00 | PASS |
| Filter | FULL | POS index (April 2021 = 100) | 260.11 | 260.11 | 0.00 | PASS |
| Filter | FULL | Bharat QR @ index (April 2021 = 100) | 139.85 | 139.85 | 0.00 | PASS |
| Stock guard | FULL | Number of PPIs @ | 2,299,254,371 | 2,299,254,371 | 0 | PASS |
| Stock guard | FULL | Wallets @ | 1,825,341,470 | 1,825,341,470 | 0 | PASS |
| Stock guard | FULL | Cards @ | 473,912,901 | 473,912,901 | 0 | PASS |
| KPI | FY2024-25 | UPI participating banks | 661 | 661 | 0 | PASS |
| KPI | FY2024-25 | IMPS participating banks | 945 | 945 | 0 | PASS |
| KPI | FY2024-25 | ATM/CRM | 255,885 | 255,885 | 0 | PASS |
| KPI | FY2024-25 | POS | 11,098,051 | 11,098,051 | 0 | PASS |
| KPI | FY2024-25 | UPI QR | 657,929,517 | 657,929,517 | 0 | PASS |
| Matrix | FY2024-25 | Credit Cards count (crore) | 10.99 | 10.99 | 0.00 | PASS |
| Matrix | FY2024-25 | Credit Cards YoY (%) | 7.94 | 7.94 | 0.00 | PASS |
| Matrix | FY2024-25 | Debit Cards count (crore) | 99.08 | 99.08 | 0.00 | PASS |
| Matrix | FY2024-25 | Debit Cards YoY (%) | 2.68 | 2.68 | 0.00 | PASS |
| Matrix | FY2024-25 | Number of Micro ATMs @ count (lakh) | 14.82 | 14.82 | 0.00 | PASS |
| Matrix | FY2024-25 | Number of Micro ATMs @ YoY (%) | -15.57 | -15.57 | 0.00 | PASS |
| Matrix | FY2024-25 | Bharat QR @ count (lakh) | 67.18 | 67.18 | 0.00 | PASS |
| Matrix | FY2024-25 | Bharat QR @ YoY (%) | 7.49 | 7.49 | 0.00 | PASS |
| Matrix | FY2024-25 | Number of PPIs @ count (crore) | 134.01 | 134.01 | 0.00 | PASS |
| Matrix | FY2024-25 | Number of PPIs @ YoY (%) | -19.96 | -19.96 | 0.00 | PASS |
| Stock guard | FY2024-25 | ATM/CRM YoY (%) | -0.69 | -0.69 | 0.00 | PASS |
| Filter | FY2024-25 | UPI transactions per bank (lakh) | 276.88 | 276.88 | 0.00 | PASS |
| Filter | FY2024-25 | IMPS transactions per bank (lakh) | 4.89 | 4.89 | 0.00 | PASS |
| Filter | FY2024-25 | UPI QR index (April 2021 = 100) | 672.60 | 672.60 | 0.00 | PASS |
| Filter | FY2024-25 | POS index (April 2021 = 100) | 245.28 | 245.28 | 0.00 | PASS |
| Filter | FY2024-25 | Bharat QR @ index (April 2021 = 100) | 166.78 | 166.78 | 0.00 | PASS |
| Stock guard | FY2024-25 | Number of PPIs @ | 1,340,145,940 | 1,340,145,940 | 0 | PASS |
| Stock guard | FY2024-25 | Wallets @ | 867,843,982 | 867,843,982 | 0 | PASS |
| Stock guard | FY2024-25 | Cards @ | 472,301,958 | 472,301,958 | 0 | PASS |
| KPI | 2024-04 | UPI participating banks | 583 | 583 | 0 | PASS |
| KPI | 2024-04 | IMPS participating banks | 871 | 871 | 0 | PASS |
| KPI | 2024-04 | ATM/CRM | 257,484 | 257,484 | 0 | PASS |
| KPI | 2024-04 | POS | 8,838,746 | 8,838,746 | 0 | PASS |
| KPI | 2024-04 | UPI QR | 559,720,407 | 559,720,407 | 0 | PASS |
| Matrix | 2024-04 | Credit Cards count (crore) | 10.25 | 10.25 | 0.00 | PASS |
| Matrix | 2024-04 | Credit Cards YoY (%) | 18.53 | 18.53 | 0.00 | PASS |
| Matrix | 2024-04 | Debit Cards count (crore) | 95.09 | 95.09 | 0.00 | PASS |
| Matrix | 2024-04 | Debit Cards YoY (%) | -1.66 | -1.66 | 0.00 | PASS |
| Matrix | 2024-04 | Number of Micro ATMs @ count (lakh) | 17.44 | 17.44 | 0.00 | PASS |
| Matrix | 2024-04 | Number of Micro ATMs @ YoY (%) | 22.11 | 22.11 | 0.00 | PASS |
| Matrix | 2024-04 | Bharat QR @ count (lakh) | 60.73 | 60.73 | 0.00 | PASS |
| Matrix | 2024-04 | Bharat QR @ YoY (%) | 11.72 | 11.72 | 0.00 | PASS |
| Matrix | 2024-04 | Number of PPIs @ count (crore) | 147.17 | 147.17 | 0.00 | PASS |
| Matrix | 2024-04 | Number of PPIs @ YoY (%) | -11.27 | -11.27 | 0.00 | PASS |
| Stock guard | 2024-04 | ATM/CRM YoY (%) | 0.86 | 0.86 | 0.00 | PASS |
| Filter | 2024-04 | UPI transactions per bank (lakh) | 228.20 | 228.20 | 0.00 | PASS |
| Filter | 2024-04 | IMPS transactions per bank (lakh) | 6.32 | 6.32 | 0.00 | PASS |
| Filter | 2024-04 | UPI QR index (April 2021 = 100) | 572.20 | 572.20 | 0.00 | PASS |
| Filter | 2024-04 | POS index (April 2021 = 100) | 195.34 | 195.34 | 0.00 | PASS |
| Filter | 2024-04 | Bharat QR @ index (April 2021 = 100) | 150.76 | 150.76 | 0.00 | PASS |
| Stock guard | 2024-04 | Number of PPIs @ | 1,471,682,403 | 1,471,682,403 | 0 | PASS |
| Stock guard | 2024-04 | Wallets @ | 1,129,482,978 | 1,129,482,978 | 0 | PASS |
| Stock guard | 2024-04 | Cards @ | 342,199,425 | 342,199,425 | 0 | PASS |
| KPI | 2021-12 | UPI participating banks | 282 | 282 | 0 | PASS |
| KPI | 2021-12 | IMPS participating banks | 643 | 643 | 0 | PASS |
| KPI | 2021-12 | ATM/CRM | 244,787 | 244,787 | 0 | PASS |
| KPI | 2021-12 | POS | 5,498,311 | 5,498,311 | 0 | PASS |
| KPI | 2021-12 | UPI QR | 144,010,245 | 144,010,245 | 0 | PASS |
| Matrix | 2021-12 | Credit Cards count (crore) | 6.89 | 6.89 | 0.00 | PASS |
| Matrix | 2021-12 | Credit Cards YoY (%) | 14.16 | 14.16 | 0.00 | PASS |
| Matrix | 2021-12 | Debit Cards count (crore) | 93.77 | 93.77 | 0.00 | PASS |
| Matrix | 2021-12 | Debit Cards YoY (%) | 5.88 | 5.88 | 0.00 | PASS |
| Matrix | 2021-12 | Number of Micro ATMs @ count (lakh) | 7.27 | 7.27 | 0.00 | PASS |
| Matrix | 2021-12 | Number of Micro ATMs @ YoY (%) | 104.19 | 104.19 | 0.00 | PASS |
| Matrix | 2021-12 | Bharat QR @ count (lakh) | 46.47 | 46.47 | 0.00 | PASS |
| Matrix | 2021-12 | Bharat QR @ YoY (%) | 45.23 | 45.23 | 0.00 | PASS |
| Matrix | 2021-12 | Number of PPIs @ count (crore) | 151.12 | 151.12 | 0.00 | PASS |
| Matrix | 2021-12 | Number of PPIs @ YoY (%) | -27.41 | -27.41 | 0.00 | PASS |
| Stock guard | 2021-12 | ATM/CRM YoY (%) | BLANK | BLANK | — | PASS |
| Filter | 2021-12 | UPI transactions per bank (lakh) | 161.93 | 161.93 | 0.00 | PASS |
| Filter | 2021-12 | IMPS transactions per bank (lakh) | 6.89 | 6.89 | 0.00 | PASS |
| Filter | 2021-12 | UPI QR index (April 2021 = 100) | 147.22 | 147.22 | 0.00 | PASS |
| Filter | 2021-12 | POS index (April 2021 = 100) | 121.52 | 121.52 | 0.00 | PASS |
| Filter | 2021-12 | Bharat QR @ index (April 2021 = 100) | 115.37 | 115.37 | 0.00 | PASS |
| Stock guard | 2021-12 | Number of PPIs @ | 1,511,189,640.700000000000000000 | 1,511,189,640.700000000000000000 | 0.000000000000000000 | PASS |
| Stock guard | 2021-12 | Wallets @ | 1,251,100,039.700000000000000000 | 1,251,100,039.700000000000000000 | 0.000000000000000000 | PASS |
| Stock guard | 2021-12 | Cards @ | 260,089,601 | 260,089,601 | 0 | PASS |
| KPI | 2023-03 | UPI participating banks | 399 | 399 | 0 | PASS |
| KPI | 2023-03 | IMPS participating banks | 713 | 713 | 0 | PASS |
| KPI | 2023-03 | ATM/CRM | 258,534 | 258,534 | 0 | PASS |
| KPI | 2023-03 | POS | 7,789,512 | 7,789,512 | 0 | PASS |
| KPI | 2023-03 | UPI QR | 256,376,760 | 256,376,760 | 0 | PASS |
| Matrix | 2023-03 | Credit Cards count (crore) | 8.53 | 8.53 | 0.00 | PASS |
| Matrix | 2023-03 | Credit Cards YoY (%) | 15.86 | 15.86 | 0.00 | PASS |
| Matrix | 2023-03 | Debit Cards count (crore) | 96.13 | 96.13 | 0.00 | PASS |
| Matrix | 2023-03 | Debit Cards YoY (%) | 4.75 | 4.75 | 0.00 | PASS |
| Matrix | 2023-03 | Number of Micro ATMs @ count (lakh) | 16.11 | 16.11 | 0.00 | PASS |
| Matrix | 2023-03 | Number of Micro ATMs @ YoY (%) | 75.86 | 75.86 | 0.00 | PASS |
| Matrix | 2023-03 | Bharat QR @ count (lakh) | 53.82 | 53.82 | 0.00 | PASS |
| Matrix | 2023-03 | Bharat QR @ YoY (%) | 8.25 | 8.25 | 0.00 | PASS |
| Matrix | 2023-03 | Number of PPIs @ count (crore) | BLANK | BLANK | — | PASS |
| Matrix | 2023-03 | Number of PPIs @ YoY (%) | BLANK | BLANK | — | PASS |
| Stock guard | 2023-03 | ATM/CRM YoY (%) | 2.70 | 2.70 | 0.00 | PASS |
| Filter | 2023-03 | UPI transactions per bank (lakh) | 217.68 | 217.68 | 0.00 | PASS |
| Filter | 2023-03 | IMPS transactions per bank (lakh) | 6.97 | 6.97 | 0.00 | PASS |
| Filter | 2023-03 | UPI QR index (April 2021 = 100) | 262.09 | 262.09 | 0.00 | PASS |
| Filter | 2023-03 | POS index (April 2021 = 100) | 172.15 | 172.15 | 0.00 | PASS |
| Filter | 2023-03 | Bharat QR @ index (April 2021 = 100) | 133.62 | 133.62 | 0.00 | PASS |
| Stock guard | 2023-03 | Number of PPIs @ | BLANK | BLANK | — | PASS |
| Stock guard | 2023-03 | Wallets @ | BLANK | BLANK | — | PASS |
| Stock guard | 2023-03 | Cards @ | BLANK | BLANK | — | PASS |
| KPI | 2021-04 | UPI participating banks | 220 | 220 | 0 | PASS |
| KPI | 2021-04 | IMPS participating banks | 639 | 639 | 0 | PASS |
| KPI | 2021-04 | ATM/CRM | BLANK | BLANK | — | PASS |
| KPI | 2021-04 | POS | 4,524,724 | 4,524,724 | 0 | PASS |
| KPI | 2021-04 | UPI QR | 97,818,719 | 97,818,719 | 0 | PASS |
| Matrix | 2021-04 | Credit Cards count (crore) | 6.23 | 6.23 | 0.00 | PASS |
| Matrix | 2021-04 | Credit Cards YoY (%) | BLANK | BLANK | — | PASS |
| Matrix | 2021-04 | Debit Cards count (crore) | 90.08 | 90.08 | 0.00 | PASS |
| Matrix | 2021-04 | Debit Cards YoY (%) | BLANK | BLANK | — | PASS |
| Matrix | 2021-04 | Number of Micro ATMs @ count (lakh) | 4.14 | 4.14 | 0.00 | PASS |
| Matrix | 2021-04 | Number of Micro ATMs @ YoY (%) | BLANK | BLANK | — | PASS |
| Matrix | 2021-04 | Bharat QR @ count (lakh) | 40.28 | 40.28 | 0.00 | PASS |
| Matrix | 2021-04 | Bharat QR @ YoY (%) | BLANK | BLANK | — | PASS |
| Matrix | 2021-04 | Number of PPIs @ count (crore) | 222.17 | 222.17 | 0.00 | PASS |
| Matrix | 2021-04 | Number of PPIs @ YoY (%) | BLANK | BLANK | — | PASS |
| Stock guard | 2021-04 | ATM/CRM YoY (%) | BLANK | BLANK | — | PASS |
| Filter | 2021-04 | UPI transactions per bank (lakh) | 120.05 | 120.05 | 0.00 | PASS |
| Filter | 2021-04 | IMPS transactions per bank (lakh) | 5.05 | 5.05 | 0.00 | PASS |
| Filter | 2021-04 | UPI QR index (April 2021 = 100) | 100.00 | 100.00 | 0.00 | PASS |
| Filter | 2021-04 | POS index (April 2021 = 100) | 100.00 | 100.00 | 0.00 | PASS |
| Filter | 2021-04 | Bharat QR @ index (April 2021 = 100) | 100.00 | 100.00 | 0.00 | PASS |
| Stock guard | 2021-04 | Number of PPIs @ | 2,221,696,863 | 2,221,696,863 | 0 | PASS |
| Stock guard | 2021-04 | Wallets @ | 2,024,978,361 | 2,024,978,361 | 0 | PASS |
| Stock guard | 2021-04 | Cards @ | 196,718,502 | 196,718,502 | 0 | PASS |

## Matrix category keys

| Category | Category key | Count unit |
| --- | --- | --- |
| Credit Cards | `83ff1e25a9255e2db929f298bd225ef2afea9df7d7bcfa9a3e5df6c3a99eb635` | crore |
| Debit Cards | `1330ab638c252054899b47dc7442fce5cbe65c17ea470126bc80f6319c88b61b` | crore |
| Number of Micro ATMs @ | `384867267d60dbcfc79f12dd3b72c42d225c8ee10855d4ae4ead5d48772064d8` | lakh |
| Bharat QR @ | `c86c63112252c7980346e319467a16b4f8245ab4549ca9780c3c13a20f1e6bec` | lakh |
| Number of PPIs @ | `2c0a001b624c8afd4fa6045a0930b219b0a0029970cd528dc9324da11ff3dd16` | crore |

## Representative Power BI verification values

These are extract-based expectations. Supply independently observed values to verify the visuals.

| Metric | FULL (Mar 2026) | FY2024-25 (Mar 2025) | March 2023 | April 2021 |
| --- | ---: | ---: | ---: | ---: |
| KPI / UPI participating banks | 705 | 661 | 399 | 220 |
| KPI / IMPS participating banks | 971 | 945 | 713 | 639 |
| KPI / ATM/CRM | 253,568 | 255,885 | 258,534 | BLANK |
| KPI / POS | 11,769,361 | 11,098,051 | 7,789,512 | 4,524,724 |
| KPI / UPI QR | 761,217,394 | 657,929,517 | 256,376,760 | 97,818,719 |
| Matrix / Credit Cards count (crore) | 11.86 | 10.99 | 8.53 | 6.23 |
| Matrix / Credit Cards YoY (%) | 7.96 | 7.94 | 15.86 | BLANK |
| Matrix / Debit Cards count (crore) | 104.48 | 99.08 | 96.13 | 90.08 |
| Matrix / Debit Cards YoY (%) | 5.44 | 2.68 | 4.75 | BLANK |
| Matrix / Number of Micro ATMs @ count (lakh) | 13.90 | 14.82 | 16.11 | 4.14 |
| Matrix / Number of Micro ATMs @ YoY (%) | -6.21 | -15.57 | 75.86 | BLANK |
| Matrix / Bharat QR @ count (lakh) | 56.33 | 67.18 | 53.82 | 40.28 |
| Matrix / Bharat QR @ YoY (%) | -16.15 | 7.49 | 8.25 | BLANK |
| Matrix / Number of PPIs @ count (crore) | 229.93 | 134.01 | BLANK | 222.17 |
| Matrix / Number of PPIs @ YoY (%) | 71.57 | -19.96 | BLANK | BLANK |
| Filter / UPI transactions per bank (lakh) | 321.15 | 276.88 | 217.68 | 120.05 |
| Filter / IMPS transactions per bank (lakh) | 3.77 | 4.89 | 6.97 | 5.05 |
| Filter / UPI QR index (April 2021 = 100) | 778.19 | 672.60 | 262.09 | 100.00 |
| Filter / POS index (April 2021 = 100) | 260.11 | 245.28 | 172.15 | 100.00 |
| Filter / Bharat QR @ index (April 2021 = 100) | 139.85 | 166.78 | 133.62 | 100.00 |

## User-confirmed representative Power BI screenshot verification

| Filter | Status | Verified scope |
| --- | --- | --- |
| FULL period | PASS | Displayed KPI cards, matrix counts and YoY, and transactions per bank |
| FY 2024–25 | PASS | Displayed KPI cards, matrix counts and YoY, and transactions per bank |
| March 2023 | PASS | Displayed KPI cards, matrix counts and YoY, and transactions per bank |
| April 2021 | PASS | Displayed KPI cards, matrix counts and YoY, and transactions per bank |

- March 2023 conflicting PPI observations were correctly excluded. March 2024 PPI YoY was correctly blank.
- April 2021 ATM/CRM and all matrix YoY values were correctly blank.
- April 2021 growth index markers visually overlapped at 100. Exact individual index values and exhaustive chart-point verification remain **UNVERIFIED**.
- The reset test passed. The RBI reporting revision footnote was updated, and business insight formatting was completed. All three were user-confirmed.

## Automated Power BI target comparison

**UNVERIFIED.** No numeric Power BI targets were supplied to the validator.

## Summary

- Source-to-MySQL **PASS**. Calculated checks {'PASS': 564}.
- Automated Power BI target comparison **UNVERIFIED**. 0 supplied targets. {}.
