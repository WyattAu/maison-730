"""CLI: render the scenario table (plain or markdown) and unit-economics
summaries. This output is pasted into docs/04 and the README - the docs
never hand-type numbers the model computes.

    python -m maison730                # human-readable
    python -m maison730 --markdown     # markdown tables for docs
    python -m maison730 --emit-docs    # rewrite the marked doc tables
"""

from __future__ import annotations

import argparse
import sys

from .menu import MENU, MODIFIERS, blended_cogs, vatable_revenue_share
from .pnl import compute
from .render import fmt_table
from .scenarios import HEADER, SCENARIOS
from .wages import loaded_hour


def _plain(table: str) -> str:
    return "\n".join(line.replace("|", "") for line in table.splitlines())


def scenario_table(markdown: bool) -> str:
    results = [compute(s) for s in SCENARIOS.values()]
    rows = [r.as_row() for r in results]
    table = fmt_table(rows, HEADER)
    return table if markdown else _plain(table)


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
        [
            s.name,
            f"£{s.price:.2f}",
            f"£{s.cogs:.2f}",
            f"{(s.price - s.cogs) / s.price:.0%}",
            "20%" if s.vat.value == "standard" else "0%",
        ]
        for s in MENU
    ]
    return fmt_table(rows, header) if markdown else fmt_table(rows, header, markdown=False)


# -- sections ---------------------------------------------------------------


def economics_section(md: bool) -> None:
    print("## Unit economics\n")
    print(economics_summary(md), "\n")


def menu_section(md: bool) -> None:
    print("## Menu\n")
    print(menu_table(md), "\n")
    print("Modifiers:", ", ".join(f"{m['name']} +£{m['uplift']:.2f}" for m in MODIFIERS), "\n")


def scenarios_section(md: bool) -> None:
    print("## Scenarios\n")
    print(scenario_table(md))
    print()
    for name, s in SCENARIOS.items():
        for w in compute(s).warnings:
            print(f"WARNING [{name}]: {w}", file=sys.stderr)


def risk_section(md: bool) -> None:
    print("## Break-even & margin of safety\n")
    from .feasibility import break_even, margin_of_safety

    header = ["Scenario", "Break-even", "Margin of safety"]
    rows = []
    for name, s in SCENARIOS.items():
        try:
            rows.append([name, f"£{break_even(s):,.0f}", f"{margin_of_safety(s):+.1%}"])
        except ValueError:
            rows.append([name, "unlawful", "—"])
    print(fmt_table(rows, header) if md else _plain(fmt_table(rows, header)))

    print("\n## Monte Carlo (10k draws, seed 730)\n")
    from .montecarlo import MC_HEADER, simulate

    mrows = [
        simulate(s).as_row()
        for s in SCENARIOS.values()
        if s.name.startswith(("R-absorb", "R-cap-88k", "R-reprice", "R-signature", "R-midnight", "C-surgical-26"))
    ]
    table = fmt_table(mrows, MC_HEADER)
    print(table if md else _plain(table))

    print("\n## Orders & capture (capped £88k)\n")
    from .feasibility import capture_rates, orders_for

    od = orders_for(88_000)
    caps = capture_rates(od)
    lines = [
        f"orders/week: {od.orders_per_week:,} (day {od.orders_per_daypart['day']:.0f} / evening {od.orders_per_daypart['evening']:.0f} / late {od.orders_per_daypart['late']:.0f})",
        f"per late night: {od.orders_per_late_night:.0f} orders = {od.orders_per_open_late_hour:.1f}/hr ({od.vs_queue_cap:.0%} of single-queue cap)",
    ]
    lines += [f"{k}: {v:.1%}" for k, v in caps.items()]
    print("\n".join(lines))
    print()


def scale_section(md: bool) -> None:
    print("## Scale: paid-staff units and levers\n")
    from .scale import chain, levers, units

    header = ["Unit model", "EBITDA", "Labour"]
    rows = [[u.model, f"£{u.ebitda:,.0f}", f"{u.labour_ratio:.1%}"] for u in units()]
    table = fmt_table(rows, header)
    print(table if md else _plain(table))
    print()
    lrows = [[l.name, f"£{l.delta:,.0f}", l.basis] for l in levers()]
    ltable = fmt_table(lrows, ["Lever", "Delta", "Basis"])
    print(ltable if md else _plain(ltable))
    print()
    from .scale import _with_late_nights

    print(f"optimised unit (no evening, two extra nights at 60%): £{_with_late_nights(2).ebitda:,.0f}")
    c = chain(25)
    print(
        f"25 units at the conservative unit: net £{c.net:,.0f}/yr, "
        f"capital £{c.capital:,.0f}" + f"; payback {c.payback_years:.1f}y"
    )
    print()


SECTIONS = {
    "economics": economics_section,
    "menu": menu_section,
    "scenarios": scenarios_section,
    "risk": risk_section,
    "scale": scale_section,
}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="maison730")
    ap.add_argument("--markdown", action="store_true", help="emit markdown tables")
    ap.add_argument("--emit-docs", action="store_true", help="rewrite marked doc tables from the model")
    ap.add_argument("--section", choices=[*SECTIONS, "all"], default="all")
    args = ap.parse_args(argv)

    if args.emit_docs:
        from .docsgen import emit

        written = emit() or ["(no drift)"]
        print("\n".join(f"emitted {w}" for w in written))
        return 0

    chosen = SECTIONS.values() if args.section == "all" else [SECTIONS[args.section]]
    for section in chosen:
        section(args.markdown)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
