# Maison 730: 730D Great Western Road

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

**Business plan, financial model, and ops documentation for a 4ft × 4ft heritage police box kiosk** trading as a quiet-luxury Parisian *croque & chocolat* window opposite Òran Mór, Glasgow.

## Verdict (read this first)

The original plan claimed **~£27.2k/yr hands-off EBITDA (RTC 378%)**. A full CFO + compliance stress-test (docs/08) found the model omitted VAT entirely, mis-scoped the late-hours licence (Glasgow policy caps late trading at 03:00, not 03:15), and under-counted roster hours. The deep-analysis pass (docs/09–11) then replaced point estimates with distributions, verified 14 competitors, the demand calendar, and sector benchmarks.

**Plan of record `R-signature-120k`: £16,721/yr EBITDA (RTC 232%), Monte-Carlo P(loss) 11%, median year £13,250 (owner-staffed evenings; paid evening cover gives £4,888, dropping the evening trade £8,623, docs/04 §2b)**, achieved by launching the menu already priced for VAT via the Signature tier (£6.50 chaud, V60 £5.00; specialist-anchored per docs/11) and running the two-role payroll (under-21 day crew = no employer NI below the UST; senior crew on nights). No surcharge announcement, no absorb squeeze. Worth pursuing **only if four gates clear, in order**:

0. **Availability**: the box has had 4+ tenants since 2004 (last: The Butter Box, Jul 2024). No vacant lease, no project.
1. **Late-hours licence ≥ 02:00** (target 03:00) + written landlord consent; below 02:00 the case falls to a midnight grant (£4,117) or the refusal floor (£1,005) → pivot or walk.
2. **Ratepayer-friendly lease** (SBBS £0 rates verified in writing, fixed/CPI-capped rent) + Listed Building Consent feasibility (the box is Cat B listed, LB32515; the 2011 kiosk record is indicative only, not an LBC grant).
3. **Tax opinion** on company connection (Employment Allowance = +£4,197/yr) and the VAT registration plan (priced-in via the signature tier).

## The model is the source of truth

Every table in `docs/` is emitted from the `maison730` Python package, and the prose figures are tracked by number-lint: a ratchet that lets unregistered £ figures shrink but never grow. Tests fail when either drifts.

```bash
uv sync                        # or: pip install -e '.[dev]'
uv run pytest                  # or: pytest - the full suite
python -m maison730 --markdown # render tables on demand (sections: scenarios, risk, ...)
python -m maison730 --emit-docs  # rewrite the marked tables in README and docs/
```

Headline outputs (Dec 2026 parameters, £15/hr base, 50 trading weeks):

<!-- BEGIN:headline -->
| Scenario                                            | Revenue  | EBITDA      | RTC      |
| --------------------------------------------------- | -------- | ----------- | -------- |
| A-day-only (Thu–Sun days)                           | £60,600  | **−£3,195** | **−44%** |
| C-surgical-26pct (45h, VAT absorbed)                | £105,250 | **£6,263**  | **87%**  |
| R-absorb-115k (VAT absorbed)                        | £115,000 | **£11,550** | **160%** |
| R-cap-88k-ea (under VAT threshold + EA)             | £88,000  | **£13,073** | **182%** |
| R-signature-120k (PLAN OF RECORD, two-role payroll) | £120,000 | **£16,721** | **232%** |
| R-reprice-115k (post-launch surcharge variant)      | £115,000 | **£18,925** | **263%** |
| R-midnight-clip (licence floor case)                | £62,200  | **£1,005**  | **14%**  |
| R-cap-88k-stress (−20% revenue)                     | £70,400  | **−£2,964** | **−41%** |
<!-- END:headline -->

## Repo map

