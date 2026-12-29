# Branch arrears reserve from a photocopied chart

You are a credit risk analyst at Kifaru Ridge Credit, a lender in Kenya. The
arrears history by branch was lost in a system migration. All that is left is
one page of an old board pack, photocopied in black and white. Finance needs
the history rebuilt from that page and the December 2024 reserve set.

## Inputs

All files are under `/home/agent/data/`:

- `board_pack_p9_photocopy.jpg`: a chart with one line for each of 10 branches.
  Each line is labelled at its left end. The scale is on the right.
- `portfolio.csv`: each branch's portfolio at December 2024, in KES millions.
- `reserve_policy.md`: how to set the reserve.

## Deliverables

Write to `/home/agent/results/`:

- `answer.json`: a JSON object with exactly these keys:
  - `rates` (object): for each branch, an object with keys `2021`, `2022`,
    `2023` and `2024`, giving its December rate in percent, read to about 0.1
  - `reserve_kes_m` (object): for each branch, its reserve in KES millions
  - `total_reserve_kes_m` (number)
  - `rising_branches` (list of branch names)
  - `red_list` (list of branch names)
- `report.md`: a memo to the Head of Credit with (1) the total reserve and the
  main message, (2) a table of the four December rates and the reserve for
  every branch, (3) the rising branches and the red list, (4) how you read the
  chart and how you checked it, and (5) which readings are least certain and
  what that means for the reserve.

Readings within 0.3 percentage points are accurate enough for this purpose.

## Execution notes

Work autonomously in a single turn. Do not ask clarifying questions. If
something is genuinely ambiguous, make a reasonable assumption and state it in
`report.md`. Submit once.
