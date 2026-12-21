"""Licence-outcome distribution invariants (docs/15 D2)."""

import pytest

from maison730.licence import (
    OUTCOME_PROBABILITIES,
    licence_ev,
    scenario_for,
    shifted_probabilities,
)
from maison730.pnl import compute
from maison730.scenarios import SCENARIOS


def test_full_late_window_reproduces_plan_of_record():
    # the distribution must be anchored to the locked plan, not a re-derivation
    assert compute(scenario_for(3.75)).ebitda == pytest.approx(16_963, abs=5)
    assert compute(scenario_for(3.75)).ebitda == pytest.approx(
        compute(SCENARIOS["R-signature-120k"]).ebitda, abs=5)


def test_ebitda_monotone_in_late_hours():
    vals = [compute(scenario_for(h)).ebitda for h in (0.75, 1.75, 2.75, 3.75)]
    assert vals == sorted(vals)


def test_probabilities_sum_to_one():
    assert sum(OUTCOME_PROBABILITIES.values()) == pytest.approx(1.0)
    assert sum(shifted_probabilities().values()) == pytest.approx(1.0)


def test_prior_expected_value_reasonable():
    ev = licence_ev()
    # between the floor and the plan of record, closer to the plan
    assert 10_000 < ev.expected_ebitda < 16_000
    assert ev.var_ebitda > 0
    assert ev.p_positive == pytest.approx(1.0)  # every outcome is positive


def test_levers_raise_expected_value():
    prior = licence_ev()
    shifted = licence_ev(shifted_probabilities())
    assert shifted.expected_ebitda > prior.expected_ebitda
    assert shifted.probabilities["03:00"] > prior.probabilities["03:00"]


def test_cap_respected():
    assert shifted_probabilities(cap=0.50).get("03:00", 0) <= 0.50 + 1e-9
