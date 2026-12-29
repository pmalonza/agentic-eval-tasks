#!/usr/bin/env python3
"""Programmatic checks for ifrs9-staging-field-notes-01.

Ten equally weighted fields. `dpd_share` gives partial credit: the share of
the 36 facilities with the exact days past due. The other nine are all or
nothing, because a provision total or a list of defaulted loans is either
right or it is not, and Finance would post it as it stands. One misread
facility can therefore cost several fields. That is deliberate and was fixed
before any model was run.

Money fields allow KES 1 for rounding. Never raises: missing or malformed
output scores 0.

Usage: check_programmatic.py <agent_results_dir> [golden_dir]
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

MONEY = ["stage_1_principal_kes", "stage_2_principal_kes", "stage_3_principal_kes",
         "total_provision_kes", "stage_3_provision_kes"]
LISTS = ["over_90_dpd", "moved_by_connection"]


def load(path: Path):
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        return data if isinstance(data, dict) else None
    except (OSError, ValueError):
        return None


def number(value):
    try:
        return None if isinstance(value, bool) else float(value)
    except (TypeError, ValueError):
        return None


def in_stage(facilities: dict, stage: int) -> set:
    return {f for f, v in facilities.items()
            if isinstance(v, dict) and number(v.get("stage")) == stage}


def score(agent_dir: Path, golden_dir: Path) -> dict:
    golden = load(golden_dir / "answer.json")
    if golden is None:
        raise RuntimeError("golden answer.json missing or malformed")
    agent = load(agent_dir / "answer.json")
    if agent is None:
        return {"score": 0.0, "fields": {}, "note": "agent answer.json missing or malformed"}

    want = golden["facilities"]
    got = agent.get("facilities")
    got = got if isinstance(got, dict) else {}
    fields: dict[str, float] = {}

    right = sum(1 for f, v in want.items()
                if isinstance(got.get(f), dict) and number(got[f].get("dpd")) == v["dpd"])
    fields["dpd_share"] = round(right / len(want), 4)
    for stage in (2, 3):
        fields[f"stage_{stage}_list"] = float(in_stage(got, stage) == in_stage(want, stage))
    for key in MONEY:
        value = number(agent.get(key))
        fields[key] = float(value is not None and abs(value - golden[key]) <= 1.0)
    for key in LISTS:
        value = agent.get(key)
        fields[key] = float(isinstance(value, list)
                            and {str(x) for x in value} == set(golden[key]))
    return {"score": round(sum(fields.values()) / len(fields), 4), "fields": fields}


def main() -> int:
    if len(sys.argv) < 2:
        print(json.dumps({"score": 0.0, "fields": {}, "note": "usage: check_programmatic.py <agent_results_dir> [golden_dir]"}))
        return 0
    golden = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parent.parent / "solution"
    try:
        result = score(Path(sys.argv[1]), golden)
    except Exception as exc:  # noqa: BLE001 - a grader crash must score 0
        result = {"score": 0.0, "fields": {}, "note": f"checker error: {exc}"}
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
