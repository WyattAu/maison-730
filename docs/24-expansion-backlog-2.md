# 24: Expansion Backlog II (paths 56-105)

**Verdict: the second wave of expansion paths, continuing docs/23's numbering. Status vocabulary: DONE, PARTIAL (tool shipped, gate not yet), OPEN, QUEUED, BLOCKED. Tiers: P1 = this quarter, P2 = after launch, P3 = opportunistic.**

*Doc control: v1.0, 2026-12-21, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## A. New analysis surfaces

| # | Path | Status | Tier |
|---|---|---|---|
| 56 | Companies House filing watcher (parser exists) | PARTIAL: tools/ch_watch.py summarises downloaded filings; downloads need operator access | P1 |
| 57 | Planning applications feed (G12, food/retail) | PARTIAL: tools/watch.py generic watcher; planning endpoint to confirm before first run | P2 |
| 58 | Licensing committee agenda watcher | PARTIAL: same watcher; committee agenda endpoint to confirm | P1 |
| 59 | Weather into `demand_shape` (Open-Meteo) | DONE: weather_multiplier + 365-day live backtest (A-15, D-13) | P1 |
| 60 | University calendar overlay | DONE: university-calendar seed (2026-27) + academic_factor | P2 |
| 61 | Subway disruption events (SPT) | OPEN | P2 |
| 62 | Hatch QR survey instrument | OPEN | P2 |
| 63 | Energy tariff matrix (real quotes) | PARTIAL: Dec 2026 benchmarks registered (V-30); site quote still pending | P1 |
| 64 | One lab COGS verification | OPEN | P2 |
| 65 | Card-acquirer tariff comparison | DONE: published rates compared (V-31); flat pay-as-you-go wins at our ticket | P2 |

## B. New strategies

| # | Path | Status | Tier |
|---|---|---|---|
| 66 | Corporate gifting pilot | OPEN | P1 |
| 67 | Hotel concierge network | OPEN | P2 |
| 68 | University society tastings | OPEN | P3 |
| 69 | Airbnb Experiences listing | OPEN | P3 |
| 70 | Wholesale batons to cafes | OPEN | P2 |
| 71 | Subscription chocolate club | OPEN | P2 |
| 72 | Farmers-market pop-ups | OPEN | P3 |
| 73 | Gift cards / corporate vouchers | OPEN | P2 |

## C. Pre-emptive prevention

| # | Path | Status | Tier |
|---|---|---|---|
| 74 | Fire risk assessment before opening | DONE (draft): fire risk assessment in docs/34 §1 | P1 |
| 75 | Lone-working policy | DONE (draft): docs/05 - check-in, panic alarm, close-early trigger, cash and CCTV discipline; pending legal/insurance review | P1 |
| 76 | GDPR pack (ICO, CCTV, POS notice) | DONE (draft): GDPR pack in docs/34 §2 | P1 |
| 77 | Emergency continuity runbook | DONE (draft): docs/05 - event, detect, action, close authority, incident log | P1 |
| 78 | Trademark search + UKIPO application | PARTIAL: trademark plan in docs/34 §4; UKIPO search not yet run | P1 |
| 79 | Domain and social handle lock-up | PARTIAL: both domains verified unregistered 2026-12-24 (V-32); not yet purchased | P2 |
| 80 | Pest control contract | DONE (spec): pest contract in docs/34 §5 | P2 |
| 81 | Legal-structure matrix (sole trader vs Ltd) | DONE: legal structure matrix in docs/34 §3 | P2 |

## D. Performance, memory, complexity, dependencies

| # | Path | Status | Tier |
|---|---|---|---|
| 82 | Cache `compute()` | DONE: frozen+slots Scenario make it hashable; lru_cache(512). Measured 0.28s vs 0.53s for 10k draws | P1 |
| 83 | `slots=True` on hot dataclasses | DONE: Scenario/PnLResult/MCResult/Daypart/VatParams/Role/BonusScheme | P1 |
| 84 | Cyclomatic-complexity budget (radon) | DONE: cap 21 (worst cli.main 20), ratchet toward 15 | P2 |
| 85 | Import-time budget test | DONE: import maison730.cli under 150ms (now 57ms) | P2 |
| 86 | Dependency firewall test | DONE: tests/test_invariants.py asserts stdlib-only imports | P1 |
| 87 | Golden CLI snapshot | DONE: tests/golden/cli.txt, regenerate with `make golden` | P1 |
| 88 | Optional numpy fast path (stdlib stays reference) | OPEN | P3 |

## E. Metaprogramming / meta-level

| # | Path | Status | Tier |
|---|---|---|---|
| 89 | Decorator-based decision registry | DONE: decisions.py registers metadata + compute(); decision_db seeds from it; tests compare registry, snapshot and DB | P1 |
| 90 | Evidence layer enforced at the data level | DONE: every decision seed row and every supplier price row carries an evidence marker | P1 |
| 91 | Number lint (every £ figure classified) | PARTIAL: `python -m maison730.number_lint` + per-file ratchet baseline (378 orphans, 21 files). Drive to zero before it becomes a hard gate | P1 |
| 92 | Docs manifest | DONE: docs/INDEX.md generated from every doc-control line; drift test fails the suite | P2 |
| 93 | Test-to-doc traceability | OPEN | P2 |
| 94 | Extract the venture-suite workflow as an estate skill | OPEN | P1 |

## F. Estate, migrations, kits

| # | Path | Status | Tier |
|---|---|---|---|
| 95 | Forgejo Pages static docs site | BLOCKED (instance on Installation page) | P2 |
| 96 | Pin the toolchain | DONE: .python-version = 3.14 (the verified interpreter; requires-python stays >=3.11). uv lock when uv is adopted | P1 |
| 97 | SSH-sign commits | OPEN | P2 |
| 98 | Backup restore drill | OPEN | P1 |
| 99 | Adopt mcp-kit-core for MCP surfaces | OPEN | P2 |
| 100 | Use civil-date for calendar arithmetic | OPEN | P3 |

## G. Gates, parallelisation, infrastructure

| # | Path | Status | Tier |
|---|---|---|---|
| 101 | `make fix` (ruff format + import order) | DONE: adopted, 32 files reformatted, vendored voice-lint excluded, reformat in .git-blame-ignore-revs | P1 |
| 102 | pytest-xdist + `slow` markers | DONE: marker registered, `make test-fast`; xdist available but not default (startup dominates at this size) | P2 |
| 103 | Santa-method review swarm before launch | OPEN | P1 |
| 104 | Backlog-as-issues | OPEN | P3 |
| 105 | NAS runbook | DONE: SimpleInfrastructureStack docs/nas-runbook.md (verified commands, failure levers, explicit TODOs) | P1 |

## Critical finding from the Santa review (fix next session, P1)

The plan-of-record roster does not staff the evening daypart it trades. `ROSTER_FULL` has day shifts ending by 18:00 and late shifts starting 23:15; docs/02 books evening trade (a double-digit share of revenue) inside the 18:00-23:15 gap. Either those staff-hours (about 21/wk at two staff on Fri/Sat, roughly half that at one) are missing from wages, or that revenue is unserviceable. Quantified Dec 2026 (docs/04 §2b, all in the model): the headline £16,721 assumes the owner staffs the evening unpaid; paid staffing gives £4,888; dropping the evening trade gives £8,623. The owner decides which reading becomes the plan of record - the £16,721 is now labelled owner-staffed evenings.


## If only ten get done next

90 (done) -> 91 -> 89 -> 86 (done) -> 87 (done) -> 63 -> 56 -> 78 -> 75 -> 103.
