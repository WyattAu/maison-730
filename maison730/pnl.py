"""Scenario P&L engine.

Order of operations per scenario:
  1. loaded wage from wages.loaded_hour (weekly basis, roster hours)
  2. COGS amount from UNPRICED revenue (COGS is a stock cost; it does
     not scale with REPRICE'd prices)
  3. effective revenue after VAT strategy (REPRICE lifts VATable prices)
  4. overheads = itemised fixed x (1+contingency) + card fees on revenue
  5. net VAT cost (0 when unregistered)
  6. Employment Allowance relief (if claimed) capped at annual NI due
  7. tiered bonus on profit AFTER all of the above, grossed up 15% NI
"""

from dataclasses import dataclass, field
from functools import lru_cache

from .constants import UK, UK2026, assert_nlw_floor
from .roster import ROSTER_FULL, Daypart, staff_hours
from .vat import VatParams, VatStrategy, effective_revenue, net_vat_cost, registration_required
from .wages import loaded_hour, weekly_components


@dataclass(frozen=True, slots=True)
class BonusScheme:
    """Tiered bonus on annual pre-bonus profit (paid quarterly).
    tiers: (profit_ceiling, rate) ascending; final tier ceiling = inf."""

    tiers: tuple[tuple[float, float], ...]
    ni_grossup: float = UK.ni_rate  # employer NI on cash bonus

    def amount(self, profit: float) -> float:
        if profit <= 0:
            return 0.0
        total = 0.0
        floor = 0.0
        for ceiling, rate in self.tiers:
            band = min(profit, ceiling) - floor
            if band > 0:
                total += band * rate
            floor = ceiling
            if profit <= ceiling:
                break
        return total

    def with_ni(self, profit: float) -> float:
        return self.amount(profit) * (1 + self.ni_grossup)


# The "one accountable Lead Keyholder" scheme from the refined plan:
TIERED_LEAD_BONUS = BonusScheme(tiers=((15_000.0, 0.05), (float("inf"), 0.12)))
NO_BONUS = BonusScheme(tiers=((0.0, 0.0),))


@dataclass(frozen=True, slots=True)
class Role:
    """One payroll role: its own NI threshold, pension trigger, and
    under-21 NI exemption. Two roles (day crew + senior crew) cost less
    than one merged role because the £96/wk NI threshold applies per
    employment and under-21s carry a 0% employer NI rate."""

    name: str
    hours: float
    base_hourly: float
    under_21: bool = False


@dataclass(frozen=True, slots=True)
class Scenario:
    name: str
    description: str
    revenue: float  # £, gross-inclusive display revenue
    cogs_pct: float  # fraction of revenue
    base_hourly: float  # £/hr base pay (single-role mode)
    hours: float | None = None  # staff-hours/wk; or derive from roster
    roster: tuple[Daypart, ...] = ROSTER_FULL
    roles: tuple[Role, ...] | None = None  # multi-role payroll overrides base/hours
    fixed_overheads: float = 14_300.0  # itemised in docs/04
    card_fee_pct: float = 0.017
    contingency_pct: float = 0.10  # of fixed overheads
    vat: VatParams = VatParams(strategy=VatStrategy.NONE)
    bonus: BonusScheme = NO_BONUS
    employment_allowance: bool = False  # standalone company claims EA
    wage_index: float = 1.0  # year-N uplift (e.g. Apr-2027 NLW)
    under_21: bool = False
    weeks: int = UK.trading_weeks
    capex: float = UK.capex
    marketing: float = 0.0              # annual marketing spend (docs/38)

    def weekly_hours(self) -> float:
        if self.roles:
            return sum(r.hours for r in self.roles)
        return self.hours if self.hours is not None else staff_hours(self.roster)


