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


CODE_MAP: list[tuple[str, str]] = [
    ("`tools/new_venture.py`", "scaffolds a new venture suite with the full rigor apparatus (docs/20)"),
    ("`maison730/`", "model package (listed below from the package itself)"),
    ("`tests/`", "pytest suite locking every headline figure, plus the docs and evidence invariants"),
    (
        "`data/`",
        "estate.data seeds and evidence: suppliers, decisions, machines, number-lint baseline, raw iXBRL filings",
    ),
]


def repomap_block() -> str:
    """The README repo map: doc rows from each H1, code rows curated here."""
    rows = []
    for p in sorted(Path("docs").glob("*.md")):
        if p.name in ("INDEX.md", "dev-licences.md", "12a-macphail-chase.md", "43a-edinburgh-popup.md", "43b-ready-to-send-emails.md", "reviews"):  # generated data, not a governed doc
            continue
        title = next((l[2:].strip() for l in p.read_text().splitlines() if l.startswith("# ")), p.stem)
        rows.append([f"`{p.as_posix()}`", title])
    modules = ", ".join(
        m.stem for m in sorted(Path("maison730").glob("*.py")) if m.stem not in ("__init__", "__main__")
    )
    for path, text in CODE_MAP:
        rows.append([path, f"{text}: {modules}" if path == "`maison730/`" else text])
    return fmt_table(rows, ["Path", "Contents"])


BLOCKS = {"scenarios": scenarios_block, "headline": headline_block, "repomap": repomap_block}

DOC_CONTROL = re.compile(r"Doc control:\s*(?P<body>[^*]+?)\*")


def manifest_block() -> str:
    """The docs index, generated from each doc's own control line (docs/24 #92)."""
    rows = []
    for p in sorted(Path("docs").glob("*.md")):
        if p.name in ("INDEX.md", "dev-licences.md", "12a-macphail-chase.md", "43a-edinburgh-popup.md", "43b-ready-to-send-emails.md", "reviews"):  # generated data, not a governed doc
            continue
        m = DOC_CONTROL.search(p.read_text())
        if not m:
            rows.append([p.name, "MISSING", "?", "?", "no Doc control line"])
            continue
        parts = [x.strip() for x in m.group("body").split(",")]
        ver, date, status = parts[0], parts[1], parts[2]
        rows.append([p.name, ver, date, status, ", ".join(parts[3:])])
    return fmt_table(rows, ["Doc", "Version", "Date", "Status", "Owner / checks"])


def llms_block() -> str:
    """llms.txt at the repo root: the canonical doc index for AI engines (#248)."""
    lines = [
        "# Maison 730",
        "",
        "> Financial model and decision support for a heritage police-box kiosk in Glasgow (prime hot chocolate). Every figure is model-computed or classified in the evidence register.",
        "",
        "## Docs",
        "",
    ]
    for p in sorted(Path("docs").glob("*.md")):
        if p.name in ("INDEX.md", "dev-licences.md", "12a-macphail-chase.md", "43a-edinburgh-popup.md", "43b-ready-to-send-emails.md", "reviews"):  # generated data, not a governed doc
            continue
        title = next((l[2:].strip() for l in p.read_text().splitlines() if l.startswith("# ")), p.stem)
        lines.append(f"- [{title}]({p.as_posix()})")
    lines += [
        "",
        "## Key files",
        "",
        "- [LEDGER.md](LEDGER.md)",
        "- [OPS.md](OPS.md)",
        "- `python -m maison730 --section scale` prints the scaling numbers",
    ]
    return "\n".join(lines) + "\n"


# Whole-file generated documents (no markers: the file is the block).
GENERATED = {Path("docs/INDEX.md"): manifest_block, Path("llms.txt"): llms_block}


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
    Path("README.md"): {"headline", "repomap"},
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
    for path, fn in GENERATED.items():
        if not path.exists() or path.read_text() != fn():
            drifted.append(str(path))
    return drifted


def emit() -> list[str]:
    written = []
    for path, names in TARGETS.items():
        new, _ = _render_file(path, {n: BLOCKS[n]() for n in names})
        if new != path.read_text():
            path.write_text(new)
            written.append(str(path))
    for path, fn in GENERATED.items():
        if not path.exists() or path.read_text() != fn():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(fn())
            written.append(str(path))
    return written
