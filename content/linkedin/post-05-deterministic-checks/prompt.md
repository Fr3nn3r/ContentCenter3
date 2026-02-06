# LinkedIn Post Prompt: "11 deterministic checks before the LLM sees anything"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | B - Hybrid > LLM-first |
| Post Number | 5 of 15 |
| Target Audience | Heads of claims ops, product leaders |
| Goal | Demonstrate operational rigor; show you understand gating |
| CTA | None - end with strong assertion |
| Relationship | Follows Post 4 (hybrid architecture) |

---

## Writing Guidelines

1. **Confidence:** Speak in absolutes. No "maybe," "I think," or "perhaps."

2. **Readability:**
   - Write to a 5th grader. Simple metaphors. Clear language.
   - Press "Enter" after every 1-3 sentences. No walls of text.
   - No dashes ("—") for rhythm.
   - Active voice only.

3. **Voice:** Teacher mode. "Here's what we built."

4. **Tone:** Direct but not arrogant. Share the engineering, not the ego.

5. **Length:** 150-250 words. Scannable in 30 seconds.

6. **Ending:** Strong assertion. No question. No CTA.

---

## Source Data (From Internal Research)

### The Quality Gates Architecture

The pipeline runs deterministic checks BEFORE any LLM call:

| Check | Type | What It Catches | Failure Mode |
|-------|------|-----------------|--------------|
| 1 | Document Classification | Wrong document types | Hard fail |
| 2a | VIN Consistency | Vehicle mismatch between docs | Hard fail |
| 2b | Owner/Policyholder Match | Name mismatch | Soft check (warn) |
| 3 | Policy Validity Dates | Expired or not-yet-active policy | Hard fail |
| 4 | Service Compliance | Overdue service | Soft check (flag) |
| 5 | Null Primary Component | No primary part, only fasteners | Hard fail |
| 6 | Rule Engine Exclusions | Known exclusions (ENTSORGUNG, MOTOROL) | Deterministic exclude |
| 7 | Part Number Lookup | Database match against known parts | 95% confidence |
| 8 | Keyword Category Match | German/French vocabulary mapping | 70-90% confidence |
| 9 | Exclusion Vocabulary | Timing belt, consumables | Deterministic exclude |
| 10 | Coverage Category Validation | Item maps to covered category | Pass/fail |
| 11 | Payout Sanity Check | Total covered > 0 before excess | Hard fail |

### Hard Fail vs Soft Check

**Hard Fails** (immediate rejection, no LLM needed):
- Policy expired
- VIN mismatch
- Document type unrecognized
- Only fasteners, no primary component

**Soft Checks** (flag but continue):
- Service overdue by 859 days (customer can override)
- Owner name doesn't match exactly (anonymized data issue)
- Item requires LLM review

### What This Accomplishes

| Metric | Value |
|--------|-------|
| Items resolved without LLM | 57% |
| Hard fail rate | ~5% of claims |
| Soft check flag rate | ~15% of claims |
| LLM calls saved | 3-5 per claim |
| Cost saved per claim | $0.01-0.03 |

### The Insight

Every check has a job:
- Hard fails stop obvious bad claims immediately
- Soft checks flag ambiguity for human review
- Deterministic rules handle known patterns
- LLM handles only what requires reasoning

The LLM is the last resort, not the first attempt.

---

## Post Structure

### Hook (Line 1-2)
State the number: 11 checks before LLM.

### The Why (Lines 3-5)
LLMs are expensive and non-deterministic. Use them only when needed.

### The What (Lines 6-12)
List categories of checks. Hard fails vs soft checks.

### Examples (Lines 13-16)
Concrete examples: VIN mismatch, expired policy, service overdue.

### The Numbers (Lines 17-19)
57% of items never touch the LLM.

### The Assertion (Final lines)
Strong closing about gating as engineering discipline.

---

## Key Messages to Convey

1. Deterministic checks run BEFORE any LLM call.

2. Hard fails stop obviously bad claims immediately.

3. Soft checks flag issues but allow continuation.

4. This architecture saves money and increases reliability.

5. Gating is engineering discipline, not caution.

---

## Vocabulary

| Use | Avoid |
|-----|-------|
| "checks" | "validations" (too formal) |
| "hard fail" | "exception" (too technical) |
| "soft check" | "warning" (too generic) |
| "deterministic" | "rule-based" (okay but less precise) |
| "gating" | "filtering" (too vague) |

---

## What This Post Is NOT

- Not a deep technical walkthrough
- Not listing all 11 checks in detail
- Not a security pitch
- Not ending with a question or CTA

This post shows you think about gating and cost control. You use LLMs strategically.
