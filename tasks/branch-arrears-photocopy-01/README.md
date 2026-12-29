# branch-arrears-photocopy-01

Rebuild ten branches' arrears history from one black-and-white photocopied
chart, then set a reserve. The company is fictional.

![The photocopied chart](environment/data/board_pack_p9_photocopy.jpg)

## What it tests

The numbers exist only as a picture. All ten lines look the same, each is
labelled only at its left end, and they cross many times. The calculation is
trivial. The hard part is following each line to the right place.

This is a real situation: a colour chart photocopied in black and white after
the source data was lost.

## Why it is fair

The curves are random, but `solution/make_scan.py` only accepts a set a careful
person can follow: lines cross at a clear angle, no third line runs through a
crossing, and lines are well apart at the start and at every reading date.

The tolerances allow for normal reading error. In 400 simulated readings with a
typical error of 0.08 points, a reader who follows the lines correctly averaged
0.99 on the numeric checks.

## How it was run

- The answer key, checker and rubric were committed before any model saw the
  task, and were not changed afterwards.
- Claude Haiku, Sonnet and Opus, as served on 29 December 2026, each got only
  `instruction.md` and the data files, with a shell and an image viewer.
- The models were told to stay in their own folder. They were not technically
  blocked from leaving it, and their activity logs were not kept.
- Numbers were scored by `tests/check_programmatic.py`. Claude Opus graded the
  reports against the rubric. The automated judge was not used.
- A model that scored 0.5 or lower was run three times in total, to rule out a
  one-off.

## Results

| Model | Run | Numbers | Rubric | Reward |
|---|---:|---:|---:|---:|
| Haiku | 1 | 0.013 | 6/73 | **0.061** |
| Haiku | 2 | 0.000 | 4/73 | **0.038** |
| Haiku | 3 | 0.000 | 4/73 | **0.038** |
| Sonnet | 1 | 1.000 | 73/73 | **1.000** |
| Opus | 1 | 1.000 | 73/73 | **1.000** |

**Difficulty target met.** Haiku failed all three runs. Sonnet and Opus got
every reading right.

**Why Haiku failed.** It measured heights well but lost track of which line was
which. In run 1 it gave Nakuru 1.1%, which is Machakos's true value, and Bomet
8.7%, close to Garissa's true 8.6%. It then reported a confident total of KES
96.9m against a true 89.9m, with the wrong branches on both lists. In runs 2 and
3 its own checks showed the tracing was wrong, so it left the figures blank.
Declining to guess was the better behaviour, but it still scores near zero
because the work was not done.

**What Sonnet and Opus did differently.** Both straightened the page using the
printed gridlines, traced every line in both directions, and drew the result
back over the scan to check it.

## Limits

Sonnet and Opus were run once each. The task has one chart, so it shows that
this skill separates the models, not how often.
