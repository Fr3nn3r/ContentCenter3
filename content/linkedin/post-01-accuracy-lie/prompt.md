# LinkedIn Post Prompt: "98% accuracy is often a lie"

## Post Metadata

| Field | Value |
|-------|-------|
| Series | A - The Accuracy Trap |
| Post Number | 1 of 15 |
| Target Audience | Claims executives, Head of Claims, Transformation leads |
| Goal | Establish credibility through honesty; trigger "can you review ours?" inbound |
| CTA | Soft (value-first, no hard sell) |

---

## Writing Guidelines

1. **Confidence:** Speak in absolutes. No "maybe," "I think," or "perhaps." You are a leader with conviction.

2. **Readability:**
   - Write to a 5th grader. Use simple metaphors. Use clear language.
   - Press "Enter" after every 1-3 sentences. No walls of text.
   - Do not use dashes ("—") for rhythm.
   - Use Active Voice only.

3. **Voice:** Teacher mode. "Here's what I learned building this system."

4. **Tone:** Direct but not arrogant. You share scars, not trophies.

5. **Length:** 150-250 words. Scannable in 30 seconds.

---

## Source Data (From Internal Research)

### Accuracy Progression

| Stage | Accuracy | What Happened |
|-------|----------|---------------|
| Baseline (LLM-only) | 18% | Sent documents to GPT-4o, asked for decision |
| After screening pipeline | 76% | Added 11 deterministic checks |
| After keyword matching | 94% | Added German/French vocabulary |
| Dev set final | 100% | 50/50 decisions correct |
| **Holdout set** | **96%** | 48/50 on unseen claims |

### The Gap That Matters

- Dev set: 100% accuracy (50 claims the system trained against)
- Holdout set: 96% accuracy (50 claims never seen during development)
- This 4% gap reveals overfitting to known patterns

### Why Holdout Breaks

From the failure catalog:
- Causal exclusion clauses (turbo failed because engine failed first)
- Sub-component interpretation gaps (DPF sensor vs "exhaust system")
- Missing documents (policy status not in available files)
- Vocabulary gaps (French terms not in German-trained matcher)

### Key Insight

The 100% dev accuracy was real. The system solved those 50 claims perfectly.

But those 50 claims did not represent the full distribution of real-world edge cases.

The holdout revealed failure modes the dev set never tested.

---

## Post Structure

### Hook (Line 1-2)
State the uncomfortable truth. Make claims executives stop scrolling.

Pattern: "[Impressive stat] is [negative truth]"

### The Setup (Lines 3-6)
Explain why this happens. Use simple language.

What is a dev set? What is a holdout set? Why do they differ?

### The Evidence (Lines 7-10)
Share your specific numbers. Be concrete.

100% on dev. 96% on holdout. What broke.

### The Lesson (Lines 11-14)
What should claims executives demand from vendors?

What question exposes the truth?

### Soft CTA (Final line)
Invite engagement without selling.

Pattern: Question that invites comments or DMs.

---

## Key Messages to Convey

1. High accuracy on a demo set means nothing without holdout testing.

2. The gap between dev and holdout reveals true generalization.

3. Every vendor shows you their best claims. Ask for the ones they hide.

4. You learned this by building a system that hit 100% on dev and discovered the hard way that production is different.

---

## Vocabulary to Use

| Use | Avoid |
|-----|-------|
| "dev set" or "training data" | "test set" (ambiguous) |
| "holdout" or "unseen claims" | "validation" (too technical) |
| "broke" or "failed" | "underperformed" (weak) |
| "I learned" | "We found" (impersonal) |
| "Your vendor" | "Vendors" (too general) |

---

## What This Post Is NOT

- Not a product pitch
- Not a humble brag
- Not an attack on competitors
- Not a technical deep-dive

This post is a gift of hard-won knowledge to people evaluating AI systems.

---

## Example Draft (For Reference Only - Rewrite in Your Voice)

```
98% accuracy means nothing.

I learned this the hard way.

We built a claims automation system for a Swiss insurer. Vehicle warranty claims. 5 documents per claim. 3 languages. 30 line items per cost estimate.

After 47 iterations, we hit 100% accuracy on our evaluation set.

50 claims. 50 correct decisions.

We celebrated.

Then we ran a holdout test. 50 claims the system had never seen.

Result: 96%.

Four claims broke.

One had a causal exclusion. The turbo failed because the engine failed first. Policy covers turbos. Policy does not cover engine damage. The system approved it. Wrong.

One had a sub-component the policy didn't list explicitly. The system rejected it. The human adjuster approved it. They interpreted "exhaust system" to include the sensor.

The dev set was too clean. The holdout exposed reality.

Here's what I tell every claims exec now:

Ask your vendor for holdout accuracy. Not demo accuracy.

If they can't show you performance on claims they've never seen, they don't have a system. They have a demo.

What accuracy numbers are you seeing from vendors?
```

---

## Visual Suggestion

**Two-bar chart:**
- Bar 1: "Dev Set: 100%"
- Bar 2: "Holdout: 96%"
- Caption: "The gap that matters"

Simple. Clean. One message.

---

## Post-Publication Tracking

| Metric | Target |
|--------|--------|
| Impressions | 5,000+ |
| Engagement rate | 3%+ |
| Comments | 10+ |
| DMs | 2-3 "can you review our pilot?" |

---

## Next Post in Series

Post 2: "Holdout is not optional in regulated claims"

Builds on this post. Goes deeper into why distribution shift happens and what specific failure modes to test for.
