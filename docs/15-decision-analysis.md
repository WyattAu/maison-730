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
| 03:00 | `R-signature-120k` | £16,721 | Plan of record stands |
| 02:00–03:00 | Late window trimmed (recompute on observed hourly profile) | between the 03:00 and 02:00 rows in §4 | Proceed; keep the two-staff late shift (docs/05) and trim the window; marginal maths: each late staff-hour carries ~£70/hr revenue (docs/04 §4), so the clip costs the *tail* hours first; written decision memo required with the recomputed figure |
| < 02:00 | midnight grant or refusal (§4 rows) | see §4 | **Pivot** (owner-operated day/evening box, no staffed late trade) **or walk** |

Pre-agreed before application: this ladder is the answer to committee negotiation, decided when unemotional (docs/04 §5).

### D3: VAT strategy (before menu pricing)

| Option | Scenario | EBITDA | Rejected because |
|---|---|---:|---|
| **Launch priced-for-VAT (signature tier)** | **`R-signature-120k`** | **£16,721** | n/a: plan of record |
| Absorb at lower price points | `R-absorb-115k` | £11,550 | dominated: same hours, less revenue, VAT squeezed out of margin |
| Hold under threshold | `R-cap-88k-ea` | £13,073 | viable only with EA; labour ratio leaves the sector band (docs/11 §1) |
| Post-launch surcharge | `R-reprice-115k` | £18,925 | highest ceiling but demands an announcement the brand cannot afford in month 2 |

### D4: Morning window adoption (after 4-week pilot)

| Result | Action | EBITDA effect |
|---|---|---:|
| >= 15 orders/day | Permanent; 07:30 kept if the 07:30–08:00 bucket >= 2/day (D-8) | +£4–5k/yr |
| 10–15/day | 08:00 Thu–Sat only | ~0 |
| < 10/day | Revert to 10:30 | −£3k avoided |

### D5: Employment Allowance claim (with Gate 3 opinion)

Claim if the accountant's written opinion says the entity is standalone: **+£4,197/yr** (scenario `R-cap-88k-ea`; on the plan of record the NI is already per-role reduced, so the delta is smaller , recompute at opinion time). If connected: no claim; the register records the opinion as the enforcement point.

## 3. Exogenous-event decisions

### D6: Aggregator (delivery-app) entry

Trigger: rolling 12-week walk-up revenue < 80% of plan. Options: stay app-free (default, docs/05: 30% commission needs a +43% markup, docs/11 §5) vs daytime-only premium listing at +25–30% markup, off before midnight. Decision memo restates the 74% GP vs commission arithmetic.

### D7: Competitor response (Toastie Kitchin or new late entrant)

Trigger: any catchment competitor trading premium food after 23:00 (docs/10 weekly watch). Options: accelerate croque launch and lead all marketing on the chocolate ritual (chosen); or compete on hours (rejected: hours-parity against GDK is a race to the bottom).

### D8: Equipment failure on a trading night

Trigger: press failure. Options: second press from contingency (~£400 used, pre-sourced) vs close the hot line and trade chocolate-only for the night. Default: swap to spare; decision memo filed only if the failure repeats (then: supplier review).

## 4. D2 quantified: the licence as a probability distribution

`maison730/licence.py` models the licence outcome as a distribution over grant levels, values each with the model (03:00 reproduces the plan of record exactly, test-locked), and computes the expected value. The probabilities are a planning estimate (A-7; upgrade = the pre-application meeting).

| Outcome | P (prior) | EBITDA |
|---|---:|---:|
| Refused / no late trade | 10% | £1,005 |
| Midnight | 12% | £4,117 |
| 01:00 | 10% | £8,381 |
| 02:00 | 23% | £12,672 |
| 03:00 | 45% | £16,721 |

**E[EBITDA] = £11,872, sd £5,565.** Note the midnight outcome is £4.1k, not the £1.0k refusal floor: clipping late hours also cuts wages. The floor applies only to refusal.

**Maximising P(03:00):** five levers, each an action in docs/07, shift the prior to P(03:00) = 62% (capped), lifting E[EBITDA] to **£13,953 (+£2,082)**:

| Lever | ΔP (A) |
|---|---:|
| Pre-app meeting settles the officer position before applying | +6pts |
| Zero-fryer / no-alcohol / no-music profile in the application | +5pts |
| Managed-queue + litter plan agreed with the ward councillor | +4pts |
| Heritage-stewardship framing (HES reuse guidance cited) | +2pts |
| Apply with the Butter Box vacancy visible, not a contested tenancy | +1pt |

The pre-app meeting is the biggest single lever and also the measurement that replaces every A-marked probability above with the officer's actual position.

## 5. The decision database

Every decision above (plus the pricing and machine calls) is registered in `maison730/decisions.py` - executable, each carrying a `compute()` that re-derives its impact from the model - and loaded into `data/decisions.db` by `python -m maison730.decision_db init`. The estate.data snapshot `data/decisions.seed.json` is compared against the registry by the test suite, so the stored numbers and the model cannot disagree and queried with `report` (largest absolute EBITDA impact first). Each row: id, title, status (decided / pending / gate / rejected / exogenous), EBITDA impact, EV delta where a distribution exists, the probability statement, a V/D/A confidence marker, and the evidence pointer. The register rule applies: a decision without a marker and an evidence pointer cannot be stored (schema CHECK + tests).

Current top of the report:

| ID | Status | EBITDA | EV delta | Confidence |
|---|---|---:|---:|---|
| D13 vegetarian claim at retail cheese price | rejected unless wholesale <£20/kg | −£19,310 | n/a | D |
| D1 lease the box | pending (availability A-11) | +£16,721 | n/a | A |
| D3 launch priced for VAT | decided | +£16,721 | +£5,172 | D |
| D2 licence to 03:00 | pending (pre-app) | +£11,872 | +£2,082 | A |
| D5 Employment Allowance | gate: tax opinion | +£1,625 | n/a | A |
| D11 chaud +£0.50 | gate: month-1 A/B | +£897 (at e=-0.8) | +£2,976 | A |
| D4 morning pilot | gate: 15 orders/day | −£1,529 at conservative demand | n/a | D |
| D9 seven-day mornings | gate: 16 orders/day Mon–Wed | −£3,098 at conservative demand | n/a | D |
| D12 baklava price cut | rejected | −£1,343 | n/a | D |
| D10 used press purchase | decided | n/a (CapEx) | n/a | A |
| D14 aggregator entry | exogenous trigger | n/a | n/a | A |

The two rows worth staring at: **D13 is the largest single number in the suite** (the veg claim decision is worth 19k/yr), and **D1/D2 are each worth more than the entire fit-out budget annually** but rest on A-level evidence doors (the lease reply and the pre-app meeting).

## 6. The LHC process, verified (2026-12-24)

The Glasgow guidance page confirms the mechanics behind the ladder: any premises selling food between 23:00 and 05:00 needs a Late Hours Catering Licence; a grant runs 3 years; policies are 04:00 city centre, 03:00 outwith the centre and midnight in tenements; applications get a 28-day consultation (Police Scotland, Environmental Health, Planning, councillors and the community council are notified) plus a 21-day site notice; straightforward applications are granted without a committee hearing in 3-4 months. Practical reading: the application should go in only once the premises can pass an Environmental Health inspection, and the community council receives notice automatically, which is why the introduction in docs/34 §9 happens before, not after.
