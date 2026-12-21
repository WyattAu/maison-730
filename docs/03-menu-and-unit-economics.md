# 03: Menu & Unit Economics

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

**Every ingredient does double or triple duty; 11 shared ingredients across 8 core SKUs; nothing perishable crosses the Sunday–Wednesday closure.** Generated from `maison730.menu`, run `python -m maison730 --markdown --section menu` to re-render.

## Core menu (prices VAT-inclusive)

| SKU | Price | COGS | GP% | VAT | Operational secret |
|---|---:|---:|---:|---|---|
| No. 730 *Chocolat Chaud* (55% dark-milk) | £4.80 | £0.82 | 83% | 20% | silky at 65°C in Dispenser #1, 2.5kg trade couverture + whole milk, 15s pour |
| **No. 730 Signature Chaud** (torched mallow + pistachio crème) | **£6.50** | £1.26 | **81%** | 20% | the theatre item: torch finish, pistachio drizzle, Maldon pinch, priced against Knoops (£7.90) and Unorthodox (£8.50–£12), not against Costa |
| 70% Single-Origin Dark (dairy-free/oat) | £5.20 | £0.95 | 82% | 20% | Dispenser #2, zero dairy cross-contact; vegan + purist option |
| Single-Origin V60 (day only) | **£5.00** | £0.68 | **86%** | 20% | 16g pre-weighed corked glass vials on a brass rack; off after dark. **Raised from £4.50**: Godshot charges £5.50–£6.50 for the same category |
| Chilled Canned Water (still/sparkling) | £2.50 | £0.45 | 82% | **0%** | classier than plastic; impulse margin beside salty croques |
| Truffle Alpine Croque | £9.00 | £1.95 | 78% | 20% | pre-built in parchment at prep; press 90s → slice → sleeve |
| Croque Monsieur | £8.50 | £2.05 | 76% | 20% | same loaf/cheese/béchamel; smoked turkey keeps the hatch halal-friendly |
| Warm Dark Choc & Pistachio Brioche Melt | £6.50 | £1.25 | 81% | 20% | same press, dispenser chocolate, pistachio crème, zero extra gear |
| Pistachio Baklava Duo (2 pcs) | £4.80 | £1.40 | 71% | **0%*** | bought wholesale; 7–14 days ambient; survives Mon–Wed closure |
| Single-Origin Tasting Bar (80g) | £6.50 | £2.40 | 63% | 20% | max 3 SKUs, supplier-labelled (see compliance) |
| Botanics Gift Tin (3-bar/dipped bites) | £18.00 | £7.20 | 60% | 20% | zero-labour ticket booster; **retail-shelf only, not daily menu** |

\* Baklava treated as zero-rated (cake-like). **Confirm classification with the accountant** before relying on it, misclassification penalties land on the trader.

## Modifiers (high-margin, torch theatre)

Torched marshmallow fluff +£1.00 (COGS £0.16) · pistachio crème drizzle +£1.20 (£0.28) · cardamom/orange-peel dust +£0.50 (£0.06). The torch turns every £4.80 cup into an Instagram ad.

## Combos

| Combo | Contents | Price |
|---|---|---:|
| The Botanics Pause (day) | hot drink + baklava duo | £8.80 |
| Botanics Pause + gift bar | as above + tasting bar | £10.00 |
| After-Hours Trio (Fri/Sat late) | truffle croque + chaud + matte water | £13.50 |

## Late-night express menu: deliberately 3 lines

**Truffle croque + chocolat chaud + canned water. Nothing else.** Croque (21.7% COGS) and chaud (17.1% COGS) are the fastest, highest-margin items; no baklava at 3am (crumbs + licence litter conditions), no V60 after dark. This 2-minute workflow is what protects the <90s ticket and the queue cap.

## Blended COGS (model output)

| Measure | Value |
|---|---:|
| Theoretical mix blend | **24.7%** |
| + 2.5% waste buffer (no TGTG) | **27.2%** |
| + 1.5% waste (Sunday TGTG live) | **26.2%** |

The original plan's "23.7% + 2.5% = 26.2%" was mix-optimistic, it only holds if gift tin + tasting bars stay ≤ ~10% of revenue combined. That is exactly why the tin and bars are **retail-shelf items, not daily-menu items**: they carry 37–40% COGS and dead cash. Mix is pinned in `maison730.menu.REVENUE_MIX`.

