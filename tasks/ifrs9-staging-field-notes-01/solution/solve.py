#!/usr/bin/env python3
"""Reference solution for ifrs9-staging-field-notes-01.

The hard part of this task is reading, so the reading is recorded where a
reviewer can check it: payments.csv lists every payment event in the diary
with its date, a quote and whether it counts, and EVENTS below lists every
fact that is not a payment. Everything after that is arithmetic on
credit_policy.md. Deterministic, standard library only.

Usage: solve.py <output_dir>
"""

from __future__ import annotations

import csv
import json
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent / "environment" / "data" / "loan_book.csv"
REPORTING_DATE = date(2026, 9, 30)

# Facts from the diary that change a schedule: facility -> [(due date, amount)]
SCHEDULES = {
    "KR-107": [(date(2026, 9, 10), 11000)],   # 14/08: new terms, arrears rolled in
    "KR-108": [(date(2026, 6, 25), 45000), (date(2026, 8, 5), 45000),
               (date(2026, 9, 5), 45000)],    # 25/07: due date moved, no difficulty
    "KR-131": [(date(2026, 8, 15), 15000), (date(2026, 9, 15), 15000)],  # 26/06
}
RESTRUCTURED_FROM = {"KR-107": date(2026, 8, 14), "KR-131": date(2026, 6, 26)}

# Other facts, by policy rule
STAGE_3 = {
    "KR-104": "2b died, insurer confirmed there is no cover (03/08, 04/09)",
    "KR-107": "2e restructure dropped penalty interest (14/08)",
    "KR-111": "2d receiver appointed (27/08)",
    "KR-124": "2c farm sold, finished with farming (12/08, 26/08)",
    "KR-128": "2f forged title deed (08/09)",
}
STAGE_2 = {
    "KR-121": "3c lost two thirds of sales, replacement starts January (18/07, 16/09)",
    "KR-129": "3d watch list, no signed forward contract (02/09, 22/09)",
    "KR-131": "3b restructured because of difficulty (26/06)",
}
CONNECTED = [("KR-111", "KR-112"), ("KR-114", "KR-113")]  # 20/06 + 21/08; 15/06
COLLATERAL = {"KR-106": 0, "KR-120": 900000, "KR-128": 0}  # 08/07; 17/08; 08/09


def schedule(row: dict) -> list[tuple[date, int]]:
    fid = row["facility_id"]
    if fid in SCHEDULES:
        return SCHEDULES[fid]
    due = [(date(2026, m, int(row["due_day"])), int(row["instalment_kes"]))
           for m in (6, 7, 8, 9)]
    return [d for d in due if d[0] <= REPORTING_DATE]


def clear_dates(due: list, paid: list) -> list[date | None]:
    """Date each instalment was fully paid, oldest first; None if not cleared."""
    out, need = [], 0
    for _, amount in due:
        need += amount
        got = 0
        cleared = None
        for when, value in paid:
            got += value
            if got >= need:
                cleared = when
                break
        out.append(cleared)
    return out


def solve() -> dict:
    book = list(csv.DictReader(open(BOOK, encoding="utf-8")))
    payments: dict[str, list] = {}
    for p in csv.DictReader(open(HERE / "payments.csv", encoding="utf-8")):
        if p["counts"] == "yes":
            when = date.fromisoformat(p["received"])
            if when >= RESTRUCTURED_FROM.get(p["facility_id"], date.min):
                payments.setdefault(p["facility_id"], []).append((when, int(p["amount_kes"])))

    principal = {r["facility_id"]: int(r["outstanding_principal_kes"]) for r in book}
    dpd, stage = {}, {}
    for r in book:
        fid = r["facility_id"]
        due = schedule(r)
        cleared = clear_dates(due, sorted(payments.get(fid, [])))
        unpaid = [d for (d, _), c in zip(due, cleared) if c is None]
        dpd[fid] = (REPORTING_DATE - min(unpaid)).days if unpaid else 0

        if dpd[fid] > 90 or fid in STAGE_3:
            s = 3
        elif dpd[fid] > 30 or fid in STAGE_2:
            s = 2
        else:
            s = 1
        opening = int(r["stage_31_may"])
        if opening > 1:
            run = 0
            for (d, _), c in zip(due, cleared):
                run = run + 1 if c is not None and c <= d else 0
            cured_to = 2 if opening == 3 else 1
            s = max(s, cured_to if run >= 3 else opening)
        stage[fid] = s

    moved = []
    for bad, other in CONNECTED:
        share = principal[bad] / (principal[bad] + principal[other])
        floor = 3 if share >= 0.40 else 2
        if stage[bad] == 3 and stage[other] < floor:
            stage[other] = floor
            moved.append(other)

    facilities = {}
    for r in book:
        fid, p = r["facility_id"], principal[r["facility_id"]]
        coll = COLLATERAL.get(fid, int(r["collateral_value_kes"]))
        prov = {1: 0.01 * p, 2: 0.10 * p, 3: max(0.20 * p, p - 0.60 * coll)}[stage[fid]]
        facilities[fid] = {"dpd": dpd[fid], "stage": stage[fid], "provision_kes": round(prov, 2)}

    by_stage = {s: [f for f in facilities if stage[f] == s] for s in (1, 2, 3)}
    return {
        "facilities": facilities,
        **{f"stage_{s}_principal_kes": sum(principal[f] for f in by_stage[s]) for s in (1, 2, 3)},
        "total_provision_kes": round(sum(v["provision_kes"] for v in facilities.values()), 2),
        "stage_3_provision_kes": round(sum(facilities[f]["provision_kes"] for f in by_stage[3]), 2),
        "over_90_dpd": sorted(f for f in dpd if dpd[f] > 90),
        "moved_by_connection": sorted(moved),
    }


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    (out / "answer.json").write_text(json.dumps(solve(), indent=2) + "\n", encoding="utf-8")
