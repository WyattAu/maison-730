# 39: Full Execution Roadmap

**Verdict: 188 open paths across seven backlogs, organised here into seven phases. 120+ are actionable right now with no external dependency. The rest are gated on the lease (L), the licence (LC), a trading unit (T), or the forge (F). This roadmap is the single source for what to do next.**

*Doc control: v1.0, 2026-12-26, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## Legend

L = lease signed · LC = licence granted · T = trading · F = forge/repo accessible · **NOW** = no blocker

## Phase 1: Do now (code, research, docs (no blocker))

| Backlog | Item | Deliverable |
|---|---|---|
| C7 | Single UK constant source | audit usage, keep one import path |
| 56 | Companies House filing watcher | register the URLs in tools/watch.py, test on real filings |
| 57 | Planning applications feed | register GCC planning search URL in tools/watch.py |
| 58 | Licensing committee agenda watcher | register GCC committee search URL in tools/watch.py |
| 61 | SPT disruption events | register SPT disruption page in tools/watch.py |
| 62 | Hatch QR survey | design doc with question set |
| 66 | Corporate gifting pilot | draft offer sheet (pricing from unit economics) |
| 67 | Hotel concierge network | draft concierge pitch + referral card copy |
| 68 | University society tastings | draft offer, pricing from unit economics |
| 69 | Airbnb Experiences listing | draft listing copy |
| 70 | Wholesale batons | draft trade price sheet |
| 71 | Subscription chocolate club | draft subscription model |
| 72 | Farmers-market pop-ups | site list + kit checklist |
| 73 | Gift cards / corporate vouchers | terms template |
| 93 | Test-to-doc traceability | test that maps test files to doc sections |
| 94 | Venture-suite workflow as an estate skill | SKILL.md file |
| 97 | SSH-sign commits | configure git signing |
| 104 | Backlog-as-issues | generate issue file from backlog tables |
| 107 | Review text mining | scrape + categorise competitor reviews |
| 108 | Customer vocabulary map | extract terms from review text |
| 109 | Weather-yield backtest | tools/weather_backtest.py (exists, verify output) |
| 110 | Hotel occupancy seasonality | web research Glasgow hotel occupancy |
| 111 | Eventbrite venue scan | web search chocolate workshops Glasgow |
| 112 | Instagram engagement benchmark | web research competitor engagement rates |
| 114 | OSM walking isochrones | query OSRM public API for 15-min walk |
| 115 | Corporate gifting engine | draft gifting brochure + price sheet |
| 116-123 | Channel strategies | draft one-page playbooks per channel |
| 130 | Utility standing charge | verify current benchmark (V-30 done) |
| 141 | Auto-ADR from decision commits | script to extract decisions from git log |
| 154 | Prometheus rules as code | write NAS alert rules to SIS repo |
| 156 | HES designation file | fetch HES entry for LB32515/LB32511 |
| 157 | Street View time-lapse | capture current + historical |
| 158 | Registers of Scotland title search | research the RoS search process |
| 159 | Companies House charges register | fetch Macphail charges data |
| 160 | Hillhead CC minutes | fetch from hillheadcc.org.uk |
| 161 | GCC committee papers | search GCC committee portal for 730 GWR |
| 162 | SPT ridership data | fetch SPT annual reports |
| 163 | Reddit/X sentiment | search for box mentions |
| 164 | Scottish Assessors neighbouring entries | fetch SAA for adjacent postcodes |
| 165 | Review text of past tenants | fetch old Google reviews |
| 206-215 | City-wide analysis | batch web research |
| 239 | Python matrix in CI | configure Forgejo Actions for 3.11 + 3.14 |
| 256-265 | Franchise readiness docs | draft all templates |
| 269 | Employment-law matrix for EU markets | web research |
| 271 | Madrid Protocol filing plan | draft filing strategy |
| 272-275 | Brand and structure docs | write |
| 276-280 | Marketing playbooks | write |
| 281-286 | Product and equipment docs | write |
| 287-292 | SOP library | write |
| 294-298 | Dashboard and KPI specs | write |
| 301-303 | Model extensions | code (jurisdiction constants done, currency done, portfolio done) |
| 306-314 | Analysis surfaces | batch web research |
| 315-325 | Strategy docs | write |
| 326-332 | Prevention docs | write (most in docs/34 already) |
| 335-346 | Code improvements | code |
| 348 | Estate meta-graph | query and document |
| 353-355 | CI improvements | configure (353 tested, 355 done) |

