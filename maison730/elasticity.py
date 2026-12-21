"""Price-elasticity scenarios: what a repricing does to EBITDA.

The market bands (docs/03) say WHERE our prices sit; elasticity says
what MOVING one costs. Demand elasticity is unmeasured (A-4: upgrade =
month-1 A/B), so every repricing is reported across the plausible range
with its break-even elasticity - the value the count must beat.

Constant-elasticity model per SKU group:
    volume multiplier  = 1 + e * d          (d = price change, e = elasticity)
    revenue multiplier = (1 + d) * volume multiplier
EBITDA delta = revenue delta - COGS delta (scales with volume)
               - VAT delta (gross-inclusive output VAT) - card fees.
"""

from __future__ import annotations

from dataclasses import dataclass

DEFAULT_ELASTICITIES: tuple[float, ...] = (0.0, -0.4, -0.8, -1.0, -1.5)


@dataclass(frozen=True)
class RepriceCase:
    name: str
    sku_share: float          # share of revenue from the repriced group
    price_change: float       # fraction, e.g. +0.104
    cogs_pct: float           # COGS as fraction of that group's revenue
    vatable: bool = True       # standard-rated output?
    card_fee: float = 0.017


def ebitda_delta(
    base_revenue: float,
    case: RepriceCase,
    elasticity: float,
) -> float:
    """Annual EBITDA change for one repricing at one elasticity."""
    d = case.price_change
    vol = 1 + elasticity * d
    if vol <= 0:
        return -base_revenue * case.sku_share  # demand collapses; floor
    group_rev = base_revenue * case.sku_share
    delta_rev = group_rev * ((1 + d) * vol - 1)
    delta_cogs = group_rev * case.cogs_pct * (vol - 1)
    delta_vat = delta_rev / 6 if case.vatable else 0.0
    delta_fee = delta_rev * case.card_fee
    return delta_rev - delta_cogs - delta_vat - delta_fee


def breakeven_elasticity(base_revenue: float, case: RepriceCase) -> float:
    """The elasticity at which the repricing nets zero. Bisection on
    e in (-3, 0). A price CUT breaks even at a very negative e (needs a
    big volume response); a price RISE at a mildly negative one."""
    lo, hi = -3.0, 0.0
    f_lo = ebitda_delta(base_revenue, case, lo)
    f_hi = ebitda_delta(base_revenue, case, hi)
    if f_lo * f_hi > 0:
        return float("nan")  # always-positive or always-negative in range
    for _ in range(100):
        mid = (lo + hi) / 2
        if ebitda_delta(base_revenue, case, mid) * f_lo > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def sensitivity_row(base_revenue: float, case: RepriceCase,
                    elasticities: tuple[float, ...] = DEFAULT_ELASTICITIES) -> list[str]:
    cells = [f"{case.name}"]
    for e in elasticities:
        cells.append(f"£{ebitda_delta(base_revenue, case, e):+,.0f}")
    be = breakeven_elasticity(base_revenue, case)
    cells.append("never" if be != be else f"e = {be:.2f}")
    return cells


# The two live repricing questions from the market bands (docs/03):
CHAUD_UP = RepriceCase("Classic chaud +£0.50 (to band median)", sku_share=0.30,
                      price_change=0.50 / 4.80, cogs_pct=0.18)
BAKLAVA_DOWN = RepriceCase("Baklava -£0.80 (from 100th pct)", sku_share=0.12,
                          price_change=-0.80 / 4.80, cogs_pct=0.29, vatable=False)

CASES: tuple[RepriceCase, ...] = (CHAUD_UP, BAKLAVA_DOWN)
