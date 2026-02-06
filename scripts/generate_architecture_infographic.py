"""Generate Claims AI Reference Architecture infographic using Gemini."""

from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

from src.content_engine.utils.gemini_client import GeminiClient


def main():
    """Generate the architecture infographic."""

    prompt = """Create a professional enterprise architecture infographic for a "Traceable Claims AI System" for insurance.

VISUAL STYLE:
- Clean, modern enterprise architecture diagram style
- Professional color palette: blues, teals, and grays with accent colors for states
- Flat design with subtle shadows for depth
- Clear visual hierarchy with proper spacing
- White/light background for print-readiness

LAYOUT (Left to Right Flow):
Show an 8-stage horizontal pipeline with these labeled boxes connected by arrows:

1. DOCUMENT INGESTION (left side)
   - Icon: stack of documents
   - Label: "3-8 docs/claim"
   - Show: German & French flags

2. CLASSIFICATION & ROUTING
   - Icon: sorting/filter symbol
   - Show branching paths for document types

3. FIELD EXTRACTION
   - Icon: magnifying glass over form
   - Show: data fields being extracted

4. QUALITY GATES (diamond decision point)
   - Three colored outputs:
     * Green arrow: "PASS"
     * Yellow arrow: "WARN"
     * Red arrow: "FAIL → Human"

5. COVERAGE SCREENING - TIER CASCADE (prominent section)
   - Show 4 nested tiers as stacked layers:
     * Tier 1: "Rule Engine" (100% confidence, $0)
     * Tier 1.5: "Part Number Lookup" (95%, $0)
     * Tier 2: "Keyword Matcher" (70-90%, $0)
     * Tier 3: "LLM Fallback" (40-85%, ~$0.003)
   - Callout bubble: "57% resolved without LLM"

6. CALCULATION ENGINE
   - Icon: calculator
   - Show: deductibles, rates

7. DECISION OUTPUT (three paths)
   - Green box: "APPROVED"
   - Red box: "DENIED"
   - Yellow box: "REVIEW NEEDED → Human"

8. AUDIT LOG (right side, connecting to all stages)
   - Icon: document with checkmark
   - Dashed lines connecting from each stage
   - Labels: "Full Provenance", "Reproducible"

BOTTOM SECTION - Key Metrics Bar:
- "98% Decision Accuracy"
- "57% Zero-Cost Resolution"
- "14 Documented Failure Modes"
- "$0.10-0.25 Cost/Claim"

HEADER:
"Traceable Claims AI - Reference Architecture"

FOOTER:
Small text: "FINMA & EU AI Act Compliant"

Make it look like a professional enterprise architecture diagram suitable for presenting to IT architects and compliance officers. Clean, readable, with clear data flow. Infographic style that could be printed on a single page."""

    client = GeminiClient()

    print("Generating architecture infographic with Gemini...")

    image_bytes, metadata = client.generate_image(
        prompt=prompt,
        aspect_ratio="16:9",  # Landscape for architecture diagram
    )

    # Save the image
    output_path = Path("docs/visuals/claims-ai-reference-architecture.png")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(image_bytes)

    print(f"Saved infographic to: {output_path}")

    if metadata.get("response_text"):
        print(f"Gemini response: {metadata['response_text']}")


if __name__ == "__main__":
    main()
