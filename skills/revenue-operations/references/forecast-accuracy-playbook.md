# Forecast Accuracy Playbook

The methodology behind `revops_analyzer.py --job forecast`. How to measure forecast accuracy, detect bias, and build the calibration ritual that improves accuracy over time.

---

## Why forecast accuracy matters

A bad forecast costs more than a bad number. It corrodes:

- Hiring plans (you over-hire or under-hire based on forecasted revenue)
- Spending decisions (marketing, infrastructure, R&D)
- Board trust (consistent misses destroy credibility)
- Rep trust (reps stop forecasting honestly if their commits get punished)

The point of measuring forecast accuracy isn't to assign blame — it's to improve the system that produces forecasts.

---

## The two core metrics

### MAPE — Mean Absolute Percentage Error

```
MAPE = average across periods of |actual - forecast| / actual
```

This is the magnitude of the miss, regardless of direction.

| MAPE | Interpretation |
|---|---|
| <5% | Excellent — forecast is highly reliable |
| 5–10% | Good — forecast is usable for planning |
| 10–20% | Concerning — investigate per-rep and per-segment |
| 20–30% | Broken — board-level issue |
| >30% | Forecast is essentially random |

MAPE under 10% is the standard target for mature SaaS sales orgs. Under 5% is best-in-class.

### Forecast bias

```
bias = average across periods of (forecast - actual) / actual
```

This is the **direction** of the miss.

| Bias | Direction | What it means |
|---|---|---|
| +10% to +30% | Over-forecasting | Optimism, sandbagging risk, or pressure to commit |
| -5% to +5% | Balanced | Forecast process is sound |
| -10% to -30% | Under-forecasting | Conservatism, fear of missing, or low confidence |
| Beyond ±30% | Forecast is broken | Process issue, not magnitude |

### MAPE vs. bias — both matter

A forecast can have low MAPE and high bias (consistently 10% off in the same direction) or high MAPE and low bias (random misses that average out). Different problems require different fixes.

| MAPE | Bias | What's wrong |
|---|---|---|
| Low | Low | Forecast is healthy |
| Low | High positive | Sandbagging — reps commit low, beat consistently |
| Low | High negative | Reps under-commit; pipeline is hiding |
| High | Low | Random — process is noisy, no systematic error |
| High | High positive | Pressure or optimism; deals are being inflated |
| High | High negative | Confidence collapse; reps don't trust pipeline |

---

## How to read the analyzer output

The script outputs MAPE, bias, period count, and verdicts.

### Sample interpretation

```
MAPE: 15.09%
Bias: +15.09% (over)
Periods analyzed: 5

Verdicts:
- MAPE at 15.1% — concerning; investigate per-rep and per-segment
- Chronic over-forecasting (+15.1%) — calibration cycle recommended
```

What this tells you:
- The forecast missed by ~15% on average — not random, but systematic
- The misses were all in the same direction (over) — the team consistently commits more than they close
- This is a calibration problem, not a sales execution problem

The fix: forecast calibration, not "close more deals."

---

## Diagnosing forecast inaccuracy

When MAPE is too high, drill down systematically.

### Step 1 — Per-rep accuracy

Calculate MAPE per rep. Identify the outliers:
- Reps with consistently high MAPE: they don't have stable visibility into their deals
- Reps with positive bias: they over-commit (often pressure-driven)
- Reps with negative bias: they sandbag (often manager-relationship driven)

### Step 2 — Per-segment accuracy

Some segments are intrinsically harder to forecast (e.g., enterprise deals with longer cycles). Different MAPE benchmarks per segment:

