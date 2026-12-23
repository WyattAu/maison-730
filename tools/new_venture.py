#!/usr/bin/env python3
"""new_venture: scaffold a venture suite with the Maison 730 rigor.

Usage:
    python tools/new_venture.py "Venture Name" <destination-dir>

Writes a starter suite (docs, model, tests, config) from the templates
below. The template IS the canon (docs/20): improvements discovered on a
venture come back into this file, and ventures record the template
commit they were born from.

Placeholders: {{VENTURE}}, {{SLUG}}, {{DATE}}, {{OWNER}}.
"""

from __future__ import annotations

import argparse
import datetime as dt
import sys
from pathlib import Path

HEADER = "<!-- venture suite scaffolded from maison-730 tools/new_venture.py; template commit: {{TEMPLATE_COMMIT}} -->"

MODEL_ROOT = Path(__file__).resolve().parent.parent / "maison730"

# E10: living modules are bundled by REFERENCE, not copied into this file: the
# scaffold reads them from the package at scaffold time, so there is exactly
# one implementation and a new venture inherits today's rigor. Each entry is
# (source module, rewrites applied before the placeholder substitution).
BUNDLED: dict[str, tuple[str, list[tuple[str, str]]]] = {
    "model/decision_db.py": ("decision_db.py", []),
    "model/demand_shape.py": ("demand_shape.py", []),
    "model/valuation.py": (
        "valuation.py",
        [
            (
                "from .montecarlo import draw_ebitdas",
                "from model.montecarlo import draw_ebitdas  # TODO: wire your Monte Carlo",
            ),
            ("from .pnl import Scenario", "from model.pnl import Scenario  # TODO: wire your P&L"),
        ],
    ),
    "model/scale.py": (
        "scale.py",
        [
            (
                "from .elasticity import CHAUD_UP, ebitda_delta",
                "from model.elasticity import CHAUD_UP, ebitda_delta  # TODO: wire your elasticity",
            ),
            ("from .pnl import compute", "from model.pnl import compute  # TODO: wire your P&L"),
            ("from .scenarios import SCENARIOS", "from model.scenarios import SCENARIOS  # TODO: wire your scenarios"),
            (
                "from .scenarios_evening import EVENING_SCENARIOS",
                "from model.scenarios_evening import EVENING_SCENARIOS  # TODO: wire your evening scenarios",
            ),
        ],
    ),
}

