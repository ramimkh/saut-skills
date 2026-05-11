# Churn Signal Detection

The signal catalog used by `customer_analyzer.py --job churn`, with diagnostic questions per signal.

Churn is rarely a sudden event. It's a slow drift across multiple signals. The job is to detect the drift early enough to act.

---

## The five signal categories

| Category | Weight | Indicators |
|---|---|---|
| **Usage decline** | 30% | Login drop, feature adoption decrease, DAU/MAU decline |
| **Engagement drop** | 25% | Meetings cancelled, response time increased, NPS dropped |
| **Support issues** | 20% | Open escalations, unresolved critical tickets, satisfaction decline |
| **Relationship signals** | 15% | Champion left, sponsor change, competitor mentioned |
| **Commercial factors** | 10% | Contract type, pricing complaints, budget cuts |

Each category produces a 0–100 score. Weighted average produces the churn risk score.

---

## Risk tier thresholds

| Score | Tier | Intervention |
|---|---|---|
| 80–100 | **Critical** | Executive escalation today |
| 60–79 | **High** | Urgent CSM intervention this week |
| 40–59 | **Medium** | Proactive outreach scheduled |
| 0–39 | **Low** | Standard monitoring |

---

## Category 1 — Usage decline (30% weight)

The strongest single predictor of churn.

### Signals

- **Login drop percentage** — How much have logins decreased period-over-period?
- **Feature adoption change** — Are users abandoning features they previously used?
- **DAU/MAU change** — Is daily-vs-monthly engagement weakening?

### Diagnostic questions when this category fires

- Which specific users stopped using the product?
- Did the drop coincide with an internal change at the customer (re-org, layoffs, leadership change)?
- Is the drop product-wide or specific to a feature?
- Is the customer's primary use case still relevant given their current strategy?

### What it could mean

| Pattern | Likely cause |
|---|---|
| Sudden 50%+ drop across all users | Major internal change — re-org, freeze, system replacement |
| Gradual decline over 60+ days | Slow value erosion — product not embedded in workflow |
| Drop concentrated in one team or feature | Specific use case failed; rest may be healthy |
| Drop tied to a champion's departure | Champion was driving adoption; need new champion |

---

## Category 2 — Engagement drop (25% weight)

How the customer engages with your team, not just your product.

### Signals

- **Meetings cancelled percentage** — Higher cancellation rate signals declining priority
- **Response time increase** — Longer to respond signals disengagement
- **NPS change** — A drop in NPS is a leading indicator

### Diagnostic questions

- Are cancellations from a specific person or the whole team?
- Has the customer's overall calendar gotten busier (i.e., is this about them, not you)?
- What's the most recent piece of value you delivered? Was it celebrated or absorbed quietly?

### What it could mean

| Pattern | Likely cause |
|---|---|
| Sponsor cancels recurring meeting | Sponsor losing interest or facing competing priorities |
| Whole team goes quiet | Internal change at the customer affecting priorities |
| Meetings still happen but the customer talks less | They're going through the motions; lost emotional investment |
| Sudden NPS drop after a specific event | Tie to the event — usually a product issue or service slip |

---

## Category 3 — Support issues (20% weight)

Volume of problems and inability to get them resolved.

### Signals

- **Open escalations** — Active escalations are real-time pain
- **Unresolved critical tickets** — Critical tickets older than SLA suggest your team is failing them
- **Satisfaction change percentage** — Trend in support CSAT

### Diagnostic questions

- Is the problem volume up because the customer is using the product more (signal of engagement)?
- Or because reliability has degraded?
- Are the escalations clustered around one feature or area?
- Has the customer started to copy executives on tickets? (Signal of frustration boiling over.)

### What it could mean

| Pattern | Likely cause |
|---|---|
| Many low-severity tickets | Heavy usage; usually fine |
| Few critical tickets, all unresolved | You're failing them on the highest-stakes issues — churn risk |
| Escalations to executives | The customer has lost faith in normal support channels |
| Support CSAT dropping while engagement is otherwise fine | Service delivery problem; address quickly |

---

## Category 4 — Relationship signals (15% weight)

Structural changes in the customer's organization that affect your standing.

### Signals

