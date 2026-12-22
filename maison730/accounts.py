"""iXBRL accounts converter: filed accounts -> structured estate.data JSON.

What it does: parses an inline-XBRL document (as published on Companies
House) and extracts every tagged numeric fact with its concept name and
context, then projects the balance-sheet concepts into a compact summary.

Why it exists: competitor accounts are the only public financial data
about the businesses around the box (docs/19 §3). Micro-entity filings
carry no P&L, but the balance sheet still reveals scale, leverage and
working-capital stress. Parsing by hand does not scale and is not
checkable; this module is tested against two real filings committed in
data/raw/.

Dogfood note: in the Rust estate the envelope layer is the `json-envelope`
crate and fetching is `fetch-kit`; this Python model re-implements the
envelope minimally (docs/18) because it must run without a Rust build.
If a Rust ingestion service is ever added, it should use those crates
instead of a port of this code.

Usage:
    python -m maison730.accounts data/raw/*.ixbrl.html   (writes JSON to stdout)
"""

from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

KIND = "maison730.competitor-accounts"

# ix:nonFraction ... name="core:PropertyPlantEquipment" ... >55,691</ix:nonFraction>
# attributes may carry sign="-" for negatives; inner text may hold nested spans.
_TAG = re.compile(r"<ix:nonFraction\b([^>]*)>(.*?)</ix:nonFraction>", re.S)
_NAME = re.compile(r'name="([^"]+)"')
_CONTEXT = re.compile(r'contextRef="([^"]+)"')
_SIGN = re.compile(r'sign="-"')

# Balance-sheet concepts worth projecting into the summary.
SUMMARY_CONCEPTS = {
    "PropertyPlantEquipment": "tangible_assets",
    "OtherInventories": "stocks",
    "Debtors": "debtors",
    "CashBankOnHand": "cash",
    "CurrentAssets": "current_assets",
    "Creditors": "creditors",
    "NetCurrentAssetsLiabilities": "net_current_assets",
    "NetAssetsLiabilities": "net_assets",
    "Equity": "equity",
    "AverageNumberEmployeesDuringPeriod": "avg_employees",
}


@dataclass(slots=True, frozen=True)
class Fact:
    concept: str
    context: str
    value: float


def _clean(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text).strip()


def _to_float(text: str, negative: bool) -> float | None:
    t = _clean(text).replace(",", "").replace("\u00a3", "").strip()
    neg = negative
    if t.startswith("(") and t.endswith(")"):
        t, neg = t[1:-1], True
    if t.startswith("-"):
        t, neg = t[1:], True
    if not re.fullmatch(r"\d+(\.\d+)?", t):
        return None
    v = float(t)
    return -v if neg else v


def parse_facts(html: str) -> list[Fact]:
    """All tagged numeric facts, in document order, deduplicated by
    (concept, context)."""
    out: list[Fact] = []
    seen: set[tuple[str, str]] = set()
    for attrs, inner in _TAG.findall(html):
        m = _NAME.search(attrs)
        if not m:
            continue
        concept = m.group(1)
        m_ctx = _CONTEXT.search(attrs)
        ctx = m_ctx.group(1) if m_ctx else ""
        v = _to_float(inner, bool(_SIGN.search(attrs)))
        if v is None:
            continue
        key = (concept, ctx)
        if key in seen:
            continue
        seen.add(key)
        out.append(Fact(concept=concept, context=ctx, value=v))
    return out


def summarise(html: str) -> dict[str, float]:
    """First occurrence per summary concept (filers list current year first)."""
    facts = parse_facts(html)
    out: dict[str, float] = {}
    for f in facts:
        short = f.concept.split(":")[-1]
        key = SUMMARY_CONCEPTS.get(short)
        if key and key not in out:
            out[key] = f.value
    return out


def to_envelope(path: Path, updated_at: str = "2026-12-21T00:00:00Z") -> dict:
    summary = summarise(path.read_text())
    return {
        "fmt": "estate.data",
        "ver": 1,
        "kind": KIND,
        "updated_at": updated_at,
        "data": {"source": path.name, "summary": summary},
    }


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args:
        print(__doc__, file=sys.stderr)
        return 2
    envelopes = [to_envelope(Path(a)) for a in args]
    print(json.dumps(envelopes, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
