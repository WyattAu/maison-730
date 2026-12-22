# 25: Expansion Backlog III (paths 106-155)

**Verdict: the third wave, continuing docs/23 (1-55) and docs/24 (56-105). Status vocabulary: DONE, PARTIAL, OPEN, QUEUED, BLOCKED. Tiers: P1 = this quarter, P2 = after launch, P3 = opportunistic.**

*Doc control: v1.0, 2026-12-22, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## A. Analysis surfaces

| # | Path | Status | Tier |
|---|---|---|---|
| 106 | Rent-roll triangulation (monthly listings from the 3 agents) | OPEN | P1 |
| 107 | Review text mining across 14 competitors | OPEN | P2 |
| 108 | Customer vocabulary map from reviews | OPEN | P3 |
| 109 | Weather-yield backtest (10 years through demand_shape) | OPEN | P1 |
| 110 | Hotel occupancy seasonality | OPEN | P2 |
| 111 | Eventbrite/venue scan for classes | OPEN | P3 |
| 112 | Instagram engagement-rate benchmark | OPEN | P3 |
| 113 | Post-launch daypart elasticity from Zettle | QUEUED (live) | P2 |
| 114 | OSM pedestrian network + walking counts | OPEN | P3 |

## B. Strategies

| # | Path | Status | Tier |
|---|---|---|---|
| 115 | Corporate gifting engine (30 firms/quarter) | OPEN | P1 |
| 116 | Hotel lobby Christmas pop-up | OPEN | P3 |
| 117 | Team chocolate-making workshops | OPEN | P2 |
| 118 | Wedding-favour line with a photographer | OPEN | P2 |
| 119 | Student welcome-week hampers | OPEN | P3 |
| 120 | Limited-edition bar with a local artist | OPEN | P3 |
| 121 | B2B office hot-chocolate drops | OPEN | P2 |
| 122 | Ticketed chocolate-tasting flights | OPEN | P3 |
| 123 | Cold-snap pre-order offer | OPEN | P2 |

## C. Pre-emptive prevention

| # | Path | Status | Tier |
|---|---|---|---|
| 124 | HACCP flow + SFBB pack before registration | OPEN | P1 |
| 125 | Allergen supplier-lock (sheets with expiry, gate purchases) | OPEN | P1 |
| 126 | Temperature-logging fridge sensor | OPEN | P2 |
| 127 | Level-2 hygiene training per hire | OPEN | P1 |
| 128 | E. coli 0157 press controls | OPEN | P1 |
| 129 | Insurance schedule audit | OPEN | P1 |
| 130 | Utility standing-charge check | OPEN | P1 |
| 131 | Key-control log and lock changes | OPEN | P2 |
| 132 | First-aid kit + trained first aider | OPEN | P1 |

## D. Performance, memory, complexity, dependencies

| # | Path | Status | Tier |
|---|---|---|---|
| 133 | cProfile the full CLI | OPEN | P2 |
| 134 | Cache `licence_ev()` | CLOSED, no gain: 74 us/call warm (compute is already memoised); a cache would add a mutable-result hazard for nothing | P1 |
| 135 | Tighten the complexity cap toward 15 | OPEN | P2 |
| 136 | mypy on tests/ | OPEN | P2 |
| 137 | Pin dev dependencies in a lock | OPEN | P2 |
| 138 | Wheel-build smoke test | OPEN | P3 |
| 139 | Markdown link checker | DONE: tests/test_doc_links.py (internal links must resolve; all currently do) | P1 |
| 140 | Golden snapshot for the risk section | OPEN | P2 |

## E. Metaprogramming / meta-level

| # | Path | Status | Tier |
|---|---|---|---|
| 141 | Auto-ADR from decision commits | OPEN | P2 |
| 142 | Decision changelog (snapshot diff per commit) | DONE: `python -m maison730.decision_db changelog` from git history, rounding-only noise filtered, temp-repo test | P2 |
| 143 | One `status` command from git + docs/23 + docs/24 | OPEN | P2 |
| 144 | Executable docs (python fences as doctests) | OPEN | P3 |
| 145 | Santa rounds as a standing review queue | OPEN | P2 |
| 146 | README repo map generated from the manifest | OPEN | P2 |
| 147 | Doc-control grammar check (status vocabulary, SUPERSEDED names its successor) | OPEN | P2 |

## F. Estate, migrations, kits

| # | Path | Status | Tier |
|---|---|---|---|
| 148 | Scaffold published as a Forgejo template repo | BLOCKED (forge down) | P2 |
| 149 | voice-lint as a pinned submodule | OPEN | P2 |
| 150 | Docs as an mdBook site | BLOCKED (forge down) | P3 |
| 151 | Adopt uv with a lockfile | OPEN | P2 |
| 152 | Kit candidacy for render/decision_registry/number_lint/docsgen | OPEN | P3 |

## G. Gates, parallelisation, infrastructure

| # | Path | Status | Tier |
|---|---|---|---|
| 153 | sys-check probe for the Forgejo Installation page | DONE: plus a repo-data probe (/api/v1/repos/search must be 200). It fires right now (HTTP 500 on the public forge) | P1 |
| 154 | Prometheus rules as code for the NAS | OPEN | P1 |
| 155 | One gate, two speeds (`make check` / `make check-full`) | OPEN | P2 |

## If ten get done next

153 -> 134 -> 139 -> 142 -> 124 -> 125 -> 106 -> 115 -> 148 -> 152.
