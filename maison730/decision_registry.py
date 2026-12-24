"""Executable decision registry (docs/24 #89).

A decision is code, not a row: @decision registers its metadata together
with a compute() that reproduces its impact from the model. decision_db
seeds from this registry, and the test suite asserts the stored snapshot
and the computed values agree - so the database cannot disagree with the
model, and a decision cannot exist in code without appearing in the DB.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Impact:
    """What a decision moves: annual EBITDA, and EV where a distribution exists."""

    ebitda: float | None
    ev: float | None = None


@dataclass(frozen=True, slots=True)
class Entry:
    id: str
    title: str
    status: str
    confidence: str
    probability: str
    evidence: str
    note: str
    compute: Callable[[], Impact] = field(compare=False)


REGISTRY: dict[str, Entry] = {}


def decision(*, id: str, title: str, status: str, confidence: str, probability: str, evidence: str, note: str):
    """Register a decision and its impact computation."""

    def wrap(fn: Callable[[], Impact]) -> Callable[[], Impact]:
        REGISTRY[id] = Entry(
            id=id,
            title=title,
            status=status,
            confidence=confidence,
            probability=probability,
            evidence=evidence,
            note=note,
            compute=fn,
        )
        return fn

    return wrap


def rows() -> list[dict]:
    """The rows the decision database stores (impacts computed live)."""
    out = []
    for e in REGISTRY.values():
        impact = e.compute()
        out.append(
            {
                "id": e.id,
                "title": e.title,
                "status": e.status,
                "ebitda_impact": impact.ebitda,
                "ev_impact": impact.ev,
                "probability": e.probability,
                "confidence": e.confidence,
                "evidence": e.evidence,
                "note": e.note,
            }
        )
    return out
