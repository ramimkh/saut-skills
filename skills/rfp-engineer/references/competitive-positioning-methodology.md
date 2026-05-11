# Competitive Positioning Methodology

How to position against competitors in formal sales situations — RFPs, battlecards, deal-specific competitive analysis. This file is also referenced by `sales-engineer` for non-RFP competitive work.

The mistake most teams make: build a generic battlecard, ship it to the field, expect win rate to improve. It doesn't, because positioning that's not deal-specific doesn't move evaluators.

This methodology builds **deal-specific** positioning that's grounded in what each customer actually cares about.

---

## The four-step methodology

1. **Intelligence gathering** — what the competitor actually does, not what marketing claims
2. **Feature comparison** — against customer-specific priorities, not a generic feature audit
3. **Differentiator identification** — what wins against this specific competitor for this specific customer
4. **Vulnerability response** — what to do when the competitor is stronger

---

## Step 1 — Intelligence gathering

You can't position against a competitor you don't understand.

### Primary sources (highest signal)

- **Win/loss interviews.** Talk to customers who chose you over them, and customers who chose them over you. Both sides reveal positioning truth.
- **Customer feedback in evaluations.** What did they say about each option? What surprised them?
- **Demos against the competitor.** What did they show in their demo? What did they avoid showing?
- **Product documentation and release notes.** What's actually shipped vs. what marketing claims.
- **API documentation and public technical specs.** Where the real capabilities live.

### Secondary sources (useful but biased)

- Analyst reports (Gartner, Forrester, IDC) — directionally useful but lagging
- G2/Capterra reviews — read both pros and cons
- Public case studies — what they're proud of
- Job postings — what they're investing in, future direction
- Patent filings — strategic intent
- Engineering blog posts — technical reality vs. sales pitch

### What to extract

