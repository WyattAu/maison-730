"""Internal doc links must resolve (#139).

External URLs are deliberately not fetched (network flakiness is not a
doc defect); local paths, including anchors stripped, must exist.
"""

from __future__ import annotations

import re
from pathlib import Path

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)")


def _local_links():
    for p in [Path("README.md"), *sorted(Path("docs").glob("*.md"))]:
        for target in LINK.findall(p.read_text()):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            yield p, target


def test_internal_links_resolve():
    missing = []
    for p, target in _local_links():
        path = target.split("#")[0]
        if not path:
            continue
        if not (p.parent / path).resolve().exists():
            missing.append(f"{p} -> {target}")
    assert not missing, missing
