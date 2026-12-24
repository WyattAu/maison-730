"""Supplier database invariants (docs/22)."""

import pytest

from maison730.supplier_db import (
    SEED_PATH,
    connect,
    load_seed,
    open_targets,
    report,
    score_all,
)


@pytest.fixture()
def db(tmp_path):
    conn = connect(tmp_path / "suppliers.db")
    load_seed(conn)
    score_all(conn)
    yield conn
    conn.close()


def test_seed_loads(db):
    n = db.execute("SELECT COUNT(*) FROM suppliers").fetchone()[0]
    q = db.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]
    assert n == 31
    assert q == 36


def test_reload_is_idempotent(db):
    before = db.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]
    load_seed(db)  # quotes dedupe on (supplier, product, url)
    after = db.execute("SELECT COUNT(*) FROM quotes").fetchone()[0]
    assert before == after


def test_every_quote_is_evidence_marked(db):
    rows = db.execute("SELECT DISTINCT evidence FROM quotes").fetchall()
    assert {r[0] for r in rows} <= {"V", "D", "A"}


def test_scores_cover_every_quoted_category(db):
    cats = {r[0] for r in db.execute("SELECT DISTINCT category FROM quotes")}
    scored = {r[0] for r in db.execute("SELECT DISTINCT category FROM scores")}
    assert cats == scored


def test_report_orders_by_ev(db):
    rows = report(db)
    by_cat: dict[str, list[float]] = {}
    for cat, _name, ev, _n, _cheapest in rows:
        by_cat.setdefault(cat, []).append(ev)
    for evs in by_cat.values():
        assert evs == sorted(evs, reverse=True)


def test_cheapest_is_per_category(db):
    rows = {(c, n): ch for c, n, ev, s, ch in report(db)}
    # Brakes sells bread, cheese, oat and water: each row shows its own category's min
    assert rows[("water", "Brakes")] == pytest.approx(0.40)
    assert rows[("bread", "Brakes")] == pytest.approx(4.50)
    assert rows[("cheese", "Brakes")] == pytest.approx(15.80)


def test_sample_sizes_reported(db):
    samples = dict(
        db.execute(
            "SELECT s.name, MAX(sc.sample) FROM scores sc JOIN suppliers s ON s.id = sc.supplier_id GROUP BY s.name"
        ).fetchall()
    )
    assert samples["Brakes"] >= 2  # multiple quotes aggregated across categories


def test_open_targets(db):
    targets = open_targets(db)
    assert len(targets) == 15
    assert any("microbial-rennet" in t for _, t, _ in targets)
