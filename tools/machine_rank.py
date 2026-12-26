#!/usr/bin/env python3
"""Rank second-hand machines across the December 2026 sample set (#24 expansion).

Scoring: condition-adjusted EV = value_factor / price, where the value
factor bundles condition, warranty/returns, power and feature fit. Every
score is reproducible: run `python3 tools/machine_rank.py` to reprint the
table, or pass --json for machine-readable output.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from maison730 import estate_data  # noqa: E402

KIND = "maison730.machine-samples"
SEED = Path("data/machines.json")

# condition multipliers: what a year of reliable service is worth
CONDITION = {
    "new": 1.00,
    "graded": 0.90,      # graded = dealer-refurbished, usually boxed, some warranty
    "refurb": 0.85,
    "used-tested": 0.75,  # trade dealer, tested, 14-day returns
    "used-once": 0.70,    # consumer, apparently unused
    "used": 0.55,         # private seller, untested/warranty void
    "fair": 0.45,
}
WARRANTY_BONUS = 0.12  # a written parts warranty adds this much value
DELIVERY_BONUS = 0.05  # shippable beats collection-only


def score(sample: dict) -> float:
    cond = CONDITION.get(sample["condition"], 0.5)
    if sample.get("warranty"):
        cond += WARRANTY_BONUS
    if sample.get("shippable"):
        cond += DELIVERY_BONUS
    if sample.get("twin"):
        cond *= 1.10  # twin press is the spec for the menu
    return round(cond / max(sample["price"], 1.0) * 1000, 1)


def rank(klas: str) -> list[dict]:
    rows = []
    for m in estate_data.load(SEED, KIND)["machines"]:
        if m["klass"] != klas or m.get("excluded"):
            continue
        rows.append({**m, "score": score(m)})
    return sorted(rows, key=lambda r: -r["score"])


def table(klas: str) -> str:
    rows = rank(klas)
    lines = [f"{'score':>6}  {'price':>8}  {'cond':<12} {'power':>5}  listing"]
    for r in rows:
        power = f"{r.get('power_kw', 0):.1f}kW" if r.get("power_kw") else "-"
        lines.append(f"{r['score']:>6}  £{r['price']:>7.2f}  {r['condition']:<12} {power:>5}  {r['title'][:58]}")
    return "\n".join(lines)


def main() -> int:
    for klas in ("press", "dispenser"):
        print(f"\n== {klas} ==")
        print(table(klas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
