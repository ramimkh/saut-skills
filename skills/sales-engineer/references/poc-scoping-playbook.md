# POC Scoping Playbook

How to scope a standalone POC (one not tied to a formal RFP). The discipline that separates POCs that convert from POCs that drag for months.

For RFP-driven POCs see `rfp-engineer/references/poc-best-practices.md`. This file focuses on the non-RFP case — where you have more flexibility but also more risk of scope creep.

---

## The single most important conversation

The conversation where you and the customer agree on POC scope.

A clear scope conversation takes 30–60 minutes. A POC scoped properly converts at 40–60%. A POC scoped poorly converts at 10–20% and consumes 2–3x the resources.

This file is the structure for that conversation.

---

## The five-question scoping framework

Walk through these five questions, in order, with the customer:

### Question 1 — What business outcome does this POC validate?

Not "do we like the product." Not "does the product work." The specific business outcome.

**Bad framing:**
- "We want to evaluate whether this product fits our needs."

**Good framing:**
- "We want to validate whether using this product reduces our weekly reporting time from 4 hours to under 1 hour for our 12-person RevOps team."
- "We want to validate whether the product can process our 50,000-record sync from Salesforce in under 10 minutes."
- "We want to validate whether our junior reps can complete the end-to-end pipeline review without manager support."

Outcomes are testable. Vague framings are not.

If the customer can't articulate a specific outcome, the POC isn't ready. Help them define one before agreeing to start.

### Question 2 — What's in scope, what's out of scope?

Explicit boundaries.

| In scope | Out of scope |
|---|---|
| Specific use cases the POC will test | Use cases that are interesting but not core |
| Specific data sources to integrate | Other systems that "might be nice to test" |
| Specific user roles to validate | Roles that aren't part of the immediate decision |
| Specific edge cases that matter | Edge cases that are rare or hypothetical |

The out-of-scope list is more valuable than the in-scope list. It prevents future scope creep arguments.

### Question 3 — What's the success bar?

Numbers, not adjectives.

| Bad success criteria | Good success criteria |
|---|---|
| "Easy to use" | "Three junior reps complete the workflow in <10 min without help" |
| "Fast" | "API response time <200ms p95 under 1,000 req/sec load" |
| "Reliable" | "Zero data loss in 14 days of continuous operation" |
| "Integrates well" | "Sync 10,000 records from Salesforce to product in <5 min; no manual reconciliation" |

The customer signs off on the success bar before POC starts. Without sign-off, the bar drifts during the POC.

### Question 4 — What does the timeline look like?

A bounded timeline. Start date + end date.

**Default scoping ranges:**

| Customer type | Typical POC duration |
|---|---|
| Self-serve / SMB | 1–2 weeks |
| Mid-market | 3–4 weeks |
| Enterprise (functional team) | 4–6 weeks |
| Enterprise (multi-team or with security review) | 6–10 weeks |

The customer often wants longer. Push back. Long POCs don't increase rigor — they increase scope creep, dilute focus, and decrease conversion rate.

If the customer truly needs 8+ weeks, structure it as two POCs: Phase 1 validates X, Phase 2 validates Y. Each phase is independently scoped and converts independently.

### Question 5 — What happens if the POC succeeds?

This is the question most teams skip. They scope the POC technically and assume the commercial path is obvious. It isn't.

Confirm before starting:
- Who decides whether to buy?
- What's the budget range?
- Who's the executive sponsor on the customer side?
- What's the procurement timeline post-decision?
- Are there other concurrent evaluations or competing priorities?

If the customer can't or won't answer these, the POC is either premature (they're not really ready) or unfunded (they're using your time as free consulting). Either way, you have a serious problem.

---

## Resources commitment from both sides

POCs that succeed have explicit resource commitments from both sides. Document them.

### Customer side

- A named contact (and a backup) who attends weekly meetings
- Specific data access or sample data for testing
- Defined user testing time from 3+ pilot users
- An executive sponsor who attends kickoff and decision meetings
- IT/security review time if relevant

### Vendor side

- A named SE who owns the POC end to end
- Engineering / product support for unblocking
- Customer success involvement starting from Week 2 (continuity into deployment)
- Weekly status reports
- Pre-scheduled decision meeting

If either side can't commit these resources, the POC isn't ready.

---

## The kickoff meeting

Once scoping is complete, run a formal kickoff with both teams.

**Kickoff agenda (60 min):**

