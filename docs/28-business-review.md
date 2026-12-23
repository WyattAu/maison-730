# 28: Business Review (the whole analysis, in one place)

**Verdict: a sound micro-business with a real but modest return. Small capital (£7,200), cheap rent (£7,500 ceiling, ~6% of revenue), 81-83% gross margin on the hero drink, and a plan-of-record EBITDA of £16,721 (RTC 232%, Monte-Carlo P(loss) 11%). The profit is concentrated in the late window, so the late-hours licence is the business: expected EBITDA across grant outcomes is £11,872 and a refusal leaves £1,005. Pursue only through the four gates in docs/07.**

*Doc control: v1.0, 2026-12-23, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## 1. The evidence base

| Surface | What we have | Class |
|---|---|---|
| Site and box | Cat B listed (LB32515); Macphail is the letting landlord, CDESPT holds the heritage interest, GCC owns the gardens strip; the Butter Box permanently closed, the box vacant | V (docs/13 V-20 to V-25) |
| Rent | 2017 Gumtree ask £100/wk, £5,220/yr; plan budgets £7,500 as the conservative ceiling | V anchor, A budget (A-9) |
| Demand | 57,200 residents within ~15 min; 38.7k students; Hillhead subway; One Mór the only West End venue open to 03:00 (12-13 waves/month) | V counts, A conversion |
| Competition | 14 venues profiled: three independents close at exactly 23:00, only Cuvée trades later (01:00); Toastie Kitchin opened Byres Rd Dec 2026 | V (docs/10) |
| Finances | Cottonrake net assets £114,502 with 22 employees; the Butter Box's £15,363 fit-out; ONS survival 54.9% at 3 years, 32.9% at 5 | V (filed accounts, ONS) |
| Suppliers | 31 suppliers, 36 quotes; Callebaut 70-30-38 at £11.80/kg, CFW 811 at £10.26/kg; machines: used Buffalo press £129.99, new Adexa dispenser £194 | V (market listings) |
| Law | 14 allergens, hot takeaway standard-rated, £90,000 threshold counts zero-rated supplies, NLW £12.71 with the UST cap, EA £10,500 | V |

## 2. The plan of record, as the model computes it

| Line | Value |
|---|---:|
| Revenue | £120,000 |
| COGS at 26% | (26% of revenue) |
| Wages (NI, pension, holiday included) | −£41,061 |
| Overheads | −£17,770 |
| VAT (absorbed in the price) | −£11,971 |
| **EBITDA** | **£16,721** |
| Return on capital (fit-out £7,200) | 232% |
| Break-even | £90,712 (24% margin of safety) |
| Monte Carlo mean / median / P(loss) | £11,995 / £13,250 / 11% |
| Monte Carlo p5 / worst | £-6,326 / £-16,282 |

Labour is 34.2% of revenue at the plan, 42.9% at the £88,000 cap and 38.0% at £115,000; the sector band is 30-35%, which is why the plan is the premium-priced one.

## 3. The licence ladder (the dominant risk)

| Grant | Probability | EBITDA |
|---|---:|---:|
| Refused | 10% | £1,005 |
| Midnight | 12% | £4,117 |
| 01:00 | 10% | £8,381 |
| 02:00 | 23% | £12,672 |
| 03:00 | 45% | £16,721 |
| **Expected** | | **£11,872** |
| **Expected, with the five levers** | | **£13,953** |

Evidence: GCC policy caps non-city-centre late hours at 03:00; 536 GWR was refused past midnight in Aug 2025 and granted 11:30pm on resubmission; Royal Shawarma refused Sep 2026 on resident objection. The pre-application meeting is the highest-value hour in the project because it replaces the prior with the officer's actual position.

## 4. The evening question

The daypart table books Fri-Sat evening trade (12% of revenue) that the plan roster does not staff:

| Reading | EBITDA |
|---|---:|
| Owner works the evenings (the headline) | £16,721 |
| Paid evening cover | £4,888 |
| Drop the evening trade | £8,623 |

The evening earns roughly a third of the late window per staff-hour. Until the owner chooses, the headline is labelled owner-staffed evenings (docs/04 §2b).

## 5. Why the numbers still look good

Rent is cheap, capital is tiny, margins are high, and the downside is bounded: the refusal case still earns £1,005 and the worst simulated year is £-16,282, roughly the fit-out plus a few months of rent. The box does not need to be a great business to be a good one; it needs the licence and a counted-late-window proof.

## 6. What would change the answer, in order

1. **Licence outcome.** A 02:00 grant costs the difference between the 03:00 and 02:00 rows; a midnight grant costs the difference to the midnight row. Nothing else comes close.
2. **Evening hours.** Owner-staffed or not is the difference between the headline and £4,888.
3. **Late-window conversion.** Capacity is not the constraint (30% of the single-queue cap); conversion is, and it is untested until a counted Friday night.
4. **VAT position.** Registered at £120k with prices set for it; below the threshold at £88k with 42.9% labour.
5. **The box itself.** Electrical capacity, damp and the lease terms are unmeasured, and any of them could cost more than a year's rent.

## 7. Decisions already made, and the next ones

Made: signature-tier launch pricing (EV +£5,172 over absorbing VAT); apply for 03:00 (EV +£2,082 from the levers); do not cut the baklava price (break-even elasticity −1.86); reject the vegetarian claim at retail cheese prices (−£19,310/yr until wholesale is under £20/kg).

Next: chase the Macphail reply (28 Dec phone, 4 Jan written); book the licensing pre-app; settle the evening-hours reading; count one Friday night.

## 8. The honest summary

It is a job you own the assets of, not a passive investment: £16,721 at plan on £7,200 of capital, with an 11% chance of a losing year and a floor near £1,005 if the licence is refused. The model, the decision database and this document exist so that only three unknowns stand between the plan and the money: the lease, the licence, and the tax position.
