"""Style and meta invariants added in the docs/32 sweep.

Covers: the commit-message hook (#249), the prompt evals (#345), the
model-warnings registry (#344), dev dependency licences (#241), the
CLI memory budget (#240) and the canonical VatStrategy name (C13).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

from maison730 import cli
from maison730.pnl import compute
from maison730.scenarios import SCENARIOS
from maison730.scenarios_evening import EVENING_SCENARIOS
from maison730.vat import POST_LAUNCH_SURCHARGE, VatParams, VatStrategy, pricing_multiplier

# -- #249 commit-msg hook ---------------------------------------------------


def _hook(message: str, tmp_path: Path) -> subprocess.CompletedProcess:
    f = tmp_path / "msg"
    f.write_text(message)
    return subprocess.run([sys.executable, ".githooks/commit-msg", str(f)], capture_output=True, text=True)


def test_commit_msg_accepts_conventional_subjects(tmp_path):
    assert _hook("fix(wages): charge NI on holiday pay\n\nRefs: #336", tmp_path).returncode == 0
    assert _hook("docs: refresh the register", tmp_path).returncode == 0


def test_commit_msg_rejects_sloppy_subjects(tmp_path):
    assert _hook("fixed stuff", tmp_path).returncode != 0
    assert _hook("", tmp_path).returncode != 0
    assert _hook("fix: x\n\nRefs: 336", tmp_path).returncode != 0


# -- #345 prompt evals ------------------------------------------------------


def test_standing_prompts_have_their_contract():
    reviewer = Path("agents/santa-reviewer.md").read_text()
    for needle in ("VERDICT", "CRITICAL ISSUES", "Do not modify"):
        assert needle in reviewer, needle
    sweep = Path("agents/doc-sweep.md").read_text()
    assert "do not commit" in sweep.lower()


# -- #344 warnings registry -------------------------------------------------


def test_every_scenario_warning_is_documented():
    """Today: none. A new warning fails here until it lands in docs/04."""
    documented: set[str] = set()
    undocumented = []
    for name, s in {**SCENARIOS, **EVENING_SCENARIOS}.items():
        for w in compute(s).warnings:
            if w not in documented:
                undocumented.append(f"{name}: {w}")
    assert not undocumented, "undocumented model warnings (add them to docs/04-financial-model.md): " + "; ".join(
        undocumented
    )


# -- #241 dev licences --------------------------------------------------------


def test_dev_licences_doc_covers_the_toolchain():
    text = Path("docs/dev-licences.md").read_text().lower()
    for name in ("pytest", "mypy", "ruff", "hypothesis"):
        assert name in text, name


# -- C13 canonical strategy name ----------------------------------------------


def test_post_launch_surcharge_is_the_canonical_member():
    assert POST_LAUNCH_SURCHARGE is VatStrategy.REPRICE
    assert pricing_multiplier(VatParams(strategy=POST_LAUNCH_SURCHARGE)) > 0


# -- #240 CLI memory budget -----------------------------------------------------


@pytest.mark.slow
def test_cli_peak_memory_budget(capsys):
    import resource

    before = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert cli.main(["--section", "economics"]) == 0
    capsys.readouterr()
    after = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    # ru_maxrss is a high-water mark in KiB on Linux; budget the process peak.
    assert after < 400 * 1024, f"peak {after / 1024:.0f} MB (before {before / 1024:.0f} MB)"
