# India at a Glance reconciliation

Run time (IST) 2026-11-28T19:25:30+05:30.
Source view `india_digital_payments_db.vw_dpa_npci_monthly_fact_v1`.

Scope covers UPI, IMPS and NETC from April 2021 through March 2026.
Financial years run April through March. Growth compares summed volume against the same period a year earlier.
The weighted average divides total rupee value by total transactions. Each contribution divides the channel total by the corresponding three-channel total.
Differences use actual minus expected at two-decimal display precision. Percentage differences are percentage points.
The four supplied dashboard figures are dashboard targets. Other targets use the packaged NPCI clean extracts as a reference.

| Metric | Expected | Expected source | MySQL actual | Difference | Status | Extract reference |
| --- | ---: | --- | ---: | ---: | --- | ---: |
| Total transactions (crore) | 73,355.34 | Dashboard | 73,355.34 | 0.00 | PASS | 73,355.34 |
| Total transaction value (lakh crore) | 1,311.84 | Dashboard | 1,311.84 | 0.00 | PASS | 1,311.84 |
| Weighted average transaction value (INR) | 1,788.34 | Dashboard | 1,788.34 | 0.00 | PASS | 1,788.34 |
| FY 2025-26 vs FY 2024-25 transaction YoY (%) | 28.26 | Dashboard | 28.26 | 0.00 | PASS | 28.26 |
| FY 2024-25 vs FY 2023-24 transaction YoY (%) | 38.82 | NPCI extracts | 38.82 | 0.00 | PASS | 38.82 |
| July 2022 transaction YoY (%) | 85.08 | NPCI extracts | 85.08 | 0.00 | PASS | 85.08 |
| June 2025 transaction YoY (%) | 30.49 | NPCI extracts | 30.49 | 0.00 | PASS | 30.49 |
| UPI contribution by volume (%) | 93.84 | NPCI extracts | 93.84 | 0.00 | PASS | 93.84 |
| UPI contribution by value (%) | 76.09 | NPCI extracts | 76.09 | 0.00 | PASS | 76.09 |
| IMPS contribution by volume (%) | 3.67 | NPCI extracts | 3.67 | 0.00 | PASS | 3.67 |
| IMPS contribution by value (%) | 23.67 | NPCI extracts | 23.67 | 0.00 | PASS | 23.67 |
| NETC contribution by volume (%) | 2.50 | NPCI extracts | 2.50 | 0.00 | PASS | 2.50 |
| NETC contribution by value (%) | 0.24 | NPCI extracts | 0.24 | 0.00 | PASS | 0.24 |
