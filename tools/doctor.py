#!/usr/bin/env python3
"""make doctor: is this machine able to run the project right now?

Checks the toolchain, the environment and the outside world, and prints
one line per check. Exits non-zero only for problems that block the gate
(the forge being down does not).
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ok = warn = bad = 0


def line(level: str, what: str) -> None:
    global ok, warn, bad
    print(f"  {level:<4} {what}")
    ok += level == "ok"
    warn += level == "warn"
    bad += level == "FAIL"


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(list(args), capture_output=True, text=True)


def main() -> int:
    print("maison-730 doctor\n")

    v = sys.version_info
    line("ok" if v >= (3, 11) else "FAIL", f"python {v.major}.{v.minor}.{v.micro} (needs >= 3.11)")

    venv = ROOT / ".venv" / "bin" / "python"
    line(
        "ok" if venv.exists() else "FAIL",
        f"venv at .venv ({'present' if venv.exists() else 'missing: python -m venv .venv'})",
    )
    for tool in ("uv", "git"):
        found = shutil.which(tool)
        line("ok" if found else "warn", f"{tool}: {found or 'not on PATH'}")

    tree = run("git", "status", "--porcelain")
    dirty = len([l for l in tree.stdout.splitlines() if l])
    line("ok" if dirty == 0 else "warn", f"working tree: {dirty} uncommitted file(s)")

    du = shutil.disk_usage(ROOT)
    free_g = du.free / 1e9
    line("ok" if free_g > 5 else "warn", f"free disk: {free_g:.1f}G (build targets need room)")

    forge = run(
        "curl",
        "-s",
        "-o",
        "/dev/null",
        "-w",
        "%{http_code}",
        "--max-time",
        "5",
        "https://forgejo.wyattau.com/api/v1/repos/search?limit=1",
    )
    code = forge.stdout.strip() or "000"
    line("ok" if code == "200" else "warn", f"forge repo data: HTTP {code} (pushes need 200; retry later if not)")

    print(f"\n{ok} ok, {warn} warning(s), {bad} blocking")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
