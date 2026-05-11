# Expansion Opportunity Mapping

How to find, size, and prioritize expansion revenue inside your existing customer base. The math behind `customer_analyzer.py --job expansion` plus the playbook for converting opportunities into closed expansion.

---

## The three expansion types

| Type | Description | Typical multiplier on current ARR |
|---|---|---|
| **Upsell** | Upgrade to a higher tier or higher usage band of the existing product | 0.3x – 1.0x current ARR |
| **Cross-sell** | Add a new product module or SKU | 0.1x – 0.5x current ARR |
| **Expansion** | More seats, more departments, more usage in the same product | 0.3x – 2.0x current ARR |

Each type has different sales motion. Different conversation. Different timing.

---

## Identifying expansion candidates

### Upsell signals

- Customer is at 85%+ utilization of their licensed seats
- Customer is hitting plan-tier limits (API calls, storage, users)
- Customer's NPS is high and feature requests are sophisticated (signals "I want more")
- Customer has been on the current tier for 12+ months and the product has changed since

### Cross-sell signals

- Customer hasn't adopted modules that complement their core use case
- Customer's adjacent department uses competing tools that overlap with your offerings
- Customer mentions pain in an area where your other modules could help
- Customer asks about features that exist in a different module than what they currently buy

### Seat/department expansion signals

- Customer's company is hiring rapidly (new team members in roles that would use the product)
- Customer's company expanded to new geography (new region = new users)
- Customer mentions adjacent teams who'd benefit
- Department mentioned in current product usage that hasn't been onboarded

---

## Sizing expansion opportunities

The customer_analyzer script uses simple multipliers:

| Opportunity type | Estimated ARR formula |
|---|---|
| Seat expansion | `additional_seats × current_seat_ARPU` |
| Tier upsell | `current_ARR × price_uplift_pct (between tiers)` |
| Cross-sell of a module | `current_ARR × 0.15` (rough heuristic) |
| Department expansion | `current_ARR × 0.4` (new buying center) |

These are directionally correct, not precise. Use them for prioritization, not for forecasting actual ARR.

For precision:
- Pull actual pricing from your pricing page or CRM
- Account for discounts the customer has on current contract
- Account for usage patterns (heavy users may want more; light users may want less)

---

## Priority scoring

Not every expansion opportunity is worth chasing. Prioritize by:

| Factor | Weight | What it means |
|---|---|---|
| Estimated ARR | 40% | Bigger opportunities have higher priority |
| Likelihood (health × engagement) | 30% | Healthier customers are more likely to expand |
| Effort (sales cycle complexity) | 20% | Simpler conversions have higher priority per hour invested |
| Strategic value | 10% | Some expansions matter beyond their ARR (e.g., logo, case study, reference) |

A High-priority opportunity has at least:
- $30k+ estimated ARR
- Customer is Green or Yellow health
- Effort to convert: <90 days from start to signed
- Or: strategic value override (logo, reference, etc.)

---

## The hard rule

**Never pitch expansion to an unhealthy customer.**

A customer scoring Yellow or Red on health is at risk of churning. Pitching expansion to them:
- Signals you're not paying attention to their problems
- Converts "considering churn" into "actively churning"
- Damages the relationship long-term

The script flags this conflict in the proactive triggers: "An expansion opportunity is High priority for a customer in Yellow or Red health → flag the conflict. Don't pitch expansion. Fix health first."

---

## The expansion conversation — by type

### Upsell conversation

Driven by usage data. Start with the metric, not the offer.

> "Looking at your usage over the last 60 days, you're at 96% of licensed seats — and three of your new hires are on a waitlist. The Pro tier handles teams of 200 with native [feature]. Want to look at what an upgrade would look like for your team?"

Tone: matter-of-fact. The customer is hitting limits; you're surfacing it.

### Cross-sell conversation

Driven by an adjacent pain. Start with a question, not a pitch.

> "I was looking at your product usage and noticed your sales team uses [our core product] heavily, but your marketing team isn't on it. What's marketing using for the same kind of work?"

Listen to the answer. If marketing uses a competing tool, there's a real cross-sell. If they have no equivalent, the cross-sell isn't there yet.

### Department expansion conversation

Driven by a new buying center. Sponsored by your champion.

> "When [Department X] joined your team last quarter, did they take on any of the work that [Department Y] was doing? Because if so, they probably need access to [our product] too. Want me to put together a quick scope for what that would look like?"

The champion has to introduce you to the new department. Don't try to expand laterally without an internal sponsor.

---

## Account mining methodology

Quarterly process for finding hidden expansion across your portfolio:

