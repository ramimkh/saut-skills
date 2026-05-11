# Signal Schema

The JSON shape that `customer-pulse` builds from live sources and hands to `account-success/scripts/customer_analyzer.py` for scoring.

This file is the contract between the two skills. If you add a new signal source, map it into this schema. If you change account-success's scoring, update this file to match.

---

## The full schema

```json
{
  "customers": [
    {
      "customer_id": "string — internal ID or CRM record ID",
      "name": "string — display name",
      "segment": "Enterprise | Mid-Market | SMB",
      "arr": "number — annual recurring revenue in dollars",
      "contract_end_date": "YYYY-MM-DD",

      "usage": {
        "login_frequency": "number — logins per month (estimated from product analytics or proxied)",
        "feature_adoption": "0.0 to 1.0 — fraction of core features used",
        "dau_mau_ratio": "0.0 to 1.0 — daily active over monthly active"
      },

      "engagement": {
        "support_ticket_volume": "number — open + recently resolved tickets",
        "meeting_attendance": "0.0 to 1.0 — meetings attended vs. scheduled",
        "nps_score": "-100 to 100",
        "csat_score": "1 to 5 — most recent CSAT"
      },

      "support": {
        "open_tickets": "number",
        "escalation_rate": "0.0 to 1.0",
        "avg_resolution_hours": "number"
      },

      "relationship": {
        "executive_sponsor_engagement": "0.0 to 1.0 — proxy for sponsor activity",
        "multi_threading_depth": "integer — count of distinct contacts in last 90 days",
        "renewal_sentiment": "0.0 to 1.0 — assessed from recent calls + emails"
      },

      "previous_period": {
        "usage": { "...": "same shape as usage above" },
        "engagement": { "...": "same shape" },
        "support": { "...": "same shape" },
        "relationship": { "...": "same shape" }
      },

      "usage_decline": {
        "login_drop_pct": "number — percent decline period-over-period",
        "feature_adoption_change_pct": "number — signed percent change",
        "dau_mau_change_pct": "number — signed percent change"
      },

      "engagement_drop": {
        "meetings_cancelled_pct": "number",
        "response_time_increase_pct": "number",
        "nps_change": "number — signed delta"
      },

      "support_issues": {
        "open_escalations": "number",
        "unresolved_critical": "number",
        "satisfaction_change_pct": "number"
      },

      "relationship_signals": {
        "champion_left": "boolean",
        "sponsor_change": "boolean",
        "competitor_mentioned": "boolean"
      },

      "commercial_factors": {
        "pricing_complaints": "boolean",
        "budget_cuts": "boolean",
        "contract_type": "annual | multi-year | month-to-month"
      },

      "contract": {
        "licensed_seats": "integer",
        "active_seats": "integer",
        "plan_tier": "string",
        "available_tiers": [
          {"name": "string", "rank": "integer (higher = more expensive)", "price_uplift_pct": "number"}
        ]
      },

      "product_usage": {
        "module_a": "boolean — adopted",
        "module_b": "boolean",
        "...": "any modules relevant to your product"
      },

      "departments": {
        "current": ["array of department names"],
        "potential": ["array of department names — buying centers not yet using the product"]
      }
    }
  ]
}
```

---

## Mapping live signals to schema fields

This is how `customer-pulse` translates raw data from each MCP into the schema above.

### From Gmail

| Schema field | How it's computed |
|---|---|
| `engagement.support_ticket_volume` | Count of threads with subject containing "issue," "bug," "help," "broken" in last 30 days |
| `engagement.response_time_increase_pct` | Compare median reply latency in last 30 days vs. previous 30 days |
| `relationship.multi_threading_depth` | Distinct customer-side participants across all threads in last 90 days |
| `relationship.executive_sponsor_engagement` | Has the sponsor (named in CRM or identified by title) sent or replied to a thread in the last 30 days? |
| `relationship_signals.champion_left` | Has the previously-most-active customer contact stopped replying for 60+ days? |
| `relationship_signals.competitor_mentioned` | Any competitor name appears in customer-side messages in last 90 days |
| `engagement_drop.response_time_increase_pct` | Same as above — feed into both health and churn |

### From Granola / Fireflies / Otter

| Schema field | How it's computed |
|---|---|
| `engagement.meeting_attendance` | Meetings actually held / meetings scheduled in last 90 days |
| `relationship.renewal_sentiment` | Sentiment classification of last 3 meetings (positive / neutral / negative), averaged |
| `relationship_signals.sponsor_change` | Did the executive sponsor stop attending while a new person started attending? |
| `engagement_drop.meetings_cancelled_pct` | Cancellation rate over the last 90 days |
| Theme extraction (for narrative — not scoring) | Recurring topics across last 5 transcripts |

### From Calendar

| Schema field | How it's computed |
|---|---|
| `engagement.meeting_attendance` | Cross-reference with calendar (does the customer show as accepted) — adjust Granola's number if needed |
| `engagement_drop.meetings_cancelled_pct` | Decline events / total events for the customer in last 90 days |
| Days since last meeting (narrative only) | For pulse output headline |

### From Slack

| Schema field | How it's computed |
|---|---|
| `relationship.executive_sponsor_engagement` | Activity in customer-specific channels by sponsor |
| `support_issues.unresolved_critical` | Internal escalation channels mentioning customer with severity tag |
| Sentiment delta (for narrative) | Tone shift in customer-specific channels |

### From CRM (Close / HubSpot / Salesforce / others)

| Schema field | How it's computed |
|---|---|
| `customer_id`, `name`, `segment`, `arr`, `contract_end_date` | Direct from CRM record |
| `contract.licensed_seats`, `contract.active_seats`, `contract.plan_tier` | Direct from CRM if tracked |
| `commercial_factors.contract_type` | Direct from CRM |
| `commercial_factors.pricing_complaints` | Notes or activity log entries flagged with "pricing" topic |
| `commercial_factors.budget_cuts` | Notes flagged with "budget" or "freeze" topic |
| `engagement.nps_score`, `engagement.csat_score` | Latest survey responses |
| `relationship_signals.sponsor_change` | Account contact role changes in CRM |

### From manual fallback

If no MCPs are connected for a field, customer-pulse asks the user inline. For unknown values, the schema uses sensible defaults that don't penalize unnecessarily:

| Field | Default if unknown |
|---|---|
| Most boolean signals | `false` |
| Latency / drop percentages | `0` (neutral, not negative) |
| `previous_period.*` | Omit — trend analysis skipped if missing |
| Most `0.0 to 1.0` floats | `0.5` (neutral) |

The pulse output flags "DATA SOURCES MISSING" so the user knows the analysis is partial.

---

## Validation rules

When customer-pulse builds the JSON, validate before invoking customer_analyzer.py:

1. **Customer basics required.** Skip any customer without `customer_id`, `name`, `arr`.
2. **At least one signal group populated.** Skip customers with no usage, engagement, support, or relationship data — there's nothing to score.
3. **Numbers in expected ranges.** Clamp `0.0-1.0` floats to that range. Cap percentages at sensible bounds (no negative ticket counts).
4. **Date formats normalized.** All dates in `YYYY-MM-DD`.
5. **String fields stripped and lowercased where appropriate** for matching (e.g., `segment`).

If validation fails for a customer, the pulse output should say so — don't silently drop them.

---

## Version

This schema is **v1.0** as of May 2026. Account-success and customer-pulse must move in sync. If you change one, change the other.

When the schema changes in a breaking way (renamed fields, removed fields), bump to v2.0 and update both skills' SKILL.md `metadata.version` fields.
