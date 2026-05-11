# Intervention Playbooks

What to actually do once the scores come back. Scoring without action is theater. This file maps every output of `customer_analyzer.py` to a specific intervention with named owners, timelines, and success criteria.

---

## Playbook table — at a glance

| Score / Tier | Action | Owner | Timing | Success criteria |
|---|---|---|---|---|
| **Health: Red** | Executive sponsor outreach + full account replay | CSM + Account Exec | Within 48 hours | Sponsor agrees to a 30-min call within 7 days |
| **Health: Yellow** | Tactical review meeting + diagnose dominant declining dimension | CSM | Within 7 days | Specific intervention plan documented in account record |
| **Health: Green** | Standard cadence + mine for expansion + reference candidate | CSM | Quarterly | Expansion opportunity surfaced OR case study agreed |
| **Health: Green DROPPING (>10pt)** | Investigate the drop immediately — treat as Yellow until cause is known | CSM | Within 3 days | Cause identified + corrective action defined |
| **Churn: Critical** | Executive escalation + save-or-lose decision | VP CS + CRO | Today | Save plan documented OR decision to let go made within 30 days |
| **Churn: High** | Urgent CSM intervention + identify single dominant risk | CSM | Within the week | Risk addressed OR escalated to Critical |
| **Churn: Medium** | Proactive outreach + adjust touch cadence | CSM | Within 2 weeks | Account moved to Low or escalation confirmed |
| **Churn: Low** | Standard monitoring | CSM | Continuous | No new risk signals |
| **Expansion: High priority** | Account plan + named owner + outreach | Account Exec or CSM | This quarter | Discovery meeting scheduled OR expansion deal opened |
| **Expansion: Medium priority** | Pipeline candidate | RevOps | Next quarter | Added to expansion forecast |
| **Expansion: Low priority** | Track | CSM | 6-month revisit | Re-scored at next portfolio review |

---

## Red Health — the 48-hour playbook

**What's happening:** Score below 50. Some combination of usage collapse, engagement gone cold, support backlog, and relationship erosion.

**The 48-hour sequence:**

**Hour 0–4** (immediate)
- CSM pulls the full account record
- Reviews last 30 days across every signal source (Gmail, Granola, CRM, support tickets)
- Identifies the dominant declining dimension (usage / engagement / support / relationship)
- Writes a one-page situation brief

**Hour 4–24**
- CSM + Account Exec meet to align on a save plan
- Save plan includes: what we got wrong, what we're proposing, what we're asking the customer for
- VP CS notified
- Outreach to executive sponsor drafted (cold-outreach skill + voice-keeper)

