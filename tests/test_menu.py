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


def test_throughput_ranking_invariants():
    """At a queue the box earns per staff-minute: retail dominates, V60
    destroys throughput. This drives attach order and late-menu rules."""
    from maison730.menu import THROUGHPUT_SECONDS, gp_per_minute

    assert set(THROUGHPUT_SECONDS) == {s.name for s in MENU}  # every SKU timed

    by_name = {s.name: gp_per_minute(s) for s in MENU}
    assert by_name["Botanics Gift Tin (3-bar/dipped bites)"] == max(by_name.values())
    assert by_name["Single-Origin V60 (day only)"] == min(by_name.values())
    # the classic chaud out-earns the croque per minute (20s vs 45s)
    assert by_name["No. 730 Chocolat Chaud (55% dark-milk)"] > by_name["Croque Monsieur"]
    # retail/impulse: every one beats every hot food item
    retail = [v for k, v in by_name.items() if "Baklava" in k or "Bar" in k or "Tin" in k]
    food = [v for k, v in by_name.items() if "Croque" in k or "Brioche" in k]
    assert min(retail) > max(food)
