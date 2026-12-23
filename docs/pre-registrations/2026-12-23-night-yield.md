# Pre-registration: night yield on an added late night

Written BEFORE running the analysis (docs/26 #197). An analysis without a
pre-registration is exploratory and must be labelled so.

- Date: 2026-12-23
- Owner: Wyatt
- Backlog item: docs/30 #293 (registers A-14 in docs/13)
- Question: does an added late night (Thu or Sun, 23:15-03:00) draw 60% of a
  Fri/Sat late night's revenue, the assumption the scaling case leans on?
- Hypothesis (falsifiable): the added night's revenue is at least 60% of a
  Fri/Sat late night. Falsified if it is below 40%.
- Metric and how it is computed: counted orders and ticket for one full
  added night, as revenue = orders x mean ticket, compared with the same
  night's Fri/Sat average over the same month. Recorded as an estate.data
  observation set (the format `data/observations.example.json` shows).
- Decision rule: at 60% or above, keep the extra nights in the scalable
  unit. Between 40% and 60%, model them at the measured yield. Below 40%,
  remove them: the model shows the extra nights lose money there.
- Stop condition / cost cap: one counted night per candidate day; stop
  after two nights if both are below 40%. Cost is one staffed night.
- Result (filled after; link the commit): pending - needs a trading unit.
