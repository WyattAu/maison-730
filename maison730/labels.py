"""Label impacts: which food claims help EV and which cost it.

Every claim on the hatch or packaging is scored on four axes:
    reach      share of the local catchment the label addresses
               (A-marked estimates; halal uses the verified 26.5%
               minority-ethnic share, docs/02)
    credibility  can we actually meet the claim in a 4x4ft box? (0-1)
    cost       annual cost pressure as a fraction of plan EBITDA
    legal_risk exposure if the claim is wrong (misrepresentation,
               allergen liability, trading standards)

EV score = 0.5*reach*credibility - 0.3*cost - 0.2*legal_risk
(weights A-marked planning assumptions; the register rule applies: every
label carries an evidence marker and a verdict).

Hard law: the UK allergen list is FOURTEEN (celery, cereals containing
gluten, crustaceans, eggs, fish, lupin, milk, molluscs, mustard, peanuts,
sesame, soybeans, sulphites, tree nuts) under the Food Information
Regulations + Natasha's Law. A "13 allergens" list would itself be a
compliance error. Nut-free is impossible to guarantee here and must
never be claimed.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class LabelImpact:
    label: str
    reach: float  # A
    credibility: float
    cost: float  # fraction of plan EBITDA per year
    legal_risk: float
    verdict: str
    evidence: str  # V/D/A + pointer

    def ev(self) -> float:
        return 0.5 * self.reach * self.credibility - 0.3 * self.cost - 0.2 * self.legal_risk


LABELS: tuple[LabelImpact, ...] = (
    LabelImpact(
        "Halal-friendly ingredients (no pork/alcohol/gelatin; never 'certified')",
        reach=0.265,
        credibility=0.90,
        cost=0.02,
        legal_risk=0.10,
        verdict="STATE NATURALLY on the menu (halal-friendly), never 'halal certified' without a certifier",
        evidence="V catchment (26.5% minority ethnic, census) + A reach",
    ),
    LabelImpact(
        "Local / traceable origins (Scottish milk, Freedom Bakery, single-origin couverture)",
        reach=0.15,
        credibility=0.95,
        cost=0.01,
        legal_risk=0.02,
        verdict="USE: provenance is the brand's core story and costs nothing",
        evidence="V suppliers (docs/22) + A reach",
    ),
    LabelImpact(
        "Vegan option (70% dark chaud with oat)",
        reach=0.03,
        credibility=0.95,
        cost=0.01,
        legal_risk=0.02,
        verdict="CLAIM on that one drink (it is already vegan)",
        evidence="V menu (dairy-free/oat) + A reach",
    ),
    LabelImpact(
        "Vegetarian croque (microbial-rennet melter)",
        reach=0.08,
        credibility=0.50,
        cost=0.40,
        legal_risk=0.15,
        verdict="GATED on a wholesale quote <£20/kg: at retail cheese prices it costs ~£19k/yr (D13)",
        evidence="D cost (docs/22) + A credibility",
    ),
    LabelImpact(
        "Full 14-allergen matrix (legal, not optional)",
        reach=0.0,
        credibility=1.0,
        cost=0.02,
        legal_risk=-0.30,
        verdict="MANDATORY: laminate behind the counter + hatch notice; PPDS audit of anything packed pre-order",
        evidence="V law (docs/06 §5)",
    ),
    LabelImpact(
        "Nutrition claims (high protein / iron / vitamins)",
        reach=0.02,
        credibility=0.30,
        cost=0.15,
        legal_risk=0.20,
        verdict="AVOID on the menu: FSA conditions need per-portion analysis for negligible pull",
        evidence="A",
    ),
    LabelImpact(
        "Kosher",
        reach=0.005,
        credibility=0.0,
        cost=0.10,
        legal_risk=0.15,
        verdict="AVOID: no certification path for a mixed menu; tiny reach",
        evidence="A",
    ),
    LabelImpact(
        "Gluten-free",
        reach=0.05,
        credibility=0.10,
        cost=0.10,
        legal_risk=0.25,
        verdict="AVOID the claim (sourdough box, shared press); the allergen matrix is the honest surface",
        evidence="A",
    ),
    LabelImpact(
        "Nut-free",
        reach=0.05,
        credibility=0.0,
        cost=0.0,
        legal_risk=0.35,
        verdict="NEVER claim: pistachio is on the menu; the matrix plus 'may contain' discipline is the answer",
        evidence="V (docs/06 §5)",
    ),
)


def rank() -> list[LabelImpact]:
    return sorted(LABELS, key=lambda l: l.ev(), reverse=True)


def claim_set() -> list[str]:
    """Labels whose verdict starts with an affirmative (USE/CLAIM/STATE/MANDATORY)."""
    affirm = ("USE", "CLAIM", "STATE", "MANDATORY")
    return [l.label for l in rank() if l.verdict.split(":")[0].startswith(affirm)]
