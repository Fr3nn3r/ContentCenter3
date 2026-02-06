"""Generate benchmark kit visuals using Gemini-3."""

import os
from pathlib import Path

from dotenv import load_dotenv
load_dotenv()

from src.content_engine.utils.gemini_client import GeminiClient

# Brand colors for reference in prompts
BRAND = {
    "hot_pink": "#FF4081",
    "owl_green": "#0D7377",
    "charcoal": "#2D2D2D",
    "cream": "#FFF8F0",
    "light_green_bg": "#E8F4F4",
    "light_pink_bg": "#FFE4EC",
}

OUTPUT_DIR = Path("docs/visuals/generated")


def build_brand_context() -> str:
    """Build brand context string for all prompts."""
    return f"""
STRICT COLOR PALETTE (use ONLY these colors):
- Hot Pink {BRAND['hot_pink']} - for accents, warnings, "before" states, critical items
- Teal/Owl Green {BRAND['owl_green']} - for success, trust, "after" states, positive items
- Charcoal {BRAND['charcoal']} - for text only
- Cream {BRAND['cream']} - primary background color
- Light Green {BRAND['light_green_bg']} - success/after zone backgrounds
- Light Pink {BRAND['light_pink_bg']} - problem/before zone backgrounds

STYLE REQUIREMENTS:
- Clean, modern, minimalist infographic style
- Professional business presentation quality
- Clear visual hierarchy with bold headlines
- No photorealistic elements - flat design or simple illustrations only
- High contrast for readability
- Sans-serif typography
"""


