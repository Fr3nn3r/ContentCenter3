# LinkedIn Post Prompt: "Holdout is not optional in regulated claims"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | A - The Accuracy Trap |
| Post Number | 2 of 15 |
| Target Audience | Claims executives |
| Goal | Establish holdout testing as non-negotiable; build credibility |
| CTA | None - end with strong assertion |
| Relationship | Stand alone (no reference to Post 1) |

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

6. **Ending:** Strong assertion. No question. No soft CTA.

---

## Source Data (From Internal Research)

### The 3 Most Compelling Holdout Failure Modes

**1. Causal Exclusion Chains**
- What happened: Turbocharger claim approved by system, denied by human
- Why: Turbo failed because engine failed first. Policy covers turbos. Policy excludes damage caused by engine failure.
- The gap: System evaluates components independently. It doesn't reason about failure chains. Human adjusters do.
- Lesson: Causal inference is beyond component lookup.

**2. Sub-component Interpretation**
- What happened: DPF sensor claim rejected by system, approved by human
- Why: Policy covers "exhaust system" but only lists "catalytic converter" and "oxygen sensor" explicitly.
- The gap: Human adjuster interpreted the sensor as an exhaust sub-component. System matched literally.
- Lesson: Policies use general language. Humans interpret. Systems match.

**3. Missing External Data**
- What happened: Claim denied by system because "policy not valid"
- Why: Policy validity status lives in the insurer's internal system, not in any document the pipeline can access.
- The gap: System can only verify what's in the documents. Humans have access to external systems.
- Lesson: Some decisions require data that isn't in the claim file.

### Why Holdout Matters in Regulated Industries

- Dev set accuracy: 100% (50 claims)
- Holdout accuracy: 76.7% (30 unseen claims)
- The gap: 23.3%

This gap exists because:
- Dev set was curated (even unintentionally)
- Holdout contains patterns never seen during development
- Real production traffic has even more variation

### Regulatory Context (Light Touch)

- Regulators expect you to prove your system works on data it hasn't seen
- "We tested it on our demo set" is not a defensible answer
- Auditability requires evidence of generalization, not memorization

---

## Post Structure

### Hook (Line 1-2)
Make a bold claim about holdout testing. Create urgency.

### The Problem (Lines 3-6)
Explain what happens without holdout. Use simple language.

### The Evidence (Lines 7-14)
Share the 3 failure modes. One paragraph each. Concrete examples.

### The Assertion (Final lines)
End with a strong, memorable statement. No question. No CTA.

---

## Key Messages to Convey

1. Holdout testing is not a nice-to-have. It's the minimum bar.

2. Three specific failure modes prove why dev accuracy lies:
   - Causal chains (turbo/engine)
   - Interpretation gaps (sensor/exhaust)
   - Missing data (policy status)

3. These failures only appear when you test on claims you've never seen.

4. Strong closing: If you skip holdout, you're not testing. You're hoping.

---

## Vocabulary

| Use | Avoid |
|-----|-------|
| "holdout" or "unseen claims" | "validation set" (too technical) |
| "dev set" or "training data" | "test set" (ambiguous) |
| "failure mode" | "edge case" (minimizes severity) |
| "the system" | "the model" (too abstract) |
| "human adjuster" | "SME" or "expert" (jargon) |

---

## What This Post Is NOT

- Not a product pitch
- Not a regulatory scare piece
- Not overly technical
- Not ending with a question or CTA

This post is a gift of clarity: here's why holdout matters, here's what breaks, here's the bottom line.