| Time | Topic |
|---|---|
| 0–5 min | Introductions + everyone's role in the POC |
| 5–15 min | Recap of scoping — business outcome, in-scope, out-of-scope |
| 15–25 min | Success criteria walkthrough — both sides confirm |
| 25–35 min | Timeline and milestones |
| 35–45 min | Resource commitments — both sides |
| 45–55 min | Communication cadence + escalation path |
| 55–60 min | Next steps + book the decision meeting (yes, now) |

Send the scoping document and meeting notes within 24 hours. Both sides sign off in writing.

---

## Weekly cadence during POC

Every week:

- 30-minute status meeting with the named contact
- Written status update: what's working, what's blocked, what needs decisions
- Scorecard updated against success criteria

If a milestone slips, name it immediately. Don't hide. Customer sees the same data you do; pretending it's fine kills trust.

---

## Handling scope creep mid-POC

The customer will try to add things mid-POC. Sometimes legitimately, sometimes not.

**The framework:**

1. Acknowledge the addition. Don't dismiss.
2. Categorize it: in scope (already covered), out of scope (won't be tested in this POC), or scope-expansion (worth a discussion).
3. For scope-expansion, propose three options:
   - Add it to scope and extend timeline by X weeks
   - Defer it to a post-contract Phase 2
   - Drop something already in scope to make room

Force the customer to choose. Most additions go away when the choice is real.

---

## The decision meeting (book at kickoff)

The decision meeting is the most overlooked part of POC execution. Most teams schedule it after POC completes, then spend 4 weeks chasing the customer to set a time.

**Better:** schedule the decision meeting at kickoff. Make it a fixed deadline.

**Agenda (60 min):**

| Time | Topic |
|---|---|
| 0–10 min | Vendor-side recap of POC outcomes (scorecard against criteria) |
| 10–25 min | Customer-side validation — they walk through their own scorecard |
| 25–40 min | Discussion of any gaps or unmet criteria |
| 40–55 min | Commercial conversation — pricing, timeline, contract terms |
| 55–60 min | Decision: go, no-go, or specific next step with date |

If the customer wants more time at the decision meeting, ask: "What specifically would change the decision?" If they have a clear answer, schedule that follow-up. If they don't, the answer is no.

---

## What to do when POC scorecard is borderline

POC scorecard at 55–65% sits in the gray zone. Three options:

| Option | When to use |
|---|---|
| **Recommend go** | Gaps are configuration/training issues that resolve in implementation |
| **Recommend no-go** | Gaps are structural — product can't deliver, customer's use case is mis-aligned |
| **Recommend Phase 2 POC** | Gaps are specific and resolvable but not in current timeline |

For borderline cases, lean toward honest no-go or Phase 2 over forcing a go. Borderline POCs that close usually churn within 6 months. The data is the data.

---

## Common scoping mistakes

| Mistake | Consequence |
|---|---|
| Verbal scope, no document | Disagreements emerge mid-POC; trust erodes |
| Vague success criteria | POC ends with no clear winner; customer drifts |
| No exit date | POC drags for months |
| No commercial pre-qualification | POC succeeds technically but no path to close |
| Customer-only success criteria | Vendor commits to things they can't deliver |
| Open-ended scope | Every new conversation adds requirements |
| No decision meeting scheduled | Customer takes forever to decide; momentum dies |
| Single-threaded contact | Contact goes on vacation; POC stalls |

---

## The honest no-bid POC conversation

Sometimes the right call is to recommend NOT running the POC at all.

Tell the customer no when:
- They can't or won't define a specific outcome
- They can't commit a named contact and weekly meetings
- They have no executive sponsor
- The budget isn't approved
- The timeline is unrealistic
- Their use case is a fundamental mis-fit with your product

The customer remembers vendors who told them not to evaluate. They come back for the next product or refer others. Saying yes to every POC is how SE teams burn out without closing more deals.

---

## Post-POC

If POC succeeds:
- Send the full POC writeup within 48 hours
- Schedule the commercial conversation within 5 business days
- Hand off POC environment and config to implementation

If POC fails:
- Be honest in the writeup
- Identify structural gaps (product issue) vs. fit gaps (wrong customer)
- Maintain the relationship — many lost POCs come back later

If POC borderline:
- Make a clear recommendation
- Document the conditions under which a Phase 2 would resolve the gaps
- Don't pretend ambiguity is success

---

## The single best practice

If you do nothing else from this file, do this: **schedule the decision meeting at POC kickoff.**

Booking the decision meeting at the start, before any work has happened, forces both sides to commit to actually deciding. POCs without a pre-scheduled decision meeting drift indefinitely. POCs with one convert almost twice as often.
