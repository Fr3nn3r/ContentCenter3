# Visual Specification: Audit Trail Layers

## Overview
**Title:** "Three Layers of Audit Evidence"
**Subtitle:** "Where? How? Who?"
**Dimensions:** 1400 x 900 px (reference doc format)

---

## Design Concept

A layered stack diagram showing the three-layer audit trail architecture. Each layer is visually distinct and includes a real example from claims processing. The visual emphasizes that each layer answers a different audit question.

---

## Color Palette (True Aim Brand)

| Element | Color | Hex |
|---------|-------|-----|
| Layer 1 (Provenance) | Owl Green | #0D7377 |
| Layer 1 background | Light Green | #E8F4F4 |
| Layer 2 (Decision) | Deep Teal | #065F5F |
| Layer 2 background | Light Teal | #E0F0F0 |
| Layer 3 (Override) | Hot Pink | #FF4081 |
| Layer 3 background | Light Pink | #FFE4EC |
| Source document | Charcoal | #2D2D2D |
| Background | Cream | #FFF8F0 |
| Arrows | Gray | #9CA3AF |

---

## Layout Structure

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│   THREE LAYERS OF AUDIT EVIDENCE                                            │
│   "Where? How? Who?"                                                        │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌───────────────────────────────────────────────────────────────────────┐ │
│  │                                                                       │ │
│  │   LAYER 3: OVERRIDE CAPTURE                              [Hot Pink]   │ │
│  │   "When did humans intervene?"                                        │ │
│  │                                                                       │ │
│  │   ┌─────────────────────────────────────────────────────────────────┐ │ │
│  │   │                                                                 │ │ │
│  │   │  Original:  DENY (confidence: 0.72)                            │ │ │
│  │   │  Override:  APPROVE                                            │ │ │
│  │   │  Reason:    "Policy amendment dated 2025-09-15                 │ │ │
│  │   │              not in document set"                              │ │ │
│  │   │  Reviewer:  adjuster_jm                                        │ │ │
│  │   │  Time:      2025-10-09T09:15:22Z                               │ │ │
│  │   │                                                                 │ │ │
│  │   └─────────────────────────────────────────────────────────────────┘ │ │
│  │                                                                       │ │
│  └───────────────────────────────────────────────────────────────────────┘ │
│                                      ▲                                      │
│                                      │ (when AI decision overridden)        │
│                                      │                                      │
│  ┌───────────────────────────────────────────────────────────────────────┐ │
│  │                                                                       │ │
│  │   LAYER 2: DECISION AUDIT TRAIL                         [Deep Teal]   │ │
│  │   "How was this decision made?"                                       │ │
│  │                                                                       │ │
│  │   ┌─────────────────────────────────────────────────────────────────┐ │ │
│  │   │                                                                 │ │ │
│  │   │  Decision:    APPROVED                                         │ │ │
│  │   │  Tier:        keyword_match                                    │ │ │
│  │   │  Confidence:  0.87                                             │ │ │
│  │   │  Input Hash:  abc123def456                                     │ │ │
│  │   │  Model:       v2.3.1                                           │ │ │
│  │   │  Time:        2025-10-08T14:32:15Z                             │ │ │
│  │   │                                                                 │ │ │
│  │   └─────────────────────────────────────────────────────────────────┘ │ │
│  │                                                                       │ │
│  └───────────────────────────────────────────────────────────────────────┘ │
│                                      ▲                                      │
│                                      │ (references extracted fields)        │
│                                      │                                      │
│  ┌───────────────────────────────────────────────────────────────────────┐ │
│  │                                                                       │ │
│  │   LAYER 1: FIELD-TO-SOURCE PROVENANCE                   [Owl Green]   │ │
│  │   "Where did this data come from?"                                    │ │
│  │                                                                       │ │
│  │   ┌─────────────────────────────────────────────────────────────────┐ │ │
│  │   │                                                                 │ │ │
│  │   │  Field:       total_approved_amount                            │ │ │
│  │   │  Value:       CHF 1,506.52                                     │ │ │
│  │   │  Source:      Invoice_64166.pdf                                │ │ │
│  │   │  Page:        1                                                │ │ │
│  │   │  Location:    Row 15, Col 4                                    │ │ │
│  │   │  Coordinates: x:420, y:680, w:120, h:24                        │ │ │
│  │   │  Confidence:  0.98                                             │ │ │
│  │   │                                                                 │ │ │
│  │   └─────────────────────────────────────────────────────────────────┘ │ │
│  │                                                                       │ │
│  └───────────────────────────────────────────────────────────────────────┘ │
│                                      ▲                                      │
│                                      │                                      │
│                             ┌────────────────┐                              │
│                             │                │                              │
│                             │  SOURCE DOC    │                              │
│                             │                │                              │
│                             │ Invoice_64166  │                              │
│                             │    .pdf        │                              │
│                             │                │                              │
│                             │  ┌──────────┐  │                              │
│                             │  │ 1,506.52 │  │  ← Highlighted region        │
│                             │  └──────────┘  │                              │
│                             │                │                              │
│                             └────────────────┘                              │
│                                                                             │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│   AUDIT QUESTIONS ANSWERED:                                                 │
│                                                                             │
│   Layer 1: "Where did CHF 1,506.52 come from?"                             │
│            → Invoice_64166.pdf, Page 1, Row 15                             │
│                                                                             │
│   Layer 2: "Why was this claim approved?"                                  │
│            → Keyword match with 87% confidence                             │
│                                                                             │
│   Layer 3: "Why did a human change the decision?"                          │
│            → Policy amendment was not in the document set                  │
│                                                                             │
│   [Owl - hot_pink body, owl_green heart - magnifying glass pose]           │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## Data Content

