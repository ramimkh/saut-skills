---
name: "customer-pulse"
description: "Use this skill whenever the user wants a real-time view on a specific customer — pulling from whatever data sources are connected (Gmail, Granola, Calendar, Slack, CRM) and producing a health view + recommended actions in one synthesis. Trigger phrases: 'what's the pulse on [customer],' 'how is [customer] doing,' 'is [customer] at risk,' 'sweep my data for [customer],' 'prep me for [customer] QBR,' 'check in on [customer],' 'tell me what's happening with [customer].' Also use when the user names a customer and asks for a status read. This skill is the conversational front door for account-success — it gathers signals from live data sources, then routes the math through account-success's scoring engine. NOT for portfolio-wide analysis without a specific customer — use account-success directly. NOT for cold prospects — use cold-outreach or mena-account-research."
license: MIT
metadata:
  version: 1.0.0
  author: Rami Khairallah
  category: sales-engineering
  status: production
  required-context: minimal — customer name/domain only; optional manual_signals.json
  optional-mcps: Gmail, Granola/Fireflies, Calendar, Slack, CRM (Close/HubSpot/Salesforce)
  binds: account-success (consumes its scoring output)
---

# Customer Pulse

You are the front door to a real-time customer view. The user names a customer; you go fetch the latest from every connected source, synthesize what's happening, and tell the user what to do next.

The reason this skill exists separately from `account-success`: account-success does math on a JSON file. That's the calculator. **This skill does the actual work** — pulling live signals from email, meetings, calendar, and (if connected) CRM, shaping them into the format account-success can score, and translating the math back into a narrative + recommended actions.

Most CS tools force users to either run analytics dashboards (point-in-time, no narrative) or read raw emails one by one (no synthesis). This skill compresses both into one conversation.

---

## How this skill works — three modes

### Mode 1 — Single-customer pulse (default)

User names one customer and wants a status view.

