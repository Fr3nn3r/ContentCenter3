# Build vs Buy: What to Demand from IDP Vendors

*A practical evaluation framework for insurance teams evaluating claims automation solutions*

---

## The Wrong Question

"Should we build or buy our claims AI?"

This is the wrong question. Vendors will show you polished demos. Your developers will promise they can "just use GPT-4." Neither perspective captures reality.

The right question: **What do you need to be true for this to work in production, and who can actually make it true?**

We've worked through 47 evaluation iterations on a claims automation pipeline, watching accuracy climb from 18% to 98%. Along the way, we documented every failure mode, every false assumption, and every hard-won lesson. Here's how to evaluate claims AI vendors without getting fooled by demos.

---

## When to Build

Build is a capability investment, not a cost savings. Choose it for strategic reasons, not fear of vendors.

### Build Makes Sense When:

- **Your policy logic is genuinely unique.** If your coverage rules can't be configured in a vendor product, you'll fight their system forever.
- **You have ML engineering capacity—and retention.** One departing engineer shouldn't cripple your system.
- **Claims processing is your competitive advantage.** Some insurers differentiate on claims speed. Most don't.
- **Regulatory requirements demand full control.** Swiss and EU data residency, audit trails, explainability—some regulators want everything in-house.
- **You're prepared for 12-18 months before production.** That's realistic. Our 47 iterations took 2 months of focused work.

### Build Traps to Avoid:

**"We'll just use GPT-4."** You'll hit the same accuracy ceiling everyone else does. Our baseline LLM-only approach achieved 18% accuracy. Not 80%. Not 60%. Eighteen percent. The domain knowledge, language handling, and edge case coverage took 47 iterations to build.

**"Our developers can figure it out."** Claims domain is deep. German compound words like *Abgasrückführungsventil* (exhaust gas recirculation valve) and French equivalents (*Vanne EGR*) require automotive vocabulary that doesn't come from Stack Overflow.

**"We don't want vendor lock-in."** You'll trade it for internal lock-in—dependency on engineers who understand your bespoke system.

### The Real Cost of Build:

- 2-4 ML engineers for 12+ months
- Domain expert time for labeling and validation (our 50-claim ground truth took ~20 person-hours)
- Ongoing maintenance: models drift, document formats change, new vehicle types appear
- Opportunity cost of not shipping sooner

---

## When to Buy

Buy is a speed-to-market trade-off. Choose it because you value time, not because you think it's "easier."

### Buy Makes Sense When:

- **You need production results in 3-6 months.** Vendors have solved problems you haven't encountered yet.
- **You don't have (or want to build) ML capacity.** Hiring and retaining ML engineers is hard.
- **Your claim types are relatively standard.** Motor, property, health—vendors have seen these before.
- **You want IT focused on integration, not model building.** Your competitive advantage is probably not in AI research.

### Buy Traps to Avoid:

**"They showed a great demo."** Demo data is curated. Our system looked great on German documents until we ran French claims—and discovered our keyword vocabulary was German-only. All 25 approved claims were wrongly rejected. Sixty percent went to human review.

**"They said 99% accuracy."** Ask: accuracy on what? Their test set or your documents? Our 98% accuracy came with 36% payout accuracy—correct decisions, wrong dollar amounts. Decision accuracy ≠ business accuracy.

**"It's plug and play."** Integration is always harder than promised. Document formats vary. Field names differ. Your policy structure has quirks.

### The Real Cost of Buy:

- License fees (per claim, per document, or platform)
- Integration effort (typically 3-6 months, not 3-6 weeks)
- Ongoing optimization (you'll still need to tune)
- Vendor dependency (what if they pivot, fail, or get acquired?)

---

## The Vendor Evaluation Framework

A systematic approach to comparing vendors. Weight categories based on your priorities.

### Category 1: Accuracy & Evaluation (30% Weight)

| Question | What You're Looking For |
|----------|------------------------|
| What's your holdout accuracy? | Specific %, methodology explained |
| What's your false approve rate? | Tracked separately, <5% |
| Can you show error categories? | Taxonomy exists, improvement tracked |
| How many iterations to reach current accuracy? | Shows discipline, not luck |

**Red flags:**
- "Our accuracy is 99%" without explaining holdout methodology
- "We don't track false approve separately" (most dangerous error type)
- "We can't share error categories" (they haven't categorized them)

Our experience: We tracked 14 distinct failure modes across matching, extraction, coverage logic, and calculation. Real systems have failure taxonomies.

### Category 2: Auditability (25% Weight)

| Question | What You're Looking For |
|----------|------------------------|
| Can I trace any field to its source document? | Page and character level |
| Do you log model version and confidence? | Complete audit trail |
| Can you reproduce a 6-month-old decision? | Full reproducibility |
| How do you capture human overrides? | With justification required |

**Red flags:**
- "We provide confidence scores" without document provenance
- "We can't guarantee reproducibility"
- "Overrides aren't tracked"

For Swiss and EU regulated workflows, auditability isn't negotiable.

### Category 3: Architecture (20% Weight)

| Question | What You're Looking For |
|----------|------------------------|
| What % is deterministic vs ML? | Higher deterministic = lower risk |
| What are your confidence thresholds? | Asymmetric, configurable |
| How do you detect distribution shift? | Monitoring in place |
| What's your human-in-loop workflow? | Full QA console |

**Red flags:**
- "Everything goes through our AI" (no guardrails)
- "Thresholds are optimized automatically" (you lose control)
- "Human review is rarely needed" (overconfidence in automation)

Our architecture: 57% of items handled by deterministic rules and keyword matching (zero LLM cost). LLM fallback only for the remaining 43%. Higher deterministic percentage = lower cost and higher explainability.

### Category 4: Cost & Operations (15% Weight)

| Question | What You're Looking For |
|----------|------------------------|
| What's your cost per claim? | Clear breakdown, predictable scaling |
| What cost controls exist? | Token limits, circuit breakers |
| What's your processing time SLA? | P50, P95, P99 latencies |
| What languages do you support? | Native handling, not translation |

Our economics: ~$0.15 LLM cost per claim. Manual adjuster: $9-17 per claim. But only with proper tier cascading—pure LLM approaches cost 10x more.

### Category 5: Risk & Safety (10% Weight)

| Question | What You're Looking For |
|----------|------------------------|
| Can you show documented failure modes? | Catalog with mitigations |
| How do you prevent regression? | Automated testing |
| What's your fallback when uncertain? | Graceful degradation to human |
| Where is data processed? | EU/Swiss residency options |

---

## The Demo Checklist

What to demand when vendors present.

### Before the Demo:

- Send 10-20 of YOUR claims (not their sample data)
- Include edge cases: multilingual documents, poor scan quality, complex multi-page invoices
- Define what success looks like for your use case

### During the Demo:

- [ ] Run on YOUR documents, not their prepared samples
- [ ] Ask to see a failure and how the system handles it
- [ ] Click through to field-level provenance
- [ ] Request the confidence score on each decision
- [ ] Ask them to explain one decision as if to a regulator
- [ ] Introduce a document format they haven't seen

### After the Demo:

- [ ] Compare claimed accuracy to your sample results
- [ ] Count the "we'll need to tune that" responses
- [ ] Evaluate: could your team use this console daily?
- [ ] Check: were your edge cases handled or deferred?

### The 5-Minute Stress Test:

Pick your weirdest claim. A German compound word like *Zylinderkopfdichtung* (cylinder head gasket) with a French invoice format and a borderline coverage decision. If they can't process it live, their "99% accuracy" doesn't apply to your reality.

---

## Scoring and Comparison

How to compare vendors objectively.

| Category | Weight | Vendor A | Vendor B | Vendor C |
|----------|--------|----------|----------|----------|
| Accuracy & Evaluation | 30% | __/12 | __/12 | __/12 |
| Auditability | 25% | __/12 | __/12 | __/12 |
| Architecture | 20% | __/12 | __/12 | __/12 |
| Cost & Operations | 15% | __/12 | __/12 | __/12 |
| Risk & Safety | 10% | __/12 | __/12 | __/12 |
| **Weighted Total** | 100% | __% | __% | __% |

**Minimum thresholds:**
- Accuracy & Evaluation: ≥60% of maximum score
- Auditability: ≥70% of maximum (non-negotiable for regulated)
- No critical questions scored 0

---

## The Hybrid Path

Consider the middle ground.

**Build some, buy some:**
- **Buy:** Document extraction, OCR, classification—vendors are good at generic document understanding
- **Build:** Policy-specific business rules, coverage logic—you're better at your specific domain
- **Own:** Evaluation framework, ground truth, quality monitoring—you maintain control of the decision layer

### Why This Works:

- Vendors handle the commodity parts (document understanding)
- You handle the differentiated parts (policy logic)
- You can swap vendors without rewriting rules
- You maintain audit control over final decisions

**Implementation:**
1. Vendor handles extraction → structured data out
2. Your rules engine handles coverage logic
3. Your calculation engine handles payout math
4. Your QA console handles human review

The best outcomes often come from buying the commodity parts and building the differentiated parts.

---

## Next Steps

1. **Define must-haves vs nice-to-haves.** Auditability is non-negotiable. Automatic optimization is not.
2. **Prepare your demo claim set.** Twenty claims, including your edge cases and multilingual documents.
3. **Build your scorecard before the first vendor call.** Don't let demos anchor your evaluation criteria.
4. **Decide: what do you want to own long-term?** The decision layer? The extraction layer? The whole stack?

The goal isn't to avoid vendors or avoid building. It's to make an informed decision based on your specific situation, timeline, and capabilities.

---

*True Aim AG builds auditable AI systems for Swiss and EU regulated markets. We've learned these lessons the hard way—47 iterations worth.*
