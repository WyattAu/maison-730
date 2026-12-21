"""Surface coverage: the renderer, the CLI sections, and the two DB CLIs.

C5 keeps the coverage floor honest by exercising every printed surface the
docs are generated from, not just the numeric modules.
"""

from __future__ import annotations

from maison730 import cli, decision_db, supplier_db
from maison730.render import fmt_table


# -- render -----------------------------------------------------------------


def test_fmt_table_markdown_is_aligned_and_valid():
    out = fmt_table([["a", "12"], ["bbb", "3"]], ["name", "n"])
    lines = out.splitlines()
    assert lines[0] == "| name | n  |"
    assert lines[1] == "| ---- | -- |"
    assert lines[2] == "| a    | 12 |"
    assert all(l.startswith("| ") and l.endswith(" |") for l in lines)


def test_fmt_table_plain_has_no_pipes():
    out = fmt_table([["a", "12"]], ["name", "n"], markdown=False)
    assert "|" not in out
    assert "name" in out and "12" in out


# -- CLI sections -------------------------------------------------------------


def test_cli_every_section_runs(capsys):
    for section in ("economics", "menu", "scenarios", "risk", "all"):
        assert cli.main(["--section", section]) == 0
    out = capsys.readouterr().out
    assert "## Scenarios" in out
    assert "## Monte Carlo" in out


def test_cli_markdown_mode_emits_tables(capsys):
    assert cli.main(["--markdown", "--section", "scenarios"]) == 0
    assert "| " in capsys.readouterr().out


# -- DB CLIs -----------------------------------------------------------------


def test_decision_db_cli_init_and_report(capsys):
    assert decision_db.main(["init"]) == 0
    assert decision_db.main(["report"]) == 0
    out = capsys.readouterr().out
    assert "D13" in out


def test_supplier_db_cli_commands(capsys):
    for cmd in ("init", "score", "report", "pricing", "queue"):
        assert supplier_db.main([cmd]) == 0
    out = capsys.readouterr().out
    assert "[baklava]" in out and "£" in out


def test_db_cli_unknown_command_exits_2(capsys):
    assert decision_db.main(["nope"]) == 2
    assert supplier_db.main(["nope"]) == 2
