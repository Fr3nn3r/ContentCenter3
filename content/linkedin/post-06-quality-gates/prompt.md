# LinkedIn Post Prompt: "When to block automation: quality gates that actually work"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | B - Hybrid > LLM-first |
| Post Number | 6 of 15 |
| Target Audience | Heads of claims ops, compliance, product leaders |
| Goal | Build trust with compliance; show operational maturity |
| CTA | None - end with strong assertion |
| Relationship | Follows Post 5 (deterministic checks) |

---

## Writing Guidelines

1. **Confidence:** Speak in absolutes. No "maybe," "I think," or "perhaps."

2. **Readability:**
   - Write to a 5th grader. Simple metaphors. Clear language.
   - Press "Enter" after every 1-3 sentences. No walls of text.
   - No dashes ("—") for rhythm.
   - Active voice only.

3. **Voice:** Teacher mode. "Here's how we built safety into the system."

4. **Tone:** Direct but not arrogant. Share the architecture, not the ego.

5. **Length:** 150-250 words. Scannable in 30 seconds.

6. **Ending:** Strong assertion. No question. No CTA.

---

## Source Data (From Internal Research)

### Quality Gate States

Every check in the pipeline returns one of three states:

| State | Meaning | Action |
|-------|---------|--------|
| PASS | All criteria met | Continue automation |
| WARN | Flags raised but not blocking | Continue with notation |
| FAIL | Critical issue detected | Stop and refer to human |

### What Triggers Each State

**PASS examples:**
- VIN matches across all documents
- Policy dates are valid
- Primary component identified
- All required fields extracted

**WARN examples:**
- Service overdue (soft check)
- Owner name slight mismatch
- Confidence below threshold but above minimum
- Minor extraction uncertainty

**FAIL examples:**
- VIN mismatch between documents
- Policy expired or not yet active
- No primary component found
- Required field missing
- Document type unrecognized

### Required Fields for Automation

From the extraction schema, these fields must be present:

| Field | Required For |
|-------|--------------|
| claim_number | Identification |
| policy_number | Policy lookup |
| vehicle_vin | Vehicle matching |
| claim_date | Timeline validation |
| total_amount | Payout calculation |
| line_items | Coverage analysis |

Missing any required field = FAIL state.

### Provenance Basis

Every extracted field carries provenance:
- Source document ID
- Page number
- Character offsets
- Confidence score

Quality gates check:
1. Is the field present?
2. Is the confidence above threshold?
3. Is the source traceable?

### The REFER_TO_HUMAN Pattern

When automation should stop:
- Multiple WARN states accumulate
- Any FAIL state triggers
- Confidence drops below minimum
- Edge case not in training data

The system doesn't guess. It asks for help.

### Key Insight

Quality gates exist to stop automation at the right moment.

Not too early (wasted human time).
Not too late (errors propagate).

The goal is confident automation OR confident handoff.

---

## Post Structure

### Hook (Line 1-2)
State the core tension: knowing when to stop is as important as knowing when to proceed.

### The Problem (Lines 3-5)
Systems that don't know their limits are dangerous.

### The Solution (Lines 6-12)
Three-state model: PASS, WARN, FAIL. Explain each briefly.

### Examples (Lines 13-16)
Concrete triggers: VIN mismatch, missing fields, expired policy.

### The Principle (Final lines)
Strong closing about confident automation OR confident handoff.

---

## Key Messages to Convey

1. Quality gates have three states, not two.

2. WARN continues with flags. FAIL stops immediately.

3. Missing required fields trigger FAIL, not guessing.

4. The system knows its limits and asks for help.

5. Confident automation OR confident handoff. Never uncertain continuation.

---

## Vocabulary

| Use | Avoid |
|-----|-------|
| "quality gate" | "validation" (too generic) |
| "PASS/WARN/FAIL" | "success/warning/error" (too technical) |
| "refer to human" | "escalate" (too corporate) |
| "provenance" | "source tracking" (okay but less precise) |
| "handoff" | "fallback" (implies failure) |

---

## What This Post Is NOT

- Not a technical deep-dive on provenance
- Not listing all required fields
- Not about error handling in general
- Not ending with a question or CTA

This post shows you understand operational safety. You know when to stop.
