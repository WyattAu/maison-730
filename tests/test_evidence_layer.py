"""Evidence layer invariants (90) and the number-lint ratchet (91)."""

from __future__ import annotations

import json
from pathlib import Path

from maison730 import number_lint
from maison730.supplier_db import connect, load_seed


def test_every_decision_seed_row_is_classified():
    raw = json.loads(Path("data/decisions.seed.json").read_text())
    for d in raw["data"]["decisions"]:
        assert d["confidence"] in ("V", "D", "A"), d["id"]
        assert d["evidence"], d["id"]


def test_every_price_row_in_the_supplier_db_has_evidence(tmp_path):
    conn = connect(tmp_path / "s.db")
    load_seed(conn)
    for table in ("quotes", "comparables"):
        rows = [r[0] for r in conn.execute(f"SELECT evidence FROM {table}")]
        assert rows, table
        assert all(rows), f"{table}: a price without evidence"
    conn.close()


def test_every_machine_sample_cites_its_source():
    data = json.loads(Path("data/machines.json").read_text())["data"]
    for m in data["machines"]:
        assert m["source"], m["title"]
        assert m["price"] > 0
        assert m["klass"] in ("press", "dispenser"), m["klass"]


def test_number_lint_does_not_regress():
    """The orphan count per file may shrink, never grow (docs/24 #91)."""
    base = number_lint.baseline()
    assert base, "baseline missing: run python -m maison730.number_lint baseline"
    current = {k: len(v) for k, v in number_lint.orphans().items()}
    regressions = {p: (base.get(p, 0), n) for p, n in current.items() if n > base.get(p, 0)}
    assert not regressions, f"new unregistered figures (baseline -> now): {regressions}"
