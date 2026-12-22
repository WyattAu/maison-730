"""Monte Carlo + feasibility invariants."""

from dataclasses import replace

import pytest

from maison730.feasibility import (
    AVG_TICKET,
    DAYPART_SPLIT,
    OrderDemand,
    break_even,
    capture_rates,
    margin_of_safety,
    orders_for,
)
from maison730.montecarlo import simulate, tornado
from maison730.pnl import compute
from maison730.scenarios import SCENARIOS


def _bisect_be(s, lo=20_000.0, hi=200_000.0):
    """Root-find revenue where EBITDA crosses zero (NO_BONUS handled inside)."""
    for _ in range(60):
        mid = (lo + hi) / 2
        prof = compute(replace(s, revenue=mid)).ebitda
        # keep bonus scheme as in scenario; at BE bonus ~= 0 anyway
        if prof > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


@pytest.mark.parametrize("name", ["R-cap-88k-ea", "R-absorb-115k", "R-reprice-115k", "R-signature-120k", "A-day-only"])
def test_break_even_matches_bisection(name):
    s = SCENARIOS[name]
    closed = break_even(s)
    numeric = _bisect_be(s)
    assert closed == pytest.approx(numeric, rel=0.02)


def test_break_even_sanity():
    be = break_even(SCENARIOS["R-cap-88k-ea"])
    assert 60_000 < be < 85_000  # under the £88k plan revenue
    mos = margin_of_safety(SCENARIOS["R-cap-88k-ea"])
    assert 0.10 < mos < 0.35  # 10-35% cushion


def test_mc_reproducible():
    a = simulate(SCENARIOS["R-cap-88k-ea"], draws=800, seed=730)
    b = simulate(SCENARIOS["R-cap-88k-ea"], draws=800, seed=730)
    assert a.p_loss == b.p_loss and a.mean == b.mean


def test_mc_structure():
    r = simulate(SCENARIOS["R-cap-88k-ea"], draws=3_000, seed=730)
    assert r.p5 < r.p50 < r.p95
    assert 0 <= r.p_loss < 0.5  # the base case should not be a coin-flip
    assert r.p_loss > 0  # but the left tail must be visible
    assert r.worst < 0 < r.best  # both tails reachable


def test_mc_directional_stress():
    base = simulate(SCENARIOS["R-cap-88k"], draws=2_000, seed=730)
    stressed = simulate(SCENARIOS["R-cap-88k-stress"], draws=2_000, seed=730)
    assert stressed.p_loss > base.p_loss


def test_tornado_sorted_by_impact():
    t = tornado(SCENARIOS["R-cap-88k-ea"], draws=600, seed=730)
    assert len(t) == 5
    impacts = [abs(v) for _, v in t]
    assert impacts == sorted(impacts, reverse=True)
    assert abs(t[0][1]) > 0  # something must matter


def test_orders_math():
    od = orders_for(88_000)
    check = sum(od.orders_per_daypart.values())
    assert od.orders_per_week == pytest.approx(check, abs=1)
    assert od.orders_per_late_night == pytest.approx(od.orders_per_daypart["late"] / 2, abs=0.5)
    assert od.vs_queue_cap < 1.0  # must be inside physical throughput


def test_order_split_sums():
    assert abs(sum(DAYPART_SPLIT.values()) - 1.0) < 1e-9


def test_capture_rates_plausible():
    od = orders_for(115_000)
    caps = capture_rates(od)
    # converting the entire club queue twice over would be absurd
    assert caps["late-night conversion of Òran Mór egress"] < 0.5
    assert caps["day capture of Hillhead Subway daily entries"] < 0.05


@pytest.mark.slow
def test_monte_carlo_performance_budget():
    """C8: 10k draws on the plan of record under a 3s budget (CI-safe)."""
    import time

    t0 = time.process_time()
    simulate(SCENARIOS["R-signature-120k"], draws=10_000, seed=730)
    elapsed = time.process_time() - t0
    assert elapsed < 3.0, f"10k draws took {elapsed:.2f}s"


@pytest.mark.slow
def test_per_draw_time_budget():
    """#186: the MC is 90% of runtime - budget the unit, not just the total."""
    import time

    from maison730.montecarlo import draw_ebitdas

    s = SCENARIOS["R-signature-120k"]
    draw_ebitdas(s, draws=100, seed=1)  # warm
    t = time.process_time()
    draw_ebitdas(s, draws=5_000, seed=730)
    per_draw = (time.process_time() - t) / 5_000
    assert per_draw < 150e-6, f"{per_draw * 1e6:.0f}us/draw"


@pytest.mark.slow
def test_memory_budget_per_simulation():
    """#189: a 10k-draw simulation stays well under 5 MB (measured 0.84)."""
    import tracemalloc

    tracemalloc.start()
    simulate(SCENARIOS["R-cap-88k-stress"], draws=10_000, seed=731)  # seed miss: bypass the cache
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    assert peak < 5e6, f"{peak / 1e6:.2f} MB"
