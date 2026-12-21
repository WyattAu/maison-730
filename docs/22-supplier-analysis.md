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

Filled as the research lands; each row keeps its URL and marker.
