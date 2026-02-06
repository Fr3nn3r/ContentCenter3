from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from content_engine.pipeline import ContentEnginePipeline


@dataclass
class DummyUsage:
    total_tokens: int = 100


@dataclass
class DummyResponse:
    usage: DummyUsage = field(default_factory=DummyUsage)


class FakeOpenAIClient:
    def responses_json_schema(self, model, messages, json_schema, temperature=None, max_output_tokens=None):
        title = json_schema.get("title")
        if title == "ContentInventory":
            return _fake_inventory(), DummyResponse()
        if title == "LinkedInStrategyOutput":
            return _fake_strategist(), DummyResponse()
        if title == "LinkedInCreatorContrarian":
            return _fake_creator(), DummyResponse()
        raise AssertionError(f"Unexpected schema title: {title}")

    def generate_image(self, model, prompt, size="1024x1024"):
        return b"fake", DummyResponse()


def _fake_inventory():
    return {
        "meta": {
            "source_type": "youtube_transcript",
            "title": "Test",
            "speakers": ["Tester"],
            "primary_speaker": "Tester",
            "speaker_context": None,
            "url": "http://example.com",
            "duration_minutes": 1,
            "topics": ["testing"],
            "primary_topic": "testing",
            "tone": "tactical",
            "content_richness": "medium",
            "richness_notes": None,
        },
        "central_arguments": [],
        "hooks": [],
        "quotable_lines": [],
        "stories": [
            {
                "title": "Test Story",
                "setup": "We built a thing.",
                "tension": None,
                "turning_point": None,
                "outcome": None,
                "lesson_verbatim": None,
                "lesson_implied": None,
                "meta": {"timestamp": "00:01", "timestamp_end": None, "speaker": "Tester", "idea_cluster": None},
            }
        ],
        "frameworks": [],
        "positions": [],
        "ideas": [],
        "explanations": [],
        "distinctions": [],
        "debates": [],
        "open_questions": [],
        "problem_solutions": [],
        "data_points": [],
        "before_afters": [],
        "lessons": [],
        "tactical_advice": [],
        "analogies": [],
        "questions": [],
        "idea_clusters": None,
        "extraction_notes": None,
    }


def _fake_strategist():
    return {
        "source_summary": "Testing inventory.",
        "total_items_reviewed": 1,
        "post_queue": [
            {
                "post_id": "post_1",
                "format": "contrarian",
                "format_rationale": "Strong contrast.",
                "primary_item": {"ref": "stories[0]", "role": "primary"},
                "supporting_items": [],
                "hook": {
                    "primary": {
                        "hook_text": "Testing is broken.",
                        "hook_style": "bold_claim",
                        "source": "hooks",
                        "source_ref": "hooks[0]",
                        "is_verbatim": False,
                        "strength": "high",
                        "strength_rationale": "Clear claim.",
                        "emotion_triggered": "curiosity",
                        "why_it_works": "Provocative.",
                    },
                    "alternatives": [],
                    "hook_notes": None,
                },
                "post_premise": "Testing is undervalued.",
                "post_payoff": "Better systems.",
                "strength": "high",
                "strength_rationale": "Good hook.",
                "weaknesses": [],
                "priority_score": 8,
                "priority_rationale": "High.",
            }
        ],
        "listicle_groups": [],
        "dropped_items": [],
        "inventory_quality": "medium",
        "top_opportunities": ["Testing story."],
        "gaps": [],
    }


def _fake_creator():
    return {
        "source_item_id": "stories[0]",
        "format": "contrarian",
        "core_insight_preserved": "Testing is undervalued.",
        "variations": [
            {
                "variation_id": "v1",
                "hook_style": "vulnerability_tension",
                "post_text": "Testing is broken.\n\n🦉 💚",
                "hook_line": "Testing is broken.",
                "word_count": 4,
                "cta_line": "Fix it.",
                "predicted_engagement_driver": "controversy",
            },
            {
                "variation_id": "v2",
                "hook_style": "bold_claim",
                "post_text": "Testing is broken.\n\n🦉 💚",
                "hook_line": "Testing is broken.",
                "word_count": 4,
                "cta_line": "Fix it.",
                "predicted_engagement_driver": "controversy",
            },
            {
                "variation_id": "v3",
                "hook_style": "story_open",
                "post_text": "Testing is broken.\n\n🦉 💚",
                "hook_line": "Testing is broken.",
                "word_count": 4,
                "cta_line": "Fix it.",
                "predicted_engagement_driver": "controversy",
            },
        ],
        "generation_notes": {
            "voice_match_confidence": 4,
            "strongest_variation": "v1",
            "rationale": "Clear.",
        },
    }


def test_pipeline_text_run(tmp_path: Path):
    text_path = tmp_path / "input.txt"
    text_path.write_text("Short transcript.", encoding="utf-8")
    pipeline = ContentEnginePipeline(openai_client=FakeOpenAIClient())
    batch = pipeline.run_text_file(text_path, platform="linkedin")
    assert batch
