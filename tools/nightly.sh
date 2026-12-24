#!/bin/sh
# Nightly gate report (#205): runs the full gate once, writes one dated
# file, keeps the last 30. Installed as a systemd user timer
# (tools/systemd/); a red night is visible the next morning.
set -u
repo="$(cd "$(dirname "$0")/.." && pwd)"
state="${XDG_STATE_HOME:-$HOME/.local/share}/maison730"
mkdir -p "$state"
cd "$repo" || exit 1
start=$(date +%s)
# PYTEST_OPTS: quarantined reruns live here, never in the fast gate (247).
if PYTEST_OPTS="--reruns 2 --reruns-delay 1" make check-full > "$state/check-full.log" 2>&1; then rc=0; else rc=$?; fi
elapsed=$(( $(date +%s) - start ))
echo "gate_seconds: $elapsed (budget 300)" >> "$state/check-full.log"  # 354
{ echo; echo "## outdated dev dependencies (340)"; uv pip list --outdated 2>/dev/null || .venv/bin/pip list --outdated 2>/dev/null || echo "unavailable"; } >> "$state/check-full.log"
if .venv/bin/python -m maison730.status --check-trailers >> "$state/check-full.log" 2>&1; then :; else rc=1; fi
{
    echo "# nightly $(date -Iseconds)"
    echo
    echo "exit: $rc"
    echo
    tail -20 "$state/check-full.log"
} > "$state/nightly-$(date +%F).md"
rm -f "$state/check-full.log"
ls -1t "$state"/nightly-*.md 2>/dev/null | tail -n +31 | xargs -r rm --
exit "$rc"
