# Claims IDP Benchmark Kit
## Motor Warranty Claims Evaluation Framework

**Version:** 1.0.0
**Target Domain:** Motor warranty claims (NSA/extended vehicle warranty)
**Regulatory Scope:** Switzerland + EU
**Date:** 2026-02-06

---

## Component 1: Data Requirements Specification

### 1.1 Minimum Dataset Size

| Evaluation Type | Minimum Claims | Rationale |
|----------------|----------------|-----------|
| Initial pilot | 50 | Statistical significance for binary decisions; matches proven internal methodology |
| Production validation | 100 | Detect 5% accuracy differences at 95% confidence |
| Regression testing | 25 | Fast feedback on known failure modes (14 documented failure modes require coverage) |

**Internal validation:** The 50-claim evaluation set achieved 98% decision accuracy over 47 iterations, confirming this as a viable minimum for motor warranty evaluation.

### 1.2 Stratification Requirements

| Dimension | Requirement | Why it matters | Internal benchmark |
|-----------|-------------|----------------|-------------------|
| Decision outcome | 50% approved, 50% denied | Prevents class imbalance bias | 25/25 split validated |
| Claim value | Low (<500 CHF), Medium (500-2000), High (>2000) | High-value errors cost more | Avg CHF 1,450 |
| Language | Proportional to production mix | DE/FR vocabulary gaps caused 18%->28% accuracy jump | ~60% FR, ~40% DE |
| Document complexity | 3-8 documents per claim | Complexity affects extraction | Validated range |
| Vehicle brand | 20+ manufacturers represented | Brand-specific document formats | Ford, VW, Mercedes, BMW, etc. |
| Date range | Span 3-6 months minimum | Captures seasonal/policy variation | 2025-10 to 2026-01 |

### 1.3 Holdout Protocol

```
CRITICAL: The holdout set must NEVER be used for:
- Prompt tuning
- Keyword vocabulary expansion
- Threshold calibration (60%/40% confidence thresholds)
- Error analysis that leads to fixes
- Coverage category expansion

Once a claim is in the holdout set, it stays there.
Contaminated holdout = meaningless accuracy numbers.

INTERNAL LESSON: Dev set achieved 100% (50/50); holdout showed 96% (48/50).
This 4-point gap is normal and expected. Report holdout numbers only.
```

### 1.4 Motor Warranty Data Quality Checklist

Before labeling, verify:
- [ ] All documents are readable (not corrupted/blank)
- [ ] Claim has definitive outcome (not pending/withdrawn)
- [ ] Policy/warranty documents available (coverage terms, deductible, reimbursement rate)
- [ ] Invoice/estimate from authorized garage present
- [ ] Vehicle identification consistent across documents (VIN, make/model)
- [ ] Service date and mileage extractable
- [ ] Outcome is verifiable from documents alone (not external policy status)
- [ ] No duplicate claims in the set

**Detectability principle:** If policy validity cannot be determined from documents (e.g., policy cancelled in external system), mark as UNVERIFIABLE rather than labeling based on external knowledge.

---

## Component 2: Labeling Guide

### 2.1 Labeler Qualifications

| Role | Minimum Qualification | Motor warranty specifics |
|------|----------------------|-------------------------|
| Primary labeler | Senior claims adjuster, 10+ years experience | Must know NSA/extended warranty coverage categories |
| Secondary reviewer | Engineering team | Calculation verification (VAT, deductible, reimbursement rates) |
| Reconciliation | Domain expert | Edge cases: borderline components, coverage interpretation |

### 2.2 Labeling Schema (v3) — Motor Warranty

**Claim-Level Labels:**
```yaml
claim_id: string
decision_truth: APPROVED | DENIED
language: de | fr
claim_date: YYYY-MM-DD
guarantee_number: string
vehicle_info: string (make/model/year)
vehicle_mileage_km: integer
garage_name: string

# Financial labels (for approved claims)
parts_approved: decimal (CHF)
labor_approved: decimal (CHF)
total_material_labor: decimal (CHF)
vat_rate_pct: decimal (typically 8.1% for CH)
deductible: decimal (CHF)
reimbursement_rate_pct: decimal (40%, 60%, 80%, 100% based on mileage)
total_approved_amount: decimal (CHF)

# Denial labels (for denied claims)
denial_reason: string
denial_category: policy_expired | coverage_excluded | service_non_compliance |
                 shop_not_authorized | fraud_suspected | other
```

