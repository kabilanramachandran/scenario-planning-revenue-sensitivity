# Revenue Scenario Planning & Sensitivity

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** FP&A & Forecasting · **Tools:** Python, pandas

## Problem
A single-point revenue forecast hides how much of the plan depends on one segment or one growth assumption.

## What this project does
Trend forecast with bear/base/bull sensitivity and segment-concentration risk in one view.

## Method
1. Aggregate history to monthly totals by segment.
2. Fit a least-squares trend and project three months.
3. Show bear/base/bull sensitivity and segment concentration.

## How to run
```bash
pip install -r requirements.txt
python scenario_planning_revenue_sensitivity.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (96 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `scenario_planning_revenue_sensitivity.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Months of history: 24
- Total revenue_aed (AED): 23287411.78
- Average monthly revenue_aed (AED): 970308.82
- Average margin %: 31.16
- Latest month growth %: 2.61
- Trend slope per month (AED): 11019.52

Full results: `outputs/results.md`.
