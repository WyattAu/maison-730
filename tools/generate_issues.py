#!/usr/bin/env python3
"""Generate Forgejo issue bodies from the backlog tables (docs/24 #104).

Usage: python3 tools/generate_issues.py [--status OPEN] [--output issues.md]
Creates one markdown issue body per open item, formatted for Forgejo.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from backlog_issues import scan  # noqa: E402

def main() -> int:
    status_filter = "OPEN"
    if "--status" in sys.argv:
        status_filter = sys.argv[sys.argv.index("--status") + 1]
    items = scan()
    open_items = [i for i in items if status_filter in i["status"] or i["status"] == status_filter]
    out = Path("data/issues-generated.json")
    out.write_text(json.dumps(open_items, indent=2))
    print(f"{len(open_items)} issues ({status_filter}) written to {out}")
    return 0

if __name__ == "__main__":
    import json
    sys.exit(main())
