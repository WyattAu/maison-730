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


## 1b. POS and ordering tech stack (the real system, not just a card reader)

The Zettle terminal in docs/05 takes payments but cannot route orders, track inventory or display menus. A food-service kiosk needs a POS that handles orders, kitchen routing and customer-facing displays. Verified comparison (Dec 2026):

| System | Hardware from | Monthly software | Card rate | Kitchen display |
|---|---:|---:|---:|---|
| **Square for Restaurants (Free)** | **£149 (Terminal + POS)** | **£0** | **1.75%** | **included, unlimited devices** |
| SumUp POS Pro | £399 (Register) | £29/month | 1.69% | £15/month per KDS tablet |
| Zettle by PayPal (docs/05) | £29 (Reader only, uses your phone) | £0 | 1.75% | none - takes payments only |
| Café QR POS | free on your own tablet | £39/month | own Stripe (1.4% + 10p) | included, no per-screen limit |
| Epos Now Countertop 2 | £299 (bundle) | from £54/month | 1.7% or custom | £49/month with screen |

**Pick: Square for Restaurants Free plan** on a used iPad + Square Terminal (£149).

| Line | Price | Source |
|---|---:|---|
| iPad 10.2 (used, WiFi, 64GB) | ~£120 | eBay refurbished |
| Square Terminal (built-in card reader + printer + screen) | £149 ex VAT | Square UK |
| Square Kiosk frame (self-order mode, wall or counter mount) | £99 ex VAT | Square UK |
| Square Kiosk software | £35/month | Square UK |
| Kitchen display: second used iPad or the POS monitor | £0 (from the accessories kit above) | (free) |

Monthly software: £0 (Square for Restaurants Free) + £35 (Kiosk) = **£35/month**.
Card rate: 1.75% per transaction.

The £99 Kiosk frame turns an iPad into a self-ordering screen with built-in card reader: the customer orders and pays without staff intervention during peak. The Square for Restaurants free plan includes kitchen display routing, modifier management and unlimited till licences at one location. No contract, cancel any time.

Why not the Zettle from docs/05: it pairs with a phone as a card reader only. No menu, no kitchen routing, no order management, no customer display. It works for a market stall, not a food-service kiosk with a croque menu.

### QR ordering (free, no hardware)

Square for Restaurants includes QR ordering: put a QR code on the A-board and every table-code at the window. Customers scan, browse the menu with photos and allergen information, order and pay on their own phone. No app to download. The order lands on the kitchen display with the order number. Free on the Square for Restaurants plan.

This is the cheapest awareness tool in the kit: a £2 A-board QR sticker brings phone-ordering to anyone within sight of the pavement sign, with zero per-order commission.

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
| POS + Kiosk subscription (£35/month) | ongoing | £420/yr |
| **Year-1 total (including POS tech)** | | **£3,420** |
| Steady state (year 2+) | £250/month (£35 POS + £215 marketing) | **£3,000/yr** |

## 3. P&L effect

Year-1 marketing £3,000 plus POS subscription £420 = £3,420 in new overhead and tech lines. Against the plan:

| | Before | After marketing |
|---|---:|---:|
| EBITDA | £16,721 | **£13,601** |
| RTC | 232% | **188%** |
| Labour ratio | 34.2% | unchanged |

Verified by `python -m maison730 --section scale` and the scenario seed (`R-signature-120k` with `marketing=3000`).

Steady state drops marketing to £2,160/yr but keeps the POS subscription at £420/yr, restoring plan EBITDA toward £14,141. The creator retainer only continues if the month-3 attribution shows redemptions; it is a measured line, not a habit.

## 4. What is deliberately NOT in the budget

No TV, no radio, no print newspaper ads, no paid Google Ads at launch (organic maps ranking is the play for a single-site kiosk), no website build before the lease clears (docs/33), no print menus (the A-board and hatch menu cover it). Each of these can be added later if a measured channel justifies it; starting without them is cheaper than stopping them.

## 5. What this buys

- The queue display and the customer-facing monitor cut remakes: the order is confirmed before payment.
- The A-board and the speakers are awareness assets that work every trading hour without staff time.
- The creator pilot is an experiment with a measured outcome (codes redeemed), not a habit (docs/33 refinement 9).
- The reserve rule (docs/04) already covers the downside; the marketing line is spend that stops the moment the data says it does not pay.

## 6. Kiln engine as the backend

The Square for Restaurants free plan handles the counter; the Kiln ecom-engine (`forgejo.wyattau.com/Kiln/ecom-engine`, 21 crates, 59K lines, Lean 4 spec) is the long-term backend for the chain. It already has:

- Orders and payments (type-safe state machine, fixed-point money)
- Loyalty ledger (`PointsLedger`, Lean-spec'd with property tests)
- Multi-tenant brand config (Maison 730 configured: `brands/maison730.json`)
- Product catalogue (10 SKUs registered: `brands/maison730-products.json`)
- Stock tracking, fulfilment, notifications, import pipeline
- MCP server for AI integration
- Promotion engine (1,078 lines - needs a Lean spec before live use)

**Integration plan**: run Square for the physical counter (it handles card reader and kitchen display for £0/month), and the Kiln engine for the website, gift cards, creator payouts and the chain's shared loyalty ledger. The Kiln engine's `ecom-http` crate serves the API; the `ecom-mcp` crate enables AI-agent integration.

The promotions spec (docs/32 #11) must be written before configuring any live promotions on the Kiln engine: promotion stacking, exclusion and priority are the kind of rules that need kernel checking.
