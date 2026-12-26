# Ledger

Append-only session state (docs/30 #305). Resume from the top block, never from memory.

## Resume block (2026-12-26)

| Field | Value |
|---|---|
| Plan of record | `R-signature-120k`: EBITDA £16,721, RTC 232%, P(loss) 11% (owner-staffed evenings; paid evening cover £4,888, evening dropped £8,623) |
| Scaling unit | paid staff, no evening: £8,623; optimised (2 extra nights at 60% yield): £12,481; 25 units net £276,036 on £375,000 capital |
| The one unproven number | night yield (A-14): pre-registered, needs a counted Thursday |
| Gate | `make check` = voice-lint strict + mypy (code and tests) + suite; `make check-full` adds coverage floor + number lint |
| Repo location | `~/dev/src/forgejo.wyattau.com/wyatt_admin/maison-730` (estate convention; moved 23 Dec from `~/dev/maison-730`) |
| Forge | forgejo.wyattau.com (services01): CI workflow green; pushes intermittent, retry `git push origin main` |
| Open owner decisions | evening-hours reading; lease/licence reply from Macphail (chase 28 Dec phone, 4 Jan written) |
| Next actions | push done (all remotes synced); count a Thursday night; licensing pre-app; late-hours per-city research done for 5 EU markets |

## Log

| Date | Milestone | Evidence |
|---|---|---|
| 2026-12-21/22 | Santa rounds 1-2 over the doc suite; NI base corrected (holiday pay NI-able, UST cap) | commits 6a223dc, 9c33e68, b19439b |
| 2026-12-22 | Forgejo D1/D2: repo published; archive cleanup enabled; forge disk metric + 80% alert live | SIS e82742a; vmalert rule ForgeDataDiskUsage |
| 2026-12-22 | CI server-side: run 98432 SUCCESS (clone auth + venv bootstrap fixed by honest iteration) | .forgejo/workflows/ci.yml |
| 2026-12-23 | docs/28 business review; docs/29 scaling strategy; docs/30 wave VI; docs/31 franchise pack | commits 284d9b8..f317b88 |
| 2026-12-23 | Jurisdiction matrices: GB verified, 8 markets explicit TODOs; correlated portfolio model | maison730/jurisdictions.py, scale.portfolio |

| Date | Milestone | Evidence |
|---|---|---|
| 2026-12-24/25 | Backlogs VII (docs/32) executed; repo moved to estate layout; US/CA/AU matrices verified; jurisdiction_constants.py; v0.1.0 released with wheel | commits 15f505f..e140a62 |
| 2026-12-25/26 | EU late-hours licensing verified (Dublin SEO, Berlin Sperrzeit abolished, Amsterdam fastfood category, Paris food unrestricted); docs/37 dossier | commit 706ba13; V-40 |