## Phase 2: Do when the lease is signed (L)

| Backlog | Item | Action |
|---|---|---|
| Q2, 21 | Licensing pre-app | book with GCC, take docs/07 script |
| A1, 164 | SAA valuation roll | search G12 0UE on saa.gov.uk |
| 158 | RoS title search | search for 730 GWR |
| 156 | HES designation | fetch and file LB32515/LB32511 |
| 226-235 | Viewing-day measurements | docs/34 §7 checklist at the viewing |
| 130 | Utility standing charge | get a real quote for the MPAN |
| 43 | Rent negotiation | docs/pre-registrations rent-band decision rule |
| 12 | Landlord contract | negotiate from docs/12 position |

## Phase 3: Do during lease negotiation (L)

| Backlog | Item | Action |
|---|---|---|
| 21 | LHC application | lodge GCC application (docs/15 §6 process) |
| 176-179 | Noise plan, dispersal, waste, anti-smash | submit with the licence application |
| B3, 46 | Insurance quotes | two broker quotes with late hours declared |
| 78, 79 | Trademark filing + domains | file UKIPO £205 + £60/class; register domains |
| B5 | Cover pool | recruit two relief keyholders |
| B6 | Second suppliers | activate the alternate suppliers from the DB |

## Phase 4: Do during fit-out (L + LC)

| Backlog | Item | Action |
|---|---|---|
| 124 | HACCP + SFBB pack | finalise from docs/06 draft, submit 28 days before trade |
| 125 | Allergen supplier-lock | collect sheets from all suppliers |
| 126 | Fridge sensor | install and start logging |
| 127 | Level-2 training | book every hire |
| 128 | E. coli controls | implement separate-tool protocol |
| 176-182 | Safety plans | finalise from docs/34 drafts |
| 330 | Water quality test | test at the tap |
| 74 | Fire risk assessment | finalise from docs/34 §1 |

## Phase 5: At launch (T)

| Backlog | Item | Action |
|---|---|---|
| B1 | POS early warnings | configure the thresholds |
| 62 | QR survey | deploy the instrument |
| 113 | Daypart elasticity | start collecting Zettle data |
| 209 | Sales-vs-weather | start recording daily |
| 294 | KPI dashboard | configure the weekly sheet |
| 90 | Loyalty stamp | start from day 1 (docs/33 refinement) |

## Phase 6: Year 1 of trading (T)

| Backlog | Item | Trigger |
|---|---|---|
| 209, 306 | Validate the weather curve | after 3 months of data |
| 113 | Daypart elasticity | after 3 months of POS data |
| 315 | Iced line | summer menu planning |
| 107-108 | Review mining | after 50 reviews |
| 115-123 | Channel pilots | run one per month after month 3 |
| 141 | Auto-ADR | after first quarterly review |
| 342 | Claims registry audit | quarterly against the KPI sheet |

## Phase 7: Scale (T + 6 months)

| Backlog | Item | Trigger |
|---|---|---|
| 256-265 | Franchise readiness | after 2 profitable quarters |
| 258 | Territory model | after site-selection data exists |
| 259-262 | Commissary and structure | after 5+ units |
| 272-286 | Market entry docs | per target city |
| 287-292 | SOP library | before the first franchisee |

## Blocked (do not schedule)

| Item | Blocker |
|---|---|
| A3 (phone) | needs a phone |
| A6 (Deliveroo scrape) | platform blocks scraping |
| A8 (SPT FOI) | formal FOI request |
| D4-D10, 149, 201 (estate) | forge/repo infrastructure |
| 98 (backup drill) | NAS key rotated |
| 209 (weather validation) | needs live sales |
| 113 (elasticity) | needs POS data |
| Q1 (Thursday count) | needs a trading unit |
| Q6 (SSH key) | owner action on the forge |

## Execution order (starting now)

1. **Research batch**: 156-165 (dossier items), 206-215 (city-wide), 269, 306-314 (analysis)
2. **Docs batch**: 256-292 (franchise, brand, SOPs, dashboards)
3. **Code batch**: C7, 93, 104, 141, 239, 299, 335, 339, 343, 348
4. **Strategy batch**: 315-325 playbooks, 66-73 offers
5. **Watch**: 56-58, 61 (register URLs, test)
6. **Compliance**: 326-332 (already in docs/34, verify completeness)
