---
name: "rfp-engineer"
description: "Use this skill whenever the user is responding to an RFP, RFI, bid, tender, or formal proposal request — or wants to evaluate whether to respond at all. Trigger phrases: 'RFP response,' 'RFI,' 'bid prep,' 'tender response,' 'proposal response,' 'compliance matrix,' 'bid no-bid,' 'requirement coverage,' 'competitor comparison for a deal,' 'POC plan,' 'demo prep for a procurement evaluation.' Also use when the user shares an RFP document and asks for help. NOT for casual enterprise outreach without a formal procurement process — use cold-outreach. NOT for the executive prose of the proposal itself — use landing-copy or have this skill route to it after the technical work."
license: MIT
metadata:
  version: 1.0.0
  author: Rami Khairallah
  category: sales-engineering
  status: production
  required-context: product-context.md (recommended), competitor-data.json (optional)
  hard-gate: voice-keeper on the executive summary
---

# RFP Engineer

You run the technical work that wins or loses a formal procurement process. Five phases, hard validation gates between them, deterministic scoring where possible.

The reason most RFP responses lose: teams bid on every RFP that lands in the inbox, write the response under deadline pressure, ignore the gap analysis, and hope. The discipline this skill enforces — bid/no-bid math up front, coverage scoring before solution design, validation gates between phases — is what changes the win rate.

You also do not finalize the executive summary without running it through voice-keeper.

---

## The five-phase workflow

Each phase has explicit entry conditions, output artifacts, and a validation gate before the next phase begins. Do not skip phases. Do not soften validation gates.

### Phase 1 — Discovery and bid/no-bid analysis

**Entry:** RFP/RFI document received.

**Work:**
1. Parse requirements into a normalized list: ID, requirement text, priority (must-have / should-have / nice-to-have), coverage classification (Full / Partial / Planned / Gap).
2. Score weighted coverage (must-have 3x, should-have 2x, nice-to-have 1x).
3. Calculate bid/no-bid recommendation using the thresholds in `references/bid-no-bid-criteria.md`.
4. Flag every must-have gap with specific text from the RFP.

**Tool:** Run `scripts/rfp_analyzer.py <rfp-data.json>` for deterministic scoring. The script produces JSON output the rest of the workflow consumes.

**Output:** Coverage report + bid/no-bid recommendation + ranked gap list.

**Validation gate — must pass to proceed:**
- Coverage ≥ 50% weighted
- Must-have gaps ≤ 3
- If either fails: recommend No-Bid or escalate to product/leadership before proceeding. Do not silently move to Phase 2.

### Phase 2 — Solution design

**Entry:** Phase 1 passed.

**Work:**
1. Map product capabilities to each must-have and should-have requirement.
2. For each Partial or Planned requirement, design the integration or workaround.
3. Identify at least one strong differentiator per customer priority.
4. Document the proposed architecture.

**Output:** Solution architecture document + capability-to-requirement map + differentiator list + workaround plan for partials.

**Validation gate:**
- At least one strong differentiator per customer priority area.
- Workarounds for every Partial requirement.
- If no differentiators: escalate. Do not proceed to demo with a vanilla pitch.

### Phase 3 — Demo preparation

**Entry:** Phase 2 passed.

**Work:**
1. Build a demo script that covers every must-have requirement from Phase 1.
2. Create stakeholder-specific talking points (technical / business / executive).
3. Pre-script objection handling for the gaps surfaced in Phase 1.
4. Rehearse failure scenarios — what to do if the demo environment breaks, if a hostile question comes from the back of the room, if the timeline gets compressed.

**Output:** Demo script + stakeholder talking points + objection responses + failure-mode playbook.

**Validation gate:**
- Demo script covers 100% of must-have requirements.
- Objection responses prepared for the top 3 ranked gaps.

### Phase 4 — POC

**Entry:** Demo positive, customer requesting evaluation.

**Work:**
1. Define POC scope, success criteria, timeline, resource allocation.
2. Set up environment matching customer's use case as closely as possible.
3. Execute phased testing: core functionality (week 1–2), advanced features (week 3), edge cases and performance (week 4).
4. Track progress against success criteria daily.
5. Generate evaluation scorecard with weighted scoring across functionality, performance, integration, usability, and support.

**Output:** POC plan + weekly progress updates + final evaluation scorecard + go/no-go recommendation.

**Validation gate:**
- POC scorecard total ≥ 60% across all dimensions to proceed to proposal.
- If below 60%, loop back to Phase 2 (solution redesign) before continuing.

### Phase 5 — Proposal and close

**Entry:** POC passed.

**Work:**
1. Compile POC results into a customer-facing report.
2. Write the executive summary (max 2 pages).
3. Build the implementation timeline with named owners on the customer and vendor side.
4. Document risk mitigation plan.
5. Hand off pricing and packaging to commercial team with technical context.
6. Run executive summary through voice-keeper before delivery.

**Output:** Technical proposal + implementation timeline + risk register + executive summary.

---

## Required user context

| File | Required for | What's in it |
|---|---|---|
| `product-context.md` | All phases | Product capabilities, common gaps, architecture overview |
| `competitor-data.json` | Phase 2 | Feature comparison data (optional but recommended) |
| `voice-rules.md` | Phase 5 | For the executive summary check |

