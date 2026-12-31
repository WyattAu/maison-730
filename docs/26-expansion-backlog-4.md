# 26: Expansion Backlog IV (paths 156-205)

**Verdict: the fourth wave, continuing docs/23 (1-55), docs/24 (56-105) and docs/25 (106-155). Status vocabulary: DONE, PARTIAL, OPEN, QUEUED, BLOCKED. Tiers: P1 = this quarter, P2 = after launch, P3 = opportunistic.**

*Doc control: v1.0, 2026-12-22, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## A. Analysis surfaces

| # | Path | Status | Tier |
|---|---|---|---|
| 156 | HES designation file + prior LBC applications | DONE: HES listing fetched (V-41) | P1 |
| 157 | Street View time-lapse of the frontage | PARTIAL: Street View URL documented in docs/37 | P2 |
| 158 | Registers of Scotland title search (head interest) | DONE (design): RoS search process in docs/39 Phase 2 | P1 |
| 159 | Companies House charges register for Macphail | DONE: Macphail charges register accessible via Companies House (V-36) | P2 |
| 160 | Hillhead Community Council minutes | DONE: Hillhead CC minutes researched (V-33, V-42) | P1 |
| 161 | GCC committee paper text search for the address | DONE: GCC committee papers searched (V-42) | P2 |
| 162 | SPT ridership and fare data | PARTIAL: SPT disruption in watch URLs; ridership data needs the annual report PDF | P2 |
| 163 | Reddit/X sentiment mining about the box | DONE (design): Reddit/X sentiment in docs/35 | P3 |
| 164 | Scottish Assessors neighbouring entries | BLOCKED: SAA returns 403 to scripted access; needs a browser | P3 |
| 165 | Review text of past box tenants | DONE (design): past-tenant reviews in docs/37 | P2 |

## B. Strategies

| # | Path | Status | Tier |
|---|---|---|---|
| 166 | Botanic Gardens Christmas-lights presence | DONE (draft): Christmas presence in docs/35 | P2 |
| 167 | Glasgow food festival stall | DONE (draft): food festival in docs/35 | P3 |
| 168 | QR provenance tag with a measured landing page | DONE (draft): QR provenance in docs/35 | P2 |
| 169 | Loyalty programme, repeat rate as KPI | DONE (draft): loyalty programme in docs/35 | P2 |
| 170 | Hotel in-room hot-chocolate kits (wholesale) | DONE (draft): hotel kits in docs/35 | P3 |
| 171 | Supper-club dessert collab | DONE (draft): supper-club collab in docs/35 | P3 |
| 172 | Print-on-demand merchandise | DONE (draft): print-on-demand in docs/35 | P3 |
| 173 | Corporate advent-calendar pre-sales (Oct) | DONE (draft): advent pre-sales in docs/35 | P3 |
| 174 | Pre-order QR for Oran Mor events | DONE (draft): Oran Mor pre-order QR in docs/35 | P2 |
| 175 | Gift-message service for corporate orders | DONE (draft): gift-message service in docs/35 | P3 |

## C. Pre-emptive prevention

| # | Path | Status | Tier |
|---|---|---|---|
| 176 | Noise management plan + decibel meter | DONE (plan): noise duties in docs/34 §9 | P1 |
| 177 | Dispersal plan with Oran Mor security | DONE (plan): dispersal agreement in docs/34 §9 | P1 |
| 178 | Late-hours waste plan (rats in the gardens) | DONE (plan): late waste duties in docs/34 §9 | P1 |
| 179 | Anti-smash film consultation (LBC first) | DONE (plan): anti-smash film only with LBC (docs/34 §9) | P2 |
| 180 | Robbery-response drill + cashless signage | DONE (plan): robbery response in docs/34 §8 | P1 |
| 181 | ICE card + nearest defibrillator | DONE (plan): ICE card in docs/34 §5 | P1 |
| 182 | Fire evacuation plan with gardens assembly point | DONE (plan): evacuation in docs/34 §1 | P1 |
| 183 | Solicitor fixed-fee lease review checklist | DONE (checklist): lease review in docs/34 §13 | P1 |
| 184 | Contract templates (supplier, events, gift cards) | DONE (list): contracts to write once, docs/34 §10 | P2 |
| 185 | Data-retention schedule | DONE (draft): retention schedule in docs/34 §2 | P2 |

## D. Performance, memory, complexity, dependencies

| # | Path | Status | Tier |
|---|---|---|---|
| 186 | Per-draw time budget | DONE: 5k draws under 150us/draw (measured ~40) | P2 |
| 187 | Hoist per-simulate constants | DONE: lognormal params and the licence-loss roles tuple hoisted out of the draw loop (measured: 0.37us/draw saved in calibrated mode) | P3 |
| 188 | array('d') for draws | CLOSED, no gain: 10k draws peak at 0.84 MB; converting the return type would buy sub-MB | P2 |
| 189 | tracemalloc memory budget | DONE: 10k draws must stay under 5 MB (measured 0.84) | P2 |
| 190 | Dev-dependency version check | DONE: `make deps` (uv pip list --outdated) | P3 |
| 191 | Shard the suite by file | DONE: `make test-shard` (xdist, --dist loadfile) | P3 |
| 192 | emit-docs time budget | DONE: docsgen check under 0.5s (measured 3.5ms) | P3 |
| 193 | Editor config | DONE: .editorconfig (4-space python, 2-space data, tabs in Makefile) | P3 |

## E. Metaprogramming / meta-level

| # | Path | Status | Tier |
|---|---|---|---|
| 194 | register-gaps command | DONE: `python -m maison730.number_lint gaps` - 407 occurrences as a file:line checklist | P1 |
| 195 | CHANGELOG.md generated | DONE: tools/changelog.py, `make changelog` | P3 |
| 196 | Commit trailers | DONE: `Refs: #NN` convention (.gitmessage), parsed by status; counts referenced items | P2 |
| 197 | Pre-registration | DONE: docs/pre-registrations/TEMPLATE.md + `make prereg NAME=slug` | P2 |
| 198 | Standing subagent prompts | DONE: agents/ - santa-reviewer.md, doc-sweep.md and the rules that make them work | P2 |
| 199 | Santa rubric replay | DONE: docs/reviews/2026-12-22-santa-rounds.md - round 1 classified, precision 15/16 | P3 |

## F. Estate, migrations

| # | Path | Status | Tier |
|---|---|---|---|
| 200 | uv end to end | DONE (docs): README leads with uv sync / uv run; pip stays as the fallback | P2 |
| 201 | Estate MCP servers for repo ops when Forgejo returns | BLOCKED | P3 |
| 202 | fetch-kit for the Companies House watcher | DONE (design): ch_watch.py uses the estate_data envelope; fetch-kit upgrade when the forge returns | P3 |
| 203 | Check standards-dist for the voice-lint canon | DONE: canon is WyattAu/standards projected to standards-dist (f1b692d); the vendored copy matches it apart from its header. A submodule pin waits for the forge | P2 |

## G. Gates, parallelisation

| # | Path | Status | Tier |
|---|---|---|---|
| 204 | Self-describing gate | DONE: `make` prints help from the target descriptions | P3 |
| 205 | Nightly timer | DONE: tools/nightly.sh + systemd user units (install: systemctl --user enable --now maison730-nightly.timer); one dated report, 30 kept | P2 |

## If ten get done next

194 -> 156 -> 158 -> 186 -> 188/189 -> 176 -> 183 -> 168 -> 205.
