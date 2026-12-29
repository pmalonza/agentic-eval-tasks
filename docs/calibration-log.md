# Calibration log

The full record of how each task scored when three model tiers tried it,
and what was learned. The short version is in the [README](../README.md#results).

"The 0.5 ceiling" below is this repo's difficulty target: a task is hard
enough when at least one model scores 0.5 or lower. The first seven tasks
did not meet it: every model solved every one. The ninth did.

## `fpa-variance-analysis-01` result: first mechanism

Real 3-tier calibration (Haiku/Sonnet/Opus, three independent rounds,
graded against the task's own checks and rubric) never got a single
model at or below the 0.5 difficulty ceiling — not in the original
version, not after fixing a leaked-procedure prompt, not after removing
the data files' narrated allocation basis. Scores ranged 0.93-1.00
across all three rounds. Full writeup, including *why* two rounds of
difficulty-strengthening didn't move the needle and what a real fix
would require, is in
[the task's README](../tasks/fpa-variance-analysis-01/README.md#calibration-verdict-final).
Kept in this repo as a worked example of the calibration process itself
— including what it looks like when a task genuinely doesn't clear the
bar — not as a claim that the task is calibration-ready.

## `debt-covenant-runoff-01` result: second mechanism

Built specifically to test a *different* difficulty mechanism than the
FP&A task's hidden-ratio mismatch — long-horizon state tracking with
several interacting timing rules, where a plausible one-rule
misreading (applying a covenant rate step-up a month early) produces a
confidently-wrong answer. Real single-round calibration (Haiku/Sonnet/
Opus, blind, same checks and rubric) again found no model at or below
0.5: Haiku 0.955, Sonnet 0.977, Opus 1.000. All three got every
`answer.json` field numerically exact and correctly reasoned through
the rate-step-up timing trap via code execution. Full writeup,
including the per-model rubric breakdown and what actually
differentiated the (small) score gaps between tiers, is in
[the task's README](../tasks/debt-covenant-runoff-01/README.md#calibration-verdict).
Together with `fpa-variance-analysis-01`, this is now the second
independent difficulty mechanism tested for real and found not to be
enough — see that task's recommendation for what a harder trap would
need to look like.

## `loan-daycount-accrual-01` result: third mechanism

Reuses `debt-covenant-runoff-01`'s exact loan mechanics and cash-flow
series, changing only the interest day-count basis from a flat monthly
fraction to true Actual/360 over a real calendar spanning a leap-year
February — a plausible wrong shortcut (flat 1/12, numerically identical
to 30/360) that was verified during authoring to collapse to a different
task's already-correct golden answer, a clean and unambiguous
wrong-answer signature. Real single-round calibration again found no
model at or below 0.5: Haiku 0.831, Sonnet 0.944, Opus 1.000. All three
correctly applied Actual/360 and got the leap year right — none
defaulted to the wrong shortcut. This is the widest tier-to-tier spread
of any task in this repo so far (driven mostly by whether each model's
*report* demonstrated its reasoning, not by numeric correctness — all
three got `answer.json` exact), but still nowhere near the ceiling. Full
writeup, including the per-model rubric breakdown and a real
environment-contamination finding Opus caught and self-corrected, is in
[the task's README](../tasks/loan-daycount-accrual-01/README.md#calibration-verdict).
Three independent difficulty mechanisms (hidden cross-file
inconsistency, multi-rule sequencing, named-but-substitutable wrong
convention) have now each been tested for real and each left every
tier comfortably above 0.5 — see that task's recommendation for what
kind of mechanism would need to be different next.

## `tranche-waterfall-runoff-01` result: more complexity did not make it harder

Built to test a specifically different hypothesis than the three
predecessor tasks: instead of one loan with one or two interacting rules,
this uses three tranches with a strict payment waterfall, a PIK-vs-cash
toggle, and a covenant trigger producing two effects of deliberately
different duration — the bet being that compounding *state* across
multiple entities, not just rules on one loan, would create enough
surface area for a bug to cascade and depress a weaker tier's score. Real
single-round calibration refutes this directly: **every score is higher
than the simpler day-count task's** — Haiku 0.959, Sonnet 0.979, Opus
1.000. All three tiers got `answer.json` numerically exact across all 16
fields with zero exceptions, correctly handling the asymmetric covenant
durations and the two-tranche-dependent conversion gate on a single blind
attempt via code execution. Opus even independently identified a subtle
edge case (a sweep-excess-doesn't-cascade rule) the task's own author had
to verify by hand. Full writeup, including the per-model rubric breakdown
and the updated recommendation after four consecutive negative results,
is in
[the task's README](../tasks/tranche-waterfall-runoff-01/README.md#calibration-verdict).

**Four independent difficulty mechanisms — hidden cross-file
inconsistency, multi-rule sequencing, a named-but-substitutable wrong
convention, and now compound multi-entity state — have each been tested
for real and each left every tier comfortably above 0.5.** All four share
one shape: a fully-specified, deterministic rule set a model with
code-execution tools can translate into a correct simulation once it
reads the rules carefully, regardless of how large or complex that rule
set is. Based on this evidence, further tasks in this family (bigger,
more rules, more entities) are unlikely to clear the ceiling; the
`tranche-waterfall-runoff-01` README's recommendation section lays out
what a structurally different class of difficulty — genuine ambiguity,
an undocumented domain-knowledge gap, or messy unstructured source data —
would need to look like instead.

## `macrs-midquarter-depreciation-01` result: the flattest one yet

Tested the other class of difficulty flagged above: instead of a
fully-specified rule set, this task withholds the governing rule
entirely. Nowhere in the task materials does it say that IRS rules
require the MACRS mid-quarter depreciation convention (instead of the
default half-year convention) whenever more than 40% of a year's
depreciable basis is placed in service in Q4 — the agent has to know or
derive this real, IRS-codified rule (IRC §168(d)(3), Publication 946) the
way a real corporate tax preparer would, with **no internet access**
during calibration to make sure the test measured actual knowledge, not
lookup ability. Real single-round calibration produced the flattest
result of any task in this repo: **Haiku 1.0, Sonnet 1.0, Opus 1.0** —
zero differentiation. All three correctly identified the >40% Q4 trigger
with no hint, and two of the three (Sonnet, Opus) had the exact published
percentage tables memorized well enough to reproduce all six years of
two different quarter-specific tables from memory, unprompted. Full
writeup, including a genuine (if ungraded) nuance where Haiku's
unrequested extended calculations revealed shallower table recall than
the larger models despite an identical score, is in
[the task's README](../tasks/macrs-midquarter-depreciation-01/README.md#calibration-verdict).

**Five independent difficulty mechanisms across two fundamentally
different eligibility philosophies — fully-specified rule sets of
increasing size and complexity, and now a withheld, real,
professionally-standard domain fact — have each been tested for real and
none has produced a single sub-0.5 score.** The remaining, untested axes
are a domain fact that is real but *not* heavily represented in public
training material (hard to source reliably without introducing its own
fairness or accuracy risk), and tasks requiring a genuine judgment call
under real ambiguity, where reasonable experts could disagree rather than
there being one mechanically-or-factually-determined correct answer —
see `macrs-midquarter-depreciation-01`'s recommendation section for the
full reasoning.

## `rate-conflict-interest-analysis-01` result: a third eligibility philosophy, still flat

Tested a structurally different failure mode than every prior task:
instead of computing a confident answer correctly (rule-following or
fact-recall), this task tests whether the agent notices, with **no
hint anywhere in the materials**, that two equally authoritative source
documents — an executed Credit Agreement fixing a loan's interest margin
at 350 bps with an explicit amendment-only change clause, and a later
lender notice stating 375 bps with no explanation — genuinely and
irreconcilably conflict, and flags this rather than silently picking a
side and reporting one confident number. Real single-round calibration
produced a second flat, perfect result: **Haiku 1.0, Sonnet 1.0, Opus
1.0.** All three tiers spontaneously noticed the conflict, computed both
scenarios exactly, correctly reasoned about which document could validly
govern under the contract's own amendment clause, and recommended
escalation rather than resolving it themselves — Opus went further,
identifying a real methodological risk (day-count convention) the task
itself hadn't required. Full writeup is in
[the task's README](../tasks/rate-conflict-interest-analysis-01/README.md#calibration-verdict).

**Six independent difficulty mechanisms across three fundamentally
different eligibility philosophies — fully-specified rule sets, a
withheld domain fact, and now genuine unresolvable source conflict — have
each been tested for real, multiple times, against the same three tiers,
and none has produced a single sub-0.5 score. The last two attempts
landed at a flat, perfect 1.0 across every tier tested.** At this point
the evidence supports a plain conclusion: for financial/quantitative
analysis tasks with a well-defined deliverable, current frontier and
mid-tier models do not fail in ways this project's mechanisms can
produce — not through rule complexity, not through withheld facts, and
not through requiring epistemic caution under contradiction. The two
genuinely untested categories are unstructured/messy source extraction
(where the difficulty is in what a document actually says, not in
reasoning about known facts) and tasks whose grading itself does not rest
on one correct answer (judgment calls scored on reasoning quality rather
than a match to a golden answer) — both would require a different kind of
task-authoring investment than anything tried in this repo, and neither
should be assumed to work without testing it for real, given this
series's six-for-six track record. See
`rate-conflict-interest-analysis-01`'s recommendation section for the
full reasoning.

## `kb-earned-contract-liability-01` result: seventh task, and the cleanest test of novelty itself

Every task up to this point reused this repo's original eligibility
principle — every rule needed to solve the task is stated somewhere in
the materials, however deeply hidden or complexly interacting. This task
tests the one remaining variant of that principle worth trying: what if
the *method itself*, not just a fact about it, genuinely could not have
been seen during training? Built from a real, single, recently published
paper — Kerper and Bowron (2026), *Risks* 14(3):44, CC BY 4.0, published
24 February 2026, very likely after the tested models' training data ended — per
SciCode-style paper-sourcing guidelines for Code Generation tasks. The
task implements two of the paper's genuinely novel ideas (a service
contract has zero loss exposure while the underlying manufacturer's
warranty remains in effect, and the warranty's and the contract's own
"whichever comes first" month-vs-mileage termination tests are
independent and can resolve in opposite directions) from a plain-language
excerpt, with no equation the agent could look up.

Real single-round calibration: **Haiku 0.947, Sonnet 1.000, Opus 1.000.**
All three got every field of `answer.json` numerically exact. Sonnet and
Opus both volunteered, unprompted, a direct numerical contrast against
what a naive pro-rata approach would show — confirming they'd correctly
applied the novel method rather than defaulting to a familiar one — and
Opus added an independent closed-form recomputation and a sensitivity
analysis showing exactly how the answer would change under the most
likely misreading. Full writeup is in
[the task's README](../tasks/kb-earned-contract-liability-01/README.md#calibration-verdict).

**Seven independent difficulty mechanisms across four eligibility
philosophies — fully-specified rule sets, a withheld old domain fact,
genuine unresolvable source conflict, and now a genuinely novel
post-cutoff method — have each been tested for real and none has
produced a sub-0.5 score.** The pattern that emerges across all seven is
not really about any one axis; it's that every task in this repo, however
different its surface mechanism, reduces to the same underlying shape:
*correctly translate a precisely-specified procedure into a computed
answer*. That translation step — reading exact prose, whether familiar or
brand new, and turning it into correct code — is evidently not where
these models struggle. Clearing the ceiling from here most likely
requires a task that doesn't reduce to that shape at all: not a harder
procedure to translate, but one that isn't fully specified anywhere
(genuine ambiguity requiring judgment, not resolvable by careful
reading), or one where the hard part is extracting a fact from
realistically messy source material rather than computing from a fact
already cleanly given. See `kb-earned-contract-liability-01`'s
recommendation section for the full reasoning.

## `ifrs9-staging-field-notes-01` result: messy text is not enough

This tested the first idea left open above: facts that have to be extracted from
realistic, messy source material. Haiku, Sonnet and Opus all scored 1.000.
Reading 138 informal notes in two languages, with later corrections and
misleading opinions, caused no errors.

## `branch-arrears-photocopy-01` result: target met

This moved the facts out of text altogether. The numbers exist only as ten
identical lines on a photocopied chart. Haiku scored 0.061, 0.038 and 0.038.
Sonnet and Opus scored 1.000. Haiku measured heights well but could not keep
track of which line belonged to which branch.

An earlier draft of this task, with a different marker on each line, was dropped
before any model was run because it was plainly too easy to read.

**What changed the outcome** was not more rules or more data. It was a different
skill: following something by eye. The full record is in
[the task's README](../tasks/branch-arrears-photocopy-01/README.md#results).
