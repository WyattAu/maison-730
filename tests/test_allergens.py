"""Allergen supplier-lock invariants (docs/26 #125)."""

from __future__ import annotations

import datetime as dt

from maison730 import allergens


def test_the_statutory_list_is_fourteen():
    assert len(allergens.UK_14) == 14


def test_every_hero_ingredient_has_a_sheet_row():
    have = {s["ingredient"] for s in allergens.load()}
    missing = [i for i in allergens.HERO_INGREDIENTS if i not in have]
    assert not missing, f"no allergen sheet row for: {missing}"


def test_a_claimed_sheet_carries_a_future_expiry():
    today = dt.date.today()
    for s in allergens.load():
        if s["on_file"]:
            assert s["expires"], s["ingredient"]
            assert not allergens.expired(s, today), s["ingredient"]


def test_pending_lists_every_uncollected_sheet_today():
    pending = allergens.pending()
    assert len(pending) == len(allergens.load()) - sum(1 for s in allergens.load() if s["on_file"])


def test_status_renders():
    text = allergens.status()
    assert "allergen sheets current" in text
