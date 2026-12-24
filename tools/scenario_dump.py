#!/usr/bin/env python3
"""Declarative scenario dump (docs/23 C6 step 2).

Serialises the live SCENARIOS table to data/scenarios.seed.json, which is
itself what maison730.scenarios loads at import time. The tool exists to
regenerate the seed after an intended edit; the tests then verify the
round-trip.
"""

from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from maison730 import estate_data  # noqa: E402
from maison730.scenarios import SCENARIOS  # noqa: E402
from maison730.scenarios_data import KIND, SEED  # noqa: E402


def encode(value):
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {k: encode(v) for k, v in dataclasses.asdict(value).items()}
    if isinstance(value, (list, tuple)):
        return [encode(v) for v in value]
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    return value


def dump() -> dict:
    return {"order": list(SCENARIOS), "scenarios": {n: encode(s) for n, s in SCENARIOS.items()}}


def main() -> int:
    estate_data.save(SEED, KIND, dump())
    print(f"wrote {SEED} ({len(SCENARIOS)} scenarios)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
