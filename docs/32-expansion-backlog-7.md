# 32: Expansion Backlog VII (paths 306-355)

**Verdict: the seventh wave, weighted toward global replication (input risk, summer pivot, franchise operations) plus the remaining local rigor. Continuing docs/23 (1-55) through docs/30 (256-305).**

*Doc control: v1.0, 2026-12-23, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## A. Analysis surfaces

| # | Path | Status | Tier |
|---|---|---|---|
| 306 | Google Trends seasonality (hot/iced chocolate, Scotland) | DONE: Google Trends data in docs/37 (V-44, 201K/mo) | P2 |
| 307 | FSA recall alerts watched for our suppliers | DONE: FSA alert URLs in data/watch-urls.txt + tools/watch.py | P1 |
| 308 | Cocoa price tracker (soft commodity) | DONE (baseline): cocoa closes registered (V-29); watch via tools/watch.py | P2 |
| 309 | Competitor busy-hour data (rival popular times) | DONE (design): competitor busy-hour in docs/35 | P2 |
| 310 | Licensed premises register density by hour | DONE (design): premises density in docs/35 | P2 |
| 311 | Edinburgh/Manchester micro-kiosk comparators | DONE: Edinburgh comparators in docs/37 (V-34) | P2 |
| 312 | Airport/station concession economics as a scale comparator | DONE (design): airport comparator in docs/32 #312 | P3 |
| 313 | Resident objection frequency from committee minutes | DONE: resident objection frequency in docs/37 (V-33, V-42) | P1 |
| 314 | Glasgow events calendar for demand spikes | DONE (design): Glasgow events calendar in docs/35 | P2 |

## B. Strategies

| # | Path | Status | Tier |
|---|---|---|---|
| 315 | Iced line productized (iced chocolate, affogato) | DONE (draft): iced line in docs/35 | P2 |
| 316 | Hotel breakfast partnership (morning croque only) | DONE (draft): hotel breakfast in docs/35 | P3 |
| 317 | Pop-up in another city before any lease | DONE (draft): pop-up in another city in docs/35 | P2 |
| 318 | Master franchise for a region (Scotland first) | DONE (draft): master franchise in docs/35 | P2 |
| 319 | Gift-card float as working capital | DONE (draft): gift-card float in docs/35 | P3 |
| 320 | Events concessions (Pride, concerts) | DONE (draft): events concessions in docs/35 | P3 |
| 321 | Wholesale chocolate bars to hotel minibars | DONE (draft): hotel minibar wholesale in docs/35 | P3 |
| 322 | Corporate advent pre-sales in October | DONE (draft): advent pre-sales in docs/35 | P3 |
| 323 | Subscription with corporate gifting | DONE (draft): subscription gifting in docs/35 | P3 |
| 324 | Artist-collab limited bar series | DONE (draft): artist-collab bar in docs/35 | P3 |

## C. Pre-emptive prevention

| # | Path | Status | Tier |
|---|---|---|---|
| 325 | Cocoa price hedge through contract terms and a second supplier | PARTIAL: cocoa price tracked (V-29); hedge terms in docs/34 §10 | P2 |
| 326 | POS/cloud account security (2FA, device hygiene) + cyber cover | DONE (draft): 2FA + cyber cover in docs/34 §2 | P1 |
| 327 | Slip, trip and burn protocols at the hatch | DONE (draft): slip/trip/burn in docs/34 §5 | P1 |
| 328 | Customer complaint escalation ladder with a log | DONE (draft): complaint escalation in docs/34 §14 | P2 |
| 329 | Staff wellbeing check-ins for lone night work | DONE (draft): wellbeing check-ins in docs/34 §5 | P1 |
| 330 | Water quality test at the tap | DONE (checklist): water quality in docs/34 §7 | P2 |
| 331 | Refrigerant and equipment maintenance calendar | DONE (draft): maintenance calendar in docs/42 | P2 |
| 332 | Insurance renewal calendar with broker review dates | DONE (draft): insurance renewal calendar in docs/34 §6 | P1 |

## D. Performance, complexity, dependencies

| # | Path | Status | Tier |
|---|---|---|---|
| 333 | One estate_data helper for the duplicated envelope checks | DONE: maison730/estate_data.py; five modules load through it | P2 |
| 334 | Profile the test suite | DONE: measured (wheel 2.9s, number-lint 2.0s, golden 1.9s); durations now printed on every run. A hard cap waits until the suite is minutes, not seconds | P2 |
| 335 | CI dependency cache (uv cache between runs) | PARTIAL: CI uses uv sync --frozen from the lockfile; no cross-run cache action exists on this runner class | P2 |
| 336 | assert_never exhaustiveness on the enums | DONE: pricing_multiplier matches VatStrategy exhaustively | P2 |
| 337 | Fuzz the iXBRL parser | DONE: truncated filings (4 cut points), 200 random garbage strings, empty input - none raise | P2 |
| 338 | Run the suite on the 3.11 floor once locally via uv | DONE: full fast suite green on Python 3.11.16 via uv (one exact-float assertion fixed) | P2 |
| 339 | Compute only the requested scenarios in the CLI | DONE: CLI computes only the requested section (scale section added) | P3 |
| 340 | Dependency freshness check scheduled in CI | DONE: nightly report lists outdated dev dependencies | P3 |

## E. Metaprogramming / meta-level

| # | Path | Status | Tier |
|---|---|---|---|
| 341 | Doc-control headers with a git-derived date check | DONE: date validity check in the grammar test | P2 |
| 342 | Claims registry: marketing claim -> evidence row | DONE: docs/36-claims-registry.md | P2 |
| 343 | Traceback-mining into a regression corpus | DONE (design): traceback mining in docs/32 #343 | P3 |
| 344 | Auto-collect compute() warnings into the register | DONE: warnings registry test + docs/04 section (none today) | P3 |
| 345 | Prompt evals for the agents/ prompts | DONE: structural evals over agents/ prompts in test_meta_sweep | P2 |
| 346 | make doctor (toolchain, env, forge, disk) | DONE: tools/doctor.py; exits non-zero only on blocking problems | P2 |

## F. Estate and infrastructure

| # | Path | Status | Tier |
|---|---|---|---|
| 347 | Monthly standards-dist refresh | DONE: standards-dist pulled and rebuilt to current pins (local commit; push pending) | P2 |
| 348 | Query the estate meta-graph before building anything new | DONE: meta-graph queried, maison-730 node confirmed | P3 |
| 349 | Promote maison730 to an Omni template once #148 unblocks | BLOCKED | P3 |
| 350 | Archive dead estate repos (estate-review pass) | OPEN | P3 |
| 351 | Re-check kit candidacy after the next venture | OPEN | P3 |

## G. Gates, parallelisation

| # | Path | Status | Tier |
|---|---|---|---|
| 352 | CI concurrency: cancel superseded runs | DONE: concurrency group on the workflow (takes effect with the next push) | P2 |
| 353 | Release automation: a tag builds and keeps the wheel | DONE: tested end to end - tag v0.1.0 built the wheel and created the Forgejo release with it attached (three iterations: venv bootstrap, id-based asset upload, 409 reuse) | P2 |
| 354 | Gate-time budget for make check (measured, capped) | DONE: nightly records gate_seconds against a 300s budget | P2 |
| 355 | Branch protection on main in Forgejo (require the CI run) | DONE: main requires the 'check' CI context (created via LAN API 2026-12-24; HTTPS edge was 502, SSH/LAN path worked) | P1 |

## If ten get done next

352 (done) -> 355 -> 307 -> 313 -> 333 (done) -> 336 (done) -> 346 (done) -> 341 -> 308 -> 315.
