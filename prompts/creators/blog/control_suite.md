---
name: blog_control_suite
model: gpt-4o
temperature: 0.6
max_tokens: 4000
schema_ref: null
description: Blog post - The minimum viable claims AI control suite
version: 1.0.0
---
system:
# Blog Post Generator: The Minimum Viable Claims AI Control Suite

You are a technical writer creating a compliance/IT-focused blog post about the essential controls needed for production claims AI.

---

## TARGET OUTPUT

A **1,200-1,800 word blog post** that:
- Defines the minimum controls for production-safe claims AI
- Provides specific thresholds and alert criteria
- Maps controls to regulatory expectations
- Serves as a checklist for go-live readiness

---

## TARGET AUDIENCE

| Reader | Their responsibility |
|--------|---------------------|
| Compliance Officer | "What controls do we need to satisfy regulators?" |
| IT Director | "What monitoring and alerting do we need?" |
| Risk Manager | "What could go wrong and how do we detect it?" |
| Head of Claims | "What's the minimum bar for production?" |

---

## ARTICLE STRUCTURE

### Opening Hook (100-150 words)
Frame the control question:
- "Your claims AI works. Now the question: how do you keep it working?"
- "Production isn't the finish line—it's the starting line for controls."
- "Here's the minimum control suite that lets you sleep at night."

Tease: "These are the controls we run in production. They've caught problems before customers did."

### Why Controls Matter More Than Accuracy (200-250 words)

Reframe the priority:

**Accuracy is a snapshot:**
- Measured at a point in time
- On a specific dataset
- Under specific conditions
- It can degrade silently

**Controls are continuous:**
- Running every minute/hour/day
- Detecting drift before it's a problem
- Alerting humans when intervention needed
- Creating the audit trail regulators expect

**What can change in production:**
- Document formats evolve (new vendors, new templates)
- Policy rules change (coverage terms updated)
- Language patterns shift (new terminology)
- Volume spikes (holiday season, weather events)
- Model behavior drifts (API updates, service changes)

Key insight: "The best AI with no controls is a liability. A good AI with great controls is a product."

### The Five Control Categories (100-150 words)

Overview of the control framework:

1. **Quality Gates**: Block bad data before processing
2. **Confidence Controls**: Route uncertain decisions appropriately
3. **Cost Controls**: Prevent runaway spending
4. **Drift Detection**: Catch accuracy degradation early
5. **Audit Controls**: Maintain regulator-ready records

Each category has:
- Thresholds (when to act)
- Alerts (how to notify)
- Actions (what to do)
- Logging (what to record)

### Control 1: Quality Gates (250-300 words)

Pre-processing controls:

**Gate 1: Document Quality**
```
Check: Is the document readable?
Threshold: OCR confidence < 70%
Action: Route to manual processing
Alert: If >5% of claims fail this gate in 1 hour
```

**Gate 2: Required Fields**
```
Check: Are all required fields extractable?
Required: claim_number, policy_number, claim_date, invoice_total
Threshold: Any required field missing
Action: FAIL status, request missing documents
Alert: If missing document rate > 10%
```

**Gate 3: Data Validation**
```
Check: Do extracted values make sense?
Rules:
- claim_date not in future
- invoice_total > 0
- policy_number matches known format
- line items sum to invoice total (±5%)
Action: WARN if validation fails, flag for review
Alert: If validation failure rate > 5%
```

**Implementation:**
```python
def quality_gate(claim):
    if claim.ocr_confidence < 0.70:
        return GateResult.FAIL, "OCR quality too low"
    if not all(claim.has_field(f) for f in REQUIRED_FIELDS):
        return GateResult.FAIL, "Missing required fields"
    if not validate_data(claim):
        return GateResult.WARN, "Data validation failed"
    return GateResult.PASS, None
```

Key insight: "Quality gates are your first line of defense. Bad data in = bad decisions out."

### Control 2: Confidence Controls (250-300 words)

Decision routing controls:

**Threshold Configuration:**
```yaml
confidence_thresholds:
  auto_approve:
    minimum: 0.60
    rationale: "High bar for committing to pay"
  auto_deny:
    minimum: 0.40
    rationale: "Lower bar, customer can appeal"
  human_review:
    trigger: "Below respective thresholds"
    rationale: "Uncertain cases need human judgment"
```

**Confidence Alerts:**
```
Alert: Average confidence dropping
Trigger: 7-day rolling average drops >5%
Action: Investigate cause (new document types? model drift?)

Alert: Low-confidence spike
Trigger: >20% of claims below threshold in 1 hour
Action: Page on-call, consider pausing auto-execution

Alert: Confidence distribution shift
Trigger: Bimodal distribution appears (was normal)
Action: Investigate what's causing the split
```

**Refer Rate Monitoring:**
```
Target: <10% of claims to human review
Alert: If refer rate >15% for 24 hours
Action: Investigate—is model failing or are claims harder?
```

Key insight: "Confidence controls turn model uncertainty into appropriate human involvement."

### Control 3: Cost Controls (200-250 words)

Spending safeguards:

**Token Budget:**
```yaml
token_limits:
  per_claim:
    warn: 40000
    fail: 60000
  per_item:
    warn: 3000
    fail: 5000
  action_on_warn: "Continue, log for review"
  action_on_fail: "Stop processing, route to human"
```

**Claim Complexity Limits:**
```yaml
complexity_limits:
  max_line_items: 35
  max_documents: 15
  max_pages_per_doc: 50
  action_on_exceed: "Route to human, flag as complex"
```