**Line Item Labels (per invoice item):**
```yaml
line_item_labels:
  - item_description: string
    item_amount: decimal
    coverage_truth: COVERED | NOT_COVERED | PARTIALLY_COVERED
    coverage_category: engine | transmission | electrical | cooling | brakes |
                       steering | suspension | axle_drive | air_conditioning |
                       turbo | fuel_system | electronics | comfort | CONSUMABLE | FEE
    coverage_rationale: string (why covered/not covered)
```

**Document-Level Labels:**
```yaml
doc_labels:
  doc_type_correct: boolean
  doc_type_truth: invoice | estimate | policy | decision_letter | service_record
  doc_quality: good | degraded | poor
  doc_language: de | fr
```

### 2.3 Coverage Category Reference (13 Categories)

| Category | German Keywords | French Keywords | Covered Examples |
|----------|-----------------|-----------------|------------------|
| engine | Motor, Zylinder, Kolben, Ventil | Moteur, Cylindre, Piston, Soupape | Cylinder head, pistons, valves |
| transmission | Getriebe, Kupplung, Schaltung | Boite, Embrayage, Transmission | Gearbox, clutch, syncros |
| electrical | Lichtmaschine, Starter, Zundung | Alternateur, Demarreur, Allumage | Alternator, starter motor |
| cooling | Wasserpumpe, Kuhler, Thermostat | Pompe a eau, Radiateur | Water pump, radiator |
| brakes | Bremse, ABS, ASR | Frein, ABS | ABS module, brake booster |
| steering | Lenkung, Servolenkung | Direction, Servo | Power steering pump |
| suspension | Stossdampfer, Federung | Amortisseur, Suspension | Shock absorbers |
| axle_drive | Antrieb, Differential, Achse | Transmission, Differentiel | Differential, CV joints |
| air_conditioning | Klimaanlage, Kompressor | Climatisation, Compresseur | AC compressor |
| turbo | Turbolader, Ladeluftkuhler | Turbo, Intercooler | Turbocharger |
| fuel_system | Kraftstoff, Einspritzung, Pumpe | Carburant, Injection, Pompe | Fuel pump, injectors |
| electronics | Steuergerat, Sensor, Modul | Calculateur, Capteur, Module | ECU, sensors |
| comfort | Fensterheber, Spiegel | Leve-vitre, Retroviseur | Power windows |

**Exclusions (NOT_COVERED):**
- Consumables: filters, oils, brake pads, wipers, bulbs
- Wear items: timing belts (Zahnriemen/Courroie de distribution), clutch discs
- Fees: diagnostic fees, disposal fees, administrative charges
- Labor-only items without covered parts

### 2.4 Labeling Decision Tree

```
For each motor warranty claim:

1. Can the correct decision be determined from available documents?
   NO  -> Mark as UNVERIFIABLE, document reason, exclude from accuracy calc
         (e.g., "policy status not in documents")
   YES -> Continue

2. Is the vehicle within warranty period and mileage limits?
   NO  -> Decision = DENIED, denial_category = policy_expired
   YES -> Continue

3. Is the repair shop authorized?
   NO  -> Decision = DENIED, denial_category = shop_not_authorized
   YES -> Continue

4. For each line item on invoice:
   a. Is the component in a covered category? (13 categories)
   b. Is it explicitly excluded? (timing belt, consumables)
   c. Apply coverage rules -> COVERED / NOT_COVERED / PARTIALLY_COVERED

5. Calculate approved amount:
   a. Sum covered parts + labor
   b. Add VAT (8.1% for CH)
   c. Apply reimbursement rate (based on mileage tier)
   d. Subtract deductible

6. If total_covered > 0: Decision = APPROVED with calculated amount
   If total_covered = 0: Decision = DENIED, denial_category = coverage_excluded

7. For ambiguous cases:
   -> Document the ambiguity
   -> Apply the "reasonable adjuster" standard
   -> Flag for reconciliation review
```

### 2.5 Labeling Effort Estimates

| Task | Time per Claim | Notes |
|------|----------------|-------|
| Initial review | 5-7 min | Read documents, determine decision |
| Line item labeling | 4-6 min | Coverage for each invoice item (avg 7-15 items) |
| Calculation verification | 2-3 min | VAT, deductible, reimbursement rate |
| Quality check | 1-2 min | Verify consistency, flag ambiguities |
| **Total** | **12-15 min** | Per claim average |

