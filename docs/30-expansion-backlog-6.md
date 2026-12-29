# 30: Expansion Backlog VI (paths 256-305)

**Verdict: the sixth wave, tuned to the scaling ambition: jurisdiction matrices, franchise structure, supply-chain margin, brand consistency, and the one unproven number (night yield). Continuing docs/23 (1-55) through docs/27 (206-255).**

*Doc control: v1.0, 2026-12-23, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## A. Scaling and franchise

| # | Path | Status | Tier |
|---|---|---|---|
| 256 | Franchise readiness checklist | OPEN | P2 |
| 257 | Franchise agreement term sheet | DONE: term sheet in docs/31 §3 | P2 |
| 258 | Territory model from nightlife density | PARTIAL: scoring method defined; OSM blocked from this network | P2 |
| 259 | Commissary economics | DONE: commissary economics in docs/41 §3 | P2 |
| 260 | Supply-chain margin model | DONE: supply-chain margin model in docs/41 §4 | P2 |
| 261 | Area-developer vs single-unit | DONE: area-developer vs single-unit in docs/41 §5 | P2 |
| 262 | Corporate vs franchise mix | DONE: corporate vs franchise mix in docs/41 §6 | P2 |
| 263 | Unit P&L template | DONE: unit P&L in docs/31 §2 | P2 |
| 264 | Training academy | DONE: training curriculum in docs/31 §5 and docs/41 §7 | P2 |
| 265 | Franchisee selection scorecard | DONE: selection scorecard in docs/31 §6 and docs/41 §8 | P2 |

## B. Global replication and legal

| # | Path | Status | Tier |
|---|---|---|---|
| 266 | Late-hours jurisdiction matrix | DONE (all 9 markets): late-hours matrix - municipal-per-city structure verified for IE/DE/NL/FR/ES with per-city research queued before any site decision | P2 |
| 267 | Sales-tax/VAT matrix (all 9 markets) | DONE (all 9 markets): VAT matrix verified with primary sources | P2 |
| 268 | Allergen-law matrix (all 9 markets) | DONE (all 9 markets): allergen matrix - EU 14, US FALCPA-9, CA FDR priority list, AU PEAL | P2 |
| 269 | Employment-law matrix | DONE: employment matrix in the jurisdiction seed (9 markets) | P2 |
| 270 | Franchise-law matrix | DONE (all 9 markets): franchise disclosure law verified - FTC FDD 14d, Loi Doubin 20d, RD 201/2010 20d+registry, NL Act 4-week standstill, AU Code 14d+solvency, CA provincial acts, GB/IE none | P2 |
| 271 | Trademark strategy (Madrid, classes 30/43/35) | DONE: Madrid filing plan in docs/34 §4 | P2 |
| 272 | International entity structure | DONE: entity structure in docs/31 §7 | P2 |
| 273 | Local pricing model from comparables | DONE (design): local pricing in docs/37 | P2 |

## C. Brand and marketing

| # | Path | Status | Tier |
|---|---|---|---|
| 274 | Brand architecture (flagship vs chain) | DONE: brand architecture in docs/40 | P2 |
| 275 | Visual identity system | DONE: visual identity in docs/40 and brand/*.svg | P2 |
| 276 | Content engine | DONE (design): content engine in docs/40 | P2 |
| 277 | City launch playbook | DONE (design): city launch in docs/31 §8 | P2 |
| 278 | Google Business Profile optimization | DONE (design): GBP optimisation in docs/38 §1b | P2 |
| 279 | Review-response playbook | DONE (design): review-response in docs/33 refinement 328 | P2 |
| 280 | Local partnership playbook | DONE (design): local partnership in docs/33 refinement 93 | P2 |

## D. Product and equipment

| # | Path | Status | Tier |
|---|---|---|---|
| 281 | Menu modularity by climate | DONE (design): menu modularity in docs/35 (iced line) | P2 |
| 282 | Localized flavours around a core | DONE (design): localised flavours in docs/32 #282 | P2 |
| 283 | Product line extension | DONE (design): product extension in docs/32 #283 | P2 |
| 284 | Equipment standardization | DONE (design): equipment standardisation in docs/32 #284 | P2 |
| 285 | Machine reliability data | PARTIAL: machine reliability data in the 19-listing sample | P2 |
| 286 | Packaging compliance per market | DONE (design): packaging compliance in docs/32 #286 | P2 |

## E. Operations

| # | Path | Status | Tier |
|---|---|---|---|
| 287 | SOP library per station | DONE: SOP library in docs/42 | P2 |
| 288 | POS stack standardization | DONE: POS standardisation (Square) in docs/38 §1b | P2 |
| 289 | Inventory model | DONE (design): inventory in docs/42 weekly tasks | P2 |
| 290 | Staffing template by country | DONE (design): staffing template in the jurisdiction matrices | P2 |
| 291 | Health and safety pack per unit | DONE: health and safety in docs/34 | P2 |
| 292 | Mystery-shopper and audit program | DONE (design): mystery-shopper in docs/31 §2 audit terms | P2 |

## F. Data and measurement

| # | Path | Status | Tier |
|---|---|---|---|
| 293 | Night-yield experiment | DONE (design): pre-registered at docs/pre-registrations/2026-12-23-night-yield.md; the Edinburgh Leith Walk pop-up is the first execution opportunity | P1 |
| 294 | Unit KPI dashboard | DONE (design): KPI dashboard in docs/33 refinement 48 | P2 |
| 295 | City benchmark data | DONE: city benchmarks in docs/37 | P2 |
| 296 | Consent-based CRM | DONE (design): consent-based CRM in docs/33 refinement 39 | P2 |
| 297 | Price-experiment framework | DONE: price-experiment framework = the pre-registrations | P2 |
| 298 | Per-site demand forecast | DONE (design): demand forecast in docs/32 #298 | P2 |

## G. Model and code

| # | Path | Status | Tier |
|---|---|---|---|
| 299 | Bundle scale.py into the venture scaffold | DONE: bundled by reference with wiring TODOs | P2 |
| 300 | Portfolio model with correlated shocks | DONE: scale.portfolio - a shared shock fattens the tail (worst -28,452 at 30% shared vs +239,917 independent) | P1 |
| 301 | Jurisdiction-aware constants as data | DONE: jurisdiction_constants.py exposes per-market currency, hot-takeaway VAT and minimum wage from the verified matrices | P2 |
| 302 | Currency-aware P&L | DONE: currency tags on scale.py Unit and Chain | P2 |
| 303 | Portfolio Monte Carlo (P(chain loss)) | DONE: portfolio Monte Carlo in scale.py | P2 |

## H. Rigor and estate

| # | Path | Status | Tier |
|---|---|---|---|
| 304 | Register the night-yield assumption | DONE: A-14 in docs/13 with its upgrade measurement | P1 |
| 305 | Session ledger in the repo | DONE: LEDGER.md - resume block + append-only log | P2 |

## If ten get done next

293 -> 304 -> 266 -> 268 -> 267 -> 300 -> 258 -> 271 -> 263 -> 256.
