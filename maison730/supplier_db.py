"""Supplier evidence database (SQLite).

Stores every supplier consideration, price quote, evidence marker and EV
score, so the shortlist is a query, not a document: sample sizes,
rankings and the collection queue all come out of one place.

Layout:
  suppliers       id, name, category, url, quality (0-5), reliability (0-1)
  quotes          one row per published price (unique per supplier+product+url)
  considerations  free-text notes per supplier with V/D/A markers
  scores          EV per supplier per category, with the sample size it rests on
  targets         the collection queue: what is still n/f and who fetches it

The database file is regenerable from data/suppliers.seed.json (git-tracked,
estate.data envelope); suppliers.db itself is git-ignored. Every price is
evidence-marked; the CHECK constraints refuse unmarked rows.

Usage:
    python -m maison730.supplier_db init     # build from the seed
    python -m maison730.supplier_db score    # recompute EV per category
    python -m maison730.supplier_db report   # category ranking + sample sizes
    python -m maison730.supplier_db queue    # open collection targets
"""

from __future__ import annotations

import json
import sqlite3
import sys
from pathlib import Path

from .suppliers import DEFAULT_WEIGHTS, Quote, ev_score

SEED_KIND = "maison730.suppliers-seed"
DB_PATH = Path("data/suppliers.db")
SEED_PATH = Path("data/suppliers.seed.json")

SCHEMA = """
CREATE TABLE IF NOT EXISTS suppliers (
    id INTEGER PRIMARY KEY,
    name TEXT UNIQUE NOT NULL,
    url TEXT,
    quality REAL NOT NULL DEFAULT 2.5 CHECK (quality BETWEEN 0 AND 5),
    reliability REAL NOT NULL DEFAULT 0.8 CHECK (reliability BETWEEN 0 AND 1)
);
CREATE TABLE IF NOT EXISTS quotes (
    id INTEGER PRIMARY KEY,
    supplier_id INTEGER NOT NULL REFERENCES suppliers(id),
    category TEXT NOT NULL,
    product TEXT NOT NULL,
    unit TEXT,
    unit_cost REAL NOT NULL CHECK (unit_cost > 0),
    moq REAL NOT NULL DEFAULT 0,
    lead_days INTEGER NOT NULL DEFAULT 0,
    evidence TEXT NOT NULL CHECK (evidence IN ('V','D','A')),
    source_url TEXT,
    fetched_at TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE (supplier_id, product, source_url)
);
CREATE TABLE IF NOT EXISTS considerations (
    id INTEGER PRIMARY KEY,
    supplier_id INTEGER NOT NULL REFERENCES suppliers(id),
    topic TEXT NOT NULL,
    note TEXT NOT NULL,
    evidence TEXT NOT NULL CHECK (evidence IN ('V','D','A')),
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS scores (
    supplier_id INTEGER NOT NULL REFERENCES suppliers(id),
    category TEXT NOT NULL,
    ev REAL NOT NULL,
    sample INTEGER NOT NULL,
    weights TEXT NOT NULL,
    scored_at TEXT NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (supplier_id, category)
);
CREATE TABLE IF NOT EXISTS comparables (
    id INTEGER PRIMARY KEY,
    category TEXT NOT NULL,
    venue TEXT NOT NULL,
    item TEXT NOT NULL,
    price REAL NOT NULL CHECK (price > 0),
    evidence TEXT NOT NULL CHECK (evidence IN ('V','D','A')),
    source_url TEXT,
    UNIQUE (category, venue, item, price)
);
CREATE TABLE IF NOT EXISTS targets (
    id INTEGER PRIMARY KEY,
    category TEXT NOT NULL,
    target TEXT NOT NULL,
    action TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open','done','dropped'))
);
"""


