# Pre-registration: classic chaud at £4.90

Written BEFORE running the analysis (docs/26 #197).

- Date: 2026-12-23
- Owner: Wyatt
- Backlog item: docs/33 refinement 14
- Question: is £4.90 better than £4.80 for the classic chaud, given the
  comparables put it at the 0th percentile?
- Hypothesis (falsifiable): the extra £0.10 keeps at least 90% of the orders
  (elasticity under 1.05). Falsified if orders fall more than 10%.
- Metric: classic chaud orders per open hour, two-week A/B by daypart.
- Decision rule: adopt £4.90 if order count falls less than 10%; otherwise
  hold £4.80 and revisit at +£0.50 (D11).
- Stop condition / cost cap: two weeks per arm; stop early on any complaint
  pattern that names price.
- Result (filled after): pending - needs a trading unit.
