"""VAT strategy module — the constraint the original plan missed.

Facts encoded here (verified Dec 2026):
  * Hot takeaway food, hot drinks and chocolate confectionery are
    standard-rated (20%).
  * Bottled still/sparkling water and ambient bakery (baklava, assumed
    cake-like) are zero-rated.
  * The compulsory registration threshold counts TAXABLE turnover,
    including zero-rated supplies. Crossing £90,000 in a rolling year
    makes registration compulsory (frozen through 2027/28).
  * Gross-inclusive pricing: output VAT on a £4.80 cup = £0.80 = 1/6 of
    the VATable gross.

Strategies:
  NONE     stay unregistered; revenue must stay under £90k (all-in).
  ABSORB   register; keep shelf prices; margin absorbs output VAT net
           of input-VAT recovery on COGS and fixed overheads.
  REPRICE (preferred name POST_LAUNCH_SURCHARGE)
           register; raise VATable prices by 20% (divide by 5/6) to hold the
           old net receipts, with a demand haircut on those items.

At the plan's £115k revenue, ABSORB drags EBITDA by ~£11-14k/yr — the
single largest correction to the original plan.
"""

from dataclasses import dataclass
from enum import Enum
from typing import assert_never

from .constants import UK, UK2026
from .menu import vatable_revenue_share


class VatStrategy(str, Enum):
    NONE = "none"
    ABSORB = "absorb"
    REPRICE = "reprice"


# Preferred name for the strategy in prose and new code. A module constant,
# not an enum alias: an alias member defeats mypy's exhaustiveness narrowing.
POST_LAUNCH_SURCHARGE = VatStrategy.REPRICE


@dataclass(frozen=True, slots=True)
class VatParams:
    strategy: VatStrategy
    reprice_factor: float = 1.20  # REPRICE: multiplier on VATable prices (÷5/6)
    demand_haircut: float = 0.08  # REPRICE: assumed volume loss on VATable items
    cogs_vatable_share: float = 0.65  # share of COGS carrying reclaimable input VAT
    overhead_vatable_share: float = 0.40  # share of FIXED overheads with reclaimable input VAT
    # (rent is VAT-exempt; card fees are exempt; utilities/goods partially reclaimable)


def registration_required(revenue: float, u: UK2026 = UK) -> bool:
    """Compulsory registration once rolling-12m taxable turnover passes
    £90,000. All supplies count — zero-rated included."""
    return revenue > u.vat_registration_threshold


def pricing_multiplier(params: VatParams) -> float:
    """Revenue multiplier from the strategy - exhaustive by construction.

    A new VatStrategy member fails type checking here (assert_never)
    instead of silently taking a default branch (docs/32 #336).
    """
    v = vatable_revenue_share()
    match params.strategy:
        case VatStrategy.NONE | VatStrategy.ABSORB:
            return 1.0
        case VatStrategy.REPRICE:
            return (1 - v) + v * params.reprice_factor * (1.0 - params.demand_haircut)
        case unhandled:
            assert_never(unhandled)


def effective_revenue(revenue: float, params: VatParams) -> float:
    """Gross revenue after the strategy's pricing effect."""
    return revenue * pricing_multiplier(params)


def net_vat_cost(
    eff_revenue: float,
    cogs_amount: float,
    fixed_overheads: float,
    params: VatParams,
    u: UK2026 = UK,
) -> float:
    """Annual net HMRC payment (output minus recovered input). 0 if unregistered."""
    if params.strategy is VatStrategy.NONE:
        return 0.0
    rate = u.vat_rate / (1 + u.vat_rate)  # 1/6, gross-inclusive
    out = eff_revenue * vatable_revenue_share() * rate
    inp = (cogs_amount * params.cogs_vatable_share + fixed_overheads * params.overhead_vatable_share) * rate
    return out - inp
