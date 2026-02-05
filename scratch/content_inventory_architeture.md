## Content Atomization Architecture Summary

### Core Principle

**Extraction, not interpretation.** The source content IS the product. Your job is mining, not summarizing.

```
Source Content → IDEAS (what to say)
Voice Profile  → STYLE (how to say it)
Platform Rules → FORMAT (how to structure it)
```

---

### Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        SOURCE LAYER                             │
│         (YouTube transcripts, GitHub repos, conversations)      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     EXTRACTION LAYER                            │
│         Source-specific prompts → Same output schema            │
│                                                                 │
│   • YouTube Extractor                                           │
│   • GitHub Extractor                                            │
│   • Conversation Extractor                                      │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│              CONTENT INVENTORY (Normalized)                     │
│                   Platform-agnostic atoms                       │
│                                                                 │
│   • Hooks (with emotion tags)                                   │
│   • Quotable lines (verbatim)                                   │
│   • Stories (setup + lesson)                                    │
│   • Frameworks (named, with steps)                              │
│   • Contrarian takes (belief + counter)                         │
│   • Problems solved                                             │
│   • Data points                                                 │
│   • Decisions & reasoning                                       │
└─────────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│    LINKEDIN     │ │        X        │ │   NEWSLETTER    │
│   STRATEGIST    │ │   STRATEGIST    │ │   STRATEGIST    │
│                 │ │                 │ │                 │
│ Matches atoms   │ │ Matches atoms   │ │ Matches atoms   │
│ to formats      │ │ to formats      │ │ to formats      │
└────────┬────────┘ └────────┬────────┘ └────────┬────────┘
         │                   │                   │
         ▼                   ▼                   ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│    LINKEDIN     │ │        X        │ │   NEWSLETTER    │
│   GENERATORS    │ │   GENERATORS    │ │   GENERATORS    │
│                 │ │                 │ │                 │
│ Format-specific │ │ Format-specific │ │ Format-specific │
│ + Voice applied │ │ + Voice applied │ │ + Voice applied │
└─────────────────┘ └─────────────────┘ └─────────────────┘
```

---

### Key Design Decisions

| Decision | Rationale |
|----------|-----------|
| **Normalized inventory in the middle** | Add platforms without re-extracting. Add sources without changing downstream. |
| **Verbatim quotes as primary asset** | Prevents voice drift across hops. The original language IS the value. |
| **Separate strategist from generator** | Strategist selects format. Generator writes copy. Single responsibility. |
| **One generator per format** | Deep optimization. Fix one without breaking others. |
| **Voice as separate layer** | Same voice applies to all formats. DRY principle. |
| **Evidence/source fields** | Every claim traceable to origin (timestamp, file, context). |

---

### Content Inventory Schema (Core Sections)

```
META
├── source_type (transcript | github_repo | conversation)
├── primary_topic
├── tone
├── content_richness (high | medium | low)
└── [source-specific metadata]

HOOKS
├── quote (verbatim)
├── type (question | bold_claim | story_open | pain_callout | contrarian)
├── emotion (curiosity | fear | aspiration | surprise)
└── source (timestamp | file | context)

CORE THESIS
├── verbatim_quote (if exists)
└── summary (one sentence)

QUOTABLE ONE-LINERS
├── quote
├── context
└── source

STORIES
├── title
├── setup
├── turning_point
├── lesson_quote
└── source

FRAMEWORKS
├── name (memorable, shareable)
├── steps (3-5 max)
└── origin (what pain created this)

CONTRARIAN TAKES
├── conventional_belief
├── counter_position
└── evidence

PROBLEMS SOLVED
├── problem_human (plain language)
├── problem_technical (optional)
└── evidence

DECISIONS & REASONING (for code sources)
├── decision
├── over_alternative
├── reasoning
└── evidence

DATA POINTS
├── claim
├── evidence
└── evidence_type (metric | quote | code | external)

BEFORE / AFTER
├── before
├── after
├── what_changed
└── evidence

LESSONS LEARNED
├── lesson
├── context
└── evidence

TACTICAL ADVICE
├── advice
├── context
└── evidence
```

---

### Platform Format Libraries

**LinkedIn (6 formats):**
| Format | Best for |
|--------|----------|
| `contrarian` | Challenging conventional wisdom |
| `story_lesson` | Personal anecdotes with earned wisdom |
| `framework` | Named processes, step-by-step methods |
| `listicle` | Tactics, tools, lessons, stats |
| `observation` | Patterns noticed, empathy-first insights |
| `this_vs_that` | Clear contrasts, before/after |

**X/Twitter (9 formats):**
| Format | Type | Best for |
|--------|------|----------|
| `hot_take` | Single | Punchy opinion, provocative |
| `aphorism` | Single | Distilled wisdom, timeless |
| `observation` | Single | Pattern recognition |
| `this_that` | Single | Compressed contrast |
| `data_bomb` | Single | Surprising stat leads |
| `engagement_hook` | Single | Question, prompt for replies |
| `story_thread` | Thread | Personal narrative, cliffhangers |
| `framework_thread` | Thread | Step-by-step revealed |
| `listicle_thread` | Thread | One item per tweet |

---

### Voice Profile Structure

```
CORE CHARACTERISTICS
├── Sentence style (length, structure)
├── Tone (direct, vulnerable, builder-minded)
├── Perspective (peer-to-peer, not guru-to-student)
└── Signature phrases

VOCABULARY
├── Prefer (specific word choices)
└── Avoid (jargon, hedging, corporate speak)

WHAT YOU NEVER DO
├── Hedge ("I think maybe")
├── Corporate speak
├── Emojis (except signature)
└── Hashtags in body

SIGNATURE
└── 🦉 💚 (always ends posts)
```

---

### Prompt Architecture

| Prompt | Input | Output |
|--------|-------|--------|
| **Extractor** (per source) | Raw source + context | Content Inventory (JSON) |
| **Strategist** (per platform) | Content Inventory | Prioritized queue + format assignments |
| **Generator** (per format) | Inventory item + format | 3 variations (JSON) |
| **Voice** (shared) | — | Imported by all generators |

---

### Key Extraction Principles

1. **Quote first, paraphrase only when necessary**
2. **Preserve original language** — it's the product
3. **Tag everything with source** — traceability
4. **Translate technical → human** — but keep both
5. **Flag content richness** — know when to add context manually
6. **Richer than any platform needs** — inventory is the superset

---

### What the Strategist Does

1. Reviews all inventory items
2. Filters out weak content (score < 3)
3. Matches each item to best format
4. Ranks by engagement potential
5. Outputs prioritized queue with format assignments

---

### What the Generator Does

1. Takes single inventory item + assigned format
2. Applies voice rules
3. Applies format mechanics
4. Outputs 3 variations
5. Each variation has different hook style
6. JSON output for automation

---

### Multi-Source Design

Same inventory schema, different extractors:

| Source | Extractor focuses on | Evidence type |
|--------|---------------------|---------------|
| YouTube transcript | Quotes, stories, frameworks, hooks | Timestamps |
| GitHub repo | Decisions, problems solved, data points, patterns | File references, metrics |
| Conversation | Insights, debates, questions, stories-in-passing | Speaker labels, context |

**The inventory is the universal interface.** Add sources without changing downstream. Add platforms without re-extracting.