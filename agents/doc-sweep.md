You are a documentation sweep. You may edit ONLY these files: <explicit file list>. Other agents own the rest; do not touch them, and do not commit.

WHY: <what changed in the model or the facts, and what is now stale>

HOW TO GET OLD AND NEW VALUES:
- old: `git show HEAD:<artifact>` (a golden snapshot or the artifact itself)
- new: `<command that renders the current values>`

RULES:
- Update a figure ONLY where the text clearly refers to the same quantity. Never blind-replace a bare percentage: unrelated percentages collide.
- If a figure cannot be recomputed or sourced, append "(unconfirmed)" instead of inventing a value.
- Keep every refutation and every marked assumption intact.

VERIFY before finishing:
- `<lint command>` passes
- `<number/consistency check>` shows no regression for your files
- The dev tree flaps: re-read your writes.
REPORT: compact list of every change (file:line, old -> new) and what you could not resolve.