**Pricing rationale (competitor-verified, docs/10–11):** the classic £4.80 chaud holds the everyday price point; the Signature tier at £6.50 captures the specialist-chocolate market (Knoops £7.90, Unorthodox £8.50–£12) that no West End competitor serves, and it launches VAT-priced from day 1, so there is never a visible "VAT rise" (the REPRICE-without-the-announcement). Late-night express keeps the classic chaud for speed; the Signature is a day/evening item.

## Summer pivot (May–Sep), zero new machinery

Keep croques/baklava/tins; Dispenser #1 → chilled silky iced chocolate over clear ice; add **Scottish strawberries + warm couverture cup (£6.50)** using existing chocolate + one seasonal tub. No freezer CapEx, no fight with Loop & Scoop.

## Packaging & finish

Matte parchment V-fold sleeves for croques (no drippy cheese on coats), compostable double-wall deep-green/cream cups + matte black sip lids, flaky Maldon pinch on croque & brioche (<£0.02, reads £15 luxury).

## Throughput economics (at a queue, seconds are the scarce resource)

Gross profit per staff-minute, computed by `menu.gp_per_minute` (prepare times ASSUMED, upgrade = time-and-motion during the pilot; test-locked ranking):

| £/min | GP £ | Seconds | Item |
|---:|---:|---:|---|
| 32.4 | 10.80 | 20 | Botanics Gift Tin |
| 24.6 | 4.10 | 10 | Tasting Bar |
| 24.6 | 2.05 | 5 | Canned Water |
| 20.4 | 3.40 | 10 | Baklava Duo |
| 18.8 | 2.50 | 8 | Morning croissant |
| 11.9 | 3.98 | 20 | Classic Chaud |
| 11.6 | 4.25 | 22 | 70% Dark |
| 9.6 | 2.40 | 15 | Batch Brew |
| 9.4 | 7.05 | 45 | Truffle Croque |
| 9.0 | 5.24 | 35 | Signature Chaud |
| 8.6 | 6.45 | 45 | Croque Monsieur |
| 7.9 | 5.25 | 40 | Brioche Melt |
| 1.4 | 4.32 | 180 | V60 |

Three operating rules follow, and they are now invariants in tests:
1. **Retail and impulse sit at the payment point**, not on a shelf behind: every retail item out-earns every hot food item per staff-minute (min retail > max food). Attach discipline is the throughput engine, and it is also the highest-margin revenue (37-40% COGS items still earn most per minute because they are 10-second serves).
2. **V60 stays a daytime slow item forever**: £1.4/min is a tenth of the average serve; at a queue it destroys throughput despite 86% GP. Never after dark.
3. **At peak, classic Chaud (20s) before Signature (35s)**: the signature is an evening/day ritual, not a rush item. The late-night express menu already enforces this.

## Market-anchored pricing (every price sits in a sourced band)

Prices are set against the comparable band, never a raw figure (`supplier_db.pricing`; bands live in the supplier database with URLs; tests assert every priced SKU is anchored and every band has n>=2).

| SKU | Price | Band | n | Percentile | Reading |
|---|---:|---|---:|---:|---|
| Classic Chaud | £4.80 | £4.85-£8.50 | 5 | **0%** | cheaper than every comparable, including Costa's luxury £4.85: a traffic-builder, deliberately revisited after month 1 (D11 gates the +£0.50 on an A/B; break-even elasticity −1.13) |
| 70% Dark | £5.20 | £4.85-£8.50 | 5 | 40% | mid-market, above the chains only |
| Signature Chaud | £6.50 | £4.85-£8.50 | 5 | 60% | the ritual tier, between Nero and Knoops |
| V60 | £5.00 | £3.20-£6.50 | 3 | 33% | below Godshot's £5.50-6.50: headroom |
| Batch Brew | £3.00 | £3.20-£6.50 | 3 | 0% | value entry for the morning |
| Croissant | £3.80 | £5.20-£7.90 | 3 | 0% | aggressive value vs Cottonrake £5.20 |
| Truffle Croque | £9.00 | £6.50-£16.00 | 4 | 75% | premium but far under the sit-in anchor |
| Croque Monsieur | £8.50 | £6.50-£16.00 | 4 | 75% | same |
| Brioche Melt | £6.50 | £6.50-£16.00 | 4 | 50% | fair mid |
| Baklava Duo | £4.80 | £3.50-£4.00 | 2 | **100%** | above every anchor: is the duo portion really worth it? (revisit with first invoice) |

