# The best claims AI systems use LLMs as little as possible

Everyone building claims automation right now is excited about large language models. Most are using them wrong.

The instinct is understandable: LLMs are general-purpose, they handle messy text, they seem like the answer to everything. So you send every claim through a language model and wait for the magic. Our LLM-only baseline achieved 18% accuracy. Not because LLMs are bad. Because we were asking them to do work they shouldn't be doing.

The system that eventually reached 98% accuracy uses an LLM for less than half of its decisions. The rest is handled by deterministic rules, database lookups, and keyword matching. No tokens, no latency, no black-box explanations. Here's why that architecture works and how to build one.

---

## Why LLM-first doesn't work for claims

"Is the policy expired?" is a date comparison. "Is this part on the exclusion list?" is a lookup. "Does the invoice total match the sum of line items?" is arithmetic. None of these require a language model, and sending them to one introduces problems you don't need.

Cost is the obvious one. Processing 30 line items per claim through an LLM, across thousands of claims, adds up fast. At roughly $0.003 per item, a fully LLM-driven pipeline costs $0.10-0.25 per claim. Multiply by volume and the budget conversation gets uncomfortable.

But cost isn't the real issue. The real issues are auditability and consistency. When a regulator asks why a claim was approved, "the language model thought so" is not an acceptable answer. FINMA's Guidance 08/2024 expects traceability and reproducibility for material decisions. A deterministic rule that checks a date against a threshold produces the same answer every time and can be explained in one sentence. An LLM might give you a different answer on Tuesday than it did on Monday, and explaining either one requires interpreting a probability distribution.

Then there's accuracy. LLMs are genuinely good at understanding language: parsing an unusual component description, interpreting a mechanic's notes in Swiss French, deciding whether "module de commande" falls under the electronics coverage category. They are bad at following rigid rules consistently. Exhaustive list checks, threshold comparisons, arithmetic with rounding, these are places where LLMs fail in ways that are hard to catch because the output looks reasonable even when it's wrong.

LLMs are an incredible tool. They're just not the right tool for every step.

---

## The tier cascade

The architecture that took us from 18% to 98% is a four-tier cascade. Each claim item enters at the top and falls through to the first tier that can handle it.

Tier 1 is a rule engine. Pure deterministic logic: date checks, explicit exclusion matching, format validation. If the rule matches, the system returns a result with 100% confidence. Cost: zero. Speed: instant. Auditability: trivial. In our pipeline, the rule engine handles about 15% of all items and catches 65% of NOT_COVERED decisions. Most of those are consumables and fees that are clearly excluded by policy.

Tier 1.5 is a database lookup. Part numbers matched against a known reference list. If a component's part number is in the coverage database, the system knows it's covered without any interpretation. This handles about 25% of items at 95% confidence, still zero LLM cost.

Tier 2 is keyword matching. A multilingual vocabulary of domain-specific terms: German compound words like *Wasserpumpe* (water pump) and their French equivalents like *Pompe à eau*, component categories, service descriptions. This handles about 17% of items at 70-90% confidence. Building and maintaining this vocabulary is real work. We started with German only and every French claim failed. But once built, it runs for free and produces consistent, auditable results.

Tier 3 is the LLM. It handles whatever tiers 1 through 2 couldn't resolve: unusual descriptions, ambiguous component names, context-dependent decisions where you genuinely need language understanding. About 43% of items end up here, at a cost of roughly $0.003 each.

The cascade logic is simple:

```
For each item:
  If rule engine matches    → return result (100% confidence)
  If part number matches    → return result (95% confidence)
  If keyword matches        → return result (70-90% confidence)
  Else                      → call LLM (variable confidence)
```

The ordering matters. You want the cheapest, most auditable, most deterministic tier to get first crack at every item. The LLM is the fallback, not the default.

---

## The economics

57% of items in our pipeline are resolved without a single LLM call. That changes the cost picture substantially.