**Effort for evaluation sets:**
- 50-claim pilot: ~12-15 person-hours
- 100-claim production validation: ~25-30 person-hours
- Engineering review: ~5-10 hours additional

### 2.6 Ground Truth Principles

```
PRINCIPLE 1: Label what the system COULD know
Ground truth represents the correct output given available documents,
not what the original adjuster decided with external system data.

EXAMPLE: Claim 64980 was originally labeled DENIED ("policy invalid").
Updated to APPROVED because policy validity was not detectable from documents.

PRINCIPLE 2: Document ambiguity, don't hide it
If reasonable adjusters could disagree on a line item, flag it.
~40% of payout mismatches are legitimate interpretation differences.

PRINCIPLE 3: Separate decision accuracy from amount accuracy
Decision (APPROVED/DENIED) and payout amount are distinct metrics.
98% decision accuracy with 64% amount accuracy is a valid state.

PRINCIPLE 4: Update ground truth when investigation reveals errors
Document all GT changes with rationale and timestamp.
```

---

## Component 3: Metrics Definitions

### 3.1 Primary Metrics

**Decision Accuracy**
```
Definition: % of claims where system decision matches ground truth
Formula: (Correct Decisions) / (Total Evaluated Claims) x 100

Targets by phase:
- Pilot (shadow mode): >=85%
- Human-in-loop: >=90%
- Limited auto-execute: >=95%
- Full production: >=95%

Internal benchmark: 98% achieved (49/50 claims)
```

**False Approve Rate (FAR)**
```
Definition: % of ground-truth DENIED claims that system APPROVED
Formula: (False Approves) / (Total GT Denied) x 100

Target: <=5% for production
Why critical: False approves = overpayment + regulatory exposure

Internal progression: 44% (iteration #13) -> 8% (iteration #19) -> 2% (current)
```

**False Deny Rate (FDR)**
```
Definition: % of ground-truth APPROVED claims that system DENIED
Formula: (False Denies) / (Total GT Approved) x 100

Target: <=10% for production
Why critical: False denies = customer complaints + appeals

Common causes (from failure catalog):
- German-only vocabulary (FM-001)
- Exhaustive list interpretation (FM-003)
- Service compliance hard rejection (FM-004)
```

**Refer Rate**
```
Definition: % of claims routed to human instead of auto-decision
Formula: (REFER decisions) / (Total Claims) x 100

Target: <=10% for operational efficiency
Why critical: High refer rate = no automation benefit

Internal progression: 60% (iteration #1) -> <5% (current)
Root cause of early high rate: vocabulary gaps, authorization pattern matching failures
```

### 3.2 Secondary Metrics

**Amount Accuracy (for approved claims)**
```
Definition: % of approved claims where payout is within tolerance of ground truth
Formula: (Claims within tolerance) / (Total Correct Approvals) x 100

Tolerance bands:
- Exact: within 1% of ground truth
- Acceptable: within 5% of ground truth
- Review needed: within 15% of ground truth
- Failure: >15% variance

Target: >=80% within 5% tolerance
Internal benchmark: 64% within 5% (18/50 claims had amount mismatch)

Amount mismatch root causes:
- Line item coverage disagreement: 6 claims (borderline components)
- Reimbursement rate interpretation: 4 claims (mileage tier boundaries)
- Deductible calculation: 3 claims (VAT before/after)
- Extraction errors: 5 claims (dual-column formats, missing labor)
```

**Extraction Accuracy (per field)**
```
Definition: % of fields correctly extracted from documents
Formula: (Correct Extractions) / (Total Labeled Fields) x 100

Critical fields for motor warranty:
- claim_number: >=98% target
- vehicle_mileage: >=95% target
- service_date: >=95% target
- line_item_amounts: >=95% target
- deductible: >=98% target (1000x error had critical impact - FM-002)
- reimbursement_rate: >=98% target
```

**Document Classification Accuracy**
```
Definition: % of documents correctly classified by type
Formula: (Correct Classifications) / (Total Documents) x 100

Motor warranty document types:
- Invoice/Estimate
- Policy/Warranty certificate
- Decision letter
- Service record

Target: >=98% (misclassification cascades to extraction errors)
```