VISUALS = [
    # Visual 1: Accuracy Journey (3 versions)
    {
        "id": "v1a_accuracy_line_chart",
        "name": "Accuracy Journey - Line Chart",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a professional infographic line chart titled "From 18% to 98%: The Accuracy Journey".

{build_brand_context()}

CHART SPECIFICATIONS:
- Cream (#FFF8F0) background
- Horizontal X-axis: "Iterations" from 1 to 47
- Vertical Y-axis: "Accuracy" from 0% to 100%
- Main line: Smooth curve starting at 18% (hot pink) transitioning to 98% (teal green) via gradient
- Line thickness: Bold, 4px equivalent

MILESTONE MARKERS (circles on the line):
1. Iteration #1 at 18%: Hot pink circle, label "Baseline"
2. Iteration #3 at 28%: Hot pink circle, label "+French keywords"
3. Iteration #13 at 76%: Gradient circle, label "Prompt fixes"
4. Iteration #19 at 92%: Teal circle, label "FAR reduced"
5. Iteration #25 at 100%: Teal circle, label "Dev milestone"
6. Iteration #26 at 98%: Teal circle, label "Holdout validated"

ADDITIONAL ELEMENTS:
- Subtitle: "47 iterations, 14 failure modes fixed" in charcoal
- Small cartoon owl (teal body, pink heart on chest) perched proudly at the 98% endpoint
- Footer note in small text: "*Dev set only; holdout shows 96-98%"

Style: Clean infographic, data visualization, business presentation quality.""",
    },
    {
        "id": "v1b_accuracy_bars",
        "name": "Accuracy Journey - Stacked Bars",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a professional infographic with stacked bar chart titled "Accuracy Progression by Phase".

{build_brand_context()}

CHART SPECIFICATIONS:
- Cream (#FFF8F0) background
- 6 vertical bars representing iterations: #1, #3, #13, #19, #25, #26
- Bar width: Consistent, with clear spacing between bars

EACH BAR COMPOSITION (stacked from bottom):
- Bottom section (Teal #0D7377): Correct decisions percentage
- Middle section (Hot Pink #FF4081): False rejects percentage
- Top section (Light Pink #FFE4EC with pink border): False approves percentage

BAR DATA:
- Bar 1 (Iter #1): 18% correct, large error sections
- Bar 2 (Iter #3): 28% correct
- Bar 3 (Iter #13): 76% correct
- Bar 4 (Iter #19): 92% correct
- Bar 5 (Iter #25): 100% correct (dev)
- Bar 6 (Iter #26): 98% correct

LABELS:
- Below each bar: Date and key fix applied
- Right side: Arrow showing "FAR: 44% to 2%" with gradient
- Legend showing what each color represents

Style: Clean infographic, stacked bar chart, business presentation quality. No owl in this version.""",
    },
    {
        "id": "v1c_accuracy_before_after",
        "name": "Accuracy Journey - Before/After Split",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a dramatic before/after split-screen infographic comparing Day 1 vs Day 47 of an AI system.

{build_brand_context()}

LEFT PANEL - "DAY 1" (Problem state):
- Light pink (#FFE4EC) background
- Large "18%" in hot pink (#FF4081), bold
- Text "ACCURACY" below the number
- Bullet points in charcoal:
  * "60% sent to human review"
  * "German-only vocabulary"
  * "44% false approve rate"
- Sad or confused owl silhouette (muted colors)

RIGHT PANEL - "DAY 47" (Success state):
- Light green (#E8F4F4) background
- Large "98%" in teal (#0D7377), bold
- Text "ACCURACY" below the number
- Bullet points in charcoal:
  * "<5% sent to human review"
  * "DE + FR vocabulary"
  * "2% false approve rate"
- Confident cartoon owl with checkmark, teal body (#0D7377), hot pink heart on chest

CENTER DIVIDER:
- Vertical gradient line from hot pink to teal
- Arrow pointing right with text "47 iterations"

Title at top: "The Transformation" in charcoal

Style: Split-screen comparison infographic, high contrast, clean modern design. The owl MUST appear on the right success panel with teal body and pink heart.""",
    },
    # Visual 2: Tier Cascade Funnel (3 versions)
    {
        "id": "v2a_tier_funnel",
        "name": "Tier Cascade - Vertical Funnel",
        "aspect_ratio": "9:16",
        "prompt": f"""Create a vertical funnel infographic titled "The Tier Cascade: Cost Optimization".

{build_brand_context()}

FUNNEL STRUCTURE (top to bottom, narrowing):
- Top entry: Wide bar labeled "100% of Line Items" in light pink background
- Funnel narrows through 4 tiers

TIER 1 - RULE ENGINE:
- Teal (#0D7377) section, darkest
- Width represents 14% of items
- Label: "Rules: 14% | $0.00"
- Side note: "Fees, consumables"
- Green checkmark for items exiting

TIER 1.5 - PART NUMBER:
- Teal (slightly lighter) section
- Width represents 29%
- Label: "Part DB: 29% | $0.00"
- Side note: "Database lookup"
- Green checkmark for items exiting

TIER 2 - KEYWORD MATCHER:
- Gradient teal-to-pink section
- Width represents 14%
- Label: "Keywords: 14% | $0.00"
- Side note: "DE/FR vocabulary"
- Green checkmark for items exiting

TIER 3 - LLM FALLBACK:
- Hot pink (#FF4081) section, narrowest
- Width represents 43%
- Label: "LLM: 43% | $0.003/item"
- Side note: "Complex decisions"
- Green checkmark for items exiting

BOTTOM SUMMARY BOX:
- Light green background
- Text: "57% resolved at $0 cost"
- Text: "Avg $0.01-0.03 per claim"

Style: Vertical funnel diagram, infographic, clean lines, professional. No owl.""",
    },
    {
        "id": "v2b_tier_pipeline",
        "name": "Tier Cascade - Horizontal Pipeline",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a horizontal pipeline infographic titled "Line Item Resolution Pipeline".

{build_brand_context()}

LAYOUT (left to right flow):

LEFT - INPUT:
- Hopper/funnel shape in light pink
- Label: "~350 items / 50 claims"

STAGE 1 - RULE ENGINE:
- Teal (#0D7377) rectangular box
- Large "14%" number
- "$0" cost badge below
- Arrow down to "Resolved" bucket

STAGE 2 - PART NUMBER:
- Teal (lighter shade) rectangular box
- Large "29%" number
- "$0" cost badge below
- Arrow down to "Resolved" bucket

STAGE 3 - KEYWORD:
- Gradient teal-to-pink rectangular box
- Large "14%" number
- "$0" cost badge below
- Arrow down to "Resolved" bucket

STAGE 4 - LLM:
- Hot pink (#FF4081) rectangular box
- Large "43%" number
- "$0.003" cost badge below
- Arrow down to "Resolved" bucket

BOTTOM - RESOLVED BUCKET:
- Long horizontal bar in light green
- "100% coverage decisions"

RIGHT - COST SUMMARY:
- "Total: $0.01-0.03/claim"
- "vs Manual: $9-17/claim"
- "98% savings" in bold teal

Flow arrows connecting stages horizontally, items dropping down to resolved bucket.

Style: Horizontal flow diagram, pipeline visualization, clean modern infographic. No owl.""",
    },
    {
        "id": "v2c_tier_onion",
        "name": "Tier Cascade - Concentric Circles",
        "aspect_ratio": "1:1",
        "prompt": f"""Create a concentric circles (onion diagram) infographic titled "Resolution Layers".

{build_brand_context()}

LAYOUT - Nested circles from outside to center:

OUTERMOST RING - TIER 1 (Rules):
- Teal (#0D7377) darkest shade
- Ring width proportional to 14%
- Label on ring: "Rules: 14%"

SECOND RING - TIER 1.5 (Part Numbers):
- Teal medium shade
- Ring width proportional to 29%
- Label: "Parts DB: 29%"

THIRD RING - TIER 2 (Keywords):
- Gradient teal to pink
- Ring width proportional to 14%
- Label: "Keywords: 14%"

CENTER CIRCLE - TIER 3 (LLM):
- Hot pink (#FF4081)
- Circle size proportional to 43%
- Label: "LLM: 43%"
- Small "$0.003/item" text

LEGEND (bottom right corner):
- Teal square: "$0 cost"
- Pink square: "API cost"

CALLOUT ANNOTATION:
- Arrow pointing to outer 3 rings
- Text: "57% zero-cost resolution"

Background: Cream (#FFF8F0)

Style: Concentric circles diagram, onion layers, clean infographic style. No owl.""",
    },
    # Visual 3: Deployment Gates (3 versions)
    {
        "id": "v3a_deployment_gates",
        "name": "Deployment Gates - Horizontal Progression",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a horizontal gate progression infographic titled "Deployment Gates: From Pilot to Production".

{build_brand_context()}

LAYOUT - 4 vertical gate barriers from left to right:

GATE 1 - PILOT (Shadow Mode):
- Light pink (#FFE4EC) colored gate
- Threshold box showing:
  * Accuracy: >=85%
  * FAR: <=15%
  * FDR: <=20%
- Label below: "Observe only"

GATE 2 - HUMAN-IN-LOOP:
- Gradient pink-to-teal gate
- Threshold box showing:
  * Accuracy: >=90%
  * FAR: <=10%
  * FDR: <=15%
  * Refer: <=30%
- Label: "Human reviews all"

GATE 3 - LIMITED AUTO:
- Light green (#E8F4F4) gate
- Threshold box showing:
  * Accuracy: >=95%
  * FAR: <=5%
  * FDR: <=10%
  * Refer: <=15%
- Label: "Low-value auto"

GATE 4 - FULL PRODUCTION:
- Teal (#0D7377) gate with checkmark
- Threshold box showing:
  * Accuracy: >=95%
  * FAR: <=3%
  * FDR: <=8%
  * Refer: <=10%
  * Amount: >=80%
- Label: "Full automation"

BOTTOM ARROW:
- Teal arrow spanning all gates
- Hot pink "YOU ARE HERE" marker between Gate 3 and 4
- Text: "Current: 98% accuracy, 2% FAR - Gate 4 eligible"

Background: Cream. Style: Gate/checkpoint progression diagram, clean infographic. No owl.""",
    },
    {
        "id": "v3b_deployment_stairs",
        "name": "Deployment Gates - Staircase Climb",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a staircase climbing infographic titled "Climbing to Production".

{build_brand_context()}

LAYOUT - 4 ascending steps from bottom-left to top-right:

STEP 1 (bottom, lowest):
- Light pink (#FFE4EC) colored step
- Label: "PILOT"
- Metrics: "85% / 15% FAR"
- Shortest height

STEP 2:
- Gradient pink-to-teal step
- Label: "HUMAN-IN-LOOP"
- Metrics: "90% / 10% FAR"
- Medium height

STEP 3:
- Light green (#E8F4F4) step
- Label: "LIMITED AUTO"
- Metrics: "95% / 5% FAR"
- Taller height

STEP 4 (top, highest):
- Teal (#0D7377) step
- Label: "FULL PRODUCTION"
- Metrics: "95% / 3% FAR"
- Tallest height
- Hot pink flag at the top

PROGRESS INDICATOR:
- Dotted line showing current position
- Position between Step 3 and Step 4
- Label: "Current: 98% accuracy"

OPTIONAL: Small cartoon owl climbing the stairs, currently between step 3 and 4, hot pink body, teal heart, determined expression.

Background: Cream. Style: Staircase/level progression infographic, gamification style, clean modern.""",
    },
    {
        "id": "v3c_deployment_dashboard",
        "name": "Deployment Gates - Traffic Light Dashboard",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a traffic light dashboard infographic titled "Deployment Readiness Dashboard".

{build_brand_context()}

LAYOUT - 4 columns (phases) with rows of traffic light indicators:

COLUMN HEADERS:
PILOT | HUMAN-IN-LOOP | LIMITED AUTO | PRODUCTION

ROW 1 - ACCURACY:
Thresholds: 85% | 90% | 95% | 95%
Current: 98%
All 4 circles: Teal (pass)

ROW 2 - FAR (False Approve Rate):
Thresholds: 15% | 10% | 5% | 3%
Current: 2%
All 4 circles: Teal (pass)

ROW 3 - FDR (False Deny Rate):
Thresholds: 20% | 15% | 10% | 8%
Current: 2%
All 4 circles: Teal (pass)

ROW 4 - REFER RATE:
Thresholds: N/A | 30% | 15% | 10%
Current: <5%
Circle 1: Gray outline (N/A), Circles 2-4: Teal (pass)

ROW 5 - AMOUNT ACCURACY:
Thresholds: 50% | 60% | 70% | 80%
Current: 64%
Circles 1-2: Teal (pass), Circle 3: Gradient (warning), Circle 4: Hot pink (fail)

BOTTOM SUMMARY:
- "Decision metrics: PRODUCTION READY" with teal checkmark
- "Amount accuracy: REQUIRES IMPROVEMENT" with hot pink warning

LEGEND:
- Teal circle = Pass
- Hot pink circle = Fail
- Gradient circle = Warning
- Gray outline = N/A

Background: Cream. Style: Dashboard with status indicators, traffic light system, clean data visualization. No owl.""",
    },
    # Visual 4: Error Taxonomy (3 versions)
    {
        "id": "v4a_error_tree",
        "name": "Error Taxonomy - Hierarchical Tree",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a hierarchical tree diagram infographic titled "Error Taxonomy: 3 Categories, 14 Failure Modes".

{build_brand_context()}

TREE STRUCTURE:

ROOT NODE (top center):
- "ERRORS" in charcoal box

THREE MAIN BRANCHES:

BRANCH 1 - DECISION ERRORS (left):
- Hot pink (#FF4081) header box
- Sub-branches:
  A) "False Reject" (light pink box)
     - component_coverage
     - service_compliance
     - policy_validity
     - document_missing
  B) "False Approve" (hot pink, bold border, CRITICAL badge)
     - coverage_gap
     - policy_exclusion
     - zero_payout
  C) "Refer Errors" (light pink, dashed border)
     - refer_should_approve
     - refer_should_deny

BRANCH 2 - AMOUNT ERRORS (center):
- Gradient pink-to-teal header box
- Sub-items:
  - extraction_error
  - calculation_error
  - coverage_disagreement
  - rate_interpretation
  - deductible_error

BRANCH 3 - PROCESSING ERRORS (right):
- Teal (#0D7377) header box
- Sub-items:
  - not_processed (CRITICAL badge)
  - timeout
  - extraction_failure
  - token_exceeded

LEGEND (bottom):
- Hot pink = High regulatory risk
- Gradient = Financial impact
- Teal = Operational
- "CRITICAL" badge = Block deployment

Background: Cream. Style: Organizational chart, tree hierarchy, clean infographic. No owl.""",
    },
    {
        "id": "v4b_error_sunburst",
        "name": "Error Taxonomy - Sunburst Radial",
        "aspect_ratio": "1:1",
        "prompt": f"""Create a sunburst/radial tree diagram infographic titled "Error Universe".

{build_brand_context()}

CIRCULAR LAYOUT - Rings radiating from center:

CENTER CIRCLE:
- "ERRORS" text in charcoal

FIRST RING (3 segments):
- DECISION segment (180 degrees): Hot pink (#FF4081)
- AMOUNT segment (90 degrees): Gradient pink-to-teal
- PROCESSING segment (90 degrees): Teal (#0D7377)

SECOND RING (subcategories):
Under DECISION:
- False Reject: Light pink
- False Approve: Darker hot pink
- Refer Errors: Lighter pink

Under AMOUNT:
- Extraction errors
- Calculation errors
- Interpretation errors

Under PROCESSING:
- Pipeline errors
- Resource errors

THIRD RING (specific error types):
- Individual small segments for each specific error
- Labels for critical ones: FM-001, FM-002, FM-005

OUTER ANNOTATIONS:
- "CRITICAL" callout pointing to coverage_gap and not_processed
- Severity dots (one, two, or three dots for severity level)

Background: Cream. Style: Sunburst diagram, radial hierarchy, data visualization. No owl.""",
    },
    {
        "id": "v4c_error_matrix",
        "name": "Error Taxonomy - Severity Matrix",
        "aspect_ratio": "1:1",
        "prompt": f"""Create a 2x2 severity matrix infographic titled "Error Severity Matrix".

{build_brand_context()}

MATRIX LAYOUT:
- Y-axis (vertical): "IMPACT" from Low (bottom) to High (top)
- X-axis (horizontal): "FREQUENCY" from Rare (left) to Common (right)

QUADRANT 1 - TOP LEFT (High Impact, Rare):
- Light pink (#FFE4EC) background
- Title: "Monitor Closely"
- Errors listed:
  * not_processed
  * fraud_missed
  * policy_exclusion

QUADRANT 2 - TOP RIGHT (High Impact, Common):
- Hot pink (#FF4081) background
- Title: "FIX IMMEDIATELY" in bold
- Circle/highlight around this quadrant
- Errors listed:
  * coverage_gap (FM-005)
  * extraction_error (FM-002)
  * component_coverage (FM-001, FM-003)

QUADRANT 3 - BOTTOM LEFT (Low Impact, Rare):
- Light green (#E8F4F4) background
- Title: "Accept & Document"
- Errors listed:
  * refer_should_deny
  * token_exceeded

QUADRANT 4 - BOTTOM RIGHT (Low Impact, Common):
- Gradient background
- Title: "Optimize Over Time"
- Errors listed:
  * coverage_disagreement
  * rate_interpretation
  * refer_should_approve

EACH ERROR as a dot:
- Size indicates number of claims affected
- Color indicates category (decision=pink, amount=gradient, processing=teal)

Subtitle: "14 failure modes mapped"

Background: Cream. Style: 2x2 matrix, quadrant analysis, strategic planning visual. No owl.""",
    },
    # Visual 5: Confidence Thresholds (3 versions)
    {
        "id": "v5a_confidence_gauges",
        "name": "Confidence Thresholds - Dual Gauges",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a dual gauge meter infographic titled "Asymmetric Confidence Thresholds" with subtitle "High bar to approve, low bar to deny".

{build_brand_context()}

LAYOUT - Two semicircular gauge meters side by side:

LEFT GAUGE - "AUTO-APPROVE":
- Semicircular meter (180 degrees)
- Scale from 0% to 100%
- Threshold marker at 60%: Bold hot pink (#FF4081) line
- Zone 0-60%: Light pink fill, labeled "REFER"
- Zone 60-100%: Teal fill, labeled "AUTO-APPROVE"
- Needle/indicator pointing at 60%
- Below: ">=60% confidence required"
- Rationale text: "False approve = overpayment + regulatory risk"

RIGHT GAUGE - "AUTO-DENY":
- Semicircular meter (180 degrees)
- Scale from 0% to 100%
- Threshold marker at 40%: Bold teal (#0D7377) line
- Zone 0-40%: Light pink fill, labeled "REFER"
- Zone 40-100%: Teal fill, labeled "AUTO-DENY"
- Needle/indicator pointing at 40%
- Below: ">=40% confidence required"
- Rationale text: "Customer can appeal, lower risk"

CENTER ELEMENT:
- Cartoon owl standing between the two gauges
- Owl body: Teal (#0D7377)
- Heart on chest: Hot pink (#FF4081)
- Wings extended, pointing to each gauge as if explaining
- Friendly, professional expression

BOTTOM TEXT:
- Arrow showing 20-point gap between thresholds
- "Intentional asymmetry"
- "FINMA-aligned: fallback for material decisions"

Background: Cream. Style: Gauge/meter visualization, dashboard style, clean infographic. Owl MUST appear.""",
    },
    {
        "id": "v5b_confidence_numberline",
        "name": "Confidence Thresholds - Number Line",
        "aspect_ratio": "16:9",
        "prompt": f"""Create a number line infographic titled "Confidence-Based Decision Routing".

{build_brand_context()}

MAIN ELEMENT - Horizontal number line:
- Scale from 0% on left to 100% on right
- Clear tick marks at 0%, 20%, 40%, 60%, 80%, 100%

ZONE COLORING:
- 0% to 40%: Light pink (#FFE4EC) with "?" icon
  Label above: "REFER TO HUMAN"

- 40% to 60%: Gradient zone
  Label above: "DENY OK" in teal text

- 60% to 100%: Light green (#E8F4F4)
  Label above: "APPROVE OK" in teal text

THRESHOLD MARKERS:
- At 40%: Teal (#0D7377) dashed vertical line
  Label: "Deny threshold"

- At 60%: Hot pink (#FF4081) solid vertical line
  Label: "Approve threshold"

EXAMPLES BELOW THE LINE (with arrows pointing to positions):
- At 35%: "Human review needed"
- At 50%: "Auto-deny allowed" (teal text)
- At 55%: "Human review (can't approve yet)"
- At 75%: "Auto-approve allowed" (teal text)

BOTTOM CALLOUT BOX:
- Light green border
- Text: "Why asymmetric? Approving incorrectly costs more than denying incorrectly."

Background: Cream. Style: Number line visualization, horizontal scale, clean infographic. No owl.""",
    },
    {
        "id": "v5c_confidence_flowchart",
        "name": "Confidence Thresholds - Decision Flow",
        "aspect_ratio": "9:16",
        "prompt": f"""Create a vertical flowchart infographic titled "Confidence-Based Routing Logic".

{build_brand_context()}

FLOWCHART (top to bottom):

START NODE (top):
- Rounded rectangle: "Claim Processed"
- Charcoal color

FIRST DIAMOND:
- "System Verdict?"
- Gradient border
- Two branches: APPROVE (right) and DENY (left)

APPROVE BRANCH (right side):
- Diamond: "Confidence >= 60%?"
- Hot pink (#FF4081) border
- YES arrow: Goes to teal box "AUTO-APPROVE" with text "High confidence, proceed"
- NO arrow: Goes to light pink box "REFER TO HUMAN" with text "Confidence too low to approve"

DENY BRANCH (left side):
- Diamond: "Confidence >= 40%?"
- Teal (#0D7377) border
- YES arrow: Goes to teal box "AUTO-DENY" with text "Customer can appeal"
- NO arrow: Goes to light pink box "REFER TO HUMAN" with text "Too uncertain to decide"

BOTTOM SUMMARY (three boxes in a row):
- AUTO-APPROVE (teal): "~45% of claims"
- AUTO-DENY (teal): "~50% of claims"
- REFER (light pink): "<5% of claims"

ANNOTATIONS:
- Near approve diamond: "60% threshold protects against false approves"
- Near deny diamond: "40% threshold enables automation"

Background: Cream. Style: Flowchart, decision tree, process diagram, clean infographic. No owl.""",
    },
]


def main():
    """Generate all benchmark kit visuals."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    client = GeminiClient()

    results = []

    for i, visual in enumerate(VISUALS, 1):
        print(f"\n[{i}/{len(VISUALS)}] Generating: {visual['name']}")
        print(f"    ID: {visual['id']}")
        print(f"    Aspect ratio: {visual['aspect_ratio']}")

        try:
            image_bytes, metadata = client.generate_image(
                prompt=visual["prompt"],
                aspect_ratio=visual["aspect_ratio"],
            )

            # Save image
            output_path = OUTPUT_DIR / f"{visual['id']}.png"
            output_path.write_bytes(image_bytes)

            print(f"    Saved: {output_path}")
            if metadata.get("response_text"):
                print(f"    Model notes: {metadata['response_text'][:100]}...")

            results.append({
                "id": visual["id"],
                "name": visual["name"],
                "status": "success",
                "path": str(output_path),
            })

        except Exception as e:
            print(f"    ERROR: {e}")
            results.append({
                "id": visual["id"],
                "name": visual["name"],
                "status": "failed",
                "error": str(e),
            })

    # Print summary
    print("\n" + "=" * 60)
    print("GENERATION SUMMARY")
    print("=" * 60)

    success = [r for r in results if r["status"] == "success"]
    failed = [r for r in results if r["status"] == "failed"]

    print(f"Success: {len(success)}/{len(VISUALS)}")
    print(f"Failed: {len(failed)}/{len(VISUALS)}")

    if failed:
        print("\nFailed visuals:")
        for r in failed:
            print(f"  - {r['name']}: {r['error']}")

    print(f"\nOutput directory: {OUTPUT_DIR.absolute()}")


if __name__ == "__main__":
    main()
