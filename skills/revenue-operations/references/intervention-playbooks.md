# Intervention Playbooks (RevOps)

What to actually do when each metric in `revops_analyzer.py` goes red. Scoring without action is theater. This file maps every metric output to a specific intervention with named owners, timelines, and success criteria.

A parallel file exists at `account-success/references/intervention-playbooks.md` for customer-success interventions. This one is portfolio-level RevOps.

---

## The intervention table — at a glance

| Trigger | Action | Owner | Timing |
|---|---|---|---|
| Coverage <3x quota for current quarter | Pipeline rescue: accelerate top deals + open new pipeline | Sales VP + Demand Gen Lead | This week |
| Coverage <3x for next quarter | Demand-gen review; outbound surge | Marketing + SDR team | Within 2 weeks |
| Stage conversion drop >20% in one stage | Diagnose that stage; coach reps; possibly redefine stage criteria | Sales Manager + Enablement | Within 2 weeks |
| Sales velocity drop >15% | Identify dominant lever (volume, deal size, win rate, cycle); fix | RevOps + relevant function lead | Within 30 days |
| Aging flag — deal >2x baseline | Force deal review; either accelerate or move out of commit | Sales Manager + rep | This week |
| MAPE >15% across 3 forecast periods | Forecast calibration cycle | Sales VP + RevOps | Within 30 days |
| CAC payback >2x stage-appropriate | Audit acquisition cost + ARPU; possibly slow hiring | CFO + CRO | Quarterly review |
| Magic Number <0.5 | Board-level conversation on GTM model | CEO + CRO + Board | Immediate |
| LTV:CAC <2:1 | Unit economics audit; fix churn before scaling spend | CRO + CFO + CS leadership | Within 60 days |
| Burn Multiple >2 | Strategic recalibration of investment vs. growth | CEO + CFO | Quarterly review |

---

## Pipeline coverage playbooks

### Coverage below 3x for current quarter

**Reality:** You are unlikely to hit the quarter unless win rates exceed historical. The quarter requires triage, not strategy.

**The 1-week sequence:**

**Day 1–2: deal acceleration review**
- Pull every deal at Proposal or later
- For each, identify what specifically would close it this quarter
- Categorize: (a) achievable this quarter with specific action, (b) might close but probably slips, (c) won't close this quarter regardless
- Focus all rep effort on category (a)

**Day 3–5: deal acceleration execution**
- Each (a) deal gets a named owner and specific action with date
- VP-level engagement on top 5 deals
- Discount approvals pre-cleared for accelerating commercial close

**Day 5–7: re-forecast**
- Recommit the period number based on actual realistic close-this-quarter list
- Communicate revised number to leadership early — credibility matters more than the original commit

**Success criteria:** Honest re-forecast delivered, not aspirational. Realistic close rate on category (a) deals: 70%+.

### Coverage below 3x for next quarter

**Reality:** 6+ weeks of build time available. Process problem, not crisis.

**The 2-week sequence:**

**Week 1: top-of-funnel diagnosis**
- Marketing demand-gen audit — what's converting, what's not?
- SDR efficiency review — meetings booked per SDR, conversion to discovery
- Are leads coming in but stalling at Lead → Discovery? That's qualification, not volume
- Are leads not coming in? That's a marketing volume issue

**Week 2: corrective action**
- If volume issue: increase marketing spend on top-performing channels; pause low-performing
- If qualification issue: tighten lead-quality criteria; retrain SDRs
- If both: structural problem; escalate to leadership

**Success criteria:** Forward pipeline metric (e.g., meetings booked this week vs. last 4-week average) improving within 30 days.

---

## Stage conversion playbooks

### Stage conversion dropped >20% in one stage

**The 2-week sequence:**

**Week 1: pull the data**
- For each rep, conversion rate at the problem stage over the last 6 months
- Identify whether the drop is concentrated (one rep, one segment) or distributed (everyone)
- Identify any process changes in the last quarter that correlate

**Week 2: targeted intervention**

Specific stage diagnoses:

| Stage where conversion dropped | Diagnosis | Action |
|---|---|---|
| Lead → Discovery | SDRs not qualifying OR leads wrong fit | SDR coaching + lead criteria review |
| Discovery → Demo | Discovery quality poor OR demo not earning spot | Discovery review with sales manager |
| Demo → Proposal | Demo is feature-tour-not-workflow OR no champion | Demo coaching; champion enablement |
| Proposal → Negotiation | Pricing off OR no economic buyer engagement | Pricing audit; multi-threading enforcement |
| Negotiation → Closed Won | Legal stuck OR competitor entered late | Legal process review; competitive intel update |

**Success criteria:** Stage conversion recovers to historical baseline within 2 reporting periods.

---

## Sales velocity playbooks

### Velocity dropped >15% period-over-period

**The 30-day diagnosis:**

Compute the change in each lever:
- Δ opportunities (top-of-funnel volume)
- Δ deal value (mix or discount)
- Δ win rate (competitive or fit)
- Δ cycle days (process or buyer paralysis)

Identify the largest negative lever. Address per:

| Lever | Action |
|---|---|
| Opportunities ↓ | See "Coverage below 3x for next quarter" above |
| Deal value ↓ | Discount audit; segment mix review; consider pricing change |
| Win rate ↓ | Competitive review; battlecard update; ICP refresh |
| Cycle days ↑ | Process audit; stage definition tightening; remove unnecessary internal approvals |

**Success criteria:** The dominant negative lever recovers to within 5% of historical baseline within 60 days.

