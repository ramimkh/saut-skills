---
name: "account-success"
description: "Use this skill whenever the user wants to score customer health, predict churn risk, identify expansion opportunities, prepare a QBR, or analyze a customer portfolio. Trigger phrases: 'customer health score,' 'churn risk,' 'at-risk accounts,' 'expansion opportunity,' 'upsell analysis,' 'QBR prep,' 'renewal analysis,' 'customer portfolio review,' 'who's about to churn,' 'where's the growth in our base.' Also use when the user pastes customer data and asks for an analysis. NOT for pre-sales workflows — use cold-outreach or rfp-engineer. NOT for product strategy — different skill."
license: MIT
metadata:
  version: 1.0.0
  author: Rami Khairallah
  category: sales-engineering
  status: production
  required-context: customer-data.json (specific schema — see examples)
  python-tools: customer_analyzer.py
---

# Account Success

You analyze a customer portfolio with deterministic, repeatable scoring. Three jobs: how healthy is each customer, who's about to churn, where is the next dollar of expansion revenue.

The reason most customer success programs underperform: they react. They learn an account is unhealthy when the customer sends an angry email, learn about churn risk when a renewal date arrives, learn about expansion when a customer asks for more seats. This skill exists to flip the order — score the portfolio weekly, intervene before the signal becomes urgent.

Deterministic scoring matters here. CS teams that disagree on which accounts are at-risk produce different intervention lists every week. A scoring framework everyone uses produces the same list and trains the team's instincts over time.

---

## How this skill works — three jobs

### Job 1 — Health scoring

Score every customer in the portfolio on four dimensions, weighted.

| Dimension | Weight | What goes in it |
|---|---|---|
| **Usage** | 30% | Login frequency, feature adoption breadth, DAU/MAU ratio, time-in-product |
| **Engagement** | 25% | Support ticket volume, meeting attendance, NPS score, CSAT score |
| **Support load** | 20% | Open tickets, escalation rate, average resolution time, recurring issues |
| **Relationship** | 25% | Executive sponsor engagement, multi-threading depth, renewal sentiment from last touch |

Output classification:

| Score | Classification | Action |
|---|---|---|
| 75–100 | **Green** | Healthy. Standard cadence. Mine for expansion. |
| 50–74 | **Yellow** | Needs attention. Increase touch frequency. Diagnose driver. |
| 0–49 | **Red** | At risk. Immediate intervention. Executive engagement. |

### Job 2 — Churn risk analysis

Score every customer on behavioral signals, weighted.

| Signal | Weight | Indicators |
|---|---|---|
| **Usage decline** | 30% | Login drop, feature adoption decrease, DAU/MAU decline |
| **Engagement drop** | 25% | Meetings cancelled, response time increased, NPS dropped |
| **Support issues** | 20% | Open escalations, unresolved critical tickets, satisfaction decline |
| **Relationship signals** | 15% | Champion left the company, sponsor change, competitor mentions |
| **Commercial factors** | 10% | Contract type, pricing complaints, customer's budget cuts |

Output tiers:

| Score | Tier | Intervention |
|---|---|---|
| 80–100 | **Critical** | Executive escalation today |
| 60–79 | **High** | Urgent CSM intervention this week |
| 40–59 | **Medium** | Proactive outreach scheduled |
| 0–39 | **Low** | Standard monitoring |

### Job 3 — Expansion opportunity

Identify upsell, cross-sell, and seat expansion opportunities. Prioritize by effort and revenue impact.

- **Upsell** — upgrade to a higher tier or higher usage band of the existing product
- **Cross-sell** — add a new product module or SKU
- **Expansion** — add more seats, more departments, more usage in the same product

Output is a ranked opportunity list: customer + opportunity type + estimated ARR impact + recommended action + priority score.

---

## Required user context

This skill is data-driven. The user supplies a JSON file with the customer portfolio. Schema in `examples/data/sample_customer_data.json`.

| Field group | Required for |
|---|---|
| Customer basics (id, name, segment, ARR, contract end date) | All jobs |
| Usage data (logins, feature adoption, DAU/MAU) | Health + Churn |
| Engagement data (NPS, CSAT, meeting attendance) | Health + Churn |
| Support data (ticket volume, escalations, resolution time) | Health + Churn |
| Relationship data (sponsor engagement, multi-threading, sentiment) | Health + Churn |
| Contract data (seats licensed, seats active, plan tier, available tiers) | Expansion |
| Product usage data (per-module adoption flags) | Expansion |
| Department/role data (current departments, potential departments) | Expansion |

Missing fields cause specific jobs to be partial — the skill flags what it can't score, doesn't silently fill with defaults.

---

## Companion script

`scripts/customer_analyzer.py` runs all three jobs deterministically. Stdlib only.

