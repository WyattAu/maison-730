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
| V-13 | Competitor hours/prices, 14 venues profiled (Toastie Kitchin, opened 1 Dec 2026, is tracked in the docs/10 threat scan) | docs/10, each row sourced |
| V-14 | ONS commute timing: mean away-from-home work start 09:13 (TUS 2015); out-of-home activity ramp 07:50→09:00 (OTUS Mar 2023: 24%→42%) | ONS Time Use Survey |
| V-15 | ONS SIC-56 survival: 54.9% at 3yr, 32.9% at 5yr (2020 births) | ONS business demography |
| V-16 | Cost pass-through: ~60% to prices near-term (OBR); 86% long-run (NIESR) | OBR 2025; NIESR NiGEM 2025 |
| V-17 | VWRL (GBP, LSE): 5-yr price CAGR 8.2%, div yield 1.5% (Dec 2026) | IBKR market data, contract 108004916 |
| V-18 | Sector benchmarks: gross margin 65–75%, labour 30–35%, net 3–8% | docs/11 §1, sourced per row |
| V-19 | 536 GWR refused past-midnight (Aug 2025), granted 11:30pm on resubmission | GCC refs 25/01092, 25/01914 |
| V-20 | Heritage and ownership trail: **CDESPT** (SC198519; trustees Ward Westwater, Matthew Hodgeson; Fochabers office) enforces the exterior heritage restrictions on the boxes; **GCC owns only the gardens land**; **Macphail Property Services is the letting landlord** (V-24/V-25). The 2011 kiosk TPEL applicant was an individual (Gordon Barr); the 2017 letting was a Gumtree private ad (£100/wk, £5,220/yr; ad URL gumtree.com/p/business-for-sale/police-box-coffee-kiosk-shop-tardis-rare-opportunity-available-doctor-who-west-end-glasgow/1255645468, recovered from the archived Glasgow Live article; the ad page itself has no Wayback capture). The earlier reading of CDESPT as the letting owner is an **inference, not primary source, ~85% confidence**, superseded by the Macphail evidence | Glasgow Times 22 Jul 2011 (names "the owners, the Civil Defence and Emergency Trust"); Wikipedia police-box (citing CDESPT); Glasgow Live Jul 2017; GCC licensing cttee 15 Jun 2011; research verdict ~85% confidence, settlement path A-11 |
| V-21 | Current tenancy (last known): Oui Knob Of Butter Ltd (SC723759), trading as The Butter Box, from Jul 2024; filings name no landlord | Companies House SC723759 iXBRL (filed legal name); Glasgow Times/Live Jul 2024 |
| V-26 | Competitor finances (Cottonrake SC452226, FY to 30 Jun 2025): net assets £114,502; stocks £42,100 (2024 £5,100); debtors £267,452 (intercompany); bank loans/overdrafts ~£99k; tax & social-security creditor £77,611; tangible assets £55,691; **average employees 22**. No P&L delivered (s444(1)) | Companies House SC452226 iXBRL, parsed by maison730.accounts |
| V-27 | The Butter Box operator (Oui Knob Of Butter Ltd SC723759) FY25 balance sheet: fit-out additions £15,363; VAT recoverable £4,330 (VAT-registered); 1 average employee; trade creditors £11,678 + loans £10,251 | Companies House SC723759 iXBRL |
| V-28 | Price points used across the docs: EA cap £10,500; couverture £11.80/kg (Callebaut) and £10.26/kg (CFW 811); machines £129.99 (used Buffalo press) and £194 (new Adexa dispenser) | data/suppliers.seed.json; docs/22 |
| V-29 | Cocoa futures close 23 Dec 2026: New York $5,743/tonne; London Mar 2027 £4,793/tonne; 30-session range $4,847-$5,822 (volatile input; hedge via contract terms and a second supplier) | cocoamarkethub.com cocoa prices (accessed 2026-12-24); Yahoo Finance CCZ26 |
| V-30 | Micro-business electricity benchmarks (Dec 2026): standing charge 65.6p/day and unit rate 29.4p/kWh; indicative £3,179/yr at 10,000 kWh before a site quote | Bionic panel via switchsquid.com UK SME electricity tariffs (accessed 2026-12-24) |
| V-31 | Card acquirer published rates (Dec 2026): Dojo 1.2% blended under £100,000/yr card turnover plus 5p per transaction; SumUp 1.69% flat; Zettle and Square 1.75%. At a £7 ticket Dojo's 5p makes it about 1.9% effective, so flat pay-as-you-go wins for this kiosk | merchantswitch.com and thepos.co.uk rate tables (accessed 2026-12-24) |
| V-32 | Domains maison730.co.uk and maison730.com were unregistered on 2026-12-24 (RDAP 404 not found) | RDAP lookups (Nominet and Verisign) 2026-12-24 |
| V-33 | Hillhead Community Council repeatedly objects in Ward 11 licensing (665 GWR 3am case, 2013; Kelvin Way stances, 2019); the 2023 policy names Hillhead/GWR a high-concentration nuisance area while keeping 03:00 available outwith the centre | Glasgow licensing committee papers 2011/2013/2019; Licensing Policy Statement Nov 2023 (accessed 2026-12-24) |
| V-34 | Edinburgh police-box asks: £900/month at Drumsheugh Gardens (2023); £6,000/yr sought at Orwell Terrace and Hope Park Crescent, rateable value £2,400 | Edinburgh Live 2023; DJK Group listings via OnTheMarket (accessed 2026-12-24) |
| V-35 | University of Glasgow: 35,614 students (2024-25); Keystone building for 3,600 students with first cohort Sep 2028; Church Street programme of 460 beds opening 2028/29 | UofG annual report and campus development pages (accessed 2026-12-24) |
| V-36 | Macphail Property Services (SC538395): net assets £57,157 to 30 June 2025; cash at bank £205; one average employee; sole director and person with significant control | Companies House via firminsight.co.uk (accessed 2026-12-24) |
| V-37 | Glasgow LHC process: licence needed for food sold 11pm-5am; grant runs 3 years; policies 4am city centre / 3am outwith centre / midnight for tenements; 28-day consultation with Police Scotland, Environmental Health, Planning, councillors and the community council notified; 21-day site notice required; straightforward applications are granted without committee in 3-4 months; the Licensing Team answers process questions via the enquiry form (licensingenquiries@glasgow.gov.uk) | glasgow.gov.uk Guidance for Late Hours Catering Licence (accessed 2026-12-25) |
| V-38 | UKIPO public search returns no marks for the phrase; online application from 1 Apr 2026 is £205 for one class and £60 per additional class (three classes £325); Right Start pre-check £125 + £30 per class | gov.uk trade mark fees and search tool (accessed 2026-12-25) |
| V-39 | Replication-market matrices verified: US prepared food taxed 0-10% by state with the FALCPA-9 packaged allergen list and FTC FDD 14-day rule (14 registration states); CA hot food taxed 5-15% GST/HST by province with FDR priority allergens and 7 disclosure provinces (Arthur Wishart-type acts, 60-day/2-year rescission); AU 10% GST on hot takeaway with PEAL allergen labelling and the mandatory Franchising Code (14-day disclosure, solvency statement) | state tax agency tables, inspection.canada.ca FDR B.01.010.1, ATO, ACCC, Chambers/Legal500 franchise guides (accessed 2026-12-24/25) |
| V-40 | Replication-market late-hours research: Dublin needs a per-night Special Exemption Order (EUR 205) to trade late, cap 02:30, and the licensing-reform bill has stalled; Berlin abolishes all food-business closing times from 8 Jan 2027 (new Berliner Gaststaettengesetz); Amsterdam's new Horecabeleid puts kiosks in the fastfood category at 01:00/02:00 (exemptions available); Paris restricts alcohol, not food hours; ES is regional/municipal | courts.ie SEO guide; Berlin GVBl Nr 22 (8 Jul 2026); gemeente Amsterdam Horecabeleid 2025; service-public FR (accessed 2026-12-26) |
| V-24 | **Macphail is the police-box landlord**: the Wilson Street box (later The Cheese Box, opened Aug 2024) was advertised for rent in Nov 2019 as "propriété Macphail" (stock photo captions, Alamy); The Cheese Box operators referred the landlord contact to us | Alamy image captions 2ABJGDG/2ABJGDC (photographed 18 Nov 2019); referral from The Cheese Box |
| V-25 | **MACPHAIL PROPERTY SERVICES LTD (SC538395)**: incorporated 20 Jun 2016, Active, SIC 68209 (letting/operating of own or leased real estate), accounts to 30 Jun 2025 filed; registered office "Police Station, Main Street, Bridge of Earn, Perth"; director Peter David Macphail (address "Police Station, Kelburne Oval, Paisley") , the company specialises in ex-police-station lettings | Companies House SC538395; firstreport.co.uk credit report (10 Dec 2026); 1stdirectory.co.uk officer record |
| V-22 | Box occupancy: **RESOLVED. The Butter Box is PERMANENTLY CLOSED (Google Maps, captured 21 Dec 2026) and the box stands vacant** (primary site visit, Dec 2026: box dark, no store). Availability and head interest remain open (A-11). Directory listings showing it active are stale. Evidence screenshot: `docs/evidence/butterbox-maps-permanently-closed-2026-12-21.png` | Google Maps listing "The Butter Box, Coffee stand" (screenshot on file); primary site visit Dec 2026 |
| V-23 | Heritage-trust profile: CDESPT = private company limited by guarantee (inc. 1999), registered office Police Station, Institution Road, Fochabers IV32 7DZ (also a Chapelhall Airdrie police-station address in directories); director + secretary **Ward Westwater** (since 2012); charity SC029244, income £2,020 / spend £2,863 (FY Jul 2025), SIC museums/historical sites; 1994: Strathclyde Police handed the boxes to GBPT + CDESPT; the Wright family (Coppuccino, 2004–05) were early box lessees | Companies House SC198519; OSCR SC029244 via geoffreymoffett.co.uk; Herald 26 Mar 2005; bunkernearme.com (Westwater) |

