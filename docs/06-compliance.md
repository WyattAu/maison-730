# 06: Compliance

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

**Five things can kill this business faster than slow sales: the late-hours licence, the listed-building consent, VAT registration timing, Natasha's Law scoping, and the cheese rennet claim.** Everything below verified Dec 2026; sources in docs/07.

## 1. Late Hours Catering licence (Scotland): the make-or-break

| Item | Correct position |
|---|---|
| Fee | **£233 for the 3-year grant/renewal. £97 buys only a 6-week temporary licence, there is no 1-year option.** (The original plan's "£97/1yr" was wrong.) |
| Process | Application advertised locally; **~28-day objection window** before committee decision |
| Hours | GCC policy: beyond **03:00** not generally granted outwith the city centre. The plan's 3:15am finish breaches policy, model closes at 03:00 (02:45 downside case in docs/07) |
| Strategy | Pre-meeting with Licensing Committee/standards office before applying; quiet zero-fryer French concept is the easiest pitch; expect conditions (CCTV, Challenge 25 where relevant, litter plan, queue management) |

## 2. Listed Building Consent (Cat B, LB32515)

Interior/exterior alterations need LBC. Minimal-intervention fit-out, no penetrations of listed fabric, no extract, electric-only, signage/paint to an approved scheme. Food use has precedent (police-box food reuse is a recognised pattern; this box has hosted food tenants, Westend Roasters among them). Budget £1–2k + consultant time; **get a pre-application opinion before spending fit-out money**.

## 3. VAT

- Compulsory registration at **£90,000 rolling-12m taxable turnover, zero-rated supplies count**; frozen through 2027/28.
- Register the moment the forecast crosses it; late-registration penalties are retrospective.
- Strategy decision (NONE/ABSORB/REPRICE) belongs in pricing and roster design, see docs/04 §2. Monitor rolling turnover monthly on the POS report.

## 4. Food hygiene

- **Register the food business with Glasgow EHO at least 28 days before opening** (free, mandatory).
- Scotland runs FHIS (Pass / Improvement Required), not the FHRS 0-5 scale: an Improvement Required outcome kills late-night trust trade, treat the Pass as a marketing asset. LA-visit-ready: pest control contract, probe thermometer + logs, cleaning schedule, E. coli O157 cross-contamination controls (vacuum-packable separate prep).

## 5. Natasha's Law / allergens: watch the PPDS trap

| Item type | Regime |
|---|---|
| Made-to-order (pressed croque, poured drinks) | Non-prepacked: **14-allergen matrix** (laminated, behind counter) + written/oral notice on the hatch |
| **Anything packed before orders** (pre-lidded chauds in a rush, bagged brioche/baklava, gift tins) | **Becomes PPDS → full ingredient label with allergens bolded**, like Natasha's Law retail |
| Retail bars & boxed baklava | Buy **supplier-labelled, never decant/repack**: repackaging triggers PPDS duties on you |
| Delivery-app sales (if ever on) | Pre-purchase + at-delivery allergen information duties |

**Pistachio (tree nut):** dedicated green-handled tongs/spoon, segregated prep tray, and never claim "nut-free" anywhere inside a 16 sq ft box.

## 6. Halal / vegetarian cheese: the rennet catch

Authentic **AOP Comté and Gruyère use animal rennet**: do **not** label a classic croque vegetarian or halal. Source a **microbial-rennet Alpine-style melter** for the "Truffle Alpine" signature (kept halal-friendly with smoked turkey, no alcohol/gelatin anywhere) and verify each supplier's spec sheet. This single check protects the 26.5% minority-ethnic Hillhead catchment and the veggie student base.

## 7. Employment

- Zero-hours/variable contracts (required for 12.07% rolled-up holiday to be lawful, docs/04 §1).
- Auto-enrolment pension: assess every worker; trigger >£10,000/yr.
- Employer NI 15% above £96/wk; **0% for under-21s**.
- Employers' liability insurance **minimum £5m** (statutory); public liability £2m recommended, combined ~£400–600/yr.
- Late-night lone-worker policy for the single-staff dayparts; insurers will ask.

## 8. Other

- **Trade waste:** statutory duty of care, a licensed contract from day one (~£1,500/yr). Fly-tipping fines dwarf it.
- **CCTV:** UK GDPR, ICO registration + visible notices; footage retention policy; hatch camera covers the till only.
- **Music (PPL PRS):** playing any recorded music to the street needs TheMusicLicence (PPL PRS Ltd); a small-window tariff is cheap, skip the playlist or budget ~£400/yr.
- **Queue management:** late-night queue must stay off the pavement flow, obstruction complaints are the classic trigger for licence review; cone/rope kit in the SOP.
- **SBBS rates relief:** £0 rates only if the tenant is the ratepayer and the box has a valuation-roll entry (RV ≤ £12,000), confirm both in the lease (docs/07).

## HACCP flow and the SFBB pack (DRAFT, before registration)

Written before the 28-day registration, reviewed with the EHO at the first visit. Process flow:

`receiving -> storage (ambient / chilled <=5C) -> preparation (assembly, slicing) -> cook/press to order -> hold & serve -> clean & disinfect -> waste`

The critical control points and how each is monitored:

| CCP | Hazard | Limit | Monitor | Corrective |
|---|---|---|---|---|
| 1 chilled storage | pathogen growth | <=5C fridge, <=-18C freezer | fridge thermometer + twice-daily log (sensor per docs/26 #126) | move or discard stock, call engineer |
| 2 hot service | under-heated milk / cold press | milk >=63C in the dispenser, press to order, probe 75C when in doubt | probe thermometer, weekly ice-point calibration | reheat or discard, never serve |
| 3 cleaning | cross-contamination | two-stage clean + contact time, separate cloths per zone | cleaning schedule sign-off | re-clean, stop service |
| 4 allergen communication | wrong allergen info | PPDS: everything packed pre-order is labelled; the matrix is current | supplier-lock register (`maison730/allergens.py`) | withdraw the item, log, notify |

The SFBB pack holds: this flow, the cleaning schedule, pest-control records, training records, the supplier list with allergen sheets, temperature logs, the waste contract and the water-supply evidence. Registration goes to the council's food team 28 days before trading; Scotland is inspected under FHIS (Pass / Improvement Required).

The allergen register is enforced in the model: `maison730/allergens.py` requires a row for every hero ingredient and a future expiry on every claimed sheet, so a purchase cannot silently outrun its paperwork.
