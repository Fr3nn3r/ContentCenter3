from __future__ import annotations

import json
import os
import time
from pathlib import Path
from typing import Any, Iterable

from dotenv import load_dotenv

from content_engine.io.readers import read_pdf_file, read_text_file
from content_engine.io.youtube import fetch_transcript
from content_engine.utils.files import write_json, write_text
from content_engine.utils.ids import batch_id, source_id_from_text, source_id_from_url
from content_engine.utils.jsonl_logger import JsonlLogger
from content_engine.utils.gemini_client import GeminiClient
from content_engine.utils.openai_client import OpenAIClient
from content_engine.utils.paths import data_dir, logs_dir
from content_engine.utils.schema_loader import load_schema
from content_engine.utils.tier_router import ExtractionTier, select_tier
from context_builder.utils.prompt_loader import load_prompt


class PipelineError(RuntimeError):
    pass


class ContentEnginePipeline:
    def __init__(
        self,
        openai_client: OpenAIClient | None = None,
        gemini_client: GeminiClient | None = None,
    ):
        load_dotenv()
        self.openai = openai_client or OpenAIClient()
        self._gemini: GeminiClient | None = gemini_client

    def run_youtube(self, url: str, platform: str = "linkedin") -> str:
        b_id = batch_id()
        log = JsonlLogger(logs_dir() / f"{b_id}.jsonl")
        source_id = source_id_from_url(url)
        start = time.time()

        rapid_key = os.getenv("RAPIDAPI_KEY")
        if not rapid_key:
            raise PipelineError("RAPIDAPI_KEY is required in environment.")

        log.log(
            {
                "batch_id": b_id,
                "source_id": source_id,
                "step": "ingest_youtube",
                "status": "started",
            }
        )

        response = fetch_transcript(url, rapid_key)
        transcript_text = _extract_transcript_text(response)
        write_text(data_dir() / "raw" / f"{source_id}.txt", transcript_text)
        write_json(data_dir() / "raw" / f"{source_id}.json", response)

        log.log(
            {
                "batch_id": b_id,
                "source_id": source_id,
                "step": "ingest_youtube",
                "status": "completed",
                "duration_ms": int((time.time() - start) * 1000),
                "output_path": str(data_dir() / "raw" / f"{source_id}.txt"),
            }
        )

        return self._run_from_transcript(
            transcript_text=transcript_text,
            source_id=source_id,
            batch_id=b_id,
            platform=platform,
            source_meta={
                "url": url,
                "title": None,
                "speakers": None,
                "duration_minutes": None,
                "source_type": "youtube_transcript",
            },
        )

    def run_text_file(self, path: Path, platform: str = "linkedin") -> str:
        b_id = batch_id()
        log = JsonlLogger(logs_dir() / f"{b_id}.jsonl")
        text = read_text_file(path)
        source_id = source_id_from_text(text)
        write_text(data_dir() / "raw" / f"{source_id}.txt", text)
        log.log(
            {
                "batch_id": b_id,
                "source_id": source_id,
                "step": "ingest_text",
                "status": "completed",
                "output_path": str(data_dir() / "raw" / f"{source_id}.txt"),
            }
        )
        return self._run_from_transcript(
            transcript_text=text,
            source_id=source_id,
            batch_id=b_id,
            platform=platform,
            source_meta={
                "url": None,
                "title": path.name,
                "speakers": None,
                "duration_minutes": None,
                "source_type": "conversation",
            },
        )

    def run_pdf_file(self, path: Path, platform: str = "linkedin") -> str:
        b_id = batch_id()
        log = JsonlLogger(logs_dir() / f"{b_id}.jsonl")
        text = read_pdf_file(path)
        source_id = source_id_from_text(text)
        write_text(data_dir() / "raw" / f"{source_id}.txt", text)
        log.log(
            {
                "batch_id": b_id,
                "source_id": source_id,
                "step": "ingest_pdf",
                "status": "completed",
                "output_path": str(data_dir() / "raw" / f"{source_id}.txt"),
            }
        )
        return self._run_from_transcript(
            transcript_text=text,
            source_id=source_id,
            batch_id=b_id,
            platform=platform,
            source_meta={
                "url": None,
                "title": path.name,
                "speakers": None,
                "duration_minutes": None,
                "source_type": "lecture",
            },
        )

    def _run_from_transcript(
        self,
        *,
        transcript_text: str,
        source_id: str,
        batch_id: str,
        platform: str,
        source_meta: dict[str, Any],
    ) -> str:
        log = JsonlLogger(logs_dir() / f"{batch_id}.jsonl")
        tier = select_tier(len(transcript_text))
        log.log(
            {
                "batch_id": batch_id,
                "source_id": source_id,
                "step": "tier_router",
                "status": "completed",
                "tier": tier,
                "char_count": len(transcript_text),
            }
        )

        inventory = self._extract_inventory(
            tier=tier,
            transcript_text=transcript_text,
            source_id=source_id,
            batch_id=batch_id,
            source_meta=source_meta,
        )

        write_json(data_dir() / "inventory" / f"{source_id}.json", inventory)

        strategist_output = self._run_strategist(
            inventory=inventory,
            source_id=source_id,
            batch_id=batch_id,
        )
        write_json(data_dir() / "strategist" / f"{source_id}.json", strategist_output)

        if platform != "linkedin":
            raise PipelineError(f"Unsupported platform: {platform}")

        creations = self._run_creators(
            inventory=inventory,
            strategist_output=strategist_output,
            source_id=source_id,
            batch_id=batch_id,
        )

        _write_run_summary(
            batch_id=batch_id,
            source_id=source_id,
            tier=tier,
            inventory=inventory,
            strategist_output=strategist_output,
            creations=creations,
        )

        return batch_id

    def _extract_inventory(
        self,
        *,
        tier: ExtractionTier,
        transcript_text: str,
        source_id: str,
        batch_id: str,
        source_meta: dict[str, Any],
    ) -> dict[str, Any]:
        if tier == ExtractionTier.TIER1:
            return self._extract_tier1(transcript_text, source_id, batch_id, source_meta)
        if tier == ExtractionTier.TIER2:
            return self._extract_tier2(transcript_text, source_id, batch_id, source_meta)
        return self._extract_tier3(transcript_text, source_id, batch_id, source_meta)

    def _extract_tier1(
        self,
        transcript_text: str,
        source_id: str,
        batch_id: str,
        source_meta: dict[str, Any],
    ) -> dict[str, Any]:
        prompt = load_prompt(
            "extractors/tier1_content_extraction",
            title=source_meta.get("title") or "Unknown",
            speakers=source_meta.get("speakers") or "Unknown",
            url=source_meta.get("url") or "Unknown",
            duration_minutes=source_meta.get("duration_minutes") or 0,
            context="",
            transcript=transcript_text,
        )
        schema = load_schema(prompt.config["schema_ref"])
        result, raw = self.openai.responses_json_schema(
            model=prompt.config["model"],
            messages=prompt.messages,
            json_schema=schema,
            temperature=prompt.config.get("temperature"),
            max_output_tokens=prompt.config.get("max_tokens"),
        )
        inventory = _ensure_json(result)
        out_path = data_dir() / "extraction" / "tier1" / f"{source_id}.json"
        write_json(out_path, inventory)
        _log_openai_call(batch_id, source_id, "extract_tier1", prompt, raw, output_path=str(out_path))
        return inventory

    def _extract_tier2(
        self,
        transcript_text: str,
        source_id: str,
        batch_id: str,
        source_meta: dict[str, Any],
    ) -> dict[str, Any]:
        scan_prompt = load_prompt(
            "extractors/structural_scan",
            title=source_meta.get("title") or "Unknown",
            speakers=source_meta.get("speakers") or "Unknown",
            url=source_meta.get("url") or "Unknown",
            duration_minutes=source_meta.get("duration_minutes") or 0,
            transcript=transcript_text,
        )
        scan_schema = load_schema(scan_prompt.config["schema_ref"])
        scan_result, scan_raw = self.openai.responses_json_schema(
            model=scan_prompt.config["model"],
            messages=scan_prompt.messages,
            json_schema=scan_schema,
            temperature=scan_prompt.config.get("temperature"),
            max_output_tokens=scan_prompt.config.get("max_tokens"),
        )
        scan = _ensure_json(scan_result)
        scan_path = data_dir() / "extraction" / "tier2" / "scan" / f"{source_id}.json"
        write_json(scan_path, scan)
        _log_openai_call(batch_id, source_id, "structural_scan", scan_prompt, scan_raw, output_path=str(scan_path))

        segments = scan.get("segments", [])
        segment_texts = _split_into_segments(transcript_text, len(segments) or 1)
        segment_outputs = []
        for idx, seg in enumerate(segments or [{"id": 1, "range": "00:00 - end", "topic": "Unknown"}]):
            segment_text = segment_texts[idx] if idx < len(segment_texts) else ""
            segment_text_path = data_dir() / "extraction" / "tier2" / "segments" / f"{source_id}_seg_{idx+1}.txt"
            write_text(segment_text_path, segment_text)
            prev_summary = segments[idx - 1].get("summary") if idx > 0 and idx - 1 < len(segments) else ""
            next_summary = segments[idx + 1].get("summary") if idx + 1 < len(segments) else ""
            seg_prompt = load_prompt(
                "extractors/extract_segment",
                segment_id=seg.get("id", idx + 1),
                segment_range=seg.get("range", ""),
                segment_topic=seg.get("topic", ""),
                content_types=seg.get("content_types", []),
                prev_summary=prev_summary,
                next_summary=next_summary,
                segment_transcript=segment_text,
            )
            seg_schema = load_schema(seg_prompt.config["schema_ref"])
            seg_result, seg_raw = self.openai.responses_json_schema(
                model=seg_prompt.config["model"],
                messages=seg_prompt.messages,
                json_schema=seg_schema,
                temperature=seg_prompt.config.get("temperature"),
                max_output_tokens=seg_prompt.config.get("max_tokens"),
            )
            segment_output = _ensure_json(seg_result)
            segment_outputs.append(segment_output)
            seg_path = data_dir() / "extraction" / "tier2" / "fragments" / f"{source_id}_seg_{idx+1}.json"
            write_json(seg_path, segment_output)
            _log_openai_call(batch_id, source_id, "extract_segment", seg_prompt, seg_raw, output_path=str(seg_path))

        merge_prompt = load_prompt(
            "extractors/merge_light",
            segment_inventories_json=json.dumps(segment_outputs, ensure_ascii=False),
        )
        merge_schema = load_schema(merge_prompt.config["schema_ref"])
        merge_result, merge_raw = self.openai.responses_json_schema(
            model=merge_prompt.config["model"],
            messages=merge_prompt.messages,
            json_schema=merge_schema,
            temperature=merge_prompt.config.get("temperature"),
            max_output_tokens=merge_prompt.config.get("max_tokens"),
        )
        merged = _ensure_json(merge_result)
        merge_path = data_dir() / "extraction" / "tier2" / "merge" / f"{source_id}.json"
        write_json(merge_path, merged)
        _log_openai_call(batch_id, source_id, "merge_light", merge_prompt, merge_raw, output_path=str(merge_path))

        return _normalize_inventory_from_fragment(merged.get("inventory", {}), source_meta)

    def _extract_tier3(
        self,
        transcript_text: str,
        source_id: str,
        batch_id: str,
        source_meta: dict[str, Any],
    ) -> dict[str, Any]:
        scan_prompt = load_prompt(
            "extractors/structural_scan",
            title=source_meta.get("title") or "Unknown",
            speakers=source_meta.get("speakers") or "Unknown",
            url=source_meta.get("url") or "Unknown",
            duration_minutes=source_meta.get("duration_minutes") or 0,
            transcript=transcript_text,
        )
        scan_schema = load_schema(scan_prompt.config["schema_ref"])
        scan_result, scan_raw = self.openai.responses_json_schema(
            model=scan_prompt.config["model"],
            messages=scan_prompt.messages,
            json_schema=scan_schema,
            temperature=scan_prompt.config.get("temperature"),
            max_output_tokens=scan_prompt.config.get("max_tokens"),
        )
        scan = _ensure_json(scan_result)
        scan_path = data_dir() / "extraction" / "tier3" / "scan" / f"{source_id}.json"
        write_json(scan_path, scan)
        _log_openai_call(batch_id, source_id, "structural_scan", scan_prompt, scan_raw, output_path=str(scan_path))

        segments = scan.get("segments", [])
        segment_texts = _split_into_segments(transcript_text, len(segments) or 1)
        segment_outputs = []
        for idx, seg in enumerate(segments or [{"id": 1, "range": "00:00 - end", "topic": "Unknown"}]):
            segment_text = segment_texts[idx] if idx < len(segment_texts) else ""
            segment_text_path = data_dir() / "extraction" / "tier3" / "segments" / f"{source_id}_seg_{idx+1}.txt"
            write_text(segment_text_path, segment_text)
            prev_summary = segments[idx - 1].get("summary") if idx > 0 and idx - 1 < len(segments) else ""
            next_summary = segments[idx + 1].get("summary") if idx + 1 < len(segments) else ""
            seg_prompt = load_prompt(
                "extractors/extract_segment",
                segment_id=seg.get("id", idx + 1),
                segment_range=seg.get("range", ""),
                segment_topic=seg.get("topic", ""),
                content_types=seg.get("content_types", []),
                prev_summary=prev_summary,
                next_summary=next_summary,
                segment_transcript=segment_text,
            )
            seg_schema = load_schema(seg_prompt.config["schema_ref"])
            seg_result, seg_raw = self.openai.responses_json_schema(
                model=seg_prompt.config["model"],
                messages=seg_prompt.messages,
                json_schema=seg_schema,
                temperature=seg_prompt.config.get("temperature"),
                max_output_tokens=seg_prompt.config.get("max_tokens"),
            )
            segment_output = _ensure_json(seg_result)
            segment_outputs.append(segment_output)
            seg_path = data_dir() / "extraction" / "tier3" / "fragments" / f"{source_id}_seg_{idx+1}.json"
            write_json(seg_path, segment_output)
            _log_openai_call(batch_id, source_id, "extract_segment", seg_prompt, seg_raw, output_path=str(seg_path))

        consolidate_prompt = load_prompt(
            "extractors/consolidate_full",
            structural_scan_json=json.dumps(scan, ensure_ascii=False),
            segment_inventories_json=json.dumps(segment_outputs, ensure_ascii=False),
        )
        consolidate_schema = load_schema(consolidate_prompt.config["schema_ref"])
        consolidate_result, consolidate_raw = self.openai.responses_json_schema(
            model=consolidate_prompt.config["model"],
            messages=consolidate_prompt.messages,
            json_schema=consolidate_schema,
            temperature=consolidate_prompt.config.get("temperature"),
            max_output_tokens=consolidate_prompt.config.get("max_tokens"),
        )
        consolidated = _ensure_json(consolidate_result)
        consolidate_path = data_dir() / "extraction" / "tier3" / "consolidate" / f"{source_id}.json"
        write_json(consolidate_path, consolidated)
        _log_openai_call(
            batch_id,
            source_id,
            "consolidate_full",
            consolidate_prompt,
            consolidate_raw,
            output_path=str(consolidate_path),
        )

        return _normalize_inventory_from_fragment(consolidated.get("inventory", {}), source_meta)

    def _run_strategist(
        self, *, inventory: dict[str, Any], source_id: str, batch_id: str
    ) -> dict[str, Any]:
        meta = inventory.get("meta", {})
        prompt = load_prompt(
            "strategists/linkedin_strategist",
            source_title=meta.get("title", "Unknown"),
            speakers=", ".join(meta.get("speakers") or []) if isinstance(meta.get("speakers"), list) else meta.get("speakers", "Unknown"),
            primary_topic=meta.get("primary_topic", "Unknown"),
            duration_minutes=meta.get("duration_minutes", 0),
            content_richness=meta.get("content_richness", "medium"),
            inventory_json=json.dumps(inventory, ensure_ascii=False),
        )
        schema = load_schema(prompt.config["schema_ref"])
        result, raw = self.openai.responses_json_schema(
            model=prompt.config["model"],
            messages=prompt.messages,
            json_schema=schema,
            temperature=prompt.config.get("temperature"),
            max_output_tokens=prompt.config.get("max_tokens"),
        )
        strategist_output = _ensure_json(result)
        _log_openai_call(batch_id, source_id, "strategist_linkedin", prompt, raw, output_path=str(data_dir() / "strategist" / f"{source_id}.json"))
        return strategist_output

    def _run_creators(
        self,
        *,
        inventory: dict[str, Any],
        strategist_output: dict[str, Any],
        source_id: str,
        batch_id: str,
    ) -> list[dict[str, Any]]:
        creations = []
        queue = strategist_output.get("post_queue", [])
        for idx, item in enumerate(queue):
            fmt = item.get("format")
            if not fmt:
                continue
            ref = item.get("primary_item", {}).get("ref")
            content_item = _resolve_inventory_ref(inventory, ref)
            if content_item is None:
                continue
            prompt = load_prompt(
                f"creators/linkedin/{fmt}",
                content_inventory_item_json=json.dumps(content_item, ensure_ascii=False),
                format_selector_context_json=json.dumps(item, ensure_ascii=False),
            )
            schema = load_schema(prompt.config["schema_ref"])
            result, raw = self.openai.responses_json_schema(
                model=prompt.config["model"],
                messages=prompt.messages,
                json_schema=schema,
                temperature=prompt.config.get("temperature"),
                max_output_tokens=prompt.config.get("max_tokens"),
            )
            output = _ensure_json(result)
            out_path = data_dir() / "creations" / "linkedin" / fmt / f"{source_id}_{idx+1}.json"
            write_json(out_path, output)
            _log_openai_call(batch_id, source_id, f"creator_{fmt}", prompt, raw, output_path=str(out_path))
            creations.append(output)
        if os.getenv("ENABLE_IMAGE_GENERATION") == "1":
            self._generate_images(creations, source_id, batch_id)
        return creations

    def _generate_images(self, creations: list[dict[str, Any]], source_id: str, batch_id: str) -> None:
        # Lazy-initialize Gemini client when needed
        if self._gemini is None:
            self._gemini = GeminiClient()

        for idx, creation in enumerate(creations):
            post_text = _select_post_text(creation)
            if not post_text:
                continue
            prompt = load_prompt(
                "images/linkedin_infographic",
                post_text=post_text,
            )
            image_bytes, raw = self._gemini.generate_image(
                model=prompt.config.get("model", "gemini-3-pro-image-preview"),
                prompt=_messages_to_prompt(prompt.messages),
                aspect_ratio=prompt.config.get("aspect_ratio", "1:1"),
            )
            out_path = data_dir() / "images" / f"{source_id}_{idx+1}.png"
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_bytes(image_bytes)
            _log_gemini_call(batch_id, source_id, "image_generate", prompt, raw, output_path=str(out_path))


