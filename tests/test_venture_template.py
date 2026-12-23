"""Venture template invariants (docs/20)."""

import subprocess
import sys
from pathlib import Path

import pytest

TOOL = Path("tools/new_venture.py")
LINT = Path("tools/voice-lint.py")


def _scaffold(dest: Path, venture: str = "Test Venture") -> list[Path]:
    sys.path.insert(0, str(TOOL.parent))
    try:
        import new_venture  # type: ignore[import-not-found]
    finally:
        sys.path.pop(0)
    return new_venture.scaffold(venture, dest, owner="Wyatt", template_commit="abc1234", today="2026-12-21")


def test_scaffold_writes_the_suite(tmp_path):
    written = _scaffold(tmp_path / "v")
    rels = {p.relative_to(tmp_path / "v").as_posix() for p in written}
    assert rels == {
        "README.md",
        "docs/00-evidence-register.md",
        "docs/01-risk-register.md",
        "docs/02-decision-analysis.md",
        "docs/03-data-room-index.md",
        "docs/04-diligence-gates.md",
        "docs/05-decision-record.md",
        "model/decision_db.py",
        "model/demand_shape.py",
        "model/params.py",
        "model/scale.py",
        "model/valuation.py",
        "tests/test_params.py",
        "pyproject.toml",
        ".gitignore",
    }


def test_no_unrendered_placeholders(tmp_path):
    _scaffold(tmp_path / "v")
    for p in (tmp_path / "v").rglob("*"):
        if p.is_file():
            assert "{{" not in p.read_text(), f"unrendered placeholder in {p}"


def test_generated_docs_pass_the_register_gate(tmp_path):
    _scaffold(tmp_path / "v")
    res = subprocess.run(
        [sys.executable, str(LINT), "--strict", str(tmp_path / "v" / "docs"), str(tmp_path / "v" / "README.md")],
        capture_output=True,
        text=True,
    )
    assert res.returncode == 0, res.stdout + res.stderr


def test_refuses_non_empty_destination(tmp_path):
    d = tmp_path / "v"
    d.mkdir()
    (d / "x.txt").write_text("occupied")
    with pytest.raises(FileExistsError):
        _scaffold(d)


def test_starter_gate_fails_on_unclassified_params(tmp_path):
    """The template's own test must fail while a parameter lacks a marker."""
    _scaffold(tmp_path / "v")
    params = tmp_path / "v" / "model" / "params.py"
    params.write_text(
        params.read_text().replace(
            "startup_cost: float = 0.0        # A: upgrade = supplier quotes",
            "startup_cost: float = 0.0",
        )
    )
    res = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "tests/test_params.py"],
        cwd=tmp_path / "v",
        capture_output=True,
        text=True,
    )
    assert res.returncode != 0
    assert "unclassified parameters" in res.stdout


def test_bundled_modules_are_the_living_ones(tmp_path):
    """E10: valuation/demand/decision ship with the scaffold, by reference."""
    _scaffold(tmp_path / "v")
    for rel in ("model/decision_db.py", "model/demand_shape.py", "model/scale.py", "model/valuation.py"):
        text = (tmp_path / "v" / rel).read_text()
        assert text.startswith("# bundled from maison-730"), rel
        assert "maison730" not in text, f"stale package reference in {rel}"
    db = (tmp_path / "v" / "model" / "decision_db.py").read_text()
    assert '"test-venture.decisions"' in db
    val = (tmp_path / "v" / "model" / "valuation.py").read_text()
    assert "TODO: wire your P&L" in val and "TODO: wire your Monte Carlo" in val

    sc = (tmp_path / "v" / "model" / "scale.py").read_text()
    assert "TODO: wire your scenarios" in sc
