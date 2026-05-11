# Coverage Classification Guide

How to honestly classify every RFP requirement. The single biggest cause of lost RFP deals isn't poor product fit — it's dishonest classification (claiming "Full" when the answer is "Partial") that gets caught in evaluation and destroys trust.

This guide is the discipline.

---

## The four classifications

| Status | Score | Definition |
|---|---|---|
| **Full** | 1.0 | Current product fully meets the requirement out of the box, with no caveats |
| **Partial** | 0.5 | Met via configuration, workaround, or with specific limitations |
| **Planned** | 0.25 | On product roadmap with a known release date |
| **Gap** | 0.0 | Not currently supported and not on roadmap |

---

## The Full / Partial line — the most dangerous boundary

This is where most teams lose deals. Claiming Full when the answer is Partial gets caught during the technical evaluation, in the demo, or in the POC. Procurement committees notice. Trust collapses. You lose.

**A requirement is FULL only if all three of these are true:**

1. The capability exists in the product **today**, in the customer's plan tier
2. It works **without custom configuration, integration, or services**
3. It works **for the customer's specific use case**, not just "in general"

If any of those is false, it's Partial. No exceptions.

### Worked examples

**Example 1 — User mentions SSO:**
- Requirement: "SAML 2.0 SSO with Azure AD"
- Your product: Has SAML 2.0 SSO that supports Azure AD on the Enterprise plan
- Customer is on the Enterprise plan
- Classification: **Full**

**Example 2 — Slightly different:**
- Requirement: "SAML 2.0 SSO with Azure AD with custom attribute mapping"
- Your product: SAML 2.0 SSO supports Azure AD but custom attribute mapping requires a one-time professional services engagement
- Classification: **Partial** (configuration required + service)

**Example 3 — Bigger gap:**
- Requirement: "SAML 2.0 SSO with Okta, Azure AD, OneLogin, and JumpCloud"
- Your product: Supports Okta and Azure AD; OneLogin via SCIM extension; no JumpCloud support
- Classification: **Partial** with explicit notes on which IdPs work and how

---

## The Partial / Planned line

This boundary is about timing and certainty.

**Partial:** You can deliver the requirement today, even if imperfectly. The customer can use the feature now.

**Planned:** You will deliver the requirement in the future. The customer cannot use it today.

If the customer needs the requirement to start, "Planned" means they're waiting on you. Be transparent about timing.

### Worked example

- Requirement: "Multi-region data residency in EU and US"
- Your product: US data residency available today; EU residency in active development, beta in Q3, GA in Q4
- Classification: **Partial** (US works today, with notes that EU is in beta with GA date)

Or, if the customer specifically needs EU only:
- Classification: **Planned**, with the specific roadmap date

The classification depends on the customer's need, not just on what you can technically claim.

---

## The Planned / Gap line

This boundary is about commitment.

**Planned:** A feature is on the roadmap with a date that the product team has committed to. There's a JIRA ticket, sprint, or release plan.

**Gap:** Not on the roadmap. The product team has not committed to building it.

**Critical rule:** Do not classify something as Planned without confirming with the product team. If a salesperson commits to a "Planned" date that product hasn't agreed to, the company eats the trust cost when it misses.

### Worked example

- Requirement: "Custom workflow builder with conditional logic"
- Your product: No such feature today. Has been discussed in product meetings but not formally scheduled.
- Classification: **Gap** (not Planned — there's no committed date)

The fix: get product to commit to a date before promising it. Or be honest about the Gap.

---

## How to score consistently across the team

If different SEs classify the same requirement differently, your RFP responses become unpredictable. Standardize with a reference matrix.

### The reference matrix

For each major capability in your product, document:
- The classification under default configuration
- What would move it to Partial (specific config or service)
- What would move it to Gap (specific customer use cases)
- The current Planned items with dates

Example for SSO:

| Customer requirement | Classification | Notes |
|---|---|---|
| SAML 2.0 with any IdP | Full | All IdPs supported in Enterprise tier |
| SAML 2.0 with Standard tier | Partial | Available with tier upgrade; standalone SSO add-on coming Q4 |
| SCIM 2.0 provisioning | Full | All IdPs |
| SCIM 2.0 with custom attribute mapping | Partial | Requires PS engagement |
| Active Directory federation services (ADFS) | Full | Standard SAML 2.0 |
| Just-in-time user provisioning | Full | Default behavior |

A team using this matrix produces consistent classifications. Customers experience the same vendor across different SE conversations.

---

## When to push back on the customer's requirement language

Sometimes the customer's requirement is written in a way that maps unfairly to your product. Push back constructively.

### Example

Customer writes: "Native integration with SAP S/4HANA."

If you have a partner-built connector that delivers the same functional outcome:

**Don't:** classify as Gap.

**Do:** classify as Partial with notes: "Native integration in development; available today via [Partner Name] connector with [specific capabilities]. Customers in production with this approach: [reference customer if approved]."

Then in your response cover letter, ask the customer to confirm whether "native" is a hard requirement or whether their underlying need (data sync, real-time integration) is what matters.

If they confirm the underlying need is what matters, the classification holds. If "native" is a hard requirement, accept the Gap and move on.

---

## Coverage scoring math (used by rfp_analyzer.py)

Once classified, the math is deterministic:

```
weighted_score = sum over all requirements of (priority_weight × coverage_score)
weighted_max   = sum over all requirements of priority_weight
coverage_ratio = weighted_score / weighted_max
```

Priority weights:
- Must-have: 3.0
- Should-have: 2.0
- Nice-to-have: 1.0

Coverage scores:
- Full: 1.0
- Partial: 0.5
- Planned: 0.25
- Gap: 0.0

The result is a percentage. Bid threshold defaults are 70% for Bid, 50% for Conditional Bid.

---

## Common errors that get caught in evaluation

| Error | What evaluators see | Consequence |
|---|---|---|
| Classifying Full when actually Partial | Demo reveals the workaround; evaluators feel deceived | Trust collapses; deal lost |
| Classifying Gap as Planned with no real roadmap commit | Customer follows up on the date and product team doesn't recognize it | Trust collapses |
| Vague Partial classification with no notes | Evaluators ask follow-up questions; you don't have answers ready | Looks unprepared |
| Different SEs classify same item differently | Inconsistency surfaces in evaluation | Looks disorganized |
| Classifying based on customer's stated need rather than RFP literal language | The RFP review committee checks against literal text | Disqualification |

---

## The honesty payoff

Honest classification:
- Wins more deals (because evaluators trust you)
- Shortens cycles (because objections come up early, not late)
- Reduces post-sale churn (because the customer's expectations match reality)
- Protects the team's mental model of the product (which improves discovery for future deals)

Dishonest classification:
- Wins fewer deals (because you get caught)
- Lengthens cycles (because trust has to be rebuilt at every stage)
- Increases post-sale churn (because reality disappoints)
- Corrupts the team's view of what the product actually does

Choose honest. It's the higher-margin choice.

---

## What to do when you're not sure how to classify

Default to **Partial** with a note. It's the lowest-risk classification when there's genuine uncertainty.

- Full: only when 100% certain and no caveats
- Partial: when there's any qualifier
- Planned: only with committed roadmap date
- Gap: when truly nothing exists

A response with 60% Full and 20% honest Partial wins more than a response with 80% inflated Full.
