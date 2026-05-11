# saut-skills — Claude Navigation Index

> Read by Claude when this repo loads. Tells Claude which skill to invoke for what.

---

## Skills in this repo

| Skill | Use when | Do NOT use when | Required user-context files |
|---|---|---|---|
| **voice-keeper** | User wants to vet, score, or rewrite a draft for voice fidelity. Triggers: "vet this," "voice check," "rewrite in my voice," "is this on brand," "score this draft." | User wants to generate new content from scratch — use a writing skill. | `voice-rules.md`, `banned-list.md` |
| **cold-outreach** | User wants to write or improve cold B2B emails or build a follow-up sequence. Triggers: "cold email," "cold outreach," "first-touch email," "prospecting email." | For opted-in subscriber emails — use email-sequence. | `voice-rules.md`, `banned-list.md`, `icp.md` |
| **landing-copy** | User wants to write or improve conversion copy for a marketing page. Triggers: "write copy for," "improve this copy," "headline help," "CTA copy." | For email copy — use email-sequence or cold-outreach. | `voice-rules.md`, `banned-list.md`, `product-context.md` |
| **email-sequence** | User wants to create or optimize a lifecycle email program. Triggers: "drip campaign," "email sequence," "nurture flow," "welcome series," "onboarding emails." | For unsolicited cold outreach — use cold-outreach. | `voice-rules.md`, `banned-list.md`, `product-context.md` |
| **sales-engineer** | User needs technical pre-sales support: discovery, solution design, demo prep, standalone POC planning, technical objection handling, competitive positioning. | For formal RFP responses — use rfp-engineer. For post-close — use account-success. | `product-context.md`, optional `competitor-data.json` |
| **rfp-engineer** | User is responding to an RFP/RFI, needs bid/no-bid analysis, or wants a coverage matrix. | For non-RFP technical sales — use sales-engineer. | `voice-rules.md`, `product-context.md`, optional `competitor-data.json` |
| **customer-pulse** | User wants a real-time view on a specific customer — pulling signals from connected MCPs and synthesizing health + recommended actions. | For portfolio-wide analysis — use account-success directly. | Minimal — customer name; optional manual_signals.json |
| **account-success** | User wants to score customer health, predict churn risk, identify expansion opportunities from pre-shaped portfolio data. | For real-time single-customer analysis — use customer-pulse. | `customer-data.json` (specific schema — see SKILL.md) |
| **revenue-operations** | User needs portfolio-level RevOps analysis: pipeline health, forecast accuracy, GTM efficiency. | For individual deal work — use sales-engineer. | `pipeline_data.json` or `financial_data.json` |

---

## Skill chains (state machine)

### Publish chain
```
[writing skill: cold-outreach / landing-copy / email-sequence]
    ↓
[voice-keeper] — HARD GATE — must return PASS before output is final
    ↓
[user receives final draft]
```

### Sales prep chain
```
[rfp-engineer: Phase 1 RFP analysis]
    ↓ — VALIDATION GATE — coverage ≥50% AND must-have gaps ≤3
[rfp-engineer: Phase 2 solution design]
    ↓ — VALIDATION GATE — at least one strong differentiator
[rfp-engineer: Phase 3 proposal draft]
    ↓
[voice-keeper] — HARD GATE on the executive summary
    ↓
[user receives final proposal]
```

### Customer success chain
```
[customer-pulse: synthesize signals]
    ↓
[account-success: deterministic scoring]
    ↓
[user receives narrative + recommended actions]
```

---

## User-context file locations

Skills look for context files in this order:

1. `~/.claude/context/` (user's home directory — default)
2. `./context/` (project-local)
3. Inline (skill asks user during the conversation if no file found)

---

## Quality bar

Every skill in this repo scored ≥9.0 against the rubric in [SCORING.md](SCORING.md).

— Rami