Rule: a price change is a decision (docs/15) and requires the band refreshed first. The classic chaud's 0% position is the deliberate month-1 pricing experiment: if traffic does not respond, raise toward the band median (+£0.50 = +£0.5-1k/yr at plan volume).

## Elasticity refinement: what the band positions imply (docs/13 A-4)

With bands known, each repricing is scored across the elasticity range by `maison730.elasticity` (break-even elasticity computed by bisection; tests pin the monotonicity).

| Case | e=0 | e=-0.4 | e=-0.8 | e=-1.0 | e=-1.5 | Break-even |
|---|---:|---:|---:|---:|---:|---|
| Classic chaud +£0.50 (to band median) | +£3,061 | +£1,979 | +£897 | +£356 | -£996 | **e = -1.13** |
| Baklava -£0.80 (from 100th pct) | -£2,359 | -£1,851 | -£1,343 | -£1,089 | -£454 | e = -1.86 |

Predictions and decisions:
1. **Raise the classic chaud +£0.50 (to £5.30) unless month-1 A/B shows elasticity beyond -1.13.** Published hot-beverage elasticities cluster around -0.5 to -0.9 (inelastic), so the base case predicts +£1-2k/yr; the 0th-percentile band position says we are leaving that on the table. The A/B measurement is the upgrade for A-4.
2. **Do not cut the baklava price.** Zero-rated and COGS-heavy, a cut needs e beyond -1.86 to pay: it loses at every plausible elasticity. If £4.80 feels high at the 100th percentile, improve perceived value (bigger portion, presentation) instead of the price.
3. The croque (£9, 75th pct) needs no move: it is premium but far under the £16 sit-in anchor.

## Label impacts on EV (researched Dec 2026)

Every claim is scored by `maison730.labels` on catchment reach (A), credibility we can meet in a 4x4ft box, annual cost pressure and legal risk. EV = 0.5*reach*credibility - 0.3*cost - 0.2*legal_risk (weights A-marked).

| Label | Reach | Cred | Cost | Risk | EV | Verdict |
|---|---:|---:|---:|---:|---:|---|
| Halal-friendly ingredients | 26.5% | 0.90 | 0.02 | 0.10 | **+0.093** | STATE on the menu; never "halal certified" without a certifier |
| Local / traceable origins | 15% | 0.95 | 0.01 | 0.02 | **+0.064** | USE: the brand's core story, costs nothing |
| Full 14-allergen matrix | n/a | 1.00 | 0.02 | (reduces) | **+0.054** | MANDATORY (the UK list is 14, not 13) |
| Vegan option (70% dark + oat) | 3% | 0.95 | 0.01 | 0.02 | **+0.007** | CLAIM on that drink |
| Kosher | 0.5% | 0.00 | 0.10 | 0.15 | -0.060 | AVOID: no certification path, tiny reach |
| Nut-free | 5% | 0.00 | 0.00 | 0.35 | -0.070 | NEVER claim: pistachio is on the menu |
| Gluten-free | 5% | 0.10 | 0.10 | 0.25 | -0.077 | AVOID: sourdough box, shared press |
| Nutrition claims (protein/iron/vitamins) | 2% | 0.30 | 0.15 | 0.20 | -0.082 | AVOID: FSA conditions need per-portion analysis for negligible pull |
| Vegetarian croque | 8% | 0.50 | 0.40 | 0.15 | **-0.130** | GATED on a wholesale quote <£20/kg (D13) |

Reading: the claims that PAY are the free, true ones (halal-friendly composition, provenance, the already-vegan drink, the mandated allergen matrix). The claims that COST are the ones we cannot credibly meet in the box (vegetarian cheese at retail price, nut-free, gluten-free) or that need lab analysis for no demand (nutrition). The vegetarian claim remains the single largest label decision and it is a purchasing question (cheese price), not a marketing one.