TEMPLATES: dict[str, str] = {
    "README.md": """{{HEADER}}
# {{VENTURE}}

**Verdict: DRAFT. Gates first (docs/04), then the plan.** Every number in this suite must be classified in docs/00 before it can move a decision: VERIFIED (cited), DERIVED (model + test), or ASSUMED (with its upgrade measurement).

*Doc control: v0.1, {{DATE}}, DRAFT, owner: {{OWNER}}*

## Gates (read before spending)

See `docs/04-diligence-gates.md`. Gate 0 (availability and ownership) comes first: nothing else matters if the asset is not actually available.

## The model is the source of truth

Every figure in `docs/` is generated or locked by `model/`. Tests fail if docs figures and model output drift apart.

```bash
pip install -e '.[dev]'
pytest
```
""",
    "docs/00-evidence-register.md": """{{HEADER}}
# 00: Evidence Register

**Rule: no number enters a decision without a classification.** VERIFIED (primary source cited), DERIVED (computed by the model, locked by a test), or ASSUMED (marked, with the measurement that upgrades it). An unclassified figure is a review blocker.

*Doc control: v0.1, {{DATE}}, DRAFT, owner: {{OWNER}}, machine-checked: pytest + voice-lint strict*

## VERIFIED

| ID | Figure | Source |
|---|---|---|
| V-1 | | |

## DERIVED

| ID | Figure | Where |
|---|---|---|
| D-1 | | `model/`, `tests/` |

## ASSUMED

| ID | Assumption | Current basis | Upgrade measurement |
|---|---|---|---|
| A-1 | | | |

## Governance

- When an ASSUMED entry is measured, update this register and the dependent docs in one commit.
- The model's tests pin every DERIVED figure, so silent drift fails CI.
""",
    "docs/01-risk-register.md": """{{HEADER}}
# 01: Risk Register

**Verdict: DRAFT. Score inherent and residual, name one owner per risk, and pre-agree the escalation triggers.**

*Doc control: v0.1, {{DATE}}, DRAFT, owner: {{OWNER}}*

## Methodology

- Scoring: likelihood (1 rare to 5 almost certain) x impact (1 negligible to 5 severe); >= 15 red, 8-14 amber, <= 7 green.
- One accountable owner per risk; mitigations are roadmap items, not aspirations.
- Any risk entering red escalates within 48 hours with a written decision memo.
- Appetite: zero for legal, safety and compliance events; state the cash and capex appetite explicitly.

## Register

| ID | Risk | L | I | Score | Residual | Owner | Mitigation |
|---|---|---:|---:|---:|---:|---|---|
| R1 | | | | | | | |
""",
    "docs/02-decision-analysis.md": """{{HEADER}}
# 02: Decision Analysis: Gates, Branches and Expected Outcomes

**Verdict: DRAFT. Every decision carries its trigger, options, quantified outcome per option, cost-to-switch and the evidence that closes it.**

*Doc control: v0.1, {{DATE}}, DRAFT, owner: {{OWNER}}*

## Method

Each gated decision fires at a diligence gate; each exogenous decision fires on a named trigger. A decision memo restates the arithmetic, names the rejected alternatives, and is filed against its decision ID.

## Gated decisions

### D1: [first gate question]

| Option | Outcome | Cost-to-switch |
|---|---|---|
| Proceed | | |
| Walk | | |

## Exogenous-event decisions

### D2: [trigger condition]

Default action, alternatives and the arithmetic that ranks them.
""",
    "docs/03-data-room-index.md": """{{HEADER}}
# 03: Data-Room Index

**Verdict: DRAFT. Every due-diligence question maps to a document in this suite; nothing is assembled from memory.**

*Doc control: v0.1, {{DATE}}, DRAFT, owner: {{OWNER}}*

| Question (from landlord / licensing / accountant / investor) | Answer lives in | Key artefacts |
|---|---|---|
| Who is the counterparty? | docs/04 Gate 0 | ownership trail |
| Can the numbers be trusted? | docs/00, `pytest` | V/D/A register, locked tests |
| What kills it? | docs/01, docs/02 | red-inherent risks, decision ladders |

## Reconciliation statement

Every headline figure is DERIVED (docs/00): changing a model parameter without updating the locked tests fails CI, and changing a doc without the model fails review.
""",
    "docs/04-diligence-gates.md": """{{HEADER}}
# 04: Diligence Gates

**Four gates decide everything. Gate 0 comes first: nothing else matters if the asset is not available or you are talking to the wrong owner.**

*Doc control: v0.1, {{DATE}}, DRAFT, owner: {{OWNER}}*

## Gate 0: Availability & ownership

- [ ] Confirm the asset is vacant / leasable / for sale.
- [ ] Trace the owner/controller: Companies House, valuation roll, title, press. Never assume the obvious owner.
- [ ] Enquiry sent to the verified counterparty; chase at 7 days (phone), 14 days (written).

## Gate 1: Regulatory permission

- [ ] The make-or-break permission identified (licence / planning / consent).
- [ ] Pre-application meeting held; the question asked bluntly.
- [ ] **Decision ladder written before the meeting**: full grant = plan; partial = minimum viable variant; refusal = pivot or walk.

## Gate 2: Site, lease & heritage

- [ ] Utilities capacity confirmed (power amps, water, drainage).
- [ ] Lease: ratepayer status, rent basis, break clause, written consent for the planned use.
- [ ] Listed building / conservation constraints checked with the planning authority.

## Gate 3: Tax & structure

- [ ] VAT position decided before pricing.
- [ ] Employment Allowance eligibility opinion.
- [ ] Accountant's written opinions on classification questions.

## Before first trade

Registration obligations, insurance, allergen matrix, trade waste, POS with the VAT monitor, and the count protocol that will calibrate the model.
""",
    "docs/05-decision-record.md": """{{HEADER}}
# 05: Decision Record

**Verdict: DRAFT. Record what changed and why, including refuted alternatives (a refuted proposal stays visible with its verdict).**

*Doc control: v0.1, {{DATE}}, DRAFT, owner: {{OWNER}}*

## Template commit

This venture was scaffolded from maison-730 at commit {{TEMPLATE_COMMIT}} (docs/20 there is the playbook).

## Decisions

| Date | Decision | Evidence | Rejected alternatives |
|---|---|---|---|
| {{DATE}} | Adopt the standardised venture suite | docs/20 playbook | ad-hoc planning |
""",
    "model/params.py": '''"""Parameters: every constant carries a source and a V/D/A marker.

V = VERIFIED (cite the source), D = DERIVED (computed, test-locked),
A = ASSUMED (mark it and name the measurement that upgrades it).
A parameter without a marker fails `tests/test_params.py`.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Params:
    # Example shape: delete when real parameters arrive.
    startup_cost: float = 0.0        # A: upgrade = supplier quotes
    expected_revenue: float = 0.0    # A: upgrade = POS counts after launch
    gross_margin: float = 0.0        # A: upgrade = unit COGS from invoices


P = Params()
''',
    "tests/test_params.py": '''"""Starter invariants: the register-completeness gate.

Every field in model/params.py must carry a V/D/A marker in its comment,
so an unclassified number fails the build from day one.
"""

import dataclasses
import inspect

from model.params import Params


def test_every_parameter_is_classified():
    src = inspect.getsource(Params)
    unclassified = []
    for f in dataclasses.fields(Params):
        line = next(l for l in src.splitlines() if f.name in l and ":" in l)
        if not any(m in line for m in (" V:", " D:", " A:")):
            unclassified.append(f.name)
    assert not unclassified, f"unclassified parameters: {unclassified}"
''',
    "pyproject.toml": """[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "{{SLUG}}"
version = "0.1.0"
description = "{{VENTURE}}: model and decision support"
requires-python = ">=3.11"

[project.optional-dependencies]
dev = ["pytest>=8"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
""",
    ".gitignore": """__pycache__/
*.py[cod]
*.egg-info/
.venv/
.pytest_cache/
build/
dist/
""",
}


