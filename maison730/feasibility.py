"""Feasibility maths: break-even, order counts, capture rates.

Break-even is closed-form per VAT strategy (bonus is £0 at break-even
by construction, since tiers only trigger on positive profit).

Validation: tests/break_even via bisection against pnl.compute().
"""

from __future__ import annotations

from dataclasses import replace, dataclass

from .constants import UK, UK2026
from .menu import vatable_revenue_share
from .pnl import NO_BONUS, Scenario, compute
from .vat import VatStrategy
from .wages import loaded_hour


def _be(s: Scenario, u: UK2026) -> float:
    """Closed-form break-even revenue for a NO_BONUS scenario."""
    tau = u.vat_rate / (1 + u.vat_rate)
    v = vatable_revenue_share()
    kappa = s.vat.cogs_vatable_share
    omega = s.vat.overhead_vatable_share
    hours = s.weekly_hours()
    load = loaded_hour(s.base_hourly * s.wage_index, hours, under_21=s.under_21, u=u)
    wages = load.total * hours * s.weeks
    F = s.fixed_overheads * (1 + s.contingency_pct)
    c = s.cogs_pct
    f = s.card_fee_pct

    if s.vat.strategy is VatStrategy.NONE:
        slope = (1 - c) - f
        intercept = F + wages
    elif s.vat.strategy is VatStrategy.ABSORB:
        slope = (1 - c) - f - v * tau + c * kappa * tau
        intercept = F + wages - F * omega * tau
    else:  # REPRICE: m = revenue multiplier on the eff curve; COGS stays a
        # flat % of RAW revenue -> gross profit per raw £ is (m − c), not m(1−c)
        m = (1 - v) + v * s.vat.reprice_factor * (1 - s.vat.demand_haircut)
        slope = (m - c) - f * m - m * v * tau + c * kappa * tau
        intercept = F + wages - F * omega * tau
    if s.employment_allowance:
        ni_annual = load.ni * hours * s.weeks
        intercept -= min(u.employment_allowance, ni_annual)
    return intercept / slope


def break_even(s: Scenario, u: UK2026 = UK) -> float:
    s_nb = replace(s, bonus=NO_BONUS)
    if s_nb.vat.strategy is VatStrategy.NONE and s_nb.revenue > u.vat_registration_threshold:
        raise ValueError("NONE strategy above VAT threshold has no lawful break-even")
    return _be(s_nb, u)


def margin_of_safety(s: Scenario, u: UK2026 = UK) -> float:
    """(base revenue − break-even) / base revenue."""
    return 1 - break_even(s, u) / s.revenue


# ---- order counts ---------------------------------------------------
# Revenue split by daypart observed in the plan's own daypart table
# (day £1,224 / evening £340 / late £1,188 of £2,752).
DAYPART_SPLIT = {"day": 0.44, "evening": 0.12, "late": 0.44}
AVG_TICKET = {"day": 6.80, "evening": 8.50, "late": 9.50}
NIGHTS_PER_WEEK = 2
TRADING_DAYS_PER_WEEK = 4
QUEUE_CAP_PER_HOUR = 50      # 40-60/hr band, mid-point


@dataclass(frozen=True)
class OrderDemand:
    orders_per_week: int
    orders_per_daypart: dict[str, float]
    orders_per_late_night: float
    orders_per_trading_day: float
    orders_per_open_late_hour: float   # across 2 late nights, 3.75h each
    vs_queue_cap: float                # peak-hour orders / queue cap

    def as_row(self) -> list[str]:
        return [
            f"{self.orders_per_week:,}",
            f"{self.orders_per_daypart['day']:.0f}/{self.orders_per_daypart['evening']:.0f}/{self.orders_per_daypart['late']:.0f}",
            f"{self.orders_per_late_night:.0f}",
            f"{self.orders_per_trading_day:.0f}",
            f"{self.orders_per_open_late_hour:.1f}",
            f"{self.vs_queue_cap:.0%}",
        ]


ORDER_HEADER = ["Orders/wk", "day/eve/late", "Per late night", "Per trading day", "Late orders/hr", "vs queue cap"]


def orders_for(annual_revenue: float, u: UK2026 = UK) -> OrderDemand:
    """Order counts implied by ANNUAL revenue at the plan's daypart split."""
    weekly_revenue = annual_revenue / u.trading_weeks
    per_week = 0.0
    dp: dict[str, float] = {}
    for part, share in DAYPART_SPLIT.items():
        n = weekly_revenue * share / AVG_TICKET[part]
        dp[part] = n
        per_week += n
    late_per_night = dp["late"] / NIGHTS_PER_WEEK
    # late window: 2 staff serve in parallel; effective single-queue throughput
    late_per_hour = late_per_night / 3.75
    return OrderDemand(
        orders_per_week=round(per_week),
        orders_per_daypart=dp,
        orders_per_late_night=late_per_night,
        orders_per_trading_day=per_week / TRADING_DAYS_PER_WEEK,
        orders_per_open_late_hour=late_per_hour,
        vs_queue_cap=late_per_hour / QUEUE_CAP_PER_HOUR,
    )


# ---- capture rates --------------------------------------------------
ONE_MOR_EGRESS = 525        # club cap + bar spillover estimate
SUBWAY_DAILY = 5_000        # Hillhead subway boardings/day


def capture_rates(od: OrderDemand) -> dict[str, float]:
    """Share of the addressable crowd the plan must convert."""
    return {
        "late-night conversion of Òran Mór egress": od.orders_per_late_night / ONE_MOR_EGRESS,
        "day capture of Hillhead Subway daily entries": od.orders_per_trading_day / SUBWAY_DAILY,
    }
