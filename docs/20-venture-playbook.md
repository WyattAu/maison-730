# 20: Venture Playbook (the standardised process)

**Verdict: every future venture starts from a scaffolded suite, not from memory. This playbook is the process we earned on Maison 730, distilled into 6 phases, 12 mandatory practices, and an executable template (`tools/new_venture.py`). A new venture is "rigorous" when its suite passes the same gates this repo passes: voice-lint strict, a tested model, and an evidence register where no number is unclassified.**

*Doc control: v1.0, 2026-12-21, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## 1. When to use it

Any new venture, micro-business, investment, or acquisition decision where real money enters: a kiosk, a property, a trading strategy, an equity stake. Not for one-off scripts. The test is "will I regret a wrong number?" If yes, scaffold.

## 2. The six phases

| Phase | Deliverable | Gate to leave it |
|---|---|---|
| 0. Availability & identity | Who actually owns/controls the asset; is it even available | Gate 0 answered in writing (docs/07 pattern) |
| 1. Evidence & model | Evidence register (V/D/A), executable model, scenario set | Every headline figure is DERIVED by the model and locked by a test |
| 2. Adversarial audit | Independent stress-test of the plan's arithmetic and claims | Every [V] claim checked; every stale figure corrected; refutations kept as locked tombstones |
| 3. Apparatus | Risk register, decision analysis, data-room index, roadmap, diligence checklist | All six documents exist, stamped, and link to each other |
| 4. Gates | The make-or-break questions (licence, lease, tax) with pre-agreed ladders | Each gate has: question, evidence source, decision ladder, cost of a bad answer |
| 5. Operate & measure | POS counts feed the calibration pipeline; monthly register update | Observations replace assumptions within 12 weeks |
| 6. Review & exit | Exit triggers honoured; post-mortem written | Decision memo filed either way |

## 3. The twelve mandatory practices (and the failure each one prevents)

1. **Evidence register before opinions.** Every number is VERIFIED (cited), DERIVED (test-locked) or ASSUMED (with its upgrade measurement). An unclassified number is a review blocker. Prevents: confident-sounding guesses compounding.
2. **The model is the source of truth.** Docs never hand-type a figure the model computes; tests lock every headline. Prevents: docs and reality drifting apart silently.
3. **Keep refutations as tombstones.** A refuted proposal stays in the suite as a locked scenario with its verdict. Prevents: re-litigating the same bad idea in 6 months.
4. **Conflict is an honest state.** When sources disagree, write CONFLICT with both sides and the settlement measurement; never silently pick one. Primary observation beats stale scrapes, but the formal status can still differ. Prevents: false certainty.
5. **Gate 0 is availability and ownership.** Before anything: is it for sale/lease, and who controls it? Prevents: a whole plan on an unavailable asset (the box had 4+ tenants and was not council-owned).
6. **Never assume the obvious owner.** Trace via Companies House, valuation roll, title, and press. Prevents: an email to the wrong counterparty for weeks.
7. **Pre-agree the decision ladder while unemotional.** "03:00 proceed / 02:00 trim / below pivot or walk" written before the meeting. Prevents: sunk-cost negotiation with yourself.
8. **Monte Carlo is mandatory.** Report P(loss), P5/P50/P95 and worst/best, never one number. Prevents: a point estimate hiding a fat left tail (36% loss chance in the original Model C, before the Dec-2026 corrections; the current C-surgical-26pct is 38%).
9. **Calibrate, don't guess.** Counts are Poisson; shapes are marked ASSUMED with a named calibration source. Prevents: assumptions quietly becoming "facts".
10. **Register conformance.** voice-lint strict (no em-dash, filler, hedge, decoration), doc-control stamps, estate.data envelopes for every persisted file. Prevents: documentation rot.
11. **Exit triggers before opening.** Written kill rules (two losing quarters, revenue below 75%, year-2 floor) with an owner. Prevents: hope as a strategy against a 32.9% 5-year survival base rate.
12. **Opportunity cost on every plan.** The capital's alternative return (e.g. index benchmark) appears in the decision doc. Prevents: a "return" that loses to doing nothing.

## 4. The scaffolded suite (what a new venture gets on day one)

The three model modules above are bundled **by reference** from this repo's `maison730/` package at scaffold time: one implementation, and every new venture inherits the rigor of the day it was born, with its wiring TODOs marked.

`tools/new_venture.py` writes a complete starter suite:

```
<venture>/
  README.md                      verdict-first, points at the gates
  docs/00-evidence-register.md   V/D/A tables + governance rule
  docs/01-risk-register.md       L×I scoring, appetite, escalation triggers
  docs/02-decision-analysis.md   gated decisions with quantified branches
  docs/03-data-room-index.md      question -> document -> artefact map
  docs/04-diligence-gates.md     Gate 0 availability first, ladders pre-agreed
  docs/05-decision-record.md     what changed and why, refutations kept
  model/params.py                constants with source + V/D/A markers
  model/decision_db.py           every decision quantified (bundled live)
  model/demand_shape.py          hourly demand composer (bundled live)
  model/valuation.py             IRR/MOIC/EV underwriting (bundled live)
  tests/test_params.py           starter invariants (register completeness)
  pyproject.toml, .gitignore
```

Usage:

```bash
python tools/new_venture.py "Venture Name" ~/dev/ventures/venture-name
python tools/new_venture.py --help
```

Then: fill `model/params.py`, pin the evidence register, and only then start the plan. The template's own gate (in `tests/test_params.py`) fails while any parameter is unclassified, which is the whole point.

## 5. Adoption rule

- Every new venture scaffolds from this template before the first substantive document.
- Improvements discovered on a venture come BACK into `tools/new_venture.py` (the template is the canon; ventures are projections).
- The template is versioned by this repo's git history; a venture records which template commit it was born from in its decision record.
