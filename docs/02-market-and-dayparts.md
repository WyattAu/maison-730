# 02: Market & Dayparts

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

**You cannot capture all the foot flow, and trying to would lower profit.** A 4×4 box has a physical queue cap (~40–60 orders/hour, only with <75s items), wage drag in dead hours, and a brand-coherence limit. The play is surgical dayparting.

## Resident pool (~57,200 within ~15 min walk)

| Neighbourhood | Population | Signal |
|---|---:|---|
| Hillhead & Woodlands | 22,834 | 30% aged 18–24; 26.5% minority ethnic (halal-friendly menu matters); low deprivation |
| Hyndland, Dowanhill & Partick East | 26,268 | Glasgow's highest educated-adult share; affluent professionals |
| Kelvindale & Kelvinside | 8,091 | 77% owner-occupied; gifting + morning-cacao buyers |

## Five foot-flow engines

| Engine | Volume | Use |
|---|---:|---|
| Hillhead Subway | ~1.83M boardings/yr (~5,000/day) | commuter morning wave |
| University of Glasgow | ~38,710 students + ~10,765 staff | daytime trade; **dips sharply mid-June–late Aug** |
| Glasgow Botanic Gardens | ~400k visits/yr, behind the box | weekend/sunny spikes; tourist gifting |
| Grosvenor Hotel | 97 rooms, 6 event suites (to 450) | check-out 11am, weddings, graduation gifting; **B2B favours channel** |
| Òran Mór | 500–550 club cap Thu–Sat till 3am; 360-seat auditorium; weddings to 250 | **the late-night wave is what makes the model work**; own their public calendar |

## Daypart map (refined)

| Window | Crowd | Menu | Staff |
|---|---|---|---|
| Thu–Sun day (winter 11:00–16:00, summer 10:30–18:00) | dog-walkers, Kelvinside locals, 11am check-outs, Botanics, *Play Pie & Pint* exits (~1:50pm) | full day menu incl. Signature Chaud | 1 |
| Fri–Sat 17:00–23:00 (pre-club warm-up; Òran Mór gig doors 19:00) | dinner/wedding guests, gig-goers | warm croque + brioche melt + chaud | 1 |
| Fri–Sat 23:15–03:00 (the contested-until-23:00 window is *ours* after, competitors all close at exactly 23:00) | One Mór 3am exit (500 cap) + Main Bar/Fonn Mór | **3-item express only** | 2 (speed + safety) |
| Mon–Wed | n/a | **CLOSED** (restock, prep off-site, Too Good To Go Sunday run) | 0 |

Marketing claim (competitor-verified, docs/10): **"the only non-chain food on Great Western Road after 23:00."** Never claim "evenings", 22:00–23:00 is contested by three independents.

**Correction vs the original plan:** the late shift was modelled to 3:15am. Glasgow City Council licensing policy does not generally grant late-hours catering beyond **03:00** outwith the city centre, the rosters here close at 03:00, with a 02:45 downside case held at the diligence gate (docs/07).

## Morning window (07:30–10:30): the evidence, and the pilot rule

**The premise needs one correction first: machine coffee IS open nearby from 06:00** (Costa Express inside the Co-op at 485 GWR and Tesco Express at 571 GWR, both ~150–250m east; the Costa shop at 471 GWR opens 07:00 weekdays). What is genuinely unavailable before 08:00 within ~300m: **hot food and any independent coffee**. The morning gap is narrower than "no shops open", and it is price-anchored by £2 machine coffee.

**Demand evidence for 07:30–10:30:**

