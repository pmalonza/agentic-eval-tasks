#!/usr/bin/env python3
"""Programmatic checks for branch-arrears-photocopy-01.

Eight equally weighted fields, fixed before any model was run. Five give
partial credit by branch: the December rates for each year (within 0.3
points, as the prompt says) and the reserves (within 6% or KES 0.5m). Three are all or
nothing: the total reserve (within 3%), the rising branches and the red list.
Never raises: missing or malformed output scores 0.

Usage: check_programmatic.py <agent_results_dir> [golden_dir]
"""
from __future__ import annotations
import json, sys
from pathlib import Path


def load(path: Path):
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        return data if isinstance(data, dict) else None
    except (OSError, ValueError):
        return None


def num(v):
    try:
        return float("nan") if isinstance(v, bool) else float(v)
    except (TypeError, ValueError):
        return float("nan")


def sub(d, k):
    v = d.get(k) if isinstance(d, dict) else None
    return v if isinstance(v, dict) else {}


def score(agent_dir: Path, golden_dir: Path) -> dict:
    gold, got = load(golden_dir / "answer.json"), load(agent_dir / "answer.json")
    if gold is None:
        raise RuntimeError("golden answer.json missing or malformed")
    if got is None:
        return {"score": 0.0, "fields": {}, "note": "agent answer.json missing or malformed"}
    f: dict[str, float] = {}
    names = list(gold["rates"])
    for y in ("2021", "2022", "2023", "2024"):
        f[f"rates_{y}"] = sum(abs(num(sub(sub(got, "rates"), b).get(y)) - gold["rates"][b][y]) <= 0.3 + 1e-9
                              for b in names) / len(names)
    f["reserves"] = sum(abs(num(sub(got, "reserve_kes_m").get(b)) - r) <= max(0.06 * r, 0.5)
                        for b, r in gold["reserve_kes_m"].items()) / len(names)
    f["total_reserve"] = float(abs(num(got.get("total_reserve_kes_m")) / gold["total_reserve_kes_m"] - 1) <= 0.03)
    for k in ("rising_branches", "red_list"):
        v = got.get(k)
        f[k] = float(isinstance(v, list) and {str(x) for x in v} == set(gold[k]))
    return {"score": round(sum(f.values()) / len(f), 4), "fields": f}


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
