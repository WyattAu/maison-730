"""2026/27 UK parameter set — verified Dec 2026, sources inline.

Flags: [CONFIRMED] = verified against primary source Dec 2026.
       [ASSUME]    = planning assumption, revisit at diligence gate.
"""

from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class UK2026:
    # ---- Wages -------------------------------------------------------
    nlw_apr2026: float = 12.71  # NLW 21+, from 1 Apr 2026 (+4.1%). [CONFIRMED: gov.uk LPC recommendation, £12.71]
    nlw_apr2027: float = (
        13.21  # NLW 21+, from 1 Apr 2027 (+3.9%), announced 28 Oct 2026. [CONFIRMED: gov.uk LPC recommendation, £13.21]
    )

    # ---- Employer Class 1 National Insurance -------------------------
    ni_rate: float = 0.15  # employer NI rate. [CONFIRMED: gov.uk rates-and-thresholds-for-employers-2026-to-2027]
    ni_secondary_weekly: float = 96.0  # secondary threshold £5,000/yr = £96/wk, frozen to 2031. [CONFIRMED]
    ni_ust_year: float = (
        50_270.0  # Upper Secondary Threshold: the under-21 zero rate applies only up to here. [CONFIRMED]
    )
    # Under-21s (and apprentices under 25): employer NI = 0%.

    # ---- Employment Allowance ----------------------------------------
    employment_allowance: float = 10500.0  # one per business / connected group. [CONFIRMED: HMRC, max £10,500]

    # ---- Auto-enrolment pension (employer min 3%) ---------------------
    pension_employer_min: float = 0.03
    pension_band_lower_year: float = 6240.0  # qualifying earnings lower limit. [CONFIRMED: TPR, 2026/27 unchanged]
    pension_band_upper_year: float = 50270.0  # qualifying earnings upper limit. [CONFIRMED]
    pension_trigger_year: float = 10000.0  # jobholder trigger £10,000/yr. [CONFIRMED]

    # ---- Holiday pay --------------------------------------------------
    holiday_factor: float = (
        0.1207  # rolled-up accrual, irregular-hours/part-year workers (WTR reg 15B(3)(b)). [CONFIRMED]
    )
    # NB: rolled-up accrual requires genuinely variable-hours contracts
    # (zero-hours). Fixed-hours contracts must use pro-rata instead.

    # ---- VAT ----------------------------------------------------------
    vat_rate: float = 0.20
    # Compulsory registration counts TAXABLE turnover (zero-rated
    # supplies included). £90,000 frozen through 2027/28. [CONFIRMED: gov.uk Budget 2026 OOTLAR Annex A]
    vat_registration_threshold: float = 90000.0

    # ---- Glasgow licensing --------------------------------------------
    lhc_fee_3yr: float = 233.0  # Late Hours Catering licence, 3-year grant/renewal. [CONFIRMED: GCC fee schedule; NOTE: £97 is the 6-week TEMPORARY fee — no 1-year option exists]
    lhc_fee_temporary: float = 97.0
    # GCC policy: hours beyond 03:00 not generally granted outwith the
    # city centre. Model late close = 03:00 (2:45 fallback in diligence). [CONFIRMED: GCC LHC guidance]
    late_close_policy_cap: str = "03:00"

    # ---- Planning constants -------------------------------------------
    trading_weeks: int = 50  # closed Mon-Wed all year
    capex: float = 7200.0  # second-hand fit-out budget (£)
    cash_reserve: float = 2800.0  # retained from the £10k total budget
    vat_on_gross: float = 0.20 / 1.20  # output VAT as a share of gross-inclusive price (1/6)


UK = UK2026()


def assert_nlw_floor(base_hourly: float, u: UK2026 = UK) -> None:
    """Every rostered role must pay at least the in-force NLW floor."""
    if base_hourly < u.nlw_apr2026:
        raise ValueError(f"base £{base_hourly:.2f}/hr is below the Apr-2026 NLW of £{u.nlw_apr2026:.2f}/hr")
