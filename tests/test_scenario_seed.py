"""Declarative scenario table round-trip (docs/23 C6 step 1)."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path("tools")))
import scenario_dump as sd  # type: ignore[import-not-found]

from maison730 import estate_data  # noqa: E402
from maison730.scenarios import SCENARIOS  # noqa: E402
from maison730.scenarios_evening import EVENING_SCENARIOS  # noqa: E402


def test_dump_rebuilds_every_scenario_exactly():
    rebuilt = sd.rebuild(sd.dump())
    all_s = {**SCENARIOS, **EVENING_SCENARIOS}
    assert set(rebuilt) == set(all_s)
    for name, original in all_s.items():
        assert rebuilt[name] == original, name
        hash(rebuilt[name])  # rebuilt scenarios stay hashable (caching)


def test_committed_seed_matches_the_live_table():
    committed = estate_data.load("data/scenarios.seed.json", sd.KIND)["scenarios"]
    assert committed == sd.dump()
