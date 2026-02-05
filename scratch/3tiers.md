Perfect. Here's a tiered approach based on transcript length:

---

## Tiered Extraction Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    TRANSCRIPT LENGTH ROUTER                     │
│                                                                 │
│   < 40K chars  →  TIER 1: Single Pass                          │
│   40K - 100K   →  TIER 2: Scan + Extract                       │
│   > 100K chars →  TIER 3: Full Hierarchical                    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

**Why these thresholds?**
- Not about context limits (200K is plenty)
- About extraction quality — models get sloppy on long inputs
- About attention distribution — stuff in the middle gets missed

---

## Tier 1: Single Pass (< 40K chars, ~20 min)

```
┌─────────────────────────────────────────────────────────────────┐
│                     SINGLE EXTRACTION PASS                      │
│                                                                 │
│   Input: Full transcript                                        │
│   Output: Complete inventory                                    │
│                                                                 │
│   That's it. No chunking, no merging.                          │
└─────────────────────────────────────────────────────────────────┘
```

**Why it works:** 
- Model can hold full context
- Attention stays sharp for ~20 min of content
- Stories and payoffs naturally connected

**The prompt does:**
- Extract all inventory types in one shot
- Tag everything with timestamps
- Flag variants (same idea, different articulation)

**~80% of your videos live here.**

---

## Tier 2: Scan + Extract (40K - 100K chars, ~20-50 min)

```
┌─────────────────────────────────────────────────────────────────┐
│ PASS 1: STRUCTURAL SCAN                                         │
│                                                                 │
│ Input: Full transcript                                          │
│ Output: Segment map                                             │
│                                                                 │
│ Example output:                                                 │
│ ┌─────────────────────────────────────────────────────────────┐ │
│ │ segments:                                                   │ │
│ │   - id: 1                                                   │ │
│ │     range: "00:00 - 08:45"                                  │ │
│ │     topic: "Origin story: first failed startup"            │ │
│ │     content_type: [story, lesson]                           │ │
│ │     key_quote_timestamps: ["02:34", "07:12"]                │ │
│ │                                                             │ │
│ │   - id: 2                                                   │ │
│ │     range: "08:45 - 19:30"                                  │ │
│ │     topic: "The anti-pitch framework"                       │ │
│ │     content_type: [framework, contrarian_take]              │ │
│ │     key_quote_timestamps: ["11:02", "15:45", "18:20"]       │ │
│ │                                                             │ │
│ │   - id: 3                                                   │ │
│ │     ...                                                     │ │
│ └─────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│ PASS 2: SEGMENT EXTRACTION (parallel)                           │
│                                                                 │
│ For each segment:                                               │
│   Input:                                                        │
│     - Segment transcript                                        │
│     - Segment context from scan (topic, content_type)           │
│     - Neighboring segments (1-sentence summary each)            │
│                                                                 │
│   Output: Inventory fragment for that segment                   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│ PASS 3: LIGHT MERGE                                             │
│                                                                 │
│ - Concatenate fragments                                         │
│ - Flag potential duplicates (let human/strategist resolve)      │
│ - Connect cross-references ("as I mentioned earlier" → link)    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

**Why two passes?**
- Scan pass is cheap (just structure, no deep extraction)
- Extraction happens at natural topic boundaries
- Parallel extraction = faster
- Context from neighbors prevents orphaned references

---

## Tier 3: Full Hierarchical (> 100K chars, ~50-90 min)

```
┌─────────────────────────────────────────────────────────────────┐
│ PASS 1: STRUCTURAL SCAN (same as Tier 2)                        │
│                                                                 │
│ But also outputs:                                               │
│   - recurring_themes: ["hiring", "fundraising", "focus"]        │
│   - repeated_ideas: [                                           │
│       {idea: "hire slow fire fast", mentions: ["12:30","45:00"]}│
│     ]                                                           │
│   - cross_segment_stories: [                                    │
│       {setup_segment: 2, payoff_segment: 5}                     │
│     ]                                                           │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│ PASS 2: SEGMENT EXTRACTION (parallel, same as Tier 2)           │
│                                                                 │
│ Additional context injected:                                    │
│   - "This segment contains setup for story concluded in seg 5"  │
│   - "Theme 'hiring' recurs — tag related quotes"                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│ PASS 3: FULL CONSOLIDATION                                      │
│                                                                 │
│ Input: All inventory fragments + scan metadata                  │
│                                                                 │
│ Does:                                                           │
│   1. DEDUPE                                                     │
│      Same idea appears 3x → keep all as variants                │
│      Tag: {idea_cluster: "hire-slow", variants: [v1, v2, v3]}   │
│                                                                 │
│   2. CONNECT                                                    │
│      Story setup (seg 2) + payoff (seg 5) → single story unit   │
│      Framework intro + later examples → enriched framework      │
│                                                                 │
│   3. UPGRADE                                                    │
│      For each idea cluster, tag:                                │
│        - best_quote (punchiest phrasing)                        │
│        - best_context (most setup)                              │
│        - best_standalone (works without context)                │
│                                                                 │
│   4. SURFACE BURIED GOLD                                        │
│      Review fragments for under-extracted segments              │
│      Flag: "Segment 4 may have more — dense, few extractions"   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Schema Additions for Multi-Pass

Every inventory item gets:

```yaml
extraction_metadata:
  source_segment: 3
  timestamp: "15:45"
  
  # For variants
  idea_cluster: "hire-slow-fire-fast"  # null if unique
  variant_rank: null                    # populated by consolidation
  variant_type: null                    # "punchiest" | "most_context" | "standalone"
  
  # For cross-segment items  
  related_segments: [2, 5]              # if story spans segments
  
  # Confidence signal
  extraction_pass: "segment"            # "single" | "segment" | "consolidation"
```

---

## The Prompts You'll Need

| Prompt | Used In | Input | Output |
|--------|---------|-------|--------|
| `extract_single_pass` | Tier 1 | Full transcript | Complete inventory |
| `structural_scan` | Tier 2, 3 | Full transcript | Segment map + metadata |
| `extract_segment` | Tier 2, 3 | Segment + context | Inventory fragment |
| `merge_light` | Tier 2 | All fragments | Merged inventory + dupe flags |
| `consolidate_full` | Tier 3 | All fragments + scan | Final inventory (deduped, connected, upgraded) |

---

## Edge Cases to Handle

| Case | Solution |
|------|----------|
| **Story spans 3 segments** | Scan detects, extraction prompt told "capture setup only, payoff in seg 5" |
| **Same quote, slightly different wording** | Both captured as variants, consolidation picks best |
| **Dense segment, sparse segment** | Scan flags density; consolidation checks extraction coverage |
| **"As I mentioned earlier"** | Extraction captures with flag `references_earlier: true`; consolidation links |
| **Guest interview format** | Scan identifies speakers; extraction tags quotes by speaker |

---