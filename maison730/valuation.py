"""Investment-grade valuation: cash flows, IRR, MOIC, expected value.

Applies the PE/M&A underwriting maths (docs/21) to a venture scenario:

  year 0:  -CapEx (equity in)
  year n:  after-tax EBITDA (the lead bonus is already inside EBITDA)
  year N:  + exit value = exit multiple x final EBITDA

The exit multiple for a sub-£100k-EBITDA Scottish micro-business is the
least certain input by an order of magnitude; it is marked ASSUMED in the
evidence register with its upgrade path (comparable sale evidence from
business-transfer agents).

All aggregates over the Monte Carlo distribution are reported as
expected values with explicit tail probabilities, never as a single IRR.
"""

from __future__ import annotations

from dataclasses import dataclass

from .montecarlo import draw_ebitdas
from .pnl import Scenario


@dataclass(slots=True, frozen=True)
class CashFlowModel:
    hold_years: int = 5
    exit_multiple: float = 2.5  # A: EV/EBITDA for a micro-food business
    discount_rate: float = 0.12  # A: cost of capital (equity, micro-venture)
    tax_rate: float = 0.19  # UK corporation tax, small profits rate
    ebitda_growth: float = 0.02  # A: sector-wage offset growth


@dataclass(slots=True, frozen=True)
class Valuation:
    irr: float
    moic: float
    npv: float
    exit_value: float


def cash_flows(ebitda_year1: float, capex: float, cf: CashFlowModel) -> list[float]:
    """Year-0 outflow, then after-tax EBITDA for N years, exit in year N."""
    flows = [-capex]
    e = ebitda_year1
    for _ in range(cf.hold_years):
        flows.append(e * (1 - cf.tax_rate))
        e *= 1 + cf.ebitda_growth
    flows[-1] += cf.exit_multiple * e
    return flows


def npv(flows: list[float], rate: float) -> float:
    return sum(f / (1 + rate) ** t for t, f in enumerate(flows))


def irr(flows: list[float], lo: float = -0.99, hi: float = 10.0) -> float:
    """Bisection IRR. Requires one sign change (a conventional deal)."""
    if npv(flows, lo) * npv(flows, hi) > 0:
        raise ValueError("no IRR in range: cash flows lack a sign change")
    for _ in range(200):
        mid = (lo + hi) / 2
        if npv(flows, mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def moic(flows: list[float]) -> float:
    invested = -sum(f for f in flows if f < 0)
    returned = sum(f for f in flows if f > 0)
    return returned / invested if invested else float("inf")


def value(ebitda_year1: float, capex: float, cf: CashFlowModel = CashFlowModel()) -> Valuation:
    flows = cash_flows(ebitda_year1, capex, cf)
    try:
        r = irr(flows)
    except ValueError:
        # A permanently loss-making year has no root: the equity is a
        # total loss, IRR -100%. Keep irr() itself strict for direct callers.
        r = -1.0
    return Valuation(
        irr=r, moic=moic(flows), npv=npv(flows, cf.discount_rate), exit_value=cf.exit_multiple * ebitda_year1
    )


@dataclass(slots=True, frozen=True)
class ExpectedValue:
    e_irr: float
    median_irr: float
    p_irr_negative: float
    p_moic_below_1: float
    p_irr_below_hurdle: float
    hurdle: float
    p5_irr: float
    p95_irr: float

    def as_row(self) -> list[str]:
        return [
            f"{self.e_irr:.0%}",
            f"{self.median_irr:.0%}",
            f"{self.p5_irr:.0%}",
            f"{self.p95_irr:.0%}",
            f"{self.p_irr_negative:.0%}",
            f"{self.p_moic_below_1:.0%}",
            f"{self.p_irr_below_hurdle:.0%}",
        ]


EV_HEADER = ["E[IRR]", "Median", "P5", "P95", "P(IRR<0)", "P(MOIC<1)", f"P(IRR<hurdle)"]


def expected_value(
    base: Scenario,
    *,
    draws: int = 2_000,
    seed: int = 730,
    cf: CashFlowModel = CashFlowModel(),
) -> ExpectedValue:
    """Distribution of deal outcomes over the Monte Carlo EBITDA draws."""
    eb = draw_ebitdas(base, draws=draws, seed=seed)
    vals = [value(e, base.capex, cf) for e in eb]
    irrs = sorted(v.irr for v in vals)
    n = len(irrs)

    def pct(p: float) -> float:
        return irrs[min(n - 1, max(0, round(p * (n - 1))))]

    return ExpectedValue(
        e_irr=sum(irrs) / n,
        median_irr=irrs[n // 2],
        p_irr_negative=sum(1 for i in irrs if i < 0) / n,
        p_moic_below_1=sum(1 for v in vals if v.moic < 1) / n,
        p_irr_below_hurdle=sum(1 for i in irrs if i < cf.discount_rate) / n,
        hurdle=cf.discount_rate,
        p5_irr=pct(0.05),
        p95_irr=pct(0.95),
    )
