"""Licence-outcome probability distribution and its expected value.

The late-hours licence is the project's dominant binary (docs/09-10).
Its outcome is not yes/no but a distribution over grant levels, each with
a different EBITDA. The distribution below is an explicit planning
estimate (A-marked, docs/13 A-7): the upgrade is the pre-application
meeting, which replaces the prior with the officer's actual position.

Evidence shaping the estimate (all cited in docs/11 §8):
  * GCC policy caps non-city-centre late hours at 03:00, tenements at
    midnight.
  * 536 GWR: extension to midnight/1am REFUSED Aug 2025, granted at
    11:30pm/midnight on resubmission Nov 2025.
  * Cottonrake 717 GWR: granted to 11pm Nov 2025.
  * Royal Shawarma: refused Sep 2026 on resident objection.
  * Our profile is the easiest possible: no alcohol, no fryer, no
    music, 4x4ft, heritage box, managed queue, licence in own name.

Mapping grant -> EBITDA reuses the model: the late window is 23:15 to
the granted hour on Fri/Sat (2 staff). Revenue scales with the late
share of trade (44% of weekly revenue at 3am); staff-hours scale with the
late window.
"""

from __future__ import annotations

from dataclasses import dataclass

from .constants import UK
from .pnl import TIERED_LEAD_BONUS, Role, Scenario, compute
from .scenarios import SCENARIOS
from .scenarios import BASE_HOURLY, VAT_ABSORB
from .wages import loaded_hour

# A-marked prior (upgrade: pre-app meeting). Keys = granted close hour.
# refuse, 00:00, 01:00, 02:00, 03:00
OUTCOME_PROBABILITIES: dict[str, float] = {
    "refuse": 0.10,
    "00:00": 0.12,
    "01:00": 0.10,
    "02:00": 0.23,
    "03:00": 0.45,
}

LATE_REVENUE_SHARE = 0.44  # of plan-of-record weekly revenue (docs/02 daypart split)
PLAN_REVENUE = 120_000.0
PLAN_LATE_HOURS = 3.75  # 23:15 -> 03:00


def scenario_for(late_hours: float) -> Scenario:
    """Plan-of-record scenario with the late window (23:15 onward) cut to
    `late_hours` per night. late_hours=3.75 reproduces the plan of record."""
    late_hours = max(0.0, min(late_hours, PLAN_LATE_HOURS))
    weeks = UK.trading_weeks
    weekly_late_rev = PLAN_REVENUE / weeks * LATE_REVENUE_SHARE
    rev = PLAN_REVENUE - weekly_late_rev * (1 - late_hours / PLAN_LATE_HOURS) * weeks
    staff_hours = 45.0 - (PLAN_LATE_HOURS - late_hours) * 2 * 2  # 2 staff x 2 nights
    roles = (
        Role("day-crew", min(25.0, staff_hours), BASE_HOURLY, under_21=True),
        Role("senior-crew", max(5.0, staff_hours - 25.0), BASE_HOURLY + 0.50),
    )
    return Scenario(
        name=f"licence-late-{late_hours:04.2f}",
        description=f"plan of record with {late_hours:.2f} late hours per night",
        revenue=rev,
        cogs_pct=0.26,
        base_hourly=BASE_HOURLY,
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
        roles=roles,
    )


OUTCOME_HOURS: dict[str, float | None] = {
    "refuse": None,
    "00:00": 0.75,
    "01:00": 1.75,
    "02:00": 2.75,
    "03:00": 3.75,
}


@dataclass(slots=True, frozen=True)
class LicenceEV:
    probabilities: dict[str, float]
    ebitda_by_outcome: dict[str, float]
    expected_ebitda: float
    var_ebitda: float
    p_positive: float

    def as_row(self) -> list[str]:
        return [f"{k} p={v:.0%} £{self.ebitda_by_outcome[k]:,.0f}" for k, v in self.probabilities.items()]


def outcome_ebitda() -> dict[str, float]:
    out: dict[str, float] = {}
    for key, hours in OUTCOME_HOURS.items():
        if hours is None:
            # A refusal can still trade the day/clip case: use the locked scenario,
            # never a literal (a hard-coded floor went stale with the NI fix).
            out[key] = compute(SCENARIOS["R-midnight-clip"]).ebitda
        else:
            out[key] = compute(scenario_for(hours)).ebitda
    return out


def licence_ev(probs: dict[str, float] | None = None) -> LicenceEV:
    p = probs or OUTCOME_PROBABILITIES
    if abs(sum(p.values()) - 1.0) > 1e-9:
        raise ValueError("licence outcome probabilities must sum to 1")
    e = outcome_ebitda()
    mean = sum(p[k] * e[k] for k in p)
    var = sum(p[k] * (e[k] - mean) ** 2 for k in p)
    return LicenceEV(
        probabilities=dict(p),
        ebitda_by_outcome=e,
        expected_ebitda=mean,
        var_ebitda=var,
        p_positive=sum(v for k, v in p.items() if e[k] > 0),
    )


# Levers that shift probability mass toward 03:00 (A-marked deltas; each
# is an action in docs/07 or docs/15). Sum kept <= 1 by construction.
SHIFT_LEVERS: tuple[tuple[str, float], ...] = (
    ("pre-app meeting settles the officer position before applying", 0.06),
    ("zero-fryer/no-alcohol/no-music profile in the application", 0.05),
    ("managed-queue + litter plan agreed with the ward councillor", 0.04),
    ("heritage-stewardship framing (HES reuse guidance cited)", 0.02),
    ("apply with the Butter Box vacancy visible, not a contested tenancy", 0.01),
)


def shifted_probabilities(cap: float = 0.62) -> dict[str, float]:
    """Prior after the levers, renormalised; P(03:00) capped at `cap`."""
    p = dict(OUTCOME_PROBABILITIES)
    lift = sum(d for _, d in SHIFT_LEVERS)
    p["03:00"] = min(cap, p["03:00"] + lift)
    # take the lift proportionally from the below-02:00 mass, never from 02:00
    low = ["refuse", "00:00", "01:00"]
    low_total = sum(p[k] for k in low)
    excess = sum(OUTCOME_PROBABILITIES.values()) and (p["03:00"] - OUTCOME_PROBABILITIES["03:00"])
    for k in low:
        p[k] -= excess * (OUTCOME_PROBABILITIES[k] / low_total)
    total = sum(p.values())
    return {k: v / total for k, v in p.items()}
