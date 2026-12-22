"""Decision database: every decision quantified, queryable, auditable.

Each decision row carries its status (decided / pending / gated / rejected /
exogenous), the EBITDA impact computed by the model, the EV delta where a
probability distribution exists, the probability statement, and the
evidence pointer. Seeded from the executable registry (decisions.py); the
estate.data snapshot data/decisions.seed.json is compared against it by the
test suite. decisions.db is git-ignored.

Usage:
    python -m maison730.decision_db report   # sorted by EBITDA impact
"""

from __future__ import annotations

import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

KIND = "maison730.decisions"
DB_PATH = Path("data/decisions.db")
SEED_PATH = Path("data/decisions.seed.json")

SCHEMA = """
CREATE TABLE IF NOT EXISTS decisions (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    status TEXT NOT NULL,
    ebitda_impact REAL,
    ev_impact REAL,
    probability TEXT NOT NULL,
    confidence TEXT NOT NULL CHECK (confidence IN ('V','D','A')),
    evidence TEXT NOT NULL,
    note TEXT
);
"""


def connect(path: str | Path = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(str(path))
    conn.executescript(SCHEMA)
    return conn


def load_seed(conn: sqlite3.Connection, seed_path: str | Path | None = None) -> int:
    """Seed the database. Default: the executable registry (decisions.py);
    pass seed_path to load the stored snapshot instead (compared in tests)."""
    if seed_path is None:
        from . import decisions  # noqa: F401  (registration side effect)
        from .decision_registry import rows

        records = rows()
    else:
        raw = json.loads(Path(seed_path).read_text())
        if raw.get("fmt") != "estate.data" or raw.get("kind") != KIND:
            raise ValueError(f"not a {KIND} estate.data file: {seed_path}")
        records = raw["data"]["decisions"]
    n = 0
    for d in records:
        conn.execute(
            "INSERT INTO decisions (id, title, status, ebitda_impact, ev_impact, probability, confidence, evidence, note) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) "
            "ON CONFLICT(id) DO UPDATE SET title=excluded.title, status=excluded.status, "
            "ebitda_impact=excluded.ebitda_impact, ev_impact=excluded.ev_impact, "
            "probability=excluded.probability, confidence=excluded.confidence, "
            "evidence=excluded.evidence, note=excluded.note",
            (
                d["id"],
                d["title"],
                d["status"],
                d.get("ebitda_impact"),
                d.get("ev_impact"),
                d["probability"],
                d["confidence"],
                d["evidence"],
                d.get("note"),
            ),
        )
        n += 1
    conn.commit()
    return n


def changelog(seed_path: str | Path = SEED_PATH, cwd: str | Path = ".") -> list[str]:
    """Every change to a stored decision across the snapshot's git history.

    One line per (commit, decision, field): the audit trail of the plan's
    decisions, derived from git instead of remembered.
    """
    path = os.path.relpath(seed_path, cwd)  # git wants a repo-relative path
    revs = subprocess.run(["git", "log", "--format=%h", "--", path], cwd=cwd,
                          capture_output=True, text=True, check=True).stdout.split()
    lines: list[str] = []
    prev: dict[str, dict] = {}
    for rev in reversed(revs):
        raw = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=cwd,
                             capture_output=True, text=True, check=True).stdout
        cur = {d["id"]: d for d in json.loads(raw)["data"]["decisions"]}
        for i in sorted(cur):
            for k in ("ebitda_impact", "ev_impact", "status"):
                if i not in prev:
                    continue
                a, b = prev[i].get(k), cur[i].get(k)
                if a == b:
                    continue
                if isinstance(a, (int, float)) and isinstance(b, (int, float)) and abs(a - b) < 0.01:
                    continue  # rounding only
                lines.append(f"{rev} {i} {k}: {a} -> {b}")
        prev = cur
    return lines


def report(conn: sqlite3.Connection) -> list[tuple]:
    """Every decision, largest EBITDA impact first (NULLs last)."""
    return conn.execute(
        "SELECT id, status, ebitda_impact, ev_impact, probability, confidence, title "
        "FROM decisions ORDER BY ebitda_impact IS NULL, ABS(COALESCE(ebitda_impact, 0)) DESC"
    ).fetchall()


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    cmd = args[0] if args else "report"
    conn = connect()
    if cmd == "init":
        print(load_seed(conn), "decisions loaded")
    elif cmd == "dump":
        from . import decisions  # noqa: F401
        from .decision_registry import rows

        def r(x):
            return None if x is None else round(x, 2)

        records = [{**d, "ebitda_impact": r(d["ebitda_impact"]), "ev_impact": r(d["ev_impact"])}
                   for d in rows()]
        SEED_PATH.write_text(json.dumps(
            {"fmt": "estate.data", "ver": 1, "kind": KIND,
             "updated_at": "2026-12-21T00:00:00Z", "data": {"decisions": records}},
            indent=2, sort_keys=True) + "\n")
        print(f"{len(records)} decisions written to {SEED_PATH}")
    elif cmd == "changelog":
        for line in changelog():
            print(line)
    elif cmd == "report":
        for i, st, e, ev, pr, cf, ti in report(conn):
            imp = "n/a" if e is None else f"{e:+9,.0f}"
            evs = "" if ev is None else f"  EV {ev:+,.0f}"
            print(f"  {i:>3} {st:<28} EBITDA {imp}{evs}  [{cf}]  {ti[:44]}")
            print(f"        P: {pr}")
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