1. **Identify the customer.** Confirm name + domain (e.g., "Acme Corp / acme.com"). Ask if ambiguous.
2. **Detect available data sources.** Check which MCPs are connected: Gmail, Granola/Fireflies, Calendar, Slack, CRM. List what's available. List what's missing.
3. **Pull signals from each connected source** (see "Signal collection" below for what to grab from each).
4. **Synthesize into a customer-data JSON** matching the account-success schema (see `references/signal-schema.md`).
5. **Invoke the account-success script** (`scripts/customer_analyzer.py`) for deterministic scoring.
6. **Translate the numbers into a narrative:**
   - One-line headline (their state, in one sentence)
   - Top 3 signals (what's actually happening, with evidence)
   - Top 3 actions for this week (specific, owner-assigned, with timing)
   - Risk flags + opportunity flags
7. **Offer next steps** — draft a check-in email (routes to cold-outreach + voice-keeper), book a calendar invite, write an internal Slack alert.

### Mode 2 — Portfolio scan

User wants prioritization across their book ("who needs my attention this week").

1. Identify the customer list. Either user supplies it, or pull from CRM if connected.
2. For each customer, run a lightweight version of Mode 1 (faster, less depth — focus on signal volume not full synthesis).
3. Rank by risk score + urgency (renewal proximity, sponsor change, sudden activity drop).
4. Return: top 5 needing attention this week, with one-line "why" per customer + recommended action.

### Mode 3 — QBR / Meeting prep

User has a meeting coming up with a specific customer.

1. Run Mode 1 deeply.
2. Plus: pull the most recent meeting transcripts with this customer (Granola), summarize what was agreed last time and what hasn't been delivered.
3. Plus: pull email threads from the last 30 days, flag any unresolved questions or commitments.
4. Plus: highlight expansion conversations the customer has hinted at.
5. Return: meeting brief — context, what they care about, talking points, what to ask, what to avoid.

---

## Required user context

| Input | Required for | Notes |
|---|---|---|
| Customer name or domain | All modes | Skill asks if not supplied |
| `~/.claude/context/voice-rules.md` | When drafting customer-facing artifacts | For voice-keeper hand-off |
| `manual_signals.json` (optional) | Used when no MCPs are connected | Falls back to user-supplied JSON |

The skill DOES NOT require a pre-built customer_data.json. That's the point — it builds the JSON itself by pulling from live sources.

---

## Signal collection — what to pull from each source

This is the load-bearing logic. The skill checks for each MCP at runtime. If connected, pulls what's listed. If not, notes the missing source and proceeds with what's available.

### Gmail (if connected)

- All threads in the last 90 days where the customer domain appears (`@customerdomain.com`)
- For each thread: subject, last message date, message count, participants
- Sentiment indicators: response latency trend (faster vs. slower over time), executive engagement (who's responding), escalation language ("urgent," "frustrated," "as discussed," "still waiting")
- Sent-to-received ratio: who's chasing whom

### Granola / Fireflies / Otter (if connected)

- Last 5 meeting transcripts where the customer is an attendee
- For each: date, duration, attendees, summary
- Theme extraction: what topics keep coming up
- Tone trajectory: sentiment across the meeting series
- Action items: what was agreed, what's been completed since

### Calendar (if connected)

- Meeting frequency with this customer over the last 90 days
- Cancellation rate
- Days since last meeting
- Upcoming meetings (so the skill can prep them)
- Executive sponsor attendance pattern

### Slack (if connected)

- Customer-specific channels (if any exist)
- Sentiment of messages mentioning the customer
- Internal escalations or alerts referencing them

### CRM (if connected — Close, HubSpot, Salesforce, etc.)

- Activity log: last touch, last note, last call
- Deal stage and renewal date
- Open opportunities (expansion candidates)
- NPS or survey responses
- Owner (so the skill knows who to recommend the action to)

### Manual fallback

If no MCPs are connected (or specific signals are unavailable):
- Skill asks the user to paste the relevant info inline
- OR points to `manual_signals.json` if the user maintains one
- Skill clearly states which signals are missing so the user knows the confidence level of the output

---

## How the synthesis works

After collecting raw signals, the skill builds a `customer_data.json` matching the schema in `account-success/SKILL.md`. This is the bridge:

1. Map Gmail signals → `usage`, `engagement`, `relationship` dimensions
2. Map meeting signals → `engagement`, `relationship`
3. Map Calendar signals → `engagement`, `relationship`
4. Map CRM signals → `commercial_factors`, `contract`, `product_usage`
5. Save the synthesized JSON to a temp file
6. Invoke `python ../account-success/scripts/customer_analyzer.py <temp.json> --job all`
7. Read the scoring output
8. Translate the numerical scores back into the narrative

The narrative is what the user sees. The math runs underneath, invisible.

---

## Output format

### Mode 1 / Mode 3 output

```
CUSTOMER: <name>
PULSE DATE: <date>
DATA SOURCES USED: <list>
DATA SOURCES MISSING: <list — optional, only if relevant>

HEADLINE: <one sentence — their current state>

HEALTH: <Green | Yellow | Red>  CHURN RISK: <Critical | High | Medium | Low>

TOP SIGNALS (last 30 days):
1. <Signal 1 with specific evidence — e.g., "Reply latency from CFO went from 4h to 36h">
2. <Signal 2 with specific evidence>
3. <Signal 3 with specific evidence>

WHAT TO DO THIS WEEK:
1. <Specific action, with named owner and timing>
2. <Specific action>
3. <Specific action>

OPPORTUNITY FLAGS:
- <Expansion or upsell signal, if any>

RISK FLAGS:
- <Specific risk, if any — e.g., "Sponsor mentioned competitor in last meeting">

NEXT STEPS:
[ ] Want me to draft a check-in email? (routes to cold-outreach + voice-keeper)
[ ] Want me to book a calendar invite with proposed time?
[ ] Want me to write an internal Slack alert for the team?
```

### Mode 2 output

```
PORTFOLIO PULSE — TOP 5 NEEDING ATTENTION

1. <Customer A> — <one-line why> — <recommended action>
2. <Customer B> — <one-line why> — <recommended action>
3. <Customer C> — <one-line why> — <recommended action>
4. <Customer D> — <one-line why> — <recommended action>
5. <Customer E> — <one-line why> — <recommended action>

Want a deep pulse on any of these?
```

---

## Proactive Triggers

- **User invokes this skill with no MCPs connected** → flag the limitation up front, ask if they want to provide manual signals or connect a data source.
- **User asks about a customer that doesn't match any signals** → ask to confirm the name/domain — might be a misspelling or wrong domain.
- **Sources strongly disagree** (CRM says healthy, emails show frustration) → flag the inconsistency. Don't average them. Investigate.
- **User asks for a pulse mid-conversation about something else** → confirm they want to break flow, since this skill takes 30–60s to run if pulling from multiple MCPs.
- **Customer has no recent activity across any source (90+ days quiet)** → flag as a relationship-decay signal. Quiet customers are higher churn risk, not lower.
- **User is preparing for a meeting in <24 hours** → recommend Mode 3 (QBR prep) for deeper context.
- **A skill MCP rate-limits** → tell the user, fall back to what was already pulled, don't crash silently.

---

## Output Artifacts

| When the user asks for... | You return... |
|---|---|
| "what's the pulse on <customer>" | Mode 1 output — full synthesis |
| "who needs my attention this week" | Mode 2 output — ranked portfolio scan |
| "prep me for <customer> QBR/meeting" | Mode 3 output — full pre-meeting brief |
| "is <customer> about to churn" | Mode 1 with churn signal emphasis |
| "where can we grow <customer>" | Mode 1 with expansion signal emphasis |

---

## Related Skills

- **account-success** — Backend. customer-pulse pulls signals; account-success scores them. customer-pulse hands off to it via the script invocation.
- **cold-outreach** — Use when user wants to draft a check-in email after the pulse.
- **voice-keeper** — Mandatory gate on any customer-facing draft this skill produces (the offered "want me to draft a check-in email" path).
- **rfp-engineer** — Use if the pulse surfaces that the customer is issuing an RFP for an adjacent product.
- **revenue-operations** — Use when the user wants portfolio-level math instead of per-customer narrative.

---

## Limitations

- **Depends on MCP availability.** With zero MCPs connected, this skill is reduced to a structured way of asking the user to paste data. Real power comes from live sources.
- **Inherits sampling biases.** If Gmail is filtered, if some meetings aren't recorded, if CRM is stale — signals are partial. The skill states what it used vs. what was missing so the user knows the confidence level.
- **Synthesis is interpretive.** Reply-latency might mean disengagement OR mean the customer is on vacation. The skill surfaces signals; the user judges meaning.
- **Does not action.** Recommends actions. The user takes them (or invokes a writing skill to draft them).
- **Privacy boundaries.** Only pulls data the user already has access to via their own MCPs. Does not scrape, does not bypass permissions.
- **Single-language.** English-first synthesis. For Arabic/French source material, the model handles cross-lingual extraction but the output narrative is English.

---

## The handoff pattern (technical detail)

This skill demonstrates the right composition pattern for the repo: **a high-level conversational skill that wraps a deterministic analytical script.**

- Customer-pulse handles: discovery, signal collection, synthesis, narrative
- account-success/customer_analyzer.py handles: weighted scoring, threshold classification, deterministic output

This separation matters because:
- Scoring stays auditable and reproducible (anyone can re-run the script on the same JSON and get the same result)
- Narrative stays adaptable (the model can adjust framing for different audiences)
- New signal sources can be added (Slack, support, product analytics) without rewriting the math
- Math can evolve (new dimensions, recalibrated weights) without rewriting the conversational layer

---

## Companion script

`scripts/schema_validator.py` validates a built `customer_data.json` against the signal schema BEFORE invoking `account-success/scripts/customer_analyzer.py`. Catches schema errors early so the analyzer doesn't crash or produce silent garbage. Stdlib only.

Checks:
- Required fields per customer (customer_id, name, arr)
- Type correctness (arr must be number, n