<!-- BEGIN:repomap -->
| Path                                 | Contents                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `docs/01-concept-and-brand.md`       | 01: Concept & Brand                                                                                                                                                                                                                                                                                                                                                                            |
| `docs/02-market-and-dayparts.md`     | 02: Market & Dayparts                                                                                                                                                                                                                                                                                                                                                                          |
| `docs/03-menu-and-unit-economics.md` | 03: Menu & Unit Economics                                                                                                                                                                                                                                                                                                                                                                      |
| `docs/04-financial-model.md`         | 04: Financial Model                                                                                                                                                                                                                                                                                                                                                                            |
| `docs/05-operations.md`              | 05: Operations & SOPs                                                                                                                                                                                                                                                                                                                                                                          |
| `docs/06-compliance.md`              | 06: Compliance                                                                                                                                                                                                                                                                                                                                                                                 |
| `docs/07-diligence-checklist.md`     | 07: Diligence Checklist (before spending a single pound)                                                                                                                                                                                                                                                                                                                                       |
| `docs/08-decision-record.md`         | 08: Decision Record: what the audit changed and why                                                                                                                                                                                                                                                                                                                                            |
| `docs/09-uncertainty-and-risk.md`    | 09: Uncertainty & Risk (Monte Carlo, break-even, capture feasibility)                                                                                                                                                                                                                                                                                                                          |
| `docs/10-competitive-intel.md`       | 10: Competitive Intelligence (verified Dec 2026)                                                                                                                                                                                                                                                                                                                                               |
| `docs/11-benchmarks.md`              | 11: Industry Benchmarks & External Evidence (Dec 2026)                                                                                                                                                                                                                                                                                                                                         |
| `docs/12-landlord-enquiry.md`        | 12: Landlord enquiry draft (Gate 0 + Gate 1 instrument)                                                                                                                                                                                                                                                                                                                                        |
| `docs/13-evidence-register.md`       | 13: Evidence Register                                                                                                                                                                                                                                                                                                                                                                          |
| `docs/14-risk-register.md`           | 14: Risk Register                                                                                                                                                                                                                                                                                                                                                                              |
| `docs/15-decision-analysis.md`       | 15: Decision Analysis: Gates, Branches and Expected Outcomes                                                                                                                                                                                                                                                                                                                                   |
| `docs/16-data-room-index.md`         | 16: Data-Room Index                                                                                                                                                                                                                                                                                                                                                                            |
| `docs/17-roadmap.md`                 | 17: Roadmap                                                                                                                                                                                                                                                                                                                                                                                    |
| `docs/18-data-pipeline.md`           | 18: Data Pipeline & Probabilistic Analysis                                                                                                                                                                                                                                                                                                                                                     |
| `docs/19-surfaces-map.md`            | 19: Surfaces Map (every angle of evidence for this business)                                                                                                                                                                                                                                                                                                                                   |
| `docs/20-venture-playbook.md`        | 20: Venture Playbook (the standardised process)                                                                                                                                                                                                                                                                                                                                                |
| `docs/21-pe-ma-playbook.md`          | 21: PE/M&A Playbook (institutional process on micro-ventures)                                                                                                                                                                                                                                                                                                                                  |
| `docs/22-supplier-analysis.md`       | 22: Supplier Analysis                                                                                                                                                                                                                                                                                                                                                                          |
| `docs/23-expansion-backlog.md`       | 23: Expansion Backlog (57 paths)                                                                                                                                                                                                                                                                                                                                                               |
| `docs/24-expansion-backlog-2.md`     | 24: Expansion Backlog II (paths 56-105)                                                                                                                                                                                                                                                                                                                                                        |
| `docs/25-expansion-backlog-3.md`     | 25: Expansion Backlog III (paths 106-155)                                                                                                                                                                                                                                                                                                                                                      |
| `docs/26-expansion-backlog-4.md`     | 26: Expansion Backlog IV (paths 156-205)                                                                                                                                                                                                                                                                                                                                                       |
| `tools/new_venture.py`               | scaffolds a new venture suite with the full rigor apparatus (docs/20)                                                                                                                                                                                                                                                                                                                          |
| `maison730/`                         | model package (listed below from the package itself): accounts, allergens, calibration, cli, constants, decision_db, decision_registry, decisions, demand_shape, docsgen, elasticity, feasibility, labels, licence, machine_sampling, menu, montecarlo, number_lint, pnl, render, roster, scenarios, scenarios_evening, status, supplier_db, supplier_report, suppliers, valuation, vat, wages |
| `tests/`                             | pytest suite locking every headline figure, plus the docs and evidence invariants                                                                                                                                                                                                                                                                                                              |
| `data/`                              | estate.data seeds and evidence: suppliers, decisions, machines, number-lint baseline, raw iXBRL filings                                                                                                                                                                                                                                                                                        |
<!-- END:repomap -->