**Coverage Tier Distribution**
```
Definition: % of line items resolved at each matching tier

Tier breakdown (internal benchmark):
| Tier | Method | % of Items | Cost |
|------|--------|------------|------|
| 1 | Rule Engine | 14% | $0.00 |
| 1.5 | Part Number | 29% | $0.00 |
| 2 | Keyword Matcher | 14% | $0.00 |
| 3 | LLM Fallback | 43% | ~$0.003/item |

Target: >=55% resolved at Tier 1+2 (zero LLM cost)
```

### 3.3 Operational Metrics

**Processing Time**
```
- P50 (median): target <30 seconds per claim
- P95: target <60 seconds per claim
- P99: target <120 seconds (timeout threshold)
```

**Cost per Claim**
```
Components: API calls + tokens + compute

Internal benchmarks:
- Avg tokens per claim: 25,000-40,000
- Median tokens per claim: 30,000
- LLM cost per claim: $0.10-0.25 (gpt-4o pricing)
- Manual adjuster cost: $9-17 per claim (15-20 min @ $35-50/hr)
- Automation savings: 98%+

Token controls:
- Warn threshold: 40K tokens
- Fail threshold: 60K tokens
- Max line items: 35 per claim
```

---

## Component 4: Error Taxonomy

### 4.1 Decision Errors

```yaml
decision_errors:
  false_reject:
    component_coverage:
      description: "Valid component wrongly marked as not covered"
      detection: "GT approved, system denied, reason cites coverage"
      severity: high
      examples:
        - FM-003: "Exhaustive list interpretation" - subcomponents rejected
        - FM-001: "German-only vocabulary" - French parts not recognized

    service_compliance:
      description: "Service date check incorrectly failed claim"
      detection: "GT approved, system denied, reason cites service"
      severity: medium
      example: FM-004 - "service 859 days ago" hard rejection

    policy_validity:
      description: "Policy dates or terms misinterpreted"
      detection: "GT approved, system denied, reason cites policy"
      severity: high

    document_missing:
      description: "Required document marked missing when present"
      detection: "Document exists in claim folder"
      severity: medium

  false_approve:
    coverage_gap:
      description: "Non-covered item incorrectly approved"
      detection: "GT denied for coverage, system approved"
      severity: critical
      examples:
        - FM-005: EGR/ASR substring collision
        - FM-009: Timing belt approved despite exclusion

    policy_exclusion:
      description: "Explicitly excluded item approved"
      detection: "Item on exclusion list, system approved"
      severity: critical

    zero_payout_approve:
      description: "APPROVE decision but total covered = 0 CHF"
      detection: "Decision=APPROVE, amount=0"
      severity: high
      example: FM-008 - no primary component identified

  refer_errors:
    refer_should_approve:
      description: "Clear approval case sent to human"
      detection: "All checks passed, confidence high, returned REFER"
      severity: low
      example: FM-012 - owner/policyholder name mismatch on anonymized data

    refer_should_deny:
      description: "Clear denial case sent to human"
      detection: "Deterministic denial criteria met, returned REFER"
      severity: low
```

### 4.2 Amount Errors

```yaml
amount_errors:
  extraction_error:
    description: "Amount extracted incorrectly from document"
    detection: "Extracted value != document value"
    severity: varies by magnitude
    examples:
      - FM-002: Deductible 1000x error (30,000 vs 376.65 CHF)
      - FM-010: Labor column not extracted (Eurotax dual-column)

  calculation_error:
    description: "Math error in payout calculation"
    detection: "Inputs correct, output wrong"
    severity: high
    examples:
      - VAT applied before vs after deductible
      - Compound rounding errors

  coverage_disagreement:
    description: "Line item coverage differs from ground truth"
    detection: "Decision correct, amount differs due to item coverage"
    severity: medium
    note: "~40% of amount mismatches are legitimate interpretation differences"

  rate_interpretation:
    description: "Reimbursement rate applied differently"
    detection: "Base amount correct, rate multiplication differs"
    severity: medium
    example: "ab 80.000 Km zu 60%" - boundary condition interpretation

  deductible_error:
    description: "Deductible calculated incorrectly"
    detection: "Pre-deductible correct, post-deductible wrong"
    severity: medium
    examples:
      - Percentage base: 20% of covered vs 20% of total
      - VAT timing: deductible on pre-VAT or post-VAT
```

### 4.3 Processing Errors

