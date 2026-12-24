# 31: Franchise Pack (readiness checklist and the standard unit P&L)

**Verdict: the format is franchiseable only when six things exist: a proven unit, a registered trademark, a training module, a controlled supply chain, the standard P&L below, and a written agreement. Today one of the six is done (the P&L template); the rest are open and tracked in docs/30.**

*Doc control: v1.0, 2026-12-23, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## 1. Franchise readiness (docs/30 #256)

| Requirement | Status | Evidence or next action |
|---|---|---|
| A proven, profitable unit with paid staff | OPEN | the evening reading must be settled (docs/04 §2b) |
| Registered trademark (classes 30, 43, 35) | OPEN | UKIPO search then Madrid (#271) |
| Training academy (curriculum, certification) | OPEN | #264 |
| Controlled supply chain (one chocolate spec, one press, one dispenser) | PARTIAL | supplier DB ranked; second sources pending |
| Standard unit P&L | DONE | §2 below |
| Franchise agreement (royalty, ad fund, territory, termination) | OPEN | term sheet #257 |
| Franchisee selection scorecard | OPEN | #265 |
| Jurisdiction matrices (tax, allergens, late hours, franchise law) | PARTIAL | GB verified, 8 markets TODO (`maison730/jurisdictions.py`) |
| Brand system (identity, packaging, signage) | OPEN | #275 |

## 2. The standard unit P&L (docs/30 #263)

One page, the same line names the model uses, filled monthly by every unit:

| Line | Definition | Target |
|---|---|---|
| Revenue: day / evening / late | POS by daypart | late >= 44% |
| Orders and mean ticket | POS | ticket from docs/03 |
| COGS | purchases +/- stock, by category | 26% all-in |
| Waste | discarded stock at cost | <= 2.5% |
| Wages: day crew (under-21) | hours x base + holiday + NI + pension | 25 h/wk |
| Wages: senior crew | hours x base + holiday + NI + pension | overnight + prep |
| Overheads | rent, utilities, waste contract, insurance, CCTV, accountant, licensing | docs/04 §3 |
| VAT | output minus input recovery | per the pricing strategy |
| **EBITDA** | the model's definition | plan: £16,721 owner-staffed, £8,623 paid-staff conservative |
| Staff-hour yield | revenue / staff-hour | late is about three times the evening |
| Labour ratio | wages / revenue | 34.2% plan, sector 30-35% |
| Break-even revenue | closed form (`feasibility.break_even`) | £90,712 at plan |
| Queue utilisation | orders per open hour / cap | <= 60% of the single-queue cap |
| Payback | capital / annual EBITDA | <= 2 years |

The monthly rule from the escalation triggers (docs/14): two consecutive losing quarters forces a strategic review, and a rolling 12-week revenue below 75% of plan cuts to the capped roster.

## 3. Franchise agreement term sheet (draft heads)

| Term | Opening position |
|---|---|
| Royalty | 5% of unit revenue |
| Brand fund | 2% of unit revenue |
| Supply chain | franchisees buy couverture, cups and core SKUs through the network at a margin inside the unit P&L |
| Territory | exclusive within the scored catchment (docs/30 #258 method) |
| Term and renewal | 5 years, renewal on meeting the audit floor |
| Audit | quarterly mystery-shop and accounts review; two failed audits is a termination event |
| Termination | material breach, allergen concealment, or brand damage, with cure periods in writing |

## 4. Commissary and equipment

Central prep saves labour per unit and adds logistics; the model already carries a central cost line in `scale.chain`, and the commissary decision is a threshold on unit count, not a day-one purchase. Equipment is one spec everywhere: one twin press, one 10L dispenser family, one under-counter fridge; spares interchange across units (docs/30 #284). The realistic fit-out total is well under the £7,200 ceiling (docs/11 §9).

## 5. Training academy (curriculum)

| Module | Hours | Passed when |
|---|---|---|
| Brand and the box story | 2 | can tell the heritage story in 60 seconds |
| Drinks and croques | 8 | a 90-second ticket, timed |
| Late window and safety | 4 | lone-working and late-night drills signed off |
| Allergens and PPDS | 3 | written test, zero wrong answers |
| Cash, stock and the unit P&L | 3 | can close a day and read the sheet |

## 6. Franchisee selection scorecard

Capital in place for fit-out plus three months of fixed costs; trading experience or a hired manager with it; local knowledge of the named catchment; agreement to the audit and supply terms in writing. One failed criterion is a no, however keen the applicant.

## 7. Brand, localisation and structure

The Glasgow box is the flagship and the proof; the chain trades under a place-independent name (docs/30 #274). Visual identity is one system: the sign, the cup, the packaging. Menu localisation keeps the core (chaud and croque formats) and varies flavour and the summer pivot by climate; tax, allergen lists and wage floors come from `maison730/jurisdictions.py` per market. Structure: a UK holding company, per-country subsidiaries where sales tax or franchise law requires, master franchisees where the late licence cannot be held centrally.

## 8. City launch playbook

Ten weeks out: Google Business Profile created with opening-soon hours, domain and handles locked. Six weeks out: Hillhead-style community council introduction, venue and hotel partners visited, creator list of four to six local accounts with codes. Two weeks out: press release with the heritage angle and photos. Opening week: creators hosted, review QR at the hatch, first review responses within a day. Quarterly after: mystery-shop audit and the KPI sheet (docs/33 refinement 48).
