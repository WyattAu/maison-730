"""Decision registry invariants (docs/24 #89): code and database agree."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from maison730 import decisions  # noqa: F401  (registers the entries)
from maison730.decision_db import connect, load_seed
from maison730.decision_registry import REGISTRY, rows

SEED = json.loads(Path("data/decisions.seed.json").read_text())["data"]["decisions"]
TEXT = ("title", "status", "confidence", "probability", "evidence", "note")


def _rows_by_id() -> dict[str, dict]:
    return {r["id"]: r for r in rows()}


def test_registry_covers_every_seed_row():
    assert {e["id"] for e in SEED} == set(REGISTRY)


def test_metadata_matches_the_snapshot():
    live = _rows_by_id()
    for snap in SEED:
        for key in TEXT:
            assert live[snap["id"]][key] == snap[key], (snap["id"], key)


@pytest.mark.parametrize("field", ["ebitda_impact", "ev_impact"])
def test_computed_impacts_match_the_snapshot(field):
    live = _rows_by_id()
    for snap in SEED:
        want, got = snap[field], live[snap["id"]][field]
        if want is None:
            assert got is None, snap["id"]
        else:
            assert got == pytest.approx(want, abs=5), (snap["id"], got, want)


def test_db_from_code_equals_db_from_snapshot(tmp_path):
    q = (
        "SELECT id, title, status, ebitda_impact, ev_impact, probability, "
        "confidence, evidence, note FROM decisions ORDER BY id"
    )
    from_code = connect(tmp_path / "a.db")
    load_seed(from_code)
    from_snap = connect(tmp_path / "b.db")
    load_seed(from_snap, "data/decisions.seed.json")
    for a, b in zip(from_code.execute(q), from_snap.execute(q), strict=True):
        assert a[0] == b[0]
        for i in (1, 2, 5, 6, 7, 8):
            assert a[i] == b[i], (a[0], i)
        for i in (3, 4):
            if b[i] is None:
                assert a[i] is None, (a[0], i)
            else:
                assert a[i] == pytest.approx(b[i], abs=5), (a[0], i)
