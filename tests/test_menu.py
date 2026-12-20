"""Menu and unit-economics invariants."""

from maison730.menu import (
    MENU,
    REVENUE_MIX,
    VatClass,
    blended_cogs,
    sku_margin,
    vatable_revenue_share,
)


def test_revenue_mix_sums_to_one():
    assert abs(sum(REVENUE_MIX.values()) - 1.0) < 1e-9


def test_blended_cogs_range():
    # Theoretical mix lands ~24-25%; plan's "23.7%" was mix-optimistic.
    b = blended_cogs()
    assert 0.22 <= b <= 0.26
    assert blended_cogs(with_waste=True) - b >= 0.01  # waste buffer applied


def test_vatable_share():
    # 82% of gross revenue is standard-rated: the driver of the VAT drag.
    assert abs(vatable_revenue_share() - 0.82) < 1e-9


def test_sku_gp_spots():
    by_name = {s.name: s for s in MENU}
    chaud = by_name["No. 730 Chocolat Chaud (55% dark-milk)"]
    tin = by_name["Botanics Gift Tin (3-bar/dipped bites)"]
    assert abs(sku_margin(chaud) - 0.829) < 0.01   # 83%
    assert abs(sku_margin(tin) - 0.60) < 0.005     # 60%


def test_water_and_baklava_are_zero_rated():
    by_name = {s.name: s for s in MENU}
    assert by_name["Chilled Canned Water (still/sparkling)"].vat is VatClass.ZERO
    assert by_name["Pistachio Baklava Duo (2 pcs)"].vat is VatClass.ZERO
