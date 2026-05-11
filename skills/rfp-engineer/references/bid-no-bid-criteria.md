# Bid / No-Bid Criteria

The decision framework for whether to invest the time to respond to an RFP. The single highest-leverage moment in the entire RFP process is the bid/no-bid call. Teams that respond to every RFP win less and burn more cycles than teams that respond to half as many with more focus.

---

## The three-question gate

Before any deeper analysis, every RFP gets these three questions. If any answer is "no," walk away.

### Question 1: Do we have any prior relationship with this customer?

**Why this matters:** Win rate on blind RFPs (no prior contact, no champion, no influence on the requirements) is in the single digits. Win rate on RFPs where you have at least one warm contact who can answer questions is 5–10x higher.

**What counts as relationship:**
- A previous demo or POC
- A current or former customer relationship
- A live discovery conversation in the last 90 days
- A named champion who can answer "who else is bidding" and "what do they actually care about"
- A consultative engagement (even paid) that gave you insight into their requirements before they were written

**What does NOT count:**
- A trade show conversation 18 months ago
- An "intro call" with no follow-up
- A LinkedIn connection with no exchange

If the answer is no, the deal is likely already wired for a competitor who has been in the room. Bidding loses you time and signals desperation.

### Question 2: Can a real human at our company answer the customer's questions during the response window?

**Why this matters:** RFPs that require clarifications and don't get them produce generic responses. Generic responses lose. If you can't get a customer call in the response window to clarify ambiguous requirements, you're guessing — and your competitors who have access aren't.

**What counts:**
- A scheduled call with the customer to discuss the RFP
- A named contact who responds to emails within 24 hours
- An incumbent vendor relationship that gives you backchannel intel

**What does NOT count:**
- The vendor portal "questions" form that takes 5 business days to get an answer
- An RFP coordinator who responds with "refer to section 3.2 of the document"

If you can't talk to a human, your response is a guess. Walk away.

### Question 3: Do our capabilities map to at least 70% of must-have requirements?

**Why this matters:** With must-have gaps, you're asking the customer to ignore the document they wrote. Procurement teams don't ignore the document. They use it to disqualify.

The math from `rfp_analyzer.py`:
- **Weighted coverage >= 70% AND must-have gaps <= 3** → BID
- **50%–70% OR 2–3 must-have gaps** → CONDITIONAL BID (document what would need to change)
- **<50% OR >3 must-have gaps** → NO-BID

If you can't pass this threshold, you're not the right vendor for this deal. Bidding wastes everyone's time.

---

## The Red Flags Table

These signal the deal is unwinnable regardless of how well you bid. If you see three or more, walk away even if the three gates pass.

| Red Flag | What it means |
|---|---|
| **Requirement language mirrors a competitor's product page** | The deal is wired. They wrote the RFP from a competitor's spec. Your response is a formality. |
| **Response window is under 5 business days** | Either they're rushing because of a budget cycle (you'll get killed on quality) or they're checking a procurement box (the decision is made). |
| **Customer has not engaged with you in any way before the RFP** | Blind RFP. Single-digit win rate. |
| **Customer cannot or will not name the budget range** | Either undefined budget (will be a discount war) or hidden budget (mis-fit on price). |
| **No identified champion** | Nobody internal is rooting for you. Hard to win without one. |
| **Pricing requested before requirements are understood** | They want to filter on price. Race to the bottom. |
| **The RFP is "fair sourcing" required by policy** | Means an incumbent is already chosen. You're the "compliance bid." |
| **Multiple incumbent vendors in the matrix** | They're not really shopping. They're benchmarking. |
| **You'd need to subcontract or partner heavily to deliver** | Margins disappear, delivery risk explodes. |
| **The customer asks questions a human at your company can answer in 15 minutes but won't get on a call** | Signals process-driven evaluation that disadvantages anyone without a pre-built champion. |

---

## The Green Flags Table

These signal the deal is worth fighting for. Two or more green flags + passing the three-question gate = bid hard.

| Green Flag | What it means |
|---|---|
| **You influenced the requirements** | At least one must-have was shaped by your prior conversations. You're set up to win on that requirement. |
| **You have an existing relationship in the buying committee** | At least one warm contact who can give you intel. |
| **The timeline is realistic (15+ business days)** | Real evaluation, not a rubber stamp. |
| **Budget is named or clearly bounded** | Price-fit conversation is straightforward. |
| **Your differentiators map to multiple must-haves** | You don't just barely cover — you cover *better* than alternatives. |
| **The customer asks substantive clarifying questions during the response window** | They're actually reading. Means your answers can move the needle. |
| **You have a named champion in the buying committee** | Critical — usually the deciding factor. |
| **Incumbent vendor is known to be on shaky ground** | Competitive vulnerability you can exploit. |
| **The customer has bought from someone like you before and was happy** | Reduces "fit risk" on their side. |

---

## The Conditional Bid playbook

Conditional Bid (50–70% coverage OR 2–3 must-have gaps) isn't a soft yes. It's "we'll bid IF specific things become true." Document those specific things:

**Examples:**
- "We'll bid if the timeline extends by 5 business days so we can build the workaround for must-have R-006."
- "We'll bid if you can confirm requirement R-012 is must-have rather than nice-to-have."
- "We'll bid if we can engage your CTO directly during the response window to validate the architecture assumptions."
- "We'll bid if you allow a 30-minute discovery call before final submission."

Send these as a formal letter back to the customer. If they accept any of them, you've already turned the RFP into a conversation — which is where you win.

If they reject all of them, the deal was likely wired. Walking away saves the cycle.

---

## Bid governance — who decides

For deals above a certain threshold, the bid/no-bid decision shouldn't be unilateral. Implement a simple governance:

| Deal size | Approver |
|---|---|
| Below $50K | Sales rep + manager |
| $50K–$250K | Manager + RevOps |
| $250K–$1M | VP Sales + Product Marketing |
| Above $1M | CRO + CEO if it affects roadmap commitments |

The governance forces conversation. Conversation surfaces red flags the rep alone might miss.

---

## Tracking bid/no-bid quality

Over time, measure your bid quality:

| Metric | Healthy band |
|---|---|
| Win rate on bids | 25%+ (industry average is ~15%) |
| Time-to-bid decision | <2 business days from receipt |
| % of RFPs we no-bid | 30–50% (if you bid on everything, you're not being selective) |
| Average days from RFP receipt to submission | Aim for >10 to allow real work |

If your bid rate is 90% and your win rate is 10%, you're burning the team. Tighter no-bid criteria will lift both metrics.

---

## The hardest no-bid: when leadership wants the deal

Sometimes the CEO wants to bid on a deal that fails every red flag. Two moves:

1. **Document the red flags formally.** Send a one-page memo to leadership listing the specific signals that say "wired" or "blind" — and the estimated win probability based on similar deals. Make them sign off knowing the math.

2. **If they still want to bid, scope the response time.** "We can bid, but only at 50% effort because we don't want to absorb full opportunity cost on a long-shot." This forces honesty about how much to invest.

The decision sometimes goes against the data anyway. That's leadership's call. Your job is to make sure the data was visible.

---

## Bottom line

The team that wins more RFPs isn't the team that responds to more RFPs. It's the team that responds to the right ones with full force. Bid/no-bid discipline is upstream of win rate.

A 30% no-bid rate is healthy. A 0% no-bid rate is a recipe for burnout, low win rates, and a SE team that loses faith in the process.
