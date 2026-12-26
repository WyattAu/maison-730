# 34: Launch Readiness (prevention, legal and viewing-day packs)

**Verdict: everything that must exist before the first trade, in one place. Each section is a checklist with an owner action; none of it affects the VAT registration threshold, the licence, or the lease.**

*Doc control: v1.0, 2026-12-24, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## 1. Fire risk assessment (draft, premises-specific)

| Item | Action |
|---|---|
| Responsible person | named before opening; the assessment lives with the SFBB pack |
| Hazards | electrical (press, dispenser, fridge), hot liquids at 65°C, lone working at 03:00 |
| Controls | no naked flame, all-electric box, extinguisher class matched to electrical equipment (#229) |
| Escape | single hatch exit; assembly point in the gardens, away from the queue |
| Review | annually, on any layout change, after any incident |

## 2. GDPR pack

| Obligation | Content |
|---|---|
| ICO registration | register the business as a data controller before CCTV goes live |
| CCTV | signage at the hatch and behind the counter; purpose stated; retention in the schedule below |
| POS and email | privacy notice at the till: what is collected, why, retention, rights |
| Retention schedule | CCTV 30 days; transactions per HMRC (6 years); allergen sheets until superseded + 1 year; complaint log 2 years |
| Subject rights | a named contact and a 30-day response process |
| Account security | two-factor auth on POS, email, banking and social accounts; named device list; leaver access removed same day (#326) |

## 3. Legal structure matrix

| | Sole trader | Ltd |
|---|---|---|
| Liability | personal, unlimited | limited to the company |
| Employer NI and EA | EA available if eligible | EA available if standalone (one claim per connected group) |
| Tax | income tax on profit drawn | corporation tax, then extraction tax |
| Ownership of the fit-out | personal | company asset, visible to a buyer |
| Admin | minimal | annual accounts and confirmation statement |

The deciding factors are liability (hot liquids and a late licence argue for limited liability) and the EA opinion (docs/07 Gate 3). Record the choice with the accountant, in writing.

## 4. Trademark and domains

| Item | Action |
|---|---|
| Trademark search | UKIPO search returns no marks for "Maison 730" (V-38); file online £205 + £60/class (3 classes = £325) |
| Domains | maison730.co.uk and maison730.com verified unregistered 2026-12-24 (V-32); register both before any announcement (#79) |
| Domains | check and register the .co.uk and .com before any announcement (#79) |
| Social handles | claim the same handle on Instagram, TikTok and X on the same day |
| Website | site/index.html is a single-page site with LocalBusiness JSON-LD; host on Forgejo Pages or GitHub Pages (free) once the domain is registered |

## 5. Hygiene, safety and welfare

| Item | Action |
|---|---|
| Level 2 food hygiene | every hire, before their first solo shift (#127) |
| E. coli O157 controls | separate tools and boards for raw and cooked; cleaning verification initials; no raw meat handling on site (#128) |
| First aid | kit at the counter, one trained first aider per shift, ICE card with the defibrillator location (Botanic Gardens) (#132, #181) |
| Pest control | quarterly contract before opening; chocolate stock in a garden setting is the exposure; droppings or sightings stop prep until cleared (#80) |
| Slips, trips and burns | matting at the hatch, a spill response (sign, mop, log), hot liquids at 65°C maximum in hand, lids on every cup leaving the hatch (#327) |
| Temperature logging | a logging fridge sensor with 30-day retention; the alarm is the CCP1 monitor in docs/06 (#126) |
| Lone working | the policy in docs/05; panic alarm tested weekly; no solo opening (#329) |
| Wellbeing | a monthly check-in on the rota; late-night load shared by design (#329) |

## 6. Insurance schedule audit

Check the bound policy against the real operation before signing: public liability of two million pounds, employers' liability of five million as the legal minimum, late-night trading declared, retail stock and the £7,200 fit-out covered, product recall considered, cash in transit for banking days. A gap found after a loss is a gap (docs/25 #129); two written quotes are a target in the supplier database.

## 7. Viewing-day measurement pass

Measure at the viewing, with the meter read and photographs:

| Check | Why it gates the lease |
|---|---|
| Electrical capacity under simultaneous load (press + dispenser + fridge + lights) | an underpowered supply cannot run the menu |
| No gas, verified at the meter | the all-electric assumption becomes a fact (#230) |
| Water pressure and quality at the tap | hot drinks and hand-washing both depend on it (#227) |
| Damp, rot, roof and gutter state | heritage boxes leak; repairs can dwarf the rent (#234) |
| Step height, door width, ramp feasibility under LBC | accessibility decided on measurements (#231) |
| Queue footprint on the pavement | the rope line cannot obstruct the public pavement (#232) |
| Meter locations and account transfer | opening without power in our name closes the box on day one (#235) |
| Waste contract sized for Thu-Sun late trade | under-sizing appears as complaints, not bills (#233) |
| Card-payment connectivity | a second SIM or failover router for a card-only box (#228) |

## 8. Keys, cash and incidents

| Control | Detail |
|---|---|
| Key control | named holders only; locks changed at every staff turnover (#131) |
| Cash | card-first; the outage float capped and banked next day |
| Robbery response | comply, observe, alarm after; cashless signage at the hatch (#180) |
| Incident log | one line per closure or incident: time, cause, action, decider (docs/05 continuity) |

## 9. Late-night neighbourhood duties

| Duty | Detail |
|---|---|
| Noise plan | queue discipline, no amplified sound outside, a decibel meter check at the boundary (#176) |
| Dispersal | agree the 03:00 exit pattern with Oran Mór security; the queue never blocks their door (#177) |
| Waste | bins emptied before close; no food waste left in the gardens overnight (#178) |
| Anti-smash film | consult LBC before any film on listed glass; security need does not override consent (#179) |

## 10. Contracts to write once

Supplier terms (price, allergen sheet duty, substitution consent), event and workshop terms, gift-card terms (expiry, refund, balance transfer), and a franchise term sheet when the chain starts (#184). Each follows the same shape: scope, price, allergen and safety duties, term, termination.

## 11. Licence-condition compliance matrix (build the week after grant)

One row per condition imposed: condition text, owner, check frequency, evidence kept, action on breach. The register in docs/14 already scores the risks; this matrix is the operational twin, built only from the granted conditions.

## 12. POS early warnings

Configure at install, per docs/23 B1: VAT turnover at 90% of the threshold, revenue below 80% of plan for four weeks, two consecutive losing quarters. Each alert names the action (cut to the capped roster; start VAT registration; strategic review).

## 13. Lease review checklist (solicitor, fixed fee)

| Clause | Position to hold |
|---|---|
| Rent and review | fixed or CPI-capped; base at the agreed figure, no upward-only surprise |
| Break | a 6-month break after opening trading is proven |
| Service charge | capped, with an annual statement |
| Use and hours | written consent for the late hours in the application; no use restriction that kills the evening trade |
| Ratepayer status | who is the ratepayer and the valuation-roll entry, for SBBS (#235 in the viewing pass) |
| Repair | listed-fabric obligations separated from the landlord's, with the dilapidations scope written down |
| Assignment and sharing | allowed with consent not to be unreasonably withheld, for the franchise path |
| Insurance | who insures the structure, who insures the fit-out and stock |

## 14. Customer complaints

A log with date, item, allergy involvement, resolution and refund. Same-day response; any complaint naming an allergen pauses that item until the matrix is rechecked. The log is reviewed monthly with the KPI sheet; three complaints of one kind in a month is a process fix, not three refunds.