```yaml
processing_errors:
  not_processed:
    description: "Claim didn't complete pipeline"
    detection: "No output record for claim"
    severity: critical

  timeout:
    description: "Processing exceeded time limit"
    detection: "Timeout error in logs (>60K tokens or >120 seconds)"
    severity: high

  extraction_failure:
    description: "Document extraction failed completely"
    detection: "Empty or null extraction output"
    severity: high

  token_budget_exceeded:
    description: "Claim exceeded token cost threshold"
    detection: "Token count > 60K"
    severity: medium
```

### 4.4 Failure Mode Registry (14 Documented)

| ID | Name | Category | Severity | Regression Test |
|----|------|----------|----------|-----------------|
| FM-001 | German-only keyword vocabulary | matching | critical | Yes |
| FM-002 | Deductible extraction 1000x error | extraction | critical | Yes |
| FM-003 | Exhaustive list interpretation | coverage_logic | high | Yes |
| FM-004 | Service compliance hard rejection | coverage_logic | high | Yes |
| FM-005 | EGR/ASR substring false positive | matching | high | Yes |
| FM-006 | Approve-by-default bug | calculation | high | Yes |
| FM-007 | Screener overriding LLM verdicts | coverage_logic | medium | Yes |
| FM-008 | Zero-payout false approves | coverage_logic | medium | Yes |
| FM-009 | Timing belt false approval | coverage_logic | medium | Yes |
| FM-010 | Eurotax dual-column extraction | extraction | medium | Yes |
| FM-011 | Policy validity not detectable | data_quality | low | No (GT issue) |
| FM-012 | Owner/policyholder mismatch blocking | coverage_logic | low | Yes |
| FM-013 | REFER_TO_HUMAN overuse | coverage_logic | high | Yes |
| FM-014 | Coverage category too restrictive | coverage_logic | high | Yes |

---

## Component 5: Acceptance Thresholds

### 5.1 By Deployment Phase

| Phase | Decision Accuracy | FAR | FDR | Refer Rate | Amount Accuracy (+-5%) |
|-------|------------------|-----|-----|------------|----------------------|
| Pilot (shadow mode) | >=85% | <=15% | <=20% | N/A | >=50% |
| Human-in-loop | >=90% | <=10% | <=15% | <=30% | >=60% |
| Limited auto-execute | >=95% | <=5% | <=10% | <=15% | >=70% |
| Full production | >=95% | <=3% | <=8% | <=10% | >=80% |

**Current system status:** 98% decision accuracy, 2% FAR, <5% refer rate, 64% amount accuracy
-> Meets decision thresholds; amount accuracy requires improvement for full production

### 5.2 By Claim Value

| Claim Value (CHF) | Accuracy Required | FAR Threshold | Auto-execute? |
|-------------------|------------------|---------------|---------------|
| Low (<500) | >=90% | <=10% | Yes, with sampling |
| Medium (500-2000) | >=95% | <=5% | Yes, if confidence high |
| High (>2000) | >=98% | <=2% | Human review required |

### 5.3 Confidence Thresholds (Asymmetric)

| Decision | Confidence Threshold | Rationale |
|----------|---------------------|-----------|
| Auto-approve | >=60% | High bar - false approve is costly (overpayment + regulatory) |
| Auto-deny | >=40% | Lower bar - customer can appeal, lower risk |
| Refer to human | <40% or <60% | Uncertain cases need human judgment |

**FINMA alignment:** This asymmetry supports the "fallback mechanisms for material decisions" requirement in FINMA Guidance 08/2024.

### 5.4 Regression Thresholds

```
ALERT if any metric degrades by:
- Decision accuracy: >2 percentage points
- FAR: >1 percentage point (regulatory sensitivity)
- FDR: >2 percentage points
- Refer rate: >5 percentage points
- Amount accuracy (+-5%): >5 percentage points

BLOCK deployment if:
- Any of the 14 regression test cases fails
- FAR exceeds 5%
- Decision accuracy drops below 90%
- Any critical failure mode reappears (FM-001, FM-002, FM-005, FM-006)
```

### 5.5 Regulatory Thresholds (Switzerland/EU)

