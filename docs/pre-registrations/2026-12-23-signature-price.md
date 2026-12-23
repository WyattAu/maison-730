# Pre-registration: Signature price increments

Written BEFORE running the analysis (docs/26 #197).

- Date: 2026-12-23
- Owner: Wyatt
- Backlog item: docs/33 refinement 68
- Question: can the Signature chaud carry a higher price than its launch price?
- Hypothesis (falsifiable): a small increase keeps at least 85% of Signature orders (elasticity under 1.2). Falsified if orders fall more than 15%.
- Metric: Signature orders per open hour, in matched two-week arms.
- Decision rule: adopt the increase if orders fall less than 15%; revert otherwise and retest with more theatre (refinement 3) first.
- Stop condition / cost cap: two weeks per arm, one increment at a time.
- Result (filled after): pending - needs a trading unit.
