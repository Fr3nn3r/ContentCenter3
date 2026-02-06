"""
Generate 9 LinkedIn post visuals for Post 03 using Gemini image generation.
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
        "name": "asymmetry_arrows",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE ASYMMETRY" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN CONTENT: Two horizontal flow diagrams stacked vertically.

TOP FLOW (False Reject - Fixable):
- Starts with box "CLAIM" in teal (#0D7377)
- Arrow to "REJECTED"
- Arrow curving back through "COMPLAINT" then "REVIEW" then "PAID" with checkmark
- A circular return flow showing it's fixable
- Label: "FALSE REJECT: Fixable" in teal
- Overall teal color scheme (#0D7377)

BOTTOM FLOW (False Approve - Lost):
- Starts with box "CLAIM" in hot pink (#FF4081)
- Arrow to "APPROVED"
- Arrow pointing right to money symbol with wings flying away
- Text "GONE" with X mark
- No return arrow - money exits the frame
- Label: "FALSE APPROVE: Lost" in hot pink
- Overall hot pink color scheme (#FF4081)

OWL CHARACTER (bottom-right): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Concerned expression, pointing at the bottom flow.

CAPTION (bottom-left): "One comes back. One doesn't." in charcoal.

Style: Clean, minimal, corporate, flow diagram aesthetic."""
    },
    {
        "id": "A2",
        "name": "leaky_bucket",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "WHERE THE MONEY GOES" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A bucket in the center with water and a leak.

THE BUCKET:
- Classic bucket shape, teal (#0D7377) outline
- Water inside shown as light blue or teal with transparency
- Label on bucket: "CLAIMS"

WATER INPUT (top of bucket):
- Water drops or stream coming from above into bucket
- Label: "Valid Claims" in teal with checkmarks
- Shows healthy input

THE LEAK (bottom of bucket):
- Hole in the bottom of bucket with hot pink (#FF4081) edges
- Money symbols (coins, bills, CHF) dripping out and falling
- Stream of money flowing downward
- Label near leak: "False Approves" in hot pink
- Text: "4-20%" in hot pink

OWL CHARACTER (beside bucket): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Alarmed expression, trying to plug the hole with wings.

CAPTION (bottom): "Fix the hole, not the bucket" in charcoal.

Style: Clean, minimal, corporate, metaphor-driven."""
    },
    {
        "id": "A3",
        "name": "error_compass",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "ERRORS HAVE A DIRECTION" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A large circular compass in the center.

THE COMPASS:
- Circular face with charcoal (#2D2D2D) border
- White or cream interior

COMPASS DIRECTIONS:
- North (top): "APPROVE" in hot pink (#FF4081), danger zone shading behind it in light pink
- South (bottom): "REJECT" in teal (#0D7377), safe zone shading in light green
- East and West: "+" and "-" symbols

COMPASS NEEDLE:
- Pointing toward North (APPROVE direction)
- Needle tip colored hot pink
- Small text "FALSE" near the needle in hot pink
- Warning triangles around the north zone

ZONE LABELS:
- North zone: "DANGER: Money Lost" in small hot pink text
- South zone: "SAFE: Fixable" in small teal text

OWL CHARACTER (bottom-right, outside compass): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Warning expression, pointing at danger zone.

CAPTION (bottom-left): "Direction matters more than distance" in charcoal.

Style: Clean, minimal, corporate, navigation theme."""
    },
    {
        "id": "B1",
        "name": "split_paths",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "TWO PATHS FROM ONE ERROR" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Two diverging paths from a central starting point.

STARTING POINT (center-left):
- Circle labeled "ERROR" in charcoal
- Two arrows/paths diverging from it

UPPER PATH (False Reject):
- Curved arrow going upward and right
- Path color: Teal (#0D7377)
- Waypoint labels along path: "Complaint" → "Review" → "Fixed"
- End point: Large checkmark in teal
- Subtle light green (#E8F4F4) background zone
- Final label: "FALSE REJECT: Service problem"

LOWER PATH (False Approve):
- Curved arrow going downward and right
- Path color: Hot pink (#FF4081)
- Waypoint labels along path: "Paid" → "Silence" → "Lost"
- End point: X mark with money symbol in hot pink
- Subtle light pink (#FFE4EC) background zone
- Final label: "FALSE APPROVE: Financial loss"

OWL CHARACTER (at the divergence point): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Pointing down at the dangerous lower path with warning gesture.

CAPTION (bottom): "Same error rate. Different destinations." in charcoal.

Style: Clean, minimal, corporate, journey/path visualization."""
    },
    {
        "id": "B2",
        "name": "false_approve_rate_bars",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "FALSE APPROVE RATE" in bold sans-serif, all caps, hot pink color (#FF4081).

MAIN CONTENT: Horizontal bar chart with two bars.

BAR 1 (top - Dev Set):
- Label on left: "DEV SET" in charcoal
- Short bar, about 20% of max width
- Color: Lighter/faded hot pink
- Percentage at end: "4%"
- Looks manageable, less alarming

BAR 2 (bottom - Holdout):
- Label on left: "HOLDOUT" in charcoal
- Long bar, full width
- Color: Full saturated hot pink (#FF4081)
- Percentage at end: "20%"
- Warning icon next to it
- Annotation: "1 in 5 approvals wrong" in hot pink

SCALE:
- 0% on left edge
- Subtle gridlines
- Clear visual that 20% is 5x larger than 4%

OWL CHARACTER (beside holdout bar): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Eyes wide, shocked expression, wings up in alarm.

CAPTION (bottom): "The number that matters isn't accuracy" in charcoal.

Style: Clean, minimal, corporate, data visualization."""
    },
    {
        "id": "B3",
        "name": "silent_vs_loud",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Split vertically. Left half light green (#E8F4F4), right half light pink (#FFE4EC).

HEADLINE (top, centered, spanning both): "LOUD VS SILENT" in bold sans-serif, charcoal color (#2D2D2D).

LEFT SIDE (Loud Error - False Reject):
- Abstract figure or icon holding a megaphone
- Color: Teal (#0D7377)
- Sound waves emanating from megaphone
- Label above: "FALSE REJECT"
- Speech bubble: "FIX ME!"
- Subtext below: "Customer complains"

RIGHT SIDE (Silent Error - False Approve):
- Abstract figure or icon tiptoeing/sneaking
- Color: Hot pink (#FF4081)
- Carrying a money bag
- Moving toward an exit door
- Label above: "FALSE APPROVE"
- No speech bubble - silence
- Subtext below: "Nobody notices"

VISUAL CONTRAST:
- Left is noisy, visible, attention-grabbing
- Right is quiet, stealthy, escaping

OWL CHARACTER (bottom center, between both sides): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Looking toward the silent side with concern.

CAPTION (bottom): "The quiet ones cost you more" in charcoal.

Style: Clean, minimal, corporate, contrast theme."""
    },
    {
        "id": "C1",
        "name": "invisible_exit",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE EXIT YOU CAN'T SEE" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Two doors side by side.

LEFT DOOR (Visible - Complaints):
- Solid, clearly visible door
- Color: Teal (#0D7377)
- Sign above door: "COMPLAINTS"
- Door is open with light coming through
- Arrow pointing in labeled "False Rejects"
- Text below: "You'll know" in teal

RIGHT DOOR (Invisible - Money Exit):
- Faded, semi-transparent, ghostly door
- Color: Very faded hot pink (#FF4081), translucent effect
- Sign above: Barely visible "LOSSES"
- Money symbols (bills, coins) floating through the faded door
- Arrow pointing through labeled "False Approves"
- Text below: "You won't" in faded hot pink

OWL CHARACTER (between the doors): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Squinting, hand over eyes, trying to see the invisible door.

CAPTION (bottom): "One announces itself. One just leaves." in charcoal.

Style: Clean, minimal, corporate, visibility contrast theme."""
    },
    {
        "id": "C2",
        "name": "error_iceberg",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

HEADLINE (very top): "WHAT YOU SEE VS WHAT YOU LOSE" in bold sans-serif, charcoal color (#2D2D2D), centered.

LAYOUT: Classic iceberg diagram.

ABOVE WATER (top 40%):
- Background: Light green (#E8F4F4) representing sky/air
- Small iceberg tip visible, white with teal (#0D7377) shading
- Text on tip: "FALSE REJECTS"
- Small icons: Megaphone, bell (things that make noise)
- Subtext: "Visible" "Complaints" "Fixable"
- Relatively small portion

WATERLINE (middle):
- Wavy horizontal line in charcoal (#2D2D2D)
- Clear demarcation

BELOW WATER (bottom 50%):
- Background: Light pink (#FFE4EC) representing underwater
- Large iceberg mass, 4x bigger than the tip above
- White with hot pink (#FF4081) shading
- Text on mass: "FALSE APPROVES"
- Money symbols scattered throughout the mass
- Subtext: "Silent" "Invisible" "Costly"
- Much larger, ominous

OWL CHARACTER (underwater, next to mass): A cute cartoonish droid-style owl swimming. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Discovering the hidden mass, wide eyes. Goggles and bubbles.

CAPTION (bottom): "The silent errors are always bigger" in charcoal.

Style: Clean, minimal, corporate, iceberg metaphor."""
    },
    {
        "id": "C3",
        "name": "money_walking_out",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THE ERROR THAT WALKS AWAY" in bold sans-serif, all caps, hot pink color (#FF4081).

MAIN ILLUSTRATION: Anthropomorphized money character walking out of an exit.

THE MONEY CHARACTER:
- A paper bill or large coin with cartoon legs
- Green bill with hot pink (#FF4081) legs and shoes
- Walking confidently toward an exit door on the right
- Sneaky expression, possibly sunglasses
- Mid-stride, one foot already out the door

THE SCENE:
- Simple office or room setting
- Exit door on the right side, clearly marked "EXIT"
- Door is open, light beyond
- Trail of hot pink footprints leading to the door

EMPTY REVIEW STATION:
- A desk or guard post that should have someone watching
- Label: "REVIEW" on a sign
- Chair is empty, no one present
- Papers scattered, unattended

OWL CHARACTER (at the empty desk, just arriving): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Just noticed, too late expression. Running toward exit but money is already leaving.

CAPTION (bottom): "False approves don't wait for review" in charcoal.

Style: Clean, minimal, corporate, urgency theme, playful but serious."""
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
    """Generate all 9 visuals for Post 03."""
    print("=" * 60)
    print("Generating 9 LinkedIn Post 03 Visuals")
    print("=" * 60)
    print()

    results = []

    for visual in VISUALS:
        visual_id = visual["id"]
        name = visual["name"]
        prompt = visual["prompt"]

        output_path = OUTPUT_DIR / f"post03_{visual_id}_{name}.png"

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
