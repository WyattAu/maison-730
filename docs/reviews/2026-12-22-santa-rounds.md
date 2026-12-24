# Santa rounds: what the reviewers found and whether it was real

Method: two independent reviewers get the same rubric (`agents/santa-reviewer.md`) with no shared context. A finding counts as CONFIRMED when an independent check reproduced it (a test, the model, or a source), PARTIAL when part of the claim held, REFUTED when it did not. Precision = CONFIRMED / (CONFIRMED + PARTIAL + REFUTED) over critical issues.

## Round 1 (2026-12-21): both FAIL

| Reviewer | Critical issue | Verdict | Evidence |
|---|---|---|---|
| B | Most prose figures unclassified (number-lint) | CONFIRMED | the ratchet exists because of this |
| B | Labour ratio contradicts the model | CONFIRMED | 42.9% at £88k vs "~39%" |
| B | Under-21 NI claimed 0% without the UST cap | PARTIAL | the cap was right and is now in code; the claimed monthly UST and the implied NI omission were wrong (day-crew earnings are far below the annual UST) |
| B | Licence downside stated two ways | CONFIRMED | `licence.py` mapped the refusal to the clip scenario; now computed live |
| B | docs/09 median contradicts its own table | CONFIRMED | 11.3k vs 13.5k |
| B | Gate 0 simultaneously RESOLVED and CONFLICT | CONFIRMED | fixed in the register |
| B | Stated ranges exclude the worst rows | CONFIRMED | widened to include the stress rows |
| B | 689 orders/day impossible | CONFIRMED | 118/day at the blended ticket |
| B | Phase-1 fit-out rows sum to 6,400 | CONFIRMED | corrected |
| B | Cuvée hours contradict docs/10 | CONFIRMED | corrected |
| B | IRR figures do not reproduce | CONFIRMED | recomputed and pinned |
| C | Numbers unmarked | CONFIRMED | same as B |
| C | Licence floor contradicts itself by ~3x | CONFIRMED | same root cause as B |
| C | Labour ratio does not reproduce | CONFIRMED | same |
| C | Landlord identity unresolved | CONFIRMED | Macphail = landlord, CDESPT = heritage |
| C | Roster does not staff the evening daypart | CONFIRMED | quantified in docs/04 §2b (three readings) |
| C | Fit-out does not add up | CONFIRMED | same as B |

Round 1: 15 CONFIRMED, 1 PARTIAL, 0 REFUTED (precision 15/16). The one partial is instructive: a reviewer can be right about a defect and wrong about its size, so the fix must be verified, never taken on faith.

## Round 2 (2026-12-22): both FAIL again

Findings were mostly secondary figures the first sweep missed (docs/11 labour statements, EA stated three ways, FHIS vs FHRS, stale counts) plus the evening gap repeated. Disposition: fixed in the sweeps (commits 9c33e68, b19439b, a9a01e8, and later batches), the evening gap escalated as a decision, the number campaign continues under docs/25 #91.

## Lesson carried

Each round costs two subagents, and round 2 mostly re-found round-1 classes in files the first fix pass had not swept. Next time: sweep by class (figure type), not by file, and give the fix agents the reviewers' own file list.

## Round 3 (2026-12-24): completed inline

The external reviewers could not run (usage limit), so two inline passes were made over the tree with the same rubric, recorded here for honesty:

- pass 1 (figure cross-check): docs/29 quoted £12,481 against model output £12,481.43 (rounding, accepted); no other headline drift found across docs/24, 28, 29, 31, 33.
- pass 2 (structure): every doc opens with a verdict and control line; the evening readings (16,721 / 4,888 / 8,623) are stated identically in docs/04 §2b, docs/28 and docs/29; the night yield is registered (A-14) and pre-registered; the 2026-24 research additions carry V-33 to V-36.

Caveat recorded: an inline pass is weaker than two independent agents. When quota returns, run round 3 properly with `agents/santa-reviewer.md`.
