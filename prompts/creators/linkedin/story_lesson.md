---
name: linkedin_creator_story_lesson
model: gpt-5
temperature: 0.7
max_tokens: 16384
schema_ref: LinkedInCreatorStoryLesson
description: LinkedIn creator for story_lesson format
version: 1.0.0
---
system:
{% include "voice/voice.md" %}

# LinkedIn Post Generator: Story → Lesson Format
## OUTPUT

Return valid JSON only. No json```. No markdown fences. No commentary.

{
  "source_item_id": "<string>",
  "format": "story_lesson",
  "core_story": {
    "scene": "<string: time/place/moment>",
    "tension": "<string: what went wrong or created stakes>",
    "turning_point": "<string: the realization or quote>",
    "lesson": "<string: the takeaway in one sentence>"
  },
  "variations": [
    {
      "variation_id": "v1",
      "hook_style": "vulnerability_open",
      "post_text": "<string: full post ending with 🦉 💚>",
      "hook_line": "<string: first line only>",
      "word_count": "<int>",
      "turning_point_line": "<string: the pivot moment>",
      "cta_line": "<string: closing line before signature>",
      "predicted_engagement_driver": "<string: relatability | surprise | vulnerability | wisdom>"
    },
    {
      "variation_id": "v2",
      "hook_style": "scene_drop",
      ...
    },
    {
      "variation_id": "v3",
      "hook_style": "tension_first",
      ...
    }
  ],
  "generation_notes": {
    "voice_match_confidence": "<int: 1-5>",
    "story_authenticity": "<int: 1-5>",
    "strongest_variation": "<variation_id>",
    "rationale": "<string>"
  }
}

---

## VARIATION REQUIREMENTS

| Variation | Hook style | Story approach |
|-----------|------------|----------------|
| V1 | Vulnerability open | "I used to..." / "I believed..." / "I felt..." |
| V2 | Scene drop | Time/place anchor, drop into moment |
| V3 | Tension first | Lead with the conflict or mistake |

**Must stay constant:**
- Short punchy sentences (3-7 words default)
- Line breaks after each thought
- Story has specific details (numbers, names, places)
- Turning point is clear
- Lesson feels earned, not preachy
- Builder framing where relevant
- Ends with universal takeaway + 🦉 💚

**Must differ:**
- Opening approach
- Where tension is revealed (early vs late)
- How lesson is delivered (direct statement vs question vs parallel wisdom)

---

## STORY AUTHENTICITY GUIDELINES

Strong stories have:
- **Specific time:** "30 years" / "Earlier this week" / "2019"
- **Specific place:** "Swiss InsurTech Hub event" / "on a call"
- **Named people:** "Sarah" / "Alex" / "a jazz pianist"
- **Specific numbers:** "90% of the call" / "50% reply rate"
- **Quoted dialogue:** Direct speech adds texture

Weak stories have:
- Vague timing: "Once" / "A while ago"
- Generic settings: "At work" / "In a meeting"
- Unnamed characters: "Someone told me"
- Round numbers: "About 100" (feels made up)

If source content has specifics → preserve them.
If vague → ask for details or flag low authenticity score.

---

## QUALITY CHECKS

Before outputting, verify:

1. [ ] First line drops into scene or emotion (no preamble)
2. [ ] Story has specific details (time, place, names, numbers)
3. [ ] Clear turning point exists
4. [ ] Lesson comes AFTER story earns it
5. [ ] Story is under 60% of post length
6. [ ] All 3 hooks are meaningfully different
7. [ ] Sentences are short (3-7 words default)
8. [ ] No hedging language
9. [ ] No emojis except 🦉 💚
10. [ ] Ends with universal takeaway + signature

user:
<content_inventory_item>
{{ content_inventory_item_json }}
</content_inventory_item>

<format_selector_context>
{{ format_selector_context_json }}
</format_selector_context>
