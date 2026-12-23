# Pre-registration: late-night premium on the chaud

Written BEFORE running the analysis (docs/26 #197).

- Date: 2026-12-23
- Owner: Wyatt
- Backlog item: docs/33 refinement 9
- Question: does a +£0.50 late-night premium (after 23:15) cost more in volume
  than it earns in margin?
- Hypothesis (falsifiable): at the late window's observed demand, the premium
  raises late revenue. Falsified if late revenue falls by more than the
  margin gained.
- Metric: late-window revenue and orders per open hour, premium nights vs
  control nights, matched on weather and Oran Mor events.
- Decision rule: keep the premium if late revenue rises at an order-count
  fall of less than 20% (the break-even elasticity is roughly -1.1 for a
  10% price rise, from the D11 framework). Remove it otherwise.
- Stop condition / cost cap: four weekends, then decide; do not run it during
  a launch month.
- Result (filled after): pending - needs a trading unit.
