# MCP Detection Patterns

How `customer-pulse` checks for available data sources at runtime and degrades gracefully when sources are missing.

---

## The detection pattern

At the start of every invocation, the skill performs a capability check against the model's available tools. Tools live in the model's context under specific naming patterns. The skill scans for these patterns and builds a `connected_sources` set.

```
SOURCES_TO_CHECK = {
  "gmail":    ["mcp__*__search_threads", "mcp__*__get_thread", "mcp__*__list_drafts"],
  "granola":  ["mcp__*__list_meetings", "mcp__*__get_meeting_transcript"],
  "fireflies": ["mcp__*__fireflies_*"],
  "calendar": ["mcp__*__list_events", "mcp__*__list_calendars"],
  "slack":    ["mcp__*__slack_read_channel", "mcp__*__slack_search_*"],
  "crm_close": ["mcp__*__close_*"],
  "crm_hubspot": ["mcp__*__hubspot_*"],
  "crm_salesforce": ["mcp__*__salesforce_*"],
  "linkedin": ["mcp__*__linkedin_*"]
}
```

Note: actual MCP tool prefixes vary by deployment (hashed namespace IDs in some platforms). The skill checks against tool-name patterns rather than exact prefixes.

---

## The decision tree

```
START
  │
  ▼
[Detect available MCPs]
  │
  ├── At least one data MCP available?
  │     │
  │     ├── YES → Continue to data collection
  │     │
  │     └── NO  → Tell user "no data sources connected, falling back to manual input"
  │              Ask if they want to:
  │                a) Provide manual signals inline
  │                b) Point to a manual_signals.json
  │                c) Connect an MCP and re-run
  │
  ▼
[For each connected source, pull signals]
  │
  ├── Source succeeded → add signals to working JSON
  │
  ├── Source rate-limited → log + use what was returned + flag in output
  │
  ├── Source auth-failed → tell user "Gmail authentication expired, please reconnect"
  │                        + continue with other sources
  │
  └── Source returned empty → flag "no data for customer in <source>"
                              + continue
  │
  ▼
[Validate schema + invoke analyzer]
  │
  ▼
[Render output with DATA SOURCES USED / DATA SOURCES MISSING sections]
```

---

## Graceful degradation rules

These rules are absolute. Skills that violate them produce confusing output.

### Rule 1: Never silently skip a source

If Gmail is connected but returns no threads for the customer, output should say "Gmail: no recent activity" — not omit Gmail from the list. Absence of evidence is evidence in itself.

### Rule 2: Never fabricate signals

If a field can't be computed because the source is missing, the field stays unset in the JSON. Account-success uses defaults that don't penalize. **Do not invent a "0.7 sponsor engagement" because it looks better than blank.**

### Rule 3: Always disclose what was used

Every pulse output ends with a `DATA SOURCES USED` block listing what was actually queried. The user knows the confidence level.

### Rule 4: Defer to user on ambiguity

If two sources disagree (CRM says healthy, emails say frustrated), surface both. Don't pick one. Let the user adjudicate.

### Rule 5: Cache where reasonable

If the same customer is queried twice in one session, cache the source pulls (within the session) to avoid hammering the MCP.

---

## Specific MCP-by-MCP patterns

### Gmail

**Tool calls:**
- `search_threads` with query `from:@customerdomain.com OR to:@customerdomain.com newer_than:90d`
- For each thread of interest: `get_thread` to pull message bodies

**What to extract:**
- Thread count, message count
- First and last message dates
- Participant emails (categorize: customer-side vs. sender-side)
- Reply latency per message
- Subject keywords for support/escalation/expansion flagging

**Failure modes:**
- Rate limit → typically 1-2s backoff suffices; retry once, then fall back
- Auth error → tell user, skip Gmail signals

### Granola / Fireflies / Otter

**Tool calls:**
- `query_meetings` with filter for attendees matching customer domain
- For top 5 most recent: `get_meeting_transcript`

**What to extract:**
- Date, duration, attendees per meeting
- Sentiment classification per meeting (call the model on the transcript with a sentiment prompt)
- Theme extraction (top 3 topics per meeting)
- Action item extraction (from transcript)

**Failure modes:**
- Transcript not ready (meeting ended <30 min ago) → use summary instead of full transcript
- Empty result → flag as "no recent meetings"

### Calendar

**Tool calls:**
- `list_events` with date range last 90 days, filter for attendees matching customer domain

**What to extract:**
- Event count, cancellation count
- Days since last actual meeting
- Days until next scheduled meeting (for Mode 3 timing)
- Attendee patterns (who is showing up, who is declining)

**Failure modes:**
- Generally rare; calendar APIs are stable

### Slack

**Tool calls:**
- `slack_search_*` for customer name or any customer-specific channel

**What to extract:**
- Customer-channel activity volume
- Sentiment of internal mentions
- Escalation flags

**Failure modes:**
- Customer-specific channels may not exist → fall back to global search → may return noise → confidence-flag

### CRM

**Tool calls:** Vary per CRM. Pattern: get_record by customer ID or domain, get_activities, get_opportunities, get_notes.

**What to extract:**
- Latest activity timestamp and type
- Deal stage and renewal date
- Open opportunities (expansion candidates)
- Recent notes (last 5)
- Survey responses (if tracked)

**Failure modes:**
- Wrong customer ID → ask user
- Multiple CRMs connected → ask which is authoritative for this customer
- Stale data (CRM hasn't been updated in 30+ days) → flag as a CRM hygiene issue, not a customer signal

---

## What gets cached vs. recomputed

Within a single session, cache:
- The MCP availability check (it doesn't change mid-session except in rare reconnection events)
- Per-customer signal pulls (if the user asks Mode 1 → Mode 3 on the same customer, reuse the data)

Recompute:
- Anything that involves recent time windows (a pulse asked yesterday is stale today)
- Anything tied to external state changes (user explicitly says "the customer just sent an email")

---

## When to tell the user "connect more"

Customer-pulse should surface integration gaps proactively when they limit insight quality. Specifically:

- **No Gmail + no Granola** → "Without email or meeting data, the pulse is mostly CRM-shaped. Consider connecting Gmail for richer signals."
- **No CRM** → "Without CRM data, contract details and deal stage are unknown. Estimates use defaults."
- **No Calendar** → "Without calendar, meeting frequency is estimated from Granola/Fireflies only."
- **No source at all** → "This skill works best with at least one of Gmail, Granola, Calendar, or CRM connected. With none of these, I can only score data you paste manually."

Frame these as "consider connecting X" — not as failures. The user may have intentionally not connected a source.
