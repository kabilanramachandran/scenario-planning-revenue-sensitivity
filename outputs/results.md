# Results — Revenue Scenario Planning & Sensitivity

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Months of history:** 24
- **Total revenue_aed (AED):** 23287411.78
- **Average monthly revenue_aed (AED):** 970308.82
- **Average margin %:** 31.16
- **Latest month growth %:** 2.61
- **Trend slope per month (AED):** 11019.52
- **Forecast next month - base (AED):** 1108052.83
- **Forecast next month - bear -10% (AED):** 997247.55
- **Forecast next month - bull +10% (AED):** 1218858.11
- **Forecast next 3 months total (AED):** 3357217.04
- **Largest segment:** Wholesale
- **Largest segment share %:** 29.17

## Interpretation

- Forecast method: ordinary least-squares trend on monthly totals, with bear/base/bull sensitivity at -10% / base / +10%.
- Segment concentration: Wholesale contributes 29.2% of the total — forecast risk sits there first.
- In a live FP&A cycle this trend view would be replaced by driver-based inputs (volume x price, headcount x cost) and reviewed monthly.

Full detail: `outputs/summary.csv`.
