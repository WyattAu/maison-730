"""Wage loading invariants against verified 2026/27 rules."""

import pytest

from maison730.wages import loaded_hour, weekly_components


def test_loaded_at_15_pounds_45h():
    # Verified method: ~27% load on base -> ~£19.16/hr (plan claimed ~£19.00;
    # small delta = holiday pay is pensionable, per TPR).
    lh = loaded_hour(15.00, 45.0)
    assert lh.total == pytest.approx(19.44, abs=0.03)


def test_loaded_at_14_pounds_45h():
    lh = loaded_hour(14.00, 45.0)
    assert lh.total == pytest.approx(18.11, abs=0.03)


def test_ni_only_above_weekly_threshold():
    # 6h/wk at £14 = £84 < £96 threshold: zero employer NI, zero pension
    # (below the £10k trigger), holiday only.
    lh = loaded_hour(14.00, 6.0)
    assert lh.ni == 0.0
    assert lh.pension == 0.0
    assert lh.total == pytest.approx(14.00 * 1.1207, abs=0.005)


def test_under_21_pays_no_employer_ni():
    c_adult = weekly_components(15.00, 45.0)
    c_young = weekly_components(15.00, 45.0, under_21=True)
    assert c_adult["ni_week"] > 0
    assert c_young["ni_week"] == 0.0


def test_pension_capped_at_upper_band():
    # 69h/wk at £15 blows past the £50,270 upper qualifying band.
    lh = loaded_hour(15.00, 69.0)
    c = weekly_components(15.00, 69.0)
    pensionable_year = (c["base_week"] + c["holiday_week"]) * 52
    assert pensionable_year > 50_270
    expected = 0.03 * (50_270 - 6_240) / 52
    assert c["pension_week"] == pytest.approx(expected, abs=0.01)
    assert lh.pension < lh.holiday  # sanity: pension < holiday accrual


def test_load_factor_about_30pct():
    lh = loaded_hour(15.00, 45.0)
    assert 1.28 < lh.total / 15.00 < 1.32  # ~29.6% load on base (holiday pay is NI-able)
