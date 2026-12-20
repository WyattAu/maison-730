"""VAT strategy and threshold invariants."""

import pytest

from maison730.vat import (
    VatParams,
    VatStrategy,
    effective_revenue,
    net_vat_cost,
    registration_required,
)


def test_threshold_inclusive_of_zero_rated():
    assert not registration_required(88_000)
    assert registration_required(90_001)


def test_none_strategy_costs_nothing():
    p = VatParams(strategy=VatStrategy.NONE)
    assert net_vat_cost(115_000, 29_900, 15_730, p) == 0.0
    assert effective_revenue(115_000, p) == 115_000


def test_absorb_drag_is_five_figures_at_115k():
    # The fatal omission: absorbing VAT at £115k revenue costs ~£11-14k/yr.
    p = VatParams(strategy=VatStrategy.ABSORB)
    cost = net_vat_cost(115_000, 29_900, 15_730, p)
    assert 9_000 <= cost <= 15_000


def test_reprice_lifts_revenue_by_vatable_share():
    p = VatParams(strategy=VatStrategy.REPRICE)
    # 82% vatable: 0.18*1 + 0.82*1.2*0.92 = 1.08528x
    assert effective_revenue(115_000, p) == pytest.approx(115_000 * 1.08528, rel=1e-4)


def test_reprice_holds_net_receipts_at_zero_haircut():
    p = VatParams(strategy=VatStrategy.REPRICE, demand_haircut=0.0)
    # ÷5/6 on the VATable share restores the pre-VAT net exactly.
    eff = effective_revenue(100_000, p)
    vatable_portion = 100_000 * 0.82 * 1.2   # the repriced slice
    out_vat = vatable_portion * (0.20 / 1.20)
    assert eff - out_vat == pytest.approx(100_000, rel=1e-6)