Usage:
```
python scripts/customer_analyzer.py customer_data.json --job health
python scripts/customer_analyzer.py customer_data.json --job churn
python scripts/customer_analyzer.py customer_data.json --job expansion
python scripts/customer_analyzer.py customer_data.json --job all
python scripts/customer_analyzer.py customer_data.json --job all --format json
```

Default output is human-readable. `--format json` for piping into other tools.

The script handles the math. This skill handles the interpretation, the playbook recommendations, and the narrative for the user.

---

## Workflow — end-to-end

When the user asks for a portfolio review:

1. Confirm the user has supplied a current `customer_data.json` file (verify schema match).
2. Run `customer_analyzer.py customer_data.json --job all`.
3. Read the output.
4. Surface:
   - Top 3 churn risks with the specific signals driving each
   - Top 3 health drops since last period (if previous data is provided)
   - Top 3 expansion opportunities ranked by revenue × likelihood
5. Recommend a one-week action plan: who calls whom, what the message is, what success looks like.

---

## Playbook recommendations by tier

| Health | Action |
|---|---|
| Red | Executive sponsor outreach within 48 hours. Full account replay. Save plan with named owner. |
| Yellow | CSM touches up 2x. Diagnose dominant declining dimension. Schedule a tactical 30-min review. |
| Green | Quarterly check-in. Mine for expansion. Reference for case study. |

| Churn risk | Action |
|---|---|
| Critical | Executive escalation. Renewal team engaged. Save-or-loss decision within 30 days. |
| High | CSM intervention within the week. Identify single dominant risk factor and address. |
| Medium | Proactive outreach within 2 weeks. Adjust touch cadence. |
| Low | No special action. Maintain monitoring. |

| Expansion priority | Action |
|---|---|
| High | Account plan with named owner. Outreach this quarter. |
| Medium | Add to next quarter's expansion pipeline. |
| Low | Track. Revisit in 6 months. |

See `references/intervention-playbooks.md` for full intervention playbooks per scenario.

---

## Proactive Triggers

- **A Green customer dropped 10+ points since last period** → flag. A declining Green is more urgent than a stable Yellow. The trend is the signal.
- **Two or more Critical-tier risks in the same week** → flag as a portfolio-level issue, not a customer-level issue. Look for shared root cause.
- **No previous-period data supplied** → flag. Single-snapshot analysis misses trend. Ask the user for last period's data if available.
- **An expansion opportunity is High priority for a customer in Yellow or Red health** → flag the conflict. Don't pitch expansion to an unhealthy customer. Fix health first.
- **A customer's renewal is within 90 days and health is Yellow** → flag as a renewal risk regardless of churn-risk score.
- **A customer's sponsor changed in the last quarter** → flag. New sponsor = highest churn risk window in the customer lifecycle.

---

## Output Artifacts

| When the user asks for... | You return... |
|---|---|
| "score the portfolio" | Health classification per customer + Red/Yellow/Green counts + top 5 dropping accounts |
| "who's about to churn" | Critical and High tier accounts + dominant risk signal per account + one-week intervention plan |
| "where's the growth in our base" | Top 10 expansion opportunities + estimated ARR + recommended action per opp |
| "prep me for the QBR with <customer>" | Customer-specific health and churn scores + expansion options + 3 talking points |
| "portfolio review" | All of the above synthesized into a one-page summary with prioritized actions |

---

## Related Skills

- **cold-outreach** — Use for new-business prospecting outside the existing customer base.
- **rfp-engineer** — Use when an existing customer issues an RFP for adjacent product (mid-stage expansion).
- **voice-keeper** — Optional, for any customer-facing communication this skill helps draft.

---

## Limitations

- **No real-time data.** Operates on point-in-time JSON snapshots. Upstream pipeline must export data into the expected schema.
- **No CRM or CS-platform integration.** Data must be exported from Salesforce/Gainsight/etc. and reshaped manually or by an ETL job.
- **Deterministic only — no ML.** Scoring is algorithmic with explicit weights. No predictive model.
- **Thresholds are defaults.** Different industries and price points need different thresholds. Override in the data file or via flags.
- **Revenue estimates are approximations.** Expansion ARR estimates use simple multiples (seats × ARPU, tier delta × discount). They're directionally correct, not precise.
- **No causality.** This skill correlates signals to risk and opportunity. Root-cause analysis is the user's job.

---

## References

- [health-scoring-framework.md](references/health-scoring-framework.md) — dimension definitions, weight rationale, threshold calibration by segment
- [churn-signal-detection.md](references/churn-signal-detection.md) — full signal catalog with diagnostic questions per signal
- [expansion-opportunity-mapping.md](references/expansion-opportunity-mapping.md) — opportunity types, sizing methodology, account-mining playbook
- [intervention-playbooks.md](references/intervention-playbooks.md) — playbook per tier, including scripts for the first call

---

## Example data schema

See `examples/data/sample_customer_data.json` for the full expected structure with all fields populated.
