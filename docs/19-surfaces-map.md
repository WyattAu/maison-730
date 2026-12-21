# 19: Surfaces Map (every angle of evidence for this business)

**Verdict: the business has 9 classes of evidence surface. Three are already mined to decision-grade (property/ownership, competitor identity, licensing policy); the highest remaining value is competitor filed accounts (free at Companies House, now demonstrated) and hourly demand calibration (composed in `demand_shape.py`, grounded by post-launch POS counts). OSINT proper covers only a thin slice: DNS/WHOIS/Wayback for the corporate trail, nothing for demand.**

*Doc control: v1.0, 2026-12-21, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## 1. Macro surfaces (national / regional economy)

| Surface | What it yields | Access | Feeds |
|---|---|---|---|
| NLW path (gov.uk) | wage escalator: £12.71 → £13.21 (Apr 2027) | free, verified | wages.py, year-2 scenarios (V-1) |
| Employer NI/EA rules | payroll structure (two-role, under-21 exemption) | free, verified | wages.py (V-2/V-3) |
| VAT threshold | £90k cap incl. zero-rated, frozen | free, verified | vat.py (V-6) |
| ONS consumer prices / food CPI | pass-through and menu pricing | free | docs/11 §4 (V-16) |
| ONS survival rates (SIC 56) | 54.9% @3yr, 32.9% @5yr base rate | free, verified | docs/11 §2 (V-15) |
| Glasgow tourism (31.5M visitors, +15.8% YoY) | upside marker for gifting/tourist season | free | docs/02 (A: figure unverified against a primary VisitScotland source) |
| Interest rates / VWRL returns | opportunity cost of capital | IBKR, done | docs/09 §7 (V-17) |
| Scottish rates policy (SBBS, RHL multiplier) | rates exposure | free | overheads |
| April 2026 SSP day-one | sick-pay cost shock | free | risk R12 |

## 2. Micro surfaces (operational economics)

| Surface | What it yields | Access | Feeds |
|---|---|---|---|
| Daypart demand curves | when the box earns (hourly) | `demand_shape.py` composer; POS after launch | rosters, expansion ladder |
| Queue theory (40-60 orders/hr single hatch) | throughput cap | benchmark | feasibility, A-8 |
| Basket / attach rates | modifiers, combos uplift | POS after launch | revenue |
| Price ladder vs comparables | headroom: chaud £4.80 (traffic-builder: below chain luxury, 0th pct), croque £9 (open), signature £6.50 (specialist band) | docs/10-11 | pricing |
| Elasticity | response to VAT-in-prices / signature tier | month-1 A/B post-launch | VAT strategy (A-4) |
| Wage/sales ratio (sector 30-35%) | staffing efficiency target | docs/11 §1 | rosters |
| Waste dynamics (2.5% → 1.5% with TGTG) | COGS buffer realism | waste log | A-12 |

## 3. Competitor finances surface (Companies House, free, now demonstrated)

| Target | Company | Filing | What it shows |
|---|---|---|---|
| The Butter Box operator | Oui Knob Of Butter Ltd SC723759 | total exemption full accounts (iXBRL read) | FY25: equipment additions **£15,363** (fit-out, > our £7.2k CapEx), tangible NBV £18,860, stocks £1,500, **VAT recoverable £4,330 (VAT-registered)**, trade creditors £11,678, other loans £10,251, directors' loans £1,271, 1 avg employee, going concern clean. No P&L filed (s444(1)) |
| Bakery anchor | COTTONRAKE LIMITED SC452226 | FY25 total exemption full accounts (iXBRL read) | net assets **£114,502**; stocks jumped £5.1k to **£42.1k**; **intercompany debtors £267k**; cash £7.4k; bank loans/overdrafts **~£99k**; **taxation & social security creditor £77.6k**; trade creditors £30.7k; tangible assets £55.7k. A real multi-site bakery, leveraged, no P&L filed. VAT GB183355105 |
| Cafe holdco | COTTONRAKE CAFE LTD SC763249 | accounts at CH | the 717 GWR cafe as a separate entity |
| Heritage trust (not the letting landlord) | CDESPT SC198519 | total exemption full accounts | the trust's scale (charity SC029244: £2,020 income FY25); enforces exterior restrictions while Macphail lets the box (docs/13 V-20/V-25) |
| Cheese Box operator | CHEESE BOX LTD SC806781 (inc. Apr 2024, Glasgow, SIC 56103, PSC Kieszek + Masian) | accounts to 30 Apr 2025 filed | the referral source's scale (next pull) |
| Converter | `maison730/accounts.py` | parses filed iXBRL into estate.data JSON (tested on the two filings in `data/raw/`, output `data/competitor-accounts.json`) | makes every future pull a one-liner |

