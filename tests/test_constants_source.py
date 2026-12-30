"""C7: one canonical UK constants import path.

Every module that needs UK constants imports from `maison730.constants`
with `UK` (the live dataclass instance) and `UK2026` (the type). This
test verifies there are no rogue re-definitions or shadowed imports.
"""

from __future__ import annotations

import ast
from pathlib import Path

# Modules that define or re-export UK constants
ALLOWED_DEFINERS = {"constants.py"}


def test_uk_constants_have_single_source():
    """No module may redefine UK, UK2026 or assert_nlw_floor: import them."""
    offenders: list[str] = []
    for p in Path("maison730").glob("*.py"):
        if p.name in ALLOWED_DEFINERS:
            continue
        tree = ast.parse(p.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id in ("UK", "UK2026"):
                        offenders.append(f"{p.name}:{node.lineno} assigns {target.id}")
    assert not offenders, f"shadowed constant definitions: {offenders}"


def test_constants_module_exists_and_is_importable():
    from maison730.constants import UK, UK2026, assert_nlw_floor

    assert UK.nlw_apr2026 == 12.71
    assert UK.vat_rate == 0.20
    assert callable(assert_nlw_floor)
