# Visual Specification: Regulatory Evidence Matrix

## Overview
**Title:** "Regulatory Requirements → Evidence Types"
**Subtitle:** "4 evidence types cover 12 regulatory requirements"
**Dimensions:** 1200 x 800 px (blog format)

---

## Design Concept

A matrix visualization showing how regulatory requirements from FINMA, EU AI Act, and EIOPA map to four core evidence types. The visual demonstrates that Swiss and EU requirements converge on the same technical architecture.

---

## Color Palette (True Aim Brand)

| Element | Color | Hex |
|---------|-------|-----|
| FINMA badge | Hot Pink | #FF4081 |
| EU AI Act badge | Owl Green | #0D7377 |
| EIOPA badge | Charcoal | #2D2D2D |
| Background | Cream | #FFF8F0 |
| Evidence type headers | Owl Green | #0D7377 |
| Connecting lines | Light gray | #E5E7EB |

---

## Layout Structure

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   REGULATORY REQUIREMENTS → EVIDENCE TYPES                                  │
│   "4 evidence types cover 12 regulatory requirements"                       │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    FIELD-TO-SOURCE PROVENANCE                        │   │
│  │                         (Owl Green)                                  │   │
│  ├─────────────────────────────────────────────────────────────────────┤   │
│  │  [CH] FINMA: Decision traceability                                  │   │
│  │  [CH] FINMA: Reproducibility                                        │   │
│  │  [EU] EU AI Act: Record-keeping for high-impact                     │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    DECISION AUDIT TRAIL                              │   │
│  │                         (Owl Green)                                  │   │
│  ├─────────────────────────────────────────────────────────────────────┤   │
│  │  [CH] FINMA: Explainability for justified decisions                 │   │
│  │  [EU] EU AI Act: Transparency obligations                           │   │
│  │  [EU] EIOPA: Governance alignment                                   │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    QUALITY GATE LOGS                                 │   │
│  │                         (Owl Green)                                  │   │
│  ├─────────────────────────────────────────────────────────────────────┤   │
│  │  [CH] FINMA: Fallback mechanisms                                    │   │
│  │  [CH] FINMA: Human oversight                                        │   │
│  │  [EU] EU AI Act: Human oversight (high-risk)                        │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    OVERRIDE CAPTURE                                  │   │
│  │                         (Owl Green)                                  │   │
│  ├─────────────────────────────────────────────────────────────────────┤   │
│  │  [CH] FINMA: Human oversight documentation                          │   │
│  │  [EU] EIOPA: Bias monitoring                                        │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  ─────────────────────────────────────────────────────────────────────────  │
│                                                                             │
│  KEY INSIGHT: Swiss + EU requirements converge on the same architecture    │
│                                                                             │
│  [Owl character - hot_pink body, owl_green heart - pointing at matrix]     │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Data Content

### Evidence Type 1: Field-to-Source Provenance
**Implementation:** Document → Page → Coordinates → Confidence

| Source | Requirement |
|--------|-------------|
| FINMA 08/2024 | Decision traceability |
| FINMA 08/2024 | Reproducibility |
| EU AI Act | Record-keeping for high-impact |

### Evidence Type 2: Decision Audit Trail
**Implementation:** Tier → Confidence → Model Version → Timestamp

| Source | Requirement |
|--------|-------------|
| FINMA 08/2024 | Explainability for justified decisions |
| EU AI Act | Transparency obligations |
| EIOPA | Governance alignment |

### Evidence Type 3: Quality Gate Logs
**Implementation:** PASS/WARN/FAIL states → Routing decisions

| Source | Requirement |
|--------|-------------|
| FINMA 08/2024 | Fallback mechanisms |
| FINMA 08/2024 | Human oversight |
| EU AI Act | Human oversight (high-risk) |

### Evidence Type 4: Override Capture
**Implementation:** Original decision → Human decision → Reason

| Source | Requirement |
|--------|-------------|
| FINMA 08/2024 | Human oversight documentation |
| EIOPA | Bias monitoring |

---

## Visual Elements

### Badges
- **[CH]** - Swiss flag icon or "CH" in Hot Pink (#FF4081)
- **[EU]** - EU flag icon or "EU" in Owl Green (#0D7377)

### Typography
- **Title:** Inter Bold, 28px, Charcoal
- **Evidence type headers:** Inter SemiBold, 18px, White on Owl Green
- **Requirement text:** Inter Regular, 14px, Charcoal
- **Key insight:** Inter Medium, 16px, Hot Pink

### Owl Character
- Position: Bottom right corner
- Body color: Hot Pink (#FF4081)
- Heart accent: Owl Green (#0D7377)
- Pose: Pointing at the matrix with wing

---

## Alt Text

"Matrix diagram showing how 12 regulatory requirements from FINMA Guidance 08/2024, EU AI Act, and EIOPA map to 4 evidence types: Field-to-Source Provenance (3 requirements), Decision Audit Trail (3 requirements), Quality Gate Logs (3 requirements), and Override Capture (2 requirements). Swiss and EU requirements converge on the same technical architecture. True Aim owl mascot in hot pink with green heart accent."

---

## File Output
- **Filename:** `regulatory_evidence_matrix.png`
- **Location:** `docs/visuals/`
