# GTM Efficiency Benchmarks

What healthy unit economics look like, by company stage. The math behind `revops_analyzer.py --job gtm`, with industry benchmarks and what to do when each metric goes red.

---

## The four core metrics

| Metric | Formula | What it measures |
|---|---|---|
| **Magic Number** | `(Net New ARR × 4) ÷ S&M spend` | Efficiency of go-to-market investment |
| **LTV:CAC** | `Customer Lifetime Value ÷ Customer Acquisition Cost` | Long-term unit economics |
| **CAC Payback** | `CAC ÷ (Monthly Recurring Revenue × Gross Margin %)` | Time to recover the cost of acquiring a customer |
| **Burn Multiple** | `Net Burn ÷ Net New ARR` | How efficiently you're converting capital to revenue |

Each measures a different dimension of GTM efficiency. Healthy unit economics require all four to be in healthy bands.

---

## Magic Number

**Definition:** A SaaS-specific ratio that measures how much net new ARR you generate per dollar of sales and marketing spend, annualized.

**Formula:** `(Net New ARR × 4) ÷ S&M spend in same quarter`

The ×4 annualizes the quarterly net new ARR to compare against quarterly S&M spend.

### Healthy bands

| Magic Number | Interpretation |
|---|---|
| **>1.0** | Excellent — consider increasing S&M investment to accelerate growth |
| **0.75 – 1.0** | Healthy — sustainable GTM motion |
| **0.5 – 0.75** | Concerning — investigate which segments are dragging efficiency |
| **<0.5** | GTM model breaking — board-level conversation |

### By stage

| Company stage | Healthy Magic Number |
|---|---|
| Seed / Series A | 0.5–0.75 (figuring it out) |
| Series B | 0.75–1.0 (motion stabilizing) |
| Series C+ | 0.75–1.5 (scale efficiency) |
| Mature / public | 0.75+ (predictable efficiency) |

### When Magic Number drops

Diagnose by separating:

1. **Net New ARR component** — is new business + expansion slowing, or is churn accelerating?
2. **S&M component** — has spend grown without proportional revenue?

If revenue is slowing: front-of-funnel issue. Marketing demand-gen audit.
If spend has grown: efficiency leak. Audit headcount, programs, vendors.

---

## LTV:CAC ratio

**Definition:** Long-term value of a customer divided by the cost to acquire them.

**Formula:**

```
LTV = (Average Revenue Per Account × Gross Margin %) ÷ Churn rate
CAC = (Total S&M spend) ÷ (Number of new customers acquired)
LTV:CAC = LTV ÷ CAC
```

### Healthy bands

| LTV:CAC | Interpretation |
|---|---|
| **>5:1** | Excellent — possibly under-investing in growth |
| **3:1 – 5:1** | Healthy — standard SaaS unit economics |
| **2:1 – 3:1** | Concerning — margin pressure |
| **<2:1** | Unsustainable — fix before scaling |

### LTV:CAC by segment

| Segment | Healthy LTV:CAC |
|---|---|
| SMB | 3–5:1 (high churn, low CAC) |
| Mid-market | 4–6:1 |
| Enterprise | 6–10:1 (low churn, high CAC) |
| Strategic | 10+ (multi-year contracts, very low churn) |

### When LTV:CAC drops

Three levers to investigate:

1. **Churn rising** — LTV shrinks because customer lifetime is shorter
2. **ARPU shrinking** — LTV shrinks because per-customer revenue is lower
3. **CAC rising** — efficiency drop in acquisition

Most LTV:CAC declines are churn-driven, not CAC-driven. Audit churn first.

---

## CAC Payback Period

**Definition:** Months to recover the customer acquisition cost.

**Formula:** `CAC ÷ (Monthly Recurring Revenue × Gross Margin %)`

### Healthy bands by segment

| Segment | Healthy CAC Payback |
|---|---|
| SMB | 6–12 months |
| Mid-market | 12–18 months |
| Enterprise | 18–24 months |
| Strategic | 24–36 months (longer cycle justifies longer payback) |

CAC payback above 24 months in any segment except strategic is a cash-efficiency concern. The business is investing more cash up front than the unit economics justify.

### What to do when CAC payback is too long

Three levers:

1. **Reduce CAC** — improve sales efficiency, marketing efficiency, channel mix
2. **Increase ARPU** — upsell, package design, pricing increases
3. **Improve gross margin** — reduce service costs, infrastructure costs, COGS

CAC reduction is usually the highest-leverage. Reduce wasteful spend (under-performing channels, oversized sales teams) before changing pricing.

---

## Burn Multiple

