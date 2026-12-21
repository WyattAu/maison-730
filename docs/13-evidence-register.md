# 13: Evidence Register

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

**Rule: no number enters a decision without a classification.** Every load-bearing figure in this repo is one of three states: **VERIFIED** (primary source cited), **DERIVED** (computed by `maison730`, locked by a test), or **ASSUMED** (marked, with the measurement that upgrades it). A figure quoted in a decision without its marker is a guess; guesses are treated as review blockers. Run `python -m maison730 --markdown` and `pytest` before any docs edit; this register is updated in the same commit as any parameter change.

## VERIFIED (primary source on file)

| ID | Figure | Source |
|---|---|---|
| V-1 | NLW 21+: £12.71 (1 Apr 2026), £13.21 (1 Apr 2027) | gov.uk LPC announcements + SI 2026/357 |
| V-2 | Employer NI 15% above £96/wk secondary threshold, frozen | gov.uk rates-and-thresholds-for-employers-2026-to-2027 |
| V-3 | Employment Allowance £10,500, one per connected group | HMRC EA guidance; NIM06560 |
| V-4 | Rolled-up holiday 12.07% for irregular-hours contracts | gov.uk holiday entitlement; WTR reg 15B(3)(b) |
| V-5 | Pension: 3% of qualifying earnings £6,240–£50,270, trigger £10,000 | The Pensions Regulator |
| V-6 | VAT: registration £90,000 taxable turnover incl. zero-rated, frozen through 2027/28; hot takeaway food/drinks/chocolate standard-rated | gov.uk VAT thresholds; Budget 2026 OOTLAR Annex A |
| V-7 | LHC licence: £233 3-year grant; £97 = 6-week temporary only; 28-day consultation; 03:00 policy cap outwith city centre | GCC fee schedule + LHC guidance |
| V-8 | Site: Cat B listing LB32515, statutory address "Great Western Road and Queen Margaret Drive, Botanic Gardens"; gates/railings at 730 also listed (LB32511); gardens owned by Glasgow City Council | HES portal; Friends of the Gardens |
| V-9 | Subway: 06:30–23:40 Mon–Sat (first Hillhead train 06:36/06:38), 4-min peak headways 08:00–10:00, **10:00 Sunday start** | SPT; glasgowsubway.org timetable pages |
| V-10 | Botanic Gardens open from 07:00, free entry | Friends of the Gardens; visitor guides |
| V-11 | Òran Mór: One Mór club Thu 23:00–03:00, Fri/Sat 22:30–03:00, "only West End venue open until 3am"; 12–13 exit waves/month | oran-mor.co.uk |
| V-12 | UoG term dates: ~31–33 full-presence weeks/yr | gla.ac.uk session dates 2026/27 |
| V-13 | Competitor hours/prices, 13 venues (incl. Toastie Kitchin opening 1 Dec 2026) | docs/10, each row sourced |
| V-14 | ONS commute timing: mean away-from-home work start 09:13 (TUS 2015); out-of-home activity ramp 07:50→09:00 (OTUS Mar 2023: 24%→42%) | ONS Time Use Survey |
| V-15 | ONS SIC-56 survival: 54.9% at 3yr, 32.9% at 5yr (2020 births) | ONS business demography |
| V-16 | Cost pass-through: ~60% to prices near-term (OBR); 86% long-run (NIESR) | OBR 2025; NIESR NiGEM 2025 |
| V-17 | VWRL (GBP, LSE): 5-yr price CAGR 8.2%, div yield 1.5% (Dec 2026) | IBKR market data, contract 108004916 |
| V-18 | Sector benchmarks: gross margin 65–75%, labour 30–35%, net 3–8% | docs/11 §1, sourced per row |
| V-19 | 536 GWR refused past-midnight (Aug 2025), granted 11:30pm on resubmission | GCC refs 25/01092, 25/01914 |
| V-20 | Box ownership: maintained/let by the **Civil Defence & Emergency Service Preservation Trust** (SC198519; trustees Ward Westwater, Matthew Hodgeson; Fochabers office) on behalf of a private collector; GCC does not own the box; the 2011 kiosk TPEL applicant was an individual (Gordon Barr); the 2017 letting was a Gumtree private ad (£100/wk, £5,220/yr; ad URL gumtree.com/p/business-for-sale/police-box-coffee-kiosk-shop-tardis-rare-opportunity-available-doctor-who-west-end-glasgow/1255645468, recovered from the archived Glasgow Live article; the ad page itself has no Wayback capture) | Glasgow Times 22 Jul 2011 (names "the owners, the Civil Defence and Emergency Trust"); Wikipedia police-box (citing CDESPT); Glasgow Live Jul 2017; GCC licensing cttee 15 Jun 2011; research verdict ~85% confidence, settlement path A-11 |
| V-21 | Current tenancy (last known): Oui Knob of Butter Ltd (SC723759), trading as The Butter Box, from Jul 2024; filings name no landlord | Companies House SC723759; Glasgow Times/Live Jul 2024 |
| V-26 | Competitor finances (Cottonrake SC452226, FY to 30 Jun 2025): net assets £114,502; stocks £42,100 (2024 £5,100); debtors £267,452 (intercompany); bank loans/overdrafts ~£99k; tax & social-security creditor £77,611; tangible assets £55,691; **average employees 22**. No P&L delivered (s444(1)) | Companies House SC452226 iXBRL, parsed by maison730.accounts |
| V-27 | The Butter Box operator (Oui Knob of Butter SC723759) FY25 balance sheet: fit-out additions £15,363; VAT recoverable £4,330 (VAT-registered); 1 average employee; trade creditors £11,678 + loans £10,251 | Companies House SC723759 iXBRL |
| V-24 | **Macphail is the police-box landlord**: the Wilson Street box (later The Cheese Box, opened Aug 2024) was advertised for rent in Nov 2019 as "propriété Macphail" (stock photo captions, Alamy); The Cheese Box operators referred the landlord contact to us | Alamy image captions 2ABJGDG/2ABJGDC (photographed 18 Nov 2019); referral from The Cheese Box |
| V-25 | **MACPHAIL PROPERTY SERVICES LTD (SC538395)**: incorporated 20 Jun 2016, Active, SIC 68209 (letting/operating of own or leased real estate), accounts to 30 Jun 2025 filed; registered office "Police Station, Main Street, Bridge of Earn, Perth"; director Peter David Macphail (address "Police Station, Kelburne Oval, Paisley") , the company specialises in ex-police-station lettings | Companies House SC538395; firstreport.co.uk credit report (10 Dec 2026); 1stdirectory.co.uk officer record |
| V-22 | Box occupancy: **RESOLVED. The Butter Box is PERMANENTLY CLOSED (Google Maps, captured 21 Dec 2026) and the box stands vacant** (primary site visit, Dec 2026: box dark, no store). Directory listings showing it active are stale. Evidence screenshot: `docs/evidence/butterbox-maps-permanently-closed-2026-12-21.png` | Google Maps listing "The Butter Box, Coffee stand" (screenshot on file); primary site visit Dec 2026 |
| V-23 | Landlord profile: CDESPT = private company limited by guarantee (inc. 1999), registered office Police Station, Institution Road, Fochabers IV32 7DZ (also a Chapelhall Airdrie police-station address in directories); director + secretary **Ward Westwater** (since 2012); charity SC029244, income £2,020 / spend £2,863 (FY Jul 2025), SIC museums/historical sites; 1994: Strathclyde Police handed the boxes to GBPT + CDESPT; the Wright family (Coppuccino, 2004–05) were early box lessees | Companies House SC198519; OSCR SC029244 via geoffreymoffett.co.uk; Herald 26 Mar 2005; bunkernearme.com (Westwater) |

