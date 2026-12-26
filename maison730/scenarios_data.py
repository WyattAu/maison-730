"""Load the scenario table from data/scenarios.seed.json (docs/23 C6 step 2).

The scenario set is data, not code: this module rebuilds Scenario objects
from the committed seed (round-trip verified by tests/test_scenario_seed.py)
and preserves the seed's narrative order.
"""

from __future__ import annotations

import dataclasses
from pathlib import Path

from . import estate_data
from .pnl import NO_BONUS, BonusScheme, Role, Scenario
from .roster import Daypart
from .vat import VatParams, VatStrategy

KIND = "maison730.scenarios"
SEED = Path("data/scenarios.seed.json")

HEADER = [
    "Scenario", "Revenue", "Gross profit", "Overheads", "Wages",
    "Net VAT", "EA relief", "Lead bonus", "EBITDA", "RTC",
]


def _decode(value):
    if isinstance(value, dict) and "__enum__" in value:
        return VatStrategy(value["value"])
    if isinstance(value, list):
        return tuple(_decode(v) for v in value)
    if isinstance(value, dict):
        return {k: _decode(v) for k, v in value.items()}
    return value


def _build(raw: dict) -> Scenario:
    kw = dict(raw)
    kw["roster"] = tuple(Daypart(**d) for d in kw["roster"])
    kw["roles"] = tuple(Role(**r) for r in kw["roles"]) if kw["roles"] else None
    vat = dict(kw["vat"])
    strat = vat["strategy"]
    vat["strategy"] = VatStrategy(strat["value"] if isinstance(strat, dict) else strat)
    kw["vat"] = VatParams(**vat)
    bonus = kw["bonus"]
    if bonus == dataclasses.asdict(NO_BONUS):
        kw["bonus"] = NO_BONUS
    else:
        bonus = dict(bonus)
        bonus["tiers"] = tuple(tuple(t) for t in bonus["tiers"])
        kw["bonus"] = BonusScheme(**bonus)
    kw.pop("name", None)  # the seed stores it; Scenario's first field is name
    return Scenario(name=raw["name"], **kw)


def load_scenarios(path: str | Path = SEED) -> dict[str, Scenario]:
    payload = estate_data.load(path, KIND)
    scenarios = payload["scenarios"]
    order = payload.get("order") or sorted(scenarios)  # legacy seeds lack order
    return {name: _build(scenarios[name]) for name in order}


def ordered_names(path: str | Path = SEED) -> list[str]:
    payload = estate_data.load(path, KIND)
    return list(payload.get("order") or sorted(payload["scenarios"]))
