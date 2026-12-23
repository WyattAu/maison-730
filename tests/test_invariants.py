"""Estate invariants: dependency firewall (86) and golden CLI snapshot (87)."""

from __future__ import annotations

import ast
import os
import sys
from pathlib import Path

import pytest

from maison730 import cli

GOLDEN = Path("tests/golden/cli.txt")
RISK_GOLDEN = Path("tests/golden/risk.txt")


def test_no_third_party_imports():
    """Every model module imports only the stdlib or the package itself."""
    bad: dict[str, set[str]] = {}
    for p in Path("maison730").glob("*.py"):
        for node in ast.walk(ast.parse(p.read_text())):
            names: list[str] = []
            if isinstance(node, ast.Import):
                names = [a.name.split(".")[0] for a in node.names]
            elif isinstance(node, ast.ImportFrom) and not node.level:
                names = [(node.module or "").split(".")[0]]
            for n in names:
                if n and n not in sys.stdlib_module_names and n != "maison730":
                    bad.setdefault(p.name, set()).add(n)
    assert not bad, f"third-party imports: {bad} - the runtime promise is zero dependencies"


@pytest.mark.slow
def test_cli_output_matches_the_golden_snapshot(capsys):
    assert cli.main([]) == 0
    out = capsys.readouterr().out
    if os.environ.get("REGEN"):
        GOLDEN.parent.mkdir(parents=True, exist_ok=True)
        GOLDEN.write_text(out)
    assert out == GOLDEN.read_text(), (
        "CLI output drifted from the golden snapshot; if the change is intended, "
        "regenerate with REGEN=1 (make golden) and review the diff"
    )


@pytest.mark.slow
def test_risk_section_matches_golden(capsys):
    assert cli.main(["--section", "risk"]) == 0
    out = capsys.readouterr().out
    if os.environ.get("REGEN"):
        RISK_GOLDEN.write_text(out)
    assert out == RISK_GOLDEN.read_text(), (
        "risk section drifted; regenerate with REGEN=1 (make golden) and review the diff"
    )


@pytest.mark.slow
def test_wheel_builds(tmp_path):
    """#138: packaging rots silently unless something builds it."""
    import shutil
    import subprocess

    if shutil.which("uv"):
        cmd = ["uv", "build", "--wheel", "--out-dir", str(tmp_path)]
    else:
        cmd = [sys.executable, "-m", "pip", "wheel", ".", "-w", str(tmp_path), "--no-deps", "-q"]
    res = subprocess.run(cmd, capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    assert list(tmp_path.glob("maison730-*.whl"))
