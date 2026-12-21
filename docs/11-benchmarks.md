# 11: Industry Benchmarks & External Evidence (Dec 2026)

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

**The plan's cost lines are mostly conservative against the sector, rent and CapEx are well below comparable; pricing headroom is real. But two assumptions look optimistic: labour is ~39% of revenue in the capped scenario (sector band 30–35%), and the late-hours licence is assumed grantable to 03:00 when a near-identical GWR premises was refused past-midnight as recently as Aug 2025. The single most underweighted force is the wage escalator compounding against a fixed revenue forecast.**

## 1. Sector economics (UK café/coffee 2024–26)

| Metric | Sector benchmark | Maison 730 (capped £88k) | Verdict |
|---|---|---:|---|
| Gross margin | 65–75% | 73.5% | in band |
| Labour incl. NI/pension | 30–35% of sales (target <30%) | **~39%** | **above band, trim hours or grow revenue** |
| Rent + rates | 10–15% of sales | 6.5–8.5% (£7.5k, SBBS £0) | conservative |
| Net margin | 3–8% (5–12% after owner wage) | EBITDA 10.9% (capped+EA) | upper band |

Sources: sector P&L benchmarks (wearegro, PL Coffee Shop Consulting 2026); Allegra World Coffee Portal 2025 (£6.1bn branded market, +5.2%, avg spend £6.23).

**Labour-ratio nuance:** this is the quiet argument *for* the £115k repriced scenario, at £115k, labour falls to ~30% (in band) without touching the roster. Holding revenue at £88k optimises VAT but de-optimises labour. The two constraints pull in opposite directions; the honest resolution is the roster discipline in docs/04 §7 (staff to the wave).

## 2. Survival base rates (ONS, SIC 56 food & beverage service)

| Cohort | 1-yr | 3-yr | 5-yr |
|---|---:|---:|---:|
| SIC 56 (2020 births, to 2025) | 95.0% | **54.9%** | **32.9%** |
| All sectors (2020→2025) | 93.4% | 53.0% | 37.6% |

Caveat: VAT/PAYE-registered businesses only, a sub-£90k micro-kiosk is *below* the observation floor, and micro-unit churn is worse than the published curve. **Roughly a coin flip on 3 years; a third survive 5.** This is the prior against which the Monte Carlo's 9–36% annual loss probabilities should be read: the plan is only worth executing because the corrected P&L is materially better than the base rate, not because the base rate is friendly.

## 3. Pricing comparables (2025–26, sourced)

| Item | Comparable venues | Range |
|---|---|---|
| Luxury dark hot chocolate | Knoops Edinburgh £4.60–£7.90; Choco Cartel £4.95; Unorthodox brew-bar choc **£8.50–£12** | £4.25–£12 |
| Premium grilled sandwich | Cafe Strange Brew £8.25–£9.00; Midpoint croque £6.50–£7.00 | £6.50–£9.00 |
| Single-origin filter | Godshot £5.50–£6.50 | vs plan V60 £5.00, **underpriced** |
| Baklava portion | £3.50–£4.00 | plan duo £4.80 in band |

Reframe vs docs/10: against *specialists* (Knoops, Unorthodox), £4.80 chaud is not the ceiling, it is the entry ticket. The £6+ "signature chaud with ritual" has direct precedent £8.50–£12 in Scotland. **There is more pricing headroom than the West End neighbourhood suggests**: provided the theatre justifies it.

## 4. Cost pass-through (the 2025/26 NI+NLW shock as a natural experiment)

- OBR: **~60% passed to prices/wages, ~40% absorbed in profits** near-term; NIESR: ~86% to consumers over ~5 years.
- UKHospitality surveys: 76–79% of operators raised prices; a third operating at a loss; £3.4bn sector cost shock Apr 2025.
- **Implication:** a single-site kiosk cannot out-absorb what chains absorbed, price with the sector (supports the REPRICE VAT strategy), and expect the Apr-2027 NLW £13.21 rise to pass ~half into local menu prices, softening the demand haircut fear.

## 5. Delivery economics (confirms app-free stance)

