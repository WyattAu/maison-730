"""Market-anchored pricing invariants (docs/03)."""

import pytest

from maison730.menu import MENU
from maison730.supplier_db import (
    SEED_PATH,
    SKU_COMPARABLE,
    connect,
    load_seed,
    percentile,
    price_position,
    pricing_report,
)


@pytest.fixture()
def db(tmp_path):
    conn = connect(tmp_path / "s.db")
    load_seed(conn)
    yield conn
    conn.close()


def test_percentile_math():
    vals = [1.0, 2.0, 3.0, 4.0]
    assert percentile(vals, 0.5) == 0.0
    assert percentile(vals, 2.0) == 0.5
    assert percentile(vals, 99.0) == 1.0
    with pytest.raises(ValueError):
        percentile([], 1.0)


def test_every_priced_sku_has_a_market_band():
    """A SKU without a comparable band is a pricing guess: forbidden."""
    priced = {s.name for s in MENU}
    assert set(SKU_COMPARABLE) <= priced  # no band for a non-existent SKU
    unmapped = {n for n in priced if n not in SKU_COMPARABLE
                and "Tasting Bar" not in n and "Gift Tin" not in n
                and "Water" not in n}
    assert not unmapped, f"priced SKUs without market anchors: {unmapped}"


def test_price_positions_are_bounded_and_ordered(db):
    menu = {s.name: s.price for s in MENU if s.name in SKU_COMPARABLE}
    rows = pricing_report(db, menu)
    assert len(rows) == len(menu)
    for r in rows:
        assert 0.0 <= r["percentile"] <= 1.0
        assert r["min"] <= r["median"] <= r["max"]
        assert r["n"] >= 2  # a one-point band is an anecdote


def test_known_positions(db):
    # market-anchored (not raw) pricing: these positions are the evidence
    chaud = price_position(db, "No. 730 Chocolat Chaud (55% dark-milk)", 4.80)
    assert chaud["percentile"] == 0.0     # cheaper than every comparable
    sig = price_position(db, "No. 730 Signature Chaud (torched mallow + pistachio)", 6.50)
    assert 0.4 <= sig["percentile"] <= 0.8
    croque = price_position(db, "Truffle Alpine Croque", 9.00)
    assert croque["percentile"] >= 0.5
