# Pipeline Health Framework

The full methodology behind `revops_analyzer.py --job pipeline`. How to read pipeline coverage, conversion, velocity, aging, and threading — and what to do when each goes red.

---

## The five pipeline health metrics

| Metric | What it measures | Healthy band |
|---|---|---|
| **Coverage ratio** | Pipeline value ÷ quota | 3x–5x for next quarter |
| **Stage conversion** | Move-through rate stage-to-stage | Compare to your historical |
| **Sales velocity** | Pipeline × win rate ÷ cycle days | Track trend, not absolute |
| **Deal aging** | Days a deal sits in current stage | <2x historical average |
| **Threading depth** | Contacts per deal | <20% of pipeline value single-threaded |

Each is a leading indicator of revenue 1–3 quarters out. Read together, they tell the truth about whether you'll hit the number.

---

## Coverage ratio — the macro health check

**Definition:** `Pipeline value at any stage ÷ Quota for the period`

**Healthy band:**
- 3x for next quarter (mid-confidence)
- 4x for next-next quarter (lower confidence; more pipeline needed because more will die)
- 5x+ for far-future quarters (build runway)

**Below 2x:** You won't hit the quarter unless win rates spike. Sound the alarm.
**3x–5x:** Healthy. Standard execution.
**Above 6x:** Either pipeline is inflated with junk, or quotas are too low. Audit either way.

### Coverage by segment

If you have a mid-market team and an enterprise team, calculate coverage separately. Enterprise deals have longer cycles and higher slippage — need higher coverage. Mid-market is faster — can run on tighter coverage.

| Segment | Healthy coverage |
|---|---|
| SMB | 2.5x – 3x |
| Mid-Market | 3x – 4x |
| Enterprise | 4x – 5x |
| Strategic / 7-figure | 5x+ |

### When coverage is below threshold

**This quarter, below 2x:** Mostly not fixable. Pipeline needs 6+ weeks to build. Either accept the miss and prepare leadership, or look for accelerable in-quarter deals (rare).

**Next quarter, below 3x:** Still fixable. Increase outbound. Re-engage stalled deals. Run a focused campaign.

**Two quarters out, below 4x:** Long runway problem. Probably a top-of-funnel issue (marketing, SDR efficiency). Investigate the funnel, not the closer.

---

## Stage conversion rates

**Definition:** Of deals in stage N at the start of the period, what % moved to stage N+1 by end of period?

Track per stage, per rep, per segment.

### Default stages (adjust to your sales process)

| Stage | What it represents |
|---|---|
| Lead | Marketing qualified; SDR working |
| Discovery | First meeting held; pain confirmed |
| Demo | Product seen; technical fit validated |
| Proposal | Pricing shared; commercial discussion |
| Negotiation | Contract in motion; final terms |
| Closed Won | Signed |

### Healthy stage conversion benchmarks (typical B2B SaaS)

| Stage transition | Healthy rate |
|---|---|
| Lead → Discovery | 20–35% |
| Discovery → Demo | 50–70% |
| Demo → Proposal | 40–60% |
| Proposal → Negotiation | 60–80% |
| Negotiation → Closed Won | 50–70% |

These are starting points. Build your own benchmark from 12+ months of historical data. Stage conversion rates that diverge significantly from these usually indicate a process problem at that stage.

### When a stage conversion drops

Specific diagnosis per stage:

| Stage where conversion dropped | Likely cause |
|---|---|
| Lead → Discovery | SDRs aren't qualifying; or leads are wrong fit |
| Discovery → Demo | Discovery quality poor; or demo isn't earning the spot |
| Demo → Proposal | Demo is feature-tour-not-workflow; or champion not engaged |
| Proposal → Negotiation | Pricing is off; or you haven't aligned with economic buyer |
| Negotiation → Closed Won | Contract terms, legal review, or competitor entered |

When conversion drops at a stage, dig into the deals that fell out. The pattern reveals the cause.

---

## Sales velocity

**Definition:** `(Number of opportunities × Average deal value × Win rate) ÷ Sales cycle days`

Expresses revenue earned per day across the pipeline.

**Healthy interpretation:** Velocity matters more as a trend than as an absolute number. Track period-over-period.

**Velocity dropping** = at least one of:
- Fewer opportunities (top-of-funnel issue)
- Smaller deal sizes (downmarket pressure or discounting)
- Lower win rate (competitive issue or fit problem)
- Longer cycle (process issue or buyer paralysis)

### Diagnosis when velocity slows >15%

Run each lever separately:

