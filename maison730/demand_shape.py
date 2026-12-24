"""Hourly demand-shape composer.

No public source publishes hourly footfall at this corner. This module
composes the available surfaces into an explicit hourly estimate, each
component tagged with its evidence state:

  * subway    Hillhead entries: ~5,000/day (V-9, anchored annual total),
              hourly SHAPE assumed from the SPT service table (6-min
              headways before 08:00, 4-min 08:00-10:00 and 16:00-19:00)
              and a standard commute profile. Sunday: no service before
              10:00 (V-9). Calibrate: Google Popular Times for Hillhead
              station, or UBDC CCTV counts.
  * club      Oran Mor: One Mor Thu 23:00-03:00, Fri/Sat 22:30-03:00
              (V-11). Exit burst concentrated 02:45-03:15.
  * gardens   Botanic Gardens: 400k visits/yr (V-10), open 07:00-dusk,
              daylight-gated, noon hump.

Everything returns per-hour ESTIMATES (people passing), never claimed
as counts. The kiosk POS is the ground truth after launch; the
calibration pipeline (docs/18) is the bridge.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

HOURS = tuple(range(24))

# Weekday subway boarding shape (relative weights). Peak 08-09 and 17-18.
SUBWAY_WEEKDAY: dict[int, float] = {
    6: 1.0,
    7: 3.0,
    8: 8.0,
    9: 7.0,
    10: 4.0,
    11: 4.0,
    12: 5.0,
    13: 5.0,
    14: 5.0,
    15: 6.0,
    16: 8.0,
    17: 9.0,
    18: 7.0,
    19: 4.0,
    20: 3.0,
    21: 2.5,
    22: 2.0,
    23: 1.5,
}
# Sunday: service 10:00-18:12 only (V-9), flatter leisure shape.
SUBWAY_SUNDAY: dict[int, float] = {
    10: 2.0,
    11: 4.0,
    12: 5.0,
    13: 5.0,
    14: 4.0,
    15: 4.0,
    16: 4.0,
    17: 3.0,
    18: 2.0,
}

SUBWAY_DAILY = 5_000.0  # Hillhead entries/day (1.83M/yr, V-9)
CLUB_CAPACITY = 550.0  # One Mor cap incl. bar spillover (V-11)
GARDENS_DAILY = 400_000 / 365
CLUB_NIGHTS = ("Thu", "Fri", "Sat")

# Monthly daylight hours (sunset hour, rough; V: timeanddate) for gating
SUNSET_BY_MONTH = {
    1: 16.5,
    2: 17.5,
    3: 18.5,
    4: 20.5,
    5: 21.5,
    6: 22.0,
    7: 22.0,
    8: 21.0,
    9: 19.5,
    10: 18.5,
    11: 16.5,
    12: 15.75,
}


def _normalise(shape: dict[int, float]) -> dict[int, float]:
    total = sum(shape.values())
    return {h: w / total for h, w in shape.items()}


def subway_hourly(day: str = "weekday", entries: float = SUBWAY_DAILY) -> dict[int, float]:
    """Entries per hour. Sunday gets its own curtailed shape."""
    shape = SUBWAY_SUNDAY if day == "Sunday" else SUBWAY_WEEKDAY
    norm = _normalise(shape)
    return {h: norm.get(h, 0.0) * entries for h in HOURS}


def club_hourly(day: str = "Fri", capacity: float = CLUB_CAPACITY) -> dict[int, float]:
    """People passing the box per hour. Arrivals 22:00-01:00 (25%),
    exit burst 02:45-03:15 (75%), zero on non-club nights."""
    out = {h: 0.0 for h in HOURS}
    if day not in CLUB_NIGHTS:
        return out
    open_hour = 23 if day == "Thu" else 22
    arrivals = capacity * 0.25
    slots = list(range(open_hour, 24)) + [0, 1]  # wrap past midnight to ~01:00
    for h in slots:
        out[h] += arrivals / len(slots)
    exits = capacity * 0.75
    out[2] += exits * 0.25  # 02:45-03:00 inside hour 2
    out[3] += exits * 0.75  # 03:00-03:15 inside hour 3
    return out


def gardens_hourly(month: int = 6, visits: float = GARDENS_DAILY) -> dict[int, float]:
    """Visits per hour, 07:00 to sunset, noon hump."""
    out = {h: 0.0 for h in HOURS}
    sunset = SUNSET_BY_MONTH[month]
    span = sunset - 7
    if span <= 0:
        return out
    weights = {h: 1.0 + 0.6 * max(0.0, 1 - abs(h - 13) / 6) for h in range(7, int(sunset) + 1)}
    norm = _normalise(weights)
    for h, w in norm.items():
        out[h] += w * visits
    return out


def composite(day: str = "Sat", month: int = 6) -> dict[int, dict[str, float]]:
    """Hourly estimate per component plus total, for one representative day."""
    sub = subway_hourly("Sunday" if day == "Sunday" else "weekday")
    club = club_hourly(day)
    gar = gardens_hourly(month)
    return {
        h: {
            "subway": round(sub[h], 1),
            "club": round(club[h], 1),
            "gardens": round(gar[h], 1),
            "total": round(sub[h] + club[h] + gar[h], 1),
        }
        for h in HOURS
    }


def peak_hour(day: str = "Sat", month: int = 6) -> tuple[int, float]:
    comp = composite(day, month)
    h = max(HOURS, key=lambda x: comp[x]["total"])
    return h, comp[h]["total"]

# ---- weather (#59): an A-marked planning curve, backtested in tools/weather_backtest.py


def weather_multiplier(mean_temp_c: float, rain_mm: float = 0.0) -> float:
    """Demand multiplier for a day's weather (A-15).

    Cold lifts hot-drink demand and heavy rain dents footfall, within
    caps. The curve is a planning shape only: it is upgraded by the
    sales-vs-weather validation in docs/32 #209, not by more opinion.
    """
    m = 1.0 + 0.025 * (8.0 - mean_temp_c)
    if rain_mm > 5.0:
        m -= 0.08
    return min(1.3, max(0.7, m))


def weather_stats(daily: list[tuple[float, float]]) -> dict[str, float]:
    """Distribution of daily multipliers from (mean temp C, rain mm) days."""
    mults = sorted(weather_multiplier(temp, rain) for temp, rain in daily)
    if not mults:
        return {"mean": 0.0, "p10": 0.0, "p50": 0.0, "p90": 0.0, "min": 0.0, "max": 0.0}

    def pct(q: float) -> float:
        return mults[min(len(mults) - 1, max(0, round(q * (len(mults) - 1))))]

    return {
        "mean": sum(mults) / len(mults),
        "p10": pct(0.10),
        "p50": pct(0.50),
        "p90": pct(0.90),
        "min": mults[0],
        "max": mults[-1],
    }

# ---- university calendar (#60): term overlay from the session dates ----

CALENDAR_PATH = Path("data/university-calendar.seed.json")
CALENDAR_KIND = "maison730.university_calendar"
SUMMER_FACTOR = 0.4  # A-marked: outside the published session, students are mostly away


def load_calendar(path: str | Path = CALENDAR_PATH) -> list[dict]:
    from . import estate_data

    return estate_data.load(path, CALENDAR_KIND)["periods"]


def academic_factor(day: dt.date, periods: list[dict] | None = None) -> float:
    """1.0 in teaching, 0.85 in exams, 0.55 in vacations, 0.4 in summer.

    Later periods in the seed win on overlap (welcome weeks after vacation).
    Factors are A-marked planning values pending the sales validation.
    """
    factor = SUMMER_FACTOR
    for period in periods if periods is not None else load_calendar():
        if dt.date.fromisoformat(period["start"]) <= day <= dt.date.fromisoformat(period["end"]):
            factor = float(period["factor"])
    return factor