## DERIVED (computed by `maison730`, locked by pytest)

| ID | Figure | Where |
|---|---|---|
| D-1 | Loaded rates: £18.11/hr (£14 base), £19.44/hr (£15 base), ~£20.21 year-2 (holiday pay is NI-able) | `wages.py`, `tests/test_wages.py` |
| D-2 | Blended COGS: 24.7% theoretical, 26.2–27.2% all-in | `menu.py`, `tests/test_menu.py` |
| D-3 | Scenario EBITDA/RTC/P(loss): plan of record £16,721 / 232% / 11% (median £13,250) | `scenarios.py`, `tests/test_pnl.py`, `tests/test_risk.py` |
| D-4 | Break-evens £60.7k–£147.8k across all scenarios; margins of safety −119% (daily-19h, refuted) to +26.0% | `feasibility.py`, bisection-verified |
| D-5 | Morning marginal break-even: +£17.7k/yr ≈ 15 orders/day at £6 | `tests/test_pnl.py::test_morning_pilot_is_not_free_money` |
| D-6 | 7-day 19.5h model: EBITDA −£108,093, P(loss) 100%, break-even £328,495/yr | `tests/test_pnl.py::test_daily_19h_proposition_refuted` |
| D-7 | Demand feasibility: 220–300 orders/wk; 10.6% egress conversion; 30% queue utilisation | `feasibility.py` |
| D-8 | 07:30-vs-08:00 start delta: +2 staff-hrs/wk ≈ £1,944/yr (× £19.44 × 50 weeks) ≈ 2.3 orders/day to self-fund (scales the pre-correction 2.0) | derived from D-1 rates |
| D-9 | Calibrated revenue distribution (Poisson mean/variance per daypart, moment-matched lognormal multiplier) and EVPI on the proceed/walk decision | `calibration.py`, `tests/test_calibration.py`; pipeline docs/18 |
| D-10 | Licence ladder (EBITDA per grant): refuse £1,005 / 00:00 £4,117 / 01:00 £8,381 / 02:00 £12,672 / 03:00 £16,721; expected £11,872 and £13,953 with the five levers | `licence.py`, `tests/test_licence.py`; docs/15 §4 |
| D-11 | Decision EVs: D3 signature tier +£5,172 over absorbing VAT; D2 licence levers +£2,082; D13 vegetarian claim at retail cheese −£19,310 | `decisions.py`, `tests/test_decision_registry.py` |
| D-12 | Fit-out: £7,200 ceiling (phase 1 £6,400 + £800 dispenser; spare press from contingency); realistic total £4,500 to £5,500 | docs/17; docs/11 §9 |
| D-13 | Weather backtest distribution over the last 365 days (Open-Meteo archive, Glasgow) | data/weather-backtest.json; tools/weather_backtest.py |
| D-14 | Machine picks and sample prices: press Buffalo DM902 £175, runner-up FC384 flat £195, rejected generic new £99.50 and private FC384 £129.99; dispenser Adexa CH10L new £194, backup Quattro graded £201.44, Sephra considered £240 ex VAT; phase-1 machine spend £369 against the £2,200 list | tools/machine_rank.py; docs/22 machine decision (Dec 2026) |
| D-15 | Marketing £3,000 year 1, £2,160/yr steady; accessories capex £306; post-marketing EBITDA £14,135 (RTC 196%), steady-state £14,561 | docs/38; scenario `R-signature-120k` with marketing=3000; tools/machine_rank.py |
| D-16 | POS + ordering tech: Square for Restaurants Free on used iPad £120 + Square Terminal £149 + Kiosk frame £99 = £368 capex; £35/month Kiosk software; card rate 1.75%; QR ordering free. Replaces Zettle £150 from docs/05 (Zettle is payments-only, no order routing) | docs/38 §1b; Square UK pricing, MobileTransaction comparison (accessed 2026-12-25) |
| D-17 | Marketing budget: £3,000 year 1 (brand £350, photography £250, creators £400, launch £200, loyalty £100, ads £600, retainer £1,100); steady state £2,160/yr. Plan EBITDA drops to £13,601 year 1 (with £420 POS), recovering to £14,141 steady state | docs/38 §2-3 |

