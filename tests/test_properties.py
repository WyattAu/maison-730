"""Property-based invariants (docs/23 C2) with hypothesis.

The examples in test_wages/test_pnl pin specific values; these pin the
shape over the whole input space the model accepts.
"""

from __future__ import annotations

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from maison730.pnl import Scenario, compute
from maison730.wages import loaded_hour, weekly_components

SETTINGS = settings(max_examples=60, deadline=None)
BASE = st.floats(min_value=12.71, max_value=30.0, allow_nan=False, allow_infinity=False)
HOURS = st.floats(min_value=1.0, max_value=60.0, allow_nan=False, allow_infinity=False)


@SETTINGS
@given(BASE, HOURS, st.booleans())
def test_loaded_hour_components_are_sane(base, hours, under_21):
    lh = loaded_hour(base, hours, under_21=under_21)
    assert lh.total >= lh.base
    assert lh.holiday >= 0 and lh.ni >= 0 and lh.pension >= 0
    assert lh.total == pytest.approx(lh.base + lh.holiday + lh.ni + lh.pension, rel=1e-9)


@SETTINGS
@given(BASE, HOURS, st.booleans())
def test_weekly_components_match_loaded_hour(base, hours, under_21):
    c = weekly_components(base, hours, under_21=under_21)
    lh = loaded_hour(base, hours, under_21=under_21)
    assert c["base_week"] == pytest.approx(base * hours)
    assert c["ni_week"] == pytest.approx(lh.ni * hours)
    if hours > 0:
        assert c["base_week"] + c["holiday_week"] >= c["base_week"]


@SETTINGS
@given(
    st.floats(min_value=0.0, max_value=300_000.0, allow_nan=False, allow_infinity=False),
    st.floats(min_value=0.05, max_value=0.6, allow_nan=False, allow_infinity=False),
    st.floats(min_value=10.0, max_value=50.0, allow_nan=False, allow_infinity=False),
)
def test_pnl_identities_hold(revenue, cogs_pct, hours):
    s = Scenario(
        name="prop",
        description="property test",
        revenue=revenue,
        cogs_pct=cogs_pct,
        base_hourly=15.0,
        hours=hours,
    )
    r = compute(s)
    assert r.cogs_amount == pytest.approx(revenue * cogs_pct)
    assert r.gross_profit == pytest.approx(r.eff_revenue - r.cogs_amount)
    assert r.ebitda == pytest.approx(r.gross_profit - r.overheads - r.wages - r.vat_cost + r.ea_relief - r.bonus_total)
