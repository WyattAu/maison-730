#!/usr/bin/env python3
"""URL watcher: fetch, hash, diff against estate.data state (#57 #58 #106 #307).

One generic tool for every surface we watch: planning applications,
licensing agendas, listing pages, FSA recall alerts. The URL list and the
state file are the data; this is the mechanism. Add an endpoint only
after confirming it is the real one (docs/32): a wrong URL watched
diligently is worse than none.

Usage:
    python3 tools/watch.py <urls.txt> <state.json>
"""

from __future__ import annotations

import hashlib
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from maison730 import estate_data  # noqa: E402

KIND = "maison730.watch_state"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "maison730-watch/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:  # noqa: S310 (operator-supplied URLs)
        return r.read()


def check(urls: list[str], state_path: str | Path) -> list[str]:
    try:
        state: dict = estate_data.load(state_path, KIND).get("urls", {})
    except (FileNotFoundError, ValueError):
        state = {}
    lines = []
    for url in urls:
        digest = hashlib.sha256(fetch(url)).hexdigest()
        before = state.get(url)
        status = "new" if before is None else ("same" if before == digest else "CHANGED")
        state[url] = digest
        lines.append(f"{status} {url}")
    estate_data.save(state_path, KIND, {"urls": state})
    return lines


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    urls = [l.strip() for l in Path(args[0]).read_text().splitlines() if l.strip() and not l.startswith("#")]
    for line in check(urls, args[1]):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
