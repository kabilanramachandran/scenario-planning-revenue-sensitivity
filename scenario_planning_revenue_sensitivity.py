#!/usr/bin/env python3
"""Revenue Scenario Planning & Sensitivity

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python scenario_planning_revenue_sensitivity.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Revenue Scenario Planning & Sensitivity", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_scenario_planning_revenue_sensitivity():
    df = load_data()

    monthly = df.groupby("month", as_index=False)[["revenue_aed", "cost_aed"]].sum().sort_values("month")
    monthly["margin_pct"] = (monthly["revenue_aed"] - monthly["cost_aed"]) / monthly["revenue_aed"] * 100
    monthly["growth_pct"] = monthly["revenue_aed"].pct_change() * 100
    monthly["moving_avg_3m"] = monthly["revenue_aed"].rolling(3).mean()
    x = list(range(len(monthly))); y = monthly["revenue_aed"].tolist()
    mx, my = sum(x) / len(x), sum(y) / len(y)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    intercept = my - slope * mx
    fc = [intercept + slope * (len(monthly) + i) for i in range(3)]
    seg = df.groupby("segment", as_index=False)["revenue_aed"].sum().sort_values("revenue_aed", ascending=False)
    metrics = {
        "Months of history": int(len(monthly)),
        "Total revenue_aed (AED)": round(float(monthly["revenue_aed"].sum()), 2),
        "Average monthly revenue_aed (AED)": round(float(monthly["revenue_aed"].mean()), 2),
        "Average margin %": round(float(monthly["margin_pct"].mean()), 2),
        "Latest month growth %": round(float(monthly["growth_pct"].iloc[-1]), 2),
        "Trend slope per month (AED)": round(float(slope), 2),
        "Forecast next month - base (AED)": round(float(fc[0]), 2),
        "Forecast next month - bear -10% (AED)": round(float(fc[0] * 0.90), 2),
        "Forecast next month - bull +10% (AED)": round(float(fc[0] * 1.10), 2),
        "Forecast next 3 months total (AED)": round(float(sum(fc)), 2),
        "Largest segment": str(seg.iloc[0]["segment"]),
        "Largest segment share %": round(float(seg.iloc[0]["revenue_aed"] / seg["revenue_aed"].sum() * 100), 2),
    }
    summary = monthly.round(2)
    notes = [
        "Forecast method: ordinary least-squares trend on monthly totals, with bear/base/bull sensitivity at -10% / base / +10%.",
        f"Segment concentration: {seg.iloc[0]['segment']} contributes {metrics['Largest segment share %']:.1f}% of the total — forecast risk sits there first.",
        "In a live FP&A cycle this trend view would be replaced by driver-based inputs (volume x price, headcount x cost) and reviewed monthly.",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_scenario_planning_revenue_sensitivity()
    write_outputs(_metrics, _summary, _notes)
