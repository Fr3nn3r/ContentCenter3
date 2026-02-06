"""Create Reference Architecture Word document."""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml


def set_cell_shading(cell, color_hex):
    """Set cell background color."""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}" w:val="clear"/>')
    tcPr.append(shading)


def create_document():
    doc = Document()

    # Page setup - A4
    section = doc.sections[0]
    section.page_width = Inches(8.27)
    section.page_height = Inches(11.69)
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)

    # Set default font
    style = doc.styles["Normal"]
    style.font.name = "Arial"
    style.font.size = Pt(10)
    style.paragraph_format.space_after = Pt(6)

    # Customize heading styles
    for level, (size, color) in enumerate([
        (Pt(18), RGBColor(0x00, 0x52, 0x8A)),  # Heading 1 - dark blue
        (Pt(14), RGBColor(0x00, 0x52, 0x8A)),  # Heading 2
        (Pt(11), RGBColor(0x33, 0x33, 0x33)),  # Heading 3
    ], start=1):
        hstyle = doc.styles[f"Heading {level}"]
        hstyle.font.name = "Arial"
        hstyle.font.size = size
        hstyle.font.color.rgb = color
        hstyle.font.bold = True
        hstyle.paragraph_format.space_before = Pt(12)
        hstyle.paragraph_format.space_after = Pt(6)

    # === TITLE ===
    title = doc.add_heading("Reference Architecture: Traceable Claims AI System", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for run in title.runs:
        run.font.color.rgb = RGBColor(0x00, 0x52, 0x8A)
        run.font.size = Pt(22)

    # === ARCHITECTURE DIAGRAM ===
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture("docs/visuals/claims-ai-reference-architecture.png", width=Inches(6.75))

    # === EXECUTIVE SUMMARY ===
    doc.add_heading("Executive Summary", level=1)
    p = doc.add_paragraph()
    p.add_run(
        "This reference architecture describes a traceable Claims AI system designed for regulated "
        "European insurance markets. The system combines deterministic rule-based processing with "
        "controlled LLM fallback, achieving "
    )
    r = p.add_run("98% decision accuracy")
    r.bold = True
    p.add_run(
        " while maintaining full audit trails required by FINMA and EU AI Act compliance frameworks. "
        "Approximately "
    )
    r = p.add_run("57% of coverage decisions")
    r.bold = True
    p.add_run(" are resolved through zero-cost deterministic methods before any LLM is invoked.")

    # === TIER CASCADE ===
    doc.add_heading("Tier Cascade Detail", level=1)
    p = doc.add_paragraph()
    p.add_run("The coverage screening uses a four-tier cascade with asymmetric cost and confidence profiles:")

    # Tier table
    headers = ["Tier", "Method", "Confidence", "Cost", "Use Case"]
    rows = [
        ["1", "Rule Engine", "100%", "$0", "Deterministic pattern matching"],
        ["1.5", "Part Number Lookup", "95%", "$0", "Database reference matching"],
        ["2", "Keyword Matcher", "70-90%", "$0", "Multilingual vocabulary matching"],
        ["3", "LLM Fallback", "40-85%", "~$0.003/item", "Semantic understanding"],
    ]

    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    hdr = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = ""
        p = cell.paragraphs[0]
        run = p.add_run(h)
        run.bold = True
        run.font.size = Pt(9)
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
            run = cell.paragraphs[0].add_run(val)
            run.font.size = Pt(9)
            run.font.name = "Arial"
            set_cell_shading(cell, bg)

    # Set column widths
    widths = [Inches(0.5), Inches(1.3), Inches(0.9), Inches(0.9), Inches(2.8)]
    for row in table.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = w

    # Key insight callout
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    r = p.add_run("Key Insight: ")
    r.bold = True
    r.font.color.rgb = RGBColor(0x00, 0x52, 0x8A)
    p.add_run("Rule Engine handles ~65% of NOT_COVERED decisions. Part Number + Keyword handle ~60% of COVERED decisions. ")
    r = p.add_run("57% of items resolved at Tier 1+2 with zero LLM cost.")
    r.bold = True

    # === QUALITY GATES ===
    doc.add_heading("Quality Gates", level=1)
    p = doc.add_paragraph("The system implements a three-state quality gate at each pipeline stage:")

    doc.add_paragraph("PASS: All required fields present, confidence above threshold → Continue to next stage", style="List Bullet")
    doc.add_paragraph("WARN: Minor gaps or edge-case confidence → Proceed with flag for human review", style="List Bullet")
    doc.add_paragraph("FAIL: Critical fields missing or confidence below minimum → Route to human adjuster", style="List Bullet")

    # === CONFIDENCE ASYMMETRY ===
    doc.add_heading("Confidence Asymmetry", level=1)
    p = doc.add_paragraph("Asymmetric confidence thresholds reflect the risk profile of each decision type:")

    # Confidence table
    conf_headers = ["Decision", "Threshold", "Rationale"]
    conf_rows = [
        ["COVERED", "≥ 60%", "High bar for approvals; false positives have direct cost impact"],
        ["NOT_COVERED", "≥ 40%", "Lower bar; customer retains appeal rights"],
        ["REVIEW_NEEDED", "Below thresholds", "Human adjuster makes final determination"],
    ]

    table2 = doc.add_table(rows=len(conf_rows) + 1, cols=len(conf_headers))
    table2.style = "Table Grid"
    table2.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr2 = table2.rows[0]
    for i, h in enumerate(conf_headers):
        cell = hdr2.cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.name = "Arial"
        set_cell_shading(cell, "00528A")

    for r_idx, row_data in enumerate(conf_rows):
        row = table2.rows[r_idx + 1]
        bg = "F5F8FA" if r_idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = ""
            run = cell.paragraphs[0].add_run(val)
            run.font.size = Pt(9)
            run.font.name = "Arial"
            set_cell_shading(cell, bg)

    widths2 = [Inches(1.2), Inches(1.0), Inches(4.2)]
    for row in table2.rows:
        for i, w in enumerate(widths2):
            row.cells[i].width = w

    # === AUDIT TRAIL ===
    doc.add_heading("Audit Trail & Provenance", level=1)
    p = doc.add_paragraph("Every processing step produces traceable artifacts:")

    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run("Document Provenance: ")
    r.bold = True
    p.add_run("Input hash (SHA-256), classification confidence, page/character position for extracted fields")

    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run("Decision Provenance: ")
    r.bold = True
    p.add_run("Model version, confidence scores, reasoning text, UTC timestamp")

    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run("Override Capture: ")
    r.bold = True
    p.add_run("Human overrides logged with operator ID and justification")

    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run("Reproducibility: ")
    r.bold = True
    p.add_run("Any decision can be reproduced given input hashes and system version")

    # === COST CONTROLS ===
    doc.add_heading("Cost Controls", level=1)

    cost_headers = ["Control", "Threshold", "Action"]
    cost_rows = [
        ["Token budget warning", "40,000 tokens/claim", "Log warning, continue"],
        ["Token budget hard limit", "60,000 tokens/claim", "Fail, route to manual"],
        ["Max line items", "35 items/claim", "Reject oversized invoices"],
        ["Concurrent LLM calls", "3 parallel requests", "ThreadPoolExecutor cap"],
        ["Retry limits", "3 attempts max", "Exponential backoff"],
    ]

    table3 = doc.add_table(rows=len(cost_rows) + 1, cols=len(cost_headers))
    table3.style = "Table Grid"
    table3.alignment = WD_TABLE_ALIGNMENT.CENTER

    hdr3 = table3.rows[0]
    for i, h in enumerate(cost_headers):
        cell = hdr3.cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        run.font.name = "Arial"
        set_cell_shading(cell, "00528A")

    for r_idx, row_data in enumerate(cost_rows):
        row = table3.rows[r_idx + 1]
        bg = "F5F8FA" if r_idx % 2 == 0 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = ""
            run = cell.paragraphs[0].add_run(val)
            run.font.size = Pt(9)
            run.font.name = "Arial"
            set_cell_shading(cell, bg)

    widths3 = [Inches(1.8), Inches(1.8), Inches(2.8)]
    for row in table3.rows:
        for i, w in enumerate(widths3):
            row.cells[i].width = w

    # Cost economics
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    r = p.add_run("Cost Economics: ")
    r.bold = True
    p.add_run("Avg tokens/claim: 25K-40K | Avg LLM cost/claim: $0.10-0.25 | LLM cost/item: ~$0.003")

    # === REGULATORY ALIGNMENT ===
    doc.add_heading("Regulatory Alignment", level=1)

    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run("FINMA Guidance: ")
    r.bold = True
    p.add_run("Full documentation of AI decision logic, explainable outputs, fallback mechanisms")

    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run("EU AI Act: ")
    r.bold = True
    p.add_run("Transparency requirements, human oversight at escalation points, technical documentation")

    p = doc.add_paragraph(style="List Bullet")
    r = p.add_run("Swiss Insurance Association: ")
    r.bold = True
    p.add_run("Customer appeal rights preserved, data minimization, regulatory retention policies")

    # === FOOTER ===
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(20)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Document version: 1.0 | Classification: Internal / Partner Distribution")
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    # Header
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = hp.add_run("Traceable Claims AI - Reference Architecture")
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    run.font.name = "Arial"

    # Footer with page number
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = fp.add_run("FINMA & EU AI Act Compliant | Page ")
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    run.font.name = "Arial"

    # Page number field
    run = fp.add_run()
    fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
    run._r.append(fldChar1)
    run = fp.add_run()
    instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
    run._r.append(instrText)
    run = fp.add_run()
    fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
    run._r.append(fldChar2)

    doc.save("docs/Reference_Architecture_Claims_AI.docx")
    print("Saved: docs/Reference_Architecture_Claims_AI.docx")


if __name__ == "__main__":
    create_document()