| Approach | Cost per claim | Latency per claim | Accuracy |
|---|---|---|---|
| LLM-only | $0.10-0.25 | 15-30 seconds | 18% (baseline) |
| Hybrid cascade | $0.03-0.08 | 3-8 seconds | 98% (after iteration) |

The hybrid approach is roughly 3x cheaper and 4x faster. But the cost and speed gains are secondary. The real win is accuracy.

The LLM-only baseline scored 18% because it was making deterministic decisions non-deterministically. "Is this part covered?" is a lookup, not a judgment call, for most parts. Once we moved those decisions to tiers that handle lookups well, accuracy jumped. Adding 8 coverage categories to the keyword vocabulary alone drove a 34-point improvement, from 28% to 62%, in a single iteration. No model change. Just giving the right tier the right information.

For context on the business case: a manual adjuster spends 15-20 minutes per claim at $35-50/hour, costing $9-17 per claim in labor alone. Even the LLM-heavy approach at $0.25 per claim is 98% cheaper than manual processing. The hybrid approach at $0.05 per claim makes the ROI conversation straightforward.

---

## Confidence asymmetry

Not all items that reach the LLM tier get the same treatment. The confidence threshold depends on the direction of the decision.

For approvals, we require 60% confidence. You're committing money. A false approval is overpayment, coverage leakage, and potential regulatory exposure. The bar should be high.

For denials, we require 40% confidence. A false denial generates a complaint, but the customer can appeal. The system errs toward caution on payouts and toward leniency on rejections.

Anything below the applicable threshold gets routed to a human reviewer. Early in development, 60% of claims were going to human review because the coverage lookup couldn't classify items. After vocabulary expansion and threshold tuning, the refer rate dropped below 5%.

| Decision type | Confidence threshold | Rationale |
|---|---|---|
| Approve (COVERED) | ≥60% | False approval = financial loss |
| Deny (NOT_COVERED) | ≥40% | False denial = customer can appeal |
| Review (below threshold) | Below either | Genuinely ambiguous cases |

This asymmetry isn't bias. It's an explicit acknowledgment that different errors have different costs. A CHF 5,000 false approval and a CHF 200 false denial are not equivalent, and the system shouldn't treat them as if they are.

---

## Building your own tier cascade

If you're designing a claims automation system, here's where to start.

First, inventory your deterministic rules. What decisions are pure logic? Date comparisons, explicit exclusion lists, threshold checks, format validations. These are tier 1 candidates. You probably have more of these than you think. In our case, simple rule matching handles 65% of rejection decisions.

Second, build your domain vocabulary. What terms are specific to your claim types? Parts names, service descriptions, exclusion categories. If you operate in multiple languages, build the vocabulary in all of them from day one. We learned this the hard way: German-only vocabulary meant every French claim failed silently. Start with 100 terms, expand as your error analysis tells you where the gaps are.

Third, define the LLM's scope narrowly. The LLM should only handle what tiers 1 and 2 genuinely can't. If you find the LLM processing more than 50% of items, that's a signal your earlier tiers are under-built, not that you need a better model.

Fourth, set confidence thresholds conservatively. Start high and lower them as you validate with holdout testing. Track false approve rate at every threshold change.

Fifth, log which tier handled every decision, with confidence scores and override reasons when humans disagree. This is your improvement data. Without it, you're iterating blind.

---

## Where to start

Audit your current architecture. If everything goes straight to an LLM, you're overpaying for decisions that don't require language understanding and getting inconsistent results on the ones that don't need to be inconsistent.

Identify your top 10 deterministic rules. Build your first 100-term domain vocabulary. Instrument tier-level metrics so you can see what's being handled where. Then start moving decisions to the right tier.

The goal isn't to avoid LLMs. It's to use them only where they're the right tool, and use something cheaper, faster, and more auditable everywhere else.

---

*Frederic Brunner is co-founder and CTO of True Aim AG. He spent 20+ years in enterprise automation, including time at Zurich Insurance and Guidewire, before co-founding True Aim to build compliance-grade AI for regulated industries.*
