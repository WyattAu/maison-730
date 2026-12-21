# 14: Risk Register

**Verdict: 14 risks tracked; 2 are red inherent (licence refusal, site loss) and both are retired to amber-or-green by the Gate 0/Gate 1 instruments, not by optimism. Zero appetite for food-safety, allergen and legal-compliance events. Any risk entering red is escalated within 48 hours with a written decision memo (docs/15).**

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, gates: pytest + voice-lint strict*

## 1. Methodology

- **Scoring**: likelihood (1 rare to 5 almost certain) and impact (1 negligible to 5 severe) are scored inherent (before mitigation) and residual (after). Score = L x I; **>= 15 red, 8-14 amber, <= 7 green**.
- **Ownership**: one accountable owner per risk; mitigations are roadmap items (docs/17), not aspirations.
- **Cadence**: monthly founder review; formal re-scoring at each gate (docs/07) and phase transition; any red entry escalates within 48 hours with a written decision memo (docs/15).
- **Appetite**: zero for food-safety, allergen and legal-compliance events; low for cash-out (the £2,800 reserve is untouchable buffer); moderate for controlled CapEx (contingency spends only against KPI evidence).
- **Cross-reference**: summary table in docs/09 §8; figures D-1 to D-9 in docs/13 are the quantified impacts.

## 2. Matrix (inherent placement)

| Score | Risks (IDs from §3) | Rating |
|---:|---|---|
| 15 | R1 licence refusal/clip; R2 site loss | Red |
| 12 | R6 utilisation shortfall; R14 resident/committee objection | Amber |
| 10 | R4 winter trough (certain occurrence, contained impact) | Amber |
| 9 | R7 night staff no-show; R13 LBC refusal/delay | Amber |
| 8 | R3 VAT late registration; R10 allergen/PPDS breach | Amber |
| 6 | R5 morning underperforms; R8 equipment failure; R12 cost inflation | Amber |
| 5 | R9 food-safety incident (low L, severe I) | Amber (zero appetite) |
| 4 | R11 rennet mislabelling | Amber (zero appetite) |

## 3. Register

| ID | Risk | L | I | Score | Residual | Owner | Mitigation (enforcement point) |
|---|---|---:|---:|---:|---:|---|---|
| R1 | Late-hours licence refused or clipped below 02:00 | 3 | 5 | 15 Red | 8 Amber | Wyatt | Pre-app meeting + decision ladder + written lease consent (docs/07 G1); clip stress priced: `R-midnight-clip` £1,005 (docs/04) |
| R2 | Site unavailable / competitor lock-up | 3 | 5 | 15 Red | 3 Amber | Wyatt | **Vacancy confirmed 21 Dec 2026** (Google Maps: Butter Box permanently closed; screenshot docs/evidence/). Residual = another bidder during diligence: move to heads-of-terms promptly |
| R3 | VAT registration breach (rolling 12m > £90k unregistered) | 2 | 4 | 8 Amber | 4 Green | Wyatt + accountant | POS rolling-turnover monitor from day 1; early-warning trigger at £81k |
| R4 | Winter demand trough (certain, Nov–Feb) | 5 | 2 | 10 Amber | 5 Green | Lead Keyholder | Seasonal roster −5h (40h); TGTG; gifting pivot; reserve untouched May–Sep (docs/05) |
| R5 | Morning window underperforms (<10 orders/day) | 3 | 2 | 6 Amber | 3 Green | Lead Keyholder | Counted 4-week pilot with revert rule (docs/02, A-3) |
| R6 | Walk-up utilisation shortfall vs £120k | 3 | 4 | 12 Amber | 6 Amber | Wyatt | Pre-order channel + B2B pipeline (+£3.6k, docs/09 §6); 12-week revenue gate |
| R7 | Night staff no-show / key-man gap | 3 | 3 | 9 Amber | 4 Green | Lead Keyholder | 2-person late rule; trained cover pool (2 extras); tiered Lead bonus (docs/04 §6) |
| R8 | Contact-press failure on a trading night | 2 | 3 | 6 Amber | 3 Green | Lead Keyholder | Second press from contingency (~£400 used); supplier SLA |
| R9 | Food-safety incident | 1 | 5 | 5 Amber | 5 Amber (zero appetite) | Lead Keyholder | FHIS prep pack: pest contract, probe logs, cleaning schedule, E. coli controls (docs/06 §4) |
| R10 | Allergen / PPDS breach (incl. pre-packed trap) | 2 | 4 | 8 Amber | 4 Green (zero appetite) | Lead Keyholder | Laminated 14-allergen matrix; PPDS audit of anything packed pre-order (docs/06 §5) |
| R11 | Rennet mislabelling (veg/halal claim) | 1 | 4 | 4 Amber | 4 Green (zero appetite) | Wyatt | Microbial-rennet spec sheets on file per cheese SKU (docs/06 §6) |
| R12 | Cost inflation (wages, energy, fees) | 3 | 2 | 6 Amber | 6 Amber | Wyatt | Apr-2027 NLW modelled (docs/04 §1); menu CPI pass-through per sector evidence (docs/11 §4) |
| R13 | LBC refusal / delay on signage | 3 | 3 | 9 Amber | 4 Green | Wyatt | Pre-application opinion; paint-only first season; no penetrations (docs/01) |
| R14 | Resident/committee objection to licence | 3 | 4 | 12 Amber | 6 Amber | Wyatt | Managed-queue plan, litter plan, councillor engagement before application; zero-fryer/no-alcohol profile |

## 4. Deep dives: the two red-inherent risks

### 4.1 R1: licence refusal or clip

The only risk that changes the business model rather than a line item. Inherent 15 (Red): the 536 GWR precedent (docs/11 §8) shows a near-identical street refused past-midnight in Aug 2025. Residual 8 (Amber) *after* the Gate 1 instruments: pre-app meeting, written lease consent, managed-queue plan, and a pre-agreed decision ladder (03:00 proceed; >= 02:00 proceed with trimmed late; < 02:00 pivot or walk, clip stress `R-midnight-clip` £1,005). Escalation: any committee objection triggers a written decision memo within 48 hours.

### 4.2 R2: site loss

The box has had 4+ tenants since 2004 (last known: The Butter Box, Jul 2024). Inherent 15 (Red) because availability is unconfirmed; residual 3 (Amber) because another bidder during diligence remains possible, though the entire diligence design spends £0 before Gate 0 answers. Cost-to-switch: nothing to switch; the sunk cost at refusal is the enquiry email.

## 5. Escalation triggers

| Trigger | Action |
|---|---|
| Any risk enters red | Written decision memo within 48 hours (docs/15 format) |
| Two consecutive losing quarters | Strategic review; exit triggers 1–4 in docs/05 |
| Rolling 12-week revenue < 75% of plan | Cut to ROSTER_CAPPED; re-test 12 weeks |
| FHIS Improvement Required, or any allergen event | Immediate trading pause on affected line; zero-appetite review |
| Rolling 12m VATable+zero-rated turnover > £81k | VAT registration initiated (90% of threshold = early warning) |
| Licence condition breach or committee review | Trading freeze past granted hours; compliance review |
