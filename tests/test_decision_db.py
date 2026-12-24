"""Decision database invariants (docs/15)."""

import pytest

from maison730.decision_db import connect, load_seed, report


@pytest.fixture()
def db(tmp_path):
    conn = connect(tmp_path / "d.db")
    load_seed(conn)
    yield conn
    conn.close()


def test_all_decisions_load(db):
    assert db.execute("SELECT COUNT(*) FROM decisions").fetchone()[0] == 11


def test_every_decision_is_evidence_marked(db):
    rows = db.execute("SELECT id, confidence, probability, evidence FROM decisions").fetchall()
    for i, conf, prob, ev in rows:
        assert conf in ("V", "D", "A"), i
        assert prob, i
        assert ev, i


def test_report_orders_by_absolute_impact(db):
    rows = report(db)
    vals = [abs(r[2]) for r in rows if r[2] is not None]
    assert vals == sorted(vals, reverse=True)


def test_reload_is_idempotent(db):
    before = db.execute("SELECT COUNT(*) FROM decisions").fetchone()[0]
    load_seed(db)
    assert db.execute("SELECT COUNT(*) FROM decisions").fetchone()[0] == before


def test_the_rejected_claim_is_the_biggest_negative(db):
    worst = min(r[2] for r in report(db) if r[2] is not None)
    assert worst == pytest.approx(-19_310, abs=5)


def test_changelog_reports_real_changes_across_git_history(tmp_path):
    import json
    import subprocess

    from maison730.decision_db import KIND, changelog

    def git(*args):
        subprocess.run(
            ["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=tmp_path, check=True, capture_output=True
        )

    git("init", "-q")
    seed = tmp_path / "seed.json"

    def write(ebitda):
        seed.write_text(
            json.dumps(
                {
                    "fmt": "estate.data",
                    "ver": 1,
                    "kind": KIND,
                    "updated_at": "x",
                    "data": {
                        "decisions": [{"id": "D1", "ebitda_impact": ebitda, "ev_impact": None, "status": "pending"}]
                    },
                }
            )
        )
        git("add", "seed.json")
        git("commit", "-q", "-m", str(ebitda))

    write(100.0)
    write(120.0)
    lines = changelog(seed, cwd=tmp_path)
    assert any("100.0 -> 120.0" in line for line in lines)