def connect(path: str | Path = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(str(path))
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn


def load_seed(conn: sqlite3.Connection, seed_path: str | Path = SEED_PATH) -> dict:
    raw = json.loads(Path(seed_path).read_text())
    if raw.get("fmt") != "estate.data" or raw.get("kind") != SEED_KIND:
        raise ValueError(f"not a {SEED_KIND} estate.data file: {seed_path}")
    data = raw["data"]
    stats = {"suppliers": 0, "quotes": 0, "considerations": 0, "comparables": 0, "targets": 0}
    for s in data.get("suppliers", []):
        conn.execute(
            "INSERT INTO suppliers (name, url, quality, reliability) VALUES (?, ?, ?, ?) "
            "ON CONFLICT(name) DO UPDATE SET url=excluded.url, "
            "quality=excluded.quality, reliability=excluded.reliability",
            (s["name"], s.get("url"), s.get("quality", 2.5), s.get("reliability", 0.8)),
        )
        stats["suppliers"] += 1
    for q in data.get("quotes", []):
        sid = conn.execute("SELECT id FROM suppliers WHERE name = ?", (q["supplier"],)).fetchone()
        if not sid:
            raise ValueError(f"quote for unknown supplier: {q['supplier']}")
        cur = conn.execute(
            "INSERT OR IGNORE INTO quotes (supplier_id, category, product, unit, unit_cost, moq, lead_days, evidence, source_url) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (sid[0], q["category"], q["product"], q.get("unit"), q["unit_cost"], q.get("moq", 0),
             q.get("lead_days", 0), q["evidence"], q.get("source_url")),
        )
        stats["quotes"] += cur.rowcount
    for c in data.get("considerations", []):
        sid = conn.execute("SELECT id FROM suppliers WHERE name = ?", (c["supplier"],)).fetchone()
        if not sid:
            raise ValueError(f"consideration for unknown supplier: {c['supplier']}")
        conn.execute(
            "INSERT INTO considerations (supplier_id, topic, note, evidence) VALUES (?, ?, ?, ?)",
            (sid[0], c["topic"], c["note"], c["evidence"]),
        )
        stats["considerations"] += 1
    for c in data.get("comparables", []):
        conn.execute(
            "INSERT OR IGNORE INTO comparables (category, venue, item, price, evidence, source_url) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (c["category"], c["venue"], c["item"], c["price"], c["evidence"], c.get("source_url")),
        )
        stats["comparables"] += 1
    for t in data.get("targets", []):
        conn.execute(
            "INSERT INTO targets (category, target, action) VALUES (?, ?, ?)",
            (t["category"], t["target"], t["action"]),
        )
        stats["targets"] += 1
    conn.commit()
    return stats


def score_all(conn: sqlite3.Connection, weights=DEFAULT_WEIGHTS) -> int:
    """Recompute EV per supplier per category from the stored quotes."""
    w = json.dumps({"price": weights.price, "quality": weights.quality,
                    "reliability": weights.reliability, "capital": weights.capital})
    conn.execute("DELETE FROM scores")
    cats = [r[0] for r in conn.execute("SELECT DISTINCT category FROM quotes")]
    written = 0
    for cat in cats:
        quotes = []
        rows = conn.execute(
            "SELECT s.id, s.name, s.quality, s.reliability, q.unit_cost, q.moq, q.lead_days "
            "FROM suppliers s JOIN quotes q ON q.supplier_id = s.id WHERE q.category = ?", (cat,)
        ).fetchall()
        for sid, name, qual, rel, cost, moq, lead in rows:
            quotes.append((sid, Quote(name, cat, cost, qual, rel, moq, lead)))
        if not quotes:
            continue
        ref_cost = min(q.unit_cost for _, q in quotes)
        ref_mo = max(min(q.min_order_value for _, q in quotes), 1.0)
        per_supplier: dict[int, tuple[float, int]] = {}
        for sid, q in quotes:
            ev = ev_score(q, reference_cost=ref_cost, reference_mo=ref_mo, weights=weights)
            best, n = per_supplier.get(sid, (-1.0, 0))
            per_supplier[sid] = (max(best, ev), n + 1)
        for sid, (ev, n) in per_supplier.items():
            conn.execute(
                "INSERT INTO scores (supplier_id, category, ev, sample, weights) VALUES (?, ?, ?, ?, ?)",
                (sid, cat, ev, n, w),
            )
            written += 1
    conn.commit()
    return written