Uber Eats 30%+VAT marketplace (13% self-delivery); Just Eat 14–30%+VAT; Deliveroo ~35%+VAT operator reports. A 30% commission needs a **+43% menu markup** to hold margin. App-free launch (docs/05) is the sector-consistent choice for premium independents.

## 6. Too Good To Go (corrected fee model)

Annual ~£46.80 inc VAT after 3 free months, then **£1.09/bag (<£4.40) or 25%/bag (≥£4.40)**. Sunday mystery bag at £4.50 sits in the 25% band, ~£1.31/bag to the platform. At 10–15 bags/week the cost ≈ £300–700/yr: inside the overheads line (docs/04), still strongly positive vs waste at 27% COGS.

## 7. Wage & NI trajectory (verified)

NLW £12.71 (Apr 2026, SI 2026/357) → **£13.21 (Apr 2027, confirmed)**; employer NI 15% above £5,000 ST **frozen to 2030/31**; SSP day-one right from Apr 2026; EA £10,500. Plan already models year-2 at +3.9% (docs/04 §1). Note SSP day-one slightly raises the cover-shock weight in the Monte Carlo (docs/09), immaterial at this scale.

## 8. Late-hours licensing risk: a direct local precedent

- GCC policy: beyond **3am** not generally granted outwith the city centre; beyond midnight above tenements.
- **536 GWR: café late extension to midnight/1am REFUSED Aug 2025 (25/01092); granted at 11:30pm/midnight on resubmission Nov 2025 (25/01914).** Cottonrake 717 GWR granted to 11pm (Nov 2025). Late bids refused on resident objection as recently as Sep 2026.
- **Consequence:** model the licence as an *outcome distribution*, not an assumption. The model now carries `R-midnight-clip`, late window clipped to 23:15–00:30, revenue £62.2k, 29 staff-hrs:

| Scenario | Revenue | EBITDA | RTC |
|---|---:|---:|---:|
| R-midnight-clip (licensing downside) | £62,200 | ~£1.4k | ~19% |

**A midnight-only licence collapses the passive case to ~zero.** The pre-application meeting (docs/07 Gate 1) is therefore not a formality, it is the single highest-information-hour in the entire project. Ask the standards officer directly: "03:00 for a zero-fryer, no-alcohol, 4×4ft kiosk 60m from Òran Mór's 3am exit, yes or no?"

## 9. Rent & CapEx sanity checks

- Micro-rents: police box GWR £5,220 ask (2017); Edinburgh box £10,800 (2023); GWR/Hyndland small units £31–£39.6/sqft (2024–26). Plan £7,500 sits **between proven box asks** and is 6.5–8.5% of revenue vs the 10–15% norm. Conservative, but note the box's landlord history (4+ tenants since 2004) when negotiating: high churn cuts both ways.
- Equipment: used twin contact press £130–£500; hot-chocolate dispenser £120–£360 (eBay/catering dealers, 2024–26). The £7,200 CapEx is **9–29× the cost of the two signature machines**: realistic fit-out is £4,500–£5,500, which lifts every RTC figure ~30–45% (e.g. R-cap-88k-ea: 182% → ~260% at £5,000 CapEx). Keep the £7,200 as the prudent budget; treat the delta as contingency, not spend.

## 10. Benchmark verdict on the plan

| Plan input | vs sector | Action |
|---|---|---|
| Labour 39% (capped) | **optimistic** | staff-to-the-wave; or accept £115k scenario |
| Net margin ~11% | upper band | MC distribution is the honest view (docs/09) |
| Rent £7.5k | conservative | hold; negotiate churn-leverage |
| CapEx £7.2k | conservative | keep as budget ceiling |
| £4.80 chaud | conservative vs specialists | headroom for a signature tier |
| £9 croque | fair vs comparables | hold; monitor Toastie Kitchin |
| 3:00am licence | **optimistic** | pre-app meeting = gate 1; midnight-clip scenario = the floor case |
| Survival odds | base rate ~coin flip | corrected model must stay ≥ £9.6k/yr to justify vs the 32.9% 5-yr survival reality |
