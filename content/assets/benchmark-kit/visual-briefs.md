# Visual Brief: Claims IDP Benchmark Kit

**Document:** claims-idp-benchmark-kit.md
**Brand Colors:**
- `hot_pink`: #FF4081 (Primary accents, headlines, CTAs, energy)
- `owl_green`: #0D7377 (Secondary accents, success, trust, grounding)
- `charcoal`: #2D2D2D (Body text only)
- `cream`: #FFF8F0 (Primary background)
- `light_green_bg`: #E8F4F4 (Success/after zones)
- `light_pink_bg`: #FFE4EC (Problem/before zones)

**Owl Character Rule:** Must appear once across all visuals. Body = hot_pink OR owl_green, heart = opposite color.

---

## Top 5 Visuals (Prioritized by Impact)

| Rank | Visual | Section | Why It Matters |
|------|--------|---------|----------------|
| 1 | Accuracy Journey | Component 3 | Hero visual - tells the 18%→98% story |
| 2 | Tier Cascade Funnel | Component 3.2 | Explains cost optimization architecture |
| 3 | Deployment Gate Chart | Component 5.1 | Decision framework for go/no-go |
| 4 | Error Taxonomy Tree | Component 4 | Makes complex taxonomy scannable |
| 5 | Confidence Threshold Dial | Component 5.3 | Explains asymmetric approve/deny logic |

---

## Visual 1: Accuracy Journey

**Purpose:** Show the 47-iteration journey from 18% to 98% accuracy
**Placement:** Component 3 opener or Executive Summary
**Data Source:** Internal research - accuracy progression table

### Version A: Line Chart with Milestones

**Format:** Horizontal line chart with annotated milestone markers
**Dimensions:** 1200 x 600px (2:1 landscape)

**Layout:**
```
[cream background]

Title: "From 18% to 98%: The Accuracy Journey" [charcoal, bold]
Subtitle: "47 iterations, 14 failure modes fixed" [charcoal, light]

[X-axis: Iterations 1-47]
[Y-axis: 0-100% accuracy]

Line: Gradient from hot_pink (start) to owl_green (end)
Line thickness: 4px, smooth curve

Milestone markers (circles, 20px):
- #1 (18%): hot_pink fill, "Baseline"
- #3 (28%): hot_pink fill, "+French keywords"
- #13 (76%): gradient, "Prompt fixes"
- #19 (92%): owl_green fill, "FAR ↓44%→8%"
- #25 (100%*): owl_green fill, "Dev milestone"
- #26 (98%): owl_green fill, "Holdout validated"

Footer note: "*Dev set only; holdout shows 96-98%" [charcoal, small]
```

**Owl placement:** Small owl (50px) perched on the 98% endpoint, body=owl_green, heart=hot_pink, looking proud

---

### Version B: Stacked Bar Progress

**Format:** Vertical stacked bars showing accuracy breakdown over key iterations
**Dimensions:** 1200 x 500px

**Layout:**
```
[cream background]

Title: "Accuracy Progression by Phase" [charcoal, bold]

6 vertical bars (iterations #1, #3, #13, #19, #25, #26)
Bar width: 80px, spacing: 60px

Each bar split into:
- Correct decisions: owl_green (bottom)
- False rejects: hot_pink (middle)
- False approves: light_pink_bg with hot_pink border (top)

Labels below each bar:
- Date
- Key fix applied

Right side: Arrow showing "FAR: 44% → 2%" with hot_pink gradient
```

**Owl placement:** None (save for another visual)

---

### Version C: Before/After Split Screen

**Format:** Two-panel comparison with dramatic contrast
**Dimensions:** 1200 x 600px

