"""
Generate 9 LinkedIn post visuals for Post 04 using Gemini image generation.
Model: gemini-3-pro-image-preview
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("Set GEMINI_API_KEY or GOOGLE_API_KEY in .env file")

client = genai.Client(api_key=api_key)

OUTPUT_DIR = Path("docs/visuals")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

VISUALS = [
    {
        "id": "A1",
        "name": "cascade_funnel",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE THREE-TIER CASCADE" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A funnel diagram showing items flowing through three tiers.

THE FUNNEL:
- Wide at top, narrowing toward bottom
- Small circles/dots representing items entering from top

TIER 1 (top section, widest):
- Color: Teal (#0D7377)
- Label: "RULES"
- Exit arrow showing items leaving: "14%"
- Small text: "Instant. Free."

TIER 2 (middle section):
- Color: Medium blue (#4A90D9)
- Label: "KEYWORDS"
- Exit arrow showing items leaving: "43%"
- Small text: "Vocabulary."

TIER 3 (bottom, narrowest):
- Color: Hot pink (#FF4081)
- Label: "LLM"
- Remaining items: "43%"
- Small text: "Ambiguous only."

CALLOUT (side of funnel):
- Large text: "57% resolve before LLM"
- Bracket showing tiers 1+2 combined
- Color: Teal

OWL CHARACTER (bottom-right): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Satisfied expression, gesturing toward funnel.

CAPTION (bottom-left): "Each tier has a job" in charcoal.

Style: Clean, minimal, corporate, funnel/flow visualization."""
    },
    {
        "id": "A2",
        "name": "three_toolboxes",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "RIGHT TOOL, RIGHT JOB" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Three toolboxes in a row, each representing a tier.

TOOLBOX 1 (left):
- Classic toolbox shape
- Color: Teal (#0D7377)
- Label: "RULES"
- Tools visible: Ruler, checklist, exact patterns
- Subtext: "Known patterns"
- Badge: "100%"

TOOLBOX 2 (center):
- Classic toolbox shape
- Color: Medium blue (#4A90D9)
- Label: "KEYWORDS"
- Tools visible: Dictionary, globe, translation symbol
- Subtext: "Vocabulary"
- Badge: "DE/FR"

TOOLBOX 3 (right):
- Classic toolbox shape
- Color: Hot pink (#FF4081)
- Label: "LLM"
- Tools visible: Brain, lightbulb, question mark
- Subtext: "Ambiguity"
- Badge: "Reasoning"

ARROWS between toolboxes:
- Small arrows pointing left to right
- Text: "If not handled →"

OWL CHARACTER (bottom center): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Proud expression, arms wide presenting all three.

CAPTION (bottom): "Use each where it's strongest" in charcoal.

Style: Clean, minimal, corporate, organized tools theme."""
    },
    {
        "id": "A3",
        "name": "iteration_journey",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "HOW WE GOT HERE" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Horizontal timeline with three stops showing the iteration journey.

TIMELINE: Horizontal line with three circular stops.

STOP 1 (left, failed):
- Circle with hot pink (#FF4081) background
- Label above: "LLM-ONLY"
- Icon inside: Brain with X mark
- Text below: "Slow. Expensive. Inconsistent."
- Large red X indicating failure

STOP 2 (center, failed):
- Circle with teal (#0D7377) background
- Label above: "RULES-ONLY"
- Icon inside: Ruler with X mark
- Text below: "Brittle. Can't scale."
- Large red X indicating failure

STOP 3 (right, success):
- Circle with gradient or multi-colored (teal/blue/pink)
- Label above: "HYBRID"
- Icon inside: Combined symbols (ruler + book + brain)
- Text below: "Fast. Cheap. Reliable."
- Large green checkmark
- Glowing effect, highlighted

CONNECTING ARROWS: Arrows between stops showing progression.

OWL CHARACTER (at stop 3): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Victory pose, arms up, celebrating at the successful end.

CAPTION (bottom): "Third time's the architecture" in charcoal.

Style: Clean, minimal, corporate, journey/timeline theme."""
    },
    {
        "id": "B1",
        "name": "fifty_seven_split",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "WHERE ITEMS GO" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Large donut chart showing 57/43 split.

DONUT CHART:
- Large ring/donut in center

57% SEGMENT (larger):
- Color: Gradient from teal (#0D7377) to medium blue (#4A90D9)
- Label: "RULES + KEYWORDS"
- Icons nearby: Checkmark, "$0", "Instant"

43% SEGMENT (smaller):
- Color: Hot pink (#FF4081)
- Label: "LLM"
- Icons nearby: Brain, "$", clock

CENTER OF DONUT:
- Large text: "57%"
- Subtext: "No LLM"
- Bold, prominent

CALLOUTS:
- Arrow to 57%: "Free. Fast. Deterministic."
- Arrow to 43%: "Only when needed."

OWL CHARACTER (bottom-right): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Pleased expression, thumbs up, pointing at the 57%.

CAPTION (bottom-left): "Design, not accident" in charcoal.

Style: Clean, minimal, corporate, data visualization."""
    },
    {
        "id": "B2",
        "name": "cost_staircase",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE COST STAIRCASE" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Three stairs descending from left (expensive) to right (free).

TOP STAIR (left, highest, most expensive):
- Color: Hot pink (#FF4081)
- Label: "LLM"
- Cost symbols: "$$$"
- Small money icons floating away
- Text: "Slow"

MIDDLE STAIR:
- Color: Medium blue (#4A90D9)
- Label: "KEYWORDS"
- Cost symbols: "$"
- Text: "Fast"

BOTTOM STAIR (right, lowest, free):
- Color: Teal (#0D7377)
- Label: "RULES"
- Cost symbols: "$0"
- "FREE" badge with checkmark
- Text: "Instant"
- Highlighted, glowing

DIRECTION INDICATORS:
- "START HERE →" arrow pointing to bottom stair
- "Only if needed ↑" arrow pointing up

PERCENTAGE LABELS:
- "57%" bracket on bottom two stairs
- "43%" on top stair

OWL CHARACTER (standing on bottom stair): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Confident, welcoming expression, pointing to the free tier.

CAPTION (bottom): "Start cheap. Escalate only when needed." in charcoal.

Style: Clean, minimal, corporate, staircase/economics theme."""
    },
    {
        "id": "B3",
        "name": "confidence_gradient",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "CONFIDENCE BY TIER" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Horizontal bar showing confidence gradient from high to low.

THE BAR:
- Full-width horizontal bar
- Gradient from left (high confidence) to right (lower confidence)
- Scale markers: 40%, 70%, 90%, 100%

ZONE 1 (left, highest confidence):
- Color: Teal (#0D7377)
- Range: 100%
- Label above: "RULES"
- Text below: "Always correct"

ZONE 2 (middle):
- Color: Medium blue (#4A90D9)
- Range: 70-90%
- Label above: "KEYWORDS"
- Text below: "High confidence"

ZONE 3 (right, variable confidence):
- Color: Hot pink (#FF4081)
- Range: 40-85%
- Label above: "LLM"
- Text below: "Variable"

SCALE:
- Clear percentage markers
- Gridlines optional
- Visual hierarchy showing rules are most reliable

OWL CHARACTER (standing at 100% end): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Proud expression, pointing at 100%, standing at high-confidence end.

CAPTION (bottom): "Use the most confident tier first" in charcoal.

Style: Clean, minimal, corporate, confidence/reliability visualization."""
    },
    {
        "id": "C1",
        "name": "wrong_tool_comic",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "WRONG TOOL, WRONG JOB" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Two-panel comic strip stacked vertically.

PANEL 1 (top half):
- Scene: Someone using a huge sledgehammer to hang a tiny picture nail
- Color scheme: Hot pink (#FF4081) tones
- Label: "LLM for a simple pattern"
- Speech bubble: "'MOTOROL' = covered?"
- Result text: "Overkill!"
- X mark indicating wrong approach

PANEL 2 (bottom half):
- Scene: Someone using a small ruler to measure a fluffy cloud
- Color scheme: Teal (#0D7377) tones
- Label: "Rules for vocabulary"
- Speech bubble: "'Wasserpumpe' = 'Pompe à eau'?"
- Result text: "Doesn't fit!"
- X mark indicating wrong approach

COMIC STYLE:
- Simple, clean line art
- Expressive but minimal
- Clear visual metaphors

OWL CHARACTER (bottom corner, between panels): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Facepalm or exasperated expression.

CAPTION (bottom): "Each tool fails outside its domain" in charcoal.

Style: Clean, minimal, corporate but playful, comic strip theme."""
    },
    {
        "id": "C2",
        "name": "venn_diagram",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "EACH TIER'S STRENGTH" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Three-circle Venn diagram showing minimal overlap.

CIRCLE 1 (left):
- Color: Teal (#0D7377) with transparency
- Label: "RULES"
- Contents inside: "Known patterns", "Exclusions", "Consumables"
- Badge: "100%"

CIRCLE 2 (top-right):
- Color: Medium blue (#4A90D9) with transparency
- Label: "KEYWORDS"
- Contents inside: "Vocabulary", "Synonyms", "Categories"
- Badge: "DE/FR/IT"

CIRCLE 3 (bottom-right):
- Color: Hot pink (#FF4081) with transparency
- Label: "LLM"
- Contents inside: "Ambiguity", "Reasoning", "Novel items"
- Badge: "Context"

OVERLAPS:
- Minimal overlap between circles
- Shows they handle different things
- Center overlap is small or empty

FLOW INDICATOR:
- Arrow or text: "Try in order: 1 → 2 → 3"

OWL CHARACTER (bottom center): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Teaching expression, pointing at diagram.

CAPTION (bottom): "Minimal overlap. Maximum coverage." in charcoal.

Style: Clean, minimal, corporate, Venn diagram visualization."""
    },
    {
        "id": "C3",
        "name": "assembly_line",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE COVERAGE FACTORY" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Factory assembly line with three processing stations.

CONVEYOR BELT:
- Horizontal belt running left to right
- Small boxes/items on the belt labeled "ITEMS"

STATION 1 (left):
- Color: Teal (#0D7377)
- Sign: "RULES"
- Simple robot or worker checking items
- Exit chute with checkmarks
- Label: "14% handled"

STATION 2 (center):
- Color: Medium blue (#4A90D9)
- Sign: "KEYWORDS"
- Robot with dictionary symbol
- Exit chute with checkmarks
- Label: "43% handled"

STATION 3 (right):
- Color: Hot pink (#FF4081)
- Sign: "LLM"
- Robot with brain symbol
- Final exit with checkmarks
- Label: "43% handled"

OUTPUT:
- All items exit as "DECIDED" with checkmarks
- Shows complete processing

OWL CHARACTER (overseeing factory): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Manager expression, clipboard, optional hard hat, supervising the floor.

CAPTION (bottom): "Each station does its job" in charcoal.

Style: Clean, minimal, corporate, factory/industrial efficiency theme."""
    },
]


def generate_image(prompt: str, output_path: Path) -> bool:
    """Generate a single image using Gemini."""
    try:
        response = client.models.generate_content(
            model="gemini-3-pro-image-preview",
            contents=prompt,
            config=types.GenerateContentConfig(
                response_modalities=["image", "text"],
            ),
        )

        for part in response.candidates[0].content.parts:
            if part.inline_data is not None:
                image_data = part.inline_data.data
                mime_type = getattr(part.inline_data, 'mime_type', 'image/jpeg')

                if 'jpeg' in mime_type or 'jpg' in mime_type:
                    actual_path = output_path.with_suffix('.jpg')
                else:
                    actual_path = output_path

                with open(actual_path, "wb") as f:
                    f.write(image_data)
                print(f"[OK] Saved: {actual_path} ({len(image_data):,} bytes)")
                return True

        print(f"[FAIL] No image generated for: {output_path}")
        return False

    except Exception as e:
        print(f"[ERROR] {output_path}: {e}")
        return False


def main():
    """Generate all 9 visuals for Post 04."""
    print("=" * 60)
    print("Generating 9 LinkedIn Post 04 Visuals")
    print("=" * 60)
    print()

    results = []

    for visual in VISUALS:
        visual_id = visual["id"]
        name = visual["name"]
        prompt = visual["prompt"]

        output_path = OUTPUT_DIR / f"post04_{visual_id}_{name}.png"

        print(f"Generating {visual_id}: {name}...")
        success = generate_image(prompt, output_path)
        results.append((visual_id, name, success, output_path))
        print()

    print("=" * 60)
    print("GENERATION SUMMARY")
    print("=" * 60)

    success_count = 0
    for visual_id, name, success, path in results:
        status = "[OK]" if success else "[FAIL]"
        if success:
            success_count += 1
        print(f"{status} {visual_id}: {name}")

    print()
    print(f"Generated: {success_count}/9 visuals")
    print(f"Output directory: {OUTPUT_DIR.absolute()}")


if __name__ == "__main__":
    main()
