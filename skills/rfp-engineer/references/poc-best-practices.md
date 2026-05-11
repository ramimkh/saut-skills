# POC Best Practices

How to plan, run, and convert a Proof-of-Concept engagement. POCs win or lose deals — and the difference is almost always set in the first conversation, not during the technical work.

This guide applies whether the POC is RFP-driven (`rfp-engineer` Phase 4) or standalone (`sales-engineer` Mode 4).

---

## The single most important principle

**POCs are won in the scope conversation.**

A POC with clear, measurable, mutually-agreed success criteria converts at 40–60%. A POC with vague "let's see how it goes" criteria converts at 10–20% — and even the conversions take twice as long.

The work isn't in the POC itself. The work is upstream — in the conversation where you and the customer agree on what "success" means.

---

## Pre-POC checklist

Before agreeing to a POC, confirm all five:

| # | Question | If "no" → |
|---|---|---|
| 1 | Are there written, measurable success criteria? | Define them before starting |
| 2 | Is the timeline bounded (start date + end date)? | Set a maximum duration |
| 3 | Has the customer committed resources (named contact, weekly meetings, data access)? | Push for commitment or decline |
| 4 | Is there a named executive sponsor on the customer side? | Identify one before kickoff |
| 5 | Is there a path to commercial close if POC succeeds? | Without this, POC = free consulting |

If any of these is "no," resolve before starting. POCs without these in place have the lowest conversion rate of any engagement type.

---

## Defining success criteria

Success criteria must be:

- **Specific** — measurable against a number, not a feeling
- **Time-bound** — achievable within the POC window
- **Acceptable to the customer** — they agree these are the right tests
- **Acceptable to you** — you believe you can deliver these

### Example success criteria — good vs. bad

**Bad:**
- "See how the product works"
- "Validate the use case"
- "Make sure it scales"
- "Confirm it integrates with our stack"

**Good:**
- "Process 10,000 transactions per minute with <100ms p99 latency"
- "Successfully sync 500 sample records from Salesforce to the product in under 5 minutes"
- "Three pilot users complete the end-to-end workflow in <8 minutes without trainer support"
- "Audit log captures 100% of test events with cryptographic verification"

The good versions are testable. The bad versions can be argued either way after the fact.

---

## Default POC timeline (5 weeks)

```
Week 1 — Setup
  - Environment provisioning
  - Data migration / connection setup
  - User account creation and training
  - Kickoff meeting + success criteria sign-off

Week 2-3 — Core testing
  - Primary use case testing
  - Integration validation
  - Performance benchmarks
  - Weekly progress check-ins

Week 4 — Advanced testing
  - Edge cases
  - Security review
  - Performance at scale
  - User experience evaluation

Week 5 — Evaluation
  - Scorecard completion against success criteria
  - Stakeholder review meeting
  - Go/no-go decision
  - If go: commercial close planning
```

**Tune to context:**
- Enterprise with full IT involvement: 6–8 weeks
- Mid-market: 4–5 weeks
- SMB: 2–3 weeks
- Self-serve POC (no high-touch): 1–2 weeks

---

## The POC scorecard

Build a weighted scorecard before POC start. Both sides sign off.

| Dimension | Weight | What's measured | Pass threshold |
|---|---|---|---|
| Functionality | 30% | Coverage of must-have use cases | 80% of cases pass |
| Performance | 25% | Speed and scale against benchmarks | All benchmarks met |
| Integration | 20% | Data sync and API behavior | All integrations work |
| Usability | 15% | Time-to-value for end users | <15 minutes to first value |
| Support | 10% | Vendor responsiveness during POC | <4hr response on weekdays |

Each dimension is scored 0–100. Total POC score must be ≥60% for go-recommendation. ≥80% for strong-go.

### Critical: the customer scores too

Don't score the POC alone. Have the customer's evaluation team score each dimension as well. Comparing your score and theirs surfaces misalignments before the go/no-go meeting.

---

## Common POC failure modes

### 1. Scope creep

The customer adds requirements mid-POC. The team accommodates. The POC drags on. Conversion drops.

**Prevention:** Written scope at kickoff. Any addition requires a formal change order. New requirements either get cut, deferred to post-contract, or trigger a timeline extension.