**Layout:**
```
LEFT PANEL [light_pink_bg background]:
┌─────────────────────────────────┐
│ "DAY 1"                         │
│                                 │
│      18%        [hot_pink]      │
│   ACCURACY                      │
│                                 │
│ • 60% sent to human review      │
│ • German-only vocabulary        │
│ • 44% false approve rate        │
│                                 │
│ [Sad/confused owl silhouette]   │
└─────────────────────────────────┘

RIGHT PANEL [light_green_bg background]:
┌─────────────────────────────────┐
│ "DAY 47"                        │
│                                 │
│      98%        [owl_green]     │
│   ACCURACY                      │
│                                 │
│ • <5% sent to human review      │
│ • DE + FR vocabulary            │
│ • 2% false approve rate         │
│                                 │
│ [Confident owl with checkmark]  │
└─────────────────────────────────┘

Center divider: Gradient line hot_pink → owl_green
Arrow: "47 iterations" pointing right
```

**Owl placement:** Full owl on right panel, body=owl_green, heart=hot_pink, wings slightly raised in success pose

---

## Visual 2: Tier Cascade Funnel

**Purpose:** Show how line items flow through 4 matching tiers, with cost implications
**Placement:** Component 3.2 (Coverage Tier Distribution)
**Data Source:** Tier breakdown table (14% / 29% / 14% / 43%)

### Version A: Vertical Funnel

**Format:** Top-down funnel with items filtering through tiers
**Dimensions:** 800 x 1000px (portrait)

**Layout:**
```
[cream background]

Title: "The Tier Cascade: Cost Optimization" [charcoal, bold]

TOP: "100% of Line Items" [charcoal]
     Wide bar (600px) [light_pink_bg]

TIER 1 - Rule Engine (14%)
├── Trapezoid narrowing
├── Color: owl_green
├── Label: "14% resolved | $0.00"
├── Example: "Fees, consumables"
└── Items exit right → [owl_green checkmark]

TIER 1.5 - Part Number (29%)
├── Trapezoid narrowing
├── Color: owl_green (slightly lighter)
├── Label: "29% resolved | $0.00"
├── Example: "Database lookup"
└── Items exit right → [owl_green checkmark]

TIER 2 - Keyword Matcher (14%)
├── Trapezoid narrowing
├── Color: gradient owl_green→hot_pink
├── Label: "14% resolved | $0.00"
├── Example: "DE/FR vocabulary"
└── Items exit right → [owl_green checkmark]

TIER 3 - LLM Fallback (43%)
├── Narrowest section
├── Color: hot_pink
├── Label: "43% resolved | $0.003/item"
├── Example: "Complex coverage decisions"
└── Items exit right → [owl_green checkmark]

BOTTOM: Summary box
┌────────────────────────────────┐
│ 57% resolved at $0 cost        │
│ Avg $0.01-0.03 per claim       │
└────────────────────────────────┘
```

**Owl placement:** None (save for Visual 1 or 5)

---

### Version B: Horizontal Pipeline

**Format:** Left-to-right flow showing items processed at each stage
**Dimensions:** 1400 x 500px (wide landscape)

**Layout:**
```
[cream background]

Title: "Line Item Resolution Pipeline" [charcoal, bold]

LEFT: Input hopper
      "~350 items / 50 claims" [charcoal]
      [light_pink_bg rectangle]

STAGE 1: Rule Engine
├── Box: [owl_green fill]
├── "14%" large number
├── "$0" cost badge
├── Arrow down to "Resolved" bucket

STAGE 2: Part Number
├── Box: [owl_green fill, lighter]
├── "29%" large number
├── "$0" cost badge
├── Arrow down to "Resolved" bucket

STAGE 3: Keyword
├── Box: [gradient]
├── "14%" large number
├── "$0" cost badge
├── Arrow down to "Resolved" bucket

STAGE 4: LLM
├── Box: [hot_pink fill]
├── "43%" large number
├── "$0.003" cost badge
├── Arrow down to "Resolved" bucket

BOTTOM: Merged "Resolved" bucket
        [light_green_bg]
        "100% coverage decisions"

RIGHT: Cost summary
       "Total: $0.01-0.03/claim"
       vs "Manual: $9-17/claim"
       "98% savings" [owl_green, bold]
```

**Owl placement:** None

---

### Version C: Concentric Circles (Onion Diagram)

**Format:** Nested circles showing resolution layers from outside-in
**Dimensions:** 800 x 800px (square)

