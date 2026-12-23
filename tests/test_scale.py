"""Scaling invariants (docs/29)."""

from maison730.scale import (
    Chain,
    chain,
    franchise,
    levers,
    units,
)


def test_the_owner_staffed_reading_is_best_and_paid_evening_is_worst():
    by_model = {u.model: u.ebitda for u in units()}
    assert by_model["owner works the evenings"] > by_model["evening trade dropped"]
    assert by_model["evening trade dropped"] > by_model["paid evening cover"]


def test_every_unit_is_labelled_with_its_labour_ratio():
    for u in units():
        assert 0 < u.labour_ratio < 1


def test_levers_are_ranked():
    vals = [l.delta for l in levers()]
    assert vals == sorted(vals, reverse=True)


def test_extra_nights_are_yield_sensitive():
    """Full density pays, 60% barely, 40% loses - the scaling assumption."""
    from maison730.pnl import compute
    from maison730.scale import _with_late_nights
    from maison730.scenarios_evening import EVENING_SCENARIOS

    base = compute(EVENING_SCENARIOS["R-no-evening"]).ebitda
    full = _with_late_nights(2, 1.0).ebitda - base
    mid = _with_late_nights(2, 0.6).ebitda - base
    low = _with_late_nights(2, 0.4).ebitda - base
    assert full > mid > low
    assert low < 0


def test_chain_arithmetic():
    c = chain(10)
    assert isinstance(c, Chain)
    assert c.net == c.gross - c.central_cost
    assert c.capital == 10 * c.capex_per_unit
    assert c.payback_years > 0


def test_franchise_scales_linearly():
    assert franchise(10) == 2 * franchise(5)
    assert franchise(0) == 0