def report(conn: sqlite3.Connection) -> list[tuple]:
    """(category, supplier, ev, sample, cheapest quote in that category) best-EV first."""
    return conn.execute(
        "SELECT sc.category, s.name, sc.ev, sc.sample, "
        "(SELECT MIN(q.unit_cost) FROM quotes q WHERE q.supplier_id = s.id AND q.category = sc.category) "
        "FROM scores sc JOIN suppliers s ON s.id = sc.supplier_id "
        "ORDER BY sc.category, sc.ev DESC"
    ).fetchall()


# Which comparable band each menu SKU is priced against (docs/03).
# A SKU without a band is a pricing guess and fails the test suite.
SKU_COMPARABLE: dict[str, str] = {
    "No. 730 Chocolat Chaud (55% dark-milk)": "hot-chocolate",
    "No. 730 Signature Chaud (torched mallow + pistachio)": "hot-chocolate",
    "70% Single-Origin Dark (dairy-free/oat)": "hot-chocolate",
    "Single-Origin V60 (day only)": "filter-coffee",
    "Batch-Brew Filter (morning)": "filter-coffee",
    "Freedom Bakery Almond Croissant (morning)": "pastry",
    "Truffle Alpine Croque": "toastie",
    "Croque Monsieur": "toastie",
    "Warm Dark Choc & Pistachio Brioche Melt": "toastie",
    "Pistachio Baklava Duo (2 pcs)": "baklava",
}


def percentile(values: list[float], x: float) -> float:
    """Share of observations at or below x (ties count fully)."""
    if not values:
        raise ValueError("no observations")
    return sum(1 for v in values if v <= x) / len(values)


def price_position(conn: sqlite3.Connection, sku: str, price: float) -> dict:
    """Market band for a SKU price: min/median/max comparables + percentile."""
    cat = SKU_COMPARABLE[sku]
    vals = sorted(r[0] for r in conn.execute(
        "SELECT price FROM comparables WHERE category = ?", (cat,)))
    n = len(vals)
    median = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
    return {"sku": sku, "category": cat, "price": price, "n": n,
            "min": vals[0], "median": median, "max": vals[-1],
            "percentile": percentile(vals, price)}


def pricing_report(conn: sqlite3.Connection, menu: dict[str, float]) -> list[dict]:
    return [price_position(conn, sku, price) for sku, price in menu.items()]


def open_targets(conn: sqlite3.Connection) -> list[tuple]:
    return conn.execute(
        "SELECT category, target, action FROM targets WHERE status = 'open' ORDER BY category, id"
    ).fetchall()


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    cmd = args[0] if args else "report"
    conn = connect()
    if cmd == "init":
        print(load_seed(conn))
        print(score_all(conn), "scores written")
    elif cmd == "score":
        print(score_all(conn), "scores written")
    elif cmd == "report":
        cur = None
        for cat, name, ev, n, cheapest in report(conn):
            if cat != cur:
                print(f"\n[{cat}]")
                cur = cat
            print(f"  {ev:.3f}  n={n}  £{cheapest:.2f}  {name}")
    elif cmd == "pricing":
        from .menu import MENU
        for r in pricing_report(conn, {s.name: s.price for s in MENU if s.name in SKU_COMPARABLE}):
            print(f"  £{r['price']:>5.2f}  p{r['percentile']*100:>3.0f}  band £{r['min']:.2f}-£{r['max']:.2f} "
                  f"(median £{r['median']:.2f}, n={r['n']})  {r['sku']}")
    elif cmd == "queue":
        for cat, target, action in open_targets(conn):
            print(f"  [{cat}] {target}: {action}")
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