**Layout:**
```
[cream background]

Title: "Resolution Layers" [charcoal, bold]

Outermost ring: TIER 1 - Rules
├── Color: owl_green (darkest)
├── Width proportional to 14%
├── Label: "Rules: 14%"

Second ring: TIER 1.5 - Part Numbers
├── Color: owl_green (medium)
├── Width proportional to 29%
├── Label: "Parts DB: 29%"

Third ring: TIER 2 - Keywords
├── Color: gradient
├── Width proportional to 14%
├── Label: "Keywords: 14%"

Center circle: TIER 3 - LLM
├── Color: hot_pink
├── Size proportional to 43%
├── Label: "LLM: 43%"
├── Cost callout: "$0.003/item"

Legend (bottom right):
├── owl_green: "$0 cost"
├── hot_pink: "API cost"

Callout arrow to outer rings:
"57% zero-cost resolution"
```

**Owl placement:** None

---

## Visual 3: Deployment Gate Chart

**Purpose:** Show the 4-phase deployment gates with metrics thresholds
**Placement:** Component 5.1 (Acceptance Thresholds by Phase)
**Data Source:** Deployment phase table

### Version A: Horizontal Gate Progression

**Format:** Left-to-right progression through 4 gates
**Dimensions:** 1400 x 600px

**Layout:**
```
[cream background]

Title: "Deployment Gates: From Pilot to Production" [charcoal, bold]

4 vertical gate barriers with metrics:

GATE 1: Pilot (Shadow)
├── Gate color: light_pink_bg
├── Threshold box:
│   ├── Accuracy: ≥85%
│   ├── FAR: ≤15%
│   ├── FDR: ≤20%
├── Status indicator: [Circle]
└── Label: "Observe only"

GATE 2: Human-in-Loop
├── Gate color: gradient (pink→green)
├── Threshold box:
│   ├── Accuracy: ≥90%
│   ├── FAR: ≤10%
│   ├── FDR: ≤15%
│   ├── Refer: ≤30%
├── Status indicator: [Circle]
└── Label: "Human reviews all"

GATE 3: Limited Auto
├── Gate color: light_green_bg
├── Threshold box:
│   ├── Accuracy: ≥95%
│   ├── FAR: ≤5%
│   ├── FDR: ≤10%
│   ├── Refer: ≤15%
├── Status indicator: [Circle]
└── Label: "Low-value auto"

GATE 4: Full Production
├── Gate color: owl_green
├── Threshold box:
│   ├── Accuracy: ≥95%
│   ├── FAR: ≤3%
│   ├── FDR: ≤8%
│   ├── Refer: ≤10%
│   ├── Amount: ≥80%
├── Status indicator: [Checkmark]
└── Label: "Full automation"

Arrow below gates: "Current: 98% accuracy, 2% FAR → Gate 4 eligible"
[owl_green arrow with hot_pink "YOU ARE HERE" marker at Gate 3→4]
```

**Owl placement:** None

---

### Version B: Staircase Climb

**Format:** Ascending stairs with thresholds as steps
**Dimensions:** 1200 x 700px

**Layout:**
```
[cream background]

Title: "Climbing to Production" [charcoal, bold]

4 ascending steps (left to right, bottom to top):

STEP 1 (bottom left): [light_pink_bg]
├── "PILOT"
├── "85% / 15% FAR"
├── Height: 100px

STEP 2: [gradient fill]
├── "HUMAN-IN-LOOP"
├── "90% / 10% FAR"
├── Height: 150px

STEP 3: [light_green_bg]
├── "LIMITED AUTO"
├── "95% / 5% FAR"
├── Height: 200px

STEP 4 (top right): [owl_green fill]
├── "FULL PRODUCTION"
├── "95% / 3% FAR"
├── Height: 250px
├── Flag at top [hot_pink]

Dotted line showing current position climbing between Step 3→4
Label: "Current: 98% accuracy"
```

**Owl placement:** Owl climbing the stairs, currently between step 3 and 4, body=hot_pink, heart=owl_green, determined expression

