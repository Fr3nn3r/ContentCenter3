"""
Generate 9 LinkedIn post visuals using Gemini image generation.
Model: gemini-2.0-flash-preview-image-generation

Requires GEMINI_API_KEY environment variable.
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

# Brand colors reference (for prompts)
BRAND = {
    "hot_pink": "#FF4081",
    "owl_green": "#0D7377",
    "charcoal": "#2D2D2D",
    "cream": "#FFF8F0",
    "light_green_bg": "#E8F4F4",
    "light_pink_bg": "#FFE4EC",
}

# All 9 visual prompts
VISUALS = [
    {
        "id": "A1",
        "name": "cracked_trophy",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

MAIN ELEMENT (center): A stylized trophy or award ribbon. The trophy displays "100%" in large teal text (#0D7377). A prominent diagonal crack runs from top-right to bottom-left across the trophy. Through the crack, the number "76.7%" is visible in hot pink (#FF4081). The crack has a subtle hot pink glow along its edges.

HEADLINE (top, centered): "THE NUMBER THAT MATTERS" in bold sans-serif, all caps, dark charcoal color (#2D2D2D).

OWL CHARACTER (bottom-right corner, small, about 15% of width): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is teal (#0D7377). A small heart on its chest is hot pink (#FF4081). The owl has a slightly worried expression with one eyebrow raised. One wing points at the crack in the trophy.

CAPTION (bottom, centered): "Dev accuracy vs. Holdout accuracy" in regular sans-serif, charcoal color (#2D2D2D).

Style: Clean, minimal, professional, no gradients except subtle shadows. Modern corporate infographic aesthetic."""
    },
    {
        "id": "A2",
        "name": "before_after_split",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

LAYOUT: Vertical split down the middle. Left half and right half.

LEFT HALF (celebration):
- Background: Light mint/teal (#E8F4F4)
- Large text: "100%" in bold teal (#0D7377), centered
- Subtext below: "Dev Set" in charcoal (#2D2D2D)
- Small confetti or checkmark icon above the percentage in teal
- Small label at top: "WHAT WE SAW" in small caps, charcoal

RIGHT HALF (reality):
- Background: Light pink (#FFE4EC)
- Large text: "76.7%" in bold hot pink (#FF4081), centered
- Subtext below: "Holdout" in charcoal (#2D2D2D)
- Small warning triangle icon above the percentage in hot pink
- Small label at top: "WHAT WAS REAL" in small caps, charcoal

DIVIDER: Thin vertical line at center, 2px, charcoal (#2D2D2D).

OWL CHARACTER (bottom center, straddling the divider): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is hot pink (#FF4081). Heart on chest is teal (#0D7377). Surprised expression with wide eyes. Wings spread, one on each side of the divider.

BOTTOM CAPTION (spanning both halves): "The 23% gap nobody talks about" in bold sans-serif, charcoal, on a small cream (#FFF8F0) banner.

Style: Clean, minimal, professional, modern corporate infographic."""
    },
    {
        "id": "A3",
        "name": "falling_numbers",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Vertical gradient from light mint (#E8F4F4) at top to light pink (#FFE4EC) at bottom. Smooth, subtle transition.

TOP (stable number): "100%" in very large bold teal (#0D7377) text. Solid, grounded, stable appearance. Centered, about 100px from top. Small label next to it: "Dev Set" in charcoal (#2D2D2D).

MIDDLE (falling elements): Scattered digits "2", "3", ".", "3" tumbling downward through the middle of the canvas. Each digit at different rotation angles (tilted 15°, -20°, 30°, etc.). Colors transition from teal to hot pink as they fall. Small motion lines suggesting falling movement. Tiny sparks or crack symbols in hot pink scattered around.

BOTTOM (landed number): "76.7%" in very large bold hot pink (#FF4081) text. Slightly askew as if just landed. Centered, about 100px from bottom. Small label next to it: "Holdout" in charcoal (#2D2D2D).

OWL CHARACTER (bottom-left corner): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Looking upward at falling numbers with concerned expression. One wing shielding eyes.

Style: Clean, minimal, professional, dynamic, modern corporate infographic."""
    },
    {
        "id": "B1",
        "name": "gap_bridge",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream (#FFF8F0).

HEADLINE (top, centered): "THE GAP NOBODY SHOWS YOU" in bold sans-serif, all caps, charcoal (#2D2D2D).

MAIN ILLUSTRATION: Two platforms with a dangerous gap between them.

LEFT PLATFORM: Rectangular solid shape in teal (#0D7377). Extends from left edge. Top surface displays "100%" in large white or cream text. Label below platform: "Demo" in charcoal. Platform looks stable and polished.

RIGHT PLATFORM: Rectangular solid shape in hot pink (#FF4081). Extends to right edge. Positioned LOWER than left platform (visible drop). Top surface displays "76.7%" in large white or cream text. Label below platform: "Production" in charcoal.

THE GAP (center): Empty space between platforms suggesting a chasm with shadow/depth. Large text in the gap: "23%" in charcoal with hot pink glow. An arrow pointing down into the gap.

OWL CHARACTER (standing on edge of left platform): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is hot pink (#FF4081). Heart on chest is teal (#0D7377). Hesitant expression, peering down at the gap. One foot forward, testing the edge.

Style: Clean, minimal, professional, isometric perspective optional, modern corporate infographic."""
    },
    {
        "id": "B2",
        "name": "two_doors",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream (#FFF8F0).

MAIN ILLUSTRATION: Two doors side by side with space between them.

LEFT DOOR (Demo): Tall rectangular door shape. Color: Teal (#0D7377) with subtle shine/gloss effect. Small circular door handle in cream. Large text on door: "100%" in white/cream. Small sign above door: "DEMO" in charcoal (#2D2D2D). Style: Clean, polished, new-looking. Subtle sparkle or gleam marks.

RIGHT DOOR (Production): Same tall rectangular door shape. Color: Hot pink (#FF4081) with weathered/scratched texture. Small circular door handle in cream. Large text on door: "76.7%" in white/cream. Small sign above door: "PRODUCTION" in charcoal. Style: Worn, scratched, showing battle scars. Small crack lines and scuff marks visible.

OWL CHARACTER (between the two doors, bottom center): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Knowing expression, slight smirk. One wing pointing toward the production door.

BOTTOM TEXT: "Which door is your vendor showing you?" in medium sans-serif, charcoal, centered.

Style: Clean, minimal, professional, modern corporate infographic."""
    },
    {
        "id": "B3",
        "name": "iceberg",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

HEADLINE (very top): "THE ACCURACY ICEBERG" in bold sans-serif, charcoal (#2D2D2D), centered.

LAYOUT: Classic iceberg diagram.

TOP ZONE (above water, top 40%):
- Background: Light mint (#E8F4F4) representing sky
- Small iceberg tip visible, white with teal (#0D7377) shading
- Text on or near tip: "100%" in bold teal
- Small label: "What vendors show" in charcoal

WATERLINE (middle): Horizontal wavy line in teal (#0D7377), about 3px thick.

UNDERWATER ZONE (bottom 50%):
- Background: Light pink (#FFE4EC) representing water
- Large iceberg mass, about 4x bigger than the tip above
- Mass color: White with hot pink (#FF4081) shading
- Text on mass: "76.7%" in very large bold hot pink
- Small label: "What production reveals" in charcoal

OWL CHARACTER (underwater, next to the large mass): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is hot pink (#FF4081). Heart on chest is teal (#0D7377). Swimming pose with flippers out. Wide eyes discovering the truth. Optional goggles. Small bubbles rising from owl.

Style: Clean, minimal, professional, modern corporate infographic."""
    },
    {
        "id": "C1",
        "name": "warning_sign",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream (#FFF8F0).

HEADLINE (top): "THIS SHOULD SCARE YOU" in bold sans-serif, all caps, hot pink (#FF4081), centered.

MAIN ELEMENT (center): Large triangular warning sign pointing up. Thick hot pink (#FF4081) border, about 8px. Interior is cream or white. Center of triangle: "100%" in very large bold hot pink text. Subtle exclamation mark or alert icon behind the percentage.

HAZARD STRIPES (bottom of canvas): Diagonal stripes alternating hot pink (#FF4081) and cream (#FFF8F0). Classic caution tape pattern. About 40px height.

OWL CHARACTER (right side of warning sign): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is hot pink (#FF4081). Heart on chest is teal (#0D7377). Alarmed expression, eyes wide and alert. Wings up in "stop" gesture. Optional small hard hat on head.

SUBTEXT (bottom, above hazard stripes): "Perfect scores mean you solved the test, not the problem" in regular sans-serif, charcoal (#2D2D2D), centered.

Style: Clean, minimal, professional, bold, modern corporate infographic with warning aesthetic."""
    },
    {
        "id": "C2",
        "name": "mask_reveal",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Subtle diagonal split. Left half: light mint (#E8F4F4). Right half: light pink (#FFE4EC).

HEADLINE (top): "BEHIND THE PERFECT SCORE" in bold sans-serif, charcoal (#2D2D2D), centered.

MAIN ILLUSTRATION: A theater mask being lifted to reveal a face underneath.

THE MASK (being lifted): Classic theater comedy mask shape. Color: Teal (#0D7377). Expression: Big smile, happy eyes. Text on forehead: "100%" in white. Position: Upper portion, tilted as if being lifted from bottom-right corner.

THE FACE UNDERNEATH: Simpler face shape (circle or oval). Color: Hot pink (#FF4081) outline with cream fill. Expression: Worried, uncertain, with a sweat drop. Text on forehead: "76.7%" in hot pink. Position: Behind and below the mask, partially revealed.

OWL CHARACTER (integrated): The owl is the one lifting the mask. Body color: Teal (#0D7377). Heart on chest: Hot pink (#FF4081). One wing holds the mask, lifting it up. Knowing expression, revealing the truth.

CAPTION (bottom): "Holdout testing reveals what demos hide" in regular sans-serif, charcoal (#2D2D2D), centered.

Style: Clean, minimal, professional, theatrical, modern corporate infographic."""
    },
    {
        "id": "C3",
        "name": "thermometer",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream (#FFF8F0).

HEADLINE (top): "WHEN 100% IS A WARNING" in bold sans-serif, charcoal (#2D2D2D), centered.

MAIN ELEMENT (center): Vertical thermometer, classic design with bulb at bottom.

THERMOMETER DETAILS:
- Height: About 70% of canvas
- Bulb at bottom: Teal (#0D7377)
- Mercury/fill: Filled completely to the top (maxed out)
- Top zone (danger): Hot pink (#FF4081)
- Middle zone: Gradient from teal to hot pink
- The mercury shows it's at maximum, overheating

SCALE LABELS (left side):
- "100%" at top, next to danger zone, in hot pink
- "90%" in middle, charcoal
- "76.7%" marked with an arrow, labeled "HOLDOUT REALITY" in charcoal
- "70%" lower, charcoal

ZONE LABELS (right side):
- Top zone: "OVERFIT ZONE" with small warning icon, hot pink
- Middle: "REALITY CHECK" in charcoal
- Lower zone: "SAFE" with checkmark, teal (#0D7377)

OWL CHARACTER (bottom-right): A cute cartoonish droid-style owl with clean lines and big expressive eyes. Body color is teal (#0D7377). Heart on chest is hot pink (#FF4081). Concerned expression, pointing up at the danger zone with one wing.

Style: Clean, minimal, professional, scientific/medical aesthetic, modern corporate infographic."""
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
    """Generate all 9 visuals."""
    print("=" * 60)
    print("Generating 9 LinkedIn Post Visuals")
    print("=" * 60)
    print()

    results = []

    for visual in VISUALS:
        visual_id = visual["id"]
        name = visual["name"]
        prompt = visual["prompt"]

        output_path = OUTPUT_DIR / f"post01_{visual_id}_{name}.png"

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
