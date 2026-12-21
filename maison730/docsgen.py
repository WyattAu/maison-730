"""Emitted docs tables: docs never hand-type numbers the model computes.

Tables in README and docs/ live between markers:

    <!-- BEGIN:scenarios -->
    ...generated...
    <!-- END:scenarios -->

`python -m maison730 emit-docs` rewrites every marked block from the model;
`check()` returns drifted blocks and the test suite fails on them, so a
stale table cannot be committed.
"""

from __future__ import annotations

import re
from pathlib import Path

from .pnl import compute
from .render import fmt_table
from .scenarios import HEADER, SCENARIOS

MARKER = re.compile(r"(<!-- BEGIN:(?P<name>[\w-]+) -->\n)(?P<body>.*?)(\n<!-- END:(?P=name) -->)", re.S)

# README headline: a curated subset, labels kept here (not typed in the doc).
HEADLINE: list[tuple[str, str]] = [
    ("A-day-only", "A-day-only (Thu–Sun days)"),
    ("C-surgical-26pct", "C-surgical-26pct (45h, VAT absorbed)"),
    ("R-absorb-115k", "R-absorb-115k (VAT absorbed)"),
    ("R-cap-88k-ea", "R-cap-88k-ea (under VAT threshold + EA)"),
    ("R-signature-120k", "R-signature-120k (PLAN OF RECORD, two-role payroll)"),
    ("R-reprice-115k", "R-reprice-115k (post-launch surcharge variant)"),
    ("R-midnight-clip", "R-midnight-clip (licence floor case)"),
    ("R-cap-88k-stress", "R-cap-88k-stress (−20% revenue)"),
]


def _money(s: str) -> str:
    """Normalise as_row() output to the docs' typography (−, n/a, no em dash)."""
    if s == "—":
        return "n/a"
    s = s.replace("£-", "−£").replace("-£", "−£")
    if s.endswith("%") and s.startswith("-"):
        s = "−" + s[1:]
    return s


def _bold(s: str) -> str:
    return f"**{s}**"


def scenarios_block() -> str:
    rows = []
    for name, s in SCENARIOS.items():
        r = compute(s).as_row()
        r = [_money(c) for c in r]
        r[8], r[9] = _bold(r[8]), _bold(r[9])
        if name == "R-signature-120k":
            r[0] = _bold(name) + " (PLAN OF RECORD)"
        rows.append(r)
    return fmt_table(rows, HEADER)


def headline_block() -> str:
    rows = []
    for key, label in HEADLINE:
        r = compute(SCENARIOS[key]).as_row()
        ebitda = _bold(_money(r[8]))
        rtc = _bold(_money(r[9]))
        rows.append([label, _money(r[1]), ebitda, rtc])
    return fmt_table(rows, ["Scenario", "Revenue", "EBITDA", "RTC"])


BLOCKS = {"scenarios": scenarios_block, "headline": headline_block}


def _render_file(path: Path, wanted: dict[str, str]) -> tuple[str, list[str]]:
    text = path.read_text()
    missing: list[str] = []

    def repl(m: re.Match) -> str:
        name = m.group("name")
        if name not in wanted:
            missing.append(name)
            return m.group(0)
        return f"{m.group(1)}{wanted[name]}{m.group(4)}"

    return MARKER.sub(repl, text), missing


TARGETS = {
    Path("docs/04-financial-model.md"): {"scenarios"},
    Path("README.md"): {"headline"},
}


def check() -> list[str]:
    """Names of marked blocks that no longer match the model."""
    drifted = []
    for path, names in TARGETS.items():
        text = path.read_text()
        for name in names:
            m = re.search(rf"<!-- BEGIN:{name} -->\n(.*?)\n<!-- END:{name} -->", text, re.S)
            if not m:
                drifted.append(f"{path}:{name} (missing markers)")
            elif m.group(1) != BLOCKS[name]():
                drifted.append(f"{path}:{name}")
    return drifted


def emit() -> list[str]:
    written = []
    for path, names in TARGETS.items():
        new, _ = _render_file(path, {n: BLOCKS[n]() for n in names})
        if new != path.read_text():
            path.write_text(new)
            written.append(str(path))
    return written