```
Δ velocity = Δ opportunities × Δ deal value × Δ win rate / Δ cycle
```

Compute the percentage change in each lever period-over-period. The lever with the largest negative change is the one to address.

### Lever-specific responses

| Lever | If declining | Response |
|---|---|---|
| Opportunities | Drop in funnel volume | Marketing demand-gen review |
| Deal value | Average deal getting smaller | Audit discounts; check segment mix |
| Win rate | Losing more head-to-head | Competitive review; battlecards update |
| Cycle days | Deals taking longer | Process audit; review stage definitions |

---

## Deal aging

**Definition:** Days a deal has been in its current stage.

**Compare to historical average for that stage.** A deal aging 2x the average is likely slipping. A deal aging 3x is very likely slipping.

### Why aging matters

Most reps assume aging deals will close "next month." Most don't. The statistics:

- Deal at 1x average age: ~70% close-as-expected
- Deal at 2x average age: ~40% close-as-expected
- Deal at 3x average age: ~15% close-as-expected
- Deal at 4x+ average age: ~5% close-as-expected

The script flags any deal >2x historical baseline. These deals should be:
- Re-evaluated for actual close probability
- Either accelerated with specific action or moved out of current-period commit
- If the rep keeps committing them, recalibrate their forecast

### Common aging causes

| Stage | Common stall cause |
|---|---|
| Discovery | No real pain identified; rep keeps "checking in" without value |
| Demo | Demo went poorly or to wrong stakeholder; deal not actually advancing |
| Proposal | Pricing wrong, or buyer not actually ready for proposal |
| Negotiation | Legal/procurement stuck; or you've lost executive sponsor attention |

---

## Threading depth

**Definition:** Count of distinct customer-side contacts engaged with the deal.

**Healthy band:** Most deals should have 3+ contacts engaged by Demo stage. By Negotiation, 5+ for enterprise deals.

### Why threading matters

Single-threaded deals have ~3x higher churn rate post-close AND ~2x higher loss rate pre-close. The risks:

- Your contact leaves → deal restarts from zero
- Your contact gets reassigned → momentum dies
- Your contact loses internal political battle → no advocate

### The threading rule

For deals at Proposal or later stages, the script flags any deal with <3 contacts. Single-threaded high-value deals at Proposal+ are the single biggest pipeline risk most teams underestimate.

**Action when flagged:**
- Ask the contact for an introduction to one more stakeholder
- Frame as "want to make sure we've validated with [other role] before sending the contract"
- If the contact resists introductions, that itself is a signal

---

## Reading the dashboard — the weekly RevOps ritual

Every Monday, run:

```
python revops_analyzer.py pipeline_data.json --job pipeline
```

Read in this order:

1. **Coverage** — is this quarter's number defensible?
2. **Stage conversion vs. historical** — any stage suddenly underperforming?
3. **Sales velocity trend** — better or worse than last week?
4. **Aging flags** — which deals are slipping?
5. **Single-threaded flags** — which deals are at risk?

For each red signal, identify:
- The specific deal or rep involved
- The action this week to address it
- The owner

This is your weekly action list. Skip nothing.

---

## When the analyzer disagrees with your gut

Sometimes the math says one thing and the rep's instinct says another.

**Default to the math** when:
- Aging deals being re-committed quarter after quarter
- Reps claiming "this is the quarter" three quarters in a row
- Coverage is structurally low and there's no funnel response

**Default to the rep** when:
- The rep can name the specific customer change driving the optimism (M&A, exec change, budget release)
- There's verifiable champion activity (multiple recent meetings, named approver, specific dates)
- A specific catalyst has a real date attached

The math is right more often than gut. But gut sometimes catches signals the math doesn't — like a champion who just emailed at midnight saying "we're going to push this through."

---

## What the analyzer doesn't capture

- **External shocks** — economic conditions, industry-specific stress
- **Strategic deal value** — a $50k logo deal that unlocks $5M of pipeline isn't visible in the math
- **Quality of activity** — number of meetings ≠ quality of engagement
- **Win-rate by competitive context** — generic win rate hides specific patterns

Use the analyzer as the floor of your read, not the ceiling. Layer judgment on top.

---

## Recalibration cadence

Quarterly:
- Update historical averages used for aging flags
- Recalculate stage conversion benchmarks
- Adjust coverage thresholds if win rate is structurally changing
- Update the script's defaults if they've drifted from reality

The framework only works if its baselines reflect your current reality. Treat the recalibration as part of QBR — owned by RevOps leadership.
