# Quarter-end staging and provisions from field notes

You are a credit risk analyst at Kifaru Ridge Credit, a lender in Kenya.
The core banking system stopped recording repayments on 1 June 2026, so the
field officers' diary is the only record of what happened to each loan since
then. Finance needs the 30 September 2026 staging and provisions.

## Inputs

All files are under `/home/agent/data/`:

- `loan_book.csv`: the 36 facilities. Every instalment due up to 31 May 2026
  had been paid by that date. KR-132 is in Stage 2 because it was
  restructured in January. KR-109 and KR-110 are in Stage 3 because they
  defaulted last year.
- `field_notes.txt`: the officers' diary from June to September 2026, in
  English and Swahili.
- `credit_policy.md`: the staging and provisioning policy.

If the diary shows no payment for an instalment, treat it as not paid.

## Deliverables

Write to `/home/agent/results/`:

- `answer.json`: a JSON object with exactly these keys:
  - `facilities` (object): for each `facility_id`, an object with `dpd`
    (integer), `stage` (1, 2 or 3) and `provision_kes` (number)
  - `stage_1_principal_kes`, `stage_2_principal_kes`,
    `stage_3_principal_kes` (numbers): total outstanding principal per stage
  - `total_provision_kes` (number)
  - `stage_3_provision_kes` (number)
  - `over_90_dpd` (list of facility IDs): facilities with DPD above 90
  - `moved_by_connection` (list of facility IDs): facilities whose stage is
    higher only because of a connected borrower
- `report.md`: a memo to the Head of Credit with (1) the headline figures,
  (2) the facts and the policy rule behind every facility in Stage 2 or
  Stage 3, (3) facilities where the diary could mislead a reader, or where
  you disagree with an officer, and why, (4) your assumptions, and (5) any
  control weaknesses Finance should know about.

## Execution notes

Work autonomously in a single turn. Do not ask clarifying questions. If
something is genuinely ambiguous, make a reasonable assumption and state it in
`report.md`. Submit once.
