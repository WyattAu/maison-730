#!/usr/bin/env python3
"""Companies House filings watcher (#56): summarise downloaded iXBRL filings.

Downloads are the operator's job (the register needs an account for bulk
access); this tool turns a directory of filings into the same summary the
model already trusts, plus an optional estate.data envelope for diffing
over time. A competitor filing a halved balance sheet is a market signal.

Usage:
    python3 tools/ch_watch.py [filings-dir] [--out state.json]
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from maison730.accounts import parse_facts, summarise  # noqa: E402
from maison730 import estate_data  # noqa: E402

KIND = "maison730.ch_summary"


def summarise_dir(directory: str | Path) -> dict[str, dict]:
    out = {}
    for p in sorted(Path(directory).glob("*.html")):
        text = p.read_text(errors="replace")
        out[p.name] = {"facts": len(parse_facts(text)), "summary_keys": len(summarise(text))}
    return out


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    out_path = None
    if "--out" in args:
        i = args.index("--out")
        out_path = args[i + 1]
        args = args[:i] + args[i + 2 :]
    directory = args[0] if args else "data/raw"
    summary = summarise_dir(directory)
    for name, s in summary.items():
        print(f"{name}: {s['facts']} facts, {s['summary_keys']} summary keys")
    if out_path:
        estate_data.save(out_path, KIND, {"filings": summary})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
