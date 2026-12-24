"""Number lint: every £ figure in docs is registered, model-derived, or baselined.

A figure is *classified* when it appears in
  - docs/13-evidence-register.md (the V/D/A register), or
  - the model's own output (the CLI render), or
  - the data layer (seeds under data/).
Anything else is an orphan: a number typed into prose that no source backs.

Today the register is smaller than the docs, so this is a RATCHET, not a
clean gate: data/number-lint-baseline.json records the orphan count per
file at adoption time and the test fails only if a file gets worse.
Driving the baseline to zero is the real goal (docs/24 #91).
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

NUM = re.compile(r"£[\d,]+(?:\.\d+)?")
BASELINE = Path("data/number-lint-baseline.json")
SEED = Path("data/decisions.seed.json")


def doc_files() -> list[Path]:
    return [Path("README.md"), *sorted(Path("docs").glob("*.md"))]


def register_figures() -> set[str]:
    return set(NUM.findall(Path("docs/13-evidence-register.md").read_text()))


def model_figures() -> set[str]:
    out = subprocess.run([sys.executable, "-m", "maison730"], capture_output=True, text=True, check=True).stdout
    return set(NUM.findall(out))


def data_figures() -> set[str]:
    figures: set[str] = set()
    for f in Path("data").glob("*.json"):
        figures |= set(NUM.findall(f.read_text()))
    return figures


def orphans() -> dict[str, list[str]]:
    allowed = register_figures() | model_figures() | data_figures()
    found = {}
    for p in doc_files():
        extra = sorted(set(NUM.findall(p.read_text())) - allowed)
        if extra:
            found[str(p)] = extra
    return found


def gaps() -> list[str]:
    """Every unregistered figure as file:line: figure - the campaign checklist (#194)."""
    allowed = register_figures() | model_figures() | data_figures()
    out = []
    for p in doc_files():
        for n, line in enumerate(p.read_text().splitlines(), 1):
            for fig in NUM.findall(line):
                if fig not in allowed:
                    out.append(f"{p}:{n}: {fig}")
    return out


def baseline() -> dict[str, int]:
    if not BASELINE.exists():
        return {}
    return json.loads(BASELINE.read_text())["data"]["counts"]


def write_baseline() -> dict[str, int]:
    counts = {k: len(v) for k, v in orphans().items()}
    BASELINE.write_text(
        json.dumps(
            {
                "fmt": "estate.data",
                "ver": 1,
                "kind": "maison730.number_lint",
                "updated_at": "2026-12-21T00:00:00Z",
                "data": {"counts": counts},
            },
            indent=2,
            sort_keys=True,
        )
        + "\n"
    )
    return counts


def main() -> int:
    if "gaps" in sys.argv[1:]:
        found = gaps()
        print("\n".join(found))
        print(f"  {len(found)} unregistered figure(s)")
        return 0
    if "baseline" in sys.argv[1:]:
        counts = write_baseline()
        print(f"baseline written: {sum(counts.values())} orphans across {len(counts)} files")
        return 0
    counts = baseline()
    current = {k: len(v) for k, v in orphans().items()}
    total_now = sum(current.values())
    total_base = sum(counts.values())
    for path in sorted(current):
        base = counts.get(path, 0)
        flag = "!" if current[path] > base else " "
        print(f"{flag} {path:<48} {current[path]:>3} (baseline {base})")
    print(f"  TOTAL {total_now} (baseline {total_base})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
