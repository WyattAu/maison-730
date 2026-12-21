# 16: Data-Room Index

**Verdict: every due-diligence question we expect from the landlord, the licensing committee, the accountant or HMRC maps to a document in this repository; nothing is assembled from memory. The suite is machine-checked: pytest reconciles every headline figure to the executable model (`maison730/`) and voice-lint enforces the text register on each push, so the numbers in the room reconcile by construction (the same claims-gate pattern as the Homebite suite).**

*Doc control: v1.0, 2026-12-20, CURRENT, owner: Wyatt, gates: pytest + voice-lint strict*

## 1. Landlord / the box owner: Macphail Property Services (letting); CDESPT is the heritage trust

| Question | Answer lives in | Key artefacts |
|---|---|---|
| Who is the tenant and what is the concept? | docs/01; docs/12 one-pager notes | Maison 730 concept; no fryer/extraction/gas/alcohol; all-electric |
| Is the heritage structure respected? | docs/01; docs/06 §2 | LB32515 + LB32511 group listing; freestanding reversible fit-out; LBC-first process; the 2011 kiosk record is a licensing (TPEL) application, indicative only, not an LBC grant |
| Does the tenant understand licensing? | docs/06 §1; docs/07 Gate 1 | LHC fee/ladder; 03:00 policy; 536 GWR precedent; managed-queue plan |
| Can they pay the rent for 5 years? | docs/04 §3–4; docs/09 | Bankable overheads; scenario table; P(loss) 11% on the plan of record (10–38% primary; 62% clip stress, 84% capped stress) |

## 2. Licensing standards officer / committee

| Question | Answer lives in | Key artefacts |
|---|---|---|
| What hours and why 03:00? | docs/02; docs/04 §5 ladder | One Mór exit waves 12–13/month; decision ladder pre-agreed |
| Noise, queue, litter management | docs/05; docs/06 §8 | Managed-queue kit; TGTG Sunday; litter plan |
| Food operation profile | docs/03; docs/06 §4 | Zero-fryer menu; FHRS prep pack; allergen matrix |

## 3. Accountant / HMRC

| Question | Answer lives in | Key artefacts |
|---|---|---|
| VAT: registration point and strategy | docs/04 §2; docs/13 V-6 | 82% VATable share; launch-priced strategy; threshold monitor |
| Employment: NI, holiday, pension | docs/04 §1; `wages.py` | Two-role payroll; verified 2026/27 parameters (V-2–V-5) |
| Employment Allowance eligibility | docs/15 D5; docs/13 A-6 | Connected-companies opinion = the enforcement point |
| Taxable turnover projection | docs/04; docs/09 | £105k–£150k band scenarios; £81k early-warning trigger (docs/14 §5) |

## 4. Self / future investor (the room)

| Question | Answer lives in | Key artefacts |
|---|---|---|
| Is the opportunity real? | docs/02; docs/10 | 57.2k residents; 5 flow engines; 23:00 gap mapped across 14 competitors |
| Do the numbers reconcile? | docs/04; docs/09; `pytest` | pytest lock; Monte Carlo P(loss) 11% on the plan of record (10–38% primary; 62% clip stress, 84% capped stress); every figure DERIVED (docs/13) |
| What kills it? | docs/14; docs/15 | R1/R2 red-inherent, retired by instruments; 6 escalation triggers |
| What is the return vs alternatives? | docs/09 §7 | VWRL 8.2% CAGR vs £16,721 plan of record |
| What is the roadmap? | docs/17 | Gate → fit-out → licence → first trade, dated |

## 5. Reconciliation statement

- Every headline figure in docs/04, 09 and the README is a DERIVED figure (docs/13 D-1 to D-9): changing a parameter in `maison730/` without updating the locked tests fails CI, and changing a doc without the model fails the review rule in docs/13.
- Source register: docs/13 VERIFIED table (V-1 to V-27) carries the primary link for every external fact.
