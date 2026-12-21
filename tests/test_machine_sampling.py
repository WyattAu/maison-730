"""Machine sampling invariants (docs/22)."""

import pytest

from maison730.machine_sampling import (
    Listing,
    ev,
    green_base,
    green_quadrant,
    load,
    quadrant_cuts,
    svg_scatter,
)


def L(price, cond="used", brand=3, spec="full"):
    return Listing("press", f"t{price}", price, cond, brand, spec)


def test_ev_ordering_by_condition_at_equal_price():
    assert ev(L(200, "new"), 800) > ev(L(200, "refurbished"), 800) > ev(L(200, "used"), 800) > ev(L(200, "faulty"), 800)


def test_ev_ordering_by_price_at_equal_condition():
    # inside the value cap region (800/price < 1.25)
    assert ev(L(700), 800) > ev(L(790), 800)


def test_ev_bounded():
    for lst in (L(1), L(5000), L(200, "faulty", 1, "unknown")):
        assert 0.0 <= ev(lst, 800) <= 1.0


def test_validation_rejects_unknown_condition():
    with pytest.raises(ValueError):
        ev(L(100, "mint"), 800)


def test_green_quadrant_pareto_fallback_when_empty():
    # perfectly increasing price+EV sample: median cuts leave the quadrant empty
    listings = [L(100), L(200, brand=4), L(300, "refurbished"), L(400, "refurbished", 5)]
    g = green_quadrant(listings, 800)
    assert g  # never empty: falls back to the Pareto frontier
    prices = [l.price for l in g]
    assert min(prices) == 100  # cheapest point is always on the frontier


def test_green_base_from_real_file():
    by_class, new_prices = load("data/machines.json")
    base = green_base(by_class["press"], new_prices["press"])
    assert base.n >= 1
    assert 100 < base.price_median < 800


def test_svg_contains_all_points():
    listings = [L(100), L(300, "refurbished")]
    svg = svg_scatter(listings, 800)
    assert svg.startswith("<svg")
    assert svg.count("<circle") == 2
    assert "green quadrant" in svg
