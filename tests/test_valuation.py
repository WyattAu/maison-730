"""Valuation invariants (docs/21): IRR, MOIC, expected value."""

import pytest

from maison730.scenarios import SCENARIOS
from maison730.valuation import (
    CashFlowModel,
    cash_flows,
    expected_value,
    irr,
    moic,
    npv,
    value,
)


def test_irr_of_simple_deal():
    # -100 in, 110 next year = 10%
    assert irr([-100, 110]) == pytest.approx(0.10, abs=1e-6)


def test_npv_zero_at_irr():
    flows = [-7_200, 5_000, 5_000, 5_000, 5_000, 12_500]
    r = irr(flows)
    assert npv(flows, r) == pytest.approx(0, abs=1e-3)


def test_moic():
    assert moic([-100, 50, 50, 50]) == pytest.approx(1.5)
    assert moic([-100, -20, 180]) == pytest.approx(1.5)


def test_cash_flow_shape():
    cf = CashFlowModel()
    flows = cash_flows(10_000, 7_200, cf)
    assert len(flows) == 1 + cf.hold_years
    assert flows[0] == -7_200
    assert flows[-1] > flows[-2]  # exit value lands in the final year


def test_value_of_the_plan_of_record():
    v = value(16_963, 7_200)
    assert v.irr > 1.0          # the return on 7.2k for ~17k/yr is extraordinary
    assert v.moic > 5
    assert v.npv > 0


def test_loss_case_is_a_total_loss_not_a_crash():
    v = value(-5_000, 7_200)
    assert v.irr == -1.0
    assert v.moic == 0.0


def test_irr_raises_without_sign_change():
    with pytest.raises(ValueError):
        irr([-100, -50, -20])


def test_expected_value_reproducible_and_bounded():
    a = expected_value(SCENARIOS["R-signature-120k"], draws=500, seed=730)
    b = expected_value(SCENARIOS["R-signature-120k"], draws=500, seed=730)
    assert a == b
    for p in (a.p_irr_negative, a.p_moic_below_1, a.p_irr_below_hurdle):
        assert 0.0 <= p <= 1.0
    assert a.p5_irr <= a.median_irr <= a.p95_irr


def test_expected_value_orders_scenarios():
    good = expected_value(SCENARIOS["R-signature-120k"], draws=500, seed=730)
    floor = expected_value(SCENARIOS["R-midnight-clip"], draws=500, seed=730)
    assert good.e_irr > floor.e_irr
    assert floor.p_moic_below_1 > good.p_moic_below_1
