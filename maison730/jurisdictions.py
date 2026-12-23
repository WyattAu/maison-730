"""Jurisdiction matrices for replication (docs/30 #266, #267, #268).

One data-driven table per market: sales tax, the statutory allergen list,
employment floors, late-hours policy and franchise law. A market is
either VERIFIED (every field filled, with a source) or TODO - and the
test suite refuses a half-filled "verified" entry, so a rate is never
invented to look complete.

Only GB is verified, from this repo's own work. Filling the others is a
research task (each needs a primary source), not a code change.
"""

from __future__ import annotations

import json
from pathlib import Path

KIND = "maison730.jurisdictions"
SEED = Path("data/jurisdictions.seed.json")

SECTIONS = ("vat", "allergens", "employment", "late_hours", "franchise")


def load(path: str | Path = SEED) -> list[dict]:
    raw = json.loads(Path(path).read_text())
    if raw.get("fmt") != "estate.data" or raw.get("kind") != KIND:
        raise ValueError(f"not a {KIND} estate.data file: {path}")
    return raw["data"]["markets"]


def gaps(rows: list[dict] | None = None) -> list[str]:
    """Markets whose matrix is incomplete (status todo or an empty section)."""
    out = []
    for m in rows or load():
        missing = [s for s in SECTIONS if not m.get(s)]
        if m["status"] != "verified" or missing:
            out.append(f"{m['market']}: " + (", ".join(missing) if missing else "status " + m["status"]))
    return out


def matrix() -> str:
    header = f"{'mkt':<4} {'status':<9} {'ccy':<4} " + " ".join(f"{s:<10}" for s in SECTIONS)
    lines = [header, "-" * len(header)]
    for m in load():
        cells = " ".join(f"{'ok' if m.get(s) else 'TODO':<10}" for s in SECTIONS)
        lines.append(f"{m['market']:<4} {m['status']:<9} {m['currency']:<4} {cells}")
    return "\n".join(lines)
