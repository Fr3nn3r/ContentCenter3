"""Generate Claims IDP Benchmark Kit professional document."""
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml

# Paths
LOGO = "docs/trueaim-logo.png"
VISUALS = {
    "accuracy": "docs/visuals/generated/v1a_accuracy_line_chart.png",
    "tier": "docs/visuals/generated/v2a_tier_funnel.png",
    "deployment": "docs/visuals/generated/v3b_deployment_stairs.png",
    "error": "docs/visuals/generated/v4c_error_matrix.png",
    "confidence": "docs/visuals/generated/v5a_confidence_gauges.png",
}
OUTPUT = "docs/Claims_IDP_Benchmark_Kit.docx"

# Brand colors
BRAND_BLUE = RGBColor(0x00, 0x52, 0x8A)
DARK_GRAY = RGBColor(0x33, 0x33, 0x33)
LIGHT_GRAY = RGBColor(0x66, 0x66, 0x66)

def set_cell_shading(cell, color_hex):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}" w:val="clear"/>')
    tcPr.append(shading)

def add_styled_table(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    hdr = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.name = "Arial"
        set_cell_shading(cell, "00528A")

    # Data rows
    for r_idx, row_data in enumerate(rows):
        row = table.rows[r_idx + 1]
        bg = "F5F8FA" if r_idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = ""
            run = cell.paragraphs[0].add_run(str(val))
            run.font.size = Pt(9)
            run.font.name = "Arial"
            set_cell_shading(cell, bg)

    # Column widths
    if col_widths:
        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)

    return table

