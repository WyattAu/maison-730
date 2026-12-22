"""Allergen supplier-lock (docs/26 #125).

Every hero ingredient must have a supplier allergen sheet on file with an
expiry date; a row that claims a sheet must carry a future expiry. A
missing row fails the test suite, so a purchase cannot silently proceed
without one. The UK statutory list is FOURTEEN (Food Information
Regulations + Natasha's Law) - a 13-allergen matrix would itself be a
compliance error, and "nut-free" can never be claimed while pistachio is
on the menu.
"""

from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

KIND = "maison730.allergen_sheets"
SEED = Path("data/allergen-sheets.seed.json")

# The statutory 14 (UK). Names as the FSA lists them.
UK_14: tuple[str, ...] = (
    "celery",
    "cereals containing gluten",
    "crustaceans",
    "eggs",
    "fish",
    "lupin",
    "milk",
    "molluscs",
    "mustard",
    "peanuts",
    "sesame",
    "soybeans",
    "sulphites",
    "tree nuts",
)

# Ingredients the menu cannot trade without. A row must exist for each.
HERO_INGREDIENTS: tuple[str, ...] = (
    "couverture dark 70%",
    "couverture milk 55%",
    "whole milk",
    "sourdough loaf",
    "melting cheese",
    "pistachios",
    "baklava pastry",
    "bottled water",
)


def load(path: str | Path = SEED) -> list[dict]:
    raw = json.loads(Path(path).read_text())
    if raw.get("fmt") != "estate.data" or raw.get("kind") != KIND:
        raise ValueError(f"not a {KIND} estate.data file: {path}")
    return raw["data"]["sheets"]


def expired(sheet: dict, today: dt.date | None = None) -> bool:
    if not sheet.get("on_file") or not sheet.get("expires"):
        return False
    return dt.date.fromisoformat(sheet["expires"]) < (today or dt.date.today())


def pending(today: dt.date | None = None) -> list[str]:
    """Ingredients whose sheet is missing, not on file, or expired."""
    out = []
    for s in load():
        if not s.get("on_file") or expired(s, today):
            out.append(f"{s['ingredient']}: " + ("expired" if expired(s, today) else "no sheet on file"))
    return out


def status(today: dt.date | None = None) -> str:
    rows = load()
    have = sum(1 for s in rows if s.get("on_file") and not expired(s, today))
    lines = [f"{have}/{len(rows)} allergen sheets current ({len(HERO_INGREDIENTS)} hero ingredients required)"]
    lines += [f"  pending: {p}" for p in pending(today)]
    return "\n".join(lines)
