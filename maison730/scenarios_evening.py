"""Evening-daypart disambiguation scenarios (docs/04 §2b).

The daypart table books a Fri/Sat evening the plan-of-record roster
lacks; these two readings price the alternatives. Kept separate from
scenarios.py to stay inside the module-size budget.
"""

from .pnl import TIERED_LEAD_BONUS, Role, Scenario
from .roster import ROSTER_FULL
from .vat import VatParams, VatStrategy

BASE_HOURLY = 15.00
VAT_ABSORB = VatParams(strategy=VatStrategy.ABSORB)

EVENING_SCENARIOS: dict[str, Scenario] = {
    # --- evening-daypart disambiguation (the daypart table staffs a
    # Fri/Sat 17:00-23:00 evening the plan-of-record roster lacks) -----
    "R-evening-staffed": Scenario(
        name="R-evening-staffed",
        description="READING A: staff the booked evening (senior role 32.5h = late+prep+evening)",
        revenue=120_000,
        cogs_pct=0.26,
        base_hourly=BASE_HOURLY,
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
        roles=(
            Role("day-crew", 25.0, BASE_HOURLY, under_21=True),
            Role("senior-crew", 32.5, BASE_HOURLY + 0.50),
        ),
    ),
    "R-no-evening": Scenario(
        name="R-no-evening",
        description="READING B: drop the evening trade (12% of revenue) and keep the roster",
        revenue=105_600,
        cogs_pct=0.26,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_FULL,
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
        roles=(
            Role("day-crew", 25.0, BASE_HOURLY, under_21=True),
            Role("senior-crew", 20.0, BASE_HOURLY + 0.50),
        ),
    ),
}
