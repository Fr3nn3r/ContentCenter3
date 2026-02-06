# Visual Specification: Quality Gate States

## Overview
**Title:** "Quality Gates: PASS / WARN / FAIL"
**Subtitle:** "No silent decisions—every state is logged"
**Dimensions:** 1200 x 627 px (LinkedIn format)

---

## Design Concept

A state machine diagram showing the three quality gate states with their criteria, actions, and the asymmetric confidence thresholds. Emphasizes the "no silent decisions" audit defense and shows the improvement metric (60% → <5% REFER_TO_HUMAN).

---

## Color Palette (True Aim Brand + Semantic)

| Element | Color | Hex |
|---------|-------|-----|
| PASS state | Owl Green | #0D7377 |
| PASS background | Light Green | #E8F4F4 |
| WARN state | Amber | #F59E0B |
| WARN background | Light Amber | #FEF3C7 |
| FAIL state | Hot Pink | #FF4081 |
| FAIL background | Light Pink | #FFE4EC |
| Background | Cream | #FFF8F0 |
| Text | Charcoal | #2D2D2D |

---

## Layout Structure

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   QUALITY GATES: PASS / WARN / FAIL                                        │
│   "No silent decisions—every state is logged"                              │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│                        ┌─────────────────┐                                  │
│                        │  INCOMING ITEM  │                                  │
│                        └────────┬────────┘                                  │
│                                 │                                           │
│                                 ▼                                           │
│                        ┌─────────────────┐                                  │
│                        │  QUALITY GATE   │                                  │
│                        │     CHECK       │                                  │
│                        └────────┬────────┘                                  │
│                                 │                                           │
│          ┌──────────────────────┼──────────────────────┐                   │
│          │                      │                      │                   │
│          ▼                      ▼                      ▼                   │
│  ┌───────────────┐     ┌───────────────┐     ┌───────────────┐            │
│  │               │     │               │     │               │            │
│  │   ✓  PASS     │     │   ⚠  WARN     │     │   ✗  FAIL     │            │
│  │               │     │               │     │               │            │
│  │ (Owl Green)   │     │   (Amber)     │     │ (Hot Pink)    │            │
│  │               │     │               │     │               │            │
│  ├───────────────┤     ├───────────────┤     ├───────────────┤            │
│  │ Proceed auto  │     │ Proceed+flag  │     │ Block+route   │            │
│  │ No human      │     │ Sampling      │     │ Human must    │            │
│  │ review        │     │ queue         │     │ decide        │            │
│  ├───────────────┤     ├───────────────┤     ├───────────────┤            │
│  │ • All fields  │     │ • Confidence  │     │ • Critical    │            │
│  │   present     │     │   below       │     │   field       │            │
│  │ • Confidence  │     │   threshold   │     │   missing     │            │
│  │   ≥ threshold │     │ • Non-crit    │     │ • Confidence  │            │
│  │ • No rule     │     │   field       │     │   very low    │            │
│  │   violations  │     │   missing     │     │ • Rule        │            │
│  │               │     │               │     │   violation   │            │
│  └───────────────┘     └───────────────┘     └───────────────┘            │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   CONFIDENCE THRESHOLDS (Asymmetric)                                        │
│   ├──────────────────────────────────────────────────────────────────────┤  │
│   0%              40%                   60%                         100%    │
│                    │                     │                                  │
│   ◄─── REVIEW ────►◄── NOT_COVERED OK ──►◄────── COVERED OK ────────────►  │
│        NEEDED           (deny allowed)        (approve allowed)             │
│                                                                             │
│   "False approvals cost more than false denials"                           │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   RESULT: REFER_TO_HUMAN rate   60% ──────────────────► <5%                │
│                                 (before)              (after)               │
│                                                                             │
│   [Owl - owl_green body, hot_pink heart - giving thumbs up]                │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Data Content

### PASS State (Owl Green)
- **Icon:** Checkmark ✓
- **Action:** Proceed automatically
- **Human review:** None required
- **Logging:** Full evidence chain logged

**Criteria:**
- All required fields present
- Confidence ≥ threshold (60% for approvals)
- No rule violations

### WARN State (Amber)
- **Icon:** Warning triangle ⚠
- **Action:** Proceed with flag
- **Human review:** Added to sampling queue
- **Logging:** Full evidence chain + warning reason

**Criteria:**
- Confidence below threshold but above minimum
- Non-critical field missing
- Edge case detected

### FAIL State (Hot Pink)
- **Icon:** X mark ✗
- **Action:** Block automation
- **Human review:** Routed to human adjuster
- **Logging:** Full evidence chain + failure reason

**Criteria:**
- Critical field missing
- Confidence very low
- Rule violation detected
- Explicit exclusion matched

### Confidence Thresholds
- **COVERED decisions (approvals):** ≥60% confidence required
- **NOT_COVERED decisions (denials):** ≥40% confidence required
- **Below thresholds:** REVIEW_NEEDED (route to human)

**Rationale:** "False approvals cost more than false denials (financial loss + regulatory risk vs. customer appeal)"

### Improvement Metric
- **Before:** 60% REFER_TO_HUMAN rate
- **After:** <5% REFER_TO_HUMAN rate

---

## Visual Elements

### State Cards
- Rounded corners (8px radius)
- Drop shadow for depth
- Icon centered at top
- State name in bold
- Criteria as bullet list

### Confidence Scale
- Horizontal bar with gradient
- Markers at 40% and 60%
- Zones labeled with actions

### Typography
- **Title:** Inter Bold, 28px, Charcoal
- **State names:** Inter Bold, 20px, White on state color
- **Criteria:** Inter Regular, 12px, Charcoal
- **Metric:** Inter SemiBold, 16px, Hot Pink

### Owl Character
- Position: Bottom right
- Body color: Owl Green (#0D7377)
- Heart accent: Hot Pink (#FF4081)
- Pose: Thumbs up gesture

---

## Alt Text

"Quality gate diagram showing three states: PASS (green checkmark, proceed automatically when all fields present and confidence above 60%), WARN (amber warning, proceed with flag when confidence marginal), and FAIL (pink X, block and route to human when critical issue detected). Confidence threshold scale shows asymmetric thresholds: 60% for approvals, 40% for denials. Result metric shows REFER_TO_HUMAN rate reduced from 60% to less than 5%. True Aim owl mascot in green with pink heart."

---

## File Output
- **Filename:** `quality_gate_states.png`
- **Location:** `docs/visuals/`
