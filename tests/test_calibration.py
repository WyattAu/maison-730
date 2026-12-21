"""Calibration pipeline invariants (docs/18)."""

import json
import math

import pytest

from maison730.calibration import (
    DaypartObs,
    Estimate,
    ObservationSet,
    evpi,
    information_requirements,
    lognormal_params,
    revenue_multiplier,
    weekly_revenue,
)
from maison730.scenarios import SCENARIOS
from maison730.montecarlo import simulate

EXAMPLE = "data/observations.example.json"


def test_observations_roundtrip_with_envelope(tmp_path):
    obs = ObservationSet.load(EXAMPLE)
    out = tmp_path / "obs.json"
    obs.save(out, updated_at="2026-12-21T00:00:00Z")
    raw = json.loads(out.read_text())
    assert raw["fmt"] == "estate.data" and raw["kind"] == "maison730.observations"
    assert ObservationSet.load(out).dayparts == obs.dayparts


def test_rejects_bare_payload(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"dayparts": {}}))
    with pytest.raises(ValueError):
        ObservationSet.load(bad)


def test_poisson_uncertainty_shrinks_with_more_samples():
    obs = ObservationSet.load(EXAMPLE)
    late = next(d for d in obs.dayparts if d.name == "late_night_fri_sat")
    quadrupled = DaypartObs(late.name, late.counts * 4, late.hours_per_sample, late.avg_ticket)
    short_set = ObservationSet(dayparts=(late,))
    long_set = ObservationSet(dayparts=(quadrupled,))
    assert weekly_revenue(long_set).cv < weekly_revenue(short_set).cv


def test_multiplier_mean_near_one_when_observations_match_base():
    # Observations whose expected weekly revenue equals the scenario's.
    base = SCENARIOS["R-signature-120k"]
    per_week = base.revenue / base.weeks
    obs = ObservationSet(
        dayparts=(DaypartObs("all", (round(per_week / 8.0),) * 3, 8.0, 8.0),),
        trading_weeks=base.weeks,
    )
    mult = revenue_multiplier(obs, base.revenue)
    assert mult.mean == pytest.approx(1.0, rel=0.02)
    assert mult.sd > 0


def test_lognormal_params_reproduce_moments():
    est = Estimate(mean=1.0, sd=0.2)
    mu, sigma = lognormal_params(est)
    m = math.exp(mu + sigma ** 2 / 2)
    var = (math.exp(sigma ** 2) - 1) * math.exp(2 * mu + sigma ** 2)
    assert m == pytest.approx(1.0, rel=1e-6)
    assert math.sqrt(var) == pytest.approx(0.2, rel=1e-6)


def test_simulate_calibrated_is_reproducible_and_tighter():
    obs = ObservationSet.load(EXAMPLE)
    base = SCENARIOS["R-signature-120k"]
    mult = revenue_multiplier(obs, base.revenue)
    a = simulate(base, draws=600, seed=730, rev_mult=mult)
    b = simulate(base, draws=600, seed=730, rev_mult=mult)
    assumed = simulate(base, draws=600, seed=730)
    assert a.p50 == b.p50 and a.p_loss == b.p_loss
    # observed-counts distribution is narrower than the +/-28% guess
    assert (a.p95 - a.p5) < (assumed.p95 - assumed.p5)


def test_evpi_properties():
    assert evpi([]) == 0.0
    assert evpi([5.0, 10.0, 15.0]) == 0.0          # always positive: no info value
    mixed = [-10.0, -5.0, 20.0, 30.0]
    mean = sum(mixed) / 4
    exp_info = sum(max(x, 0) for x in mixed) / 4
    assert evpi(mixed) == pytest.approx(exp_info - mean)
    assert evpi(mixed) > 0


def test_information_requirements_nonnegative():
    obs = ObservationSet.load(EXAMPLE)
    req = information_requirements(obs)
    assert all(v >= 0 for v in req.values())
