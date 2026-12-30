#!/usr/bin/env python3
"""Backlog-as-issues generator (docs/24 #104).

Reads every backlog table in docs/2[34567]*.md and emits a flat issue
list (one row per open item) as markdown and JSON. The output is the
input to the Forgejo issue importer (or any tracker).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

DOCS = sorted(Path("docs").glob("*backlog*.md"))
ROW = re.compile(r"\| (\d+|[A-Z]\d+) \| (.+?) \| (\S+) \|")


def scan() -> list[dict]:
    out = []
    for f in DOCS:
        for line in f.read_text().splitlines():
            m = ROW.match(line)
            if m:
                out.append({
                    "id": m.group(1),
                    "description": m.group(2),
                    "status": m.group(3),
                    "source": f.name,
                })
    return out


def main() -> int:
    items = scan()
    open_items = [i for i in items if i["status"] in ("OPEN", "PARTIAL", "QUEUED")]
    for i in open_items:
        print(f"[{i['status']}] #{i['id']}: {i['description']} ({i['source']})")
    print(f"\n{len(open_items)} open of {len(items)} total")
    out = Path("data/backlog-issues.json")
    out.write_text(json.dumps({"open": open_items, "total": len(items)}, indent=2))
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
