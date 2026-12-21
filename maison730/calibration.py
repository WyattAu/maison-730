"""Calibration: observed counts -> probabilistic inputs for the model.

The evidence register (docs/13) marks demand assumptions A-2/A-3. This
module is their upgrade path: feed it counted observations (POS hourly
buckets, club-exit counts, morning counts) and it returns a calibrated
revenue distribution for the Monte Carlo, plus the expected value of
perfect information (EVPI) for the proceed/walk decision.

Observation files follow the estate.data envelope:

    {"fmt": "estate.data", "ver": 1, "kind": "maison730.observations",
     "updated_at": "<RFC3339>", "data": {...}}

Counts are modelled Poisson: mean = n observed / n samples,
sd = sqrt(mean) per sample. Weekly revenue = counts x ticket x weeks,
variance summed across dayparts.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, field
from pathlib import Path

KIND = "maison730.observations"


@dataclass(frozen=True)
class DaypartObs:
    """Observed orders for one daypart across samples (nights/days)."""

    name: str
    counts: tuple[int, ...]
    hours_per_sample: float
    avg_ticket: float

    @property
    def n(self) -> int:
        return len(self.counts)

    @property
    def mean_per_sample(self) -> float:
        return sum(self.counts) / self.n if self.n else 0.0

    @property
    def var_per_sample(self) -> float:
        # Poisson: variance = mean (conservative floor: at least the mean)
        return max(self.mean_per_sample, 1e-9)

    @property
    def var_of_mean(self) -> float:
        # variance of the SAMPLE MEAN from n observations: var / n
        return self.var_per_sample / self.n if self.n else 0.0

    @property
    def mean_per_hour(self) -> float:
        return self.mean_per_sample / self.hours_per_sample if self.hours_per_sample else 0.0


@dataclass(frozen=True)
class ObservationSet:
    dayparts: tuple[DaypartObs, ...]
    trading_weeks: int = 50

    @classmethod
    def from_dict(cls, data: dict) -> "ObservationSet":
        parts = []
        for name, spec in data.get("dayparts", {}).items():
            parts.append(
                DaypartObs(
                    name=name,
                    counts=tuple(int(c) for c in spec["counts"]),
                    hours_per_sample=float(spec.get("hours_per_sample", 1.0)),
                    avg_ticket=float(spec["avg_ticket"]),
                )
            )
        return cls(
            dayparts=tuple(sorted(parts, key=lambda d: d.name)), trading_weeks=int(data.get("trading_weeks", 50))
        )

    @classmethod
    def load(cls, path: str | Path) -> "ObservationSet":
        raw = json.loads(Path(path).read_text())
        if raw.get("fmt") != "estate.data" or raw.get("kind") != KIND:
            raise ValueError(f"not a {KIND} estate.data file: {path}")
        return cls.from_dict(raw["data"])

    def save(self, path: str | Path, updated_at: str) -> None:
        payload = {
            "fmt": "estate.data",
            "ver": 1,
            "kind": KIND,
            "updated_at": updated_at,
            "data": {
                "trading_weeks": self.trading_weeks,
                "dayparts": {
                    d.name: {
                        "counts": list(d.counts),
                        "hours_per_sample": d.hours_per_sample,
                        "avg_ticket": d.avg_ticket,
                    }
                    for d in self.dayparts
                },
            },
        }
        Path(path).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


@dataclass(frozen=True)
class Estimate:
    mean: float
    sd: float

    @property
    def cv(self) -> float:
        return self.sd / self.mean if self.mean else float("inf")


def weekly_revenue(obs: ObservationSet) -> Estimate:
    """Annual revenue estimate with Poisson uncertainty.

    Each daypart contributes count_mean x ticket x (weeks/1) x samples
    per week. The caller supplies counts already normalised to a week's
    worth of samples for that daypart (e.g. 2 late nights if counts are
    per night and there are 2 nights).
    """
    mean = 0.0
    var = 0.0
    for d in obs.dayparts:
        m = d.mean_per_sample * d.avg_ticket
        mean += m
        var += d.var_of_mean * d.avg_ticket**2
    mean *= obs.trading_weeks
    var *= obs.trading_weeks**2
    return Estimate(mean=mean, sd=math.sqrt(var))


def revenue_multiplier(obs: ObservationSet, base_revenue: float) -> Estimate:
    """Multiplier distribution for the Monte Carlo (mean, sd)."""
    est = weekly_revenue(obs)
    return Estimate(mean=est.mean / base_revenue, sd=est.sd / base_revenue)


def lognormal_params(est: Estimate) -> tuple[float, float]:
    """(mu, sigma) for a lognormal with the given mean and sd."""
    m, s = est.mean, est.sd
    if m <= 0:
        raise ValueError("multiplier mean must be positive")
    sigma2 = math.log(1 + (s / m) ** 2) if s > 0 else 1e-12
    mu = math.log(m) - sigma2 / 2
    return mu, math.sqrt(sigma2)


def information_requirements(obs: ObservationSet, target_cv: float = 0.15) -> dict[str, int]:
    """Samples still needed per daypart to reach target_cv on the total.

    Poisson: cv_total^2 ~ sum(var)/sum(mean)^2; var scales 1/n with n samples.
    Returns extra samples needed per daypart (0 if already there).
    """
    est = weekly_revenue(obs)
    if est.mean <= 0:
        return {d.name: 0 for d in obs.dayparts}
    out: dict[str, int] = {}
    for d in obs.dayparts:
        contrib_mean = d.mean_per_sample * d.avg_ticket * obs.trading_weeks
        need = 0
        if d.n and contrib_mean > 0:
            # current cv^2 contribution vs target share: solve n such that
            # total cv^2 <= target^2, attributing the gap proportionally
            current_var = est.sd**2
            target_var = (target_cv * est.mean) ** 2
            if current_var > target_var:
                scale = target_var / current_var
                n_need = math.ceil(d.n / max(scale, 1e-9))
                need = max(0, n_need - d.n)
        out[d.name] = need
    return out


# ---- EVPI: what is perfect information worth to the proceed/walk call?


def evpi(ebitdas: list[float]) -> float:
    """Expected value of perfect information for the proceed/walk decision.

    With perfect information you proceed only when the year would be
    positive: E[max(X, 0)]. Without it, you decide on the expectation:
    max(E[X], 0). EVPI = the difference, never negative.
    """
    if not ebitdas:
        return 0.0
    mean = sum(ebitdas) / len(ebitdas)
    exp_with_info = sum(max(x, 0.0) for x in ebitdas) / len(ebitdas)
    return max(0.0, exp_with_info - max(mean, 0.0))
