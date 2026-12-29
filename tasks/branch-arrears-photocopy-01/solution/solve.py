#!/usr/bin/env python3
"""Reference solution. Uses the curves the chart was drawn from, so there is
no reading error. Standard library only. Usage: solve.py <output_dir>"""
from __future__ import annotations
import csv, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "environment" / "data"
INDEX = {"2021": 30, "2022": 60, "2023": 90, "2024": 120}  # 121 points over 48 months


def reserve(portfolio: dict, rates: dict) -> dict:
    rising = sorted(b for b, r in rates.items() if r["2024"] - r["2023"] > 2.0)
    res = {b: portfolio[b] * r["2024"] / 100 * 0.55 * (1.25 if b in rising else 1)
           for b, r in rates.items()}
    return {
        "rates": rates,
        "reserve_kes_m": {b: round(v, 3) for b, v in res.items()},
        "total_reserve_kes_m": round(sum(res.values()), 3),
        "rising_branches": rising,
        "red_list": sorted(b for b, r in rates.items() if r["2024"] > 7.5),
    }


if __name__ == "__main__":
    curves = json.loads((HERE / "true_curves.json").read_text())
    portfolio = {r["branch"]: float(r["portfolio_dec_2024_kes_m"])
                 for r in csv.DictReader(open(DATA / "portfolio.csv", encoding="utf-8"))}
    rates = {b: {y: round(v[i], 2) for y, i in INDEX.items()} for b, v in curves.items()}
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    (out / "answer.json").write_text(json.dumps(reserve(portfolio, rates), indent=2) + "\n")
