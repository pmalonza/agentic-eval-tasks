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

## Swahili entries and translations

For reviewers. The models saw the diary without translations.

| Diary entry | Swahili | English |
|---|---|---|
| 11/06 AO | Barasa amepata ajali karibu na Kanduyi. Yeye yuko salama, ni mguu tu, lakini pikipiki imeharibika vibaya. | Barasa has had an accident near Kanduyi. He is safe, it is only his leg, but the motorcycle is badly damaged. |
| 26/06 NM | Upendo walilipa elfu thelathini na tano jana. | Upendo paid thirty-five thousand yesterday. |
| 28/06 AO | Barasa hajalipa. Anasema angelipa leo kama pikipiki ingekuwa inafanya kazi. | Barasa has not paid. He says he would pay today if the motorcycle were working. |
| 02/07 NM | Ibrahim hajatuma. Anasema atatuma kesho. | Ibrahim has not sent anything. He says he will send it tomorrow. |
| 20/07 AO | Cheque ya Mercy imerudi, akaunti haikuwa na pesa. | Mercy's cheque has come back, the account had no money. |
| 24/07 NM | nyama | meat (the payment reference that points to the butcher) |
| 29/07 NM | Upendo mwezi huu hawajalipa chochote, mahindi hayajauzwa. | Upendo have not paid anything this month, the maize has not been sold. |
| 30/07 AO | Barasa ametuma elfu mbili. | Barasa has sent two thousand. |
| 03/08 NM | Anasema biashara ni mbaya. | He says business is bad. |
| 05/08 CK | Halima hakulipa. Duka limefungwa kwa muda, mwenye nyumba anatengeneza paa. | Halima did not pay. The shop is closed for a while, the landlord is repairing the roof. |
| 12/08 CK | Kipkemboi ameuza shamba lote na kuhamia Mbale na familia yake. | Kipkemboi has sold the whole farm and moved to Mbale with his family. |
| 15/08 NM | Binti wa Syombua anasema mama yuko Mombasa, atalipa akirudi. | Syombua's daughter says her mother is in Mombasa and will pay when she returns. |
| 28/08 NM | Upendo walilipa nusu tarehe ishirini na tano. | Upendo paid half on the twenty-fifth. |
| 01/09 CK | Halima amefungua duka tena, paa ni mpya. | Halima has opened the shop again, the roof is new. |
| 26/09 NM | Upendo walilipa elfu hamsini jana. | Upendo paid fifty thousand yesterday. |
| 30/09 AO | Beatrice atalipa kesho. Barasa hapokei simu. | Beatrice will pay tomorrow. Barasa is not answering his phone. |

One grammar slip was corrected after the runs: "Binti ya Syombua" is now "Binti
wa Syombua". The meaning and the answer key did not change.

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