def _ensure_json(result: Any) -> dict[str, Any]:
    if isinstance(result, dict):
        return result
    if isinstance(result, str):
        return json.loads(result)
    raise PipelineError("Unable to parse JSON output from model.")


def _extract_transcript_text(response: dict[str, Any]) -> str:
    if isinstance(response, dict):
        if response.get("status") == "fail" and response.get("error"):
            raise PipelineError(f"RapidAPI transcript error: {response.get('error')}")
        if response.get("error") and isinstance(response["error"], str):
            raise PipelineError(f"RapidAPI transcript error: {response['error']}")
        # Supadata format: {"content": [{"text": "...", "offset": ..., "duration": ...}, ...]}
        content = response.get("content")
        if isinstance(content, list):
            parts = [seg["text"] for seg in content if isinstance(seg, dict) and "text" in seg]
            if parts:
                return " ".join(parts)
        # Supadata plain text format: {"content": "..."}
        if isinstance(content, str) and content:
            return content
        # Legacy format: {"text": "..."}
        if "text" in response and isinstance(response["text"], str):
            return response["text"]
        if "data" in response and isinstance(response["data"], dict):
            text = response["data"].get("text")
            if isinstance(text, str):
                return text
    raise PipelineError("Transcript text not found in RapidAPI response.")