## Deep analysis (Dec 2026: second pass)

This repo now carries a full evidence layer beyond the corrected P&L:

- **Monte Carlo** (10k draws/scenario, seeded): honest outcome distributions, plan-of-record mean £11,995, **P(loss) 11%** (10–38% across the primary scenarios; 62% midnight clip, 84% capped stress), worst cases down to −£24,087. Revenue is the only lever that matters (tornado: ±15% revenue = ±£7.9k; every cost lever <£2.5k). docs/09
- **Break-even**: £68,682–£95,058 across the R scenarios; day-only cannot break even (needs £65,278, plans £60,600). docs/09
- **Competitive OSINT** (14 venues): the late-night gap is real **from 23:00** (Cottonrake Café/Loop & Scoop/Caravan all close at exactly 23:00; only Cuvée West End trades later, to 01:00). £4.80 chaud is at the neighbourhood ceiling but *below* Scottish specialists (Knoops £7.90, Unorthodox £8.50–£12); £9 croque is unoccupied territory. Live threat: **Toastie Kitchin (Byres Rd, 1 Dec 2026)**. docs/10
- **Site & demand diligence**: Òran Mór confirmed as the only West End venue open to 3am (12–13 exit waves/month); UoG presence ~31–33 wks/yr; winter daylight (sunset 15:44 Dec) makes day trade bimodal; **the box has had 4+ tenants since 2004 (last: The Butter Box, Jul 2024), availability is diligence gate 0**. docs/02, docs/09
- **Benchmarks**: labour is 42.9% of revenue in the capped scenario (sector 30–35%); the plan of record improves it with the two-role payroll (34.2% at £120k) and the signature tier. ONS SIC-56 survival 54.9% @3yr / 32.9% @5yr; cost pass-through ~60% to prices (OBR) supports launch-priced-for-VAT; a near-identical GWR premises was refused past-midnight hours in Aug 2025 → the **`R-midnight-clip` scenario: EBITDA falls to £1,005 (P(loss) 62%); the pre-app licensing meeting is the highest-value hour in the project**. docs/11
- **Opportunity cost** (IBKR market data): VWRL 5-yr CAGR 8.2% → £7,200 passively earns ~£600/yr, liquid, zero labour. The kiosk earns 3–24× that across the Monte-Carlo distribution; it is a job-return question, not a capital-return question. docs/09 §7
- **Growth engine** (docs/09 §6): B2B wedding favours + corporate tins + late-night pre-orders ≈ **+£3.6k/yr** on top of the plan of record; full-pipeline case ~£24k/yr with EA, no extra traded hours.

## Status

- [x] Plan refinement + audit (docs/08)
- [x] Model + tests (full suite, CI on every push)
- [x] Deep analysis: Monte Carlo, competitor OSINT, site/demand, benchmarks (docs/09–11)
- [x] **Plan of record defined**: R-signature-120k, signature-tier launch pricing, seasonal rosters, licensing ladder, exit triggers
- [x] **Evidence register** (docs/13): every number VERIFIED / DERIVED / ASSUMED-with-measurement; no figure enters a decision unclassified
- [x] **Gate 0 answered (21 Dec 2026): the box is VACANT**, last tenant (The Butter Box) permanently closed, verified via Google Maps + site visit (docs/evidence/)
- [ ] Gates 1–3 diligence (docs/07), **nothing is spent before these clear**; next action: chase the Macphail reply (phone 28 Dec, written 4 Jan; docs/12)
- [ ] Fit-out, licence application, first trade

*Private repo, commercial-in-confidence. Not tax or legal advice; the gates in docs/07 exist precisely to get the opinions that are.*
