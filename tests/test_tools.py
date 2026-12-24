"""Watcher, filings-summary and weather tools (docs/32 #56 #57 #58 #59 #106 #307)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from maison730.demand_shape import weather_multiplier, weather_stats


def test_weather_curve_shape():
    assert weather_multiplier(8.0) == 1.0
    assert weather_multiplier(-2.0) > weather_multiplier(8.0) > weather_multiplier(20.0)
    assert weather_multiplier(8.0, rain_mm=12.0) < weather_multiplier(8.0)
    assert weather_multiplier(-30.0) == 1.3  # capped
    assert weather_multiplier(40.0) == 0.7  # capped


def test_weather_stats_on_synthetic_year():
    daily = [(8.0, 0.0)] * 364 + [(-2.0, 0.0)]
    stats = weather_stats(daily)
    assert stats["p50"] == 1.0
    assert stats["max"] > stats["p50"] >= stats["min"]


def test_watch_tool_detects_change(tmp_path):
    page = tmp_path / "page.html"
    page.write_text("v1")
    urls = tmp_path / "urls.txt"
    urls.write_text(page.as_uri() + "\n")
    state = tmp_path / "state.json"

    def run_watch() -> str:
        res = subprocess.run(
            [sys.executable, "tools/watch.py", str(urls), str(state)],
            capture_output=True, text=True, check=True,
        )
        return res.stdout

    assert run_watch().startswith("new ")
    assert run_watch().startswith("same ")
    page.write_text("v2")
    assert run_watch().startswith("CHANGED ")


def test_ch_watch_summarises_committed_filings(tmp_path):
    out = tmp_path / "summary.json"
    res = subprocess.run(
        [sys.executable, "tools/ch_watch.py", "data/raw", "--out", str(out)],
        capture_output=True, text=True, check=True,
    )
    assert "cottonrake" in res.stdout.lower()
    assert out.exists()


def test_academic_factor_follows_the_session():
    import datetime as dt

    from maison730.demand_shape import academic_factor

    assert academic_factor(dt.date(2026, 10, 15)) == 1.0  # teaching
    assert academic_factor(dt.date(2026, 12, 10)) == 0.85  # exams
    assert academic_factor(dt.date(2026, 12, 28)) == 0.55  # winter vacation
    assert academic_factor(dt.date(2027, 1, 7)) == 1.0  # welcome week wins
    assert academic_factor(dt.date(2027, 4, 1)) == 0.55  # spring vacation
    assert academic_factor(dt.date(2027, 7, 15)) == 0.4  # summer
