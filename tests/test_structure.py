"""C10: module-size budget (a ratchet, not a suggestion)."""

from pathlib import Path

BUDGET = 250  # lines per module; split the module, never raise the budget silently


def test_every_module_fits_the_budget():
    sizes = {p.name: len(p.read_text().splitlines()) for p in Path("maison730").glob("*.py")}
    over = {name: n for name, n in sizes.items() if n > BUDGET}
    assert not over, f"over {BUDGET} lines: {over} - split the module or file an ADR"
