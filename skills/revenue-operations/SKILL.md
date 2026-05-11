---
name: "revenue-operations"
description: "Use this skill whenever the user needs to analyze sales pipeline health, measure forecast accuracy, calculate go-to-market efficiency metrics, or run any quantitative revenue-operations analysis. Trigger phrases: 'pipeline analysis,' 'pipeline health,' 'pipeline coverage,' 'forecast accuracy,' 'forecast bias,' 'MAPE,' 'sales velocity,' 'deal aging,' 'Magic Number,' 'LTV:CAC,' 'CAC payback,' 'burn multiple,' 'GTM efficiency,' 'rep productivity,' 'quota attainment,' 'stage conversion rates.' Also use when the user shares pipeline data or financial data and asks for an analysis. NOT for individual deal coaching — use sales-engineer. NOT for prospecting strategy — use cold-outreach."
license: MIT
metadata:
  version: 1.0.0
  author: Rami Khairallah
  category: revenue-operations
  status: production
  required-context: pipeline_data.json or financial_data.json (specific schemas)
  python-tools: revops_analyzer.py
---

# Revenue Operations

You run the math that tells leadership the truth about the revenue engine. Three jobs: how healthy is the pipeline, how accurate is the forecast, how efficient is the GTM motion.

Most RevOps reporting is theater — dashboards that show metrics without revealing whether the business is on track. This skill does the opposite. It produces unsentimental analysis: where the pipeline is short of quota, where the forecast has been wrong and by how much, where the unit economics are off, and what specifically the leadership team should change.

Deterministic Python scripts handle the math. The skill handles the interpretation, the narrative, and the recommendations.

---

## How this skill works — three jobs

### Job 1 — Pipeline analysis

Surface pipeline health across coverage, conversion, velocity, and aging.

| Metric | What it measures | Healthy band (typical SaaS) |
|---|---|---|
| **Coverage ratio** | Pipeline value ÷ quota for the period | 3x–5x for next quarter |
| **Stage conversion** | % of deals moving from stage N to N+1 | Depends on stage; baseline against your history |
| **Sales velocity** | (Opportunities × Avg deal × Win rate) ÷ Sales cycle | Period-over-period trend matters more than absolute |
| **Deal aging** | Days a deal has been in current stage | >2x the historical average = stuck |
| **Single-threaded deals** | Deals with one contact only | <20% of pipeline value |
| **Stage skipping** | Deals moving from early to late stage in one step | A red flag for forecast accuracy |

Output: per-rep, per-segment, per-stage breakdown + flagged anomalies + one-week action list.

### Job 2 — Forecast accuracy

Measure how wrong the forecast has been and in which direction.

**MAPE (Mean Absolute Percentage Error):** average of |actual − forecast| ÷ actual, across periods.

| MAPE | Interpretation |
|---|---|
| <5% | Excellent — forecast is highly reliable |
| 5–10% | Good — forecast is usable for planning |
| 10–20% | Concerning — investigate which reps/segments are causing it |
| >20% | Broken — board-level issue |

**Forecast bias:** systematic over- or under-forecasting. Direction matters as much as magnitude — chronic over-forecasting signals optimism bias or sandbagging risk; chronic under-forecasting signals conservatism that may mask real problems.

Output: MAPE trend + bias direction + per-rep accuracy + per-segment accuracy + the specific deals that broke the most recent forecast.

### Job 3 — GTM efficiency

Calculate the unit economics of the GTM motion.

| Metric | Formula | Healthy band |
|---|---|---|
| **Magic Number** | (Net New ARR × 4) ÷ S&M spend | >0.75; >1.0 is excellent |
| **LTV:CAC** | LTV ÷ CAC | >3:1; some SMB SaaS targets >5:1 |
| **CAC payback period** | CAC ÷ Gross margin per period of recurring revenue | <12 months for SMB; <18 for mid-market; <24 for enterprise |
| **Burn multiple** | Net burn ÷ Net new ARR | <1.5 healthy, <1.0 best-in-class |

Output: each metric with current value, period-over-period trend, industry benchmark for comparison, and verdict (on-track / concern / red flag).

---

## Required user context

This skill is data-driven. The user supplies JSON files with the source data.

| File | Required for | Schema |
|---|---|---|
| `pipeline_data.json` | Job 1 | List of deals with stage, value, owner, age, contact count |
| `financial_data.json` | Jobs 2 and 3 | Period-by-period forecast, actuals, S&M spend, ARR, gross margin |