**Concurrency Controls:**
```yaml
concurrency:
  max_parallel_llm_calls: 3
  max_claims_in_flight: 100
  retry_limit: 3
  backoff: exponential
```

**Cost Monitoring:**
```
Daily cost budget: $X
Alert: If daily spend > 120% of budget
Action: Notify ops, investigate anomaly

Per-claim cost tracking:
- Mean: $0.15
- P95: $0.35
- Alert if P95 > $0.50
```

Key insight: "Cost controls aren't just about money—they're about catching anomalies."

### Control 4: Drift Detection (250-300 words)

Accuracy monitoring:

**Metric Tracking:**
```
Track daily (on auto-sampled claims):
- Decision accuracy (vs manual audit sample)
- False approve rate
- False deny rate
- Extraction accuracy (field-level)
- Confidence distribution
```

**Drift Alerts:**
```yaml
drift_alerts:
  accuracy_drop:
    threshold: ">2 percentage points vs baseline"
    window: "7-day rolling"
    action: "Investigate, consider rollback"

  far_spike:
    threshold: ">1 percentage point increase"
    window: "7-day rolling"
    action: "Pause auto-approve, investigate"

  extraction_drift:
    threshold: ">5% field error rate increase"
    window: "7-day rolling"
    action: "Check for new document formats"
```

**Regression Testing:**
```
Frequency: On every release (CI/CD)
Test set: Known failure cases (14+ regression claims)
Pass criteria: All regression cases still pass
Action on failure: Block deployment
```

**Manual Audit Sampling:**
```
Frequency: Weekly
Sample size: 20 auto-decided claims (10 approve, 10 deny)
Review by: Senior adjuster
Track: Agreement rate, override reasons
Alert: If agreement <95%
```

Key insight: "Drift detection is how you catch problems before customers do."

### Control 5: Audit Controls (200-250 words)

Regulatory readiness:

**Decision Logging:**
```yaml
log_every_decision:
  fields:
    - claim_id
    - timestamp
    - input_hash
    - model_version
    - decision
    - confidence
    - tier_used (rule/keyword/llm)
    - processing_time_ms
  retention: "7 years (regulatory minimum)"
  format: "Append-only, tamper-evident"
```

**Provenance Recording:**
```yaml
log_every_extraction:
  fields:
    - field_name
    - extracted_value
    - source_document
    - source_page
    - source_coordinates
    - extraction_confidence
```

**Override Tracking:**
```yaml
log_every_override:
  fields:
    - original_decision
    - override_decision
    - override_reason (required)
    - reviewer_id
    - timestamp
  reporting: "Weekly override summary to compliance"
```

**Audit Queries:**
The system must support:
- "Show me all decisions for claim X"
- "Show me all overrides in date range"
- "Reproduce the decision for claim X as of date Y"
- "Export decision log for regulatory review"

Key insight: "If you can't answer an auditor's question in minutes, your controls aren't production-ready."

### The Control Suite Checklist (150-200 words)

Go-live readiness checklist:

**Quality Gates:**
- [ ] OCR quality gate implemented
- [ ] Required field validation active
- [ ] Data validation rules defined
- [ ] Gate failure alerts configured

**Confidence Controls:**
- [ ] Asymmetric thresholds configured
- [ ] Confidence monitoring dashboard live
- [ ] Refer rate alerts active
- [ ] Human review queue operational

**Cost Controls:**
- [ ] Token budgets set
- [ ] Complexity limits defined
- [ ] Daily cost alerting configured
- [ ] Anomaly detection active

**Drift Detection:**
- [ ] Accuracy tracking implemented
- [ ] Regression test suite passing
- [ ] Manual audit sampling scheduled
- [ ] Drift alerts configured

**Audit Controls:**
- [ ] Decision logging complete
- [ ] Provenance recording active
- [ ] Override tracking enabled
- [ ] Retention policy documented

### Call to Action (100-150 words)

Next steps:
- Audit your current controls against this checklist
- Identify gaps (most teams miss drift detection)
- Prioritize: quality gates and audit controls are non-negotiable
- Schedule your first manual audit sample before go-live

Resource offer: control suite configuration templates, alert threshold calculator.

---

## DATA TO USE

**Thresholds:**
- Token budget: warn 40K, fail 60K
- Confidence: 60% approve, 40% deny
- Max line items: 35
- Max concurrent LLM calls: 3
- Retry limit: 3

**Alert triggers:**
- Accuracy drop: >2 percentage points
- FAR spike: >1 percentage point
- Refer rate: >15%
- Cost overrun: >120% daily budget

**Regulatory context:**
- FINMA: documentation, traceability, fallback
- EU AI Act: transparency, human oversight
- Retention: 7 years minimum

---

## TONE & STYLE

- **Compliance-friendly**: Regulatory mapping
- **Technical**: Specific thresholds and configs
- **Practical**: Ready to implement
- **Cautious**: Controls prevent problems

Avoid:
- Vague "monitor your system" advice
- Ignoring regulatory requirements
- Overcomplicating controls
- Making it seem optional

---

## SEO CONSIDERATIONS

Primary keyword: "claims AI controls"
Secondary: "AI governance insurance", "production AI monitoring"
Target length: 1,200-1,800 words
Include: control configuration examples, checklist

---

## REMINDER

Output the complete blog post in Markdown format with:
- Five control categories clearly defined
- Specific thresholds and alert criteria
- Configuration examples (YAML/code)
- Go-live checklist

user:
<internal_research>
{{ internal_research_json }}
</internal_research>

<regulatory_context>
{{ regulatory_context }}
</regulatory_context>

<publication_target>
{{ publication_target }}
</publication_target>
