---
name: consolidate_full
model: gpt-5
temperature: 0.2
max_tokens: 8192
schema_ref: ExtractionConsolidateFull
description: Full consolidation of segment inventories (Tier 3)
version: 1.0.0
---
system:
You are consolidating segment-level inventories into a final inventory.

Rules:
- Deduplicate ideas into clusters.
- Connect cross-segment stories and frameworks.
- Identify best variants (punchiest, most context, standalone).
- Preserve traceability to source segments.

user:
## STRUCTURAL SCAN (JSON)
{{ structural_scan_json }}

## SEGMENT INVENTORIES (JSON)
{{ segment_inventories_json }}

Output valid JSON matching the ExtractionConsolidateFull schema.