---

## Aging deal playbooks

### Single deal aging >2x baseline

The deal owner (rep) and manager run a deal review:

- What's the specific blocker? (Customer-side process, missing decision-maker, pricing gap, competitive entry)
- What's the specific unblocking action with named owner and date?
- If no specific unblocking action exists, the deal moves out of current-period commit

If the blocker is verifiable (e.g., customer's CFO is on leave until [date]), schedule re-review for after that date.

If the blocker is vague ("they're still evaluating"), the deal probably isn't real. Move it down stage or out.

### Multiple aging deals across the team

This is a process problem, not a per-deal problem. The team has either:
- Mis-categorized deals (calling Discovery deals Negotiation)
- A systematic gap in the sales process at a specific stage
- A rep with a coaching need

Run a team-wide deal review. Look for the pattern. Address structurally, not per-deal.

---

## Forecast accuracy playbooks

### MAPE >15% for 3+ periods

**The 30-day calibration cycle:**

**Week 1: diagnose**
- Per-rep MAPE — who's driving the inaccuracy?
- Per-segment MAPE — which segments are systematically off?
- Per-stage MAPE — are late-stage deals accurate but early-stage not?
- Bias direction — are you over- or under-forecasting?

**Week 2: corrective process changes**

Based on diagnosis:

| Pattern | Fix |
|---|---|
| One or two reps with high MAPE | 1:1 coaching; possibly remove from commit responsibility |
| One segment chronically inaccurate | Different forecast categories for that segment |
| Late stages inaccurate | Stage definitions are weak; tighten exit criteria |
| Chronic over-forecasting | Redefine Commit criteria; enforce stricter inclusion rules |
| Chronic under-forecasting | Culture change — incentive accuracy, not just upside |

**Week 3: implement and communicate**
- New forecast process communicated to reps and leadership
- Updated thresholds in the analyzer
- Re-baseline historical accuracy with new methodology

**Week 4: monitor**
- First forecast period under new process — watch MAPE
- If MAPE improves: continue. If not: escalate further.

**Success criteria:** MAPE returns to <10% within 2 forecast cycles.

---

## Unit economics playbooks

### CAC payback >2x stage-appropriate band

**The 60-day audit:**

**Phase 1: where is the spend going?**
- Sales headcount cost vs. quota attained
- Marketing program spend by channel and CAC-by-channel
- Tool/vendor spend
- Channel partner spend

**Phase 2: identify the under-performers**
- Sales reps with quota attainment <50%
- Marketing channels with CAC 2x the channel mix average
- Vendors with unclear ROI

**Phase 3: act**
- Reduce or eliminate under-performers
- Reallocate spend to channels with healthy CAC
- Pause hiring in expensive segments until payback improves

**Success criteria:** CAC payback within stage-appropriate band within 2 quarters.

### Magic Number <0.5

**This is a board-level conversation, not a tactical fix.**

The signal: the GTM motion isn't working. You're spending more on S&M than you're earning in ARR.

Possible causes:
- Product-market fit issue (most fundamental)
- Wrong segment focus (downmarket pressure, fading category)
- GTM motion mismatch (e.g., outbound for a PLG product)
- Pricing power eroded (competitor pressure, commoditization)

The fix is strategic, not tactical. The CEO and CRO must align on a different motion before continuing to invest.

### LTV:CAC <2:1

**The 60-day intervention:**

1. **Diagnose the lever** — is LTV shrinking (churn or ARPU drop) or CAC growing?
2. **If churn is rising:** treat as a customer-success crisis. See `account-success/references/intervention-playbooks.md`. Fix churn before scaling acquisition.
3. **If ARPU is shrinking:** audit segment mix. Are you growing in lower-margin segments? Pricing or packaging change may be needed.
4. **If CAC is growing:** see "CAC payback" above.

**Success criteria:** LTV:CAC above 3:1 within 2 quarters.

---

## Cross-cutting principles

### 1. Lag time matters

Most RevOps metrics lag reality by 60–90 days. The signal you see today reflects choices made a quarter ago. Don't whipsaw the team based on a single bad period.

### 2. Document the interventions

Every intervention gets a written one-pager:
- The metric that triggered it
- The diagnosis
- The action taken
- The success criteria
- The outcome

Build the institutional playbook. The next time the metric goes red, you have a head start.

### 3. Escalate clean

Late escalations destroy save probability. Escalate metrics that are persistently red, not metrics that just had one bad period.

### 4. Don't over-correct

Fixing CAC payback by cutting all marketing spend kills pipeline 60 days later. Fixing Magic Number by slashing S&M kills net new ARR. Each lever affects others. Move cautiously.

### 5. The CFO and CRO own this together

GTM metrics aren't a "sales" thing or a "finance" thing. They're both. If the CRO and CFO aren't in regular alignment on these, the metrics will tell different stories to different audiences.

---

## When to formally pivot

A pivot is the right call when:

- Magic Number has been below 0.5 for two consecutive quarters with no clear cause
- LTV:CAC has been below 2:1 with no path to recovery
- Three or more of the four core metrics are simultaneously red
- The market category is in structural decline and metrics reflect that
- Customer concentration is high and a key segment is leaving the category

Pivoting is rare but sometimes necessary. The metrics are the data; the strategy is the decision. RevOps surfaces the data. Leadership makes the strategy call.

A good RevOps function makes the pivot conversation possible by surfacing the data clearly and unsentimentally. That's the highest-leverage role this function plays.
