"""Dataclass hygiene as lints (#237 slots, #238 freeze-by-default).

Memory (slots) and hashability (frozen) are what make the caches in this
package safe; a new mutable dataclass should be a deliberate, reviewed
choice, not an accident.
"""

from __future__ import annotations

import ast
from pathlib import Path

# Classes allowed to stay mutable, with the reason.
FREEZE_ALLOWLIST: dict[str, str] = {
    "PnLResult": "built field-by-field in compute(), never mutated afterwards",
}


def dataclasses():
    for p in Path("maison730").glob("*.py"):
        for node in ast.walk(ast.parse(p.read_text())):
            if isinstance(node, ast.ClassDef):
                decos = " ".join(ast.unparse(d) for d in node.decorator_list)
                if "dataclass" in decos:
                    yield p, node, decos.replace(" ", "")


def test_every_dataclass_declares_slots():
    bad = [f"{p.name}:{n.name}" for p, n, d in dataclasses() if "slots=True" not in d]
    assert not bad, f"missing slots=True: {bad}"


def test_dataclasses_are_frozen_unless_allowlisted():
    bad = [
        f"{p.name}:{n.name}"
        for p, n, d in dataclasses()
        if "frozen=True" not in d and n.name not in FREEZE_ALLOWLIST
    ]
    assert not bad, f"mutable dataclass: {bad} - freeze it or add it to FREEZE_ALLOWLIST with a reason"
