"""
Generate 9 LinkedIn post visuals for Post 06 using Gemini image generation.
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
        "name": "traffic_light_states",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "THREE STATES, NOT TWO" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A horizontal traffic light with three lights in a row.

THE TRAFFIC LIGHT:
- Horizontal orientation (lights side by side)
- Dark charcoal housing

GREEN LIGHT (left):
- Bright green with glow effect
- Checkmark icon inside
- Label below: "PASS"
- Text: "Continue automation"

YELLOW LIGHT (center):
- Bright amber/yellow with glow effect
- Flag or warning triangle icon inside
- Label below: "WARN"
- Text: "Continue with flag"

RED LIGHT (right):
- Bright red with glow effect
- Stop hand icon inside
- Label below: "FAIL"
- Text: "Refer to human"

VISUAL FLOW:
- Arrows showing documents flowing through green
- Documents flagged at yellow
- Documents stopped at red, redirected to human icon

OWL CHARACTER (below traffic light): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Traffic controller pose, holding a sign, directing claims.

CAPTION (bottom): "The system knows when to proceed and when to stop" in charcoal.

Style: Clean, minimal, corporate, traffic/control theme."""
    },
    {
        "id": "A2",
        "name": "gate_diagram",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "QUALITY GATE STATES" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Three panels side by side showing gate states.

PANEL 1 (left, green tint background #E8F8E8):
- A gate/barrier that is OPEN wide
- Document icon flowing through with green checkmark
- Label above: "PASS"
- Text below: "All checks clear"
- Green border

PANEL 2 (center, yellow tint background #FFF8E0):
- A gate/barrier that is OPEN but with warning flag raised
- Document icon flowing through with yellow warning triangle
- Label above: "WARN"
- Text below: "Flagged but continues"
- Yellow/amber border

PANEL 3 (right, red/pink tint background #FFE4EC):
- A gate/barrier that is CLOSED/locked
- Document icon stopped, with arrow redirecting to human figure
- Label above: "FAIL"
- Text below: "Stops immediately"
- Red/pink border

OWL CHARACTER (at bottom center): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Operating a gate lever, worker expression.

CAPTION (bottom): "Every check returns one of three states" in charcoal.

Style: Clean, minimal, corporate, gate/barrier theme."""
    },
    {
        "id": "A3",
        "name": "provenance_chain",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "EVERY FIELD HAS A SOURCE" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: An extracted data field with connected provenance metadata.

THE FIELD (center):
- Box with teal (#0D7377) border
- Content: "claim_number: 64166"
- Clean, prominent

CONNECTED METADATA (arrows pointing to field from surrounding badges):
- Badge 1 (teal): "Document: invoice.pdf"
- Badge 2 (teal): "Page: 1"
- Badge 3 (blue): "Chars: 245-250"
- Badge 4 (green): "Confidence: 0.95"
- Lines connecting each badge to the field

QUALITY GATE CHECK (below field):
- Checklist style:
  - "Present? [x]" with green check
  - "Confident? [x]" with green check
  - "Traceable? [x]" with green check
- Result banner: "PASS" in green

OWL CHARACTER (beside the field): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Inspector expression, holding magnifying glass, examining the provenance chain.

CAPTION (bottom): "If the source is missing or weak, the gate fails" in charcoal.

Style: Clean, minimal, corporate, data traceability theme."""
    },
    {
        "id": "B1",
        "name": "handoff_moment",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "CONFIDENT HANDOFF" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Two figures with a document being handed off between them.

LEFT SIDE (System):
- Robot or gear/cog icon
- Color: Teal (#0D7377)
- Processing a document
- Red "FAIL" indicator above
- Speech bubble: "I can't verify this"

CENTER:
- Document icon moving from left to right
- Arrow showing transfer direction
- Label: "REFER TO HUMAN"
- Clean handoff motion lines

RIGHT SIDE (Human):
- Human figure icon (simple, professional)
- Color: Medium blue (#4A90D9)
- Receiving the document with open hands
- Confident expression
- Speech bubble: "I'll take it from here"

VISUAL FLOW:
- Clear left-to-right handoff motion
- Professional, not frantic

OWL CHARACTER (in the center, facilitating): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Bridge pose, facilitating the handoff, helpful expression.

CAPTION (bottom): "The system doesn't guess. It asks for help." in charcoal.

Style: Clean, minimal, corporate, teamwork/handoff theme."""
    },
    {
        "id": "B2",
        "name": "required_fields",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "REQUIRED FOR AUTOMATION" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A checklist of 6 required fields with status indicators.

THE CHECKLIST (centered, vertical list):
- [x] Claim number - green checkmark (teal)
- [x] Policy number - green checkmark (teal)
- [x] Vehicle VIN - green checkmark (teal)
- [x] Claim date - green checkmark (teal)
- [ ] Total amount - RED X mark (hot pink) - highlighted/glowing
- [x] Line items - green checkmark (teal)

MISSING FIELD HIGHLIGHT:
- The "Total amount" row has a red/pink background
- Label: "MISSING"
- Arrow pointing to it

RESULT BANNER (below checklist):
- Large red "FAIL" badge
- Text: "Missing required field"
- Arrow pointing to human icon on the right

OWL CHARACTER (beside the checklist): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Pointing at the missing field, concerned/alert expression.

CAPTION (bottom): "Missing any required field? FAIL state." in charcoal.

Style: Clean, minimal, corporate, checklist/validation theme."""
    },
    {
        "id": "B3",
        "name": "two_vs_three_state",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "WHY THREE STATES?" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: Side-by-side comparison of two approaches.

LEFT SIDE (bad approach):
- Label: "TWO STATES"
- Two boxes stacked:
  - "SUCCESS" in green
  - "FAILURE" in red
- Gap between them with "???" and question marks
- Text: "Guesses when uncertain"
- Red X mark indicating this is wrong
- Danger/warning styling (light red background)

RIGHT SIDE (good approach):
- Label: "THREE STATES"
- Three boxes stacked:
  - "PASS" in green
  - "WARN" in yellow/amber
  - "FAIL" in red
- No gaps, complete coverage
- Text: "Flags when uncertain"
- Green checkmark indicating this is correct
- Safe/clean styling (light green background)

DIVIDING LINE: Thin charcoal line down the middle

OWL CHARACTER (on the right side): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Thumbs up, approving the three-state approach.

CAPTION (bottom): "Three-state systems ask. Two-state systems guess." in charcoal.

Style: Clean, minimal, corporate, comparison theme."""
    },
    {
        "id": "C1",
        "name": "stop_sign_moment",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "WHEN TO STOP" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A road with a stop sign and claim document approaching.

THE ROAD:
- Horizontal road running left to right
- Document/claim icon traveling on the road from left
- Motion lines showing movement

THE STOP SIGN:
- Large red octagonal stop sign
- "FAIL" written on it instead of "STOP"
- Color: Hot pink/red (#FF4081)
- Positioned in center of road

FAIL TRIGGERS (listed to the side of stop sign):
- "VIN mismatch"
- "Policy expired"
- "Required field missing"
- "Document unknown"
- "No primary component"
- Each with small X icons

AFTER THE STOP SIGN:
- Road continues to human figure icon
- Label: "Human review"
- Arrow showing redirect

OWL CHARACTER (as traffic cop): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). Traffic cop stance at the stop sign, holding up hand to stop.

CAPTION (bottom): "These aren't edge cases. These are signals." in charcoal.

Style: Clean, minimal, corporate, road/traffic theme."""
    },
    {
        "id": "C2",
        "name": "warning_flags",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "CONTINUE WITH FLAGS" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A document moving forward with warning flags trailing behind.

THE DOCUMENT:
- Claim document icon moving right
- Motion lines showing forward progress
- Yellow/amber glow around it
- "WARN" badge above it in yellow

FLAGS TRAILING BEHIND:
- Three small yellow triangular flags attached by strings
- Flag 1: "Service overdue"
- Flag 2: "Name mismatch"
- Flag 3: "Low confidence"
- Flags flutter behind the moving document

DESTINATION (right side):
- Box labeled "REVIEW QUEUE"
- Arrow pointing document toward it
- Text: "Someone checks later"

CONTRAST INSET (small, bottom corner):
- Small thumbnail showing FAIL = stopped
- Red X, document stopped

OWL CHARACTER (running alongside document): A cute cartoonish droid-style owl. Body hot pink (#FF4081). Heart on chest teal (#0D7377). Running motion, attaching flags to the document as it moves.

CAPTION (bottom): "Flagged, but not blocked. Someone reviews later." in charcoal.

Style: Clean, minimal, corporate, motion/progress theme."""
    },
    {
        "id": "C3",
        "name": "decision_tree",
        "prompt": """Create a square 1080x1080 pixel infographic with a clean, modern, corporate style.

BACKGROUND: Solid cream color (#FFF8F0).

HEADLINE (top, centered): "EVERY CHECK, THREE PATHS" in bold sans-serif, all caps, charcoal color (#2D2D2D).

MAIN ILLUSTRATION: A decision tree flowchart with three branches.

START NODE (top center):
- Box labeled "QUALITY CHECK"
- Charcoal background
- Three lines branching down from it

LEFT BRANCH (green/teal path):
- Diamond: "All clear?"
- Arrow down to box: "PASS"
- Color: Teal (#0D7377)
- Arrow to endpoint: "Continue automation"
- Green checkmark

CENTER BRANCH (yellow path):
- Diamond: "Flag raised?"
- Arrow down to box: "WARN"
- Color: Amber/yellow
- Arrow to endpoint: "Continue + note"
- Yellow flag icon

RIGHT BRANCH (red/pink path):
- Diamond: "Critical issue?"
- Arrow down to box: "FAIL"
- Color: Hot pink (#FF4081)
- Arrow to endpoint: "Refer to human"
- Human icon

BOTTOM TEXT:
- "Confident automation OR confident handoff"
- "Never uncertain continuation"
- Bold, centered

OWL CHARACTER (at the decision point): A cute cartoonish droid-style owl. Body teal (#0D7377). Heart on chest hot pink (#FF4081). At the top junction, directing traffic down the three paths.

CAPTION (bottom): "The system always knows its next step" in charcoal.

Style: Clean, minimal, corporate, flowchart/decision theme."""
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
    """Generate all 9 visuals for Post 06."""
    print("=" * 60)
    print("Generating 9 LinkedIn Post 06 Visuals")
    print("=" * 60)
    print()

    results = []

    for visual in VISUALS:
        visual_id = visual["id"]
        name = visual["name"]
        prompt = visual["prompt"]

        output_path = OUTPUT_DIR / f"post06_{visual_id}_{name}.png"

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
