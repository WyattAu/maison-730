# Maison 730 — 730D Great Western Road

**Business plan, financial model, and ops documentation for a 4ft × 4ft heritage police box kiosk** trading as a quiet-luxury Parisian *croque & chocolat* window opposite Òran Mór, Glasgow.

## Verdict (read this first)

The original plan claimed **~£27.2k/yr hands-off EBITDA (RTC 378%)**. A full CFO + compliance stress-test (docs/08) found the model omitted VAT entirely, mis-scoped the late-hours licence (Glasgow policy caps late trading at 03:00, not 03:15), and under-counted roster hours. **The honest passive range is £9.6k–£19.5k/yr (RTC 134–270%)** depending on VAT strategy and Employment Allowance eligibility — still a real return on £7.2k CapEx, but only worth doing if three gates clear:

1. **Late-hours licence ≥ 03:00** grantable (or accept the 02:45 case) + written landlord consent — otherwise daytime-only loses ~£2.8k/yr; walk away.
2. **Ratepayer-friendly lease** (SBBS £0 rates verified in writing, fixed/CPI-capped rent) + Listed Building Consent feasibility (the box is Cat B listed, LB32515).
3. **Tax opinion** on company connection (Employment Allowance = +£3.7k/yr) + a decided **VAT strategy** (£90k threshold — zero-rated supplies count).

## The model is the source of truth

Every number in `docs/` is generated or locked by the `maison730` Python package. Tests fail if docs figures and model output drift apart.

```bash
pip install -e '.[dev]'        # or: uv pip install -e '.[dev]'
pytest                         # 25 tests: menu, wages, VAT, scenario outputs
python -m maison730 --markdown # re-render the tables pasted into docs/
```

Headline outputs (Dec 2026 parameters, £15/hr base, 50 trading weeks):

| Scenario | Revenue | EBITDA | RTC |
|---|---:|---:|---:|
| A-day-only (Thu–Sun days) | £60,600 | **−£2,787** | −39% |
| B-full-four-day (69h) | £137,600 | **−£1,343** | −19% |
| C-surgical-26pct (45h, VAT absorbed) | £105,250 | **£6,874** | 95% |
| R-absorb-115k (refined plan + VAT) | £115,000 | **£12,126** | 168% |
| R-cap-88k (held under VAT threshold) | £88,000 | **£9,616** | 134% |
| R-cap-88k-ea (…+ Employment Allowance) | £88,000 | **£13,073** | 182% |
| R-reprice-115k (VAT in prices) | £115,000 | **£19,452** | 270% |
| R-cap-88k-stress (−20% revenue) | £70,400 | **−£2,434** | −34% |

## Repo map

| Path | Contents |
|---|---|
| `docs/01-concept-and-brand.md` | concept, positioning, Cat B listed-building strategy, 5-point aesthetic rulebook |
| `docs/02-market-and-dayparts.md` | demographics (~57.2k residents), 5 foot-flow engines, daypart map |
| `docs/03-menu-and-unit-economics.md` | 10 SKUs + VAT classes, blended COGS 26.1–27.1%, combos, summer pivot |
| `docs/04-financial-model.md` | wage loading (NI/pension/holiday), VAT strategies, itemised overheads, full scenario table |
| `docs/05-operations.md` | policy-compliant rosters (45h/39h), Thursday prep SOP, late-night protocol, equipment list |
| `docs/06-compliance.md` | LHC licence, listed building consent, VAT, Natasha's Law PPDS trap, halal/rennet, CCTV |
| `docs/07-diligence-checklist.md` | 3 make-or-break gates + pre-trade checklist + primary sources |
| `docs/08-decision-record.md` | what the audit changed, what survived, refinements ranked by £/yr |
| `maison730/` | model package: `constants`, `menu`, `wages`, `vat`, `roster`, `pnl`, `scenarios`, `cli` |
| `tests/` | pytest suite locking every headline figure |

## Status

- [x] Plan refinement + audit (docs/08)
- [x] Model + tests (CI on every push)
- [ ] Gate 1–3 diligence (docs/07) — **nothing is spent before these clear**
- [ ] Fit-out, licence application, first trade

*Private repo — commercial-in-confidence. Not tax or legal advice; the gates in docs/07 exist precisely to get the opinions that are.*