For each competitor, document:
- Core capabilities (what's actually there)
- Pricing posture (how they sell, what tier, what's hidden)
- Implementation reality (how long, how expensive, how much customer effort)
- Support model (what's included, what's extra)
- Strategic direction (where they're investing)
- Customer profile (who buys them, who churns from them)

Update this quarterly. Competitive intel rots.

---

## Step 2 — Feature comparison

Generic feature matrices ("We support X, they don't") are noise. The customer doesn't care about features they don't need.

**Build the comparison around the customer's stated priorities** — drawn from the RFP requirements or the discovery conversation.

### Feature scoring scale

| Score | Definition |
|---|---|
| 3 | Full — production-ready, default behavior |
| 2 | Partial — exists with limitations or configuration |
| 1 | Limited — minimal implementation, significant gaps |
| 0 | None — feature not available |

### Comparison categories with default weights

Adjust weights based on the specific customer's stated priorities.

| Category | Default weight | What it includes |
|---|---|---|
| Core functionality | 25–35% | Primary use case coverage |
| Integration & API | 15–25% | Ecosystem connectivity, API quality |
| Security & compliance | 15–20% | Enterprise readiness |
| Scalability & performance | 10–20% | Capacity for growth |
| Usability & UX | 10–15% | Time to value |
| Support & services | 5–10% | Partnership quality |

### Weighting adjustments by customer type

- **Security-sensitive industries** (healthcare, finance, gov): security and compliance up to 25%+
- **High-growth companies**: scalability and performance up
- **Enterprise**: integration and support up
- **SMB**: usability and time-to-value up

---

## Step 3 — Differentiator identification

A differentiator is a feature, capability, or characteristic where you score highest among all compared products **AND** where the customer cares.

### Strong differentiators have four properties

1. **Unique** — only you offer it, or you offer it materially better
2. **Valuable** — the customer cares about it (not just impressive to other vendors)
3. **Defensible** — not easily copied by competitors
4. **Demonstrable** — can be shown in a demo or POC, not just claimed

### Differentiator categories

| Type | Description | Example |
|---|---|---|
| **Feature** | Unique product capability | Native ML-powered anomaly detection |
| **Architecture** | Fundamental design advantage | Multi-tenant with hardware-level data isolation |
| **Ecosystem** | Partner or integration advantage | 200+ native integrations vs. 30 for competitor |
| **Service** | Support or engagement model | Dedicated SE assigned for entire contract |
| **Economic** | Pricing or TCO advantage | Usage-based pricing with no seat minimums |

### How to pressure-test a differentiator

Ask: "If our top competitor offered the same thing tomorrow, would we still differentiate?"

If yes → real differentiator (likely architectural or ecosystem-based, hard to copy)
If no → weak differentiator (likely a feature gap that closes within 12 months)

Lead with the differentiators that survive that pressure test. They hold up over the lifetime of the deal and the renewal.

---

## Step 4 — Vulnerability response

Vulnerabilities are features where the competitor scores higher than you. Pretending they don't exist destroys trust. Address them proactively.

### Three response strategies

#### A. Acknowledge and redirect

Confirm the gap, then pivot to your strength areas.

> "You're right — our reporting interface isn't as polished as theirs. We've prioritized API-first architecture instead, which is why customers building custom dashboards consistently choose us. If polished reporting is your top priority, they're a better fit. If extensibility matters more, we are."

This wins more often than denial because it builds trust on the dimension that actually matters to the customer.

#### B. Reframe the requirement

Show why the customer's real need is better met differently.

> "The requirement is 'real-time dashboards.' We agree real-time matters — but our customers found that 'near-real-time with auditable history' converts better for their use case because they can replay what happened during incidents. Worth discussing whether real-time-with-no-history is truly the priority."

This works when the customer's literal requirement is actually a proxy for an underlying need that maps better to your strengths.

#### C. Address the root cause

Acknowledge the gap and show that your roadmap addresses it.

> "We don't currently support [feature X]. We've committed to shipping it in [date] — here's the public roadmap link. If timing works, we can include it in the contract terms."

This works when you have a credible roadmap and the customer can wait. Don't fake it — empty roadmap promises destroy trust faster than the original gap.

---

## Building the battlecard

For each major competitor, build a one-page battlecard that contains:

```
COMPETITOR: <name>
LAST UPDATED: <date>

WHO THEY BEAT US ON
- <vulnerability 1> — <our response strategy>
- <vulnerability 2> — <our response strategy>
- <vulnerability 3> — <our response strategy>

WHO WE BEAT THEM ON
- <differentiator 1> — <evidence/proof point>
- <differentiator 2> — <evidence/proof point>
- <differentiator 3> — <evidence/proof point>

WIN THEMES (use across the cycle)
- <theme 1>
- <theme 2>
- <theme 3>

CUSTOMER TRAPS (their sales reps will try these)
- <pattern 1> — <how to handle>
- <pattern 2> — <how to handle>

LOST DEALS (what we should learn from)
- <deal name>: <reason>
- <deal name>: <reason>

WON DEALS (what worked)
- <deal name>: <key moment>
- <deal name>: <key moment>
```

Keep battlecards under one page. Long battlecards aren't used in deals — they're studied once and forgotten.

---

## Win themes — the language that travels

Win themes are 2–3 short, memorable phrases that capture your differentiation. They're the language reps repeat across calls, the line that the customer parrots back internally when they're advocating for you.

### What makes a strong win theme

- **Short** — 5–10 words
- **Specific** — names the differentiation directly
- **Memorable** — has rhythm or contrast
- **Customer-anchored** — speaks to their stated priority

### Examples

| Generic (weak) | Specific (strong) |
|---|---|
| "Better integrations" | "200+ integrations vs. their 30" |
| "Stronger security" | "SOC2 + HIPAA + ISO 27001, audited annually" |
| "Easier to use" | "Live in 2 days, not 8 weeks" |
| "More flexible" | "Build any workflow without a developer" |

The right column survives. The customer remembers it. The left column is forgotten by the next meeting.

---

## What to avoid

| Anti-pattern | Why it fails |
|---|---|
| Generic feature checklist with no customer context | Doesn't move evaluators; reads as marketing |
| Deny vulnerabilities exist | Trust collapses when the gap surfaces in evaluation |
| Trash-talk the competitor | Makes you look insecure; customer sympathizes with the absent party |
| Battlecards over a year old | Competitor's capabilities have changed; you're fighting the wrong war |
| Lead with features the customer doesn't care about | "But we have THIS!" — they don't need that |
| Claim "we win on everything" | No vendor wins on everything. Customer doesn't believe you. |

---

## The competitive call after a loss

Loss reviews are the highest-leverage way to improve win rate. After every competitive loss:

- 30 days post-decision: schedule a 20-minute call with your point of contact at the customer
- Ask three questions:
  1. What were the deciding factors in the final selection?
  2. What did the winning vendor do well that we didn't?
  3. What did we do well that almost moved the decision?
- Update the relevant battlecard with the insights
- If a pattern emerges across three losses, escalate to product

Wins are nice to celebrate. Losses are how you actually learn.
