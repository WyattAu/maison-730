"""Rosters. Staff-hours are computed from dayparts — never hand-entered.

Licensing correction baked in: Glasgow City Council policy does not
generally grant late-hours catering beyond 03:00 outwith the city
centre, so the late shift closes at 03:00 (the original plan's 3:15am
finish was both ungrantable and arithmetically wrong — it silently
assumed 43-45 staff-hours where the real rosters are 45 and 38).

ROSTER_FULL — the surgical 45h/wk roster:
  day trade 25h + late trade 15h (3.75h x 2 staff x 2 nights) + prep 5h
ROSTER_CAPPED — the VAT-capped variant (hold revenue under £90k):
  trimmed daytime (low £/hr) + full late nights (high £/hr).
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Daypart:
    name: str
    hours: float  # hours per shift
    staff: int  # staff on this daypart


ROSTER_FULL: tuple[Daypart, ...] = (
    Daypart("Thu day 11:00-16:00", 5.0, 1),
    Daypart("Fri day 11:00-17:00", 6.0, 1),
    Daypart("Fri late 23:15-03:00", 3.75, 2),
    Daypart("Sat day 10:30-18:00", 7.5, 1),
    Daypart("Sat late 23:15-03:00", 3.75, 2),
    Daypart("Sun 10:30-17:00", 6.5, 1),
    Daypart("Prep / restock / deep clean", 5.0, 1),
)

ROSTER_CAPPED: tuple[Daypart, ...] = (
    Daypart("Thu day 11:00-15:00", 4.0, 1),
    Daypart("Fri day 11:00-16:00", 5.0, 1),
    Daypart("Fri late 23:15-03:00", 3.75, 2),
    Daypart("Sat day 10:30-16:30", 6.0, 1),
    Daypart("Sat late 23:15-03:00", 3.75, 2),
    Daypart("Sun 10:30-15:30", 5.0, 1),
    Daypart("Prep / restock / deep clean", 4.0, 1),
)


def staff_hours(roster: tuple[Daypart, ...]) -> float:
    """Paid staff-hours per week: hours x staff per daypart."""
    return sum(dp.hours * dp.staff for dp in roster)