---

### Version C: Traffic Light Dashboard

**Format:** 4-column dashboard with red/yellow/green indicators
**Dimensions:** 1200 x 500px

**Layout:**
```
[cream background]

Title: "Deployment Readiness Dashboard" [charcoal, bold]

4 columns (one per phase):

PILOT | HUMAN-IN-LOOP | LIMITED AUTO | PRODUCTION
──────┼───────────────┼──────────────┼───────────

Metrics rows with traffic lights:

Accuracy:
[●] 85%  | [●] 90%  | [●] 95%  | [●] 95%
Current: 98% → All green [owl_green circles]

FAR:
[●] 15%  | [●] 10%  | [●] 5%   | [●] 3%
Current: 2% → All green

FDR:
[●] 20%  | [●] 15%  | [●] 10%  | [●] 8%
Current: 2% → All green

Refer Rate:
[○] N/A  | [●] 30%  | [●] 15%  | [●] 10%
Current: <5% → All green

Amount (±5%):
[●] 50%  | [●] 60%  | [●] 70%  | [●] 80%
Current: 64% → [●][●][○][○] (yellow at Limited, red at Prod)

Bottom summary:
"Decision metrics: PRODUCTION READY ✓"
"Amount accuracy: REQUIRES IMPROVEMENT"

Color key:
● owl_green = Pass
● hot_pink = Fail
● gradient = Warning
○ charcoal outline = N/A
```

**Owl placement:** None

---

## Visual 4: Error Taxonomy Tree

**Purpose:** Make the complex error taxonomy scannable at a glance
**Placement:** Component 4 opener
**Data Source:** Error taxonomy YAML structure

### Version A: Hierarchical Tree (Top-Down)

**Format:** Org-chart style tree with severity color coding
**Dimensions:** 1400 x 900px

**Layout:**
```
[cream background]

Title: "Error Taxonomy: 3 Categories, 14 Failure Modes" [charcoal, bold]

ROOT: "ERRORS" [charcoal box]
      │
      ├─────────────────┼─────────────────┤
      │                 │                 │
[DECISION]        [AMOUNT]         [PROCESSING]
[hot_pink box]    [gradient box]   [owl_green box]

Under DECISION (hot_pink):
├── False Reject [light_pink_bg]
│   ├── component_coverage (FM-001, FM-003)
│   ├── service_compliance (FM-004)
│   ├── policy_validity
│   └── document_missing
│
├── False Approve [hot_pink, bold border]
│   ├── coverage_gap (FM-005, FM-009) [CRITICAL badge]
│   ├── policy_exclusion [CRITICAL badge]
│   └── zero_payout (FM-008)
│
└── Refer Errors [light_pink_bg, dashed]
    ├── refer_should_approve (FM-012)
    └── refer_should_deny

Under AMOUNT (gradient):
├── extraction_error (FM-002, FM-010)
├── calculation_error
├── coverage_disagreement
├── rate_interpretation
└── deductible_error

Under PROCESSING (owl_green):
├── not_processed [CRITICAL badge]
├── timeout
├── extraction_failure
└── token_budget_exceeded

Legend (bottom):
├── [hot_pink] = High regulatory risk
├── [gradient] = Financial impact
├── [owl_green] = Operational
├── [CRITICAL badge] = Block deployment
```

**Owl placement:** None

---

### Version B: Sunburst / Radial Tree

**Format:** Circular hierarchy radiating from center
**Dimensions:** 1000 x 1000px (square)

**Layout:**
```
[cream background]

Title: "Error Universe" [charcoal, bold]

Center circle: "ERRORS" [charcoal]

First ring (3 segments):
├── DECISION (180°): hot_pink
├── AMOUNT (90°): gradient
└── PROCESSING (90°): owl_green

Second ring (subcategories):
Under DECISION:
├── False Reject: light_pink_bg
├── False Approve: hot_pink (darker)
└── Refer Errors: light_pink_bg (lighter)

Under AMOUNT:
├── Extraction: gradient
├── Calculation: gradient
└── Interpretation: gradient

Under PROCESSING:
├── Pipeline: owl_green
└── Resource: owl_green (lighter)

Third ring (specific errors):
Individual error types as small segments
FM-XXX labels on critical ones

Outer annotations:
├── "CRITICAL" callouts pointing to coverage_gap, not_processed
├── Severity indicators (•/••/•••)
```