## DERIVED (computed by `maison730`, locked by pytest)

| ID | Figure | Where |
|---|---|---|
| D-1 | Loaded rates: £17.86/hr (£14 base), £19.16/hr (£15 base), ~£19.93 year-2 | `wages.py`, `tests/test_wages.py` |
| D-2 | Blended COGS: 24.7% theoretical, 26.2–27.2% all-in | `menu.py`, `tests/test_menu.py` |
| D-3 | Scenario EBITDA/RTC/P(loss): plan of record £16,963 / 236% / 11% | `scenarios.py`, `tests/test_pnl.py`, `tests/test_risk.py` |
| D-4 | Break-evens £60.2k–£139.9k; margins of safety −6.7% to 26.8% | `feasibility.py`, bisection-verified |
| D-5 | Morning marginal break-even: +£17.7k/yr ≈ 15 orders/day at £6 | `tests/test_pnl.py::test_morning_pilot_is_not_free_money` |
| D-6 | 7-day 19.5h model: EBITDA −£103,623, P(loss) 100%, break-even ~£322k/yr | `tests/test_pnl.py::test_daily_19h_proposition_refuted` |
| D-7 | Demand feasibility: 220–300 orders/wk; 10.6% egress conversion; 30% queue utilisation | `feasibility.py` |
| D-8 | 07:30-vs-08:00 start delta: +2 staff-hrs/wk ≈ £1,722/yr ≈ 2 orders/day to self-fund | derived from D-1 rates |
| D-9 | Calibrated revenue distribution (Poisson mean/variance per daypart, moment-matched lognormal multiplier) and EVPI on the proceed/walk decision | `calibration.py`, `tests/test_calibration.py`; pipeline docs/18 |

