from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from typing import Any


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def load_json_schema_from_file(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def load_pydantic_schema(module_path: Path, class_name: str) -> dict[str, Any]:
    spec = importlib.util.spec_from_file_location(module_path.stem, module_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load module: {module_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    model = getattr(module, class_name)
    if hasattr(model, "model_json_schema"):
        return model.model_json_schema()
    return model.schema()


def load_schema(schema_ref: str) -> dict[str, Any]:
    """
    Resolve schema references to JSON schema dicts.
    For canonical schemas:
      - ContentInventory -> extractor_schema.py
      - LinkedInStrategyOutput -> strategist_schemas.py
    For creator schemas:
      - LinkedInCreatorContrarian -> schemas/linkedin/creator_contrarian.json
    """
    root = _repo_root()
    if schema_ref == "ContentInventory":
        return load_pydantic_schema(root / "extractor_schema.py", "ContentInventory")
    if schema_ref == "LinkedInStrategyOutput":
        return load_pydantic_schema(root / "strategist_schemas.py", "LinkedInStrategyOutput")

    if schema_ref.startswith("LinkedInCreator"):
        suffix = schema_ref.replace("LinkedInCreator", "")
        # Convert CamelCase to snake_case format files
        snake = ""
        for i, ch in enumerate(suffix):
            if ch.isupper() and i > 0:
                snake += "_"
            snake += ch.lower()
        path = root / "schemas" / "linkedin" / f"creator_{snake}.json"
        return load_json_schema_from_file(path)

    if schema_ref == "ExtractionStructuralScan":
        return load_json_schema_from_file(root / "schemas" / "extraction" / "extraction_structural_scan.json")
    if schema_ref == "ExtractionSegment":
        return load_json_schema_from_file(root / "schemas" / "extraction" / "extraction_segment.json")
    if schema_ref == "ExtractionMergeLight":
        return load_json_schema_from_file(root / "schemas" / "extraction" / "extraction_merge_light.json")
    if schema_ref == "ExtractionConsolidateFull":
        return load_json_schema_from_file(root / "schemas" / "extraction" / "extraction_consolidate_full.json")

    raise ValueError(f"Unknown schema_ref: {schema_ref}")
