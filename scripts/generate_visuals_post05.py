"""
Generate 9 LinkedIn post visuals for Post 05 using Gemini image generation.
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
        "name": "gauntlet",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE GAUNTLET" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A horizontal path with 11 small gates/checkpoints, showing a claim document's journey.

THE PATH:
- Horizontal track running left to right
- Document icon entering from the left side
- 11 small gates/barriers spaced along the path
- Gates alternate between teal (#0D7377) and lighter blue colors
- Some gates have red X marks (claims stopped)
- Some gates have green checkmarks (claims passed)

AT THE END (right side):
- Large brain icon representing LLM
- Color: Hot pink (#FF4081)
- Label: "LLM"
- Text: "43% reach here"

LABELS:
- Above the path: "11 CHECKS"
- Small icons on gates representing different check types
- Items falling off at various gates

STATISTICS:
- "100%" at the start
- "43%" at the LLM end

OWL CHARACTER (at the entrance, left side): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Holding a clipboard, directing traffic like a security guard.

CAPTION (bottom): "Every claim runs the gauntlet first" in charcoal.

Style: Clean, minimal, corporate, security/gating theme."""
    },
    {
        "id": "A2",
        "name": "hard_vs_soft",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Split vertically. Left half light teal (#E8F4F4), right half light pink (#FFE4EC).

HEADLINE (top, centered, spanning both): "TWO TYPES OF CHECKS" in bold sans-serif, charcoal color (#2D2D2D).

LEFT SIDE (Hard Fails):
- Large red octagonal STOP sign icon at top
- Label: "HARD FAIL" in teal (#0D7377)
- Three bullet points with X marks:
  - "VIN mismatch"
  - "Policy expired"
  - "No primary component"
- Text below: "Stop immediately"
- Red X icons next to each point

RIGHT SIDE (Soft Flags):
- Large yellow triangular flag/warning icon at top
- Label: "SOFT FLAG" in hot pink (#FF4081)
- Three bullet points with flag icons:
  - "Service overdue"
  - "Name mismatch"
  - "Needs review"
- Text below: "Flag for human"
- Yellow warning icons next to each point

DIVIDING LINE: Thin charcoal line down the middle

OWL CHARACTER (bottom center, straddling the divider): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Pointing at both sides with wings, teaching expression.

CAPTION (bottom): "Some stop. Some ask for help." in charcoal.

Style: Clean, minimal, corporate, contrast theme."""
    },
    {
        "id": "A3",
        "name": "shield",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "PROTECTING THE LLM" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Large shield in the center protecting an LLM brain icon.

THE SHIELD:
- Classic medieval shield shape
- Color: Teal (#0D7377) with gradient
- Large "57%" text on the shield
- Word "GATED" below the number
- Protective glow around shield

LEFT OF SHIELD:
- Many small document/item icons bouncing off the shield
- Motion lines showing deflection
- Label: "Resolved without LLM"
- Cost badge: "$0"
- Items are light blue and teal colored

RIGHT OF SHIELD (behind it):
- Brain icon representing LLM
- Color: Hot pink (#FF4081)
- Fewer items reaching it
- Label: "43% need reasoning"
- Connected to small cost symbols

OWL CHARACTER (holding the shield): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Heroic stance, holding the shield protectively, proud expression.

CAPTION (bottom): "Gate first. Reason last." in charcoal.

Style: Clean, minimal, corporate, protective/guardian theme."""
    },
    {
        "id": "B1",
        "name": "filtration_funnel",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "WHAT THE LLM NEVER SEES" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Vertical funnel with three filter layers.

INPUT (top of funnel):
- Wide opening
- Many small item dots entering
- Label: "100% of items"
- Arrow pointing down

FILTER 1 (top layer):
- Color: Teal (#0D7377)
- Label: "HARD FAILS"
- Items with X marks falling out to the side
- Text: "5% stopped"
- Narrower than input

FILTER 2 (middle layer):
- Color: Medium blue (#4A90D9)
- Label: "RULES"
- Items with checkmarks exiting to the side
- Text: "35% resolved"
- Badge: "Deterministic"
- Narrower than layer 1

FILTER 3 (third layer):
- Color: Light pink (#FFB6C1)
- Label: "KEYWORDS"
- Items exiting to the side
- Text: "17% resolved"
- Badge: "Vocabulary"
- Narrower than layer 2

OUTPUT (bottom):
- Narrow spout
- Brain icon receiving remaining items
- Color: Hot pink (#FF4081)
- Label: "43% reaches LLM"

OWL CHARACTER (beside funnel): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Operating filter controls, scientist expression with goggles.

CAPTION (bottom): "Each layer catches what it can catch" in charcoal.

Style: Clean, minimal, corporate, filtration/scientific theme."""
    },
    {
        "id": "B2",
        "name": "cost_savings_stack",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "COST SAVINGS BY LAYER" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Horizontal stacked bar chart showing cost breakdown.

THE BAR (full width):
- Total width represents 100%

SEGMENT 1 (leftmost):
- Width: 14%
- Color: Teal (#0D7377)
- Label above: "RULES"
- Label below: "$0"
- Icon: Checkmark

SEGMENT 2:
- Width: 29%
- Color: Light teal (#5DADE2)
- Label above: "PART NUMBERS"
- Label below: "$0"
- Icon: Database symbol

SEGMENT 3:
- Width: 14%
- Color: Medium blue (#4A90D9)
- Label above: "KEYWORDS"
- Label below: "$0"
- Icon: Dictionary/book

SEGMENT 4 (rightmost):
- Width: 43%
- Color: Hot pink (#FF4081)
- Label above: "LLM"
- Label below: "$0.003/item"
- Icon: Brain

BRACKET ANNOTATION:
- Bracket over first three segments
- Label: "57% FREE"
- Teal color

CALLOUT ARROWS:
- Arrow to teal segment: "Known exclusions"
- Arrow to pink segment: "Reasoning required"

OWL CHARACTER (below the bar): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Using an abacus, excited/calculating expression.

CAPTION (bottom): "Every LLM call costs money. Gate first." in charcoal.

Style: Clean, minimal, corporate, data visualization, economics theme."""
    },
    {
        "id": "B3",
        "name": "three_buckets",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THREE WAYS TO RESOLVE" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Three buckets in a row with items being sorted.

BUCKET 1 (left):
- Classic bucket shape
- Color: Teal (#0D7377)
- Label above: "HARD FAILS"
- Stop sign icon on bucket
- Items visible inside: "VIN mismatch", "Policy expired", "No primary"
- Badge on bucket: "STOP"
- Red glow/highlight

BUCKET 2 (center):
- Classic bucket shape
- Color: Medium blue (#4A90D9)
- Label above: "SOFT FLAGS"
- Flag icon on bucket
- Items visible inside: "Service overdue", "Name mismatch"
- Badge on bucket: "FLAG"
- Yellow glow/highlight

BUCKET 3 (right):
- Classic bucket shape
- Color: Light pink (#FFB6C1)
- Label above: "RULES"
- Checkmark icon on bucket
- Items visible inside: "ENTSORGUNG", "MOTOROL", "Part lookup"
- Badge on bucket: "$0"
- Green glow/highlight

BELOW BUCKETS:
- Arrow pointing right to brain icon
- Brain icon colored hot pink (#FF4081)
- Text: "Only ambiguous items reach LLM"

OWL CHARACTER (above buckets): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Sorting items into buckets, organized/busy expression.

CAPTION (bottom): "Sort first. Reason only when needed." in charcoal.

Style: Clean, minimal, corporate, sorting/organization theme."""
    },
    {
        "id": "C1",
        "name": "traffic_light",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE CHECK CATEGORIES" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Large traffic light with three custom lights.

THE TRAFFIC LIGHT:
- Tall vertical housing in charcoal (#2D2D2D)
- Three circular lights stacked vertically

RED LIGHT (top):
- Bright red with glow
- Icon inside: Stop hand
- Label to the right: "HARD FAIL"
- Text: "Stop immediately"
- Examples: "VIN mismatch", "Policy expired"

YELLOW LIGHT (middle):
- Bright yellow/amber with glow
- Icon inside: Flag/warning triangle
- Label to the right: "SOFT CHECK"
- Text: "Flag for human"
- Examples: "Service overdue", "Name mismatch"

GREEN LIGHT (bottom):
- Bright green with glow
- Icon inside: Checkmark
- Label to the right: "RULES"
- Text: "Resolve instantly"
- Examples: "Known exclusions", "Part lookup"

BELOW TRAFFIC LIGHT:
- Arrow pointing down to brain icon
- Brain colored hot pink (#FF4081)
- Text: "LLM = Last resort"

OWL CHARACTER (beside traffic light): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Wearing traffic cop hat, directing with a whistle.

CAPTION (bottom): "Red stops. Yellow flags. Green resolves." in charcoal.

Style: Clean, minimal, corporate, traffic/control theme."""
    },
    {
        "id": "C2",
        "name": "last_resort_pyramid",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "LAST RESORT, NOT FIRST ATTEMPT" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Inverted pyramid (wide at top, narrow at bottom).

TOP LAYER (widest):
- Color: Teal (#0D7377)
- Label: "HARD FAILS"
- Text: "5% stopped"
- Stop sign icon
- Full width

SECOND LAYER:
- Color: Light teal (#5DADE2)
- Label: "DETERMINISTIC RULES"
- Text: "35% resolved"
- Checkmark icon
- Slightly narrower

THIRD LAYER:
- Color: Medium blue (#4A90D9)
- Label: "KEYWORD MATCHING"
- Text: "17% resolved"
- Dictionary icon
- Narrower still

BOTTOM LAYER (narrowest):
- Color: Hot pink (#FF4081)
- Label: "LLM"
- Text: "43% need reasoning"
- Brain icon
- Glowing effect, highlighted
- Arrow pointing to it: "Last resort"

SIDE ARROW:
- Vertical arrow along the left side
- Text: "Try in order"
- Points from top to bottom

OWL CHARACTER (at the bottom, handling complex items): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Thinking/reasoning expression, handling a few complex items.

CAPTION (bottom): "Only what requires reasoning reaches the LLM" in charcoal.

Style: Clean, minimal, corporate, hierarchy/pyramid theme."""
    },
    {
        "id": "C3",
        "name": "eleven_checkboxes",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "11 CHECKS BEFORE LLM" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Two-column checklist of 11 items.

LEFT COLUMN (checks 1-6):
- [ ] Document classification (teal checkbox)
- [ ] VIN consistency (teal checkbox)
- [ ] Owner match (blue checkbox)
- [ ] Policy dates (teal checkbox)
- [ ] Service compliance (blue checkbox)
- [ ] Primary component (teal checkbox)

RIGHT COLUMN (checks 7-11):
- [ ] Rule exclusions (teal checkbox)
- [ ] Part number lookup (blue checkbox)
- [ ] Keyword matching (blue checkbox)
- [ ] Exclusion vocabulary (teal checkbox)
- [ ] Payout sanity (teal checkbox)

CHECKBOX COLORS:
- Teal (#0D7377) for hard fail checks
- Medium blue (#4A90D9) for lookups
- Light pink (#FFB6C1) for soft checks
- Each checkbox has a checkmark inside

CHECKMARKS: Clean, bold checkmarks in white

BOTTOM SECTION:
- Large arrow pointing down
- Text: "THEN LLM"
- Brain icon in hot pink (#FF4081)
- Badge: "43% of items"

OWL CHARACTER (beside the checklist): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Holding a pencil, checking off items, organized/methodical expression.

CAPTION (bottom): "Every check has one job. Do it first." in charcoal.

Style: Clean, minimal, corporate, checklist/organization theme."""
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
    """Generate all 9 visuals for Post 05."""
    print("=" * 60)
    print("Generating 9 LinkedIn Post 05 Visuals")
    print("=" * 60)
    print()

    results = []

    for visual in VISUALS:
        visual_id = visual["id"]
        name = visual["name"]
        prompt = visual["prompt"]

        output_path = OUTPUT_DIR / f"post05_{visual_id}_{name}.png"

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