def wages_split(s: Scenario, u: UK2026) -> tuple[float, float, float]:
    """(annual wages, annual employer NI, avg loaded £/hr) honouring roles."""
    hours = s.weekly_hours()
    if not s.roles:
        load = loaded_hour(s.base_hourly * s.wage_index, hours, under_21=s.under_21, u=u)
        wages = load.total * hours * s.weeks
        ni_annual = load.ni * hours * s.weeks
        return wages, ni_annual, load.total
    wages = 0.0
    ni_annual = 0.0
    for role in s.roles:
        base = role.base_hourly * s.wage_index
        c = weekly_components(base, role.hours, under_21=role.under_21, u=u)
        wages += sum(c.values()) * s.weeks
        ni_annual += c["ni_week"] * s.weeks
    return wages, ni_annual, wages / (hours * s.weeks)


@dataclass(slots=True)
class PnLResult:
    scenario: str
    revenue: float
    eff_revenue: float
    cogs_amount: float
    gross_profit: float
    overheads: float
    wages: float
    loaded_hourly: float
    weekly_hours: float
    ea_relief: float
    vat_cost: float
    pre_bonus_profit: float
    bonus_total: float
    ebitda: float
    rtc_pct: float
    revenue_density: float  # £ revenue per staff-hour
    vat_registration_triggered: bool
    warnings: list[str] = field(default_factory=list)

    def as_row(self) -> list[str]:
        return [
            self.scenario,
            f"£{self.revenue:,.0f}",
            f"£{self.gross_profit:,.0f}",
            f"−£{self.overheads:,.0f}",
            f"−£{self.wages:,.0f}",
            f"−£{self.vat_cost:,.0f}" if self.vat_cost else "£0",
            f"+£{self.ea_relief:,.0f}" if self.ea_relief else "—",
            f"−£{self.bonus_total:,.0f}" if self.bonus_total else "—",
            f"£{self.ebitda:,.0f}",
            f"{self.rtc_pct:.0f}%",
        ]


@lru_cache(maxsize=512)
def compute(s: Scenario, u: UK2026 = UK) -> PnLResult:
    if s.roles:
        for role in s.roles:
            assert_nlw_floor(role.base_hourly * s.wage_index, u)
    else:
        assert_nlw_floor(s.base_hourly * s.wage_index, u)
    hours = s.weekly_hours()

    wages, ni_annual, avg_loaded = wages_split(s, u)

    cogs_amount = s.revenue * s.cogs_pct
    eff_revenue = effective_revenue(s.revenue, s.vat)
    gross_profit = eff_revenue - cogs_amount

    fixed = s.fixed_overheads * (1 + s.contingency_pct)
    card_fees = eff_revenue * s.card_fee_pct
    overheads = fixed + card_fees + s.marketing

    vat_cost = net_vat_cost(eff_revenue, cogs_amount, fixed, s.vat, u)

    pre_bonus = gross_profit - overheads - wages - vat_cost

    ea_relief = 0.0
    if s.employment_allowance:
        ea_relief = min(u.employment_allowance, ni_annual)
        pre_bonus += ea_relief

    bonus_total = s.bonus.with_ni(pre_bonus)
    ebitda = pre_bonus - bonus_total

    warnings: list[str] = []
    if s.vat.strategy is VatStrategy.NONE and registration_required(s.revenue, u):
        warnings.append(
            f"revenue £{s.revenue:,.0f} exceeds the £{u.vat_registration_threshold:,.0f} "
            "VAT registration threshold — strategy NONE is not lawful"
        )
    if s.revenue / (hours * s.weeks) < 1:
        pass  # degenerate guard, unreachable with real rosters

    return PnLResult(
        scenario=s.name,
        revenue=s.revenue,
        eff_revenue=eff_revenue,
        cogs_amount=cogs_amount,
        gross_profit=gross_profit,
        overheads=overheads,
        wages=wages,
        loaded_hourly=avg_loaded,
        weekly_hours=hours,
        ea_relief=ea_relief,
        vat_cost=vat_cost,
        pre_bonus_profit=pre_bonus,
        bonus_total=bonus_total,
        ebitda=ebitda,
        rtc_pct=ebitda / s.capex * 100 if s.capex else float("inf"),
        revenue_density=s.revenue / (hours * s.weeks),
        vat_registration_triggered=registration_required(s.revenue, u),
        warnings=warnings,
    )