| Source | Fact | Implication |
|---|---|---|
| SPT | Subway runs 06:30–23:40 Mon–Sat, 4-min headways **08:00–10:00** (6-min before 08:00); first Hillhead train 06:36/06:38 | real commuter wave through Hillhead (busiest West End station, ~400m walk from the corner), Thu–Sat mornings |
| SPT | **Sunday: no service until 10:00** | zero Sunday commuter wave; Sunday morning = dog walkers and garden strollers only |
| ONS Time Use Survey | mean away-from-home work start **09:13** (2015); out-of-home activity on a weekday climbs 07:50→09:00 (Mar 2023: 24%→42%) | the commute ramp builds 07:50–08:50 and peaks 08:00–10:00; a 07:30 open catches the early tail, not the peak |
| Glasgow Botanic Gardens | open from 07:00 daily, free entry | morning dog-walker/gate traffic passes the door; a non-commuter tranche the commuter timing ignores |
| Competitors (docs/10) | Cottonrake 8:00, its café 8:30, Subway 8:00, GDK 11:00, Papercup 9:00 | before 08:00: no hot food, no independent coffee in the catchment |
| Tenant history | all 4 predecessors opened 9:00 or later (Butter Box 9–4) | morning demand at this exact spot is unproven; nobody ever tested 07:30 |

**The economics (model output, locked in tests):**

| Measure | Value |
|---|---:|
| Added wage-hours | 12h/wk (under-21 day crew) ≈ **+£10.4k/yr** |
| Marginal break-even revenue | **~£17.7k/yr = £88/day = ~15 orders/day** at a £6 morning ticket |
| Conservative demand (+£15k/yr) | **−£1,529/yr** (slightly negative) |
| Success demand (+£25k/yr, ~20/day) | **≈ +£4.7k/yr** |
| No espresso CapEx required | batch brew (£3.00) + bought-in croissant (£3.80, zero-rated ambient) |

**The pilot protocol (07:30 start is the operator decision; the count is the referee):**

1. **Open 07:30 Thu–Sat, 08:00 Sun** (Sunday has no commuter wave until 10:00; 08:00 Sunday still catches gardens traffic). Rationale for 07:30 over 08:00: it captures the 07:15–07:50 pre-8am commute tranche for workers on 08:00 starts, plus the early dog-walker cohort. National timing evidence (V-14) shows the commute *peak* is 08:00–10:00, so the 07:30 tranche is the early tail: **ASSUMED A-3**, and the extra half-hour costs only 2 staff-hrs/wk ≈ **£1,944/yr ≈ 2.3 orders/day** (D-8) , nearly free as a demand-measurement window.
2. **Count hourly POS buckets** (07:30–08:00, 08:00–09:00, 09:00–10:30) plus orders/day. Winter mornings (dark until ~08:45 Nov–Jan) are structurally weaker: if the pilot runs Oct–Mar, judge it on the April figures, not the January ones.
3. **Decision rule**: ≥15 orders/day average by week 3 → morning window becomes permanent (add to plan of record). Keep the 07:30 start only if the **07:30–08:00 bucket averages ≥2 orders/day** (that is its self-funding threshold, D-8); otherwise shift the start to 08:00 and keep the window. **<10 orders/day → revert to 10:30**; the window does not pay its wages.
4. Staffing note: a 07:30 Thursday start clashes with morning lectures for the under-21 student crew; the morning shift needs either a dedicated early hire or a senior split shift. Solve this before the pilot, not during.

The morning window is a **measured bet, not a plan assumption**: at 15+ orders/day it adds ~£4–5k/yr; below 10 it subtracts ~£3k. The count decides (register A-3).

## Hours-demand inventory: why "07:30–03:00, seven days" fails quantitatively

Opening 19.5 hours a day, 7 days a week, means **192.5 staff-hours/week**: day 11.5h × 1 staff + night 8h × 2 staff, × 7 days, against the plan's 45. Wages at the two-role rates: **£184,250/yr**, which is **123% of demand-capped revenue** (£150,000/yr is the generous ask). Model output (`R-daily-19h`): **EBITDA −£108,093/yr, P(loss) = 100%, break-even £328,495/yr ≈ 118 orders/day** at the blended ticket over 350 trading days (7 days × 50 weeks), 2.7× the plan of record's annual order count, and roughly the entire branded turnover of a mid-size café.

Where the hours are dead (staffed-hours vs evidence of demand):

