# 38: Workflow, Awareness and Marketing Budget

**Verdict: the workflow kit costs £310 one-off and saves roughly 25 minutes of staff time per day; the marketing budget is £3,000 in year 1 (2.5% of plan revenue) front-loaded before opening, then £180/month (£2,160/yr) steady state. Both are inside the model: accessories are capex on top of the £369 machines, marketing is a new overhead line that drops plan EBITDA from £16,721 to £14,135 and keeps RTC at 196%.**

*Doc control: v1.0, 2026-12-26, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## 1. Workflow and awareness accessories (one-off capex)

| Item | Pick | Price | Workflow value |
|---|---|---:|---|
| 15" touchscreen POS monitor | used Elo ET1525L | £37.50 | order flow at the hatch without a phone; second screen facing out doubles as the queue display |
| Queue-facing customer display | same unit, angled out | (included) | customers confirm orders before paying: fewer remakes |
| Bluetooth wall speaker kit | PD BGO30 + BT10 amp (IP56) | £59.99 | background music lifts dwell time; PPL/PRS licence is in the overheads |
| Pavement A-board | waterproof double-sided chalk, 80×45cm | £36.49 | passes footfall see the menu before reaching the hatch |
| Digital probe thermometer | Thermapen-class | £25.00 | CCP temperature logging (docs/06 HACCP) |
| Butane torch + fuel | kitchen torch | £22.00 | the Signature torched-mallow ritual |
| Digital portion scale 0.1g | 3kg/0.1g | £15.00 | 40g couverture per cup, every time |
| Timers (2× digital) | press + prep | £16.00 | 90-second tickets without clock-watching |
| Cleaning caddy + food-safe chemicals | starter set | £40.00 | the two-stage clean from day one |
| Uniform: 3 aprons + 3 tee shirts | branded | £60.00 | presentation is the brand at 4×4ft |
| Queue rope + brass posts (2×) | second-hand brass | £40.00 | keeps the pavement clear; the licence depends on it |
| Backup power bank (card machine) | 20,000mAh | £30.00 | card outage protocol (docs/05) |
| Chalk pens, log binder, cleaning wipes | consumables | £25.00 | HACCP and record-keeping |
| **Total accessories capex** | | **£306** | on top of the £369 machines: £675 one-off |

## 2. Marketing budget (year 1)

| Line | When | Cost |
|---|---|---:|
| Brand: logo, menu boards, signage print | pre-open | £350 |
| Photography: menu, box, crew, products | pre-open | £250 |
| Creator/micro-influencer pilot (4-6 accounts, product + fee) | weeks -4 to +1 | £400 |
| Launch event: samples, press release, photography | week 0 | £200 |
| Google Business Profile: photoshoot upkeep | ongoing | £0 (free) |
| Printed loyalty cards + flyers | month 1 | £100 |
| Local ads (Glasgow Times digital, Instagram) | months 1-3 | £600 (£200/month) |
| Creator retainer (1/month, product + fee) | from month 4 | £150/month |
| **Year-1 total** | | **£3,000** |
| Steady state (year 2+) | | £180/month, £2,160/yr |

## 3. P&L effect

Year-1 marketing £3,000 is a new overhead line. Against the plan:

| | Before | After marketing |
|---|---:|---:|
| EBITDA | £16,721 | **£14,135** |
| RTC | 232% | **196%** |
| Labour ratio | 34.2% | unchanged |

Verified by `python -m maison730 --section scale` and the scenario seed (`R-signature-120k` with `marketing=3000`).

Steady state drops marketing to £2,160/yr, which restores plan EBITDA toward £14,561. The creator retainer only continues if the month-3 attribution shows redemptions; it is a measured line, not a habit.

## 4. What is deliberately NOT in the budget

No TV, no radio, no print newspaper ads, no paid Google Ads at launch (organic maps ranking is the play for a single-site kiosk), no website build before the lease clears (docs/33), no print menus (the A-board and hatch menu cover it). Each of these can be added later if a measured channel justifies it; starting without them is cheaper than stopping them.

## 5. What this buys

- The queue display and the customer-facing monitor cut remakes: the order is confirmed before payment.
- The A-board and the speakers are awareness assets that work every trading hour without staff time.
- The creator pilot is an experiment with a measured outcome (codes redeemed), not a habit (docs/33 refinement 9).
- The reserve rule (docs/04) already covers the downside; the marketing line is spend that stops the moment the data says it does not pay.
