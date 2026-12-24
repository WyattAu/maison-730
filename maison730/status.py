"""One status command: git state, backlog counts, suite size, forge health.

    python -m maison730.status

Everything printed is derived at run time - no hand-maintained
"what's done" lists (docs/25 #143).
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

BACKLOGS = [
    Path("docs/23-expansion-backlog.md"),
    Path("docs/24-expansion-backlog-2.md"),
    Path("docs/25-expansion-backlog-3.md"),
]
FIRST_WORD = ("DONE", "CLOSED", "PARTIAL", "OPEN", "QUEUED", "BLOCKED")


def _run(*args: str) -> str:
    return subprocess.run(list(args), capture_output=True, text=True, check=False).stdout.strip()


def git_state() -> str:
    head = _run("git", "log", "--oneline", "-1")
    dirty = len([l for l in _run("git", "status", "--porcelain").splitlines() if l])
    return f"{head.split(' ', 1)[0]} ({head.split(' ', 1)[1] if ' ' in head else ''}); {dirty} dirty file(s)"


def backlog_counts(path: Path) -> dict[str, int]:
    counts: dict[str, int] = {}
    if not path.exists():
        return counts
    for line in path.read_text().splitlines():
        cells = line.split("|")
        if len(cells) > 3 and re.fullmatch(r"[A-Z]?\d+", cells[1].strip()):
            word = cells[3].strip().split(" ")[0].split(":")[0]
            if word in FIRST_WORD:
                counts[word] = counts.get(word, 0) + 1
    return counts


def parse_refs(log_text: str) -> dict[str, list[str]]:
    """Backlog item -> commits that reference it via a `Refs: #NN` trailer."""
    refs: dict[str, list[str]] = {}
    for line in log_text.splitlines():
        sha, _, values = line.partition(" ")
        for token in values.replace("#", " ").replace(",", " ").split():
            refs.setdefault(token, []).append(sha)
    return refs


def backlog_refs() -> dict[str, list[str]]:
    return parse_refs(_run("git", "log", "--format=%h %(trailers:key=Refs,valueonly)"))


# Trailer-era backlogs only: rows marked DONE here must be referenced by a
# commit trailer (`Refs: #NN`). Docs/23-26 predate the convention.
TRAILER_SCOPE = (Path("docs/27-expansion-backlog-5.md"),)


def done_rows(path: Path) -> list[tuple[str, str]]:
    out = []
    for line in path.read_text().splitlines():
        cells = line.split("|")
        if len(cells) > 3 and re.fullmatch(r"[A-Z]?\d+", cells[1].strip()):
            out.append((cells[1].strip(), cells[3].strip()))
    return out


def trailer_gaps() -> list[str]:
    refs = backlog_refs()
    gaps = []
    for path in TRAILER_SCOPE:
        for item, status in done_rows(path):
            if status.startswith(("DONE", "CLOSED")) and item not in refs:
                gaps.append(
                    f"#{item}: marked {status.split(':')[0]} in {path.name} but no commit carries 'Refs: #{item}'"
                )
    return gaps


def test_count() -> int | str:
    out = _run(sys.executable, "-m", "pytest", "--collect-only")
    m = re.search(r"(\d+) tests? collected", out)
    return int(m.group(1)) if m else "?"


def forge_state() -> str:
    code = _run(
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
    return {"200": "ok", "000": "unreachable", "": "unreachable"}.get(code, f"repo data HTTP {code}")


def collect() -> dict[str, object]:
    return {
        "git": git_state(),
        "backlogs": {p.name: backlog_counts(p) for p in BACKLOGS},
        "tests": test_count(),
        "forge": forge_state(),
        "refs": len(backlog_refs()),
    }


def main() -> int:
    if "--check-trailers" in sys.argv[1:]:
        gaps = trailer_gaps()
        print("\n".join(gaps) if gaps else "trailer check: every DONE row is referenced")
        return 1 if gaps else 0
    s = collect()
    print(f"maison-730 @ {s['git']}")
    print(f"  suite: {s['tests']} tests")
    backlogs = s["backlogs"]
    assert isinstance(backlogs, dict)
    for name, counts in backlogs.items():
        assert isinstance(counts, dict)
        parts = " ".join(f"{k.lower()} {v}" for k, v in sorted(counts.items()))
        print(f"  {name}: {parts}")
    print(f"  forge: {s['forge']}")
    print(f"  backlog items referenced by commit trailers: {s['refs']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
