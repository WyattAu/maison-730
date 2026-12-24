"""Table rendering: the one markdown/plain table formatter.

Every surface that prints a table (scenario reports, break-even, Monte
Carlo, supplier and decision reports) imports this, so column alignment
and markdown validity are fixed in one place.
"""

from __future__ import annotations


def fmt_table(rows: list[list[str]], header: list[str], *, markdown: bool = True) -> str:
    """Aligned table. markdown=True emits pipes; False emits plain text."""
    widths = [max(len(str(r[i])) for r in rows + [header]) for i in range(len(header))]

    def line(cells: list[str]) -> str:
        return "| " + " | ".join(str(c).ljust(w) for c, w in zip(cells, widths, strict=True)) + " |"

    out = [line(header), "| " + " | ".join("-" * w for w in widths) + " |"]
    out += [line(r) for r in rows]
    text = "\n".join(out)
    return text if markdown else "\n".join(l.replace("|", "") for l in text.splitlines())
