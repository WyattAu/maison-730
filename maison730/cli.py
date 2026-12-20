"""CLI: render the scenario table (plain or markdown) and unit-economics
summaries. This output is pasted into docs/04 and the README — the docs
never hand-type numbers the model computes.

    python -m maison730                # human-readable
    python -m maison730 --markdown     # markdown tables for docs
"""

from __future__ import annotations

import argparse
import sys

from .menu import MENU, MODIFIERS, blended_cogs, vatable_revenue_share
from .pnl import compute
from .scenarios import HEADER, SCENARIOS
from .wages import loaded_hour


def _fmt(rows: list[list[str]], header: list[str]) -> str:
    widths = [max(len(r[i]) for r in rows + [header]) for i in range(len(header))]
    out = ["| " + " | ".join(h.ljust(w) for h, w in zip(header, widths)) + " |"]
    out.append("| " + " | ".join("-" * w for w in widths) + " |")
    for r in rows:
        out.append("| " + " | ".join(c.ljust(w) for c, w in zip(r, widths)) + " |")
    return "\n".join(out)


def scenario_table(markdown: bool) -> str:
    results = [compute(s) for s in SCENARIOS.values()]
    rows = [r.as_row() for r in results]
    table = _fmt(rows, HEADER)
    if markdown:
        return table
    return "\n".join(l.replace("|", "") for l in table.splitlines())


def economics_summary(markdown: bool) -> str:
    lh15 = loaded_hour(15.00, 45.0)
    lh14 = loaded_hour(14.00, 45.0)
    lh_y2 = loaded_hour(15.00 * 1.039, 45.0)
    lines = [
        f"Loaded £14.00/hr base (45h/wk):  {lh14}",
        f"Loaded £15.00/hr base (45h/wk):  {lh15}",
        f"Loaded year-2 £15.59/hr (NLW £13.21 drag): {lh_y2}",
        f"Blended COGS (theoretical mix):      {blended_cogs():.1%}",
        f"Blended COGS + 2.5% waste buffer:    {blended_cogs(with_waste=True):.1%}",
        f"Blended COGS + 1.5% (TGTG live):     {blended_cogs(with_waste=True, tgtg=True):.1%}",
        f"VATable share of revenue:            {vatable_revenue_share():.0%}",
    ]
    return "\n".join(lines)


def menu_table(markdown: bool) -> str:
    header = ["SKU", "Price", "COGS", "GP%", "VAT"]
    rows = [
        [s.name, f"£{s.price:.2f}", f"£{s.cogs:.2f}", f"{(s.price - s.cogs) / s.price:.0%}",
         "20%" if s.vat.value == "standard" else "0%"]
        for s in MENU
    ]
    return _fmt(rows, header) if markdown else "\n".join(r.replace("|", "") for r in rows)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="maison730")
    ap.add_argument("--markdown", action="store_true", help="emit markdown tables")
    ap.add_argument("--section", choices=["scenarios", "economics", "menu", "all"], default="all")
    args = ap.parse_args(argv)
    md = args.markdown

    if args.section in ("economics", "all"):
        print("## Unit economics\n")
        print(economics_summary(md), "\n")
    if args.section in ("menu", "all"):
        print("## Menu\n")
        print(menu_table(md), "\n")
        print("Modifiers:", ", ".join(f"{m['name']} +£{m['uplift']:.2f}" for m in MODIFIERS), "\n")
    if args.section in ("scenarios", "all"):
        print("## Scenarios\n")
        print(scenario_table(md))
        print()
        for name, s in SCENARIOS.items():
            r = compute(s)
            for w in r.warnings:
                print(f"WARNING [{name}]: {w}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
