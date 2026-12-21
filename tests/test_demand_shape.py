"""Hourly demand-shape invariants (docs/19)."""

import pytest

from maison730.demand_shape import (
    HOURS,
    club_hourly,
    composite,
    gardens_hourly,
    peak_hour,
    subway_hourly,
)


def test_subway_daily_total_anchored():
    assert sum(subway_hourly().values()) == pytest.approx(5_000, rel=1e-9)


def test_subway_peaks_at_commute_hours():
    s = subway_hourly()
    top = max(HOURS, key=lambda h: s[h])
    assert top in (8, 9, 17)


def test_sunday_subway_starts_at_10():
    s = subway_hourly("Sunday")
    assert all(s[h] == 0 for h in range(0, 10))
    assert s[12] > 0


def test_club_only_on_club_nights():
    for day in ("Thu", "Fri", "Sat"):
        c = club_hourly(day)
        assert c[3] > 0 and sum(c.values()) == pytest.approx(550)
    for day in ("Mon", "Tue", "Wed", "Sun"):
        assert sum(club_hourly(day).values()) == 0


def test_club_exit_dominates_3am():
    c = club_hourly("Sat")
    assert c[3] > c[0] and c[3] > c[23]


def test_gardens_zero_before_open_and_after_sunset():
    g = gardens_hourly(12)  # December, sunset ~15:45
    assert all(g[h] == 0 for h in range(0, 7))
    assert all(g[h] == 0 for h in range(16, 24))
    assert g[12] > 0
    june = gardens_hourly(6)
    assert june[21] > 0  # summer evening visits exist


def test_composite_totals_consistent():
    comp = composite("Sat", 6)
    for h in HOURS:
        row = comp[h]
        assert row["total"] == pytest.approx(row["subway"] + row["club"] + row["gardens"], abs=0.11)


def test_three_am_saturday_beats_three_am_tuesday():
    assert composite("Sat", 6)[3]["total"] > composite("Tue", 6)[3]["total"]


def test_peak_hour_reported():
    h, v = peak_hour("Sat", 12)
    assert 0 <= h < 24 and v > 0
