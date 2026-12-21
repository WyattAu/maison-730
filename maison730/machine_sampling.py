"""Second-hand machine sampling: EV model, green quadrant, SVG scatter.

Purpose (docs/22): decide which used machine to buy from sampled listings
instead of one-off prices. Each listing gets a 0-1 EV score from
quantitative and qualitative metrics; the scatter (price vs EV) exposes the
green quadrant (cheap AND high EV), and the green-quadrant base is the
purchase brief.

EV model per listing (weights documented, A-marked where judgement):
    value      = clamp(new_price / price, 0, 1.25) / 1.25   (0-1)
    condition  = new 1.00 | refurbished 0.85 | used 0.65 | faulty 0.30
    brand      = tier/5   (1 generic .. 5 premium/commercial)
    spec       = full spec match 1.0 | partial 0.7 | unknown 0.4
    ev = 0.40*value + 0.30*condition + 0.20*brand + 0.10*spec

Sampling is a separate concern: listings arrive from eBay/Gumtree scrapes
or manual entry into data/machines.json (estate.data). The target is 20
listings per machine class; the DB records how many exist so a short
sample is visible, never implied.
"""

from __future__ import annotations

import html
import json
from dataclasses import dataclass
from pathlib import Path

KIND = "maison730.machine-samples"

CONDITION = {"new": 1.00, "refurbished": 0.85, "used": 0.65, "faulty": 0.30}
SPEC = {"full": 1.0, "partial": 0.7, "unknown": 0.4}

WEIGHTS = {"value": 0.40, "condition": 0.30, "brand": 0.20, "spec": 0.10}


@dataclass(frozen=True)
class Listing:
    klass: str                 # "press" | "dispenser" | ...
    title: str
    price: float
    condition: str             # key of CONDITION
    brand_tier: int            # 1-5
    spec: str                  # key of SPEC
    source: str = ""           # url

    def validate(self) -> None:
        if self.condition not in CONDITION:
            raise ValueError(f"{self.title}: unknown condition {self.condition}")
        if self.spec not in SPEC:
            raise ValueError(f"{self.title}: unknown spec {self.spec}")
        if not 1 <= self.brand_tier <= 5:
            raise ValueError(f"{self.title}: brand_tier outside 1-5")
        if self.price <= 0:
            raise ValueError(f"{self.title}: price must be positive")


def ev(listing: Listing, new_price: float) -> float:
    """0-1 expected-value score."""
    listing.validate()
    value = min(new_price / listing.price, 1.25) / 1.25
    return (
        WEIGHTS["value"] * value
        + WEIGHTS["condition"] * CONDITION[listing.condition]
        + WEIGHTS["brand"] * (listing.brand_tier / 5)
        + WEIGHTS["spec"] * SPEC[listing.spec]
    )


def scatter_points(listings: list[Listing], new_price: float) -> list[tuple[float, float, Listing]]:
    return [(l.price, ev(l, new_price), l) for l in listings]


