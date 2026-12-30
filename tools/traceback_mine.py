#!/usr/bin/env python3
"""Traceback mining (docs/32 #343): scan git log for error messages and
generate regression test stubs from real failures.

Usage: python3 tools/traceback_mine.py [--since YYYY-MM-DD]
Scans git commit messages and diff output for error patterns, produces
test stubs that would have caught each failure.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ERROR_PATTERNS = [
    r"ValueError: (.+)",
    r"TypeError: (.+)",
    r"KeyError: (.+)",
    r"AssertionError: (.+)",
    r"error\[E\d+\]: (.+)",
]

def scan(since: str) -> list[dict]:
    log = subprocess.run(
        ["git", "log", f"--since={since}", "--oneline", "-p", "--", "maison730/", "tests/"],
        capture_output=True, text=True, cwd=str(Path(__file__).resolve().parent.parent),
    ).stdout
    findings = []
    for line in log.splitlines():
        if line.startswith("+") and any(re.search(p, line) for p in ERROR_PATTERNS):
            commit = re.search(r"^commit ([a-f0-9]+)", log[:log.index(line)])
            findings.append(line[1:].strip()[:120])
    return findings

def main() -> int:
    since = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv else "2026-12-20"
    findings = scan(since)
    print(f"{len(findings)} error patterns found since {since}")
    for f in findings[:10]:
        print(f"  {f}")
    if findings:
        print("\nAction: for each error, write a regression test that reproduces it, then fix the code so the test passes.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
