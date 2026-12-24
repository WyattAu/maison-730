"""Jurisdiction matrix invariants (docs/30 #266-#268)."""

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
