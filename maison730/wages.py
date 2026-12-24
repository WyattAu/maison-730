"""True cost of an employed hour: NI, pension, holiday accrual.

Method notes:
  * Payroll is weekly — the NI secondary threshold is a weekly amount
    (£96), and kiosk rosters vary by shift, so weekly is both the
    natural pay period and the accurate basis for variable-hours staff
    (someone doing 6h/wk at £14 = £84 < £96 attracts no employer NI at
    all; an annualised calculation would wrongly charge it).
  * Holiday pay accrues at 12.07% (rolled-up, irregular-hours workers,
    WTR reg 15B(3)(b)). Requires genuinely variable contracts.
  * Holiday pay IS pay: pensionable and NI-able when paid, so the NI
    base is base + holiday.
  * Employer NI: 15% above £96/wk; under-21s pay 0% only up to the Upper
    Secondary Threshold (£50,270/yr), so the exemption is capped, not assumed.
  * Pension: auto-enrolment triggers above £10,000/yr; employer pays
    min 3% of qualifying earnings (£6,240-£50,270 band).
  * Employment Allowance: modelled at scenario level (standalone vs
    connected-company), NOT here — it reduces annual NI due, up to
    £10,500.
"""

from dataclasses import dataclass

from .constants import UK, UK2026


@dataclass(slots=True, frozen=True)
class LoadedHour:
    base: float
    holiday: float
    ni: float
    pension: float
    total: float  # fully-loaded £ per worked hour

    def __str__(self) -> str:
        return (
            f"£{self.base:.2f} + holiday £{self.holiday:.2f} + NI £{self.ni:.2f}"
            f" + pension £{self.pension:.2f} = £{self.total:.2f}/hr"
        )


def _components_tuple(
    base_hourly: float,
    hours_per_week: float,
    *,
    under_21: bool = False,
    u: UK2026 = UK,
) -> tuple[float, float, float, float]:
    """(base, holiday, NI, pension) per week - the hot path (no dict)."""
    base_week = base_hourly * hours_per_week
    holiday_week = base_week * u.holiday_factor

    ni_base_week = base_week + holiday_week  # holiday pay is NI-able when paid
    if under_21:
        ni_week = u.ni_rate * max(0.0, ni_base_week - u.ni_ust_year / 52.0)
    else:
        ni_week = u.ni_rate * max(0.0, ni_base_week - u.ni_secondary_weekly)

    pensionable_year = (base_week + holiday_week) * 52.0
    if pensionable_year > u.pension_trigger_year:
        qualifying_week = (
            max(
                0.0,
                min(pensionable_year, u.pension_band_upper_year) - u.pension_band_lower_year,
            )
            / 52.0
        )
        pension_week = u.pension_employer_min * qualifying_week
    else:
        pension_week = 0.0

    return base_week, holiday_week, ni_week, pension_week


def weekly_components(
    base_hourly: float,
    hours_per_week: float,
    *,
    under_21: bool = False,
    u: UK2026 = UK,
) -> dict[str, float]:
    """Weekly employer cost components in £/week for a role."""
    base_week, holiday_week, ni_week, pension_week = _components_tuple(
        base_hourly, hours_per_week, under_21=under_21, u=u
    )
    return {
        "base_week": base_week,
        "holiday_week": holiday_week,
        "ni_week": ni_week,
        "pension_week": pension_week,
    }


def loaded_hour(
    base_hourly: float,
    hours_per_week: float,
    *,
    under_21: bool = False,
    u: UK2026 = UK,
) -> LoadedHour:
    """Fully-loaded cost per worked hour for a role at this weekly
    schedule. Load factor lands ~30% of base for a 45h/wk role (holiday pay is NI-able)."""
    base_week, holiday_week, ni_week, pension_week = _components_tuple(
        base_hourly, hours_per_week, under_21=under_21, u=u
    )
    total_week = base_week + holiday_week + ni_week + pension_week
    return LoadedHour(
        base=base_hourly,
        holiday=holiday_week / hours_per_week,
        ni=ni_week / hours_per_week,
        pension=pension_week / hours_per_week,
        total=total_week / hours_per_week,
    )
