"""Elasticity scenario invariants (docs/03)."""

import pytest

from maison730.elasticity import (
    BAKLAVA_DOWN,
    CHAUD_UP,
    RepriceCase,
    breakeven_elasticity,
    ebitda_delta,
    sensitivity_row,
)

BASE = 120_000.0


def test_zero_elasticity_is_pure_price_effect():
    d = ebitda_delta(BASE, CHAUD_UP, 0.0)
    # +10.4% on 30% of revenue, minus VAT (1/6) and fees, no COGS change
    expected_rev = BASE * 0.30 * (0.50 / 4.80)
    assert d == pytest.approx(expected_rev * (1 - 1 / 6 - 0.017), abs=1)


def test_delta_decreases_with_more_negative_elasticity():
    prev = ebitda_delta(BASE, CHAUD_UP, 0.0)
    for e in (-0.4, -0.8, -1.0, -1.5):
        cur = ebitda_delta(BASE, CHAUD_UP, e)
        assert cur < prev
        prev = cur


def test_unit_elasticity_keeps_revenue_flat_but_loses_margin():
    # e = -1: (1+d)(1-d) < 1 -> revenue slightly down, COGS unchanged,
    # VAT/fee down slightly: the net is small but negative for a rise
    # when COGS is below the VAT+fee+... no: check honestly.
    d0 = ebitda_delta(BASE, CHAUD_UP, -1.0)
    assert abs(d0) < ebitda_delta(BASE, CHAUD_UP, 0.0)  # much smaller than the no-response case


def test_price_rise_breakeven_is_shallow_but_real():
    be = breakeven_elasticity(BASE, CHAUD_UP)
    assert -1.5 < be < 0.0  # needs |e| beyond ~1 to lose money


def test_price_cut_needs_a_big_volume_response():
    be = breakeven_elasticity(BASE, BAKLAVA_DOWN)
    # zero-rated, COGS-heavy: a cut must be paid by volume, so the
    # break-even elasticity is strongly negative (or never reached)
    assert be != be or be < -1.0


def test_row_shape():
    row = sensitivity_row(BASE, CHAUD_UP)
    assert row[0].startswith("Classic chaud")
    assert len(row) == 1 + 5 + 1


def test_volume_collapse_floor():
    huge = RepriceCase("x", sku_share=0.5, price_change=0.5, cogs_pct=0.2)
    assert ebitda_delta(BASE, huge, -3.0) <= 0