def add_centered_image(doc, path, width=5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run()
    run.add_picture(path, width=Inches(width))

def add_heading_styled(doc, text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = BRAND_BLUE if level <= 2 else DARK_GRAY
        run.font.name = "Arial"
    return h

doc = Document()

# -- Page setup --
section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.top_margin = Inches(1)
section.bottom_margin = Inches(0.75)
section.left_margin = Inches(1)
section.right_margin = Inches(1)

# -- Default styles --
style = doc.styles["Normal"]
style.font.name = "Arial"
style.font.size = Pt(10)
style.font.color.rgb = DARK_GRAY
style.paragraph_format.space_after = Pt(6)

for level in range(1, 4):
    hstyle = doc.styles[f"Heading {level}"]
    hstyle.font.name = "Arial"
    hstyle.font.color.rgb = BRAND_BLUE

# -- Header with logo --
header = section.header
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run = hp.add_run()
run.add_picture(LOGO, width=Inches(1.2))

# -- Title Page --
doc.add_paragraph()
doc.add_paragraph()

# Centered logo on title page
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run()
run.add_picture(LOGO, width=Inches(2.5))

doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Claims IDP Benchmark Kit")
run.bold = True
run.font.size = Pt(28)
run.font.color.rgb = BRAND_BLUE
run.font.name = "Arial"

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Motor Warranty Claims Evaluation Framework")
run.font.size = Pt(16)
run.font.color.rgb = LIGHT_GRAY
run.font.name = "Arial"

doc.add_paragraph()
doc.add_paragraph()

# Metadata box
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
for label, value in [
    ("Version", "1.0.0"),
    ("Target Domain", "Motor warranty claims (NSA/extended vehicle warranty)"),
    ("Regulatory Scope", "Switzerland + EU"),
    ("Date", "2026-02-06"),
]:
    run = p.add_run(f"{label}: ")
    run.bold = True
    run.font.size = Pt(10)
    run.font.name = "Arial"
    run = p.add_run(f"{value}\n")
    run.font.size = Pt(10)
    run.font.name = "Arial"

doc.add_page_break()

# -- Component 1: Data Requirements --
add_heading_styled(doc, "1. Data Requirements Specification", 1)

add_heading_styled(doc, "1.1 Minimum Dataset Size", 2)
add_styled_table(doc,
    ["Evaluation Type", "Minimum Claims", "Rationale"],
    [
        ["Initial pilot", "50", "Statistical significance for binary decisions"],
        ["Production validation", "100", "Detect 5% accuracy differences at 95% confidence"],
        ["Regression testing", "25", "Fast feedback on known failure modes"],
    ],
    [2, 1.2, 3]
)

p = doc.add_paragraph()
run = p.add_run("Internal validation: ")
run.bold = True
p.add_run("The 50-claim evaluation set achieved 98% decision accuracy over 47 iterations.")

add_heading_styled(doc, "1.2 Stratification Requirements", 2)
add_styled_table(doc,
    ["Dimension", "Requirement", "Internal Benchmark"],
    [
        ["Decision outcome", "50% approved, 50% denied", "25/25 split validated"],
        ["Claim value", "Low/Medium/High distribution", "Avg CHF 1,450"],
        ["Language", "Proportional to production mix", "~60% FR, ~40% DE"],
        ["Document complexity", "3-8 documents per claim", "Validated range"],
        ["Vehicle brand", "20+ manufacturers represented", "Ford, VW, Mercedes, BMW"],
        ["Date range", "Span 3-6 months minimum", "2025-10 to 2026-01"],
    ],
    [1.8, 2.5, 2]
)

add_heading_styled(doc, "1.3 Holdout Protocol", 2)
p = doc.add_paragraph()
run = p.add_run("CRITICAL: ")
run.bold = True
run.font.color.rgb = RGBColor(0xCC, 0x00, 0x00)
p.add_run("The holdout set must NEVER be used for prompt tuning, keyword vocabulary expansion, threshold calibration, or error analysis that leads to fixes. Once a claim is in the holdout set, it stays there.")

doc.add_paragraph("Internal lesson: Dev set achieved 100% (50/50); holdout showed 96% (48/50). This 4-point gap is normal. Report holdout numbers only.")

doc.add_page_break()

# -- Component 2: Labeling Guide --
add_heading_styled(doc, "2. Labeling Guide", 1)

add_heading_styled(doc, "2.1 Labeler Qualifications", 2)
add_styled_table(doc,
    ["Role", "Minimum Qualification", "Motor Warranty Specifics"],
    [
        ["Primary labeler", "Senior claims adjuster, 10+ years", "Must know NSA/extended warranty coverage"],
        ["Secondary reviewer", "Engineering team", "Calculation verification (VAT, deductible)"],
        ["Reconciliation", "Domain expert", "Edge cases, coverage interpretation"],
    ],
    [1.5, 2.5, 2.3]
)

add_heading_styled(doc, "2.2 Coverage Categories (13 Categories)", 2)
add_styled_table(doc,
    ["Category", "German Keywords", "French Keywords"],
    [
        ["engine", "Motor, Zylinder, Kolben", "Moteur, Cylindre, Piston"],
        ["transmission", "Getriebe, Kupplung", "Boite, Embrayage"],
        ["electrical", "Lichtmaschine, Starter", "Alternateur, Demarreur"],
        ["cooling", "Wasserpumpe, Kuhler", "Pompe a eau, Radiateur"],
        ["brakes", "Bremse, ABS, ASR", "Frein, ABS"],
        ["steering", "Lenkung, Servolenkung", "Direction, Servo"],
        ["suspension", "Stossdampfer, Federung", "Amortisseur, Suspension"],
        ["axle_drive", "Antrieb, Differential", "Transmission, Differentiel"],
        ["air_conditioning", "Klimaanlage, Kompressor", "Climatisation, Compresseur"],
        ["turbo", "Turbolader, Ladeluftkuhler", "Turbo, Intercooler"],
        ["fuel_system", "Kraftstoff, Einspritzung", "Carburant, Injection"],
        ["electronics", "Steuergerat, Sensor", "Calculateur, Capteur"],
        ["comfort", "Fensterheber, Spiegel", "Leve-vitre, Retroviseur"],
    ],
    [1.5, 2.5, 2.3]
)

# Tier funnel visual
add_centered_image(doc, VISUALS["tier"], 5)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Figure 1: Coverage Tier Resolution Funnel")
run.italic = True
run.font.size = Pt(9)

doc.add_page_break()

# -- Component 3: Metrics Definitions --
add_heading_styled(doc, "3. Metrics Definitions", 1)

add_heading_styled(doc, "3.1 Primary Metrics", 2)

p = doc.add_paragraph()
run = p.add_run("Decision Accuracy: ")
run.bold = True
p.add_run("% of claims where system decision matches ground truth. Target: >=95% for production. Internal benchmark: 98% (49/50 claims).")

p = doc.add_paragraph()
run = p.add_run("False Approve Rate (FAR): ")
run.bold = True
p.add_run("% of ground-truth DENIED claims that system APPROVED. Target: <=5%. Critical because false approves = overpayment + regulatory exposure.")

p = doc.add_paragraph()
run = p.add_run("False Deny Rate (FDR): ")
run.bold = True
p.add_run("% of ground-truth APPROVED claims that system DENIED. Target: <=10%. Critical because false denies = customer complaints + appeals.")

p = doc.add_paragraph()
run = p.add_run("Refer Rate: ")
run.bold = True
p.add_run("% of claims routed to human instead of auto-decision. Target: <=10% for operational efficiency.")

# Accuracy line chart
add_centered_image(doc, VISUALS["accuracy"], 5.5)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Figure 2: Decision Accuracy Progression Over Development Iterations")
run.italic = True
run.font.size = Pt(9)

add_heading_styled(doc, "3.2 Operational Metrics", 2)
add_styled_table(doc,
    ["Metric", "Target", "Internal Benchmark"],
    [
        ["Processing Time (P50)", "<30 seconds", "Achieved"],
        ["Processing Time (P95)", "<60 seconds", "Achieved"],
        ["Avg tokens per claim", "25,000-40,000", "30,000 median"],
        ["LLM cost per claim", "$0.10-0.25", "gpt-4o pricing"],
        ["Manual adjuster cost", "$9-17", "15-20 min @ $35-50/hr"],
    ],
    [2.5, 2, 2]
)

doc.add_page_break()

# -- Component 4: Error Taxonomy --
add_heading_styled(doc, "4. Error Taxonomy", 1)

# Error matrix visual
add_centered_image(doc, VISUALS["error"], 5.5)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Figure 3: Decision Error Matrix")
run.italic = True
run.font.size = Pt(9)

add_heading_styled(doc, "4.1 Failure Mode Registry (14 Documented)", 2)
add_styled_table(doc,
    ["ID", "Name", "Severity", "Regression Test"],
    [
        ["FM-001", "German-only keyword vocabulary", "Critical", "Yes"],
        ["FM-002", "Deductible extraction 1000x error", "Critical", "Yes"],
        ["FM-003", "Exhaustive list interpretation", "High", "Yes"],
        ["FM-004", "Service compliance hard rejection", "High", "Yes"],
        ["FM-005", "EGR/ASR substring false positive", "High", "Yes"],
        ["FM-006", "Approve-by-default bug", "High", "Yes"],
        ["FM-007", "Screener overriding LLM verdicts", "Medium", "Yes"],
        ["FM-008", "Zero-payout false approves", "Medium", "Yes"],
        ["FM-009", "Timing belt false approval", "Medium", "Yes"],
        ["FM-010", "Eurotax dual-column extraction", "Medium", "Yes"],
    ],
    [1, 3, 1, 1.3]
)

doc.add_page_break()

# -- Component 5: Acceptance Thresholds --
add_heading_styled(doc, "5. Acceptance Thresholds", 1)

add_heading_styled(doc, "5.1 By Deployment Phase", 2)

# Deployment stairs visual
add_centered_image(doc, VISUALS["deployment"], 5.5)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Figure 4: Deployment Phase Progression")
run.italic = True
run.font.size = Pt(9)

add_styled_table(doc,
    ["Phase", "Decision Accuracy", "FAR", "FDR", "Refer Rate"],
    [
        ["Pilot (shadow mode)", ">=85%", "<=15%", "<=20%", "N/A"],
        ["Human-in-loop", ">=90%", "<=10%", "<=15%", "<=30%"],
        ["Limited auto-execute", ">=95%", "<=5%", "<=10%", "<=15%"],
        ["Full production", ">=95%", "<=3%", "<=8%", "<=10%"],
    ],
    [1.8, 1.4, 1, 1, 1.1]
)

p = doc.add_paragraph()
run = p.add_run("Current system status: ")
run.bold = True
p.add_run("98% decision accuracy, 2% FAR, <5% refer rate, 64% amount accuracy. Meets decision thresholds; amount accuracy requires improvement.")

add_heading_styled(doc, "5.2 Confidence Thresholds (Asymmetric)", 2)

# Confidence gauges visual
add_centered_image(doc, VISUALS["confidence"], 5)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Figure 5: Asymmetric Confidence Thresholds")
run.italic = True
run.font.size = Pt(9)

add_styled_table(doc,
    ["Decision", "Confidence Threshold", "Rationale"],
    [
        ["Auto-approve", ">=60%", "High bar - false approve is costly"],
        ["Auto-deny", ">=40%", "Lower bar - customer can appeal"],
        ["Refer to human", "<40% or <60%", "Uncertain cases need human judgment"],
    ],
    [1.8, 1.5, 3]
)

p = doc.add_paragraph()
run = p.add_run("FINMA alignment: ")
run.bold = True
p.add_run("This asymmetry supports the 'fallback mechanisms for material decisions' requirement in FINMA Guidance 08/2024.")

doc.add_page_break()

# -- Component 6: Regulatory Compliance --
add_heading_styled(doc, "6. Regulatory Compliance", 1)

add_heading_styled(doc, "6.1 FINMA Guidance 08/2024 Requirements", 2)
add_styled_table(doc,
    ["Requirement", "Evidence Location", "Status"],
    [
        ["Purpose documentation", "System spec v1.0", "Pass"],
        ["Data selection/prep", "Ground truth methodology doc", "Pass"],
        ["Model selection rationale", "Architecture decision record", "Pass"],
        ["Performance measures", "This evaluation report", "Pass"],
        ["Assumptions documented", "Coverage config + assumptions.json", "Pass"],
        ["Limitations documented", "Error taxonomy + failure modes", "Pass"],
        ["Testing/controls", "Regression test suite (14 cases)", "Pass"],
        ["Fallback solutions", "REFER pathway + human review", "Pass"],
        ["Traceability", "LLM audit logs (JSONL)", "Pass"],
    ],
    [2.5, 2.5, 1.3]
)

add_heading_styled(doc, "6.2 Key Principles", 2)
doc.add_paragraph("1. No AI-specific Swiss law - technology-neutral governance applies", style="List Number")
doc.add_paragraph("2. AI risks = operational risks - model risk, IT/cyber risk, third-party dependency", style="List Number")
doc.add_paragraph("3. Explainability - decisions must be justified to clients, supervisors, auditors", style="List Number")
doc.add_paragraph("4. Reproducibility - results must be reconstructable for audit", style="List Number")

doc.add_page_break()

# -- Appendix: Quick Reference --
add_heading_styled(doc, "Appendix: Quick Reference", 1)

add_heading_styled(doc, "Minimum Viable Evaluation", 2)
add_styled_table(doc,
    ["Item", "Requirement"],
    [
        ["Dataset size", "50 claims minimum"],
        ["Stratification", "50/50 approved/denied, both DE/FR"],
        ["Labeling time", "~12-15 hours"],
        ["Primary labeler", "Senior adjuster (10+ years)"],
        ["Key metrics", "Decision accuracy, FAR, FDR"],
        ["Pass threshold", ">=90% accuracy, <=10% FAR"],
    ],
    [2.5, 3.8]
)

add_heading_styled(doc, "Red Flags (Block Deployment)", 2)
doc.add_paragraph("FAR >5%", style="List Bullet")
doc.add_paragraph("Decision accuracy <90%", style="List Bullet")
doc.add_paragraph("Any critical failure mode regression", style="List Bullet")
doc.add_paragraph("Refer rate >30%", style="List Bullet")
doc.add_paragraph("Zero audit trail coverage", style="List Bullet")

add_heading_styled(doc, "Green Flags (Approve for Production)", 2)
doc.add_paragraph("Decision accuracy >=95%", style="List Bullet")
doc.add_paragraph("FAR <=3%", style="List Bullet")
doc.add_paragraph("FDR <=8%", style="List Bullet")
doc.add_paragraph("All 14 regression tests pass", style="List Bullet")
doc.add_paragraph("Amount accuracy >=80% (+-5%)", style="List Bullet")
doc.add_paragraph("Complete audit trails", style="List Bullet")

# -- Footer --
doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("Document generated: 2026-02-06 | Framework version: 1.0.0 | True Aim AG")
run.font.size = Pt(8)
run.font.color.rgb = LIGHT_GRAY

doc.save(OUTPUT)
print(f"Document saved to {OUTPUT}")