| Requirement | Source | Threshold | How measured |
|-------------|--------|-----------|--------------|
| Explainability | FINMA 08/2024 | 100% of decisions must have documented rationale | Audit log completeness |
| Traceability | FINMA 08/2024 | 100% reproducible given same inputs | Version-pinned models + deterministic rules |
| Human oversight | FINMA 08/2024 | REFER path available for all decisions | Refer rate monitoring |
| Documentation | FINMA 08/2024 | All material applications inventoried | System registry maintained |

---

## Component 6: Reporting Template

### 6.1 Executive Summary (1 page)

```markdown
# Motor Warranty Claims AI Evaluation Report

**Evaluation Date:** [DATE]
**Dataset:** [N] claims ([holdout/regression/production sample])
**System Version:** [VERSION]
**Claim Type:** Motor warranty (NSA/extended warranty)
**Languages:** German, French

## Key Metrics

| Metric | Result | Target | Status |
|--------|--------|--------|--------|
| Decision Accuracy | XX% | >=95% | Pass/Fail |
| False Approve Rate | XX% | <=5% | Pass/Fail |
| False Deny Rate | XX% | <=10% | Pass/Fail |
| Refer Rate | XX% | <=10% | Pass/Fail |
| Amount Accuracy (+-5%) | XX% | >=80% | Pass/Fail |

## Regulatory Compliance Status

| Control | Status | Evidence |
|---------|--------|----------|
| Decision explainability | Pass/Fail | Audit logs complete |
| Reproducibility | Pass/Fail | Deterministic pipeline |
| Human fallback | Pass/Fail | REFER path operational |
| Documentation | Pass/Fail | Inventory maintained |

## Recommendation

[APPROVE FOR PRODUCTION / REQUIRES FIXES / BLOCK]

## Top Issues

1. [Issue 1 - X claims affected - Severity]
2. [Issue 2 - Y claims affected - Severity]
3. [Issue 3 - Z claims affected - Severity]

## Cost Summary

| Metric | Value |
|--------|-------|
| Avg LLM cost per claim | $X.XX |
| Avg processing time | X seconds |
| Tier 1+2 resolution rate | XX% |
```

### 6.2 Detailed Breakdown

```markdown
## Decision Confusion Matrix

|                  | GT Approved | GT Denied |
|------------------|-------------|-----------|
| System Approved  | [TP]        | [FP - false approve] |
| System Denied    | [FN - false deny] | [TN] |
| System Refer     | [Refer-Approve] | [Refer-Deny] |

## Error Analysis by Category

| Error Category | Count | % of Errors | Severity | Failure Mode IDs |
|----------------|-------|-------------|----------|------------------|
| Coverage logic | X | XX% | High | FM-003, FM-007, FM-008 |
| Matching | Y | YY% | Critical | FM-001, FM-005 |
| Extraction | Z | ZZ% | High | FM-002, FM-010 |

## Amount Accuracy Distribution

| Tolerance Band | Count | % | Root Causes |
|----------------|-------|---|-------------|
| Exact (+-1%) | X | XX% | — |
| Acceptable (+-5%) | Y | YY% | Rounding |
| Review (+-15%) | Z | ZZ% | Coverage disagreement |
| Failure (>15%) | W | WW% | Extraction errors |

## Tier Cascade Performance

| Tier | Method | % of Items | Accuracy | Cost |
|------|--------|------------|----------|------|
| 1 | Rule Engine | XX% | 100% | $0 |
| 1.5 | Part Number | XX% | 95% | $0 |
| 2 | Keyword | XX% | 85% | $0 |
| 3 | LLM | XX% | 80% | $0.003/item |

## Multilingual Performance

| Language | Claims | Decision Accuracy | Amount Accuracy |
|----------|--------|------------------|-----------------|
| French | XX | XX% | XX% |
| German | XX | XX% | XX% |

## Failed Claims Detail

| Claim ID | GT | System | Error Type | Root Cause | FM ID |
|----------|-----|--------|------------|------------|-------|
| [ID] | [Decision] | [Decision] | [Category] | [Description] | FM-XXX |
```

### 6.3 Trend Tracking

