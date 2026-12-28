# Revenue Scenario Planning & Sensitivity

**Trend forecast with bear/base/bull sensitivity and segment-concentration risk in one view.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: FP&A & Forecasting · Tools: Python, pandas

![Revenue Scenario Planning & Sensitivity — dashboard summary from sample data](outputs/dashboard.png)
*Dashboard computed from this project's synthetic sample data by running the code — KPI cards, chart and detail view. Not real company results.*

![Revenue Scenario Planning & Sensitivity — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Results at a glance (synthetic sample)

| Metric | Sample value |
|---|---:|
| Months of history | 24 |
| Total revenue (AED) | 23,287,412 |
| Average monthly revenue (AED) | 970,309 |
| Average margin % | 31.16% |
| Latest month growth % | 2.61% |
| Trend slope per month (AED) | 11,020 |

> **Insight:** Forecast method: ordinary least-squares trend on monthly totals, with bear/base/bull sensitivity at -10% / base / +10%.

## Why this matters
A single-point revenue forecast hides how much of the plan depends on one segment or one growth assumption.

## Method
1. Aggregate history to monthly totals by segment.
2. Fit a least-squares trend and project three months.
3. Show bear/base/bull sensitivity and segment concentration.

## What this proves — work with me on
This project demonstrates FP&A models that connect drivers to cash — and variance commentary your managers will actually read. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

I build tools like this for finance teams and founders — start here: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python scenario_planning_revenue_sensitivity.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (96 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `scenario_planning_revenue_sensitivity.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
This is a method demonstration on invented data. Production use needs your chart of accounts, policies and controls wired in — that adaptation is exactly the consulting work.

---
Related projects: [rolling-forecast-13-week-cashflow](https://github.com/kabilanramachandran/rolling-forecast-13-week-cashflow) · [driver-based-budget-model](https://github.com/kabilanramachandran/driver-based-budget-model)
