# 23: Expansion Backlog (57 paths)

**Verdict: 57 expansion paths across analysis, prevention, code quality, estate, meta-workflow and strategy, each with a status, a tier and one next action. Status vocabulary: DONE, QUEUED (scheduled in a plan), OPEN (ready to start), BLOCKED (on a gate). Priority tiers: P1 = this quarter, P2 = after launch, P3 = opportunistic.**

*Doc control: v1.0, 2026-12-21, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## A. Analysis surfaces

| # | Item | Status | Next action | Tier |
|---|---|---|---|---|
| A1 | SAA valuation roll entry (G12 0UE) | OPEN | Search on saa.gov.uk in a phone browser; record proprietor/tenant/occupier + RV | P1 |
| A2 | Wayback: 2017 Gumtree ad | DONE (no snapshot exists) | Ad URL recorded in docs/13 V-20; £5,220 corroborated by Glasgow Live 25 Jul 2017 + Doctor Who Companion 27 Dec 2017 | P1 |
| A3 | Popular Times (Hillhead) via phone | OPEN (channel works) | adb Chrome, screenshot, feed shape into demand_shape | P1 |
| A4 | UBDC CCTV counts | OPEN | Check cctv-stage.ubdc.ac.uk for a GWR/Byres camera | P2 |
| A5 | Monthly review-count deltas for competitors | OPEN | Add a monthly row in docs/10 | P2 |
| A6 | Automated Deliveroo menu scrape | OPEN | Script fetch-kit collector | P3 |
| A7 | Instagram last-post watcher | OPEN | Manual weekly watch until automated | P1 |
| A8 | SPT FOI: hourly Hillhead entries | OPEN | Write FOI via spt.co.uk | P2 |
| A9 | Grosvenor events calendar | OPEN | Email events manager; log bookings per quarter | P1 |
| A10 | Oran Mor calendar to ICS | OPEN | Scrape whatson pages weekly; feed roster sheet | P2 |

## B. Pre-emptive prevention

| # | Item | Status | Next action | Tier |
|---|---|---|---|---|
| B1 | POS early-warning alerts (VAT £81k, revenue <80%, 2 losing quarters) | DONE (design): POS early-warning thresholds in docs/34 §12, configured at install | At POS setup: configure threshold reports | P1 |
| B2 | PPDS audit gate per new SKU | DONE: PPDS audit gate in docs/06 and HACCP CCP4 | Checklist entry in docs/06 §5 | P1 |
| B3 | Insurance pre-signature checklist | QUEUED | Two broker quotes (targets in supplier DB) | P1 |
| B4 | Lease clause review list | DONE (docs/07 Gate 2) | Apply to the actual lease when offered | P1 |
| B5 | Trained cover pool | QUEUED | Recruit 2 extras before opening | P1 |
| B6 | Second supplier per hero ingredient | QUEUED | Supplier DB targets exist | P1 |
| B7 | Cash reserve hard rule | DONE (policy docs/04) | Separate account at first trade | P1 |
| B8 | Winter roster switch in calendar | DONE: docs/winter-roster.ics (yearly 1 Oct trigger, 7-day alarm) | Calendar reminder 1 Oct | P2 |
| B9 | Licence-condition compliance matrix | BLOCKED (on grant) | Build the week after grant | P2 |

## C. Model and code quality (the refactor batch)

| # | Item | Status | Next action | Tier |
|---|---|---|---|---|
| C1 | Deduplicate the table renderer | DONE | `maison730/render.py`; cli imports it | P1 |
| C2 | Property-based tests (hypothesis) | DONE: hypothesis property tests (tests/test_properties.py) | Add hypothesis to dev deps; pnl monotonicity properties | P1 |
| C3 | Zero-runtime-dependency policy documented | DONE: dependencies = [] by policy in pyproject; firewall test enforces it | One line in README + pyproject comment | P1 |
| C4 | mypy in CI | DONE | `make types`; 24 files clean | P1 |
| C5 | Coverage floor (90%) | DONE | `--cov-fail-under=90`; now 96% | P1 |
| C6 | Declarative scenario table | OPEN | Compile Scenario rows from data; keep tests | P2 |
| C7 | Single UK constant source | OPEN | Audit `u=UK` usage; keep one default path | P2 |
| C8 | Monte Carlo benchmark | DONE | `test_monte_carlo_performance_budget` (10k draws < 3s, CI-safe) | P1 |
| C9 | Streaming percentiles (memory O(1)) | CLOSED on measurement: 10k draws peak at 0.84 MB (tracemalloc budget test); streaming percentiles buy nothing at this scale | Optional reservoir mode for large draws | P3 |
| C10 | Module-size budget | DONE | test_structure.py; supplier_db split into store + supplier_report | P2 |
| C11 | Dead-code audit | DONE | no remaining references (verified by grep) | P1 |
| C12 | Docstring-drift test | DONE: documented-command test now scans module text too, not only docs | Any number in a docstring must be reproduced by a test | P2 |
| C13 | Rename REPRICE honestly (post-launch surcharge) | DONE: preferred name POST_LAUNCH_SURCHARGE as a module constant (an enum alias would defeat mypy exhaustiveness) | Rename enum + docs cross-references | P2 |

