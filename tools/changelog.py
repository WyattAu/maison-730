#!/usr/bin/env python3
"""CHANGELOG.md from conventional commits (#195).

Groups the git history by type; regenerate with `make changelog`.
"""

from __future__ import annotations

import subprocess
import sys

SECTIONS = [
    ("feat", "Features"),
    ("fix", "Fixes"),
    ("perf", "Performance"),
    ("refactor", "Refactors"),
    ("test", "Tests"),
    ("docs", "Docs"),
    ("style", "Style"),
    ("build", "Build"),
    ("ci", "CI"),
    ("chore", "Chores"),
]


def commits() -> list[tuple[str, str, str]]:
    """(hash, type, subject) for every conventional commit, newest first."""
    raw = subprocess.run(
        ["git", "log", "--format=%h%x09%s"], capture_output=True, text=True, check=True
    ).stdout
    out = []
    for line in raw.splitlines():
        sha, _, subject = line.partition("\t")
        if ":" not in subject.split(" ")[0]:
            continue
        kind = subject.split(":")[0].split("(")[0].strip()
        out.append((sha, kind, subject))
    return out


def render() -> str:
    log = commits()
    lines = ["# Changelog", "", "Generated from conventional commits (`make changelog`). Newest first.", ""]
    for kind, title in SECTIONS:
        entries = [(sha, s) for sha, k, s in log if k == kind]
        if not entries:
            continue
        lines += [f"## {title}", ""]
        lines += [f"- {subject} (`{sha}`)" for sha, subject in entries]
        lines.append("")
    other = [(sha, s) for sha, k, s in log if k not in {c[0] for c in SECTIONS}]
    if other:
        lines += ["## Other", ""]
        lines += [f"- {subject} (`{sha}`)" for sha, subject in other]
        lines.append("")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.write(render())
