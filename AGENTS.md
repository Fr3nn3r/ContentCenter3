# Agent Guardrails (Content Engine V3)

## Required Reading
- `scratch/spec.md`
- `docs/content-engine-v0-spec.md`
- `scratch/PROMPT_MGMT_PLAYBOOK.md`
- `scratch/extractor_schema.py`
- `scratch/strategist_schemas.py`

## Core Rules
- Use Markdown prompt files + YAML frontmatter for **every** AI call.
- Use OpenAI structured outputs (`json_schema`) for **every** AI call.
- Do **not** log secrets (RapidAPI keys, OpenAI keys).
- Store all artifacts under `data/` and logs under `logs/`.
- No external storage (Google Sheets, DBs) in v0.
- No network beyond RapidAPI transcript fetch and OpenAI API calls.

## Prompt Management
- Prompts live in `prompts/`.
- Use Jinja for variable injection.
- Include shared voice via `{% include "voice/voice.md" %}` in creator prompts.
- Do not inline prompt strings in code.

## Structured Output
Use OpenAI SDK `responses.create` with:
```
response_format={
  "type": "json_schema",
  "json_schema": ...
}
```
Invalid schema responses must fail fast and be logged.

## Output Layout
```
data/
  raw/
  extraction/
  inventory/
  strategist/
  creations/
  images/
logs/
```

## Logging (JSONL)
Each step must write one JSONL event with:
`timestamp`, `batch_id`, `source_id`, `step`, `status`, `duration_ms`, `model`,
`prompt_name`, `prompt_version`, `schema_name`, `output_path`, `token_usage`, `cost_usd`, `error`

## Testing
- Unit tests for tier routing, prompt loader, schema validation, CLI parsing.
- Integration tests with mocked OpenAI responses.

## CLI (REPL)
Minimum commands:
- `/run <youtube_url> --platform linkedin`
- `/run --text <path> --platform linkedin`
- `/run --pdf <path> --platform linkedin`
- `/status <batch_id>`
- `/help`
