"""Jurisdiction matrix invariants (docs/30 #266-#268)."""

import pytest

from maison730.jurisdictions import SECTIONS, gaps, load, matrix


def test_the_uk_is_verified_and_complete():
    uk = next(m for m in load() if m["market"] == "GB")
    assert uk["status"] == "verified"
    for s in SECTIONS:
        assert uk[s], s
    assert uk["allergens"]["statutory_list"] == 14
    assert uk["vat"]["standard"] == 0.20


def test_no_market_is_half_verified():
    for m in load():
        if m["status"] == "verified":
            assert all(m.get(s) for s in SECTIONS), m["market"]
            assert m.get("source"), m["market"]


def test_unresearched_markets_are_explicit_gaps():
    todo = {g.split(":")[0] for g in gaps()}
    assert "GB" not in todo
    assert len(todo) >= 3  # US/CA/AU remain unresearched


def test_matrix_renders_every_market():
    text = matrix()
    for m in load():
        assert m["market"] in text


def test_jurisdiction_constants_expose_verified_markets():
    from maison730.jurisdiction_constants import jurisdiction

    gb = jurisdiction("GB")
    assert gb.currency == "GBP"
    assert gb.hot_takeaway_vat == 0.20
    assert gb.minimum_wage == 12.71

    ie = jurisdiction("IE")
    assert ie.hot_takeaway_vat == 0.09
    assert ie.currency == "EUR"

    de = jurisdiction("DE")
    assert de.hot_takeaway_vat == 0.07

    fr = jurisdiction("FR")
    assert fr.hot_takeaway_vat == 0.10

    with pytest.raises(ValueError):
        jurisdiction("XX")


def test_every_verified_market_has_a_usable_rate():
    from maison730.jurisdiction_constants import CACHED

    verified = {k: v for k, v in CACHED.items() if k in ("GB", "IE", "DE", "NL", "FR", "ES")}
    assert len(verified) == 6
    for m in verified.values():
        assert 0 <= m.hot_takeaway_vat <= 0.30
        assert m.late_hours_note