## ASSUMED (marked; each carries its upgrade measurement)

| ID | Assumption | Current basis | Upgrade measurement |
|---|---|---|---|
| A-1 | Unit COGS per SKU (£0.82 chaud etc.) | operator prep estimates | supplier quotes + weighed portions; weekly COGS% check vs POS for weeks 1–4 |
| A-2 | Plan-of-record revenue £120k (= 10.6% of Òran Mór egress + 1.5% subway day capture) | feasibility headroom argument (docs/09 §4) | POS orders/day vs One Mór calendar + footfall observation walk; 12-week gate; pipeline docs/18 (Poisson-calibrated Monte Carlo) |
| A-3 | Morning tranche 07:30–08:00 volume (user proposal) | V-14 shows the national ramp peaks 08:00–10:00, so 07:30 catches the early tail; Gardens 07:00 open adds a non-commuter tranche | hourly POS buckets; keep 07:30 if the 07:30–08:00 bucket averages ≥2 orders/day (its wage cost); docs/18 calibration |
| A-4 | REPRICE demand haircut 8% | planning guess for a post-launch rise | moot under plan of record (launch priced); if ever repricing, A/B month-1 |
| A-5 | Baklava zero-rated | cake-like classification | written accountant confirmation before relying on the £0 line |
| A-6 | EA claimable (+£3.7k/yr) | depends on company connection | accountant's written connected-companies opinion (docs/07 Gate 3) |
| A-7 | 03:00 grantable at this site | V-7 policy cap + 536 GWR refusal precedent cuts both ways | licensing pre-application meeting (docs/07 Gate 1); fallback ladder fixed |
| A-8 | Queue cap 40–60 orders/hr | industry rule-of-thumb for a single hatch | observed counts at the first sold-out gig night; set the true cap; docs/18 pipeline |
| A-9 | Rent £7,500/yr | 2017 box ask £5,220; Edinburgh comparable £10,800 | **Trust-landlord upside (V-20)**: heritage trusts price for upkeep, not yield; expect £5,220–7,000 and/or a maintenance-investment trade; £7,500 is the conservative ceiling, not the target. Negotiation via docs/12 |
| A-10 | B2B pipeline +£3.6k/yr | Grosvenor capacity + 1 wedding/month conversion guess | events-manager pitch; count bookings per quarter |
| A-11 | Box available to lease; who holds the head interest | occupancy in CONFLICT (V-22): directories show the tenant active, the site visit found the box dark; trust ownership verified (V-20); head-interest split unconfirmed | the docs/12 email reply (trust confirms tenancy status + availability); SAA valuation roll (free, saa.gov.uk, search G12 0UE); check the Butter Box's Instagram last-post date as a closure signal |
| A-12 | Waste buffer 1.5–2.5% | sector-normal planning figure | weekly waste log vs COGS% reconciliation, weeks 1–8; docs/18 pipeline |
| A-13 | Lone-working kit: panic alarm ~£20; CCTV line £420/yr (already in overheads) | market price for a personal alarm; the CCTV line is the docs/04 itemisation | alarm-service quote; broker review of the policy (docs/05) |

## Governance

- Any doc quoting an ASSUMED figure carries the A-id; docs/09 §7 risk register carries the measurement owners.
- When an ASSUMED upgrade lands (measurement or source), update the register and the dependent docs in one commit; the tests pin every DERIVED figure so silent drift fails CI.
- Voice-lint strict + pytest run on every push; the em-dash, filler, hedge and decoration bans keep the register readable.
