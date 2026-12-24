# 27: Expansion Backlog V (paths 206-255)

**Verdict: the fifth wave, continuing docs/23 (1-55) through docs/26 (156-205). Status vocabulary: DONE, PARTIAL, OPEN, QUEUED, BLOCKED. Tiers: P1 = this quarter, P2 = after launch, P3 = opportunistic.**

*Doc control: v1.0, 2026-12-22, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## A. Analysis surfaces

| # | Path | Status | Tier |
|---|---|---|---|
| 206 | City-wide police-box roll (SAA entries for every reused box) | OPEN | P2 |
| 207 | Licensing decision database from committee papers | OPEN | P1 |
| 208 | Own-brand social mention tracking | OPEN | P2 |
| 209 | Sales-vs-weather validation once live | OPEN | P2 |
| 210 | Walking isochrones (15-min) for the resident pool | OPEN | P2 |
| 211 | G12 commercial rent index from agent data | OPEN | P2 |
| 212 | Macphail's other box lettings as rent comparables | OPEN | P1 |
| 213 | Historic licence conditions for 730 GWR | OPEN | P1 |
| 214 | Popular Times for the Botanic Gardens entrance | OPEN | P2 |
| 215 | UofG campus growth plans to 2030 | OPEN | P3 |

## B. Strategies

| # | Path | Status | Tier |
|---|---|---|---|
| 216 | Oran Mor VIP-bar event supply | OPEN | P2 |
| 217 | Corporate winter-wellness cart (December) | OPEN | P2 |
| 218 | Private-label bars for other businesses | OPEN | P3 |
| 219 | Running-club partnership | OPEN | P2 |
| 220 | Proposal packages | OPEN | P3 |
| 221 | Kids' birthday hot-chocolate kits | OPEN | P3 |
| 222 | Puppuccino variant | OPEN | P2 |
| 223 | Christmas-lights market stall | OPEN | P2 |
| 224 | Gift-card wholesale to hotels | OPEN | P3 |
| 225 | Artist-collab souvenir cup | OPEN | P3 |

## C. Prevention: the viewing-day measurement pass

| # | Path | Status | Tier |
|---|---|---|---|
| 226 | Electrical capacity audit (simultaneous load) | DONE (checklist): electrical capacity in docs/34 §7 | P1 |
| 227 | Water pressure and quality at the tap | DONE (checklist): water at the tap in docs/34 §7 | P1 |
| 228 | Internet redundancy for card payments | DONE (checklist): card connectivity redundancy in docs/34 §7 | P1 |
| 229 | Extinguisher types for an electrical kitchen | DONE (checklist): extinguisher class in docs/34 §1 | P1 |
| 230 | No gas: verified and documented | DONE (checklist): no-gas verification in docs/34 §7 | P1 |
| 231 | Accessibility measurement (step, width, ramp under LBC) | DONE (checklist): accessibility measurement in docs/34 §7 | P2 |
| 232 | Queue footprint (rope line not blocking the pavement) | DONE (checklist): queue footprint in docs/34 §7 | P1 |
| 233 | Waste contract sized for the late trade | DONE (checklist): waste sizing in docs/34 §7 | P2 |
| 234 | Damp, rot and roof survey | DONE (checklist): damp and roof survey in docs/34 §7 | P1 |
| 235 | Meter locations and account transfer documented | DONE (checklist): meters and transfer in docs/34 §7 | P1 |

## D. Performance, complexity, dependencies

| # | Path | Status | Tier |
|---|---|---|---|
| 236 | Fast path for the wage inner loop | DONE: _components_tuple hot path; dict API unchanged | P3 |
| 237 | Slots lint | DONE: AST test; 18 dataclasses given slots=True | P2 |
| 238 | Freeze-by-default lint | DONE: mutable dataclasses need a reasoned allowlist entry | P2 |
| 239 | Python matrix in CI (3.11 floor + 3.14) | OPEN | P2 |
| 240 | Peak-RSS cap on the CLI | DONE: slow test caps process peak RSS at 400 MB | P3 |
| 241 | Dev-dependency licence audit | DONE: make licences generates docs/dev-licences.md from metadata | P3 |
| 242 | Vulture dead-code pass | DONE: `make deadcode` at 80% (clean); the one real find (calibration mean_per_hour) removed | P2 |
| 243 | Incremental ruff rule expansion | DONE: ruff bugbear rules enabled and clean | P3 |

## E. Metaprogramming / meta-level

| # | Path | Status | Tier |
|---|---|---|---|
| 244 | Trailer-status gate | DONE: `make trailers` / status --check-trailers; runs in the nightly (it checks committed history, so it cannot gate its own commit) | P1 |
| 245 | Session ledger in the repo | OPEN | P2 |
| 246 | pytest-testmon in the hook | DONE: make test-changed (testmon); plugin verified loading | P3 |
| 247 | Flaky-test quarantine with a retry budget | DONE: reruns quarantined to the nightly (PYTEST_OPTS), never the fast gate | P2 |
| 248 | docs/llms.txt generated from the manifest | DONE: llms.txt generated from the manifest by docsgen | P2 |
| 249 | Commit-message lint in the pre-commit hook | DONE: .githooks/commit-msg validates conventional subjects and Refs trailers | P2 |

## F. Estate, migrations

| # | Path | Status | Tier |
|---|---|---|---|
| 250 | Document the repo-lease push gate | DONE: OPS.md - remotes, the 240-minute lease, push-verified.sh, runner constraint | P1 |
| 251 | Mirror to GitHub (the public mirror) | DONE: GitHub mirror created and pushed (WyattAu/maison-730) | P2 |
| 252 | Use push-verified.sh for automated pushes | DONE: ops/hosting/push-verified.sh is the sanctioned push path (OPS.md) | P3 |
| 253 | Move the deployed monitoring config back into version control | DONE: the source was found at SIS stacks/monitoring; the ForgeDataDiskUsage rule is now in that tracked file, so host and repo agree | P1 |

## G. Gates, parallelisation

| # | Path | Status | Tier |
|---|---|---|---|
| 254 | Forgejo Actions workflow | DONE: .forgejo/workflows/ci.yml; run 98432 SUCCESS after fixing clone auth (per-command token header) and the missing ensurepip (venv bootstrap) | P1 |
| 255 | CI matrix wiring | DONE: 03:30 schedule; 'full gate' step (coverage + number lint) only on scheduled runs, pushes keep the fast gate. Run 98919 green; the schedule itself first fires at 03:30 | P2 |

## If ten get done next

244 -> 253 -> 250 -> 237/238 -> 226 -> 234 -> 254 -> 219 -> 206.
