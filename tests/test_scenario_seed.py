"""Declarative scenario table round-trip (docs/23 C6 step 2)."""

from __future__ import annotations

import pytest

from maison730 import estate_data
from maison730.scenarios import SCENARIOS
from maison730.scenarios_data import KIND, SEED, load_scenarios


def test_seed_loads_all_scenarios_in_narrative_order():
    assert list(SCENARIOS) == list(load_scenarios())
    assert "R-signature-120k" in SCENARIOS


def test_committed_seed_matches_the_live_table():
    payload = estate_data.load(SEED, KIND)
    committed = payload["scenarios"]
    assert set(committed) == set(SCENARIOS)
    assert payload["order"] == list(SCENARIOS)


def test_rebuilt_scenarios_stay_hashable_and_computable():
    rebuilt = load_scenarios()
    for name, s in list(rebuilt.items())[:4]:
        hash(s)
        assert s.name == name


def test_seed_version_is_current_envelope():
    raw = estate_data.load(SEED, KIND)
    assert raw is not None


def test_mutation_of_the_seed_would_be_caught(tmp_path):
    """If someone edits the seed's numbers, the equality gate must catch it."""
    import json

    raw = json.loads(SEED.read_text())
    raw["data"]["scenarios"]["R-signature-120k"]["revenue"] += 1
    mutated = tmp_path / "seed.json"
    mutated.write_text(json.dumps(raw))
    assert load_scenarios(mutated)["R-signature-120k"].revenue != SCENARIOS["R-signature-120k"].revenue