**Owl placement:** None

---

### Version C: Severity Matrix (2x2 Grid)

**Format:** Impact vs Frequency matrix positioning errors
**Dimensions:** 1000 x 800px

**Layout:**
```
[cream background]

Title: "Error Severity Matrix" [charcoal, bold]

Y-axis: "IMPACT" (Low → High)
X-axis: "FREQUENCY" (Rare → Common)

QUADRANT LAYOUT:

HIGH IMPACT + RARE (top-left) [light_pink_bg]:
"Monitor Closely"
├── not_processed
├── fraud_missed
├── policy_exclusion

HIGH IMPACT + COMMON (top-right) [hot_pink fill]:
"FIX IMMEDIATELY"
├── coverage_gap (FM-005)
├── extraction_error (FM-002)
├── component_coverage (FM-001, FM-003)

LOW IMPACT + RARE (bottom-left) [light_green_bg]:
"Accept & Document"
├── refer_should_deny
├── token_exceeded

LOW IMPACT + COMMON (bottom-right) [gradient]:
"Optimize Over Time"
├── coverage_disagreement
├── rate_interpretation
├── refer_should_approve

Each error as a dot:
├── Size = number of claims affected
├── Color = category (decision/amount/processing)
├── Label = FM-XXX ID

Annotations:
├── Circle around "FIX IMMEDIATELY" quadrant
├── "14 failure modes mapped" subtitle
```

**Owl placement:** None

---

## Visual 5: Confidence Threshold Dial

**Purpose:** Explain the asymmetric 60%/40% threshold logic
**Placement:** Component 5.3 (Confidence Thresholds)
**Data Source:** Confidence threshold table

### Version A: Dual Gauge Meters

**Format:** Two semicircular gauges side-by-side
**Dimensions:** 1200 x 600px

**Layout:**
```
[cream background]

Title: "Asymmetric Confidence Thresholds" [charcoal, bold]
Subtitle: "High bar to approve, low bar to deny" [charcoal, light]

LEFT GAUGE: "AUTO-APPROVE"
├── Semicircle meter (180°)
├── Scale: 0% to 100%
├── Threshold marker at 60%: [hot_pink line, bold]
├── Zone 0-60%: [light_pink_bg] "REFER"
├── Zone 60-100%: [owl_green] "AUTO-APPROVE"
├── Needle pointing to 60%
├── Label below: "≥60% confidence required"
├── Rationale: "False approve = overpayment + regulatory risk"

RIGHT GAUGE: "AUTO-DENY"
├── Semicircle meter (180°)
├── Scale: 0% to 100%
├── Threshold marker at 40%: [owl_green line, bold]
├── Zone 0-40%: [light_pink_bg] "REFER"
├── Zone 40-100%: [owl_green] "AUTO-DENY"
├── Needle pointing to 40%
├── Label below: "≥40% confidence required"
├── Rationale: "Customer can appeal, lower risk"

CENTER: Gap illustration
├── Arrow showing 20-point gap
├── "Intentional asymmetry"
├── "FINMA-aligned: fallback for material decisions"
```

**Owl placement:** Owl between the two gauges, body=owl_green, heart=hot_pink, one wing pointing to each gauge as if explaining

---

### Version B: Number Line with Zones

**Format:** Horizontal number line with colored zones
**Dimensions:** 1200 x 400px

