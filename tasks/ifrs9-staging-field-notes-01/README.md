# ifrs9-staging-field-notes-01

Stage 36 loans and compute provisions when the only record of repayments is a
138-entry field diary in English and Swahili. The company and everyone in it
are fictional.

## What it tests

Every earlier task in this repo gave the facts cleanly. Here the facts are
scattered through informal notes: nicknames, two borrowers with nearly the same
name, a payment posted to the wrong loan and corrected weeks later, a bounced
cheque, a reversed transfer, amounts written out in Swahili, and officers'
opinions that are wrong. The policy itself is short and fully stated.

`solution/payments.csv` records every payment event with its diary date, a
quote and whether it counts, so the reading behind the key can be checked.

## How it was run

- The answer key, checker and rubric were committed before any model saw the
  task, and were not changed afterwards.
- Claude Haiku, Sonnet and Opus, as served on 29 December 2026, each got only
  `instruction.md` and the data files, with a shell and an image viewer.
- The models were told to stay in their own folder. They were not technically
  blocked from leaving it, and their activity logs were not kept.
- Numbers were scored by `tests/check_programmatic.py`. Claude Opus graded the
  reports against the rubric. The automated judge was not used.

## Results

| Model | Numbers | Rubric | Reward |
|---|---:|---:|---:|
| Haiku | 1.000 | 91/91 | **1.000** |
| Sonnet | 1.000 | 91/91 | **1.000** |
| Opus | 1.000 | 91/91 | **1.000** |

**Solved by all three models; difficulty target not met.** Messy text in two
languages did not cause a single error. All three also matched the answer key
independently, which supports the key itself.
