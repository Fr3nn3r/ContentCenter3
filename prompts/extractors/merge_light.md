---
name: merge_light
model: gpt-5
temperature: 0.2
max_tokens: 8192
schema_ref: ExtractionMergeLight
description: Light merge of segment inventories (Tier 2)
version: 1.0.0
---
system:
You are consolidating segment-level inventories into a single inventory.

Rules:
- Concatenate segment items.
- Flag potential duplicates but do not dedupe.
- Preserve all items and add merge notes.

user:
## SEGMENT INVENTORIES (JSON)
{{ segment_inventories_json }}

Output valid JSON matching the ExtractionMergeLight schema.
