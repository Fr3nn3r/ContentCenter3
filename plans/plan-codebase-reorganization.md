# Codebase Reorganization Plan

## Current Issues

### 1. Root Level Clutter (17 Python scripts)
The root directory has become a dumping ground for scripts:

| Script | Purpose | Problem |
|--------|---------|---------|
| `generate_visuals.py` | Post 01 images | Should be organized |
| `generate_visuals_post02.py` ... `post06.py` | Post 02-06 images | 6 near-identical scripts |
| `generate_benchmark_visuals.py` | Benchmark kit images | Asset-specific |
| `generate_audit_visuals.py` | Audit visuals | Asset-specific |
| `generate_architecture_infographic.py` | Architecture diagram | Asset-specific |
| `create_benchmark_doc.py` | Benchmark kit DOCX | Asset-specific |
| `create_reference_architecture_docx.py` | Architecture DOCX | Asset-specific |
| `extract_ideas.py`, `generate_posts.py` | Content generation | Unclear purpose |
| `debug_gemini.py` | Debug utility | Should be in scripts/ |
| `extractor_schema.py`, `strategist_schemas.py` | Pydantic schemas | Should be in src/ |

### 2. Confusing docs/ Structure
```
docs/
├── prompts/           # LinkedIn post prompts (not engine prompts!)
├── drafts/            # Post drafts + visual briefs mixed
├── visuals/           # Images + markdown briefs mixed (54+ files)
├── content-strategy.md    # Strategy doc
├── branding-guidelines.md # Branding
├── content-engine-v0-spec.md  # Engine docs
└── ... (9 markdown files at root)
```

**Problems:**
- `docs/prompts/` vs `prompts/` naming collision
- `docs/visuals/` mixes images with markdown briefs
- No separation between engine docs and content production

### 3. Two Prompt Directories
- `prompts/` → Content engine prompts (extractors, strategists)
- `docs/prompts/` → LinkedIn post writing prompts

This is confusing because they serve completely different purposes.

### 4. No Clear Boundary
The codebase conflates two things:
1. **Content Engine** - The tool being built (src/, prompts/, schemas/)
2. **LinkedIn Content** - The content being produced (posts, visuals, strategy)

---

## Proposed Structure

```
ContentCenter3/
├── src/                              # Source code (unchanged)
│   └── content_engine/
├── prompts/                          # Engine prompts (unchanged)
│   ├── extractors/
│   ├── strategists/
│   ├── images/
│   └── voice/
├── schemas/                          # JSON schemas (unchanged)
├── tests/                            # Tests (unchanged)
├── data/                             # Pipeline outputs (unchanged)
│
├── docs/                             # PROJECT documentation only
│   ├── content-engine-v0-spec.md
│   ├── content-engine-v0-status.md
│   └── autonomous-work-order.md
│
├── content/                          # NEW: All LinkedIn content production
│   ├── strategy/                     # Strategy and research
│   │   ├── content-strategy.md
│   │   ├── content-research-plan.md
│   │   ├── internal-research-report.md
│   │   ├── external-research.md
│   │   └── branding-guidelines.md
│   │
│   ├── linkedin/                     # LinkedIn posts organized by number
│   │   ├── post-01-accuracy-lie/
│   │   │   ├── prompt.md
│   │   │   ├── drafts.md
│   │   │   ├── visual-briefs.md
│   │   │   └── images/
│   │   │       ├── A1_cracked_trophy.jpg
│   │   │       └── ...
│   │   ├── post-02-holdout/
│   │   ├── post-03-false-approvals/
│   │   ├── post-04-hybrid-architecture/
│   │   ├── post-05-deterministic-checks/
│   │   └── post-06-quality-gates/
│   │
│   └── assets/                       # Flagship assets
│       ├── benchmark-kit/
│       │   ├── document.md
│       │   ├── visual-briefs.md
│       │   └── images/
│       ├── reference-architecture/
│       │   ├── document.md
│       │   └── images/
│       └── audit-visuals/
│
├── scripts/                          # NEW: Utility scripts
│   ├── generate_post_visuals.py      # Consolidated visual generator
│   ├── generate_asset_visuals.py     # Asset image generator
│   └── debug_gemini.py
│
├── scratch/                          # Scratch work (unchanged)
└── (root files: CLAUDE.md, README.md, pyproject.toml, etc.)
```