## ASSUMED (marked; each carries its upgrade measurement)

| ID | Assumption | Current basis | Upgrade measurement |
|---|---|---|---|
| A-1 | Unit COGS per SKU (£0.82 chaud etc.) | operator prep estimates | supplier quotes + weighed portions; weekly COGS% check vs POS for weeks 1–4 |
| A-2 | Plan-of-record revenue £120k (= 10.6% of Òran Mór egress + 1.5% subway day capture) | feasibility headroom argument (docs/09 §4) | POS orders/day vs One Mór calendar + footfall observation walk; 12-week gate; pipeline docs/18 (Poisson-calibrated Monte Carlo) |
| A-3 | Morning tranche 07:30–08:00 volume (user proposal) | V-14 shows the national ramp peaks 08:00–10:00, so 07:30 catches the early tail; Gardens 07:00 open adds a non-commuter tranche | hourly POS buckets; keep 07:30 if the 07:30–08:00 bucket averages ≥2 orders/day (its wage cost); docs/18 calibration |
| A-4 | REPRICE demand haircut 8% | planning guess for a post-launch rise | moot under plan of record (launch priced); if ever repricing, A/B month-1 |
| A-5 | Baklava zero-rated | cake-like classification | written accountant confirmation before relying on the £0 line |
| A-6 | EA claimable (+£4,197 capped / +£1,625 plan of record) | depends on company connection | accountant's written connected-companies opinion (docs/07 Gate 3) |
| A-7 | 03:00 grantable at this site | V-7 policy cap + 536 GWR refusal precedent cuts both ways | licensing pre-application meeting (docs/07 Gate 1); fallback ladder fixed |
| A-8 | Queue cap 40–60 orders/hr | industry rule-of-thumb for a single hatch | observed counts at the first sold-out gig night; set the true cap; docs/18 pipeline |
| A-9 | Rent £7,500/yr | 2017 box ask £5,220; Edinburgh comparable £10,800 | **Landlord upside (V-24/V-25)**: a specialist ex-police-box landlord with a vacant unit may price to fill; expect £5,220–7,000 and/or a maintenance-investment trade; £7,500 is the conservative ceiling, not the target. Negotiation via docs/12 |
| A-10 | B2B pipeline +£3.6k/yr | Grosvenor capacity + 1 wedding/month conversion guess | events-manager pitch; count bookings per quarter |
| A-11 | Box available to lease; who holds the head interest | occupancy CONFIRMED (V-22): Butter Box permanently closed, box found vacant; availability and head interest unconfirmed. Macphail is the letting landlord (V-24/V-25); CDESPT is the heritage trust (V-20) | the docs/12 email reply (landlord confirms tenancy status + availability); SAA valuation roll (free, saa.gov.uk, search G12 0UE); check the Butter Box's Instagram last-post date as a closure signal |
| A-12 | Waste buffer 1.5–2.5% | sector-normal planning figure | weekly waste log vs COGS% reconciliation, weeks 1–8; docs/18 pipeline |
| A-13 | Lone-working kit: panic alarm ~£20; CCTV line £420/yr (already in overheads) | market price for a personal alarm; the CCTV line is the docs/04 itemisation | alarm-service quote; broker review of the policy (docs/05) |
| A-14 | Extra late night draws 60% of a Fri/Sat night's revenue | nightlife concentrates (One Mór 12-13 waves/month, Fri/Sat); at 40% the extra nights lose money | count one Thursday night: orders and ticket, then re-rate docs/29 |
| A-15 | Weather demand curve (cold lifts demand, heavy rain dents it) | planning shape in `demand_shape.weather_multiplier`; backtested over 365 days of Glasgow hourly weather (mean multiplier 0.938, p10 0.763, p90 1.113) | sales-vs-weather validation once trading (docs/32 #209) |

## Governance

- Any doc quoting an ASSUMED figure carries the A-id; docs/09 §7 risk register carries the measurement owners.
- When an ASSUMED upgrade lands (measurement or source), update the register and the dependent docs in one commit; the tests pin every DERIVED figure so silent drift fails CI.
- Voice-lint strict + pytest run on every push; the em-dash, filler, hedge and decoration bans keep the register readable.
