# Agentic Eval Tasks

[![Task checks](https://github.com/pmalonza/agentic-eval-tasks/actions/workflows/ci.yml/badge.svg)](https://github.com/pmalonza/agentic-eval-tasks/actions/workflows/ci.yml)

Nine finance and actuarial tasks that test whether an AI agent can do
professional work: read source documents, compute the right numbers, and
explain them in a report. Each task has a reference solution, numeric
checks and a weighted rubric.

**Main finding:** eight of the nine tasks were solved by every model tested
(Claude Haiku, Sonnet and Opus). Long rules, hidden conflicts, a new method and
messy notes in two languages did not stop them. The ninth did: when the numbers
existed only as **lines on a photocopied chart**, Haiku failed all three runs,
while Sonnet and Opus got every reading right.

[![Ten identical black lines crossing on a photocopied chart](tasks/branch-arrears-photocopy-01/environment/data/board_pack_p9_photocopy.jpg)](tasks/branch-arrears-photocopy-01/)

## Results

Reward runs from 0 to 1: 30% numeric checks, 70% rubric. Higher means the
model did better.

| Task | What makes it tricky | Haiku | Sonnet | Opus | Outcome |
|---|---|---:|---:|---:|---|
| [`branch-arrears-photocopy-01`](tasks/branch-arrears-photocopy-01/) | Ten identical lines to follow across a photocopied chart | **0.061** | 1.000 | 1.000 | 🎯 Separates the models |
| [`ifrs9-staging-field-notes-01`](tasks/ifrs9-staging-field-notes-01/) | 36 loans to stage from 138 field notes in English and Swahili | 1.000 | 1.000 | 1.000 | ✅ Solved by all three |
| [`fpa-variance-analysis-01`](tasks/fpa-variance-analysis-01/) | A cost booked to the wrong product line, visible only by cross-checking two files | 1.00 | 0.98 | 1.00 | ✅ Solved by all three |
| [`debt-covenant-runoff-01`](tasks/debt-covenant-runoff-01/) | Loan schedule where the order of rate step-up, interest and cash sweep matters | 0.955 | 0.977 | 1.000 | ✅ Solved by all three |
| [`loan-daycount-accrual-01`](tasks/loan-daycount-accrual-01/) | Actual/360 interest over a leap year, with a tempting simpler convention | 0.831 | 0.944 | 1.000 | ✅ Solved by all three |
| [`tranche-waterfall-runoff-01`](tasks/tranche-waterfall-runoff-01/) | Three debt tranches, a payment waterfall and a covenant with two durations | 0.959 | 0.979 | 1.000 | ✅ Solved by all three |
| [`macrs-midquarter-depreciation-01`](tasks/macrs-midquarter-depreciation-01/) | A US tax rule that applies but is never mentioned | 1.000 | 1.000 | 1.000 | ✅ Solved by all three |
| [`rate-conflict-interest-analysis-01`](tasks/rate-conflict-interest-analysis-01/) | Two authoritative documents that disagree, with no hint | 1.000 | 1.000 | 1.000 | ✅ Solved by all three |
| [`kb-earned-contract-liability-01`](tasks/kb-earned-contract-liability-01/) | An actuarial method first [published in February 2026](https://doi.org/10.3390/risks14030044) | 0.947 | 1.000 | 1.000 | ✅ Solved by all three |

**Difficulty target: met by one task.** The aim is for at least one model to
score 0.5 or lower, so that a task separates stronger models from weaker ones.
`branch-arrears-photocopy-01` does that: Haiku scored 0.061, 0.038 and 0.038 in
three runs (the table shows the first). The other eight are sound but too easy
to rank these models.

### What this suggests

- If the facts can be read as text, these models find them and calculate
  correctly, however scattered or complicated the facts are.
- Following a line through crossings on an image is a separate skill, and there
  the models differ sharply.
- On the eight solved tasks, the gaps between models were mostly in the written
  report, not the numbers.

### Limits

- All three models are from one family (Claude). For the first seven tasks,
  their exact versions were not recorded. The two newest were run on 29
  December 2026.
- Most tasks were run once per model. `fpa-variance-analysis-01` was run three
  times (the table shows the last), and Haiku was run three times on
  `branch-arrears-photocopy-01`.
- The automated judge in `tests/llm_judge.py` was not used for eight of the nine
  tasks. Six had their reports graded by hand against the rubric, and Claude
  Opus graded the two newest.

The [calibration log](docs/calibration-log.md) has the full analysis, and the
[task authoring guide](docs/task-authoring-guide.md) has the standard each
task follows.

## Repo layout

Every task lives under `tasks/<task_name>/` and follows the same fixed
contract:

```
tasks/<task_name>/
├── instruction.md          the ONLY file the agent sees (the prompt)
├── README.md               reviewer-only: sources, eligibility, how the task was built
├── task.toml                metadata: domain, task type, labels
├── solution/
│   ├── solve.py             deterministic oracle -> writes answer.json (+ figures)
│   ├── solve.sh             canonical runner: `python solve.py <output_dir>`
│   ├── report.md            golden expert write-up (must score >90% on the rubric)
│   └── answer.json          reference answers, written by solve.py — never hand-edited
├── tests/
│   ├── rubric.json          15-25 weighted binary criteria for the LLM judge
│   ├── check_programmatic.py  numeric checks against answer.json, within stated tolerance
│   ├── judge_config.json    context + file paths given to the LLM judge
│   ├── llm_judge.py         judge harness (reference implementation, see the docstring)
│   └── test.sh              orchestrator -> writes reward.txt (0.30*programmatic + 0.70*judge)
└── environment/
    ├── data/                 agent-visible inputs (never leaks answers or construction notes)
    └── Dockerfile             the agent's runtime image
```

The agent only ever sees `instruction.md` and whatever is under
`environment/`. Everything else — the golden solution, the rubric, the
judge, the reviewer notes — is invisible to the agent and used only for
scoring.

## Check the tasks yourself

This needs only Python 3, with no packages or API key:

```bash
python scripts/validate_tasks.py
```

For every task, it confirms that the reference solution reproduces its answer
exactly and passes every numeric check, that an empty submission scores 0,
and that the rubric is well formed.

To score a full submission, including the written report, install the
`anthropic` package, set `ANTHROPIC_API_KEY`, and run:

```bash
bash tasks/fpa-variance-analysis-01/tests/test.sh <results_dir>
```

Without a key the rubric part scores 0, so even a perfect submission gets 0.30.

## About

By Peter Mutua Malonza, PhD in Financial Mathematics (University of Nairobi).
Parts of this repo were written with AI assistance (Claude).

Mathematics tasks graded by unit tests are in the companion repo,
[`agentic-scicode-tasks`](https://github.com/pmalonza/agentic-scicode-tasks).

## License

MIT — see [LICENSE](LICENSE).
