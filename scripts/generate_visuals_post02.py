"""
Generate 9 LinkedIn post visuals for Post 02 using Gemini image generation.
Model: gemini-3-pro-image-preview
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("Set GEMINI_API_KEY or GOOGLE_API_KEY in .env file")

# Initialize client
client = genai.Client(api_key=api_key)

# Output directory
OUTPUT_DIR = Path("docs/visuals")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# All 9 visual prompts for Post 02
VISUALS = [
    {
        "id": "A1",
        "name": "three_failure_cards",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "3 FAILURES HOLDOUT REVEALS" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN CONTENT: Three rectangular cards stacked vertically in the center, each with a white background and a 4px hot pink (#FF4081) left border.

CARD 1 (top):
- Small chain link icon in hot pink on the left
- Title: "CAUSAL CHAIN" in bold hot pink
- Subtitle below: "Turbo approved. Engine caused it. Wrong." in charcoal

CARD 2 (middle):
- Small speech bubble with question mark icon in hot pink on the left
- Title: "INTERPRETATION GAP" in bold hot pink
- Subtitle below: "Human approved. System rejected. Different logic." in charcoal

CARD 3 (bottom):
- Small document with X icon in hot pink on the left
- Title: "MISSING DATA" in bold hot pink
- Subtitle below: "Status in another system. Invisible to AI." in charcoal

OWL CHARACTER (bottom-right corner, small): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Serious expression, one wing pointing at the cards.

CAPTION (bottom-left): "None appeared in the dev set." in italic charcoal text.

Style: Clean, minimal, professional, modern corporate infographic."""
    },
    {
        "id": "A2",
        "name": "hidden_vs_revealed",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "WHAT YOUR DEV SET HIDES" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A manila folder or document stack in the foreground.

THE FOLDER:
- Color: Teal (#0D7377) or warm tan
- Label on folder: "DEV SET" in white text
- Green checkmark and "100%" on the folder
- Style: Clean, polished, organized

BEHIND THE FOLDER: Three triangular warning signs peeking out from behind the folder edges.
- Each triangle has a hot pink (#FF4081) border with white interior
- One peeking from top-left corner
- One peeking from top-right corner
- One peeking from bottom-right corner
- Small labels on triangles: "Causal chains", "Interpretation", "Missing data"

OWL CHARACTER (bottom-left): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is hot pink (#FF4081). Heart on chest is teal (#0D7377). Curious expression, one eyebrow raised, pulling back the folder edge to reveal warnings.

CAPTION (bottom center): "Holdout reveals what demos hide" in medium charcoal text.

Style: Clean, minimal, professional, discovery theme, modern corporate infographic."""
    },
    {
        "id": "A3",
        "name": "blindspot_diagram",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE BLINDSPOT PROBLEM" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A stylized car side-view mirror on the left side of the canvas.

THE MIRROR:
- Classic side mirror shape
- Frame color: Teal (#0D7377)
- Inside the mirror reflection: "100%" in large teal text
- Small text above: "DEV SET"
- Style: Clean, simple, iconic

BLINDSPOT AREA (right side):
- Three circular or diamond warning shapes in hot pink (#FF4081)
- Dashed lines connecting them to the mirror edge
- Labels on each shape: "Causal chains", "Interpretation gaps", "Missing data"
- Text "BLINDSPOT" in small hot pink caps

OWL CHARACTER (small, in corner of the mirror reflection): A cute cartoonish droid-style owl. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Alert expression, looking toward the blindspot.

CAPTION (bottom, centered): "What you can't see can still hurt you" in regular charcoal text.

Style: Clean, minimal, professional, automotive safety theme, modern corporate infographic."""
    },
    {
        "id": "B1",
        "name": "pinocchio_nose_chart",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE DEV SET LIE" in bold sans-serif, all caps, hot pink color (#FF4081).

MAIN ILLUSTRATION: A horizontal bar chart with two bars.

BAR 1 (top bar):
- Label on left: "DEV SET"
- Fill color: Teal (#0D7377)
- Shows "100%" at the end
- A long Pinocchio-style nose extends from the right end of the bar
- Nose color: Warm tan/beige with hot pink (#FF4081) tip
- Nose has growth rings suggesting it's growing

BAR 2 (bottom bar):
- Label on left: "HOLDOUT"
- Fill color: Hot pink (#FF4081)
- Shows "76.7%" at the end
- Shorter bar, no nose, clean honest end

CONNECTING ELEMENT: Arrow or line from nose to a text bubble saying "The gap = the lie" on light pink background (#FFE4EC).

OWL CHARACTER (bottom-right): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Skeptical expression, arms crossed, looking at the nose with disbelief.

CAPTION (bottom-left): "Holdout tells the truth" in medium charcoal text.

Style: Clean, minimal, professional, playful but serious, modern corporate infographic."""
    },
    {
        "id": "B2",
        "name": "mirror_of_truth",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Split background. Left half light mint (#E8F4F4), right half light pink (#FFE4EC).

HEADLINE (top, spanning both halves): "THE MIRROR TEST" in bold sans-serif, charcoal color (#2D2D2D), centered.

MAIN ILLUSTRATION: A figure looking into a mirror with a different reflection.

LEFT SIDE (the figure):
- Simple humanoid or abstract shape
- Color: Teal (#0D7377)
- Expression: Confident smile
- Label above: "DEV SET"
- Badge on chest showing: "100%"

CENTER (mirror frame):
- Ornate or simple vertical mirror frame
- Frame color: Charcoal (#2D2D2D) or gold

RIGHT SIDE (the reflection in mirror):
- Same figure shape but different
- Color: Hot pink (#FF4081)
- Expression: Worried, uncertain
- Label above: "HOLDOUT"
- Badge on chest showing: "76.7%"

OWL CHARACTER (bottom center, between figure and mirror): A cute cartoonish droid-style owl. Body color is hot pink (#FF4081). Heart on chest is teal (#0D7377). Knowing, wise expression, pointing to reflection.

CAPTION (bottom): "Holdout shows who you really are" in medium charcoal text.

Style: Clean, minimal, professional, self-reflection theme, modern corporate infographic."""
    },
    {
        "id": "B3",
        "name": "liability_stack",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "BUILDING ON SAND" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A stack of 4 building blocks with slight 3D perspective.

BLOCK 1 (bottom, stable):
- Text: "EXTRACTION"
- Color: Teal (#0D7377)
- Solid, stable appearance

BLOCK 2 (second from bottom, stable):
- Text: "SCREENING"
- Color: Teal (#0D7377)
- Solid, stable

BLOCK 3 (third from bottom, stable):
- Text: "COVERAGE"
- Color: Teal (#0D7377)
- Solid, stable

BLOCK 4 (top, unstable):
- Text: "NO HOLDOUT"
- Color: Hot pink (#FF4081)
- Cracked surface with visible cracks
- Tilted 10-15 degrees, about to fall
- Small pieces breaking off
- Small warning icons nearby
- Text "RISK" in small hot pink next to it

OWL CHARACTER (right side of stack): A cute cartoonish droid-style owl. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Alarmed expression, leaning back, wings up defensively expecting collapse.

CAPTION (bottom): "Without holdout, everything above is a guess" in medium charcoal text.

Style: Clean, minimal, professional, construction/stability theme, modern corporate infographic."""
    },
    {
        "id": "C1",
        "name": "rare_event_grid",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "FAILURES THAT ONLY APPEAR ONCE" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A 7x7 grid of small squares in the center.

THE GRID:
- Most squares (about 46): Small, uniform size, teal color (#0D7377)
- Three squares: Slightly larger, hot pink color (#FF4081), scattered throughout the grid (not clustered)
- The three pink squares have tiny labels: "Causal", "Interpret", "Data"

LEGEND (below or beside the grid):
- Small teal square: "Dev set patterns"
- Small pink square: "Holdout-only failures"

OWL CHARACTER (bottom-right, outside the grid): A cute cartoonish droid-style owl. Body color is hot pink (#FF4081). Heart on chest is teal (#0D7377). Detective pose, pointing at one of the pink squares, optional magnifying glass.

CAPTION (bottom-left): "You only need to miss once" in medium italic charcoal text.

Style: Clean, minimal, professional, data visualization theme, modern corporate infographic."""
    },
    {
        "id": "C2",
        "name": "emergence_diagram",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Gradient from light mint (#E8F4F4) on left to light pink (#FFE4EC) on right.

HEADLINE (top, centered): "WHAT EMERGES IN HOLDOUT" in bold sans-serif, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A water level comparison diagram.

LEFT SIDE (DEV - high water):
- Water level near the top of the section
- Water color: Teal (#0D7377) with transparency
- Label above water: "DEV SET"
- Below water (barely visible, faded): Three ghost-like shapes representing hidden failure modes

RIGHT SIDE (HOLDOUT - low water):
- Water level much lower
- Water color: Hot pink (#FF4081) with transparency
- Label above water: "HOLDOUT"
- Above water (fully visible, exposed): Three shapes in full hot pink, clearly visible
- Labels on exposed shapes: "Causal", "Interpretation", "Data"

TRANSITION (center): Arrow or dotted line showing water level dropping from left to right.

OWL CHARACTER (right side, standing on exposed ground): A cute cartoonish droid-style owl. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Satisfied expression, arms open, presenting the revealed failures.

CAPTION (bottom): "Lower the water. See what's really there." in medium charcoal text.

Style: Clean, minimal, professional, revelation theme, modern corporate infographic."""
    },
    {
        "id": "C3",
        "name": "once_is_enough_scale",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "ONCE IS ENOUGH" in bold sans-serif, all caps, hot pink color (#FF4081).

MAIN ILLUSTRATION: A classic balance scale in the center.

THE SCALE:
- Fulcrum/stand: Charcoal color (#2D2D2D)
- Scale beam: Clearly tilted, right side down

LEFT PAN (raised, lighter):
- Multiple small circular weights in teal (#0D7377)
- About 8-10 small circles
- Label below pan: "47 SUCCESSES"
- Pan is higher (lighter side)

RIGHT PAN (lowered, heavier):
- One large weight in hot pink (#FF4081)
- Weight has a crack or warning symbol on it
- Label below pan: "1 REGULATORY FAILURE"
- Pan is lower (heavier side, tipping the scale)

OWL CHARACTER (standing on or beside the fulcrum): A cute cartoonish droid-style owl. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Serious, concerned expression, gesturing toward the heavy failure side.

CAPTION (bottom): "In regulated claims, one failure outweighs fifty successes" in medium charcoal text.

Style: Clean, minimal, professional, justice/balance theme, modern corporate infographic."""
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

        # Extract and save image
        for part in response.candidates[0].content.parts:
            if part.inline_data is not None:
                # Data is already bytes, no need to base64 decode
                image_data = part.inline_data.data
                mime_type = getattr(part.inline_data, 'mime_type', 'image/jpeg')

                # Adjust file extension based on mime type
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
    """Generate all 9 visuals for Post 02."""
    print("=" * 60)
    print("Generating 9 LinkedIn Post 02 Visuals")
    print("=" * 60)
    print()

    results = []

    for visual in VISUALS:
        visual_id = visual["id"]
        name = visual["name"]
        prompt = visual["prompt"]

        output_path = OUTPUT_DIR / f"post02_{visual_id}_{name}.png"

        print(f"Generating {visual_id}: {name}...")
        success = generate_image(prompt, output_path)
        results.append((visual_id, name, success, output_path))
        print()

    # Summary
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