| Block | Staffed-hrs/wk | Demand evidence | Verdict |
|---|---:|---|---|
| Day Thu–Sun 07:30/10:30–19:00 | 25 | gardens gate, check-outs, students (31–33 term-wks) | **live** |
| Morning window (pilot) | 12 | subway 06:36 + 4-min peak headways; gardens 07:00; 15 orders/day to clear | pilot-grade |
| Evening Fri–Sat 19:00–23:00 | 12 | gig doors 19:00, Grosvenor dinners | live |
| **Evening Sun–Thu** | 20 | no anchor; pubs/restaurants own this window | **dead** |
| Late Fri–Sat 23:00–03:00 | 15 | One Mór to 03:00, 12–13 waves/month | **live, the engine** |
| **Late Sun–Wed** | 16 | Òran Mór club is Thu–Sat only; West End streets empty | **dead** |
| **Day Mon–Wed** | 16.5 | students only, 31–33 wks/yr; 4 tenants died here | **marginal** |

Roughly 50–56 of the 192.5 added hours have no demand story, and the wage bill for the dead hours alone (~£55k/yr) exceeds the entire plan-of-record EBITDA. Student demand corrects to: UofG is a 15-minute walk off the desire line, in-session only ~60% of the year, and skews to £2 machine-coffee price points at 8am. It supports a *term-time daytime* add-on at best, not a 19.5-hour day.

Student-facility demand, quantified honestly: even capturing 1% of the 49,500 campus population daily = 495 orders/day, which would be wonderful and is fantasy; realistic walk-in capture for a 4ft box off the main desire line is single-digit to low-tens per morning, which the pilot count will measure.

**The defensible expansion ladder**: "open every day" is achievable as *7-day mornings* (rung 2 breaks even at ~16 orders/day Mon–Wed), while *03:00 every night* stays refuted:

| Rung | Added staff-hrs/wk | Added wages/yr | Break-even on the added hours | EBITDA (conservative demand) |
|---|---:|---:|---|---:|
| 0: Core Thu–Sun (day + late) | 45 | n/a | n/a | £16,721 |
| 1: Mornings Thu–Sun 07:30–10:30 | +12 | +£10.4k | 15 orders/day (docs/09 §4) | £15,193 |
| 2: **Mon–Wed mornings 07:30–13:00 = open 7 days** | +10.5 | +£9.1k | **~16 orders/day Mon–Wed** | £13,623 |
| 3: Mon–Wed full day to ~16:00 | +16.5 | +£14.1k | ~26 further orders/day Mon–Wed | £12,767 |
| REFUTED: 19.5h × 7 days | +147.5 | +£143k | ~118 orders/day | **−£108,093** |

Each rung is adopted only on its own POS counts (pilot protocol above, docs/13 A-3); no rung is committed before the previous one clears its threshold.



## Two structural demand facts the plan must respect



1. **Summer dip (mid-June–late Aug):** students leave, tourists peak. Pivot retail shelf to "Scottish craft chocolate, gift tins for the journey home" (Grosvenor + Botanics traffic), keep iced dark chocolate + croques. Schedule staff holidays into the dip, the 12.07% rolled-up accrual funds this naturally.
2. **Òran Mór calendar ownership:** their gig/wedding schedule is public months ahead. Only extend hours on sold-out nights and bank-holiday/graduation weekends. Thursday late-night was stress-tested at ~£168 wages against ~£157 gross profit, **cut it; keep it only on sold-out-gig exceptions.**

## Revenue density honesty

£120k/yr on the 45h roster = **£53 per staff-hour** (plan of record; signature-tier tickets, two-role payroll at £41,061 = labour 34.2%, in band). That is achievable only if late-night conversion is strong (the 3am exit is the engine; the box closes with it) and the average ticket holds ~£8.90 late / £6.80+ day. The VAT-capped £88k scenario on the 39h roster = £45/staff-hour but runs labour at 42.9% of revenue (docs/11 §1), above the sector band. If the club-exit observation walk (docs/07) shows weaker conversion, cut daytime hours further, not the nights.
