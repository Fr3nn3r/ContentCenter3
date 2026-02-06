# LinkedIn Post Drafts: "LLMs are bad at rules. Rules are bad at language."

## Post Metadata

| Field | Value |
|-------|-------|
| Series | B - Hybrid > LLM-first |
| Post Number | 4 of 15 |
| Target Audience | Heads of claims ops, product leaders |
| Voice | Teacher mode |
| Ending | Strong assertion, no CTA |

---

# Version A: "The Three-Tier Truth"

LLMs are bad at rules.

Rules are bad at language.

Combine them.

We built a claims automation system that processes vehicle warranty claims. Cost estimates with 30 line items. German, French, Italian. Coverage decisions for every part.

Our first approach: send everything to the LLM.

Result: slow, expensive, inconsistent. The LLM hallucinated part categories. It invented coverage rules. It gave different answers on retries.

Our second approach: rules for everything.

Result: brittle. We couldn't anticipate every part name. "Wasserpumpe" is "Pompe à eau" is "Water pump." One rule per synonym? Impossible.

Our third approach: a cascade.

**Tier 1: Rules.** Disposal fees, consumables, known exclusions. Pattern matching. 100% confidence. Zero cost.

**Tier 2: Keywords.** Maps repair terms to component categories. German and French synonyms. 30+ categories. Fast and cheap.

**Tier 3: LLM.** Only for items the keywords don't recognize. Structured prompt. Audited output.

The result: 57% of items never touch the LLM.

That's 57% with zero LLM cost, zero latency, and 100% determinism.

The LLM handles what only the LLM can handle.

The rules handle what rules handle better.

Use each tool where it's strongest. That's engineering.

---

**Word count:** 203
**Reading level:** Grade 5

---

# Version B: "57% Never Touch the LLM"

57% of our coverage decisions never touch the LLM.

That's not a bug. That's the design.

We built a claims automation system for vehicle warranties. Every line item needs a coverage decision. Is this part covered by the policy? Yes or no.

You could send every item to an LLM. Many people do.

Here's the problem.

LLMs are slow. LLMs cost money. LLMs give different answers on different days. LLMs hallucinate categories that don't exist.

For deterministic decisions, LLMs are the wrong tool.

So we built a cascade.

**First tier: rules.** If the item says "ENTSORGUNG" (disposal), it's excluded. If it says "MOTOROL" (engine oil), it's a consumable. Pattern matching. Instant. Free. Correct.

**Second tier: keywords.** "Wasserpumpe" maps to cooling system. "Embrayage" maps to transmission. We built a vocabulary. German. French. 30 categories.

**Third tier: LLM.** Only for items the rules and keywords don't catch. The genuinely ambiguous ones.

The LLM handles 43% of items. The items that actually need reasoning.

The other 57% get answered instantly, for free, with perfect consistency.

Don't send everything to the LLM.

Send what belongs there.

---

**Word count:** 199
**Reading level:** Grade 5

---

# Version C: "The Right Tool for Each Job"

Every tool has a job.

The problem is when you use one tool for everything.

LLMs are powerful. They understand language. They reason about ambiguity. They handle edge cases.

But LLMs are bad at rules.

Ask an LLM if "MOTOROL" is covered by a warranty, and it might say yes. It sounds like a motor part.

It's engine oil. A consumable. Never covered.

Rules get this right every time. Zero cost. Zero latency.

But rules are bad at language.

"Wasserpumpe" and "Pompe à eau" are the same thing. One is German, one is French. A rule that matches one will miss the other.

Keywords get this right. Map synonyms to categories. Handle the vocabulary problem.

We built a three-tier cascade for claims coverage:

**Tier 1:** Rules for known patterns. Instant and free.

**Tier 2:** Keywords for vocabulary. Maps terms to categories.

**Tier 3:** LLM for ambiguity. Handles what rules and keywords can't.

57% of items resolve before the LLM. 43% go to the LLM.

The LLM does what only the LLM can do.

Everything else takes the fast path.

Use each tool where it's strongest.

That's how you build systems that work.

---

**Word count:** 206
**Reading level:** Grade 5

---

# Recommendation

| Version | Strength | Best For |
|---------|----------|----------|
| **Version A** | "Combine them" hook is punchy. Shows the iteration journey (first, second, third approach). | Storytelling audience |
| **Version B** | Leads with the number (57%). Data-forward. Direct structure. | Analytical/ops audience |
| **Version C** | "Every tool has a job" is a universal principle. Explains the WHY behind each tier. | Technical/product leaders |

**My pick:** Version A. The three-attempt story (LLM-only → rules-only → hybrid) creates narrative tension. The reader follows your thinking. The ending ("That's engineering") is strong and memorable.
