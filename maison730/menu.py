"""Menu, unit economics, and revenue mix.

VAT classes:
  * STANDARD — hot takeaway food, hot drinks, chocolate confectionery: 20%
  * ZERO     — bottled still/sparkling water, ambient bakery (baklava,
               treated as cake-like — CONFIRM classification with accountant)

Unit COGS are the operator's prep-room estimates from the original plan,
kept unchanged; the blended figure is what the model tests and the docs
quote.
"""

from dataclasses import dataclass
from enum import Enum


class VatClass(str, Enum):
    STANDARD = "standard"
    ZERO = "zero"


@dataclass(slots=True, frozen=True)
class SKU:
    name: str
    price: float  # £, VAT-inclusive as displayed
    cogs: float  # £ per unit at target portioning
    vat: VatClass
    category: str  # drinks | food | retail


MENU: tuple[SKU, ...] = (
    SKU("No. 730 Chocolat Chaud (55% dark-milk)", 4.80, 0.82, VatClass.STANDARD, "drinks"),
    SKU("No. 730 Signature Chaud (torched mallow + pistachio)", 6.50, 1.26, VatClass.STANDARD, "drinks"),
    SKU("70% Single-Origin Dark (dairy-free/oat)", 5.20, 0.95, VatClass.STANDARD, "drinks"),
    SKU("Single-Origin V60 (day only)", 5.00, 0.68, VatClass.STANDARD, "drinks"),
    SKU("Chilled Canned Water (still/sparkling)", 2.50, 0.45, VatClass.ZERO, "drinks"),
    SKU("Batch-Brew Filter (morning)", 3.00, 0.60, VatClass.STANDARD, "morning"),
    SKU("Freedom Bakery Almond Croissant (morning)", 3.80, 1.30, VatClass.ZERO, "morning"),
    SKU("Truffle Alpine Croque", 9.00, 1.95, VatClass.STANDARD, "food"),
    SKU("Croque Monsieur", 8.50, 2.05, VatClass.STANDARD, "food"),
    SKU("Warm Dark Choc & Pistachio Brioche Melt", 6.50, 1.25, VatClass.STANDARD, "food"),
    SKU("Pistachio Baklava Duo (2 pcs)", 4.80, 1.40, VatClass.ZERO, "retail"),
    SKU("Single-Origin Tasting Bar (80g)", 6.50, 2.40, VatClass.STANDARD, "retail"),
    SKU("Botanics Gift Tin (3-bar/dipped bites)", 18.00, 7.20, VatClass.STANDARD, "retail"),
)

# High-margin modifiers (attached to drinks; inherit the drink's VAT class)
MODIFIERS: tuple[dict, ...] = (
    {"name": "Torched marshmallow fluff", "uplift": 1.00, "cogs": 0.16},
    {"name": "Pistachio crème drizzle", "uplift": 1.20, "cogs": 0.28},
    {"name": "Cardamom / orange-peel dust", "uplift": 0.50, "cogs": 0.06},
)

# Revenue mix used for blended-COGS and VAT split. Shares sum to 1.0.
REVENUE_MIX: dict[str, float] = {
    "drinks_vat_std": 0.24,  # hot chocolate, dark, V60 (standard-rated)
    "drinks_water": 0.06,  # canned water (zero-rated)
    "food_hot": 0.40,  # croques + brioche melt (all standard-rated)
    "retail_choc": 0.18,  # tasting bars + gift tins (standard-rated)
    "baklava": 0.12,  # baklava duo (zero-rated, assumed)
}

# Real-world buffer on top of the theoretical blend: spoilage, staff
# drinks, spillage, end-of-Sunday surplus (reduced to ~1.5% once the
# Sunday 16:30 Too Good To Go run is live).
WASTE_BUFFER = 0.025
WASTE_BUFFER_TGTG = 0.015