**Lesson from the Butter Box accounts:** a one-employee micro operator can be VAT-registered, spend £15k on a 4ft box fit-out, and survive on supplier credit and loans. It also means the previous tenant's cost base was roughly double the plan's, which is a caution against assuming £7.2k buys the same finish.

## 4. Property / title surfaces

| Surface | What it yields | Access | Status |
|---|---|---|---|
| Companies House landlord records | Macphail Property Services SC538395 (V-25) | free | done |
| Alamy captions / press | Wilson St box "propriété Macphail" 2019 (V-24) | free | done |
| SAA valuation roll | proprietor/tenant/occupier per subject | free, JS app (phone browser) | pending |
| Registers of Scotland (ScotLIS) | head title + burdens | ~£15 search | if SAA is blank |
| Glasgow Times 2011 / Herald 2005 | 1994 handover to GBPT + CDESPT (V-23) | free | done |
| Gumtree 2017 ad | £5,220/yr rent anchor | URL in docs/13 V-20; page not archived | done |

## 5. Demand / footfall surfaces (hourly question)

| Surface | Yields | Access | State |
|---|---|---|---|
| SPT subway (5,000 entries/day, 4-min peaks 08-10 & 16-19, Sunday 10:00 start) | commuter wave | free, verified (V-9) | shape ASSUMED in `demand_shape.py` |
| Òran Mór calendar (One Mór to 03:00, 12-13 waves/month) | late-night burst | free (V-11) | modelled |
| Botanic Gardens (400k visits/yr, 07:00-dusk) | daytime base | free (V-10) | modelled |
| Google Popular Times (Hillhead station, Grosvenor, Cottonrake) | hourly busyness shape, relative 0-100 | phone/browser | **next: calibrates the shape** |
| UBDC CCTV counts (Glasgow cameras) | real hourly pedestrian counts if a West End camera covers GWR | open data API | pending check |
| Weather (sunset, wet hours) | daylight gating + rain discount | free | modelled (`SUNSET_BY_MONTH`) |
| Site observation walks | actual counts at the box, 2 nights | your time | scheduled (docs/07) |

**Honest limit:** "actual footfall down to the hour for every day" is not published anywhere; the composer estimates it from anchored totals (subway, gardens, club) and calibratable shapes. The kiosk POS after launch is the only ground truth.

## 6. Labour surfaces

| Surface | Yields | Access |
|---|---|---|
| UofG student population (38,710 + 31-33 term weeks) | day-crew pool, term swing | free (V-12) |
| Under-21 NI exemption | payroll design | verified (V-2) |
| NLW / vacancy competition from West End cafes | hiring price | press |
| Play pie trust / no-show exposure | cover shock in MC (25%) | modelled |

## 7. Digital surfaces

| Surface | Yields | Access |
|---|---|---|
| Google Maps listing status | occupancy signal ("permanently closed", evidence archived) | done (V-22) |
| Google reviews counts | turnover proxy for competitors | next |
| Deliveroo/Uber Eats menus | price comparables, +35% markup evidence | done for 2 venues (docs/10) |
| Instagram follower/last-post | closure date, brand strength | next |
| Wayback Machine | dead listings, old rents | next |

## 8. Capital & tax surfaces

| Surface | Yields | Access |
|---|---|---|
| Employment Allowance opinion | +£4,197 capped / +£1,625 plan of record if standalone | accountant (A-6) |
| VAT strategy (cap/absorb/signature) | ±£10k/yr swing | model + docs/15 D3 |
| SEIS/EIS investor reliefs | equity raise option (the Homebite suite had a SEIS memo) | optionally, if raising |
| Corporation tax (19%) | post-EBITDA framing | trivial at this scale |

## 9. Risk / insurance surfaces

| Surface | Yields | Access |
|---|---|---|
| Insurer appetite for late-night lone worker | premium, conditions | broker quote |
| Licensing committee papers | refusal precedents (536 GWR, Royal Shawarma) | done (docs/11 §8) |
| CCTV/GDPR obligations | fixed overhead line | verified in overheads |

## The three highest-value next moves (ranked by EV)

1. **Pull Cottonrake + Cheese Box filed accounts** (free): the bakery anchor's numbers validate daytrade revenue ceilings.
2. **Google Popular Times for Hillhead station** via the phone: replaces the assumed subway shape with observed hourly busyness; then re-run `demand_shape.composite`.
3. **Wayback the 2017 Gumtree ad**: the only direct rent evidence for this exact box, and a rent negotiation anchor.
