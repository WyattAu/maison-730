# 22: Supplier Analysis

**Verdict: pending, two research agents are compiling the shortlists right now. Method locked: every supplier option is scored on EV (price 50%, quality 30%, reliability 15%, locked working capital 5%) via `maison730.suppliers`, and every row carries a V/D/A evidence marker. No supplier enters the plan on a single price quote.**

*Doc control: v0.1, 2026-12-21, DRAFT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## Method

- **Candidate generation**: web research per category (2-4 real UK suppliers each), recorded with URLs.
- **Scoring** (`suppliers.ev_score`): normalised unit price (50%), spec quality 0-5 (30%), fill-rate reliability 0-1 (15%), and MOQ-locked capital (5%). Weights are planning assumptions; revisit after the first month of real fill rates.
- **Evidence markers**: V = verified price from a supplier page; A = indicative or missing. A category is not decided while any shortlisted quote is A-only and could win.
- **Decision rule**: the winning quote must beat the runner-up by more than the uncertainty band of its weakest input, otherwise the tie is broken by MOQ (cash) or delivery reliability.

## Categories to fill

| Category | Needed for | Shortlist status |
|---|---|---|
| Drinking chocolate (70% dark, 55% dark-milk) | Dispenser #1/#2 | agent A running |
| Whole milk + oat barista | Drinks | agent A running |
| Alpine melter (microbial rennet) + Comté/Gruyère | Croques | agent A running |
| Sourdough bread | Croques | agent A running |
| Compostable cups + lids, parchment sleeves | Service | agent B running |
| Canned water (still/sparkling) | Drinks | agent B running |
| Baklava wholesale | Retail | agent B running |
| Gift tins | Retail | agent B running |
| Used twin contact press + 10L chocolate dispenser | Equipment | agent B running |
| POS (Zettle), Too Good To Go | Service | agent B running |

## Ingredients (researched Dec 2026, prices ex-VAT as published)

### Drinking chocolate: 70% dark couverture

| Supplier / product | £/kg | MOQ | EV score | Marker |
|---|---:|---:|---:|---|
| **Henley Bridge: Callebaut 70-30-38, 2.5kg** | **11.80** (10kg 11.52) | 1 bag | **0.932** | V |
| Brakes: Callebaut 70 callets, 2.5kg | 16.78 | 1 pack | 0.774 | V |
| Keylink: Valrhona Guanaja 70 feves, 3kg | 22.61 | none | 0.725 | V |
| Bluepirate: Belcolade Noir Supreme 70.5, 5kg | 23.71 | 1 box | 0.651 | V |

**Winner: Callebaut 70-30-38 from Henley Bridge.** COGS cross-check: ~40g per cup = £0.47 + 200ml whole milk £0.20 + cup/lid ~£0.15 = **~£0.82**, reproducing the plan's A-1 unit COGS. Valrhona Guanaja (5-rated quality) costs +£1.3k/yr in COGS at plan volume; only a Signature-tier price justifies it.

### Drinking chocolate: 55% / dark-milk

| Supplier / product | £/kg | EV score | Marker |
|---|---:|---:|---|
| **CFW (Kirkcaldy): Callebaut 811 54.5%, 2.5kg** | **10.26** | **0.920** | V |
| Keylink: Cacao Barry Excellence 55%, 5kg | 13.71 | 0.775 | V |
| Keylink: Valrhona Hukambi 53% dark-milk, 3kg | 26.14 | 0.655 | V |

Note: Callebaut 811 is a dark, not a true dark-milk. For a genuine 55% milk-style chaud, Cacao Barry 55 is the value pick.

### Milk

| Supplier / product | £/L | EV score | Marker |
|---|---:|---:|---|
| **Brakes Scotland: Graham's whole milk, 13.6L pergal** | **0.99** | **0.929** | V |
| Hunts: Oatly Barista 6 x 1L | 1.89 | 0.709 | V |
| Blakemore: Oatly Barista | 2.01 | 0.698 | V |
| Brakes: Oatly Barista | 2.18 | 0.687 | V |

### Cheese: the vegetarian-claim finding

