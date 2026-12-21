"""P&L scenario outputs — the headline numbers quoted in docs/.

These tests lock the docs to the model: if a scenario output shifts
(parameter change or bug), the docs table and these asserts move
together.
"""

import pytest

from maison730.pnl import NO_BONUS, TIERED_LEAD_BONUS, BonusScheme, Scenario, compute
from maison730.roster import ROSTER_CAPPED, ROSTER_FULL, staff_hours
from maison730.scenarios import SCENARIOS, run_all
from maison730.vat import VatParams, VatStrategy


def test_roster_hours():
    # Policy-compliant late close (03:00): day 25 + late 15 + prep 5.
    assert staff_hours(ROSTER_FULL) == pytest.approx(45.0)
    # VAT-capped variant trims low-density daytime only.
    assert staff_hours(ROSTER_CAPPED) == pytest.approx(39.0)


def test_bonus_scheme_tiers():
    assert TIERED_LEAD_BONUS.amount(10_000) == pytest.approx(500)  # 5% band
    assert TIERED_LEAD_BONUS.amount(20_000) == pytest.approx(750 + 600)
    assert TIERED_LEAD_BONUS.with_ni(20_000) == pytest.approx((750 + 600) * 1.15)
    assert NO_BONUS.amount(50_000) == 0.0
    assert BonusScheme(tiers=((0, 0),)).amount(-5_000) == 0.0


def test_original_models_reproduce():
    r = compute(SCENARIOS["A-day-only"])
    assert r.ebitda == pytest.approx(-3_195, abs=5)  # was "-£1,580" pre-VAT/overheads

    r = compute(SCENARIOS["B-full-four-day"])
    assert r.ebitda == pytest.approx(-2_280, abs=5)  # was "+£7,070"

    r = compute(SCENARIOS["C-surgical-30pct"])
    assert r.wages == pytest.approx(43_732, abs=5)  # 45h roster, £19.16 loaded
    assert r.ebitda == pytest.approx(2_509, abs=5)  # was "+£14,125"

    r = compute(SCENARIOS["C-surgical-26pct"])
    assert r.gross_profit == pytest.approx(77_885, abs=1)
    assert r.ebitda == pytest.approx(6_263, abs=5)  # was "+£18,335" without VAT


def test_morning_pilot_is_not_free_money():
    # Conservative demand (+15k/yr) does NOT cover the added 12 wage-hours:
    # the pilot is marginal-negative until the count clears ~14 orders/day.
    sig = compute(SCENARIOS["R-signature-120k"])
    pilot = compute(SCENARIOS["R-morning-pilot"])
    assert pilot.ebitda == pytest.approx(15_193, abs=5)
    assert pilot.ebitda < sig.ebitda
    assert (sig.ebitda - pilot.ebitda) == pytest.approx(1_529, abs=5)

    # Marginal break-even revenue ~£17.7k/yr = ~15 orders/day at a £6 ticket.
    from maison730.feasibility import break_even

    be_pilot = break_even(SCENARIOS["R-morning-pilot"])
    be_core = break_even(SCENARIOS["R-signature-120k"])
    delta_rev = be_pilot - be_core
    assert 17_000 <= delta_rev <= 18_300
    assert delta_rev / 50 / 4 / 6.0 == pytest.approx(14.7, abs=0.5)


def test_daily_19h_proposition_refuted():
    """7 days x 19.5h: the full-staffing wage bill exceeds demand-capped
    revenue. Kept as a locked refutation, not a planning option."""
    d = compute(SCENARIOS["R-daily-19h"])
    assert d.weekly_hours == pytest.approx(192.5)
    assert d.wages == pytest.approx(184_250, abs=100)
    assert d.ebitda == pytest.approx(-108_093, abs=200)
    assert d.wages > d.revenue  # wage bill exceeds revenue outright
    assert d.rtc_pct < 0


