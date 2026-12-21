# 18: Data Pipeline & Probabilistic Analysis

**Verdict: the estate OSINT stack helps at the margins (Wayback for the dead rental listing, DNS/WHOIS for the corporate trail), but the decision-critical data is demand counts, and those come from the street and the POS, not from OSINT. This repo now carries the full pipeline for them: collect → estate.data observations → Poisson-calibrated revenue distribution → Monte Carlo → EVPI.**

*Doc control: v1.0, 2026-12-21, CURRENT, owner: Wyatt, machine-checked: pytest + voice-lint strict*

## 1. OSINT stack assessment (available tools vs this project's needs)

| Tool surface | What it does | Use here |
|---|---|---|
| `osint` DNS / WHOIS (RDAP) / crt.sh | domain and certificate records | low: the corporate trail is already solved via Companies House (V-24/V-25); useful only if a Butter Box or trust website needs verifying |
| `osint` Wayback Machine | archived web pages | **yes**: recover the dead 2017 Gumtree rental listing and the Butter Box web presence, to confirm rent and closure dates |
| `osint` GeoIP / BGP / HackerTarget | IP infrastructure | no: not an internet-company question |
| Shodan / VirusTotal / SecurityTrails / Censys | not configured (no API keys) | no |
| `sg-mcp` (SkyGauge, EIA energy series) | 16 EIA weekly series: energy prices | marginal: electricity cost input for docs/04 overheads; not demand. **Currently down**: the installed binary predated the estate.data envelope migration of its catalog. Rebuilt and reinstalled 21 Dec 2026 (see /tmp/opencode/sg-build.log on the workstation) |

OSINT cannot measure footfall, appetite or price elasticity. Attempting to answer demand questions from web scrapes is how a model fills with ASSUMED entries. The pipeline below exists to fill them with counts.

## 2. Data sources, by what they settle

| Source | Data | Settles | Cadence | Cost |
|---|---|---|---|---|
| POS hourly buckets (Zettle) | orders, tickets, hour of day, daypart | A-2, A-3, queue cap A-8 | daily export | £0 |
| Observation walks | One Mór exits, purchases, queue length | A-2 conversion base | 2 nights pre-launch; 1/month | £0 |
| Hillhead morning count | pedestrians 07:45–09:15 | A-3 morning tranche | 1 weekday now; termly after | £0 |
| Supplier invoices | unit COGS per SKU | A-1 | monthly | £0 |
| Waste log + TGTG sales | spoilage % | A-12 | weekly | £0 |
| One Mór calendar | event nights | late-night staffing driver | weekly | £0 |
| UoG term dates | student presence | seasonal roster | annually | £0 |
| EIA energy series (sg-mcp, once fixed) | electricity prices | overhead input | quarterly | £0 |
| SAA valuation roll | ratepayer/occupier | Gate 0/lease facts | once | £0 |
| Wayback Machine | 2017 rental ad, Butter Box pages | rent anchor, closure date | once | £0 |

## 3. Pipeline architecture

```
 collection                storage                      calibration                analysis
 ──────────                ───────                      ───────────                ────────
 POS export ──┐            data/observations.json        maison730.calibration      maison730.montecarlo
 walks/counts ┼─> parse ──> (estate.data envelope) ───> Poisson mean/variance ──> lognormal revenue
 waste log  ──┘            kind: maison730.observations   per daypart                multiplier
                                                                                    │
                                                        maison730.pnl <─────────────┘
                                                             │
                                              Monte Carlo draws ──> P(loss), P95, EVPI
```

Every persisted file is estate.data v1 (`fmt/ver/kind/updated_at/data`), atomic-write, deterministic key order. Loading validates `kind`, so an observations file can never be read as a scenario or vice versa.

## 4. Commands

```bash
# record counts (edit or generate the example, then validate)
cp data/observations.example.json data/observations.json   # then replace the counts

# calibrate + analyse
python - <<'PY'
from maison730.calibration import ObservationSet, revenue_multiplier, weekly_revenue
from maison730.scenarios import SCENARIOS
from maison730.montecarlo import simulate
obs = ObservationSet.load("data/observations.json")
est = weekly_revenue(obs)
print(f"revenue estimate £{est.mean:,.0f} ± £{est.sd:,.0f} (cv {est.cv:.1%})")
mult = revenue_multiplier(obs, SCENARIOS["R-signature-120k"].revenue)
mc = simulate(SCENARIOS["R-signature-120k"], rev_mult=mult)
print(f"EBITDA mean £{mc.mean:,.0f}  P5 £{mc.p5:,.0f}  P95 £{mc.p95:,.0f}  P(loss) {mc.p_loss:.0%}  EVPI £{mc.evpi:,.0f}")
PY
```

## 5. The statistics (why these distributions)

- **Counts are Poisson**: orders in a fixed window have variance = mean. The estimator of a daypart's mean from n samples has variance mean/n, which the module applies (`DaypartObs.var_of_mean`). More counts mechanically narrow the distribution.
- **Revenue is a sum of independent daypart contributions**: mean and variance add, tickets are treated as known multipliers (they carry their own uncertainty, folded into A-1/A-2 until measured).
- **The multiplier is lognormal**: positive by construction, right-skewed like real demand, moment-matched to the Poisson estimate (`lognormal_params`). It replaces the assumed triangular ±28% shock with an observed distribution once counts exist.
- **EVPI** answers "what is more data worth?": with perfect information you only proceed in positive years, so EVPI = E[max(X,0)] − max(E[X],0). When EVPI is near zero, the decision is already made either way (e.g. all draws negative → walk), and more counting is wasted effort; when EVPI is large, the next sample is the most valuable pound you can spend.

## 6. Governance

- Counts land in `data/observations.json` (git-tracked, estate envelope), with the collection date in `updated_at`.
- After each batch: re-run the calibration snippet, update docs/13 A-2/A-3/A-8/A-12 with the new state (VERIFIED or narrowed ASSUMED), and re-run the gates.
- The docs never quote a calibrated figure the model cannot reproduce: the tests pin the pipeline, the register pins the inputs.