def _split_into_segments(text: str, count: int) -> list[str]:
    if count <= 1:
        return [text]
    size = max(1, len(text) // count)
    segments = [text[i : i + size] for i in range(0, len(text), size)]
    return segments[:count]


def _normalize_inventory_from_fragment(fragment: dict[str, Any], source_meta: dict[str, Any]) -> dict[str, Any]:
    meta = {
        "source_type": source_meta.get("source_type", "youtube_transcript"),
        "title": source_meta.get("title"),
        "speakers": source_meta.get("speakers"),
        "primary_speaker": None,
        "speaker_context": None,
        "url": source_meta.get("url"),
        "duration_minutes": source_meta.get("duration_minutes"),
        "topics": ["unknown"],
        "primary_topic": "unknown",
        "tone": "exploratory",
        "content_richness": "medium",
        "richness_notes": None,
    }
    return {"meta": meta, **fragment, "central_arguments": []}


def _resolve_inventory_ref(inventory: dict[str, Any], ref: str | None) -> dict[str, Any] | None:
    if not ref or "[" not in ref:
        return None
    section, rest = ref.split("[", 1)
    idx = int(rest.rstrip("]"))
    items = inventory.get(section, [])
    if idx < 0 or idx >= len(items):
        return None
    return items[idx]


def _log_openai_call(
    batch_id: str,
    source_id: str,
    step: str,
    prompt: Any,
    response: Any,
    output_path: str | None = None,
) -> None:
    usage = getattr(response, "usage", None)
    log = JsonlLogger(logs_dir() / f"{batch_id}.jsonl")
    log.log(
        {
            "batch_id": batch_id,
            "source_id": source_id,
            "step": step,
            "status": "completed",
            "model": prompt.config.get("model"),
            "prompt_name": prompt.config.get("name"),
            "prompt_version": prompt.config.get("version"),
            "schema_name": prompt.config.get("schema_ref"),
            "token_usage": getattr(usage, "total_tokens", None) if usage else None,
            "cost_usd": None,
            "output_path": output_path,
        }
    )


def _log_gemini_call(
    batch_id: str,
    source_id: str,
    step: str,
    prompt: Any,
    response: dict[str, Any],
    output_path: str | None = None,
) -> None:
    log = JsonlLogger(logs_dir() / f"{batch_id}.jsonl")
    log.log(
        {
            "batch_id": batch_id,
            "source_id": source_id,
            "step": step,
            "status": "completed",
            "model": response.get("model"),
            "prompt_name": prompt.config.get("name"),
            "prompt_version": prompt.config.get("version"),
            "aspect_ratio": response.get("aspect_ratio"),
            "response_text": response.get("response_text"),
            "output_path": output_path,
        }
    )


def _write_run_summary(
    *,
    batch_id: str,
    source_id: str,
    tier: str,
    inventory: dict[str, Any],
    strategist_output: dict[str, Any],
    creations: list[dict[str, Any]],
) -> None:
    summary_path = data_dir() / "summary" / f"{source_id}.md"
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    inv_counts = {k: len(v) for k, v in inventory.items() if isinstance(v, list)}
    post_count = len(strategist_output.get("post_queue", []))
    lines = [
        "# Content Engine Run Summary",
        f"- Batch ID: `{batch_id}`",
        f"- Source ID: `{source_id}`",
        f"- Tier: `{tier}`",
        "",
        "## Inventory Counts",
    ]
    for key, count in sorted(inv_counts.items()):
        lines.append(f"- {key}: {count}")
    lines.extend(
        [
            "",
            "## Strategist",
            f"- Posts queued: {post_count}",
            "",
            "## Creators",
            f"- Outputs generated: {len(creations)}",
        ]
    )
    summary_path.write_text("\n".join(lines) + "\n", encoding="utf-8")

def _messages_to_prompt(messages: list[dict[str, str]]) -> str:
    # Flatten system+user into a single prompt for image generation.
    parts = []
    for msg in messages:
        parts.append(f"{msg['role'].upper()}:\n{msg['content']}")
    return "\n\n".join(parts)


def _select_post_text(creation: dict[str, Any]) -> str | None:
    variations = creation.get("variations", [])
    if not variations:
        return None
    strongest = creation.get("generation_notes", {}).get("strongest_variation")
    if strongest:
        for v in variations:
            if v.get("variation_id") == strongest:
                return v.get("post_text")
    return variations[0].get("post_text")