def test_seven_day_expansion_ladder():
    """7-day trading, quantified: mornings affordable, full 19.5h refuted."""
    m7 = compute(SCENARIOS["R-morning-7day"])
    assert m7.weekly_hours == pytest.approx(67.5)
    assert m7.ebitda == pytest.approx(13_623, abs=5)
    mfull = compute(SCENARIOS["R-monwed-full"])
    assert mfull.weekly_hours == pytest.approx(84.0)
    assert mfull.ebitda == pytest.approx(12_767, abs=5)
    # Marginal break-even revenue vs plan of record (docs/13 D-ids)
    from maison730.feasibility import break_even

    base = break_even(SCENARIOS["R-signature-120k"])
    assert break_even(SCENARIOS["R-morning-7day"]) - base == pytest.approx(32_590, abs=60)
    assert break_even(SCENARIOS["R-monwed-full"]) - base == pytest.approx(57_083, abs=60)


def test_refined_set_headlines():
    assert compute(SCENARIOS["R-absorb-115k"]).ebitda == pytest.approx(11_550, abs=5)
    assert compute(SCENARIOS["R-cap-88k"]).ebitda == pytest.approx(9_117, abs=5)
    assert compute(SCENARIOS["R-cap-88k-ea"]).ebitda == pytest.approx(13_073, abs=5)
    assert compute(SCENARIOS["R-reprice-115k"]).ebitda == pytest.approx(18_925, abs=5)
    # PLAN OF RECORD: launch priced for VAT via the signature tier, and a
    # two-role payroll (under-21 day crew = 0% employer NI; senior crew on
    # nights + prep with an age premium).
    sig = compute(SCENARIOS["R-signature-120k"])
    assert sig.ebitda == pytest.approx(16_721, abs=5)
    assert sig.ebitda > compute(SCENARIOS["R-absorb-115k"]).ebitda
    # vs the plan's claimed £27,199 — see docs/08 for the bridge.


def test_stress_and_year_two():
    r = compute(SCENARIOS["R-cap-88k-stress"])
    assert r.ebitda < 0  # -20% revenue with a locked roster loses money

    clip = compute(SCENARIOS["R-midnight-clip"])
    # Licensing floor case: late window clipped to 00:30 (536 GWR precedent)
    # collapses the passive case to near-zero.
    assert clip.ebitda == pytest.approx(1_005, abs=5)
    assert 0 < clip.ebitda < 2_000

    y2 = compute(SCENARIOS["R-cap-88k-ea-y2"])
    y1 = compute(SCENARIOS["R-cap-88k-ea"])
    assert y2.wages > y1.wages  # Apr-2027 NLW drag is real
    assert 1_000 < (y1.ebitda - y2.ebitda) < 2_500


def test_ea_relief_capped_at_ni_due():
    r = compute(SCENARIOS["R-cap-88k-ea"])
    assert 0 < r.ea_relief <= 10_500
    # kiosk NI is well under the £10,500 allowance -> fully wiped
    assert r.ea_relief == pytest.approx(4_197, abs=5)


def test_no_unregistered_scenario_breaks_the_threshold():
    # Lawfulness gate: any NONE-strategy scenario must sit under £90k.
    for name, s in SCENARIOS.items():
        r = compute(s)
        if s.vat.strategy is VatStrategy.NONE:
            assert r.revenue <= 90_000, f"{name} is unlawful (NONE strategy above threshold)"
            assert not r.warnings


def test_vat_warning_fires():
    bad = Scenario(
        name="bad",
        description="x",
        revenue=115_000,
        cogs_pct=0.26,
        base_hourly=15.0,
        hours=45.0,
        vat=VatParams(strategy=VatStrategy.NONE),
        bonus=NO_BONUS,
    )
    r = compute(bad)
    assert r.warnings, "unregistered scenario above £90k must warn"


def test_revenue_density_flagged_range():
    for r in run_all():
        # Every scenario must show its £/staff-hour so ambition is visible.
        assert r.revenue_density > 0
