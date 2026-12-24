"""The scenario set. Every scenario is named and documented in docs/04.

Historical naming from the conversation:
  A = Daytime Only, B = Full 4-day + evening, C = Surgical Peak,
  R = Refined (VAT-aware variants introduced by this repo).
"""

from .pnl import NO_BONUS, TIERED_LEAD_BONUS, Role, Scenario, compute
from .roster import ROSTER_CAPPED, ROSTER_FULL, Daypart
from .scenarios_evening import EVENING_SCENARIOS
from .vat import VatParams, VatStrategy

BASE_HOURLY = 15.00  # £/hr base pay, Apr-2026 roster year

VAT_NONE = VatParams(strategy=VatStrategy.NONE)
VAT_ABSORB = VatParams(strategy=VatStrategy.ABSORB)
VAT_REPRICE = VatParams(strategy=VatStrategy.REPRICE)  # +20% on VATable, 8% haircut

SCENARIOS: dict[str, Scenario] = {
    # --- original conversation models, kept for comparison ------------
    "A-day-only": Scenario(
        name="A-day-only",
        description="Thu-Sun daytime only (original Model A)",
        revenue=60_600,
        cogs_pct=0.30,
        base_hourly=BASE_HOURLY,
        hours=30.0,
        vat=VAT_NONE,
        bonus=NO_BONUS,
    ),
    "B-full-four-day": Scenario(
        name="B-full-four-day",
        description="Full 4-day + evening, 69 staff-hrs (original Model B)",
        revenue=137_600,
        cogs_pct=0.30,
        base_hourly=BASE_HOURLY,
        hours=69.0,
        vat=VAT_ABSORB,
        bonus=NO_BONUS,
    ),
    "C-surgical-30pct": Scenario(
        name="C-surgical-30pct",
        description="Surgical 45h/wk at 30% COGS (original Model C)",
        revenue=105_250,
        cogs_pct=0.30,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_FULL,
        vat=VAT_ABSORB,
        bonus=NO_BONUS,
    ),
    "C-surgical-26pct": Scenario(
        name="C-surgical-26pct",
        description="Model C with the 26% COGS trade engineering applied",
        revenue=105_250,
        cogs_pct=0.26,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_FULL,
        vat=VAT_ABSORB,
        bonus=NO_BONUS,
    ),
    # --- VAT-aware refined set (this repo's contribution) --------------
    "R-absorb-115k": Scenario(
        name="R-absorb-115k",
        description="Refined plan as proposed (£115k, tiered bonus) with VAT absorbed",
        revenue=115_000,
        cogs_pct=0.26,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_FULL,
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
    ),
    "R-cap-88k": Scenario(
        name="R-cap-88k",
        description="VAT-capped: hold revenue under £90k, trimmed daytime",
        revenue=88_000,
        cogs_pct=0.265,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_CAPPED,
        vat=VAT_NONE,
        bonus=TIERED_LEAD_BONUS,
    ),
    "R-cap-88k-ea": Scenario(
        name="R-cap-88k-ea",
        description="VAT-capped + Employment Allowance (standalone company case)",
        revenue=88_000,
        cogs_pct=0.265,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_CAPPED,
        vat=VAT_NONE,
        bonus=TIERED_LEAD_BONUS,
        employment_allowance=True,
    ),
    "R-reprice-115k": Scenario(
        name="R-reprice-115k",
        description="VAT-registered with +20% on VATable items, 8% demand haircut",
        revenue=115_000,
        cogs_pct=0.26,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_FULL,
        vat=VAT_REPRICE,
        bonus=TIERED_LEAD_BONUS,
    ),
    "R-signature-120k": Scenario(
        name="R-signature-120k",
        description="PLAN OF RECORD: signature-tier launch pricing, VAT priced in, two-role payroll",
        revenue=120_000,
        cogs_pct=0.26,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_FULL,
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
        roles=(
            # Day crew under 21: 0% employer NI, 38.7k-student catchment,
            # daytime only (no licensing/safety exposure). Lead/adult crew
            # owns nights + prep.
            Role("day-crew", 25.0, BASE_HOURLY, under_21=True),
            Role("senior-crew", 20.0, BASE_HOURLY + 0.50),  # 15h late + 5h prep, age premium
        ),
    ),
    "R-morning-pilot": Scenario(
        name="R-morning-pilot",
        description="PILOT: 07:30-10:30 Thu-Sun morning window added (+12h/wk, conservative demand)",
        revenue=135_000,
        cogs_pct=0.265,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_FULL,
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
        roles=(
            Role("morning+day-crew", 37.0, BASE_HOURLY, under_21=True),
            Role("senior-crew", 20.0, BASE_HOURLY + 0.50),
        ),
    ),
    "R-morning-7day": Scenario(
        name="R-morning-7day",
        description="7-day mornings: 07:30 open every day, full offer Thu-Sun (+22.5h/wk, conservative)",
        revenue=147_000,
        cogs_pct=0.265,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_FULL,
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
        roles=(
            Role(
                "morning-day-crew", 47.5, BASE_HOURLY, under_21=True
            ),  # 25 day + 12 Thu-Sun morning + 10.5 Mon-Wed morning
            Role("senior-crew", 20.0, BASE_HOURLY + 0.50),
        ),
    ),
    "R-monwed-full": Scenario(
        name="R-monwed-full",
        description="7-day mornings PLUS Mon-Wed full day (third rung: needs ~24/day Mon-Wed)",
        revenue=170_000,
        cogs_pct=0.265,
        base_hourly=BASE_HOURLY,
        hours=84.0,  # 45 core + 12 + 10.5 morning + 16.5 Mon-Wed day
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
        roles=(
            Role("day-crew-extended", 64.0, BASE_HOURLY, under_21=True),
            Role("senior-crew", 20.0, BASE_HOURLY + 0.50),
        ),
    ),
    "R-daily-19h": Scenario(
        name="R-daily-19h",
        description="7 days, 07:30-03:00 daily: demand-capped revenue vs full staffing (refuted proposal)",
        revenue=150_000,
        cogs_pct=0.27,
        base_hourly=BASE_HOURLY,
        hours=192.5,  # day 11.5h x 1 staff x 7 + night 8h x 2 staff x 7
        vat=VAT_ABSORB,
        bonus=TIERED_LEAD_BONUS,
        roles=(
            Role("day-crew-all-week", 80.5, BASE_HOURLY, under_21=True),
            Role("night-crew-all-week", 112.0, BASE_HOURLY + 0.50),
        ),
    ),
    # --- stress and year-2 ---------------------------------------------
    "R-cap-88k-stress": Scenario(
        name="R-cap-88k-stress",
        description="VAT-capped at -20% revenue (wet-summer downside)",
        revenue=70_400,
        cogs_pct=0.265,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_CAPPED,
        vat=VAT_NONE,
        bonus=TIERED_LEAD_BONUS,
    ),
    "R-midnight-clip": Scenario(
        name="R-midnight-clip",
        description="Licensing downside: late window clipped to 23:15-00:30 (536 GWR precedent)",
        revenue=62_200,
        cogs_pct=0.265,
        base_hourly=BASE_HOURLY,
        hours=29.0,  # capped roster with late cut from 15h to 5h
        vat=VAT_NONE,
        bonus=TIERED_LEAD_BONUS,
    ),
    "R-cap-88k-ea-y2": Scenario(
        name="R-cap-88k-ea-y2",
        description="Year 2 (from 1 Apr 2027): NLW £13.21 drag, wages +3.9%",
        revenue=88_000,
        cogs_pct=0.265,
        base_hourly=BASE_HOURLY,
        roster=ROSTER_CAPPED,
        vat=VAT_NONE,
        bonus=TIERED_LEAD_BONUS,
        employment_allowance=True,
        wage_index=1.039,
    ),
}

HEADER = [
    "Scenario",
    "Revenue",
    "Gross profit",
    "Overheads",
    "Wages",
    "Net VAT",
    "EA relief",
    "Lead bonus",
    "EBITDA",
    "RTC",
]


def run_all() -> list:
    return [compute(s) for s in SCENARIOS.values()]


def find(name: str) -> Scenario:
    return SCENARIOS[name]


SCENARIOS.update(EVENING_SCENARIOS)
