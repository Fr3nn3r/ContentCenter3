# Content Engine V3 (v0) — Full Plan

## Objective
Build an autonomous, agent-ready Python system that ingests a YouTube URL (and optionally a local PDF or text file), extracts a rich content inventory, runs a LinkedIn strategist, and generates LinkedIn creator outputs. All outputs are stored on disk in `data/`, with JSONL batch logging and strict OpenAI structured output validation.

## Context Files (authoritative references)
- `scratch/spec.md` (current working spec summary)
- `scratch/3tiers.md` (tiered extraction logic)
- `scratch/content_inventory_architeture.md` (inventory concepts, format libraries)
- `scratch/PROMPT_MGMT_PLAYBOOK.md` (prompt loader requirements)
- `extractor_schema.py` (canonical inventory schema)
- `strategist_schemas.py` (LinkedIn strategist schema)
- `linkedin_strategist.md` (LinkedIn strategist prompt)
- `tier1_content_extraction.md` (Tier 1 extraction prompt)
- `scratch/Content Engine V3 - Step 1.json` (RapidAPI endpoint)
- `scratch/Content Engine V3 - Step 3.json` (LinkedIn creator prompts)

## Non-Goals
- No database storage.
- No Google Sheets or other external storage.
- No additional platforms beyond LinkedIn.
- No deployment/hosting in v0.

## Guardrails
- **Prompt management is mandatory** for every AI call (Markdown prompt + frontmatter + Jinja).
- **Structured output is mandatory** for every AI call (OpenAI JSON schema).
- **No secrets in logs**. Never log `RAPIDAPI_KEY` or `OPENAI_API_KEY`.
- **No network access** besides RapidAPI for transcripts and OpenAI for LLM/image calls.

## System Architecture

### Pipeline Stages
1. **Ingest**
   - YouTube URL: fetch transcript from RapidAPI.
   - PDF file: local text extraction via `pypdf`.
   - Text file: read as-is.
2. **Tier Router**
   - < 40k chars → Tier 1
   - 40k–100k chars → Tier 2
   - > 100k chars → Tier 3
3. **Extraction**
   - Tier 1: single-pass `ContentInventory`
   - Tier 2: scan → segment extraction → light merge
   - Tier 3: scan → segment extraction → full consolidation
4. **Strategist**
   - LinkedIn only; uses `linkedin_strategist.md` + `LinkedInStrategyOutput`
5. **Creators**
   - Six LinkedIn formats (1 prompt + 1 schema each)
6. **Image Generation**
   - Optional, model configured as `gpt-image-1.5`
   - Enabled via `ENABLE_IMAGE_GENERATION=1`

## RapidAPI Transcript Ingestion
From `scratch/Content Engine V3 - Step 1.json`:
- Endpoint: `GET https://youtube-transcribe-fastest-youtube-transcriber.p.rapidapi.com/transcript`
- Query params: `url=<youtube_url>`
- Headers:
  - `x-rapidapi-host: youtube-transcribe-fastest-youtube-transcriber.p.rapidapi.com`
  - `x-rapidapi-key: ${RAPIDAPI_KEY}`

## Prompt Management (Required)
All prompts live as Markdown files with YAML frontmatter:
- `model`, `temperature`, `max_tokens`, `schema_ref`, `version`, `description`
- Jinja is used for variable injection
- Prompt loader must implement the playbook defined in `scratch/PROMPT_MGMT_PLAYBOOK.md`

## Structured Output (Required)
All AI calls use OpenAI structured outputs:
- `client.responses.create(...)`
- `response_format = { "type": "json_schema", "json_schema": ... }`
- Fail fast on schema violations.

## Schemas
Canonical schemas:
- `extractor_schema.py` → `ContentInventory`
- `strategist_schemas.py` → `LinkedInStrategyOutput`

New schemas to add:
- Tier 2/3 intermediates:
  - `schemas/extraction/extraction_structural_scan.json`
  - `schemas/extraction/extraction_segment.json`
  - `schemas/extraction/extraction_merge_light.json`
  - `schemas/extraction/extraction_consolidate_full.json`
- LinkedIn creators (one per format):
  - `schemas/linkedin/creator_contrarian.json`
  - `schemas/linkedin/creator_story_lesson.json`
  - `schemas/linkedin/creator_framework.json`
  - `schemas/linkedin/creator_listicle.json`
  - `schemas/linkedin/creator_observation.json`
  - `schemas/linkedin/creator_this_vs_that.json`

## Prompts
Prompt files (1 per format):
- `prompts/extractors/tier1_content_extraction.md` (existing)
- `prompts/extractors/structural_scan.md` (new)
- `prompts/extractors/extract_segment.md` (new)
- `prompts/extractors/merge_light.md` (new)
- `prompts/extractors/consolidate_full.md` (new)
- `prompts/strategists/linkedin_strategist.md` (existing)
- `prompts/creators/linkedin/contrarian.md`
- `prompts/creators/linkedin/story_lesson.md`
- `prompts/creators/linkedin/framework.md`
- `prompts/creators/linkedin/listicle.md`
- `prompts/creators/linkedin/observation.md`
- `prompts/creators/linkedin/this_vs_that.md`
- `prompts/voice/voice.md` (shared via Jinja include)

## Data Layout
```
data/
  raw/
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

## Logging (JSONL)
Required fields:
- `timestamp`, `batch_id`, `source_id`, `step`, `status`, `duration_ms`
- `model`, `prompt_name`, `prompt_version`, `schema_name`
- `output_path`, `token_usage`, `cost_usd`, `error`

## CLI (REPL)
REPL-style interface with `/commands`:
- `/run <youtube_url> --platform linkedin`
- `/run --text <path> --platform linkedin`
- `/run --pdf <path> --platform linkedin`
- `/status <batch_id>`
- `/help`

## Acceptance Criteria (v0)
1. `/run` completes end-to-end and writes artifacts to `data/` + JSONL logs.
2. All AI outputs validate against schemas.
3. Tier routing is auto-selected and logged.
4. JSON files are pretty-printed.
5. Tests run locally with mocked OpenAI responses.

## Testing Strategy
- Unit tests:
  - Tier router mapping.
  - Prompt loader parsing and Jinja rendering.
  - Schema validation for all outputs.
  - CLI command parsing.
- Integration tests (mocked OpenAI):
  - End-to-end run with fixed transcript.
  - Ensure disk artifacts are created.
  - Ensure JSONL logs are written and schema-conformant.
