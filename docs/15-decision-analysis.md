# 15: Decision Analysis: Gates, Branches and Expected Outcomes

**Verdict: seven decisions carry this project; four are pre-gated with modelled branches, three are exogenous-event responses with pre-agreed triggers. Every branch's EBITDA is a model-locked figure (docs/13 D-3), so a decision memo restates arithmetic rather than re-litigating opinion.**

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, gates: pytest + voice-lint strict*

## 1. Method

- Each decision carries: trigger, options, quantified outcome per option (model scenario or marginal arithmetic from docs/13 D-ids), cost-to-switch, decision owner, and the evidence that closes it.
- Gated decisions fire at docs/07 gates; exogenous decisions fire on the trigger conditions in docs/14 §5.
- Convention mirrors the Homebite suite: decision memos restate the arithmetic, name rejected alternatives, and are filed against the decision ID.

## 2. Gated decisions

### D1: Site availability (Gate 0, before any spend)

| Option | Outcome | Cost-to-switch |
|---|---|---|
| Vacant, lease terms acceptable | Proceed to Gate 1 | n/a |
| Sitting tenancy or terms unacceptable | **Walk.** Sunk cost = one email | £0 |

Evidence: docs/12 enquiry + landlord reply. Decision owner: Wyatt. No deposit before written answers to asks 1, 6 and 7.

### D2: Late-hours licence outcome (Gate 1)

| Grant | Scenario | EBITDA | Action |
|---|---|---:|---|
| 03:00 | `R-signature-120k` | £16,963 | Plan of record stands |
| 02:00–03:00 | Late window trimmed (recompute on observed hourly profile) | between £16,963 and £1,377 | Proceed; 2 staff → 1 after the trimmed close; marginal maths: each late staff-hour carries ~£70/hr revenue (docs/04 §4), so the clip costs the *tail* hours first; written decision memo required with the recomputed figure |
| < 02:00 | `R-midnight-clip` floor | £1,377 | **Pivot** (owner-operated day/evening box, no staffed late trade) **or walk** |

Pre-agreed before application: this ladder is the answer to committee negotiation, decided when unemotional (docs/04 §5).

### D3: VAT strategy (before menu pricing)

| Option | Scenario | EBITDA | Rejected because |
|---|---|---:|---|
| **Launch priced-for-VAT (signature tier)** | **`R-signature-120k`** | **£16,963** | n/a: plan of record |
| Absorb at lower price points | `R-absorb-115k` | £12,126 | dominated: same hours, less revenue, VAT squeezed out of margin |
| Hold under threshold | `R-cap-88k-ea` | £13,073 | viable only with EA; labour ratio leaves the sector band (docs/11 §1) |
| Post-launch surcharge | `R-reprice-115k` | £19,452 | highest ceiling but demands an announcement the brand cannot afford in month 2 |

### D4: Morning window adoption (after 4-week pilot)

| Result | Action | EBITDA effect |
|---|---|---:|
| >= 15 orders/day | Permanent; 07:30 kept if the 07:30–08:00 bucket >= 2/day (D-8) | +£4–5k/yr |
| 10–15/day | 08:00 Thu–Sat only | ~0 |
| < 10/day | Revert to 10:30 | −£3k avoided |

### D5: Employment Allowance claim (with Gate 3 opinion)

Claim if the accountant's written opinion says the entity is standalone: **+£3.7k/yr** (scenario `R-cap-88k-ea`; on the plan of record the NI is already per-role reduced, so the delta is smaller , recompute at opinion time). If connected: no claim; the register records the opinion as the enforcement point.

## 3. Exogenous-event decisions

### D6: Aggregator (delivery-app) entry

Trigger: rolling 12-week walk-up revenue < 80% of plan. Options: stay app-free (default, docs/05: 30% commission needs a +43% markup, docs/11 §5) vs daytime-only premium listing at +25–30% markup, off before midnight. Decision memo restates the 74% GP vs commission arithmetic.

### D7: Competitor response (Toastie Kitchin or new late entrant)

Trigger: any catchment competitor trading premium food after 23:00 (docs/10 weekly watch). Options: accelerate croque launch and lead all marketing on the chocolate ritual (chosen); or compete on hours (rejected: hours-parity against GDK is a race to the bottom).

### D8: Equipment failure on a trading night

Trigger: press failure. Options: second press from contingency (~£400 used, pre-sourced) vs close the hot line and trade chocolate-only for the night. Default: swap to spare; decision memo filed only if the failure repeats (then: supplier review).