**Hour 24–48**
- Sponsor outreach sent
- Plan to bring an internal executive into the conversation (CSM's VP or CRO)
- Multi-thread aggressively if the deal is single-threaded
- Open a "save case" in the CRM with named owner, plan, and 30-day checkpoint

**Hour 48+**
- Sponsor call confirmed within 7 days
- Document everything in the account record
- Schedule weekly check-ins until classification moves back to Yellow or escalates to Critical

**Red flags during the 48 hours:**
- Sponsor doesn't respond to outreach → escalate to a CEO-to-CEO email
- Customer asks about contract terms or termination clauses → engage legal + commercial immediately
- Customer talks about "we're evaluating other options" → competitive defense mode

**Success criteria:** Sponsor agrees to a 30-min call within 7 days, OR the account is formally classified as "letting go" with leadership sign-off.

---

## Yellow Health — the 7-day playbook

**What's happening:** Score 50–74. Not actively bleeding, but not engaged either. Trend matters more than the absolute number here.

**The week:**

**Day 1**
- CSM reviews the dominant declining dimension
- Forms a hypothesis about cause (low feature adoption / overburdened champion / unclear ROI / shift in customer's priorities)
- Drafts 2–3 specific questions to test the hypothesis on the next call

**Day 2–5**
- Schedule a tactical 30-min review with the primary contact
- Bring at least one new piece of value to the call (data insight, feature update, customer-success benchmark)
- Frame the call as "let's make sure we're delivering what you actually need"

**Day 6–7**
- Document the conversation: what's working, what's not, what the customer needs from you in the next 30 days
- Update the account record with a specific intervention plan
- Set a 30-day re-scoring checkpoint

**Common Yellow causes and their playbooks:**

| Cause | Playbook |
|---|---|
| **Low feature adoption** | Schedule a focused workshop on the under-used feature. Tie it to a specific customer-business outcome. |
| **Champion is overburdened** | Identify a second user in their org. Offer to help them onboard. Reduce dependence on one person. |
| **Unclear ROI** | Build a value-realization scorecard tied to their original purchase reasons. Send monthly. |
| **Sponsor change** | Treat as a soft re-sale. Rerun discovery with the new sponsor. Don't assume they share the original sponsor's context. |
| **Product gap surfaced** | Document the gap. Set realistic expectations. Find workarounds. Engage product team on roadmap visibility. |

---

## Green DROPPING — the 3-day playbook

**What's happening:** Score still above 75 but dropped 10+ points from previous period. The trend is the signal. A declining Green is more urgent than a stable Yellow.

**Why this gets its own playbook:** Most CS teams miss this. The customer LOOKS healthy in the dashboard. The problem is the slope, not the current value.

**The 3 days:**

**Day 1**
- Diagnose what changed period-over-period
- Most common causes: champion change, organizational restructure, product priority shift, missed milestone in their world

**Day 2**
- Reach out to the primary contact with a specific observation ("noticed your team's engagement shifted — anything changed on your end I should know about?")
- Do NOT lead with "we're concerned." Lead with curiosity.

**Day 3**
- Document the conversation
- If the cause is benign (vacation, project pause), set a reminder to re-check in 30 days
- If the cause is real (re-org, product shift), upgrade to Yellow handling

---

## Critical Churn — the today playbook

**What's happening:** Score above 80 on churn signals. Imminent loss probability is high.

**Today's sequence:**

**Hour 0–2** (immediate)
- CSM notifies VP CS in writing
- Account record updated to "Critical" with date
- Save plan started — even rough

**Hour 2–6**
- VP CS + CRO sync (15-min call if needed)
- Decision: save the account, manage to renewal, or let go gracefully
- If saving: name the executive sponsor on your side, set the 30-day plan
- If letting go: communicate internally so no expansion conversations happen by accident

**Hour 6–24**
- Save plan: outreach to customer executive sponsor + offer of expanded support + identification of root cause
- Letting go: graceful exit plan, knowledge transfer, retention of the customer relationship for future re-engagement

**The save plan template:**

```
CUSTOMER:           <name>
SAVE LEAD:          <CSM name>
EXECUTIVE SPONSOR (ours): <VP CS or CRO>
EXECUTIVE SPONSOR (theirs): <name>
DOMINANT RISK:      <usage / engagement / support / relationship / commercial>
ROOT CAUSE:         <one sentence>
30-DAY GOAL:        <specific, measurable>
60-DAY GOAL:        <specific, measurable>
ESCALATION PATH:    <what happens if 30-day goal misses>
CHECKPOINTS:        Day 7, Day 14, Day 30
```

**Success criteria:**
- Day 7: Customer agrees to a save plan
- Day 30: Dominant risk signal trending down
- Day 60: Risk tier moves from Critical to High or lower

**If 60-day goal misses:** Formally classify as "letting go" with leadership sign-off. Document the lessons.

---

## High Churn — the weekly playbook

**What's happening:** Score 60–79. Real risk but not yet crisis.

**The week:**

- Day 1: CSM identifies single dominant risk signal
- Day 2–3: Direct outreach to primary contact, specific question that surfaces the underlying concern
- Day 4–5: If the concern is addressable, propose specific action
- Day 6–7: Document plan and 30-day check

**Common High Churn causes:**

| Signal driving the score | Playbook |
|---|---|
| **Usage decline 25%+** | Schedule an enablement session. Diagnose specific feature drop. Tie back to original purchase reasons. |
| **Multiple meeting cancellations** | Get on a 15-min call. Ask what's changed. Adjust cadence to whatever respects their bandwidth. |
| **Open critical escalations** | Engage internal stakeholders to resolve. Communicate plan + timeline directly to customer. |
| **Sponsor change** | Restart with the new sponsor. Don't assume continuity. Re-do the discovery. |
| **Pricing complaints surfaced** | Engage commercial team. Don't promise discounts unilaterally. Focus on value-realization first. |

---

## Expansion playbooks

**High priority expansion:** Customer is healthy (Green) AND has at least one strong expansion signal (seat utilization >85%, unadopted module, new buying center identified).

The 30-day expansion sequence:

- Week 1: Account plan documented. Named opportunity owner (CSM or Account Exec). Outreach plan agreed.
- Week 2: Customer-side champion identified for the expansion. Discovery call scheduled.
- Week 3: Discovery call held. Specific use case for expansion validated.
- Week 4: Proposal or trial structure agreed. Expansion deal opened in CRM.

**Critical rule:** Do NOT pitch expansion to a Yellow or Red account. The signal is wrong. Fix health first. Pitching expansion to an unhealthy customer is the single fastest way to convert "considering churn" into "actively churning."

---

## Cross-cutting principles

These apply to every intervention.

### 1. The CSM owns the relationship, the CRM owns the record

Every intervention is documented in the CRM, regardless of how informal. Email mentions, Slack threads, side conversations — all logged. Lessons learned compound only if they're written down.

### 2. Multi-thread aggressively when things go wrong

Single-threaded accounts have the highest churn risk. Any time a save plan is opened, the FIRST move is to identify and engage a second contact at the customer.

### 3. Be specific about what you're asking for

"Can we hop on a call to discuss?" is weak. "Can I get 30 minutes to walk through what I've seen in your usage data?" is strong. Specificity earns time.

### 4. Escalate early, escalate clean

If a Critical case is two weeks in and not improving, escalate to the next level. Late escalations destroy save probability. Clean escalations (clear context, clear ask) preserve it.

### 5. Document the wins as much as the losses

Saves are how the team learns what works. Document the cause, the intervention, the outcome. Build the institutional playbook from real cases.

---

## When to formally let go

Letting go is sometimes the right call. The signals:

- Two consecutive 30-day cycles with no improvement
- Customer explicitly says they're leaving
- The save would require commitments the company can't credibly deliver
- The deal economics (margin, support cost, expansion potential) don't justify the save investment

When you let go:
- Communicate internally so no one keeps pitching expansion or quotes the customer in marketing
- Run a clean off-boarding (better than the competitor's onboarding)
- Maintain the relationship at the personal level — these customers come back, refer others, or buy your next product
- Document everything for the institutional record

A great letting-go is better for the brand than a mediocre save.
