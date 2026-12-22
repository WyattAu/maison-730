"""Monte Carlo uncertainty analysis.

Why: single-point EBITDA figures (£9.6k/£12.1k/£19.5k) hide the
distribution. This module samples plausible operating variance around a
base scenario and reports the outcome distribution.

Model (documented in docs/09):
  * Latent demand shock u ~ Triangular(-1.0, 0, +0.8)  (downside-skewed:
    wet Tuesdays happen more often than miracle summers)
      - revenue scales by (1 + 0.28*u)
      - u < 0 -> waste: COGS% += 0.012*|u|   (slow stock; TGTG halves it)
      - u > 0 -> bulk-buy relief: COGS% -= 0.004*u
  * Overheads ~ Triangular(0.92, 1.00, 1.25) x fixed  (utility spikes,
    repairs, licence extras)
  * Staff-cover shock: p=0.25 -> wages +8% that year (sick-shift relief
    at premium hours)
  * Licence-loss branch: p=0.08 -> late nights vanish for the year:
    revenue x0.42, roster daytime-only (the structural downside gate)

Fully seeded -> reproducible -> testable. Same seed, same numbers.
"""

from __future__ import annotations

import math
import random
from functools import lru_cache
from dataclasses import dataclass, replace

from .calibration import Estimate, lognormal_params
from .pnl import Scenario, compute


@dataclass(frozen=True, slots=True)
class MCResult:
    scenario: str
    draws: int
    seed: int
    mean: float
    p5: float
    p25: float
    p50: float
    p75: float
    p95: float
    p_loss: float  # P(EBITDA < 0)
    p_over_15k: float  # P(EBITDA > £15k)
    worst: float
    best: float
    evpi: float = 0.0  # value of perfect information, proceed/walk call

    def as_row(self) -> list[str]:
        def gbp(x: float) -> str:
            return f"£{x:,.0f}"

        return [
            self.scenario,
            gbp(self.mean),
            gbp(self.p5),
            gbp(self.p50),
            gbp(self.p95),
            f"{self.p_loss:.0%}",
            f"{self.p_over_15k:.0%}",
            gbp(self.worst),
            gbp(self.best),
        ]


MC_HEADER = ["Scenario", "Mean", "P5", "P50", "P95", "P(loss)", "P(>£15k)", "Worst", "Best"]


def _sample(base: Scenario, rng: random.Random, rev_mult: Estimate | None = None,
            mu_sigma: tuple[float, float] | None = None,
            roles55: tuple | None = None) -> Scenario:
    if rev_mult is not None:
        # Calibrated: Poisson-derived lognormal multiplier (docs/18).
        mu, sigma = mu_sigma if mu_sigma is not None else lognormal_params(rev_mult)
        mult = math.exp(rng.gauss(mu, sigma)) if sigma > 0 else rev_mult.mean
        rev = base.revenue * mult
        cogs = base.cogs_pct
        if mult < 1:
            cogs += 0.012 * min(1.0, (1 - mult) * 3)  # waste on slow weeks
    else:
        u = rng.triangular(-1.0, 0.8, 0.0)  # low, high, mode
        rev = base.revenue * (1 + 0.28 * u)
        cogs = base.cogs_pct
        if u < 0:
            cogs += 0.012 * (-u)
        else:
            cogs -= 0.004 * u
    oh = base.fixed_overheads * rng.triangular(0.92, 1.25, 1.0)
    wage_ix = base.wage_index
    if rng.random() < 0.25:
        wage_ix *= 1.08  # emergency-cover year
    if rng.random() < 0.08:  # licence loss branch
        if base.roles:
            roles = roles55 if roles55 is not None else tuple(replace(r, hours=r.hours * 0.55) for r in base.roles)
            return replace(
                base,
                revenue=rev * 0.42,
                cogs_pct=cogs,
                fixed_overheads=oh,
                wage_index=wage_ix,
                roles=roles,
            )
        return replace(
            base,
            revenue=rev * 0.42,
            cogs_pct=cogs,
            fixed_overheads=oh,
            wage_index=wage_ix,
            hours=(base.weekly_hours() * 0.55),
            roster=(),
        )
    return replace(base, revenue=rev, cogs_pct=cogs, fixed_overheads=oh, wage_index=wage_ix)


def draw_ebitdas(
    base: Scenario,
    *,
    draws: int = 10_000,
    seed: int = 730,
    rev_mult: Estimate | None = None,
) -> list[float]:
    """Raw sorted EBITDA draws, for downstream valuation (IRR/MOIC/EV)."""
    rng = random.Random(seed)
    # Hoisted out of the draw loop (#187): measured 0.37us saved per draw
    # in calibrated mode, plus the licence-loss roles tuple.
    mu_sigma = lognormal_params(rev_mult) if rev_mult is not None else None
    roles55 = tuple(replace(r, hours=r.hours * 0.55) for r in base.roles) if base.roles else None
    out = sorted(compute(_sample(base, rng, rev_mult, mu_sigma, roles55)).ebitda for _ in range(draws))
    return out


@lru_cache(maxsize=64)
def simulate(
    base: Scenario,
    *,
    draws: int = 10_000,
    seed: int = 730,
    rev_mult: Estimate | None = None,
) -> MCResult:
    """Monte Carlo over a scenario. Pass rev_mult (from
    calibration.revenue_multiplier) to replace the assumed triangular
    demand shock with an observed-counts lognormal."""
    ebitdas = draw_ebitdas(base, draws=draws, seed=seed, rev_mult=rev_mult)

    def pct(p: float) -> float:
        idx = min(draws - 1, max(0, round(p * (draws - 1))))
        return ebitdas[idx]

    n_loss = sum(1 for e in ebitdas if e < 0)
    n_15 = sum(1 for e in ebitdas if e > 15_000)
    mean = sum(ebitdas) / draws
    from .calibration import evpi as _evpi

    return MCResult(
        scenario=base.name,
        draws=draws,
        seed=seed,
        mean=mean,
        p5=pct(0.05),
        p25=pct(0.25),
        p50=pct(0.50),
        p75=pct(0.75),
        p95=pct(0.95),
        p_loss=n_loss / draws,
        p_over_15k=n_15 / draws,
        worst=ebitdas[0],
        best=ebitdas[-1],
        evpi=_evpi(ebitdas),
    )


def tornado(base: Scenario, *, draws: int = 4_000, seed: int = 730) -> list[tuple[str, float]]:
    """One-at-a-time sensitivity: shift each lever once, report the EBITDA
    swing vs the base simulation mean. Sorted by impact, largest first."""
    base_mean = simulate(base, draws=draws, seed=seed).mean
    out: list[tuple[str, float]] = []
    levers = {
        "revenue +15%": lambda s: replace(s, revenue=s.revenue * 1.15),
        "COGS +2pts": lambda s: replace(s, cogs_pct=s.cogs_pct + 0.02),
        "overheads +10%": lambda s: replace(s, fixed_overheads=s.fixed_overheads * 1.10),
        "wages +8%": lambda s: replace(s, wage_index=s.wage_index * 1.08),
        "hours -10% (rota gaps)": lambda s: replace(
            s, hours=(s.hours if s.hours is not None else s.weekly_hours()) * 0.90
        ),
    }
    for name, shift in levers.items():
        shifted = simulate(shift(base), draws=draws, seed=seed)
        out.append((name, shifted.mean - base_mean))
    out.sort(key=lambda t: abs(t[1]), reverse=True)
    return out
