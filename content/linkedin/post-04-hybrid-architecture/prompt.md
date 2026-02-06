# LinkedIn Post Prompt: "LLMs are bad at rules. Rules are bad at language. Combine them."

## Post Metadata

| Field | Value |
|-------|-------|
| Series | B - Hybrid > LLM-first |
| Post Number | 4 of 15 |
| Target Audience | Heads of claims ops, product leaders, engineers |
| Goal | Establish credibility as someone who ships reliable systems |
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

### The Three-Tier Cascade

| Tier | Method | Confidence | Cost | What It Handles |
|------|--------|------------|------|-----------------|
| 1 | Rule Engine | 1.00 (100%) | $0.00 | Deterministic patterns: fees, consumables, known exclusions |
| 2 | Keyword Matcher | 0.70-0.90 | $0.00 | German/French automotive vocabulary, category mapping |
| 3 | LLM Fallback | 0.40-0.85 | ~$0.003/item | Genuinely ambiguous items |

### Tier Distribution (Real Data)

From a sample claim with coverage analysis:
- Rule engine: 14% of items
- Part number lookup: 29% of items
- Keyword matcher: 14% of items
- LLM fallback: 43% of items

Aggregate across 50 claims:
- **Items handled without LLM: ~57%**
- **Items requiring LLM: ~43%**

### Why Each Tier Exists

**Tier 1 (Rules):**
- "ENTSORGUNG" (disposal) = always excluded
- "MOTOROL" (engine oil) = consumable, not covered
- Pattern matching: exact, fast, 100% confidence
- Zero ambiguity, zero cost

**Tier 2 (Keywords):**
- Maps repair terms to component categories
- 30+ categories with German/French synonyms
- "Wasserpumpe" → cooling_system
- "Embrayage" → mechanical_transmission
- Umlaut normalization for fuzzy matching

**Tier 3 (LLM):**
- Handles items keywords don't recognize
- Structured prompt with category list
- Returns category + confidence + reasoning
- Audited with token count and cost

### Why Not Just Use LLM for Everything?

1. **Cost:** LLM calls cost money. Rules cost nothing.
2. **Speed:** Rules are instant. LLM adds latency.
3. **Determinism:** Rules always return the same answer. LLMs can vary.
4. **Auditability:** Rules are explainable. LLM reasoning is probabilistic.
5. **Accuracy:** For rule-based decisions, rules are 100% accurate. LLMs hallucinate.

### Why Not Just Use Rules for Everything?

1. **Vocabulary explosion:** Thousands of part names, multiple languages.
2. **Synonyms:** "Wasserpumpe" = "Pompe à eau" = "Water pump"
3. **Novel items:** New parts, new phrasing, new vendors.
4. **Interpretation:** Some items genuinely need reasoning.

### The Insight

The sweet spot is a cascade:
- Rules handle what rules handle well (deterministic, known patterns)
- Keywords handle what keywords handle well (vocabulary, categories)
- LLM handles what only LLM can handle (ambiguity, reasoning)

Each tier has a job. No tier tries to do everything.

---

## Post Structure

### Hook (Line 1-2)
State the paradox: LLMs are bad at X. Rules are bad at Y.

### The Problem (Lines 3-6)
Explain why LLM-only fails. Explain why rules-only fails.

### The Solution (Lines 7-12)
Introduce the three-tier cascade. One paragraph per tier.

### The Numbers (Lines 13-15)
Share the tier distribution. 57% without LLM.

### The Assertion (Final lines)
Strong closing about combining strengths.

---

## Key Messages to Convey

1. LLM-only approaches are expensive, slow, and non-deterministic.

2. Rules-only approaches can't handle vocabulary and language variation.

3. The hybrid approach uses each tool where it's strongest.

4. 57% of items never touch the LLM. That's cost savings and reliability.

5. This is engineering, not prompting.

---

## Vocabulary

| Use | Avoid |
|-----|-------|
| "rules" | "regex" (too technical) |
| "keywords" | "NLP" (too academic) |
| "LLM" | "AI" (too vague) |
| "cascade" | "pipeline" (overused) |
| "tier" | "layer" (okay but tier is clearer) |
| "handles" | "processes" (too clinical) |

---

## What This Post Is NOT

- Not a product pitch
- Not a deep technical tutorial
- Not dismissing LLMs
- Not ending with a question or CTA

This post shows you think architecturally. You use the right tool for the job.
