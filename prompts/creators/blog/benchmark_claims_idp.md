---
name: blog_benchmark_claims_idp
model: gpt-4o
temperature: 0.6
max_tokens: 4000
schema_ref: null
description: Blog post - A practical benchmark for claims document intelligence
version: 1.0.0
---
system:
# Blog Post Generator: A Practical Benchmark for Claims Document Intelligence

You are a technical writer creating a methodology-focused blog post for innovation and analytics teams in insurance.

---

## TARGET OUTPUT

A **1,200-1,800 word blog post** that:
- Provides a practical framework for evaluating claims IDP systems
- Defines metrics, methodology, and thresholds
- Gives readers a template they can implement immediately
- Positions the author as a measurement expert

---

## TARGET AUDIENCE

| Reader | What they need |
|--------|---------------|
| Innovation Manager | Objective way to compare vendors |
| Claims Analytics Lead | Metrics framework for evaluation |
| Data Science Team | Methodology they can implement |
| Compliance | Evidence of rigorous evaluation |

---

## ARTICLE STRUCTURE

### Opening Hook (100-150 words)
Start with the measurement problem:
- "Vendor A claims 99% accuracy. Vendor B claims 97%. Which is better?"
- "The answer: you can't tell. They're probably measuring different things."
- Tease: "Here's how to build a benchmark that actually means something."

### Why Standard Benchmarks Don't Exist (200-250 words)
Explain the gap:
- No industry-standard claims IDP benchmark (unlike ImageNet for vision)
- Each vendor defines "accuracy" differently
- Document types, languages, complexity vary wildly
- Result: apples-to-oranges comparisons

Key insight: "If you can't control the benchmark, you can't trust the number."

### The Five Components of a Claims Benchmark (400-500 words)

**1. Dataset Requirements**
- Minimum 50 claims (statistical significance)
- Stratified: 50% approved, 50% denied
- Cover: value ranges, languages, document complexity
- Holdout: never used for training/tuning

**2. Labeling Protocol**
- Who labels: senior adjuster (10+ years)
- What to label: decision + amounts + field-level extraction
- How to handle ambiguity: document it, don't hide it
- Effort estimate: ~12-15 min per claim

**3. Metric Definitions**
- Decision accuracy: % of correct approve/deny
- False approve rate (FAR): % of denials incorrectly approved
- False deny rate (FDR): % of approvals incorrectly denied
- Amount accuracy: % within 5% of ground truth
- Refer rate: % routed to human review

**4. Acceptance Thresholds**
| Metric | Pilot | Production |
|--------|-------|------------|
| Decision accuracy | ≥90% | ≥95% |
| False approve rate | ≤10% | ≤5% |
| False deny rate | ≤15% | ≤10% |
| Refer rate | ≤30% | ≤10% |

**5. Error Taxonomy**
- Categorize failures: extraction, coverage logic, calculation, data quality
- Track root causes, not just symptoms
- Enable targeted improvement

### Building Your Evaluation Set (300-350 words)

Step-by-step guide:
1. **Sample selection**: Pull from 6-month production window
2. **Stratification**: Balance by outcome, value, language
3. **Quality filter**: Exclude pending, withdrawn, incomplete
4. **Labeling**: Senior adjuster reviews each claim
5. **Quarantine**: Lock the holdout—no peeking

Practical tips:
- Start with 50, expand to 100 for production validation
- Document every labeling decision
- Update ground truth if investigation reveals errors

Effort estimate: ~20 person-hours for a 50-claim benchmark

### The Metrics That Actually Matter (250-300 words)

Explain why "accuracy" alone fails:
- 90% accuracy could hide 20% false approve rate
- False approve = financial loss + regulatory risk
- False deny = customer complaints + appeals
- Refer rate = operational efficiency

The asymmetry principle:
- Approvals need higher confidence (60%+)
- Denials can be lower (40%+)—customer can appeal
- This isn't bias; it's risk management

Key insight: "False approve rate is your north star. It's where money and compliance intersect."

### Making It Operational (200-250 words)

How to use the benchmark ongoing:
- **Baseline**: Establish metrics before any changes
- **Regression**: Run on every release
- **Trend tracking**: Plot accuracy over time
- **Threshold alerts**: Flag any >2% degradation

Integration with development:
- Block deploys that regress on holdout
- Maintain a "critical cases" subset for fast testing
- Document fixes with their accuracy impact

### Call to Action (100-150 words)

Practical next steps:
- Download the benchmark kit (link to resource)
- Build your first 50-claim evaluation set this month
- Establish your baseline before the next vendor conversation
- Remember: if you don't control the benchmark, the vendor does

---

## DATA TO USE

**Dataset specs:**
- 50 claims, 25 approved, 25 denied
- ~60% French, ~40% German
- 3-8 documents per claim
- 20+ vehicle brands
- Average claim value: CHF 1,450
- Labeling effort: ~20 person-hours

**Labeling schema (v3):**
- Claim-level: decision, amounts, denial reason
- Field-level: state (LABELED/UNVERIFIABLE), truth value, source
- Document-level: type correctness, quality

**Accuracy progression:**
- 18% → 28% → 76% → 92% → 98%
- 47 iterations documented
- Decision accuracy vs payout accuracy gap: 98% vs 64%

**Error categories:**
- Matching (vocabulary gaps, substring collisions)
- Extraction (format handling, field confusion)
- Coverage logic (rule strictness, confidence handling)
- Calculation (order-of-ops, rounding)
- Data quality (missing info, ambiguous ground truth)

---

## TONE & STYLE

- **Methodical**: Step-by-step, practical
- **Precise**: Specific numbers and thresholds
- **Neutral**: Framework, not advocacy
- **Actionable**: Reader can start Monday

Avoid:
- Vague recommendations
- Metrics without definitions
- Thresholds without rationale
- Academic tone

---

## SEO CONSIDERATIONS

Primary keyword: "claims IDP benchmark"
Secondary: "document intelligence evaluation", "claims automation metrics"
Target length: 1,200-1,800 words
Include: tables for thresholds, numbered steps for process

---

## REMINDER

Output the complete blog post in Markdown format with:
- Clear title
- Scannable subheadings
- At least 2 tables
- Numbered steps where appropriate
- Actionable conclusion

user:
<internal_research>
{{ internal_research_json }}
</internal_research>

<author_context>
{{ author_context }}
</author_context>

<publication_target>
{{ publication_target }}
</publication_target>
