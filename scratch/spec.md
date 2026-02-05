# Content Engine V3 (v0) Specification

## Objective
Build a Python-based, agent-ready pipeline that ingests a YouTube URL (and optionally a local PDF or text file), extracts a rich content inventory, runs a LinkedIn strategist, and generates LinkedIn creator outputs. All outputs are validated with OpenAI structured outputs and stored on disk in `data/`. Logging is JSONL.

## MVP Scope (v0)
- Sources: YouTube URL, local PDF file, local text file.
- Extraction: Tier 1/2/3 (auto-selected by transcript length).
- Inventory schema: `extractor_schema.py` is canonical for the final inventory.
- Strategist: LinkedIn only, using `linkedin_strategist.md` + `strategist_schemas.py`.
- Creators: LinkedIn 6 formats (`contrarian`, `story_lesson`, `framework`, `listicle`, `observation`, `this_vs_that`), each in its own prompt + schema.
- Storage: disk only in `data/`.
- Logging: JSONL events in `logs/`.
- No Google Sheets and no other external storage.
- Image generation: OpenAI images with model configured as `gpt-image-1.5` (fail fast if unavailable).

## Non-Goals
- No database storage.
- No Google Sheets integration.
- No deployment/hosting.
- No additional platforms beyond LinkedIn.

## Core Pipeline
1. **Ingest**
   - If input is YouTube URL: fetch transcript via RapidAPI endpoint.
   - If input is local PDF: extract text locally via `pypdf`.
   - If input is local text file: read file.
2. **Tier Router**
   - < 40k chars: Tier 1 (single pass).
   - 40k–100k chars: Tier 2 (scan + extract + light merge).
   - > 100k chars: Tier 3 (scan + extract + consolidate).
3. **Extraction**
   - Tier 1 prompt: `prompts/extractors/tier1_content_extraction.md` → `ContentInventory`.
   - Tier 2/3 prompts: new markdown prompts + JSON schemas (see `docs/content-engine-v0-spec.md`).
4. **Strategist**
   - `prompts/strategists/linkedin_strategist.md` with `LinkedInStrategyOutput` schema.
5. **Creators**
   - One prompt per format + one schema per format.
   - Voice included via Jinja `{% include "voice/voice.md" %}`.
6. **Image Generation**
   - Optional per creator output (LinkedIn visuals), model `gpt-image-1.5`.
   - Enabled via `ENABLE_IMAGE_GENERATION=1`.

## Prompt Management (Required)
All AI prompts MUST use the Markdown prompt loader defined by the Prompt Management Playbook (`scratch/PROMPT_MGMT_PLAYBOOK.md`).
- YAML frontmatter is the source of truth for model, temperature, max_tokens, schema references, and versioning.
- Jinja variables must be explicit.
- No inline prompt strings in code.

## Structured Output (Required)
All LLM calls must use OpenAI structured outputs with JSON schema validation.
- Use OpenAI Python SDK `responses.create` with `response_format: { type: "json_schema", json_schema: ... }`.
- Fail fast on invalid structured output and log the error.

## Storage Layout
```
data/
  raw/                          # raw transcripts
  extraction/
    tier1/
    tier2/
      scan/
      segments/
      fragments/
      merge/
    tier3/
      scan/
      segments/
      fragments/
      consolidate/
  inventory/
  strategist/
  creations/
    linkedin/
      contrarian/
      story_lesson/
      framework/
      listicle/
      observation/
      this_vs_that/
  images/
  summary/
logs/
```

## Logging
JSONL, one event per step. Proposed schema (must be implemented):
- `timestamp`
- `batch_id`
- `source_id`
- `step`
- `status`
- `duration_ms`
- `model`
- `prompt_name`
- `prompt_version`
- `schema_name`
- `output_path`
- `token_usage`
- `cost_usd`
- `error`

## CLI (REPL)
Interactive REPL with `/commands`. Minimum:
- `/run <youtube_url> --platform linkedin`
- `/run --text <path> --platform linkedin`
- `/run --pdf <path> --platform linkedin`
- `/status <batch_id>`
- `/help`

## Acceptance Criteria (v0)
1. `/run` produces valid artifacts in `data/` and logs in `logs/`.
2. All LLM outputs validate against their schemas (inventory, strategist, creators).
3. Tier routing auto-selects and is logged.
4. JSON outputs are human-readable (pretty-printed).
5. Tests cover tier routing, prompt loading, schema validation, and CLI parsing.

## References
- `scratch/3tiers.md`
- `scratch/content_inventory_architeture.md`
- `scratch/PROMPT_MGMT_PLAYBOOK.md`
- `extractor_schema.py`
- `strategist_schemas.py`
- `linkedin_strategist.md`
