"""The venture's decisions, registered and executable (docs/15, docs/24 #89).

Each entry carries the metadata the decision database stores plus a
compute() that re-derives its impact from the model. Editing a scenario
changes the decision's number on the next run; no one retypes it.
"""

from __future__ import annotations

from dataclasses import replace

from .decision_registry import Impact, decision
from .elasticity import BAKLAVA_DOWN, CHAUD_UP, ebitda_delta
from .licence import licence_ev, shifted_probabilities
from .pnl import compute
from .scenarios import SCENARIOS

SIG = SCENARIOS["R-signature-120k"]
PLAN_EBITDA = compute(SIG).ebitda


@decision(
    id="D1",
    title="Lease the box when available",
    status="pending",
    confidence="A",
    probability="availability unconfirmed (A-11)",
    evidence="docs/12 reply; docs/13 V-22",
    note="project only exists if the box is leasable",
)
def _lease() -> Impact:
    return Impact(PLAN_EBITDA)


@decision(
    id="D2",
    title="Late-hours licence: apply for 03:00",
    status="pending",
    confidence="A",
    probability="P(03:00)=45% prior, 62% after levers",
    evidence="docs/15 §4; licence.py",
    note="pre-app meeting is the measurement",
)
def _licence() -> Impact:
    ev = licence_ev()
    ev_levers = licence_ev(shifted_probabilities())
    return Impact(ev.expected_ebitda, ev_levers.expected_ebitda - ev.expected_ebitda)


@decision(
    id="D3",
    title="Launch priced for VAT (signature tier)",
    status="decided",
    confidence="D",
    probability="P(loss)=11%",
    evidence="docs/04 §2; scenarios.py",
    note="vs absorbing: +4.8k/yr at same hours",
)
def _vat_strategy() -> Impact:
    absorb = compute(SCENARIOS["R-absorb-115k"]).ebitda
    return Impact(PLAN_EBITDA, PLAN_EBITDA - absorb)


@decision(
    id="D4",
    title="Morning pilot (07:30 Thu-Sat, 08:00 Sun)",
    status="gate:15 orders/day",
    confidence="D",
    probability="upside +4.7k if >=20/day; -1.5k at conservative",
    evidence="docs/02; docs/09 §4",
    note="4-week counted pilot; revert if <10/day",
)
def _morning_pilot() -> Impact:
    return Impact(compute(SCENARIOS["R-morning-pilot"]).ebitda - PLAN_EBITDA)


@decision(
    id="D5",
    title="Claim Employment Allowance (if standalone)",
    status="gate:tax opinion",
    confidence="A",
    probability="depends on connected-companies opinion",
    evidence="docs/15 D5",
    note="zero cost to check",
)
def _employment_allowance() -> Impact:
    with_ea = compute(replace(SIG, employment_allowance=True)).ebitda
    return Impact(with_ea - PLAN_EBITDA)


@decision(
    id="D9",
    title="Expand to 7-day mornings",
    status="gate:16 orders/day Mon-Wed",
    confidence="D",
    probability="needs ~16/day on Mon-Wed mornings",
    evidence="docs/02 ladder",
    note="rung 2",
)
def _seven_day_mornings() -> Impact:
    return Impact(compute(SCENARIOS["R-morning-7day"]).ebitda - PLAN_EBITDA)


@decision(
    id="D10",
    title="Buy used twin press",
    status="decided",
    confidence="A",
    probability="green base n=1",
    evidence="docs/22 machines",
    note="green-quadrant base (n=1): buy at ~£100 median EV 0.88, condition new, brand tier 2-2",
)
def _press_purchase() -> Impact:
    return Impact(None)  # CapEx: the payback is inside the plan's overheads


@decision(
    id="D11",
    title="Raise classic chaud +£0.50",
    status="gate:A/B month 1",
    confidence="A",
    probability="break-even e=-1.13",
    evidence="docs/03 elasticity",
    note="+£897 at e=-0.8; +£1,979 at e=-0.4",
)
def _raise_classic() -> Impact:
    return Impact(
        ebitda_delta(120_000, CHAUD_UP, -0.8),
        ebitda_delta(120_000, CHAUD_UP, -0.4) - ebitda_delta(120_000, CHAUD_UP, -1.5),
    )


@decision(
    id="D12",
    title="Cut baklava price",
    status="rejected",
    confidence="D",
    probability="break-even e=-1.86 (implausible)",
    evidence="docs/03 elasticity",
    note="loses at every plausible elasticity; improve portion instead",
)
def _cut_baklava() -> Impact:
    return Impact(ebitda_delta(120_000, BAKLAVA_DOWN, -0.8))


@decision(
    id="D13",
    title="Vegetarian/halal croque claim at retail cheese price",
    status="rejected, unless wholesale <£20/kg",
    confidence="D",
    probability="wholesale quote pending",
    evidence="docs/22 cheese",
    note="-£19k/yr at £59.75/kg; -£1.9k at £20/kg",
)
def _veg_claim() -> Impact:
    return Impact(-(0.40 * 120_000 / 8.75) * (4.78 - 1.26))


@decision(
    id="D14",
    title="Aggregator (delivery apps) entry",
    status="exogenous trigger",
    confidence="A",
    probability="only if revenue <80% plan",
    evidence="docs/15 D6",
    note="30% commission needs +43% markup",
)
def _aggregator() -> Impact:
    return Impact(None)  # trigger-dependent; priced only when the trigger fires
