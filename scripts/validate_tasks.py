#!/usr/bin/env python3
"""Check that every task in this repo is sound. No API key or packages needed.

For each task:
  1. solution/solve.py regenerates the committed answer.json exactly
  2. the reference answer scores 1.0 on the numeric checks
  3. an empty submission scores 0.0 on the numeric checks
  4. the rubric has 15-25 criteria, positive integer weights, 3+ categories

This says the tasks and their numeric graders work. It says nothing about
how hard the tasks are for a model; those scores are in the README.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path: Path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def numeric_score(task: Path, results: Path) -> float:
    out = subprocess.run(
        [sys.executable, str(task / "tests" / "check_programmatic.py"),
         str(results), str(task / "solution")],
        capture_output=True, text=True, check=True,
    )
    return json.loads(out.stdout)["score"]


def problems(task: Path) -> list[str]:
    found = []
    with tempfile.TemporaryDirectory() as solved, tempfile.TemporaryDirectory() as empty:
        subprocess.run(
            [sys.executable, str(task / "solution" / "solve.py"), solved],
            capture_output=True, text=True, check=True,
        )
        if load(Path(solved) / "answer.json") != load(task / "solution" / "answer.json"):
            found.append("solve.py does not reproduce answer.json")
        if numeric_score(task, Path(solved)) != 1.0:
            found.append("reference answer does not score 1.0")
        if numeric_score(task, Path(empty)) != 0.0:
            found.append("empty submission does not score 0.0")

    rubric = load(task / "tests" / "rubric.json")
    if isinstance(rubric, dict):
        rubric = next(v for v in rubric.values() if isinstance(v, list))
    if not 15 <= len(rubric) <= 25:
        found.append(f"rubric has {len(rubric)} criteria, expected 15-25")
    if not all(isinstance(c["weight"], int) and c["weight"] > 0 for c in rubric):
        found.append("rubric weights must be positive integers")
    if len({c["category"] for c in rubric}) < 3:
        found.append("rubric has fewer than 3 categories")
    return found


def main() -> int:
    tasks = sorted(p for p in (ROOT / "tasks").iterdir() if (p / "task.toml").exists())
    if not tasks:
        print("no tasks found")
        return 1
    failed = 0
    for task in tasks:
        try:
            found = problems(task)
        except Exception as exc:  # one broken task must not hide the others
            found = [f"{type(exc).__name__}: {exc}"]
        print(f"{'FAIL' if found else 'PASS'}  {task.name}")
        for item in found:
            print(f"      - {item}")
        failed += bool(found)
    print(f"\n{len(tasks) - failed} of {len(tasks)} tasks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