---

## Migration Steps

### Phase 1: Create New Structure
```bash
mkdir -p content/strategy
mkdir -p content/linkedin
mkdir -p content/assets
mkdir -p scripts
```

### Phase 2: Move Strategy Documents
```bash
# From docs/ to content/strategy/
mv docs/content-strategy.md content/strategy/
mv docs/content-research-plan.md content/strategy/
mv docs/internal-research-report.md content/strategy/
mv docs/external-research.md content/strategy/
mv docs/branding-guidelines.md content/strategy/
```

### Phase 3: Organize LinkedIn Posts
For each post (01-06):
```bash
mkdir -p content/linkedin/post-01-accuracy-lie/images

# Move prompt
mv docs/prompts/linkedin-post-01-accuracy-lie.md content/linkedin/post-01-accuracy-lie/prompt.md

# Move drafts
mv docs/drafts/linkedin-post-01-accuracy-lie-drafts.md content/linkedin/post-01-accuracy-lie/drafts.md

# Move visual briefs
mv docs/drafts/linkedin-post-01-visual-briefs.md content/linkedin/post-01-accuracy-lie/visual-briefs.md

# Move images
mv docs/visuals/post01_*.jpg content/linkedin/post-01-accuracy-lie/images/
```

### Phase 4: Organize Flagship Assets
```bash
mkdir -p content/assets/benchmark-kit/images
mkdir -p content/assets/reference-architecture/images

# Move benchmark kit
mv docs/claims-idp-benchmark-kit.md content/assets/benchmark-kit/document.md
mv docs/visuals/benchmark-kit-visual-brief.md content/assets/benchmark-kit/visual-briefs.md

# Move reference architecture
mv docs/drafts/reference-architecture-claims-ai.md content/assets/reference-architecture/document.md
mv docs/visuals/claims-ai-reference-architecture.png content/assets/reference-architecture/images/
```

### Phase 5: Consolidate Scripts
```bash
# Move utility scripts
mv debug_gemini.py scripts/

# Remove redundant per-post scripts (after consolidating)
rm generate_visuals.py generate_visuals_post02.py ... generate_visuals_post06.py

# Create consolidated script
# scripts/generate_post_visuals.py --post 01
```

### Phase 6: Move Schemas to src/
```bash
mv extractor_schema.py src/content_engine/schemas/extractor.py
mv strategist_schemas.py src/content_engine/schemas/strategist.py
```

### Phase 7: Clean Up docs/
After migration, `docs/` should only contain:
- `content-engine-v0-spec.md`
- `content-engine-v0-status.md`
- `autonomous-work-order.md`

Remove empty directories:
- `docs/prompts/` (now in content/linkedin/)
- `docs/drafts/` (now in content/linkedin/)
- `docs/visuals/` (now distributed)

---

## Benefits

1. **Clear separation**: Engine code vs. produced content
2. **Self-contained posts**: Each post has its own folder with all assets
3. **Scalable**: Easy to add posts 07-15 following the pattern
4. **No root clutter**: Scripts organized in `scripts/`
5. **Findable**: `content/linkedin/post-03-false-approvals/` is obvious
6. **No naming collisions**: `prompts/` is only for engine prompts

---

## Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Breaking existing paths | Update CLAUDE.md with new paths |
| Git history disruption | Use `git mv` for moves |
| Script dependencies | Update imports after consolidation |

---

## Recommendation

Execute phases 1-4 first (file moves only, no code changes). This is low-risk and immediately improves organization.

Phases 5-6 (script consolidation, schema moves) can be done later as they require code changes.