# Combos (priced bundles; sales pushes, not modelled separately)
COMBOS: tuple[dict, ...] = (
    {"name": "The Botanics Pause (day)", "items": "hot drink + baklava duo", "price": 8.80},
    {"name": "Botanics Pause + gift bar", "items": "as above + tasting bar", "price": 10.00},
    {
        "name": "After-Hours Trio (Fri/Sat late)",
        "items": "truffle croque + chocolat chaud + matte water",
        "price": 13.50,
    },
)

# Late-night express menu is intentionally 2 items + water: croque
# (21.7% COGS) + chocolat chaud (17.1% COGS). No baklava at 3am
# (crumbs/licence litter conditions) and no V60 after dark.
LATE_MENU_SKUS: tuple[str, ...] = (
    "Truffle Alpine Croque",
    "No. 730 Chocolat Chaud (55% dark-milk)",
    "Chilled Canned Water (still/sparkling)",
)

# ASSUMED staff-seconds per serve (A: upgrade = time-and-motion in the pilot).
# At a queue, an SKU competes for staff-seconds, not shelf space - the
# throughput ranking drives attach order and late-night menu discipline.
THROUGHPUT_SECONDS: dict[str, int] = {
    "No. 730 Chocolat Chaud (55% dark-milk)": 20,
    "No. 730 Signature Chaud (torched mallow + pistachio)": 35,
    "70% Single-Origin Dark (dairy-free/oat)": 22,
    "Single-Origin V60 (day only)": 180,
    "Chilled Canned Water (still/sparkling)": 5,
    "Batch-Brew Filter (morning)": 15,
    "Freedom Bakery Almond Croissant (morning)": 8,
    "Truffle Alpine Croque": 45,
    "Croque Monsieur": 45,
    "Warm Dark Choc & Pistachio Brioche Melt": 40,
    "Pistachio Baklava Duo (2 pcs)": 10,
    "Single-Origin Tasting Bar (80g)": 10,
    "Botanics Gift Tin (3-bar/dipped bites)": 20,
}


def gp_per_minute(sku: SKU) -> float:
    """Gross profit per staff-minute of service time."""
    return (sku.price - sku.cogs) / (THROUGHPUT_SECONDS[sku.name] / 60)


def sku_margin(sku: SKU) -> float:
    """Gross-margin fraction of a single SKU."""
    return (sku.price - sku.cogs) / sku.price


def _buckets() -> dict[str, list[SKU]]:
    return {
        "drinks_vat_std": [s for s in MENU if s.category == "drinks" and s.vat is VatClass.STANDARD],
        "drinks_water": [s for s in MENU if s.name.startswith("Chilled")],
        "food_hot": [s for s in MENU if s.category == "food"],
        "retail_choc": [s for s in MENU if s.category == "retail" and s.vat is VatClass.STANDARD],
        "baklava": [s for s in MENU if "Baklava" in s.name],
    }


def _bucket_cogs_ratio(skus: list[SKU]) -> float:
    """Price-weighted COGS / price for one bucket."""
    total_price = sum(s.price for s in skus)
    bucket_cogs = sum(s.cogs * (s.price / total_price) for s in skus)
    bucket_price = sum(s.price * (s.price / total_price) for s in skus)
    return bucket_cogs / bucket_price


def blended_cogs(with_waste: bool = False, tgtg: bool = False) -> float:
    """Blended COGS fraction across REVENUE_MIX buckets.

    Bucket COGS% is the price-weighted average of the SKUs inside it.
    Range check: gift-tin/bar-heavy mixes push this up ~1.5pts; the
    model uses this mix as the planning basis (26-27% all-in).
    """
    buckets = _buckets()
    blend = sum(share * _bucket_cogs_ratio(buckets[bucket]) for bucket, share in REVENUE_MIX.items())
    if with_waste:
        blend += WASTE_BUFFER_TGTG if tgtg else WASTE_BUFFER
    return blend


def vatable_revenue_share() -> float:
    """Share of gross revenue that is standard-rated (VATable)."""
    return sum(share for key, share in REVENUE_MIX.items() if key in ("drinks_vat_std", "food_hot", "retail_choc"))
