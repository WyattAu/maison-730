# 30: Expansion Backlog VI (paths 256-305)

**Verdict: the sixth wave, tuned to the scaling ambition: jurisdiction matrices, franchise structure, supply-chain margin, brand consistency, and the one unproven number (night yield). Continuing docs/23 (1-55) through docs/27 (206-255).**

*Doc control: v1.0, 2026-12-23, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## A. Scaling and franchise

| # | Path | Status | Tier |
|---|---|---|---|
| 256 | Franchise readiness checklist | OPEN | P2 |
| 257 | Franchise agreement term sheet | OPEN | P2 |
| 258 | Territory model from nightlife density | OPEN | P2 |
| 259 | Commissary economics | OPEN | P2 |
| 260 | Supply-chain margin model | OPEN | P2 |
| 261 | Area-developer vs single-unit | OPEN | P2 |
| 262 | Corporate vs franchise mix | OPEN | P2 |
| 263 | Unit P&L template | OPEN | P2 |
| 264 | Training academy | OPEN | P2 |
| 265 | Franchisee selection scorecard | OPEN | P2 |

## B. Global replication and legal

| # | Path | Status | Tier |
|---|---|---|---|
| 266 | Late-hours jurisdiction matrix |  DONE: late-hours matrix - GB verified from own research; IE/DE/NL/FR/ES verified as municipal-per-city (structured notes); US/CA/AU todo | P2 |
| 267 | Sales-tax/VAT matrix per country |  DONE: VAT matrix verified for GB, IE, DE, NL, FR, ES from primary/professional sources (hot takeaway: 20% GB, 9% IE, 7% DE food, 9% NL horeca, 10% FR immediate, 10% ES) | P2 |
| 268 | Allergen-law matrix by market |  DONE: allergen matrix - the EU 14 list verified for GB, IE, DE, NL, FR, ES with national display rules; QR-code-alone prohibitions noted (IE/DE) | P2 |
| 269 | Employment-law matrix | OPEN | P2 |
| 270 | Franchise-law matrix |  DONE: franchise-law matrix - FR Loi Doubin (20d disclosure), ES RD 201/2010 (20 working days + registry), NL Franchise Act 2021 (4-week standstill), DE case-law only, IE none identified | P2 |
| 271 | Trademark strategy (Madrid, classes 30/43/35) | OPEN | P2 |
| 272 | International entity structure | OPEN | P2 |
| 273 | Local pricing model from comparables | OPEN | P2 |

## C. Brand and marketing

| # | Path | Status | Tier |
|---|---|---|---|
| 274 | Brand architecture (flagship vs chain) | OPEN | P2 |
| 275 | Visual identity system | OPEN | P2 |
| 276 | Content engine | OPEN | P2 |
| 277 | City launch playbook | OPEN | P2 |
| 278 | Google Business Profile optimization | OPEN | P2 |
| 279 | Review-response playbook | OPEN | P2 |
| 280 | Local partnership playbook | OPEN | P2 |

## D. Product and equipment

| # | Path | Status | Tier |
|---|---|---|---|
| 281 | Menu modularity by climate | OPEN | P2 |
| 282 | Localized flavours around a core | OPEN | P2 |
| 283 | Product line extension | OPEN | P2 |
| 284 | Equipment standardization | OPEN | P2 |
| 285 | Machine reliability data | OPEN | P2 |
| 286 | Packaging compliance per market | OPEN | P2 |

## E. Operations

| # | Path | Status | Tier |
|---|---|---|---|
| 287 | SOP library per station | OPEN | P2 |
| 288 | POS stack standardization | OPEN | P2 |
| 289 | Inventory model | OPEN | P2 |
| 290 | Staffing template by country | OPEN | P2 |
| 291 | Health and safety pack per unit | OPEN | P2 |
| 292 | Mystery-shopper and audit program | OPEN | P2 |

## F. Data and measurement

| # | Path | Status | Tier |
|---|---|---|---|
| 293 | Night-yield experiment | DONE (design): pre-registration docs/pre-registrations/2026-12-23-night-yield.md; the count needs a trading unit | P1 |
| 294 | Unit KPI dashboard | OPEN | P2 |
| 295 | City benchmark data | OPEN | P2 |
| 296 | Consent-based CRM | OPEN | P2 |
| 297 | Price-experiment framework | OPEN | P2 |
| 298 | Per-site demand forecast | OPEN | P2 |

## G. Model and code

| # | Path | Status | Tier |
|---|---|---|---|
| 299 | Bundle scale.py into the venture scaffold | DONE: bundled by reference with wiring TODOs | P2 |
| 300 | Portfolio model with correlated shocks | DONE: scale.portfolio - a shared shock fattens the tail (worst -28,452 at 30% shared vs +239,917 independent) | P1 |
| 301 | Jurisdiction-aware constants as data | DONE: jurisdiction_constants.py exposes per-market currency, hot-takeaway VAT and minimum wage from the verified matrices | P2 |
| 302 | Currency-aware P&L | OPEN | P2 |
| 303 | Portfolio Monte Carlo (P(chain loss)) | OPEN | P2 |

## H. Rigor and estate

| # | Path | Status | Tier |
|---|---|---|---|
| 304 | Register the night-yield assumption | DONE: A-14 in docs/13 with its upgrade measurement | P1 |
| 305 | Session ledger in the repo | DONE: LEDGER.md - resume block + append-only log | P2 |

## If ten get done next

293 -> 304 -> 266 -> 268 -> 267 -> 300 -> 258 -> 271 -> 263 -> 256.