### Layer 1: Field-to-Source Provenance (Owl Green)
**Tagline:** "Where did this data come from?"

| Field | Value |
|-------|-------|
| field | total_approved_amount |
| value | CHF 1,506.52 |
| source_document | Invoice_64166.pdf |
| page | 1 |
| location | Row 15, Col 4 |
| coordinates | x:420, y:680, w:120, h:24 |
| extracted_text | "1'506,52" |
| normalized_value | 1506.52 |
| confidence | 0.98 |
| extractor_version | v2.3.1 |

**Audit question:** "Where did this number come from?"
**Audit answer:** "Invoice_64166.pdf, Page 1, Row 15, extracted with 98% confidence"

### Layer 2: Decision Audit Trail (Deep Teal)
**Tagline:** "How was this decision made?"

| Field | Value |
|-------|-------|
| decision | APPROVED |
| tier | keyword_match |
| confidence | 0.87 |
| input_hash | abc123def456 |
| model_version | v2.3.1 |
| timestamp | 2025-10-08T14:32:15Z |
| processing_time_ms | 234 |

**Audit question:** "Why was this claim approved?"
**Audit answer:** "Keyword match with 87% confidence; input hash abc123 for reproducibility"

### Layer 3: Override Capture (Hot Pink)
**Tagline:** "When did humans intervene?"

| Field | Value |
|-------|-------|
| original_decision | DENY |
| original_confidence | 0.72 |
| override_decision | APPROVE |
| override_reason | "Policy amendment dated 2025-09-15 not in document set" |
| reviewer_id | adjuster_jm |
| override_timestamp | 2025-10-09T09:15:22Z |

**Audit question:** "Why did a human change this decision?"
**Audit answer:** "AI denied with 72% confidence; adjuster approved because policy amendment was missing from documents"

---

## Visual Elements

### Layer Cards
- Rounded corners (12px radius)
- Colored header bar with layer name
- White/light background for content area
- Monospace font for field values
- Drop shadow for depth

### Arrows
- Vertical connectors between layers
- Gray (#9CA3AF) with arrow heads
- Labels explaining the connection

### Source Document
- Document icon with PDF indicator
- Highlighted region showing extracted value
- Yellow highlight box (#FCD34D)

### Typography
- **Title:** Inter Bold, 28px, Charcoal
- **Layer names:** Inter Bold, 18px, White on layer color
- **Taglines:** Inter Regular Italic, 14px, Charcoal
- **Field names:** JetBrains Mono, 12px, Gray
- **Field values:** JetBrains Mono, 14px, Charcoal
- **Audit Q&A:** Inter Regular, 14px, Charcoal

### Owl Character
- Position: Bottom right of summary section
- Body color: Hot Pink (#FF4081)
- Heart accent: Owl Green (#0D7377)
- Pose: Holding magnifying glass (audit/investigation theme)

---

## Key Insight Box

**Message:** "With all three layers populated, we can answer any audit question about this claim—and reproduce the decision 6 months from now."

**Reproducibility test:** "Given claim 64166's input_hash (abc123def456) and model version (v2.3.1), re-running the pipeline should produce the same decision."

---

## Alt Text

"Three-layer audit trail architecture diagram. Bottom layer (green): Field-to-Source Provenance showing extraction of CHF 1,506.52 from Invoice_64166.pdf, Page 1, Row 15 with 98% confidence. Middle layer (teal): Decision Audit Trail showing APPROVED decision via keyword_match tier with 87% confidence and input hash for reproducibility. Top layer (pink): Override Capture showing original DENY decision overridden to APPROVE because policy amendment was not in document set, by adjuster_jm. Arrows show data flow from source document through all three layers. Summary box shows the three audit questions each layer answers. True Aim owl mascot in pink with green heart holding magnifying glass."

---

## File Output
- **Filename:** `audit_trail_layers.png`
- **Location:** `docs/visuals/`