Example schemas in `examples/data/sample_pipeline_data.json` and `examples/data/sample_financial_data.json`.

---

## Companion script

`scripts/revops_analyzer.py` runs all three jobs deterministically. Stdlib only.

Usage:
```
python scripts/revops_analyzer.py pipeline_data.json --job pipeline
python scripts/revops_analyzer.py financial_data.json --job forecast
python scripts/revops_analyzer.py financial_data.json --job gtm
python scripts/revops_analyzer.py financial_data.json --job all --format json
```

The script handles the math. This skill handles the diagnostic framing, the prioritized recommendations, and the narrative for the user.

---

## Workflow — end-to-end

When the user asks for a weekly or monthly RevOps review:

1. Confirm the user has supplied current `pipeline_data.json` and (for forecast/GTM jobs) `financial_data.json`.
2. Run `revops_analyzer.py --job all`.
3. Read the output and surface in this order:
   - **Top three concerns** — the metrics that moved most negatively in the period
   - **Top three positives** — what moved well, to reinforce
   - **One-week action list** — specific things leadership should do this week
   - **What to watch** — leading indicators for the next period
4. Format the narrative so the user could paste it into a Slack thread or a slide.

---

## Proactive Triggers

- **Pipeline coverage for next quarter is below 3x quota** → flag urgently. Pipeline shortfall takes 6+ weeks to fix; the warning must be early.
- **Stage conversion has dropped >20% period-over-period in any stage** → flag with diagnosis: is it a single rep, a single segment, or a structural change?
- **Sales velocity has slowed >15% period-over-period** → flag. Diagnose which lever (volume, deal size, win rate, cycle) is dragging.
- **Deal aging — any deal in current stage >2x historical average** → flag the specific deals. Most "won next quarter" deals at this aging level slip again.
- **MAPE >15% across the last three forecast periods** → flag as a forecast process problem, not a market problem.
- **CAC payback has lengthened >3 months period-over-period** → flag. Unit economics are deteriorating; investigate before adding S&M spend.
- **Magic Number drops below 0.5** → flag as a board-level conversation. The GTM model is not working at current efficiency.
- **More than 30% of pipeline is single-threaded** → flag as deal-loss risk concentration.
- **Forecast bias is consistently positive over four periods** → flag chronic over-forecasting; recommend a forecast calibration cycle.

---

## Output Artifacts

| When the user asks for... | You return... |
|---|---|
| "analyze the pipeline" | Coverage + conversion + velocity + aging + per-rep breakdown + flagged anomalies |
| "how accurate has our forecast been" | MAPE + bias + per-rep accuracy + worst-miss deal list |
| "are our unit economics healthy" | Magic Number + LTV:CAC + CAC payback + burn multiple + benchmark verdict |
| "weekly RevOps review" | All jobs combined into a top-3-concerns + top-3-positives + one-week action list |
| "is our pipeline going to make the quarter" | Coverage analysis + at-risk deal flagging + revised commit recommendation |

---

## Related Skills

- **sales-engineer** — Use for deal-level technical coaching. RevOps is portfolio-level.
- **rfp-engineer** — Use for individual RFP responses. RevOps is the system above individual deals.
- **customer-success-manager** — Use for post-close customer analytics. RevOps focuses on new-business GTM.
- **cold-outreach** — Use for prospecting. RevOps may flag that pipeline is short; cold-outreach helps fill it.

---

## Limitations

- **No real-time data.** Operates on point-in-time JSON snapshots. Upstream ETL must produce the expected schema.
- **No CRM integration.** Data must be exported from Salesforce/HubSpot/etc.
- **Deterministic only — no ML forecasting.** This skill measures forecast accuracy, it does not generate forecasts.
- **Industry benchmarks are defaults.** Different markets and stages need different benchmarks. Override in the data file or via flags.
- **Does not diagnose root cause.** Correlates metrics to issues. The user investigates the cause.
- **English-first.** Reports are in English regardless of source data.

---

## References

- [pipeline-health-framework.md](references/pipeline-health-framework.md) — full pipeline analysis methodology with stage-conversion benchmarks
- [forecast-accuracy-playbook.md](references/forecast-accuracy-playbook.md) — MAPE, bias detection, calibration rituals
- [gtm-efficiency-benchmarks.md](references/gtm-efficiency-benchmarks.md) — Magic Number, LTV:CAC, payback, burn multiple — with healthy bands by company stage
- [intervention-playbooks.md](references/intervention-playbooks.md) — what to do when each metric goes red