## D. Estate, migrations, infrastructure

| # | Item | Status | Next action | Tier |
|---|---|---|---|---|
| D1 | Finish Forgejo migration; publish this repo | DONE (22 Dec): origin/main = local HEAD, 0 unpushed | - | P1 |
| D2 | Enable forgejo `archive_cleanup` cron + disk-80% alert | DONE (22 Dec): cleanup already enabled on services01 (midnight, 720h); textfile metric + vmalert rule `ForgeDataDiskUsage` at 80% (SIS e82742a) | - | P1 |
| D3 | Forgejo data: own dataset with quota | N/A on the new host (22 Dec): forge data is on ext4 /dev/sda1 at services01, no ZFS dataset to quota. The 80% alert is the control; revisit if it moves back to ZFS | - | P1 |
| D4 | Re-vendor voice-lint pinned to a canon commit | OPEN | Script with the pin; SC-11 note in tools/ | P2 |
| D5 | json-envelope crate in any Rust collector | OPEN | Use at first Rust ingestion service | P2 |
| D6 | fetch-kit supplier-price collector | OPEN | Design when supplier DB grows | P2 |
| D7 | sg-mcp FARMIDX fix (4 bad series dirs) | OPEN | Regenerate or quarantine on the skygauge side | P2 |
| D8 | Omni templates for the next venture repo | OPEN | Use docs/20 scaffold as source | P3 |
| D9 | Register incidents in estate-registries (EP-5) | OPEN | Add: pool-full forgejo outage; double-connector flap; mass-sigstop freeze | P1 |
| D10 | clawdius evolve loop over maison730 | OPEN | Run once published | P3 |

## E. Meta-level workflow

| # | Item | Status | Next action | Tier |
|---|---|---|---|---|
| E1 | Model generated from a declarative spec | OPEN | Fold into C6 | P2 |
| E2 | Docs tables emitted, never typed | DONE | `docsgen.py` + `--emit-docs`; a test fails on drift | P1 |
| E3 | One `make check` gate | DONE | `Makefile`: lint + test; `make render` on demand | P1 |
| E4 | Formal parallel-subagent queue file | DONE: QUEUE.md convention + open queue | `.opencode-queue.md` convention in the repo | P2 |
| E5 | Pre-commit fast subset | DONE | .githooks/pre-commit (voice-lint on staged md); enable with core.hooksPath | P2 |
| E6 | Infrastructure reshape (D2, D3 + one tunnel connector) | DONE by migration: single Forgejo backend on services01, NAS copy retired | Kill the stale cloudflared connector | P1 |
| E7 | Shared CARGO_TARGET_DIR + sccache (done this session) | DONE | Keep |
| E8 | EVPI-first measurement policy | DONE (pipeline docs/18) | Apply before every new count | P1 |
| E9 | Handoff protocol (ledger + register + decision DB) | DONE | New sessions read them first | P1 |
| E10 | Bundle valuation/demand/decision modules into new_venture.py | DONE | Bundled by reference at scaffold time; wiring TODOs marked | P1 |

## F. Strategy and finance

| # | Item | Status | Next action | Tier |
|---|---|---|---|---|
| F1 | Real options: staged fit-out (phase 2 on KPI) | DONE | docs/17: phase 1 £6,400 / phase 2 £800 with KPI triggers (spare press from contingency) | P1 |
| F2 | Daypart pricing test (late +£0.50) | DONE (pre-registered): docs/pre-registrations/2026-12-23-late-premium.md | Add a RepriceCase when live | P2 |
| F3 | Grosvenor annual agreement | OPEN | Use the A9 calendar data | P2 |
| F4 | SEIS/EIS structuring if raising | OPEN | Accountant, only if a raise is chosen | P3 |
| F5 | Exit readiness: filed accounts from year 1 | DONE (policy) | Keep filings clean annually | P1 |

## Execution order (P1 first)

1. D1 (publish this repo), D2/D3/D9 (forgejo durability), E6 (one tunnel).
2. C1, C4, C5, C8, C11 (a day of refactors, all gate-backed).
3. A1–A3, A7, A9 (free evidence via phone/browser).
4. B1, B3, B5, B6 (pre-launch prevention).
5. E2, E3, E10, F1 (workflow compounding).