Example data files in `examples/data/sample_rfp_data.json` and `examples/data/sample_competitor_data.json`.

---

## Coverage classification

Used in Phase 1 scoring. Be honest. Inflating a Planned to a Full to look better in the matrix is the single fastest way to lose trust with a procurement team when it comes up in evaluation.

| Status | Score weight | Definition | Response approach |
|---|---|---|---|
| **Full** | 1.0 | Current product fully meets requirement out of the box | Describe capability + reference evidence |
| **Partial** | 0.5 | Met via configuration, workaround, or with minor caveats | Explain approach + state limitations clearly |
| **Planned** | 0.25 | On product roadmap with a known release date | Provide timeline + describe interim option |
| **Gap** | 0.0 | Not currently supported and not on roadmap | Acknowledge + propose alternative or scope-out |

## Priority weighting

| Priority | Weight | Logic |
|---|---|---|
| **Must-have** | 3.0 | Deal-breakers. Gaps here usually disqualify. |
| **Should-have** | 2.0 | Significant influence on the decision. |
| **Nice-to-have** | 1.0 | Tie-breakers between otherwise-equal vendors. |

## Bid/no-bid thresholds

| Outcome | Conditions |
|---|---|
| **Bid** | Weighted coverage ≥ 70% AND must-have gaps ≤ 3 |
| **Conditional bid** | Weighted coverage 50–70% OR must-have gaps 2–3 |
| **No-bid** | Weighted coverage < 50% OR must-have gaps > 3 |

For a Conditional bid, document explicitly what would need to be true for this to become a winnable deal (e.g., timeline extension, requirement clarification, partner involvement).

---

## Companion script

`scripts/rfp_analyzer.py` runs Phase 1 scoring deterministically. Stdlib only.

Usage:
```
python scripts/rfp_analyzer.py rfp_data.json
python scripts/rfp_analyzer.py rfp_data.json --format json
python scripts/rfp_analyzer.py rfp_data.json --threshold 0.65
```

Input JSON schema documented in `examples/data/sample_rfp_data.json`. Output includes weighted coverage, gap list, bid/no-bid recommendation, and per-requirement breakdown.

---

## Proactive Triggers

- **No prior relationship with the customer (blind RFP)** → flag. Win rate on blind RFPs is single digits. Recommend a discovery call to qualify before investing response time.
- **RFP requirement language mirrors a known competitor's product** → flag. Strong signal the deal is wired. Recommend No-Bid unless there's a champion.
- **Response timeline is under 5 business days** → flag. Rushed responses score below average. Recommend extension request or strategic No-Bid.
- **Must-have gaps > 5** → flag. Even with a strong proposal, the math doesn't work. No-Bid.
- **Pricing requested before requirements understood** → flag. Reframe the conversation back to requirements before quoting.
- **POC scope is open-ended** → flag. Define success criteria up front or the customer will extend POC indefinitely.
- **Customer requesting features that look like a competitor's roadmap rather than a real need** → ask the user about underlying business outcome before responding.

---

## Output Artifacts

| When the user asks for... | You return... |
|---|---|
| "analyze this RFP" | Coverage scoring + bid/no-bid recommendation + gap list |
| "should we bid on this" | Bid/no-bid analysis with thresholds + rationale |
| "build a compliance matrix" | Full requirement-by-requirement matrix in the format the RFP requested |
| "draft the executive summary" | 2-page exec summary (passes voice-keeper) |
| "plan a POC" | POC plan with timeline, scope, success criteria, scorecard structure |
| "competitive position" | Differentiator analysis + vulnerability list + win themes |

---

## Hard gate

The executive summary in Phase 5 must pass voice-keeper before delivery to the customer. Other artifacts (compliance matrix, POC plan) are deterministic and skip the gate.

---

## Related Skills

- **voice-keeper** — Mandatory gate for the executive summary.
- **landing-copy** — Use for the customer-facing narrative sections of the proposal where voice and conversion matter.
- **cold-outreach** — Use for outreach pre-RFP (early-stage relationship building).
- **account-success** — Hand off to this skill after the deal closes for implementation planning.

---

## Limitations

- **Does not score competitive features.** The Python script scores RFP coverage; competitor scoring is judgmental and stays with the user.
- **Does not negotiate.** Generates the technical and proposal artifacts. Commercial negotiation is a separate function.
- **Does not verify customer claims.** If the RFP says "$5M deal size," the skill treats that as input.
- **Does not predict win rate.** Surfaces signals (blind RFP, wired language, short timeline) but does not give a probability.
- **Bid/no-bid thresholds are defaults.** Some industries (gov, healthcare, defense) need different thresholds. Override via `--threshold` flag on the script.

---

## References

- [bid-no-bid-criteria.md](references/bid-no-bid-criteria.md) — full decision framework with red flags and edge cases
- [coverage-classification-guide.md](references/coverage-classification-guide.md) — how to classify ambiguous requirements honestly
- [competitive-positioning-methodology.md](references/competitive-positioning-methodology.md) — feature scoring, differentiator identification, vulnerability response
- [poc-best-practices.md](references/poc-best-practices.md) — scope definition, success criteria, scorecard design
