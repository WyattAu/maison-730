"""The evening-daypart readings, as a filtered view of the loaded table.

Since C6 step 2 the whole scenario table lives in data/scenarios.seed.json
(loaded by scenarios.py); this module keeps the named subset that the
evening analysis (docs/04 §2b) and the scaling model use.
"""

from .scenarios import SCENARIOS

EVENING_SCENARIOS = {
    name: SCENARIOS[name]
    for name in ("R-evening-staffed", "R-no-evening")
    if name in SCENARIOS
}
