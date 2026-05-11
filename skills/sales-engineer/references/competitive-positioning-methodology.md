# Competitive Positioning Methodology

> This file mirrors `rfp-engineer/references/competitive-positioning-methodology.md` because both skills reference it. Updates should stay in sync across both copies.

How to position against competitors in formal sales situations — RFPs, battlecards, deal-specific competitive analysis.

The mistake most teams make: build a generic battlecard, ship it to the field, expect win rate to improve. It doesn't, because positioning that's not deal-specific doesn't move evaluators.

This methodology builds **deal-specific** positioning grounded in what each customer actually cares about.

---

## The four-step methodology

1. **Intelligence gathering** — what the competitor actually does, not what marketing claims
2. **Feature comparison** — against customer-specific priorities, not a generic audit
3. **Differentiator identification** — what wins against this specific competitor for this specific customer
4. **Vulnerability response** — what to do when the competitor is stronger

---

## Step 1 — Intelligence gathering

You can't position against a competitor you don't understand.

### Primary sources (highest signal)

- **Win/loss interviews.** Talk to customers who chose you over them, and customers who chose them over you. Both sides reveal positioning truth.
- **Customer feedback in evaluations.** What did they say about each option? What surprised them?
- **Demos against the competitor.** What did they show? What did they avoid?
- **Product documentation and release notes.** What's actually shipped vs. what marketing claims.
- **API documentation and public technical specs.** Where the real capabilities live.

### Secondary sources (useful but biased)

- Analyst reports — directionally useful but lagging
- G2/Capterra reviews — read both pros and cons
- Public case studies — what they're proud of
- Job postings — what they're investing in
- Patent filings — strategic intent
- Engineering blog posts — technical reality vs. sales pitch

### What to extract per competitor

- Core capabilities
- Pricing posture
- Implementation reality (time, cost, customer effort)
- Support model
- Strategic direction
- Customer profile (who buys, who churns)

Update quarterly. Competitive intel rots.

---

## Step 2 — Feature comparison

Generic feature matrices are noise. The customer doesn't care about features they don't need.

**Build the comparison around the customer's stated priorities** — from RFP requirements or discovery.

### Feature scoring scale

| Score | Definition |
|---|---|
| 3 | Full — production-ready, default behavior |
| 2 | Partial — exists with limitations |
| 1 | Limited — minimal implementation |
| 0 | None — not available |

### Categories and default weights

| Category | Default weight | What it covers |
|---|---|---|
| Core functionality | 25–35% | Primary use case coverage |
| Integration & API | 15–25% | Ecosystem connectivity |
| Security & compliance | 15–20% | Enterprise readiness |
| Scalability & performance | 10–20% | Growth capacity |
| Usability & UX | 10–15% | Time to value |
| Support & services | 5–10% | Partnership quality |

Adjust weights to the specific customer's stated priorities.

---

## Step 3 — Differentiator identification

A differentiator is a feature, capability, or characteristic where you score highest AND where the customer cares.

### Strong differentiators have four properties

1. **Unique** — only you offer it, or materially better
2. **Valuable** — the customer cares (not just impressive to other vendors)
3. **Defensible** — not easily copied
4. **Demonstrable** — can be shown live, not just claimed

### Differentiator categories

| Type | Description | Example |
|---|---|---|
| Feature | Unique product capability | Native real-time anomaly detection |
| Architecture | Fundamental design advantage | Multi-tenant with hardware data isolation |
| Ecosystem | Partner or integration advantage | 200+ integrations vs. 30 |
| Service | Support or engagement model | Dedicated SE assigned for contract |
| Economic | Pricing or TCO advantage | Usage-based, no seat minimums |

### Pressure test

Ask: "If our top competitor offered this tomorrow, would we still differentiate?"

- Yes → real differentiator (likely architectural or ecosystem-based)
- No → weak differentiator (likely closes in 12 months)

Lead with the ones that survive.

---

## Step 4 — Vulnerability response

Vulnerabilities are features where the competitor scores higher than you. Pretending they don't exist destroys trust.

### Three strategies

**A. Acknowledge and redirect.** Confirm the gap, pivot to your strength.

> "You're right — our reporting UI isn't as polished as theirs. We prioritized API-first architecture, which is why teams building custom dashboards consistently choose us. If polished reporting is your top priority, they're a better fit. If extensibility matters more, we are."

**B. Reframe the requirement.** Show why the customer's real need maps to your strengths.

> "The requirement is 'real-time dashboards.' We agree real-time matters — but our customers found that 'near-real-time with auditable history' was better for incident replay. Worth discussing whether real-time-with-no-history is truly the priority."

**C. Address the root cause.** Acknowledge the gap, show the roadmap.

> "We don't currently support [feature X]. We've committed to shipping in [date] — here's the roadmap. If timing works, we can include it in the contract."

---

## Building the battlecard

For each major competitor, one-page battlecard:

```
COMPETITOR: <name>
LAST UPDATED: <date>

WHO THEY BEAT US ON
- <vulnerability 1> — <response strategy>
- <vulnerability 2> — <response strategy>
- <vulnerability 3> — <response strategy>

WHO WE BEAT THEM ON
- <differentiator 1> — <evidence>
- <differentiator 2> — <evidence>
- <differentiator 3> — <evidence>

WIN THEMES
- <theme 1>
- <theme 2>
- <theme 3>

CUSTOMER TRAPS (their reps will try these)
- <pattern> — <how to handle>

LOST DEALS — what we learned
- <deal>: <reason>

WON DEALS — what worked
- <deal>: <key moment>
```

Keep battlecards under one page. Long battlecards aren't used.

---

## Win themes

2–3 short, memorable phrases capturing your differentiation. The language reps repeat across calls.

### Strong win themes are

- **Short** — 5–10 words
- **Specific** — names the differentiation
- **Memorable** — has rhythm or contrast
- **Customer-anchored** — speaks to their priority

### Examples

| Generic | Specific |
|---|---|
| "Better integrations" | "200+ integrations vs. their 30" |
| "Stronger security" | "SOC2 + HIPAA + ISO 27001, audited annually" |
| "Easier to use" | "Live in 2 days, not 8 weeks" |
| "More flexible" | "Build any workflow without a developer" |

---

## What to avoid

| Anti-pattern | Why it fails |
|---|---|
| Generic feature checklist with no customer context | Doesn't move evaluators |
| Deny vulnerabilities exist | Trust collapses when gaps surface |
| Trash-talk the competitor | Looks insecure |
| Battlecards over a year old | Fighting the wrong war |
| Lead with features the customer doesn't care about | Irrelevant |
| Claim "we win on everything" | No vendor does — undermines credibility |

---

## The loss review

Every competitive loss:

- 30 days post-decision: 20-minute call with your customer contact
- Three questions:
  1. What were the deciding factors?
  2. What did the winner do well that we didn't?
  3. What did we do well that almost moved the decision?
- Update battlecard with insights
- If a pattern emerges across 3 losses, escalate to product

Wins are nice. Losses are how you actually learn.