| Supplier / product | £/kg | Per croque (80g) | EV score | Marker |
|---|---:|---:|---:|---|
| **Brakes: Entremont French Gruyère, 1.6-1.85kg** | **~15.80** | **£1.26** | **0.879** | V |
| Rennet & Rind: Mayfield veg melter, 200g | 59.75 | **£4.78** | 0.580 | V |
| Love Cheese: Botton Summerfields Alpine (veg) | 59.75 est. | £4.78 | 0.548 | A |

**Proposition decision required:** the vegetarian/halal-friendly claim on the Alpine croque costs **£3.52 extra per croque** at specialty-retail cheese prices, which erases the 78% GP. Options: (a) drop the claim and use the £15.80/kg melter (animal rennet, no veg/halal marketing), (b) obtain a wholesale microbial-rennet Emmental quote (Staple Food Group, price n/f) and keep the claim only if wholesale lands under ~£20/kg, (c) keep a veg-labelled *separate* SKU at a higher price. The claim is a £/unit decision, not a marketing line.

### Bread (sourdough)

| Supplier / product | £/loaf | EV score | Marker |
|---|---:|---:|---|
| **Lomond Fishmongers (Freedom Bakery): large white sourdough** | **4.40** | **0.973** | V |
| Brakes: La Boulangerie sourdough, 4 x 600g | 4.50 | 0.906 | V |
| Brakes: Bread Factory bloomer, 8 x 800g | 6.00 | 0.769 | V |

Freedom via Lomond wins on EV *and* on the local story (Glasgow bakery, Tue–Sat delivery). Trade account direct with Freedom is the next step (wholesale price n/f, enquiry via freedombakery.org).

### Comté (non-veg variant, retail)

George Mewes (Byres Rd): Comté 18 months AOC, £56.45/kg (V). Fine as a Signature topping, too costly as the base melt.

## Packaging, water, retail and equipment (researched Dec 2026)

### Cups + lids (per serve)

| Option | £/serve | EV verdict | Marker |
|---|---:|---|---|
| **Vegware 12oz double-wall black + 89-Series black lid** | **~0.17** (£0.11 + £0.060) | **pick**: proven fit, one size only (halves storage) | V |
| Decent Packaging 12oz white | ~0.157 + lid n/f | white only, lid price unknown | V/A |
| Eco-Cup 8-12oz | ~0.073 (listing says 500, description 1000: confirm) | cheapest if lid fit confirmed; unproven | A |

### Parchment wrap

| Option | £/sheet | EV verdict | Marker |
|---|---:|---|---|
| **Catering24 250x350mm brown** | **0.022** | **pick**: croque-sized, cheapest | V |
| Vegware unbleached 380x275mm | 0.052 | only if the compostable on-pack claim matters | V |

### Canned water

| Option | £/can | EV score | Marker |
|---|---:|---:|---|
| **Brakes: Cano Water still, 24-pack** | **0.40** | **0.937** | V |
| Nisbets: Cano Water still (sparkling same) | 0.56 (0.54 at 5+) | 0.775 | V |

Cross-check vs the plan: canned-water COGS assumed £0.45; Brakes lands at £0.40, Nisbets at £0.56. Sparkling is Nisbets-only.

### Baklava + gift tins

| Option | Price | EV verdict | Marker |
|---|---:|---|---|
| **Alfa Wholesale (Glasgow): baklava range** | in-store, n/f | **pick for opening**: mix-and-match, no MOQ | A |
| Medfood baklava trays (250g-5kg) | trade quote n/f | move here once volume known | A |
| Hafiz Mustafa 1kg tin (Amazon) | £114.99/kg | retail only, not a resale source | V |
| **The Box UK PL424 tin 59x47x19mm** | **£0.48/tin** (48) | **pick**: fits three mini bars | V |
| LD Packaging 60x48x15mm | £0.79/tin | printed stock only | V |

Baklava COGS (£1.40/portion assumed) stays A until the first Alfa invoice.

### Equipment

