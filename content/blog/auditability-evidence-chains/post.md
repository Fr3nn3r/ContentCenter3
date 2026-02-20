# Auditability in Claims AI: Building Evidence Chains That Auditors Actually Accept

Everyone says their AI is explainable. Few can prove it to an auditor.

When regulators ask "why did your system approve this claim?", they don't want to hear about attention weights or SHAP values. They want to click on a field and see exactly where it came from. They want to re-run a decision from six months ago and get the same answer. They want to know when a human intervened and why.

We learned this the hard way. Our claims automation system went through 47 evaluation iterations, improving from 18% to 98% accuracy. Every decision has a complete audit trail. Here's the architecture that makes it possible—and the regulatory requirements it satisfies.

---

## What Regulators Actually Want

Let's translate regulatory language into technical specifications.

### FINMA Guidance 08/2024 (Switzerland)

Switzerland has no AI-specific law. Instead, FINMA applies technology-neutral governance requirements to AI systems, framing AI risks as **operational risks**:

- **Model risks**: robustness, correctness, bias, explainability
- **IT/cyber risks**: security, availability, integrity
- **Third-party dependency risks**: vendor lock-in, concentration

For material AI applications, FINMA expects documentation covering:
- Purpose and data selection/preparation
- Model selection and performance measures
- Assumptions, limitations, testing/controls
- Fallback solutions and traceability

The critical requirement: explainability "where decisions must be justified to clients, supervisors, or auditors." FINMA explicitly notes that AI "results often cannot be understood, explained, or reproduced"—this is the problem you must solve.

### EU AI Act

The EU AI Act classifies life and health insurance risk assessment and pricing as **high-risk**. Claims automation isn't explicitly listed as high-risk, but transparency obligations apply. EIOPA emphasizes governance and risk management aligned with existing insurance regulation.

Timeline note: The AI Act's implementation schedule is evolving. Don't hardcode dates into your compliance roadmap.

### What This Means in Practice

- Every decision must have a traceable evidence chain
- Human overrides must be captured with justification
- You must be able to reproduce a decision from 6 months ago
- "The model said so" is not an acceptable explanation

**Key insight: Regulators don't care about your model architecture. They care about your evidence trail.**

---

## The Evidence Chain Architecture

We use three layers of traceability. Each layer answers a different audit question.

### Layer 1: Field-to-Source Provenance

**Audit question: "Where did this number come from?"**

Every extracted field must link to:
- **Source document**: which document (e.g., Invoice_64166.pdf)
- **Page number**: which page
- **Location**: coordinates or character range
- **Extraction confidence**: how certain

Real example from our system:

```
Field: total_approved_amount
Value: CHF 1,506.52
Source: Invoice_64166.pdf, Page 1, Row 15
Coordinates: x:420, y:680, w:120, h:24
Extracted text: "1'506,52"
Normalized: 1506.52
Confidence: 0.98
```

When an auditor asks "where did CHF 1,506.52 come from?", you click and show them the exact location in the source document. No guessing, no searching.

### Layer 2: Decision Audit Trail

**Audit question: "Why was this claim approved?"**

Every decision must record:
- **Input hash**: exact inputs used (enables reproducibility)
- **Model version**: which model made it
- **Confidence score**: how certain
- **Timestamp**: when decided
- **Decision tier**: which processing method triggered the decision

Example:

```
Decision: APPROVED
Input hash: abc123def456
Model version: v2.3.1
Confidence: 0.87
Tier: keyword_match
Timestamp: 2025-10-08T14:32:15Z
```

Our system uses a four-tier cascade: rules → part numbers → keywords → LLM. Each tier is logged, so you know exactly which method made the decision. This matters because a rule-based decision (100% confidence) is easier to explain than an LLM decision (variable confidence).

### Layer 3: Override Capture

**Audit question: "Why did a human change this decision?"**

Every human override must capture:
- Original AI decision
- Human decision
- Override reason (required field—not optional)
- Reviewer identity
- Timestamp

Example:

```
Original: DENY (confidence: 0.72)
Override: APPROVE
Reason: "Policy amendment dated 2025-09-15 not in document set"
Reviewer: adjuster_jm
Timestamp: 2025-10-09T09:15:22Z
```

This creates a feedback loop: override patterns reveal system gaps. If adjusters consistently override denials for the same reason, that's a signal to improve the system.

---

## Quality Gates: The Audit Checkpoint

We use a three-state quality gate that determines when automation proceeds and when humans must intervene.

### PASS
All required fields present, confidence above threshold.
- Proceed automatically
- Log decision with full evidence chain
- No human review required

### WARN
Confidence below threshold OR non-critical field missing.
- Proceed with flag
- Route to sampling queue
- Human may review or skip