### 2. The single-point-of-contact problem

The POC depends on one customer contact who goes on vacation, gets sick, or gets pulled to another project. POC stalls.

**Prevention:** Identify a backup contact at kickoff. Ensure all weekly meetings have both.

### 3. The "we're still evaluating" stall

POC completes successfully. Customer goes silent. "We need more time to evaluate."

**Prevention:** Schedule the go/no-go meeting at POC kickoff — not at POC completion. A pre-scheduled decision meeting forces a decision.

### 4. Technical success, commercial fail

POC succeeds technically. Then procurement reveals budget is half of expected, or legal raises issues, or the executive sponsor leaves.

**Prevention:** Pre-qualify the commercial path before the POC. Identify the budget owner, legal stakeholders, and executive sponsor at kickoff. Surface concerns early.

### 5. The free-consulting POC

POC drags for months. Customer extracts value without ever signing. You've effectively given away a product implementation.

**Prevention:** Hard end date. Either decision made or POC closes. "We need more time" past the end date means restarting with a new scope — and a new commercial commitment.

---

## When to recommend "no-go" yourself

Sometimes the right call is to recommend the customer NOT buy. This sounds counter-intuitive. It builds long-term trust and protects against early churn.

**Recommend no-go when:**
- POC scorecard is below 60% and the gaps are structural (not fixable in v1)
- Customer's real use case turns out to be different from what was scoped — and your product isn't the right fit
- Customer's organization isn't ready (no executive sponsor, no resources committed)
- Timing is wrong (customer is mid-merger, mid-replatform, etc.)

The customer remembers vendors who told them not to buy. They come back for the next product, refer others, or buy when the timing is right.

---

## Convert the POC into a contract — the close sequence

When POC succeeds (≥60% scorecard, executive sponsor on board), move fast on commercial.

**Day 0 (POC ends):**
- Send the full POC results writeup to the customer
- Schedule the commercial conversation for within 5 business days
- Provide a pricing proposal with the writeup

**Day 1–5 (commercial conversation):**
- Walk through results with executive sponsor present
- Present pricing
- Address open commercial questions
- Aim to leave with a verbal commitment

**Day 5–15 (paper):**
- Send the contract within 48 hours of verbal commitment
- Engage legal/procurement directly
- Push for signature within 10 business days of contract send

Speed is your friend post-POC. Every day after POC success without commercial movement increases the risk of competitor re-entry, budget reallocation, or sponsor priority shift.

---

## Post-POC handoff

If the POC succeeds and closes:

- Hand off POC data and configuration to implementation
- The implementation team should not start from scratch — they should build on the POC environment
- The CSM should attend the final POC review meeting so they're not introduced after the fact

If the POC succeeds but the customer doesn't buy:

- Document why specifically (loss review)
- Maintain the relationship — the customer may buy in 6 months
- Update your competitive intelligence from anything you learned

If the POC fails:

- Be honest in the writeup about what didn't work
- Identify whether the gap is structural (product issue) or fit (wrong customer)
- Loop product team in if the gap is structural and the customer profile is strategic

---

## POC governance — who decides

For deals above a certain threshold, the POC decision shouldn't be unilateral.

| Deal size | POC approver |
|---|---|
| <$50K | SE + Sales rep |
| $50K–$250K | SE + Sales rep + Manager |
| $250K–$1M | SE leader + Sales VP |
| >$1M | CRO + Product input |

The governance forces conversation about resource investment. POCs are expensive — every Tier 2+ POC should be a deliberate decision.

---

## What separates great POC execution from mediocre

| Mediocre | Great |
|---|---|
| Scope set verbally in the kickoff | Scope written in a one-pager, both sides sign off |
| Success criteria are vague | Success criteria are measurable numbers |
| Weekly check-ins are status updates | Weekly check-ins surface blockers and decisions |
| Customer scores the POC at the end | Customer scores throughout, alignment checked weekly |
| Decision meeting scheduled after POC | Decision meeting scheduled at kickoff |
| Vendor evaluates internally | Joint evaluation with the customer |
| POC ends in a "we'll decide" | POC ends in a yes/no or a documented path to yes/no |

Great POC execution converts at 40–60%. Mediocre converts at 10–20%. The difference is process, not product.
