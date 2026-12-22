"""Executable docs, the honest version (#144): documented commands resolve.

The docs contain no python fenced blocks (only shell), so instead of
doctests this gate checks that every `python -m <module>` a doc tells a
reader to run is actually importable.
"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path

CMD = re.compile(r"python3? -m ([\w.]+)")


def test_documented_module_commands_resolve():
    missing = []
    for p in [Path("README.md"), *sorted(Path("docs").glob("*.md"))]:
        for mod in CMD.findall(p.read_text()):
            if importlib.util.find_spec(mod) is None:
                missing.append(f"{p}: python -m {mod}")
    assert not missing, missing
