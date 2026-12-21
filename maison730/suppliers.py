"""Supplier EV scoring.

Choosing "the cheapest" supplier is a local optimum: it ignores quality
(a bad couverture burns a whole SKU), reliability (a missed delivery
kills a trading night) and working capital (a large MOQ locks cash in a
seasonal business). Each quote is scored on a weighted composite so the
shortlist is ranked on expected value, not unit price.

Every Quote carries an evidence marker (V/D/A, docs/13): a quote with
A-level evidence is a placeholder until a real price is fetched.

Weights are planning assumptions (A) recorded in docs/22.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Quote:
    supplier: str
    category: str
    unit_cost: float              # £ per unit/kg/can
    quality: float                # 0-5, spec/sensory quality
    reliability: float            # 0-1, fill rate / service level
    min_order_value: float        # £ locked per order
    lead_days: int
    evidence: str = "A"           # V | D | A (docs/13)
    url: str = ""

    def validate(self) -> None:
        if self.unit_cost <= 0:
            raise ValueError(f"{self.supplier}: unit_cost must be positive")
        if not 0 <= self.quality <= 5:
            raise ValueError(f"{self.supplier}: quality outside 0-5")
        if not 0 <= self.reliability <= 1:
            raise ValueError(f"{self.supplier}: reliability outside 0-1")
        if self.evidence not in ("V", "D", "A"):
            raise ValueError(f"{self.supplier}: unclassified evidence")


@dataclass(frozen=True)
class Weights:
    price: float = 0.50
    quality: float = 0.30
    reliability: float = 0.15
    capital: float = 0.05

    def total(self) -> float:
        return self.price + self.quality + self.reliability + self.capital


DEFAULT_WEIGHTS = Weights()


def ev_score(
    q: Quote,
    *,
    reference_cost: float | None = None,
    reference_mo: float | None = None,
    weights: Weights = DEFAULT_WEIGHTS,
) -> float:
    """Weighted EV score, higher is better. Price and capital are
    normalised against the best-in-category references (or itself)."""
    q.validate()
    ref_cost = reference_cost or q.unit_cost
    ref_mo = reference_mo or max(q.min_order_value, 1.0)
    price_score = ref_cost / q.unit_cost                       # 1.0 at reference
    qual_score = q.quality / 5.0
    rel_score = q.reliability
    cap_score = ref_mo / max(q.min_order_value, 1.0)           # small MOQ wins
    w = weights
    return (
        w.price * price_score
        + w.quality * qual_score
        + w.reliability * rel_score
        + w.capital * cap_score
    )


def rank(quotes: list[Quote], weights: Weights = DEFAULT_WEIGHTS) -> list[tuple[Quote, float]]:
    """Best-EV first. References are the best price / smallest MOQ in the set."""
    if not quotes:
        return []
    ref_cost = min(q.unit_cost for q in quotes)
    ref_mo = min(q.min_order_value for q in quotes)
    scored = [
        (q, ev_score(q, reference_cost=ref_cost, reference_mo=ref_mo, weights=weights))
        for q in quotes
    ]
    scored.sort(key=lambda t: (-t[1], t[0].supplier))
    return scored