| Segment | Healthy MAPE |
|---|---|
| SMB / transactional | <5% |
| Mid-market | <10% |
| Enterprise | <15% |
| Strategic / multi-year | <20% (and even that's hard) |

If a segment's MAPE is 2x its expected band, there's a forecast process problem specific to that segment.

### Step 3 — Per-stage accuracy

Forecasts of late-stage deals (Negotiation, Verbal Commit) should be more accurate than forecasts of early-stage (Proposal, Discovery).

If Negotiation-stage deals are forecasted with the same MAPE as Discovery-stage, your stages are mislabeled. Reps are calling "Negotiation" deals that aren't really there.

### Step 4 — Worst-miss deal review

For each forecasted period that missed, identify the top 3 deals that contributed most to the miss:
- Deals committed that didn't close
- Deals expected at full value that closed smaller
- Deals not forecasted that did close (sandbagged, or genuinely surprised)

Each of these 3 deals has a story. The stories, over time, reveal the systemic issue:
- Customer never had budget → discovery process is broken
- Champion left → threading practice is too thin
- Deal closed smaller → pricing/discount process is leaky
- Sandbagged → manager-rep relationship is creating dishonesty

---

## The calibration ritual

If MAPE is consistently >10%, run a calibration cycle.

### Weekly: forecast call

- Every rep walks through their commit and best-case numbers
- Manager challenges specific deals (especially aging ones)
- Manager notes any deals that "always slip" — those are forecast liabilities

### Monthly: forecast post-mortem

- Compare actuals to forecast
- Identify the top miss deals (per Step 4 above)
- Each miss has a "lesson" — what would have predicted this earlier?
- Update the forecast playbook based on the lessons

### Quarterly: process recalibration

- Recalculate MAPE and bias by rep, segment, stage
- If MAPE has been >10% for two quarters, change something structural — stage definitions, forecast categories, commit criteria
- Coach reps with high bias (in either direction)

### Annually: framework review

- Are forecast categories still right (Pipeline, Best Case, Commit, Closed)?
- Are the thresholds in the script (BID_THRESHOLD etc.) still right for your business?
- Update defaults if needed

---

## Common forecast process problems

### Problem 1 — Reps treat "Commit" as aspirational, not promised

Symptom: chronic over-forecasting; reps commit deals that "should close" not deals that "will close."

Fix: redefine Commit as "I will close this in the period or I owe the team an explanation." Hold reps to the standard. Within 1–2 quarters, MAPE drops dramatically.

### Problem 2 — Sandbagging

Symptom: reps under-commit, beat consistently. Manager looks good. Forecast accuracy looks fine on Commit but actual revenue is much higher than what was committed.

Fix: change the incentive. Track "forecast vs. actual" not just "did they beat commit?" Reward accuracy, not just over-performance.

### Problem 3 — Stage abuse

Symptom: deals jump from Discovery to Negotiation without proper stage progression. Forecasts based on stage are unreliable.

Fix: enforce stage exit criteria. A deal moves to Negotiation only when specific objective criteria are met (verbal commit from economic buyer, etc.).

### Problem 4 — Late-stage uncertainty

Symptom: deals slip from one period to the next at the very end (procurement, legal). Forecast looks fine until the last week.

Fix: include legal/procurement timeline in the deal record. Reps must show "signature by [date]" with specific dependencies. If they can't, the deal isn't really at Negotiation.

### Problem 5 — Single-threaded surprises

Symptom: deals that looked closed-bound suddenly die because the contact left or got reassigned.

Fix: enforce multi-threading at late stages. Single-threaded deals don't qualify for Commit category.

---

## Forecast categories — recommended structure

Most B2B SaaS uses this structure:

| Category | What it means | Expected close rate |
|---|---|---|
| **Closed-won** | Already signed | 100% |
| **Commit** | I will close this in-period or owe an explanation | 90%+ |
| **Best case** | Realistic stretch goal | 70–85% |
| **Upside** | Stretch — needs everything to break right | 40–60% |
| **Pipeline** | Active but not forecasted in-period | <30% |

Track conversion from each category to closed-won quarterly. If "Commit" deals close at 70% (not 90%), the category is broken.

---

## When to escalate to leadership

| Condition | Action |
|---|---|
| MAPE >15% for two consecutive quarters | Escalate to CRO; consider process audit |
| Single quarter MAPE >25% | Escalate; investigate specific causes immediately |
| Sustained bias >10% (either direction) | Recalibration cycle; coach the team |
| Specific rep MAPE >25% | Coaching conversation; possibly remove from commit responsibility temporarily |
| Strategic deals consistently sliding | Reassess sales process for strategic segment |

---

## What forecast accuracy is not

Forecast accuracy is not a measure of sales performance. A rep can have great quota attainment and bad forecast accuracy (they overcommit and over-deliver). Another rep can have okay attainment and great forecast accuracy (they're predictable).

Track both. They measure different things.

- Quota attainment = output quality
- Forecast accuracy = process quality

A great sales org has both. A merely good one has one but not the other.