**Definition:** Net cash burn divided by net new ARR. Measures how much capital you're burning per dollar of recurring revenue created.

**Formula:** `Net Burn ÷ Net New ARR (in same period)`

### Healthy bands

| Burn Multiple | Interpretation |
|---|---|
| **<1** | Best-in-class — creating ARR faster than burning cash |
| **1 – 1.5** | Healthy — sustainable investment |
| **1.5 – 2** | Concerning — efficiency under pressure |
| **>2** | Burning too much for too little |

### By stage

| Stage | Healthy Burn Multiple |
|---|---|
| Seed | 2–3 (early experimentation) |
| Series A | 1.5–2.5 (motion building) |
| Series B+ | <1.5 (efficient scale) |
| Late-stage / pre-IPO | <1 (efficient toward profitability) |

### When Burn Multiple goes red

The lever to fix:

1. **Cut burn** if net new ARR is stable but burn is growing — discipline issue
2. **Accelerate ARR** if burn is stable but ARR is slowing — GTM issue
3. **Both** if both are deteriorating — strategic recalibration needed

---

## How the four metrics interact

These metrics tell a coherent story together:

| All four healthy | Investment thesis works; scale faster if possible |
|---|---|
| Magic Number healthy, others weak | Growth is happening but unit economics are bad; growth is unsustainable |
| LTV:CAC healthy, Magic Number weak | Unit economics work but GTM motion is inefficient |
| CAC Payback long, others healthy | Capital intensity high; need patience or different financing |
| All weak | Strategic crisis; rethink GTM or product-market fit |

---

## Industry benchmarks (B2B SaaS, 2024–2026)

Public SaaS company averages (when their data is reported):

| Stage | Magic | LTV:CAC | CAC Payback | Burn Multiple |
|---|---|---|---|---|
| Series B | 0.7 | 3.5:1 | 18 mo | 1.5 |
| Series C/D | 0.8 | 4:1 | 16 mo | 1.2 |
| Public, growth | 0.9 | 4.5:1 | 14 mo | 0.9 |
| Public, mature | 0.75 | 5:1 | 18 mo | <0.5 |

Your business may diverge from these — different segment focus, different pricing model, different customer concentration. The benchmarks are reference points, not rules.

---

## How to read your unit economics

Run quarterly:

```
python revops_analyzer.py financial_data.json --job gtm
```

The output gives you each metric with industry benchmark for comparison. Then read in this order:

1. **Magic Number** — Is the GTM motion working?
2. **LTV:CAC** — Are the unit economics sustainable?
3. **CAC Payback** — Is capital efficiency acceptable for our stage?
4. **Burn Multiple** — Are we converting capital to revenue efficiently?

For each red signal, identify the dominant lever and the corrective action.

---

## When to invest more vs. cut

Best-in-class teams use these metrics to decide when to step on the gas vs. when to pull back.

**Invest more when:**
- Magic Number >1.0 (every dollar of S&M is returning multiple dollars of ARR)
- LTV:CAC >5:1 (unit economics support higher acquisition spend)
- CAC Payback within healthy band for segment
- Burn Multiple <1

**Pull back when:**
- Magic Number <0.5
- LTV:CAC <2:1
- CAC Payback >2x stage-appropriate band
- Burn Multiple >2

Most companies misread the signal in both directions — pulling back when they should invest (because they're scared of burn), or investing when they should pull back (because they're focused on growth at all costs).

---

## What the metrics don't capture

| Limitation | What it means |
|---|---|
| Quarterly metrics lag reality by 60–90 days | The signal you see today reflects choices made a quarter ago |
| Don't capture quality of revenue | A $1M deal with high churn isn't worth a $1M deal with multi-year commit |
| Don't capture strategic value | A logo deal that unlocks $5M of pipeline isn't visible in CAC math |
| Single-period snapshots can mislead | Trend matters more than any one period |
| Aggregate hides segment-level dysfunction | Healthy total can mask one segment in crisis |

Use these metrics as the floor of analysis, not the ceiling. Layer judgment, segment breakdown, and trend over time.

---

## Recalibration cadence

Quarterly:
- Update benchmarks if your business has materially changed
- Adjust segment thresholds if mix has shifted
- Recompute LTV with actual churn (not assumed churn)

Annually:
- Review the calculation methodology — are you including the right costs in CAC? The right revenue in LTV?
- Compare against peer companies (your investors can help with benchmarks)
- Decide whether the four core metrics are still the right ones, or whether to add (e.g., NRR, gross margin trend)

GTM efficiency metrics are the financial vocabulary of revenue. Get them right, defend them rigorously, and use them to make decisions — don't just report them in a board deck.
