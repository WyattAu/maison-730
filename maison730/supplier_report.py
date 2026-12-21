"""Supplier reporting layer: queries and market-band position (docs/22).

Split out of supplier_db.py to keep every module inside the C10 size
budget. The store (schema, seed, scoring) stays in supplier_db.
"""

from __future__ import annotations

import sqlite3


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
    vals = sorted(r[0] for r in conn.execute("SELECT price FROM comparables WHERE category = ?", (cat,)))
    n = len(vals)
    median = vals[n // 2] if n % 2 else (vals[n // 2 - 1] + vals[n // 2]) / 2
    return {
        "sku": sku,
        "category": cat,
        "price": price,
        "n": n,
        "min": vals[0],
        "median": median,
        "max": vals[-1],
        "percentile": percentile(vals, price),
    }


def pricing_report(conn: sqlite3.Connection, menu: dict[str, float]) -> list[dict]:
    return [price_position(conn, sku, price) for sku, price in menu.items()]


def open_targets(conn: sqlite3.Connection) -> list[tuple]:
    return conn.execute(
        "SELECT category, target, action FROM targets WHERE status = 'open' ORDER BY category, id"
    ).fetchall()
