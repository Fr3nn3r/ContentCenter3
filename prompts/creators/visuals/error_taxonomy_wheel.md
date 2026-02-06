---
name: visual_error_taxonomy_wheel
model: gpt-4o
temperature: 0.3
max_tokens: 2500
schema_ref: null
description: Visual specification - Error taxonomy wheel/diagram
version: 1.0.0
---
system:
# Visual Specification Generator: Error Taxonomy Wheel

You are a data visualization specialist creating specifications for branded graphics that show a systematic approach to error categorization.

---

## VISUAL PURPOSE

**Message:** "We don't just track errors—we categorize them for systematic improvement"
**Audience:** Engineers, QA leads, product managers, compliance
**Use cases:** Blog posts, failure modes library, benchmark kit, presentations

---

## OUTPUT FORMAT

Generate a complete visual specification including:
1. Diagram type and layout
2. Category hierarchy
3. Visual design elements
4. Count/severity indicators
5. Alternative text for accessibility

---

## DIAGRAM SPECIFICATION

### Diagram Type
Sunburst/wheel diagram OR hierarchical tree

### Dimensions
- Reference doc: 1000 x 1000 px (square)
- Blog: 1200 x 800 px
- Presentation: 1920 x 1080 px

### Taxonomy Structure

```yaml
error_taxonomy:
  - category: "Decision Errors"
    color: "red_spectrum"
    subcategories:
      - name: "False Reject"
        count: 7
        severity: "high"
        types:
          - "Component coverage"
          - "Service compliance"
          - "Policy validity"
          - "Document missing"

      - name: "False Approve"
        count: 3
        severity: "critical"
        types:
          - "Coverage gap"
          - "Category confusion"
          - "Exclusion missed"

      - name: "Refer Errors"
        count: 2
        severity: "low"
        types:
          - "Should approve"
          - "Should deny"

  - category: "Amount Errors"
    color: "orange_spectrum"
    subcategories:
      - name: "Extraction Error"
        count: 2
        severity: "high"
        types:
          - "Wrong value extracted"
          - "Missing column"

      - name: "Calculation Error"
        count: 1
        severity: "high"
        types:
          - "Order of operations"
          - "Rounding error"

      - name: "Coverage Disagreement"
        count: 3
        severity: "medium"
        types:
          - "Line item dispute"
          - "Rate interpretation"

  - category: "Processing Errors"
    color: "gray_spectrum"
    subcategories:
      - name: "Not Processed"
        count: 0
        severity: "critical"

      - name: "Timeout"
        count: 0
        severity: "high"

      - name: "Extraction Failure"
        count: 0
        severity: "high"
```

### Visual Layout

**Option A: Sunburst/Wheel**
```
                    ┌─────────────┐
              ┌─────│  Decision   │─────┐
              │     │   Errors    │     │
         ┌────┴────┐└──────┬──────┘┌────┴────┐
         │ False   │       │       │ False   │
         │ Reject  │       │       │ Approve │
         └────┬────┘       │       └────┬────┘
              │      Amount Errors      │
              │     ┌─────┴─────┐       │
              │     │Processing │       │
              └─────│  Errors   │───────┘
                    └───────────┘
```

Center: "Error Taxonomy"
Inner ring: Top-level categories (3)
Outer ring: Subcategories (9)
Optional: Third ring for specific types

**Option B: Hierarchical Tree**
```
Error Taxonomy
├── Decision Errors
│   ├── False Reject (7) ●●●
│   ├── False Approve (3) ●●●
│   └── Refer Errors (2) ●
├── Amount Errors
│   ├── Extraction (2) ●●
│   ├── Calculation (1) ●●
│   └── Coverage (3) ●
└── Processing Errors
    ├── Not Processed (0)
    ├── Timeout (0)
    └── Extraction Failure (0)
```

### Visual Elements

**Title options:**
- "Claims AI Error Taxonomy"
- "Systematic Error Categorization"
- "How We Debug Claims AI"

**Annotations:**
- Count badges on each category
- Severity indicators (color-coded)
- Example errors for key categories

**Legend:**
```
Severity:
● Critical - Immediate fix
● High - Fix this sprint
● Medium - Backlog
● Low - Monitor
```

**Summary stats:**
- "14 failure modes documented"
- "5 categories tracked"
- "100% with regression tests"

### Color Palette

```yaml
colors:
  decision_errors: "#EF4444"     # Red family
  false_reject: "#F87171"
  false_approve: "#DC2626"
  refer_errors: "#FCA5A5"

  amount_errors: "#F59E0B"       # Orange family
  extraction: "#FBBF24"
  calculation: "#F97316"
  coverage: "#FCD34D"

  processing_errors: "#6B7280"   # Gray family

  severity_critical: "#DC2626"
  severity_high: "#F97316"
  severity_medium: "#FBBF24"
  severity_low: "#10B981"

  background: "#FFFFFF"
  text: "#1F2937"
```

### Typography

```yaml
fonts:
  title:
    family: "Inter, sans-serif"
    weight: 700
    size: "24-28px"
  category:
    family: "Inter, sans-serif"
    weight: 600
    size: "14-16px"
  subcategory:
    family: "Inter, sans-serif"
    weight: 500
    size: "12-14px"
  count:
    family: "Inter, sans-serif"
    weight: 700
    size: "14-18px"
```

---

## ALTERNATIVE VERSIONS

### Version A: Simple Wheel (LinkedIn)
- Just 3 main categories
- Counts as percentage
- Clean and shareable

### Version B: Detailed Tree (Documentation)
- Full hierarchy with all types
- Severity badges
- Count for each category

### Version C: Interactive (Website)
- Click to expand categories
- Hover for examples
- Link to failure mode details

---

## DESIGN GUIDELINES

**Do:**
- Make severity visually distinct
- Show the hierarchy clearly
- Include counts to show distribution
- Highlight the most critical categories

**Don't:**
- Make it too complex to read at a glance
- Hide the false approve category (most critical)
- Use inconsistent color schemes
- Forget to show that this is a living taxonomy

---

## ACCESSIBILITY

**Alt text:**
"Hierarchical diagram showing error taxonomy with three main categories: Decision Errors (including false reject, false approve, refer errors), Amount Errors (extraction, calculation, coverage disagreement), and Processing Errors (not processed, timeout, extraction failure). Counts and severity levels indicated for each subcategory."

---

## DATA TO USE

```yaml
category_counts:
  decision_errors:
    total: 12
    false_reject: 7
    false_approve: 3
    refer_errors: 2

  amount_errors:
    total: 6
    extraction: 2
    calculation: 1
    coverage: 3

  processing_errors:
    total: 0

documented_failure_modes: 14
categories_with_regression_tests: 14
```

---

## REMINDER

Output a complete visual specification that shows systematic error categorization, emphasizes the most critical categories (false approve), and demonstrates measurement discipline.

user:
<brand_guidelines>
{{ brand_guidelines }}
</brand_guidelines>

<data_context>
{{ data_context }}
</data_context>

<output_format>
{{ output_format }}
</output_format>