```markdown
## Accuracy Over Time

| Eval Date | Version | Accuracy | FAR | FDR | Key Changes |
|-----------|---------|----------|-----|-----|-------------|
| 2026-01-28 | v1.0 | 18% | — | — | Baseline (LLM-only) |
| 2026-01-29 | v1.3 | 28% | — | — | +Screening +French keywords |
| 2026-01-30 | v1.13 | 76% | — | — | Prompt softening |
| 2026-01-30 | v1.19 | 92% | 8% | — | FAR reduction focus |
| 2026-01-31 | v1.25 | 100%* | 0% | 0% | Dev set milestone |
| 2026-02-01 | v1.26 | 98% | 2% | 2% | Holdout validation |

*Dev set only; holdout shows 96-98%

## Regression Test Results

| Test Case | Description | Expected | Actual | Status |
|-----------|-------------|----------|--------|--------|
| FM-001 | German-only vocabulary | PASS | PASS | Pass |
| FM-002 | Deductible 1000x | PASS | PASS | Pass |
| FM-003 | Exhaustive list | PASS | PASS | Pass |
| FM-005 | EGR/ASR substring | PASS | PASS | Pass |
| FM-009 | Timing belt exclusion | PASS | PASS | Pass |
| ... | ... | ... | ... | ... |
```

### 6.4 Regulatory Evidence Package

```markdown
## FINMA Guidance 08/2024 Compliance Evidence

| Requirement | Evidence Location | Status |
|-------------|------------------|--------|
| Purpose documentation | System spec v1.0 | Pass |
| Data selection/prep | Ground truth methodology doc | Pass |
| Model selection rationale | Architecture decision record | Pass |
| Performance measures | This evaluation report | Pass |
| Assumptions documented | Coverage config + assumptions.json | Pass |
| Limitations documented | Error taxonomy + failure modes | Pass |
| Testing/controls | Regression test suite (14 cases) | Pass |
| Fallback solutions | REFER pathway + human review | Pass |
| Traceability | LLM audit logs (JSONL) | Pass |

## Audit Trail Sample

For claim [CLAIM_ID]:
- Input documents: [list with hashes]
- Model version: gpt-4o-2024-08-06
- Pipeline version: v1.26
- Timestamp: [ISO timestamp]
- Decision: [APPROVED/DENIED]
- Confidence: [0.XX]
- Rationale: [structured explanation]
- All intermediate outputs: [log reference]
```

---

## Appendix A: Quick Reference Card

### Minimum Viable Evaluation

| Item | Requirement |
|------|-------------|
| Dataset size | 50 claims minimum |
| Stratification | 50/50 approved/denied, both DE/FR |
| Labeling time | ~12-15 hours |
| Primary labeler | Senior adjuster (10+ years) |
| Key metrics | Decision accuracy, FAR, FDR |
| Pass threshold | >=90% accuracy, <=10% FAR |

### Red Flags (Block Deployment)

- FAR >5%
- Decision accuracy <90%
- Any critical failure mode regression
- Refer rate >30%
- Zero audit trail coverage

### Green Flags (Approve for Production)

- Decision accuracy >=95%
- FAR <=3%
- FDR <=8%
- All 14 regression tests pass
- Amount accuracy >=80% (+-5%)
- Complete audit trails

---

## Appendix B: Regulatory Reference

### FINMA Guidance 08/2024 — Key Requirements

1. **No AI-specific Swiss law** — technology-neutral governance applies
2. **AI risks = operational risks** — model risk, IT/cyber risk, third-party dependency
3. **Documentation required** for material applications:
   - Purpose, data selection, model selection
   - Performance measures, assumptions, limitations
   - Testing/controls, fallback solutions, traceability
4. **Explainability** — when decisions must be justified to clients, supervisors, auditors
5. **Reproducibility** — results must be reconstructable for audit

### EU AI Act — Claims Relevance

- **High-risk**: Life/health insurance pricing/risk assessment explicitly named
- **Claims automation**: Not explicitly listed as high-risk, but may trigger obligations if it determines access to benefits
- **Timeline**: Phased implementation; check current status before relying on specific dates
- **Default posture**: Apply governance/documentation controls regardless of formal classification

### Industry Benchmarks (EU/CH)

| Metric | Benchmark | Source |
|--------|-----------|--------|
| AI adoption (EU non-life) | 50% | EIOPA 2024 |
| AI in claims management | 78 insurers | EIOPA survey |
| Claims leakage benchmark | ~3% | PwC |
| LAE reduction potential | 25-30% | McKinsey |
| CH health reimbursement time | 2-14 days | moneyland.ch |

---

*Document generated: 2026-02-06*
*Framework version: 1.0.0*
*Target: Motor warranty claims (NSA/extended warranty)*
*Regulatory scope: Switzerland + EU*