def render(venture: str, template_commit: str, owner: str, today: str) -> dict[str, str]:
    slug = "-".join(venture.lower().split())
    subs = {
        "{{VENTURE}}": venture,
        "{{SLUG}}": slug,
        "{{DATE}}": today,
        "{{OWNER}}": owner,
        "{{TEMPLATE_COMMIT}}": template_commit,
        "{{HEADER}}": HEADER.replace("{{TEMPLATE_COMMIT}}", template_commit),
    }
    out: dict[str, str] = {}
    for path, body in TEMPLATES.items():
        for k, v in subs.items():
            body = body.replace(k, v)
        out[path] = body
    for path, (src, rewrites) in BUNDLED.items():
        body = (MODEL_ROOT / src).read_text()
        body = body.replace("maison730.decisions", "{{SLUG}}.decisions")
        body = body.replace("maison730", "model")
        for old, new in rewrites:
            body = body.replace(old, new)
        for k, v in subs.items():
            body = body.replace(k, v)
        out[path] = f"# bundled from maison-730 {src} (template commit {template_commit})\n" + body
    return out


def scaffold(venture: str, dest: Path, *, owner: str, template_commit: str, today: str | None = None) -> list[Path]:
    if dest.exists() and any(dest.iterdir()):
        raise FileExistsError(f"{dest} exists and is not empty")
    today = today or dt.date.today().isoformat()
    files = render(venture, template_commit, owner, today)
    written = []
    for rel, content in files.items():
        p = dest / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
        written.append(p)
    return written


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="new_venture")
    ap.add_argument("venture", help='venture name, e.g. "Venture Name"')
    ap.add_argument("dest", type=Path, help="destination directory (must be empty or absent)")
    ap.add_argument("--owner", default="Wyatt")
    ap.add_argument("--template-commit", default="HEAD", help="maison-730 commit this template comes from")
    args = ap.parse_args(argv)
    written = scaffold(args.venture, args.dest, owner=args.owner, template_commit=args.template_commit)
    print(f"scaffolded {len(written)} files into {args.dest}")
    for p in written:
        print(f"  {p.relative_to(args.dest)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