- **Champion left** — Your primary advocate is gone
- **Sponsor change** — Executive sponsor changed
- **Competitor mentioned** — Customer is actively considering alternatives

### Diagnostic questions

- Where did the champion go — same company, different role, or out the door entirely?
- What's the new champion or sponsor's view on you? (Often unknown — surface it.)
- How did the competitor name come up — defensive comparison or active evaluation?

### What it could mean

| Pattern | Likely cause |
|---|---|
| Champion left for another company | Highest single churn risk — restart with new champion |
| Sponsor changed within same company | Reset the relationship; assume nothing carries over |
| New leadership at the customer | Strategic review likely; your contract might be re-evaluated |
| Competitor named in passing | Often benign — customer is doing diligence |
| Customer asks about contract terms or termination | Active evaluation; engage commercial immediately |

---

## Category 5 — Commercial factors (10% weight)

Money and contract signals.

### Signals

- **Pricing complaints** — Customer raising concerns about cost
- **Budget cuts** — Customer's company is cutting budgets
- **Contract type** — Month-to-month customers churn at much higher rates than annual or multi-year

### Diagnostic questions

- Is the pricing complaint legitimate (value not delivered) or negotiating (renewal positioning)?
- Are budget cuts affecting their team specifically, or company-wide?
- Did they sign multi-year originally and are now renegotiating, or has it always been short-term?

### What it could mean

| Pattern | Likely cause |
|---|---|
| Pricing complaint + low health score | Real value concern — fix product fit before commercial discussion |
| Pricing complaint + high health score | Negotiation move at renewal — engage commercial early |
| Budget cuts company-wide | External pressure; consider creative commercial structures |
| Month-to-month after multi-year | Trust eroded during last contract; rebuild before renewal |

---

## How signals combine

The script computes a weighted score, but the **combination of signals** often matters more than the total.

### Combinations that indicate Critical risk (regardless of total score)

- Champion left + sponsor change in same 90 days
- Usage drop 30%+ + meetings being cancelled + open critical escalations
- Pricing complaints + low engagement + competitor mentioned
- Contract end <90 days + Yellow or Red health classification

When any of these combinations appear, escalate even if the numerical score is moderate.

---

## False positives to watch for

| Signal that fires | When it might be a false positive |
|---|---|
| Login drop | Holiday period; customer's team on vacation |
| Meeting cancellations | Customer's quarter-end crunch; their priorities, not yours |
| Open ticket spike | Customer just expanded usage — they're hitting new edge cases |
| Competitor mention | Routine diligence by procurement; not active evaluation |
| Pricing complaint | Renewal negotiation tactic — common, not catastrophic |

The diagnostic step matters. Don't act on the score without verifying the underlying signal.

---

## False negatives to watch for

| Signal that doesn't fire | But churn risk may still be real |
|---|---|
| Heavy usage from one super-user | Single point of failure; if they leave, churn risk spikes |
| Stable engagement but declining champion influence | Champion losing internal political battles |
| All positive sentiment but contract ending soon | Renewal-time price increase or feature gap may flip them |
| Strong health score for 18 months | Past performance doesn't predict future change at the customer |

Signals catch the obvious churn risks. The CSM's judgment catches the hidden ones.

---

## When to upgrade Medium to High (or downgrade)

Medium-tier risks (40–59) are the most judgment-dependent. Same numerical score, very different reality:

**Upgrade to High when:**
- Renewal is within 90 days
- The single dominant signal is "relationship signals" (champion changes have high downside)
- The customer is strategically important regardless of size
- The dominant signal is fast-moving (usage dropping week-over-week, not stable)

**Downgrade to Low monitoring when:**
- Underlying cause is external (customer's industry is in distress; signals are noise)
- Customer has explicitly told you they're going through a transition
- The signal is stable (Medium for 6 months) and not deteriorating

---

## Continuous learning

After every churn event, do a post-mortem:
- What did the score say 90 days before churn?
- What did it say 30 days before?
- Which signals fired correctly? Which were silent?
- What signal, if added to the framework, would have caught this earlier?

After every save, do the same in reverse:
- What signals flagged the risk?
- What intervention worked?
- Could we have flagged earlier?

Update the framework based on real outcomes. The framework gets sharper over time only if you're feeding the learning back in.
