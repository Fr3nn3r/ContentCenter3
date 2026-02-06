# LinkedIn Post Prompt: "The only metric that matters: false approvals"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | A - The Accuracy Trap |
| Post Number | 3 of 15 |
| Target Audience | Claims executives, risk/compliance |
| Goal | Shift focus from accuracy to false approve rate; engage compliance |
| CTA | None - end with strong assertion |
| Relationship | Stand alone |

---

## Writing Guidelines

1. **Confidence:** Speak in absolutes. No "maybe," "I think," or "perhaps."

2. **Readability:**
   - Write to a 5th grader. Simple metaphors. Clear language.
   - Press "Enter" after every 1-3 sentences. No walls of text.
   - No dashes ("—") for rhythm.
   - Active voice only.

3. **Voice:** Teacher mode. "Here's what I learned building this system."

4. **Tone:** Direct but not arrogant. Share scars, not trophies.

5. **Length:** 150-250 words. Scannable in 30 seconds.

6. **Ending:** Strong assertion. No question. No CTA.

---

## Source Data (From Internal Research)

### False Approve Rate Comparison

| Metric | Dev Set | Holdout |
|--------|---------|---------|
| False approve rate | 4% (1/25) | 20% (3/15) |
| False reject rate | 0% (0/25) | 26.7% (4/15) |

### Why False Approvals Are Worse

**False Reject (deny a valid claim):**
- Customer complains
- You review the claim
- You fix it and pay
- Customer is annoyed but gets their money
- No financial loss to insurer (delayed, not lost)

**False Approve (pay an invalid claim):**
- Money leaves immediately
- Hard to claw back
- Customer won't complain (they got paid)
- You may never discover the error
- Regulatory exposure if audited
- Direct financial loss

### Real Examples from the Pipeline

**Example 1: EGR/ASR Substring Bug**
- Claim 65288: EGR valve approved
- Should have been denied (exhaust component, not covered under brakes)
- Root cause: 3-letter substring "asr" matched inside "EGR"
- Impact: Overpayment

**Example 2: Timing Belt False Approval**
- Claim 65129: Timing belt (Zahnriemen) approved
- Should have been denied (explicitly excluded by policy)
- Root cause: Category was covered, but specific part was excluded
- Impact: Overpayment

**Example 3: Zero-Payout False Approve**
- Decision said APPROVE but total covered = CHF 0
- Ancillary items (fasteners) had no coverage anchor
- Impact: Logical error, confusing output

### The Asymmetry

- A false reject is a customer service problem. You can fix it.
- A false approve is a financial loss. You can't unfind it.
- Regulators care about false approves. They audit for overpayments, not delays.

---

## Post Structure

### Hook (Line 1-2)
Challenge the obsession with overall accuracy. Name the real metric.

### The Asymmetry (Lines 3-8)
Explain why false approvals are worse than false rejections. Simple language.

### The Evidence (Lines 9-14)
Share specific false approval examples. Concrete, short.

### The Assertion (Final lines)
Strong closing about what to measure.

---

## Key Messages to Convey

1. Overall accuracy hides the direction of errors.

2. False rejects are fixable. False approves are losses.

3. A 95% accurate system with 10% false approves is worse than 90% accurate with 2% false approves.

4. Ask vendors for false approve rate, not just accuracy.

---

## Vocabulary

| Use | Avoid |
|-----|-------|
| "false approve" | "false positive" (ambiguous) |
| "false reject" | "false negative" (ambiguous) |
| "overpayment" | "leakage" (jargon) |
| "money leaves" | "financial exposure" (too formal) |
| "you can fix it" | "reversible" (too clinical) |

---

## What This Post Is NOT

- Not a product pitch
- Not a deep technical dive
- Not fear-mongering
- Not ending with a question or CTA

This post reframes how to think about accuracy. The metric that matters is the one that costs you money.
