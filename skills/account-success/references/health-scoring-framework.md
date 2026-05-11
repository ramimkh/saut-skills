# Health Scoring Framework

The methodology, weight rationale, and threshold calibration behind the customer health score `customer_analyzer.py --job health` produces.

---

## The four dimensions

Customer health combines four weighted dimensions:

| Dimension | Weight | What it measures |
|---|---|---|
| **Usage** | 30% | Whether the customer is actively using the product |
| **Engagement** | 25% | Whether the customer is engaged with your team |
| **Support load** | 20% | Whether the customer is succeeding without excessive support burden |
| **Relationship** | 25% | Whether the customer-vendor relationship is structurally sound |

Total: 100%. Each dimension scored 0–100. Weighted average produces the customer's health score.

---

## Why these four dimensions and not others

The four dimensions emerged from analyzing churn patterns across SaaS companies. The strongest predictors of renewal/churn fell into these buckets. Other dimensions you might consider:

- **NPS / CSAT** — folded into Engagement
- **Revenue / ARR** — used as a weighting factor for prioritization, not health itself
- **Tenure** — predicts churn (newer customers churn more) but is not actionable, so it's not in the score
- **Industry / segment** — used to calibrate thresholds, not as a dimension

The four chosen dimensions are all **actionable**. If a customer scores low on Usage, you can take specific action to improve it. Same for the other three.

---

## Why the weights

| Dimension | Weight | Reasoning |
|---|---|---|
| Usage | 30% | Highest because non-usage is the strongest predictor of churn. A customer who isn't using the product won't renew. |
| Engagement | 25% | Strong predictor — customers who don't engage with your team can't be saved when problems emerge |
| Support | 20% | Lower because high support load is often a signal of high engagement (which is good), so it's a more ambiguous signal |
| Relationship | 25% | Equal to Engagement — structural relationship health predicts long-term retention |

You can adjust weights if your data shows different patterns. For most SaaS, these weights produce a useful score within the first quarter of use.

---

## Per-dimension definitions

### Usage (30% weight)

Components:

- **Login frequency** — How often does the customer log in?
- **Feature adoption breadth** — How many of the core features are being used?
- **DAU/MAU ratio** — Of monthly active users, how many are daily active?

Formula in `customer_analyzer.py`:

```
usage_score = average of:
  - login_frequency / 20 capped at 100 (assuming 20 logins/month = full)
  - feature_adoption * 100 (range 0.0-1.0 → 0-100)
  - dau_mau_ratio * 100 (range 0.0-1.0 → 0-100)
```

### Engagement (25% weight)

Components:

- **NPS score** — Customer's most recent NPS rating
- **CSAT score** — Customer's most recent CSAT
- **Meeting attendance** — Percentage of scheduled meetings actually attended

Formula:

```
engagement_score = average of:
  - (nps_score + 100) / 2 (NPS -100 to +100 → 0-100)
  - csat * 20 if on 1-5 scale, else csat
  - meeting_attendance * 100
```

### Support (20% weight)

Components:

- **Open tickets** — Lower is better
- **Escalation rate** — Lower is better
- **Average resolution time** — Lower is better

Formula:

```
support_score = average of:
  - max(0, 100 - open_tickets * 10)
  - max(0, 100 - escalation_rate * 100)
  - max(0, 100 - avg_resolution_hours * 2)
```

This dimension uses inverse scoring — low values produce high scores.

### Relationship (25% weight)

Components:

- **Executive sponsor engagement** — Is the sponsor actively engaged?
- **Multi-threading depth** — How many distinct contacts at the customer interact with you?
- **Renewal sentiment** — What's the assessed sentiment from the last touch?

Formula:

```
relationship_score = average of:
  - exec_sponsor_engagement * 100 (range 0.0-1.0 → 0-100)
  - min(multi_threading_depth / 5, 1.0) * 100 (5+ contacts = full)
  - renewal_sentiment * 100 (range 0.0-1.0 → 0-100)
```

---

## Classification thresholds

| Score | Classification | Default action |
|---|---|---|
| 75–100 | **Green** | Standard cadence; mine for expansion |
| 50–74 | **Yellow** | Increase touch frequency; diagnose dominant declining dimension |
| 0–49 | **Red** | Executive intervention within 48 hours |

These are defaults. Calibrate to your business:

| Business type | Adjustment |
|---|---|
| Enterprise (low volume, high ARR) | Tighten the Green threshold (78–80 instead of 75); even small declines matter at high ARR |
| SMB (high volume, low ARR) | Loosen the Yellow threshold (45 instead of 50); you can't deeply engage everyone |
| Mission-critical product (e.g., security, financial) | Tighten all thresholds; small declines have outsized impact |
| Adoption-driven product (e.g., productivity) | Standard thresholds; usage is the leading indicator |

---

## Trend matters more than the snapshot

A customer at score 80 dropping 10 points period-over-period is **higher risk** than a customer stable at 65.

The skill's proactive trigger surfaces this: "A Green customer dropped 10+ points since last period."

When `customer_analyzer.py` is fed `previous_period` data, it computes the trend automatically. Always include previous-period data when running the analyzer. Single-snapshot analysis misses the most actionable signal.

---

## Segment-aware benchmarking

A score of 75 means something different for Enterprise vs. SMB customers.

| Segment | Median healthy score | Reasoning |
|---|---|---|
| Enterprise | 80+ | Higher engagement expected; structural relationship investment |
| Mid-Market | 70+ | Solid engagement but less depth than Enterprise |
| SMB | 60+ | More self-serve; lower touch frequency baseline |

If you're scoring an Enterprise customer at 70, that's actually concerning even though it's above the generic Yellow threshold. Adjust expectations to segment.

---

## Common scoring questions

### "Why is my customer Yellow when they're using the product heavily?"

Heavy usage + low engagement + no relationship = Yellow. They're using the product but you have no idea what they think or what they'd say at renewal. The relationship dimension is dragging the score down.

**What to do:** Get on a call with them. The usage is great. The relationship is the risk.

### "Why is this customer Green when they have 8 open support tickets?"

The other three dimensions are compensating. High support load is a signal of engagement, not just pain.

**What to do:** Look at trend. If support load is stable and customer is otherwise healthy, you're fine. If support load is spiking, downgrade attention.

### "What about customers with no data?"

The script uses defaults that don't penalize unnecessarily. Booleans default to false (assume the good case). Floats in 0.0–1.0 range default to 0.5 (neutral). Trend analysis is skipped if previous_period is missing.

You'll know data is sparse because the score will be moderate (around 50–60) regardless of reality. That's a signal to gather more data, not to act on the score.

---

## What the score doesn't capture

- **Sentiment from unstructured sources.** A customer might be venting in your shared Slack channel but the score won't see it unless that signal is fed in.
- **Strategic relevance.** A customer that's strategically important (logo value, case study potential, future expansion) might warrant attention even at a high score.
- **Competitor pressure.** If a competitor is actively recruiting your customer, that's a signal the score doesn't see directly.
- **Industry-specific factors.** Healthcare, finance, gov each have unique health signals not in the default framework.

Use the score as a starting point, not the final word. The CSM's judgment beats the score every time — but the score makes sure the CSM is looking at the right customers.

---

## Recalibration cadence

Review the framework quarterly:

- Are accounts you scored Green actually renewing at >90%?
- Are accounts you scored Red actually churning at >50%?
- Are there churned accounts that scored Green? Why did the framework miss them?
- Are there saved accounts that scored Red? What did the intervention do that the framework didn't predict?

Adjust weights, thresholds, or component formulas based on real data. The framework is a starting point. Your data calibrates it.