### Step 1 — Run the analyzer

```
python customer_analyzer.py customer_portfolio.json --job expansion --format json > expansion.json
```

Output is ranked by estimated ARR.

### Step 2 — Filter for actionable

From the ranked list, filter:
- Health must be Green or Yellow
- Renewal must be at least 90 days out (so expansion conversation has time)
- Champion must still be in role
- Total expansion ARR must exceed your minimum opportunity bar (e.g., $20k)

### Step 3 — Group by sales motion

Sort opportunities into three buckets:

| Bucket | Owner | Cadence |
|---|---|---|
| Quick wins (CSM-driven seat expansion) | CSM | Next 30 days |
| Tier upsell / cross-sell (Account Exec-driven) | Account Exec | Next 60–90 days |
| Department expansion (champion-led) | CSM + Account Exec | Next quarter |

### Step 4 — Build the account plan

For each high-priority opportunity:
- Named owner
- Specific next action with date
- Estimated ARR
- Confidence level (high / medium / low)

Track in your CRM as opportunities, not as ad-hoc CS conversations.

---

## The expansion cycle

Typical expansion deals follow this cycle:

| Phase | Duration | Activity |
|---|---|---|
| **Discovery** | 1–2 weeks | Validate the opportunity is real; understand the use case |
| **Scoping** | 1–2 weeks | Define what the expansion looks like — seats, modules, terms |
| **Approval** | 1–4 weeks | Customer internal approval — finance, IT, executive |
| **Commercial** | 1–2 weeks | Pricing, contract terms, signature |
| **Activation** | 1–4 weeks | Implementation of the expansion |

Total: 5–14 weeks from start to live.

The most common stall point: **Approval**. The customer's internal approval process is often more painful than your sales cycle expects.

---

## Common expansion failures

### 1. Premature pitch

The customer hasn't signaled readiness. The expansion feels imposed, not earned. Customer says no, or worse, gets defensive.

**Fix:** Wait for a signal. Usage at 85%+, an open conversation about scaling, an unmet pain in an adjacent area.

### 2. Wrong sponsor

You're talking to the CSM contact, but the budget decision is at a higher level. The contact agrees in principle, can't get approval.

**Fix:** Multi-thread before pitching. Identify who actually approves expansion before the conversation.

### 3. Discount entitlement

Customer expects the expansion to be free (or heavily discounted because they're a "good customer"). You give it away to close the deal.

**Fix:** Set discount expectations early. Tie discounts to multi-year commits, not to relationship goodwill.

### 4. Stale offer

You pitched expansion 6 months ago, got "not now," followed up never. Customer assumes you forgot.

**Fix:** When you hear "not now," schedule a specific follow-up date and honor it. Use the proactive triggers to re-surface candidates quarterly.

### 5. No commercial structure

Customer agrees in principle, but you don't have a clean way to invoice the expansion (mid-cycle adjustment, co-term, separate contract).

**Fix:** Standardize commercial structures for each expansion type. CSMs should know the menu without asking finance every time.

---

## Customer-led expansion (the gold standard)

The best expansion deals are ones the customer initiates.

**How to create the conditions:**
- Make pricing transparent so customers can self-assess
- Surface usage data to the customer (they should see seat utilization, plan limits)
- Run regular value-realization conversations so customers know what they're getting
- Demonstrate product roadmap so customers see what's coming

When the customer asks "how do I add more seats?" or "can we get module X?", the deal is largely won. Your job is just to make the buying process easy.

---

## Tracking expansion as a forecast input

For Revenue Operations, expansion ARR should feed into the forecast separately from new-business ARR:

- **Committed expansion** — signed and live
- **Pipeline expansion** — qualified opportunities in active discussion
- **Identified expansion** — opportunities from the analyzer that haven't been pursued yet

Each has different conversion rates. Committed: 100%. Pipeline: ~50%. Identified: ~15%.

For an accurate forecast, weight each accordingly. Don't lump them into a single "expansion pipeline" number — it inflates forecasts and erodes trust with finance.

---

## The KPI for expansion programs

Net Revenue Retention (NRR). Industry benchmarks:

| Performance | NRR |
|---|---|
| Best-in-class SaaS | 130%+ |
| Strong | 115–129% |
| Healthy | 105–114% |
| Underperforming | 95–104% |
| Crisis | <95% |

NRR above 100% means your existing customer base is growing without you adding new logos. NRR below 100% means churn and downsell are outpacing expansion — fix this before scaling new-business spend.

For most SaaS, expansion is 2–3x cheaper to close than new-business of the same size. A repo that improves expansion conversion has outsized impact on overall efficiency.
