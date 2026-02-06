"""Generate visual images for the Auditability blog post using Gemini."""

import os
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

from content_engine.utils.gemini_client import GeminiClient

# Ensure output directory exists
OUTPUT_DIR = Path("docs/visuals/images")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Brand colors for reference in prompts
BRAND = {
    "hot_pink": "#FF4081",
    "owl_green": "#0D7377",
    "charcoal": "#2D2D2D",
    "cream": "#FFF8F0",
}

VISUAL_PROMPTS = {
    "regulatory_evidence_matrix": """
Create a clean, professional infographic showing a regulatory compliance matrix for AI in insurance.

Design specifications:
- Background: warm cream color (#FFF8F0)
- Primary accent: teal/green (#0D7377)
- Secondary accent: hot pink (#FF4081)
- Style: Modern corporate infographic, flat design, clean typography

Layout (vertical):
1. Title at top: "Regulatory Requirements → Evidence Types" in bold dark text
2. Subtitle: "4 evidence types cover 12 regulatory requirements"

4 horizontal cards stacked vertically, each with:
- Teal (#0D7377) header bar with white text
- Light background content area
- Small flag icons (Swiss cross for CH, EU stars for EU)

Card 1: "FIELD-TO-SOURCE PROVENANCE"
- [CH] Decision traceability
- [CH] Reproducibility
- [EU] Record-keeping

Card 2: "DECISION AUDIT TRAIL"
- [CH] Explainability
- [EU] Transparency
- [EU] Governance

Card 3: "QUALITY GATE LOGS"
- [CH] Fallback mechanisms
- [CH] Human oversight
- [EU] Human oversight (high-risk)

Card 4: "OVERRIDE CAPTURE"
- [CH] Human oversight documentation
- [EU] Bias monitoring

Bottom right: A cute cartoon owl mascot with hot pink (#FF4081) body, big expressive eyes, and a teal heart on its chest. The owl is pointing at the matrix.

Key insight text at bottom: "Swiss + EU requirements converge on the same architecture"

Style: Professional but approachable, suitable for compliance documentation. Clean lines, readable text, modern corporate aesthetic.
""",

    "quality_gate_states": """
Create a clean, professional flowchart diagram showing three quality gate states for AI decision-making.

Design specifications:
- Background: warm cream color (#FFF8F0)
- Pass state: teal/green (#0D7377)
- Warn state: amber/orange (#F59E0B)
- Fail state: hot pink (#FF4081)
- Style: Modern flowchart, clean corporate design

Layout:
1. Title: "Quality Gates: PASS / WARN / FAIL"
2. Subtitle: "No silent decisions - every state is logged"

Flow diagram:
- Top: "INCOMING ITEM" rounded rectangle
- Arrow down to "QUALITY GATE CHECK" diamond
- Three arrows branching to three state boxes

Three state cards (side by side):

LEFT - PASS (teal background):
- Large checkmark icon
- "PASS" header
- "Proceed automatically"
- "No human review required"

CENTER - WARN (amber background):
- Warning triangle icon
- "WARN" header
- "Proceed with flag"
- "Sampling queue"

RIGHT - FAIL (hot pink background):
- X mark icon
- "FAIL" header
- "Block automation"
- "Route to human"

Below states: Horizontal confidence scale bar
- 0% to 100% with markers at 40% and 60%
- Labels: "REVIEW NEEDED" (0-40%), "DENY OK" (40-60%), "APPROVE OK" (60-100%)

Bottom metric box:
"REFER_TO_HUMAN: 60% → <5%"

Bottom right: Cute cartoon owl with teal (#0D7377) body, big expressive eyes, and hot pink heart, giving thumbs up.

Style: Professional flowchart suitable for architecture documentation. Clean, readable, modern.
""",

    "audit_trail_layers": """
Create a professional layered architecture diagram showing three audit trail layers for AI claims processing.

Design specifications:
- Background: warm cream color (#FFF8F0)
- Layer 1 color: teal/green (#0D7377)
- Layer 2 color: darker teal (#065F5F)
- Layer 3 color: hot pink (#FF4081)
- Style: Modern architecture diagram, layered stack

Layout (bottom to top):

Bottom: Source document icon (PDF file icon labeled "Invoice_64166.pdf")
Arrow pointing up

LAYER 1 (teal header): "FIELD-TO-SOURCE PROVENANCE"
Tagline: "Where did this data come from?"
Content card showing:
- Field: total_approved_amount
- Value: CHF 1,506.52
- Source: Invoice_64166.pdf, Page 1
- Confidence: 98%

Arrow pointing up

LAYER 2 (dark teal header): "DECISION AUDIT TRAIL"
Tagline: "How was this decision made?"
Content card showing:
- Decision: APPROVED
- Tier: keyword_match
- Confidence: 87%
- Model: v2.3.1

Arrow pointing up

LAYER 3 (hot pink header): "OVERRIDE CAPTURE"
Tagline: "When did humans intervene?"
Content card showing:
- Original: DENY (72%)
- Override: APPROVE
- Reason: "Policy amendment not in documents"
- Reviewer: adjuster_jm

Title at top: "Three Layers of Audit Evidence"
Subtitle: "Where? How? Who?"

Summary box at bottom:
"Layer 1: Where did it come from? → Invoice, Page 1"
"Layer 2: Why approved? → Keyword match, 87%"
"Layer 3: Why changed? → Missing document"

Bottom right: Cute cartoon owl with hot pink body, big expressive eyes, teal heart, holding a magnifying glass.

Style: Professional architecture diagram suitable for technical documentation. Clean layers, clear flow, readable text.
"""
}


def generate_image(client: GeminiClient, name: str, prompt: str) -> Path:
    """Generate an image using Gemini and save it."""
    print(f"Generating {name}...")

    image_bytes, metadata = client.generate_image(
        prompt=prompt,
        aspect_ratio="16:9",  # Landscape for infographics
    )

    output_path = OUTPUT_DIR / f"{name}.png"
    output_path.write_bytes(image_bytes)

    print(f"  Saved to {output_path}")
    if metadata.get("response_text"):
        print(f"  Response: {metadata['response_text'][:100]}...")

    return output_path


def main():
    """Generate all visual images."""
    print("=" * 60)
    print("Generating Auditability Blog Visuals (Gemini)")
    print("=" * 60)

    try:
        client = GeminiClient()
    except ValueError as e:
        print(f"ERROR: {e}")
        print("Please set GEMINI_API_KEY or GOOGLE_API_KEY in your .env file")
        return

    results = []
    for name, prompt in VISUAL_PROMPTS.items():
        try:
            path = generate_image(client, name, prompt)
            results.append((name, path, "success"))
        except Exception as e:
            print(f"  ERROR: {e}")
            results.append((name, None, str(e)))

    print("\n" + "=" * 60)
    print("Results:")
    print("=" * 60)
    for name, path, status in results:
        if status == "success":
            print(f"  [OK] {name}: {path}")
        else:
            print(f"  [FAIL] {name}: {status}")


if __name__ == "__main__":
    main()
