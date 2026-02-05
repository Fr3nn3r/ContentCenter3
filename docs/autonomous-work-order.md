# Task: Content Engine V3 (v0)

## Objective (1–2 sentences)
Deliver a Python MVP that ingests a YouTube URL (or local PDF/text file), extracts a content inventory, runs a LinkedIn strategist, and generates LinkedIn creator outputs using OpenAI structured outputs. All artifacts are written to disk with JSONL batch logging.

## Context (what to read first)
- Relevant files:
  - `scratch/spec.md`
  - `docs/content-engine-v0-spec.md`
  - `scratch/3tiers.md`
  - `scratch/content_inventory_architeture.md`
  - `scratch/PROMPT_MGMT_PLAYBOOK.md`
  - `extractor_schema.py`
  - `strategist_schemas.py`
  - `linkedin_strategist.md`
  - `tier1_content_extraction.md`
- Constraints from `AGENTS.md` apply.

## Non-goals (explicitly out of scope)
- No Google Sheets integration.
- No database storage.
- No additional platforms beyond LinkedIn.

## Guardrails
- No new production dependencies without approval.
- No network access beyond RapidAPI + OpenAI.
- Do not modify anything outside the workspace.

## Deliverables
1. Design note: `docs/content-engine-v0-spec.md`
2. Implementation: code changes + prompts + schemas
3. Tests: unit + integration with mocked OpenAI
4. Logging schema and JSONL output

## Acceptance criteria
- `/run` produces inventory, strategist, creator outputs in `data/`
- All outputs validate against JSON schemas
- Tier routing is auto-selected and logged
- JSON files are pretty-printed

## Verification commands
- `python -m pytest` (if configured)

## Progress reporting
- Maintain `docs/content-engine-v0-status.md` with:
  - plan
  - checklist
  - what changed
  - how verified
