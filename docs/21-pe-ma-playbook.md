# 21: PE/M&A Playbook (institutional process on micro-ventures)

**Verdict: the same discipline that governs a fund's deal cycle applies at kiosk scale, because the failure modes are scale-free: unbounded downside, unquantified upside, unmanaged drags. This repo now runs the full cycle: origination (docs/19 surfaces), underwriting (`valuation.py`: IRR, MOIC, NPV, expected value over the Monte Carlo), diligence (docs/07 gates, docs/13 register), IC memo (README verdict + docs/15), monitoring (docs/14 triggers), exit (docs/05 triggers). The underwriting output for the plan of record: E[IRR] 134%, median 151%, P(IRR<0) 12%, P(MOIC<1) 12% (current model, 2026-12-21).**

*Doc control: v1.0, 2026-12-21, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## 1. The deal lifecycle, mapped

| PE stage | Standard artefact | Our implementation |
|---|---|---|
| Origination | sourced pipeline, thesis | docs/19 surfaces map; the box availability trail (docs/12) |
| Screening | quick-look filters | Gate 0 (availability/ownership) + the VAT threshold check |
| Underwriting | LBO/DCF model, returns analysis | `maison730/` P&L, Monte Carlo (`montecarlo`), deal returns (`valuation`) |
| Due diligence | QoE, legal, commercial, operational DD | accounts converter (`accounts`, QoE on competitors), docs/06 compliance, docs/10 commercial DD, docs/05 operational DD |
| Investment committee | IC memo: thesis, risks, returns, conditions | README verdict block + docs/15 decisions + docs/14 register |
| Value creation | 100-day plan, lever ownership | docs/17 roadmap parallel tracks; B2B/pre-order channels (docs/09 §6) |
| Monitoring | monthly pack, covenants | exit triggers (docs/05), escalation triggers (docs/14 §5), POS calibration (docs/18) |
| Exit | buyer list, multiple management | exit routes below (only case 3+ has a saleable business) |

## 2. Returns underwriting (model output)

Per deal: year 0 equity = CapEx; years 1-5 after-tax EBITDA; exit at 2.5x final EBITDA (ASSUMED, the weakest input, upgrade path: comparable sale evidence). Hurdle: 12% cost of capital. Figures below are the current model as of 2026-12-21 (NI correction), from `expected_value` in `maison730/valuation.py` with the default 2,000 draws and seed 730.

| Scenario | E[IRR] | Median | P5 | P(IRR<0) | P(MOIC<1) |
|---|---:|---:|---:|---:|---:|
| R-signature-120k (plan of record) | **134%** | 151% | −100% | **12%** | 12% |
| R-reprice-115k | 157% | 174% | −100% | 11% | 11% |
| R-cap-88k-ea | 96% | 113% | −100% | 16% | 16% |
| R-midnight-clip (licence floor) | **−51%** | −100% | −100% | **70%** | 70% |

Read the P5 column honestly: it is −100% because the licence-loss branch is a total equity loss. That is what drawdown control exists for: the downside is a wiped £7.2k, not a gradual bleed, unless the exit triggers fire first. Compare: VWRL, 8.2% CAGR with no total-loss branch. The venture wins on EV; only the triggers keep the tail survivable.

## 3. Drawdown prevention and drag control (the checklist)

| Threat | Control in this repo | Evidence |
|---|---|---|
| Unbounded downside (licence) | pre-agreed ladder + floor-case scenario + written consent before deposit | docs/04 §5, docs/07 G1, `R-midnight-clip` |
| Hidden tax drag | VAT strategy priced at launch (signature tier), rolling-turnover monitor | docs/04 §2, `vat.py` |
| Wage drag | two-role payroll (under-21 day crew), Apr-2027 NLW pre-modelled | docs/04 §1, wages.py |
| Cost overrun on fit-out | £7,200 budget vs £250–860 true used-machine cost; contingency | docs/11 §9 |
| Waste drag | TGTG Sunday run, waste log, COGS calibration | docs/05, A-12 |
| Shrinkage | cashless, hatch camera, weekly variance audit | docs/05 |
| Key-person drag | Lead Keyholder on tiered bonus; cover pool | docs/04 §6, R7 |
| Sunk-cost escalation | exit triggers written before opening | docs/05 |
| Assumption creep | evidence register V/D/A with upgrade measurements | docs/13 |

**Pre-emptive rule:** every red-inherent risk in docs/14 must have an instrument that retires it *before* money moves, or the gate stays closed.

## 4. IC memo structure (reuse for every venture)

1. Thesis in one paragraph (who pays you, why they choose you, why now).
2. Market and competition, sourced (docs/02, docs/10).
3. Unit economics with blended COGS and its mix (docs/03).
4. Returns under three policies: plan of record, capped, floor (this doc §2).
5. What kills it: red-inherent risks and their instruments (docs/14).
6. Capital: entry cost, reserve, total loss tolerance (CapEx + reserve <= what you would write off).
7. Conditions precedent: the four gates, each with its ladder (docs/07).
8. Monitoring and exit: the trigger table (docs/05, docs/14).

## 5. Portfolio construction (it is one small business among several)

- **Sizing rule:** a venture's maximum loss (CapEx + reserve) must not exceed what the portfolio can lose without touching operating businesses. £10k total on this box (7.2k + 2.8k) passes only if the reserve is genuinely spare.
- **Correlation rule:** ventures sharing the same landlord, licence authority, or customer street are correlated (this box is all three at once with any West End second site). Cap at one such venture at a time until the first is cash-generative.
- **Concurrency rule:** no new venture while any existing one sits in a red risk state (docs/14 §5).
- **Kill discipline is the portfolio's alpha:** exiting at year 2 below the floor preserves capital for the next attempt; the sector's 32.9% five-year survival means the portfolio strategy beats any single-site heroics.

## 6. Exit routes

1. **Cash cow:** keep and draw (the default; IRR is driven by EBITDA, not exit multiple).
2. **Sale as a going concern:** only after 2-3 years of filed accounts and a trained operator (buyer pays for the system, not you). Exit multiple ASSUMED 2.5x; micro-business transfer agents are the comparable source.
3. **Asset sale:** fit-out recovers ~£3-4k (docs/05 trigger 4).
4. **Sublet/assignment**: Macphail's portfolio means they may re-let for you (ask 2, docs/12).

## 7. Template upgrade (next step for docs/20)

`tools/new_venture.py` will gain `model/valuation.py` + `tests/test_valuation.py` (this module, parameterised) so every future venture starts with deal-returns underwriting on day one, not after the first IC memo. Tracked as the next improvement to the scaffold.
