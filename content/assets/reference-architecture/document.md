# Reference Architecture: Traceable Claims AI System

## Executive Summary

This reference architecture describes a traceable Claims AI system designed for regulated European insurance markets. The system combines deterministic rule-based processing with controlled LLM fallback, achieving 98% decision accuracy while maintaining full audit trails required by FINMA and EU AI Act compliance frameworks. Approximately 57% of coverage decisions are resolved through zero-cost deterministic methods before any LLM is invoked.

---

## Architecture Overview

The system processes insurance claims through an eight-stage pipeline designed for auditability at every step:

**1. Document Ingestion**
Claims arrive as multi-document packages (3-8 documents per claim) containing invoices, policy documents, and vehicle reports in German and French. Documents are validated, hashed for integrity, and assigned unique identifiers.

**2. Classification & Routing**
Each document is classified by type (invoice, policy excerpt, workshop estimate) using pattern-based rules with LLM fallback. Classification confidence is logged and documents with uncertain types are flagged for review.

**3. Field Extraction**
Structured data is extracted from each document type: claim numbers, dates, amounts, vehicle identifiers, and line items. Extraction uses format-specific prompts optimized for German/French invoice structures and multi-column layouts.

**4. Quality Gates**
Extracted data passes through validation gates before proceeding. Gates check field completeness, format validity, and cross-document consistency.

**5. Coverage Screening (Tier Cascade)**
Each line item is evaluated against policy coverage using a four-tier cascade that prioritizes deterministic methods before invoking LLM reasoning.

**6. Calculation Engine**
Covered amounts are aggregated, deductibles applied, and reimbursement rates calculated according to policy terms. All calculation steps are logged with source references.

**7. Decision Output**
The system produces a final decision (APPROVED, DENIED, or REVIEW_NEEDED) with supporting justification and amount breakdown.

**8. QA Console & Audit Log**
Every decision is logged with full provenance: input document hashes, extraction confidence, coverage reasoning, calculation steps, and timestamps.

---

## Tier Cascade Detail

The coverage screening uses a four-tier cascade with asymmetric cost and confidence profiles:

| Tier | Method | Confidence | Cost | Use Case |
|------|--------|------------|------|----------|
| 1 | Rule Engine | 100% | $0 | Deterministic pattern matching (consumables, fees) |
| 1.5 | Part Number Lookup | 95% | $0 | Database reference matching against component catalog |
| 2 | Keyword Matcher | 70-90% | $0 | Multilingual vocabulary matching (German/French automotive terms) |
| 3 | LLM Fallback | 40-85% | ~$0.003/item | Semantic understanding for ambiguous items |

### Tier Performance by Decision Type

| Tier | % of COVERED | % of NOT_COVERED | % of REVIEW_NEEDED |
|------|--------------|------------------|-------------------|
| Rule Engine | 5% | 65% | 0% |
| Part Number | 35% | 25% | 5% |
| Keyword Matcher | 25% | 5% | 10% |
| LLM Fallback | 35% | 5% | 85% |

**Key insight**: Rule Engine handles ~65% of NOT_COVERED decisions (consumables, administrative fees). Part Number + Keyword handle ~60% of COVERED decisions. LLM Fallback generates ~85% of REVIEW_NEEDED items due to conservative confidence thresholds. Overall: **57% of items resolved at Tier 1+2 with zero LLM cost**.

---

## Quality Gates

The system implements a three-state quality gate at each pipeline stage:

| State | Condition | Action |
|-------|-----------|--------|
| **PASS** | All required fields present, confidence above threshold | Continue to next stage |
| **WARN** | Minor gaps or edge-case confidence | Proceed with flag for human review |
| **FAIL** | Critical fields missing or confidence below minimum | Block automation, route to human adjuster |

Gates validate:
- Document completeness (required pages present)
- Field extraction confidence (per-field thresholds)
- Cross-document consistency (claim numbers, dates, vehicle identifiers)
- Calculation sanity checks (totals match line items, deductibles within policy limits)

---

## Confidence Asymmetry

The system applies asymmetric confidence thresholds reflecting the risk profile of each decision type:

| Decision | Confidence Threshold | Rationale |
|----------|---------------------|-----------|
| COVERED | >= 60% | High bar for approvals; false positives have direct cost impact |
| NOT_COVERED | >= 40% | Lower bar; customer retains appeal rights |
| REVIEW_NEEDED | Below thresholds | Human adjuster makes final determination |

This asymmetry ensures:
- Conservative approval behavior (reduce false positive payouts)
- Liberal escalation to human review (maintain customer recourse)
- Clear audit trail for threshold-based decisions

---

## Audit Trail & Provenance

Every processing step produces traceable artifacts:

**Document Provenance**
- Input document hash (SHA-256) for integrity verification
- Document classification with confidence score
- Page and character position for each extracted field

**Decision Provenance**
- Input state hash at each pipeline stage
- Model identifier and version for all LLM calls
- Confidence scores and reasoning text
- Timestamp (UTC) for each processing step

**Override Capture**
- Human overrides logged with operator ID
- Justification text required for decision changes
- Before/after state comparison preserved

**Reproducibility Guarantee**
- Given input document hashes and system version, any decision can be reproduced
- All randomness seeds logged for LLM calls
- Configuration state versioned alongside code

---

## Cost Controls

The system implements multiple safeguards against runaway costs:

| Control | Threshold | Action |
|---------|-----------|--------|
| Token budget warning | 40,000 tokens/claim | Log warning, continue processing |
| Token budget hard limit | 60,000 tokens/claim | Fail claim, route to manual review |
| Max line items | 35 items/claim | Reject oversized invoices |
| Concurrent LLM calls | 3 parallel requests | ThreadPoolExecutor cap |
| Retry limits | 3 attempts max | Exponential backoff, then fail |

**Cost Economics**
- Average tokens per claim: 25,000-40,000
- Average LLM cost per claim: $0.10-0.25
- LLM cost per coverage item: ~$0.003
- Tier cascade savings: 57% of items at zero LLM cost

---

## Regulatory Alignment

This architecture addresses key regulatory requirements:

**FINMA Guidance**
- Full documentation of AI decision logic and training data sources
- Explainable outputs with traceable reasoning chains
- Fallback mechanisms for edge cases (REVIEW_NEEDED routing)
- Human oversight at defined escalation points

**EU AI Act**
- Transparency: customers informed when AI assists claim processing
- Human oversight: human-in-loop for final decisions exceeding thresholds
- Technical documentation: architecture, training, and testing artifacts maintained
- Risk management: documented failure modes (14 catalogued) with regression tests

**Swiss Insurance Association**
- Customer appeal rights preserved (asymmetric confidence thresholds)
- Data minimization: only claim-relevant data processed
- Retention policies aligned with regulatory requirements

---

## Diagram Description

The reference architecture diagram should depict:

**Data Flow (Left to Right)**
1. Document package enters at left (3-8 documents)
2. Classification stage with routing arrows by document type
3. Extraction stage with field validation checkpoint
4. Coverage screening showing the four-tier cascade as nested boxes
5. Calculation engine with deductible/rate application
6. Decision output with three possible paths (APPROVED, DENIED, REVIEW_NEEDED)

**Decision Points (Diamond Shapes)**
- Quality gate after extraction (PASS/WARN/FAIL)
- Confidence check after coverage screening (threshold comparison)
- Final decision gate (automated vs. human review)

**Human Touchpoints (Highlighted)**
- REVIEW_NEEDED path branches to human adjuster icon
- Override capability shown at decision output stage
- QA console access at audit log

**Audit Log Connections (Dashed Lines)**
- Every stage connects to central audit log (right side)
- Audit log shows: document hashes, extraction results, coverage decisions, calculations, timestamps
- Replay capability indicated from audit log back to any stage

**Color Coding**
- Green: automated processing (no human intervention required)
- Yellow: warning state (proceeds with flag)
- Red: blocked state (requires human decision)
- Blue: audit/logging infrastructure

---

*Document version: 1.0*
*Generated: 2026-02-06*
*Classification: Internal / Partner Distribution*