def quadrant_cuts(listings: list[Listing], new_price: float) -> tuple[float, float]:
    """(price cut, EV cut): medians of the sample."""
    pts = scatter_points(listings, new_price)
    prices = sorted(p for p, _, _ in pts)
    evs = sorted(e for _, e, _ in pts)
    n = len(pts)
    price_cut = prices[n // 2] if n % 2 else (prices[n // 2 - 1] + prices[n // 2]) / 2
    ev_cut = evs[n // 2] if n % 2 else (evs[n // 2 - 1] + evs[n // 2]) / 2
    return price_cut, ev_cut


def green_quadrant(listings: list[Listing], new_price: float) -> list[Listing]:
    """Cheap AND high-EV: price <= median, EV >= median. If empty (small or
    perfectly anti-correlated samples), fall back to the Pareto frontier
    (no other listing is both cheaper and higher-EV)."""
    price_cut, ev_cut = quadrant_cuts(listings, new_price)
    g = [l for l in listings if l.price <= price_cut and ev(l, new_price) >= ev_cut]
    if g:
        return g
    pts = scatter_points(listings, new_price)
    frontier = [
        l for p, e, l in pts
        if not any(p2 <= p and e2 >= e and (p2 < p or e2 > e) for p2, e2, _ in pts)
    ]
    return frontier


@dataclass(frozen=True)
class GreenBase:
    n: int
    price_median: float
    ev_median: float
    brands: tuple[int, ...]
    conditions: tuple[str, ...]

    def brief(self) -> str:
        cond = ", ".join(sorted(set(self.conditions)))
        return (f"green-quadrant base (n={self.n}): buy at ~£{self.price_median:,.0f} "
                f"median EV {self.ev_median:.2f}, condition {cond}, brand tier "
                f"{min(self.brands, default=0)}-{max(self.brands, default=0)}")


def green_base(listings: list[Listing], new_price: float) -> GreenBase:
    g = green_quadrant(listings, new_price)
    if not g:
        raise ValueError("empty green quadrant")
    prices = sorted(l.price for l in g)
    evs = sorted(ev(l, new_price) for l in g)
    n = len(g)
    med = lambda xs: xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2
    return GreenBase(n, med(prices), med(evs),
                     tuple(l.brand_tier for l in g), tuple(l.condition for l in g))


def svg_scatter(listings: list[Listing], new_price: float, title: str = "Machines: EV vs price") -> str:
    """Standalone SVG scatter with the green quadrant shaded."""
    pts = scatter_points(listings, new_price)
    W, H, M = 640, 400, 56
    max_p = max(p for p, _, _ in pts) * 1.08
    max_e = 1.0
    px = lambda p: M + (W - 2 * M) * p / max_p
    py = lambda e: H - M - (H - 2 * M) * e / max_e
    pc, ec = quadrant_cuts(listings, new_price)
    gq_x, gq_y = px(0), py(max_e)
    gq_w, gq_h = px(pc) - px(0), py(ec) - py(max_e)
    dots = "\n".join(
        f'<circle cx="{px(p):.1f}" cy="{py(e):.1f}" r="5">'
        f'<title>{html.escape(l.title)} - £{p:,.0f} - EV {e:.2f} ({l.condition})</title></circle>'
        for p, e, l in pts
    )
    ticks = "\n".join(
        f'<text x="{px(v):.0f}" y="{H - M + 16}" font-size="10" text-anchor="middle">£{v:,.0f}</text>'
        for v in [0] + [max_p * k / 4 for k in range(1, 5)]
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif">
<rect width="100%" height="100%" fill="white"/>
<rect x="{gq_x:.1f}" y="{gq_y:.1f}" width="{gq_w:.1f}" height="{gq_h:.1f}" fill="#d3f2d9" opacity="0.85"/>
<text x="{W / 2:.0f}" y="24" font-size="13" text-anchor="middle">{html.escape(title)} (new price £{new_price:,.0f})</text>
<line x1="{M}" y1="{H - M}" x2="{W - M}" y2="{H - M}" stroke="#333"/>
<line x1="{M}" y1="{M}" x2="{M}" y2="{H - M}" stroke="#333"/>
<text x="{W / 2:.0f}" y="{H - 14}" font-size="11" text-anchor="middle">price (£)</text>
<text x="16" y="{H / 2:.0f}" font-size="11" text-anchor="middle" transform="rotate(-90 16 {H / 2:.0f})">EV score (0-1)</text>
<line x1="{px(pc):.1f}" y1="{M}" x2="{px(pc):.1f}" y2="{H - M}" stroke="#888" stroke-dasharray="4"/>
<line x1="{M}" y1="{py(ec):.1f}" x2="{W - M}" y2="{py(ec):.1f}" stroke="#888" stroke-dasharray="4"/>
<text x="{gq_x + 8:.0f}" y="{gq_y + 16:.0f}" font-size="11" fill="#2f6b3c">green quadrant</text>
{dots}
{ticks}
</svg>"""


def load(path: str | Path) -> tuple[dict[str, list[Listing]], dict[str, float]]:
    raw = json.loads(Path(path).read_text())
    if raw.get("fmt") != "estate.data" or raw.get("kind") != KIND:
        raise ValueError(f"not a {KIND} file: {path}")
    data = raw["data"]
    by_class: dict[str, list[Listing]] = {}
    for m in data["machines"]:
        by_class.setdefault(m["klass"], []).append(Listing(**{k: m[k] for k in (
            "klass", "title", "price", "condition", "brand_tier", "spec", "source")}))
    new_prices = data["new_prices"]
    return by_class, new_prices