**Layout:**
```
[cream background]

Title: "Confidence-Based Decision Routing" [charcoal, bold]

HORIZONTAL NUMBER LINE: 0% ──────────────────────── 100%

Zone markings:

0% ────── 40% ────── 60% ────── 100%
   REFER     DENY      REFER     APPROVE
   TO        ONLY      TO        ONLY
   HUMAN              HUMAN

Zone colors:
├── 0-40%: [light_pink_bg] with [hot_pink] "?" icon
├── 40-60%: [gradient] "DENY OK" [owl_green text]
├── 60-100%: [light_green_bg] "APPROVE OK" [owl_green text]

Threshold markers:
├── 40% line: [owl_green, dashed] "Deny threshold"
├── 60% line: [hot_pink, solid] "Approve threshold"

Below the line - examples:
├── At 35%: "→ Human review" [charcoal]
├── At 50%: "→ Auto-deny allowed" [owl_green]
├── At 55%: "→ Human review (can't approve yet)" [charcoal]
├── At 75%: "→ Auto-approve allowed" [owl_green]

Bottom callout box [light_green_bg border]:
"Why asymmetric? Approving incorrectly costs more than denying incorrectly."
```

**Owl placement:** None

---

### Version C: Decision Flow Diagram

**Format:** Flowchart showing confidence-based routing
**Dimensions:** 1000 x 800px

**Layout:**
```
[cream background]

Title: "Confidence-Based Routing Logic" [charcoal, bold]

START: "Claim Processed" [charcoal box]
       │
       ▼
DIAMOND: "System Verdict?" [gradient border]
       │
       ├── APPROVE branch (right)
       │   │
       │   ▼
       │   DIAMOND: "Confidence ≥60%?" [hot_pink border]
       │   │
       │   ├── YES → [owl_green box] "AUTO-APPROVE"
       │   │         "High confidence, proceed"
       │   │
       │   └── NO → [light_pink_bg box] "REFER TO HUMAN"
       │            "Confidence too low to approve"
       │
       └── DENY branch (left)
           │
           ▼
           DIAMOND: "Confidence ≥40%?" [owl_green border]
           │
           ├── YES → [owl_green box] "AUTO-DENY"
           │         "Customer can appeal"
           │
           └── NO → [light_pink_bg box] "REFER TO HUMAN"
                    "Too uncertain to decide"

BOTTOM: Three outcome boxes
├── AUTO-APPROVE [owl_green]: "~45% of claims"
├── AUTO-DENY [owl_green]: "~50% of claims"
├── REFER [light_pink_bg]: "<5% of claims"

Annotation:
"60% approve threshold protects against false approves (regulatory)"
"40% deny threshold enables automation (customer can appeal)"
```

**Owl placement:** None (owl used in Version A)

---

## Visual Summary & Owl Placement Plan

| Visual | Recommended Version | Owl Appears? |
|--------|--------------------|--------------|
| 1. Accuracy Journey | Version C (Before/After) | YES - success pose on "after" side |
| 2. Tier Cascade | Version A (Vertical Funnel) | No |
| 3. Deployment Gates | Version B (Staircase) | No (or small at top) |
| 4. Error Taxonomy | Version A (Tree) | No |
| 5. Confidence Threshold | Version A (Dual Gauges) | YES - explaining pose (alternative) |

**Owl Rule Compliance:** Owl appears in exactly ONE visual (Visual 1C recommended as hero).

---

## Production Notes

### File Formats
- Primary: SVG (scalable, editable)
- Export: PNG @2x for documents, PNG @1x for web

### Typography
- Titles: Bold, 24-32px
- Labels: Regular, 14-18px
- Annotations: Light/Italic, 12-14px
- Font: System sans-serif (or brand font if specified)

### Accessibility
- Ensure color contrast meets WCAG AA
- Include text labels (don't rely on color alone)
- Alt text for each visual

### Priority Order for Production
1. Visual 1C (Accuracy Journey - Before/After) — Hero, includes owl
2. Visual 3B (Deployment Staircase) — Decision support
3. Visual 2A (Tier Cascade Funnel) — Architecture explanation
4. Visual 5A (Confidence Gauges) — Threshold explanation
5. Visual 4A (Error Tree) — Reference/appendix

---

*Brief created: 2026-02-06*
*For: Claims IDP Benchmark Kit*
*Brand alignment: True Aim AG guidelines*