| Item | Option | Price | EV score | Marker |
|---|---|---:|---:|---|
| Twin press | **eBay Buffalo FC384 used** | **£129.99** | **0.850** | V |
| Twin press | eBay Milanotoast used | £168.00 | 0.763 | V |
| Twin press | eBay refurbished | £250.00 | 0.668 | V |
| 10L dispenser | **Adexa CH10L new** | **£194.00** | **0.932** | V |
| 10L dispenser | Gumtree CH10L used once | £200.00 | 0.878 | V |

The new dispenser beats the used one on price, warranty and lead time. The press is the one item where the EV pick (cheapest) trades against failure risk: a £130 used Buffalo vs £250 refurb is a £120 bet on a 90-second service window; buy the cheap one **and keep the refurb as the contingency swap**.

### POS + fees

| Item | Price | Note |
|---|---:|---|
| PayPal/Zettle Reader + dock | £58 ex VAT | 1.7% per transaction (docs/04 fee model); skip the £99 tablet stand |
| Too Good To Go | £46.80/yr inc VAT | price bags at **£4.39 or less** to pay the £1.09 fixed fee, not 25% |

### CapEx reality check

Signature machines sourced (press £130, dispenser £194) against the plan's £1,400 + £1,600 lines. With cups, tins, lighting and fit-out the realistic total is £4.5-5.5k, confirming docs/11 §9. The £7,200 ceiling stays as the prudent budget with the delta as contingency, which lifts every RTC figure (e.g. 232% at £7,200 becomes ~305% at £5,500).

## The supplier database (sample-size infrastructure)

The shortlists above live in a SQLite evidence database, regenerable from the git-tracked seed `data/suppliers.seed.json` (estate.data envelope; `data/suppliers.db` is git-ignored):

- **31 suppliers, 36 quotes, 13 considerations, 15 open collection targets** at seed time (counted from `data/suppliers.seed.json`).
- Tables: `suppliers` (with A-marked quality/reliability), `quotes` (category, unit cost, MOQ, lead time, evidence marker, URL, fetched date, unique per supplier+product+URL), `considerations`, `scores` (EV per supplier per category with the sample size it rests on), `targets` (the collection queue).
- CHECK constraints refuse unmarked evidence rows; a reload is idempotent (quotes dedupe).

```bash
python -m maison730.supplier_db init     # build from seed
python -m maison730.supplier_db score    # recompute EV per category
python -m maison730.supplier_db report   # ranking + sample size per supplier
python -m maison730.supplier_db queue    # what is still n/f
```

**How the sample size grows** (the queue is the answer to "n=1 is too small"): each target is a named action (trade quote, account open, first invoice). New evidence enters by editing the seed (or inserting into the DB), then `score` re-ranks. The reliability dimension stays A until trial orders and month-1 delivery logs exist; the register tracks it as such.

## Machine decision (Dec 2026 sample, 19 listings)

Ranked by condition-adjusted EV (score = condition multiplier incl. warranty and shipping / price; `tools/machine_rank.py`):

| Press | Price | Why |
|---|---:|---|
| **BUY: Buffalo DM902 twin ribbed** | **£175** | trade dealer, tested, 14-day returns, ships, 2900W on a 13A plug, RRP £360; ribbed plates give the croque its marks |
| Runner-up: Buffalo FC384 twin flat + timers | £195 | same dealer; flat plates clean easier but lose the grill marks |
| Rejected: £99.50 generic "new" | £99.50 | top score, unknown maker: a 5-8 year service life from an unbranded press is the risk the score cannot see |
| Rejected: £129.99 FC384 private | £129.99 | collection-only in London, untested, no returns |

| Dispenser | Price | Why |
|---|---:|---|
| **BUY: Adexa CH10L new** | **£194** | cheapest, new, confirms the supplier DB pick |
| Backup: Quattro 10L graded 1 | £201.44 | 12-month parts warranty; buy on first failure, don't hold stock |
| Considered: Sephra TS-4000-BP | £240 ex | brand standard in chocolate shops, 3-month parts, £46 premium over new Adexa |

Phase-1 machine spend: £369 (press + dispenser) against the £2,200 line in docs/05, and against docs/11's £4,500-£5,500 realistic fit-out. Sample: 19 listings across eBay, trade dealers and Gumtree.
