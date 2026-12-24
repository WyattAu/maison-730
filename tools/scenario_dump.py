#!/usr/bin/env python3
"""Declarative scenario dump (docs/23 C6 step 1, docs/32 #301 pattern).

Serialises the live SCENARIOS table to estate.data so the scenario set
exists as data a reviewer can diff. This does not yet replace
scenarios.py as the source; it proves the round-trip (dump -> rebuild ->
equal) that a future data-driven table needs.
"""

from __future__ import annotations

import dataclasses
import enum
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from maison730 import estate_data  # noqa: E402
from maison730.pnl import NO_BONUS, BonusScheme, Role, Scenario  # noqa: E402
from maison730.roster import Daypart  # noqa: E402
from maison730.scenarios import SCENARIOS  # noqa: E402
from maison730.scenarios_evening import EVENING_SCENARIOS  # noqa: E402
from maison730.vat import VatParams, VatStrategy  # noqa: E402

KIND = "maison730.scenarios"
OUT = Path("data/scenarios.seed.json")


def encode(value):
    if dataclasses.is_dataclass(value):
        return {k: encode(v) for k, v in dataclasses.asdict(value).items()}
    if isinstance(value, enum.Enum):
        return {"__enum__": value.__class__.__name__, "value": value.value}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    return value


def dump() -> dict:
    return {name: encode(s) for name, s in {**SCENARIOS, **EVENING_SCENARIOS}.items()}


def rebuild(data: dict) -> dict[str, Scenario]:
    out = {}
    for name, raw in data.items():
        kw = dict(raw)
        kw["roster"] = tuple(Daypart(**d) for d in kw["roster"])
        kw["roles"] = tuple(Role(**r) for r in kw["roles"]) if kw["roles"] else None
        vat = dict(kw["vat"])
        vat["strategy"] = VatStrategy(vat["strategy"]["value"])
        kw["vat"] = VatParams(**vat)
        bonus = dict(kw["bonus"])
        bonus["tiers"] = tuple(tuple(x) for x in bonus["tiers"])  # JSON lists -> tuples
        kw["bonus"] = NO_BONUS if bonus == dataclasses.asdict(NO_BONUS) else BonusScheme(**bonus)
        out[name] = Scenario(**kw)
    return out


def main() -> int:
    estate_data.save(OUT, KIND, {"scenarios": dump()})
    print(f"wrote {OUT} ({len(SCENARIOS) + len(EVENING_SCENARIOS)} scenarios)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
