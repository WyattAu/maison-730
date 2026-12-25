"""Jurisdiction-aware unit constants (docs/30 #301).

Turns the verified jurisdiction matrices into model inputs: a chain unit
in Dublin or Berlin inherits that market's VAT treatment on hot takeaway
and its minimum wage floor instead of the UK constants. Only fields the
matrices actually verify are exposed; anything missing raises.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass
from pathlib import Path

from .jurisdictions import SEED as MATRIX_SEED, load as load_matrix

KIND = "maison730.jurisdictions"
SEED = MATRIX_SEED


@dataclass(frozen=True, slots=True)
class Jurisdiction:
    market: str
    name: str
    currency: str
    hot_takeaway_vat: float  # fraction of the price paid to the tax authority
    minimum_wage: float | None  # per hour, in the market currency (None where monthly)
    minimum_wage_note: str
    late_hours_note: str


def _hot_takeaway_rate(m: dict) -> float:
    vat = m["vat"]
    for key in ("hot_takeaway", "hospitality_and_prepared_takeaway", "immediate_takeaway",
                "gst_hot_takeaway", "hot_takeaway_planning", "sales_tax_prepared_food", "gst_hst_prepared_food", "gst_prepared_food_planning",
                "food_and_soft_drinks_horeca", "food"):
        if key in vat:
            return float(vat[key])
    if m["market"] == "GB":
        return float(vat["standard"])
    raise KeyError(f"{m['market']}: no verified hot-takeaway VAT rate")


def _minimum_wage(m: dict) -> float | None:
    emp = m["employment"]
    return emp.get("minimum_wage")


def load_jurisdictions(path: str | Path = SEED) -> dict[str, Jurisdiction]:
    out: dict[str, Jurisdiction] = {}
    for m in load_matrix(path):
        try:
            rate = _hot_takeaway_rate(m)
        except KeyError:
            continue  # unverified market: no invented rate
        out[m["market"]] = Jurisdiction(
            market=m["market"],
            name=m["name"],
            currency=m["currency"],
            hot_takeaway_vat=rate,
            minimum_wage=_minimum_wage(m),
            minimum_wage_note=m["employment"].get("note", ""),
            late_hours_note=m.get("late_hours", {}).get("note", ""),
        )
    return out


CACHED = load_jurisdictions()  # refresh this module-level cache by re-importing


def jurisdiction(market: str = "GB") -> Jurisdiction:
    try:
        return CACHED[market]
    except KeyError:
        raise ValueError(f"unknown or unverified market: {market}") from None