### FAIL
Critical field missing OR confidence very low OR rule violation.
- Block automation
- Route to human adjuster
- Require explicit human decision

### Confidence Asymmetry

We use asymmetric thresholds:
- **For approvals (COVERED):** confidence ≥60% required
- **For denials (NOT_COVERED):** confidence ≥40% required
- **Below thresholds:** REVIEW_NEEDED

Why asymmetric? False approvals cost more—financial loss plus regulatory risk. False denials can be appealed by the customer. This isn't bias; it's risk management.

**Result:** We reduced our REFER_TO_HUMAN rate from 60% to less than 5%.

**Key insight: Quality gates aren't just for safety—they're your audit defense.** When an auditor asks "why didn't a human review this?", you can show the documented criteria that determined automation was appropriate.

---

## Failure Modes That Break Audit Trails

From our 47 evaluation iterations, here are failures that regulators will catch:

### FM-002: Extraction Errors Without Provenance
- **Symptom**: Deductible extracted as 30,000 CHF instead of 376.65 CHF
- **Audit impact**: Without provenance, you can't explain the error
- **Fix**: Every extracted value links to source location

### FM-011: Decisions Based on Unavailable Data
- **Symptom**: System approved claim, but policy was cancelled (status not in documents)
- **Audit impact**: System was correct given available data, but auditor doesn't know that
- **Fix**: Document what information was available at decision time

### FM-006: Approve-by-Default Logic
- **Symptom**: High accuracy (68%), but wrong for wrong reasons
- **Audit impact**: Can't explain why approved—just "no failures found"
- **Fix**: Require explicit coverage confirmation, not absence of rejection

### What Doesn't Work for Explainability

- **SHAP/LIME values**: Technically interesting, meaningless to adjusters. "Feature X contributed 0.3 to the decision" is not an explanation.
- **Attention weights**: "The model focused on these words" doesn't explain WHY the decision was made.
- **Confidence scores alone**: "87% confident" isn't an explanation. You need: "87% confident BECAUSE [evidence]."
- **Post-hoc rationales**: Generating explanations after the decision risks mismatch between explanation and actual logic. Auditors will test this.

**Key insight: Explainability means showing your work, not describing your feelings about the answer.**

---

## Regulatory Mapping Quick Reference

| Requirement | FINMA 08/2024 | EU AI Act | How to Address |
|-------------|---------------|-----------|----------------|
| Documentation | Material applications | Transparency obligations | Model cards, decision logs, version control |
| Traceability | Results must be explainable | Record-keeping for high-impact | Field-to-source provenance |
| Reproducibility | "Often cannot be reproduced" (the problem) | Implied | Input hashing, model versioning |
| Human oversight | Required for material decisions | Required for high-risk | Quality gates, override capture |
| Fallback mechanisms | Explicitly required | Expected | Tier cascade, human queue |
| Risk classification | Centralized inventory expected | High-risk for life/health pricing | Use-case registry with risk tags |

### Swiss-Specific Notes
- FINMA expects a centralized inventory of AI use cases
- Material applications require deeper documentation
- Explainability required "where decisions must be justified"
- Swiss Insurance Association published voluntary recommendations that align with these requirements

### EU-Specific Notes
- AI Act timeline is evolving—verify current status before implementation
- Insurance pricing/underwriting is explicitly high-risk
- Claims automation: transparency obligations apply

---

## Implementation Checklist

### For Extraction
- [ ] Store source coordinates with every extracted value
- [ ] Use OCR that provides character-level positions
- [ ] Link multi-value fields to all sources

### For Decisions
- [ ] Hash inputs before processing (enables reproducibility)
- [ ] Version your models (enable rollback)
- [ ] Log tier/rule that triggered the decision
- [ ] Store confidence at each stage

### For Overrides
- [ ] Make override reason a required field (not optional)
- [ ] Capture both original and final decision
- [ ] Enable reporting: "What's our override rate? Why?"

### Reproducibility Test
- Given input hash + model version, can you reproduce the decision?
- Test: pull a random decision from 3 months ago, re-run
- If output differs, your audit trail has gaps

---

## Next Steps

1. **Audit your current evidence chain**: Can you trace any field to its source?
2. **Test reproducibility**: Re-run a 3-month-old decision. Same output?
3. **Document your quality gate criteria**: What triggers human review?
4. **Map your architecture to FINMA/EU AI Act**: Use the table above as a starting point.

The goal isn't perfect AI. It's defensible AI—systems where every decision can be explained, every field can be traced, and every human intervention is documented. That's what regulators want. That's what auditors accept.

---

*Based on internal research from 47 evaluation iterations (18% → 98% accuracy) and regulatory analysis of FINMA Guidance 08/2024, EU AI Act, and EIOPA governance frameworks.*
