"""Scaling: unit economics that work without owner labour, and the levers.

A single owner-staffed box is a job. A chain is a set of units that clear
a profit with paid staff, so every unit here is priced with paid cover and
the levers are ranked by their marginal annual EBITDA per unit.

The late window is the only high-yield daypart (~£70 per staff-hour vs
~£23 evening), so the scalable unit drops or reworks the evening and buys
every late night the licence allows.
"""

from __future__ import annotations

import random
from dataclasses import dataclass, replace

from .elasticity import CHAUD_UP, ebitda_delta
from .pnl import Scenario, compute
from .scenarios import SCENARIOS
# SCENARIOS already contains the evening pair (seed holds all 18).
from .scenarios_evening import EVENING_SCENARIOS  # noqa: F401  (kept for callers)

ALL: dict[str, Scenario] = dict(SCENARIOS)
LATE_SHARE = 0.44  # of weekly revenue, docs/02 daypart table
PLAN_REVENUE = 120_000


@dataclass(frozen=True, slots=True)
class Unit:
    """One kiosk's annual figures under a named operating model."""

    model: str
    ebitda: float
    wages: float
    labour_ratio: float
    currency: str = "GBP"


@dataclass(frozen=True, slots=True)
class Lever:
    """One change and its marginal annual EBITDA on the scalable unit."""

    name: str
    delta: float
    basis: str


@dataclass(frozen=True, slots=True)
class Chain:
    """N units at one unit's economics, with central costs and payback."""

    units: int
    ebitda_per_unit: float
    central_cost: float
    capex_per_unit: float
    currency: str = "GBP"

    @property
    def gross(self) -> float:
        return self.units * self.ebitda_per_unit

    @property
    def net(self) -> float:
        return self.gross - self.central_cost

    @property
    def capital(self) -> float:
        return self.units * self.capex_per_unit

    @property
    def payback_years(self) -> float:
        return self.capital / self.net if self.net > 0 else float("inf")


def _unit(name: str, ebitda: float, wages: float, revenue: float) -> Unit:
    return Unit(model=name, ebitda=ebitda, wages=wages, labour_ratio=wages / revenue)


def units() -> list[Unit]:
    """The three staffing readings of the same site."""
    out = []
    for key, label in (
        ("R-signature-120k", "owner works the evenings"),
        ("R-evening-staffed", "paid evening cover"),
        ("R-no-evening", "evening trade dropped"),
    ):
        r = compute(ALL[key])
        out.append(_unit(label, r.ebitda, r.wages, r.revenue))
    return out


NIGHT_YIELD = 0.6  # A: an added night draws 60% of a Fri/Sat late night.
# The One Mor crowd concentrates on Fri/Sat (12-13 waves/month), so a
# Thursday or Sunday night is assumed weaker: at 40% yield the extra nights
# LOSE money (see levers), which is why site selection, not hours, scales.


def _with_late_nights(extra: int, night_yield: float = NIGHT_YIELD):
    """The scalable base plus `extra` late nights (each 7.5 senior hours)."""
    base = EVENING_SCENARIOS["R-no-evening"]
    assert base.roles is not None  # the scalable unit is role-based
    per_night_rev = PLAN_REVENUE * LATE_SHARE / 2 * night_yield
    roles = tuple(replace(r, hours=r.hours + 7.5 * extra if r.name == "senior-crew" else r.hours) for r in base.roles)
    return compute(replace(base, name=f"scale+{extra}late", revenue=base.revenue + extra * per_night_rev, roles=roles))


def levers() -> list[Lever]:
    """Ranked by marginal annual EBITDA on the scalable unit (paid staff)."""
    base = compute(EVENING_SCENARIOS["R-no-evening"]).ebitda
    out = [
        Lever(
            "two extra late nights",
            _with_late_nights(2).ebitda - base,
            "at 60% night yield; +15,187 at full yield, -2,257 at 40%",
        ),
        Lever(
            "drop the evening trade",
            base - compute(EVENING_SCENARIOS["R-evening-staffed"]).ebitda,
            "vs paid evening cover",
        ),
        Lever(
            "classic chaud +£0.50", ebitda_delta(PLAN_REVENUE, CHAUD_UP, -0.8), "at elasticity -0.8; break-even -1.13"
        ),
        Lever("rent -£1,000/yr", 1_000.0, "linear: every pound of rent is a pound of EBITDA"),
    ]
    return sorted(out, key=lambda l: l.delta, reverse=True)


def chain(units: int, central_cost: float = 36_000.0, capex_per_unit: float = 15_000.0) -> Chain:
    """A multi-unit chain at the scalable unit's economics.

    central_cost covers brand, supply chain, compliance and the founder team;
    capex_per_unit is fit-out £7,200 plus deposit and working capital.
    """
    per = _with_late_nights(2).ebitda  # the optimised unit: late nights, no evening
    return Chain(units=units, ebitda_per_unit=per, central_cost=central_cost, capex_per_unit=capex_per_unit)


def franchise(
    units: int, royalty_pct: float = 0.08, supply_margin_pct: float = 0.06, revenue_per_unit: float = 146_400.0
) -> float:
    """Asset-light annual income: royalty plus supply-chain margin per unit."""
    return units * revenue_per_unit * (royalty_pct + supply_margin_pct)


@dataclass(frozen=True, slots=True)
class Portfolio:
    """A chain-year distribution: units share a common shock."""

    units: int
    draws: int
    mean: float
    p5: float
    p50: float
    p_loss: float  # P(the chain's year is negative)
    worst: float


def portfolio(
    units: int = 25, draws: int = 10_000, seed: int = 730, common_sd: float = 0.30, idio_sd: float = 0.25
) -> Portfolio:
    """Monte Carlo over a chain where every unit shares a common shock.

    Each unit's EBITDA = base x (1 + common + idiosyncratic), with the
    common shock (brand, supplier, macro) identical across units. Zero
    common_sd would be the independence illusion. Both sds are A-marked.
    """
    base = _with_late_nights(2).ebitda
    rng = random.Random(seed)
    totals = []
    for _ in range(draws):
        common = rng.gauss(0.0, common_sd)
        totals.append(sum(base * (1 + common + rng.gauss(0.0, idio_sd)) for _ in range(units)))
    totals.sort()

    def pct(p: float) -> float:
        return totals[min(draws - 1, round(p * (draws - 1)))]

    return Portfolio(
        units=units,
        draws=draws,
        mean=sum(totals) / draws,
        p5=pct(0.05),
        p50=pct(0.5),
        p_loss=sum(1 for x in totals if x < 0) / draws,
        worst=totals[0],
    )
