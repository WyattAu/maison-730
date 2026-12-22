"""C10: module-size budget (a ratchet, not a suggestion)."""

from pathlib import Path

BUDGET = 250  # lines per module; split the module, never raise the budget silently


def test_every_module_fits_the_budget():
    sizes = {p.name: len(p.read_text().splitlines()) for p in Path("maison730").glob("*.py")}
    over = {name: n for name, n in sizes.items() if n > BUDGET}
    assert not over, f"over {BUDGET} lines: {over} - split the module or file an ADR"


COMPLEXITY_CAP = 15  # ratchet: worst is supplier_db.main at 14; keep splitting, never raise
IMPORT_BUDGET_S = 0.15  # current 0.057s, generous CI headroom


def test_complexity_budget():
    from radon.complexity import cc_visit  # type: ignore[import-untyped]

    def blocks(bs):
        for b in bs:
            yield b
            yield from blocks(getattr(b, "methods", []))

    over = []
    for p in Path("maison730").glob("*.py"):
        for b in blocks(cc_visit(p.read_text())):
            if b.complexity > COMPLEXITY_CAP:
                over.append((p.name, b.name, b.complexity))
    assert not over, f"over complexity {COMPLEXITY_CAP}: {over} - split the function"


def test_import_time_budget():
    import subprocess, sys

    code = ("import time; t=time.perf_counter(); import maison730.cli; "
            "print(time.perf_counter()-t)")
    # best of 3: the dev tree flaps, so one cold run is not a code property
    times = [float(subprocess.run([sys.executable, "-c", code], capture_output=True,
                                  text=True, check=True).stdout) for _ in range(3)]
    assert min(times) < IMPORT_BUDGET_S, times
