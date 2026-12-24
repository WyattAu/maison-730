#!/usr/bin/env python3
"""Weather-yield backtest (#59): a year of Glasgow weather through the curve.

Fetches hourly temperature and precipitation for Glasgow from the
Open-Meteo archive (no key needed), collapses to daily means, applies
`demand_shape.weather_multiplier`, and writes the multiplier distribution
as estate.data. The curve itself stays A-15 until live sales validate it.
"""

from __future__ import annotations

import datetime as dt
import json
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from maison730 import estate_data  # noqa: E402
from maison730.demand_shape import weather_stats  # noqa: E402

LAT, LON = 55.8715, -4.2886  # 730 Great Western Road
OUT = Path("data/weather-backtest.json")


def fetch_daily(start: dt.date, end: dt.date) -> list[tuple[float, float]]:
    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={LAT}&longitude={LON}&start_date={start}&end_date={end}"
        "&hourly=temperature_2m,precipitation&timezone=Europe%2FLondon"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "maison730-weather/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:  # noqa: S310 (fixed public API)
        payload = json.loads(r.read())
    hourly = payload["hourly"]
    temps: dict[str, list[float]] = defaultdict(list)
    rain: dict[str, float] = defaultdict(float)
    for when, temp, precip in zip(hourly["time"], hourly["temperature_2m"], hourly["precipitation"], strict=True):
        day = when[:10]
        if temp is not None:
            temps[day].append(float(temp))
        rain[day] += float(precip or 0.0)
    return [(sum(v) / len(v), rain[d]) for d, v in sorted(temps.items())]


def main() -> int:
    end = dt.date.today() - dt.timedelta(days=1)
    start = end - dt.timedelta(days=364)
    daily = fetch_daily(start, end)
    stats = weather_stats(daily)
    estate_data.save(OUT, "maison730.weather_backtest", {
        "window": [str(start), str(end)],
        "days": len(daily),
        "stats": {k: round(v, 4) for k, v in stats.items()},
    })
    print(f"{len(daily)} days {start}..{end}: " + ", ".join(f"{k} {v:.3f}" for k, v in stats.items()))
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
