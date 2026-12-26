# 37: Research Dossier (December 2026 sweep)

**Verdict: what the external record now says, with the blocked attempts recorded as carefully as the hits. Anything here with a figure is registered in docs/13.**

*Doc control: v1.0, 2026-12-24, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## Hillhead Community Council and licensing

The community council is a repeat objector in Ward 11 licensing papers: it objected to a 3am late-hours catering grant at 665 Great Western Road in 2013, to street-trading stances on Kelvin Way in 2019, and its secretary objected at 445 Great Western Road in 2011. The November 2023 Licensing Policy Statement names Hillhead and Great Western Road as a high-concentration area where late-night nuisance is an explicit concern, while keeping the differential that outwith the centre can reach 03:00 for late-opening premises. Reading for us: introduce ourselves early, in person, with the queue and noise plans in hand (docs/34 §9).

## Edinburgh police-box comparables (for the rent negotiation)

| Box | Ask | Note |
|---|---:|---|
| Drumsheugh Gardens (Constable Coffee) | £900/month | Feb 2023 listing, bills included |
| Orwell Terrace, Fountainbridge | £6,000/yr | 19 sq ft, let agreed |
| Hope Park Crescent, Meadows | £6,000/yr | rateable value of £2,400 with SBBS noted |

Our £7,500 ceiling sits above the Edinburgh small-box asks and below the prime Princes Street one, which is the right shape for the negotiation in docs/12.

## University of Glasgow growth

35,614 students in 2024-25. The Keystone Building (about 3,600 teaching seats, first cohort September 2028) and the Church Street programme (460 student beds from 2028/29, plus two innovation hubs) keep the West End student density rising through the plan's first years. The calendar overlay in `data/university-calendar.seed.json` uses the published 2026-27 session dates.

## Macphail Property Services (filed position)

Active, SIC 68209 (letting of own or leased real estate), one average employee, sole director and person with significant control. Net assets £57,157 at 30 June 2025, cash at bank £205. A one-person landlord company: the enquiry in docs/12 is addressed to the right desk, and patience plus a clean proposal is the right tone.

## Blocked attempts (recorded, not hidden)

| Surface | Attempt | Result |
|---|---|---|
| SAA valuation roll (G12 0UE) | direct fetch, 2026-12-24 | 403 bot protection; needs a browser session |
| Oran Mor what's on | direct fetch and curl | empty / 436 bot protection; the calendar needs the venue listing by hand |
| OSM POI density (Overpass) | two query forms | 406 from their edge; retry from another network or the phone |
| NAS snapshot drill | SSH read-only snapshot list | permission denied: the NAS key was rotated in the storage-only move |
| Forgejo Pages | app.ini on services01 | no [pages] section: not enabled; needs an owner-approved restart window |

## Late-hours licensing by replication market (Dec 2026)

| Market | Late food trading | Source |
|---|---|---|
| GB/Glasgow | 03:00 policy cap outwith centre; grant-based, 3-year | V-7, docs/15 |
| IE/Dublin | SEO per night, EUR 205 court fee, to 02:30; reform stalled | V-40 |
| DE/Berlin | No closing restriction from 8 Jan 2027 (Sperrzeit abolished) | V-40 |
| NL/Amsterdam | Fastfood category 01:00/02:00; custom exemption possible | V-40 |
| FR/Paris | Food-only late service unrestricted; alcohol licences restricted | V-40 |
| ES | Regional/municipal; late kiosks common in nightlife districts | V-40 |

Read: Berlin and Paris are the permissive late-food markets; Dublin and Amsterdam constrain hours by category and per-night permission. The scaling order follows the licence: Berlin first, Paris second, Dublin via franchise only.
