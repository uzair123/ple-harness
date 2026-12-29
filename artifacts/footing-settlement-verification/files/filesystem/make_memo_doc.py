import docx
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_memo():
    doc = docx.Document('Thelbridge_Verification_Memo_TEMPLATE_v1.docx')
    
    # Preserve top 3 paragraphs (P0, P1, P2) from template:
    # P0: THELBRIDGE PROJECT MANAGEMENT SERVICES
    # P1: Address / Phone / Web
    # P2: VERIFICATION MEMORANDUM
    p_count = len(doc.paragraphs)
    for i in range(p_count - 1, 2, -1):
        p = doc.paragraphs[i]
        p._element.getparent().remove(p._element)

    # Style helpers
    def add_p(text="", space_before=0, space_after=4.5, line_spacing=1.15, bold=False, italic=False, size=10, color=None, align=WD_ALIGN_PARAGRAPH.LEFT):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        if text:
            run = p.add_run(text)
            run.font.name = 'Calibri'
            run.font.size = Pt(size)
            run.bold = bold
            run.italic = italic
            if color:
                run.font.color.rgb = color
        return p

    def add_header_line(label, value):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.15
        r_lbl = p.add_run(f"{label}:\t")
        r_lbl.font.name = 'Calibri'
        r_lbl.font.size = Pt(10)
        r_lbl.bold = True
        r_val = p.add_run(value)
        r_val.font.name = 'Calibri'
        r_val.font.size = Pt(10)
        return p

    def add_sec_heading(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.keep_with_next = True
        run = p.add_run(title)
        run.font.name = 'Calibri'
        run.font.size = Pt(10.5)
        run.bold = True
        return p

    def add_subsec_heading(title):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.keep_with_next = True
        run = p.add_run(title)
        run.font.name = 'Calibri'
        run.font.size = Pt(10)
        run.bold = True
        return p

    def add_bullet(p_text, bold_prefix="", level=0):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.25 * (level + 1))
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.line_spacing = 1.15
        r_bullet = p.add_run("•  ")
        r_bullet.font.name = 'Calibri'
        r_bullet.font.size = Pt(10)
        r_bullet.bold = True
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = 'Calibri'
            r_pre.font.size = Pt(10)
            r_pre.bold = True
        r_body = p.add_run(p_text)
        r_body.font.name = 'Calibri'
        r_body.font.size = Pt(10)
        return p

    def set_cell_props(cell, fill=None, top=80, bottom=80, left=120, right=120, align_v=WD_ALIGN_VERTICAL.TOP):
        cell.vertical_alignment = align_v
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
            node = OxmlElement(f'w:{m}')
            node.set(qn('w:w'), str(val))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)
        if fill:
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill}"/>')
            tcPr.append(shd)

    def format_table(table, col_widths=None, border_color="D3D3D3"):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblPr = table._tbl.tblPr
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>\n'
            f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>\n'
            f'  <w:left w:val="none"/>\n'
            f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>\n'
            f'  <w:right w:val="none"/>\n'
            f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>\n'
            f'  <w:insideV w:val="none"/>\n'
            f'</w:tblBorders>'
        )
        tblPr.append(borders)
        
        # Header repeat
        header_tr = table.rows[0]._tr.get_or_add_trPr()
        header_tr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
        
        # CantSplit for all rows
        for row in table.rows:
            row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

        if col_widths:
            for row in table.rows:
                for idx, width in enumerate(col_widths):
                    row.cells[idx].width = width

    def set_callout_borders(table, border_color="003366", bg_color="F4F7FA"):
        tblPr = table._tbl.tblPr
        borders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>\n'
            f'  <w:top w:val="none"/>\n'
            f'  <w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>\n'
            f'  <w:bottom w:val="none"/>\n'
            f'  <w:right w:val="none"/>\n'
            f'  <w:insideH w:val="none"/>\n'
            f'  <w:insideV w:val="none"/>\n'
            f'</w:tblBorders>'
        )
        tblPr.append(borders)
        for row in table.rows:
            row._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
            for cell in row.cells:
                set_cell_props(cell, fill=bg_color, top=140, bottom=140, left=180, right=180)

    # ----------------- MEMO HEADER METADATA -----------------
    add_header_line("To", "Adrian Vance, Project Engineer (Structural/Geotechnical), Owner's Representative")
    add_header_line("From", "Rahul Nimkar, Geotechnical Reviewer, Thelbridge Project Management Services")
    add_header_line("Cc", "Rachel Marlbeck, University Program Director, Thornbury State University (Owner)")
    add_header_line("Date", "07/20/2026")
    add_header_line("Subject", "Package A Verification Register Item 051 — Block C Spread Footings and Long-Term Clay Settlement Review")

    # Divider
    p_div = doc.add_paragraph()
    p_div.paragraph_format.space_before = Pt(4)
    p_div.paragraph_format.space_after = Pt(8)
    p_div_border = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="1" w:color="003366"/></w:pBdr>')
    p_div._p.get_or_add_pPr().append(p_div_border)

    # ----------------- 1. PURPOSE -----------------
    add_sec_heading("1.  PURPOSE")
    add_p(
        "This memorandum sets out the geotechnical verification review for Item 051 on the Package A Review Comment and "
        "Verification Register for the Birchwood Village Expansion Program, assigned to Rahul Nimkar, Geotechnical Reviewer. "
        "Item 051 falls due on July 20, 2026, two calendar days in advance of the contractual hold-point for the Level-3 concrete "
        "placement (scheduled for 0530 on July 22, 2026) and three weeks prior to the scheduled mobilization for the Block B plant-room "
        "deep excavation on August 10, 2026."
    )
    add_p(
        "Item 051 addresses the serviceability and settlement performance of the spread-footing foundation system supporting Block C "
        "(a six-story student housing residential facility constructed over a shared podium, without a basement level). Block C "
        "is founded on twelve isolated reinforced concrete spread footings (F-C1 through F-C12) bearing within the Stratum 1 upper sand "
        "at approximate underside elevation El. 740.5 ft (approximately 2.5 ft above the top of the underlying clay stratum). The foundation "
        "system is underlain by the 18-ft-thick compressible Stratum 2 clay aquitard (USCS classification CL, extending from El. 738.0 ft "
        "down to El. 720.0 ft), which is characterized by laboratory incremental-loading consolidation testing as essentially normally "
        "consolidated (compression index Cc = 0.28, initial void ratio e0 = 0.92, preconsolidation pressure σ'p = 1,900 psf, and in-situ "
        "effective overburden pressure σ'0 = 1,850 psf; OCR = 1.03). Under service gravity loads (service dead load plus live load, D + L), "
        "overlapping column stress fields generate a net vertical stress increase of approximately Δσ = 900 psf at mid-layer depth (El. 729.0 ft)."
    )
    add_p(
        "The purpose of this review is to determine whether: (a) the design settlement calculation CB-GEO-007 Rev.0, prepared and sealed "
        "by Gregory Nash, PE, of Calloway Braddock Structural Engineers, LLC, represents a complete and technically sound analysis that "
        "explicitly accounts for long-term consolidation of the underlying clay; (b) the predicted total and differential settlements "
        "satisfy the governing contract tolerances established in Specification Section 31 20 00 Article 3.6.A (maximum total settlement "
        "of 1.0 inch, maximum differential settlement of 0.5 inch over 30 ft) and the angular distortion limit of 1/500 established in "
        "the project structural criteria; (c) the design predictions reconcile with the empirical field monitoring data recorded by the "
        "Contractor's survey crew across 15 bi-weekly leveling rounds (SM-BLKC-2026-Rev14), which recorded a cumulative settlement of "
        "0.61 inches at interior monitoring point MP-7 as of June 26, 2026; and (d) Register Item 051 can be formally dispositioned under "
        "Thelbridge project verification conventions. Where deficiencies prevent item closure, this memorandum identifies the governing "
        "contractual non-conformances, establishes the mandatory technical deliverables required for resolution, and assigns the "
        "responsible entities accountable for producing them."
    )

    # ----------------- 2. DOCUMENTS REVIEWED -----------------
    add_sec_heading("2.  DOCUMENTS REVIEWED")
    add_p(
        "The geotechnical verification of Register Item 051 was performed through an independent, rigorous review of the complete "
        "project design, specification, laboratory testing, and field monitoring record. The primary documents relied upon in this "
        "evaluation are tabulated below by item number, document title and identifier, authoring firm and date, and key technical scope:"
    )

    # Streamlined 4-column Table of Reviewed Documents (width 6.75 in)
    docs_data = [
        ("1", "Geotechnical Investigation Report — Package A\nDoc ID: KGI-2024-0417 Rev.2", "Kelbrook Geotechnical, Inc.\nDate: 02/14/2025", "Governing geotechnical report; establishes site stratigraphy, water table El. 742.0, confined head El. 738.0, and explicitly directs EOR in §9.1 to compute consolidation settlement of the clay under footing stress increase."),
        ("2", "Boring Logs & Groundwater Monitoring (Appendix A)\nDoc ID: KGI-2024-0417 App. A", "Kelbrook Geotechnical, Inc.\nDate: 11/22/2024", "Subsurface logs B-01 to B-09; specifically Boring B-09 located at center of Block C footprint (ground El. 749.9, upper sand to El. 738.0, CL clay El. 738.0–720.0, SW-GW aquifer below El. 720.0, water El. 742.0)."),
        ("3", "Laboratory Consolidation Test Report — ASTM D2435\nDoc ID: VMT-2025-0109-CON Rev.0", "Vantree Materials Testing, LLC\nTalia Brennard, PE — 01/09/2025", "1D incremental loading consolidation tests on undisturbed Shelby tubes B-06 U3 and B-08 U2; yields Cc = 0.28, Cr = 0.045, e0 = 0.92, σ'0 = 1,850 psf, σ'p = 1,900 psf, OCR = 1.03, and cv = 4.4×10⁻⁴ cm²/s."),
        ("4", "Geotechnical Laboratory Index Test Data\nDoc ID: VMT-2024-0917-PkgA-INDEX", "Vantree Materials Testing, LLC\nDate: 12/18/2024", "Atterberg limits (LL=41, PL=20, PI=21), moisture contents, and design unit weights: Stratum 1 sand γ = 118 pcf, Stratum 2 clay γ = 120 pcf, Stratum 3 dense sand and gravel γ = 130 pcf."),
        ("5", "Design Calculation Sheet — Block C Spread Footings\nDoc ID: CB-GEO-007 Rev.0", "Calloway Braddock Structural Eng.\nGregory Nash, PE — 09/30/2025", "EOR foundation settlement calculation (Sheets 1–5). Computes Schmertmann elastic settlement (0.71–0.90 in) on Sheet 3 but leaves Sheet 4 consolidation blank ('Not computed')."),
        ("6", "Design Basis Memorandum (DBM) — Package A\nDoc ID: CB-DBM-001 Rev.2", "Calloway Braddock Structural Eng.\nGregory Nash, PE — 11/14/2025", "Governing structural design criteria; §6.3 (serviceability load combinations D+L), §7.3 (Block C shallow foundations), §9 (controlling geotechnical parameters summary)."),
        ("7", "Project Specification Section 31 20 00 — Earth Moving\nDoc ID: Spec 31 20 00 Rev.3", "Calloway Braddock Structural Eng.\nGregory Nash, PE — 03/06/2026", "Article 3.6 (Settlement Tolerance: 1.0 in total / 0.5 in differential over 30 ft; Paragraph B mandates written notification and STOP-WORK / LOAD HOLD if tolerances are exceeded)."),
        ("8", "Project Specification Section 09 21 16 — Partitions\nDoc ID: Spec 09 21 16 Rev.2", "Keil & Draycott Architects, LLC\nDate: 03/06/2026", "Article 2.2.B & 3.3.C (head-of-wall slip track max vertical movement allowance = 3/4 in); Article 3.3 (L/480 deflection limit for partitions damaged by large deflections)."),
        ("9", "Settlement Monitoring Records — Block C Spread Footings\nDoc ID: SM-BLKC-2026-Rev14 (Rounds 1–15)", "Rowan Bay Constructors, Inc.\nDennis Halloran, PLS — 06/26/2026", "Workbook containing 15 bi-weekly leveling rounds on pins MP-1 to MP-12 (12/12/2025 to 06/26/2026); closed-loop digital leveling on primary benchmark BM-SITE-A1."),
        ("10", "Structural Drawing S-101 — Foundation Plan\nDoc ID: S-101 Rev.4", "Calloway Braddock Structural Eng.\nDate: 04/10/2026", "Foundation layout for Blocks A, B, and C; Block C spread footing notes, column grid B–L / 6–8, bearing callouts, and settlement monitoring requirements."),
        ("11", "Structural Drawing S-201 — Foundation Sections & Details\nDoc ID: S-201 Rev.4", "Calloway Braddock Structural Eng.\nDate: 04/10/2026", "Detail 3/S-201 (Typical Spread Footing — Block C); details footing thickness (2'-0\"), bearing elevation, dowels, and net allowable bearing pressure of 4,000 psf."),
        ("12", "Thelbridge Review Comment and Verification Register\nDoc ID: Verification Register — Package A", "Thelbridge Project Management\nAdrian Vance — 07/15/2026", "Register tracking open items 048–057; defines Item 051 scope, reference values, reviewer assignments, and verification conventions (VERIFIED / NOT VERIFIED)."),
        ("13", "Progress Meeting Minutes No. 26\nDoc ID: Meeting Minutes No. 26", "Thelbridge Project Management\nAdrian Vance — 07/10/2026", "Bi-weekly meeting held 07/09/2026; records Item 26.4.1 (open items), Item 26.7.1 (Block C settlement trend at 0.61 in cumulative), and Action Items AI-26-09/10."),
        ("14", "Owner Directive Email — Level-3 Pour Verification\nDoc ID: Email Correspondence", "Thornbury State University\nRachel Marlbeck — 07/06/2026", "Owner directive mandating written Thelbridge verification prior to permanent work release; requires status across all open register items by 07/20/2026."),
        ("15", "Level-3 Pour Readiness Notification\nDoc ID: Email Correspondence", "Rowan Bay Constructors, Inc.\nSteven Kendrow — 07/14/2026", "Contractor formal notice requesting verification release for 07/22/2026 placement at 0530; cites material compliance across Level-2 concrete, rebar, compaction, and cover."),
        ("16", "Monthly Progress Report No. 14 (June 2026)\nDoc ID: MPR-014", "Thelbridge Project Management\nDate: 07/06/2026", "Section 5.5 tracks Block C settlement monitoring through 06/26/2026 (0.61 in cumulative) and ties verification to Register Item 051.")
    ]

    t_docs = doc.add_table(rows=len(docs_data) + 1, cols=4)
    col_w = [Inches(0.40), Inches(2.10), Inches(1.50), Inches(2.75)]
    format_table(t_docs, col_w)
    
    headers = ["#", "Document Title & Identification", "Author / Organization & Date", "Key Technical Content & Relevance to Item 051"]
    for c_idx, h_text in enumerate(headers):
        cell = t_docs.cell(0, c_idx)
        set_cell_props(cell, fill="EAECEE", top=70, bottom=70, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(h_text)
        r.font.name = 'Calibri'
        r.font.size = Pt(8.5)
        r.bold = True

    for r_idx, row_data in enumerate(docs_data):
        row = t_docs.rows[r_idx + 1]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            fill_color = "F9FAFB" if r_idx % 2 == 1 else "FFFFFF"
            set_cell_props(cell, fill=fill_color, top=55, bottom=55, left=100, right=100)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = 'Calibri'
            r.font.size = Pt(8.5)

    # ----------------- 3. BASIS OF REVIEW -----------------
    add_sec_heading("3.  BASIS OF REVIEW")
    add_p(
        "The review of Item 051 was conducted in accordance with the governing building codes, consensus engineering standards, "
        "contract specifications, and project design basis documents. The specific criteria applied to this evaluation comprise:"
    )
    add_bullet(
        "Project Specification Section 31 20 00 Article 3.6.A establishes the governing serviceability settlement criteria: "
        "Total settlement 1.0 inch maximum; differential settlement 0.5 inch maximum over 30 ft.",
        "Settlement Tolerances (Spec 31 20 00 §3.6.A): "
    )
    add_bullet(
        "Project Specification Section 31 20 00 Article 3.6.B explicitly states: 'The tolerances of Paragraph A apply to the completed "
        "foundation system as constructed on the accepted subgrade and structural fill delivered under this Section. Where predicted or "
        "monitored settlements exceed the tolerances of Paragraph A, the Structural Engineer of Record shall be notified in writing and "
        "no additional load shall be applied until a written disposition is issued.' Paragraph C further mandates immediate reporting "
        "when cumulative settlement approaches either tolerance limit.",
        "Mandatory Load-Hold and Notification Mandate (Spec 31 20 00 §3.6.B–C): "
    )
    add_bullet(
        "Design Basis Memorandum CB-DBM-001 Rev.2 Section 7.3 stipulates that Block C is founded on isolated spread footings bearing "
        "on the upper sand (SP-SM) above the compressible CL clay layer. Settlement of the clay layer is governed as a serviceability "
        "limit state evaluated under service load combinations (unfactored D + L per ASCE 7-16 Appendix C and DBM §6.3) against "
        "Specification 31 20 00 Article 3.6 tolerances. DBM Section 9 re-affirms controlling geotechnical design parameters (H = 18 ft, "
        "γtotal = 120 pcf, Cc = 0.28, e0 = 0.92, σ'0 = 1,850 psf, σ'p = 1,900 psf) and explicitly mandates that the Kelbrook Geotechnical "
        "Investigation Report governs over all other structural design documents in the event of conflict.",
        "Design Basis Memorandum Serviceability Governance (CB-DBM-001 Rev.2 §6.3, §7.3, §9): "
    )
    add_bullet(
        "Kelbrook Geotechnical Investigation Report KGI-2024-0417 Rev.2 Section 9.1 explicitly directs: 'Because the clay is "
        "normally-consolidated, the Structural Engineer of Record must explicitly compute consolidation settlement of the clay under the "
        "stress increase q at mid-depth of the clay caused by each governing footing, using the parameters in Table 5-1; The computed "
        "settlement must be reconciled against the total-and-differential settlement tolerances specified in the project structural criteria; "
        "If computed settlement exceeds tolerance, footing sizes may be adjusted to reduce the stress increase, footings may be combined "
        "into a mat, or a deep-foundation alternative may be considered.' Section 8.1 and Table 8-1 provide sensitivity benchmarks for "
        "one-dimensional consolidation settlement Sc as a function of mid-clay net stress increase.",
        "Geotechnical Investigation Report Mandatory Directive (KGI-2024-0417 Rev.2 §9.1): "
    )
    add_bullet(
        "Specification Section 09 21 16 Article 2.2.B and Article 3.3.C mandate slotted deflection head-of-wall slip-track assemblies "
        "engineered for a maximum vertical movement allowance of 3/4 inch (0.75 in). Article 3.3 enforces an L/480 post-attachment deflection "
        "limit on supporting structural elements carrying brittle non-structural finishes (including full-height CMU partitions, gypsum board, "
        "and ceramic wall tile). AISC Design Guide 3 ('Serviceability Design Considerations for Low-Rise Buildings') and Bjerrum (1963) "
        "establish an angular distortion threshold of δ/L ≤ 1/500 (0.0020 rad) to prevent visible diagonal shear cracking in plaster, gypsum board, "
        "and mortar-set unit masonry veneer (specified at 55 psf of wall area per DBM Section 4.1).",
        "Architectural Partition and Distortion Thresholds (Spec 09 21 16 §2.2.B, §3.3; AISC DG 3): "
    )
    add_bullet(
        "Classical Terzaghi one-dimensional consolidation theory (ASTM D2435 basis) was applied to model primary consolidation settlement "
        "Sc across the 18-ft clay stratum. Immediate elastic settlement Si was reviewed against the Schmertmann, Hartman, and Brown (1978) "
        "strain-influence method. Time-rate of consolidation was evaluated using Terzaghi's dimensionless time factor Tv = cv·t / Hdr² under "
        "double-drainage boundary conditions (Stratum 1 sand above El. 738.0 ft; Stratum 3 dense sand and gravel aquifer below El. 720.0 ft; Hdr = 9.0 ft).",
        "Theoretical Geotechnical Analysis Standards: "
    )
    add_bullet(
        "In accordance with Thelbridge project conventions recorded on the Verification Register COVER sheet (Row 28), design reviews "
        "are dispositioned using the formal terms: VERIFIED, VERIFIED WITH COMMENT, or NOT VERIFIED. Materials reviews are dispositioned "
        "as ACCEPTED or REJECTED. Thelbridge acts as the Owner's Representative and does not use the word 'approved' (which is reserved "
        "for the EOR). Under the Owner Directive (07/06/2026), no permanent work proceeds without written verification, and unverified items "
        "must be resolved prior to hold-point release.",
        "Thelbridge Verification Governance: "
    )

    # ----------------- 4. FINDINGS -----------------
    add_sec_heading("4.  FINDINGS")
    add_p(
        "Based on an independent engineering analysis of the calculation package, geotechnical laboratory records, boring logs, and field "
        "monitoring survey reductions, the Geotechnical Reviewer presents six detailed findings set out below with full supporting calculations, "
        "mathematical working, and document citations:"
    )

    # Finding 1
    add_subsec_heading("Finding 1: Fatal Omission of Consolidation Settlement Analysis in EOR Calculation CB-GEO-007 Rev.0")
    add_p(
        "Citation: Calculation CB-GEO-007 Rev.0, Cover Sheet (Page 1), Sheet 3 (Rows 64–70), Sheet 4 (Rows 1–15), and Sheet 5 (Rows 1–23); "
        "Kelbrook Geotechnical Investigation Report KGI-2024-0417 Rev.2, Section 9.1 (Page 17)."
    )
    add_p(
        "Calculation CB-GEO-007 Rev.0 ('Block C Spread Footing Settlement'), prepared and sealed by Gregory Nash, PE (Ohio PE #E-63421) "
        "on September 30, 2025, purports to verify the serviceability settlement of the twelve Block C spread footings against the project "
        "tolerances of 1.0 inch total settlement and 0.5 inch differential settlement. On Sheet 5 ('Input Parameters — Stratum 2 Clay'), "
        "the EOR correctly transcribed the laboratory consolidation parameters from Vantree Report VMT-2025-0109-CON (Cc = 0.28, Cr = 0.045, "
        "e0 = 0.92, σ'0 = 1,850 psf, σ'p = 1,900 psf, H = 18 ft, cv = 4.5×10⁻⁴ cm²/s). However, on Sheet 4 ('Consolidation'), where the "
        "long-term consolidation settlement of Stratum 2 was to be computed, every single parameter field and result cell was left blank ('—'), "
        "and Row 15 of Sheet 4 explicitly records: 'Not computed. Serviceability taken from the immediate settlement result on Sheet 3.' "
        "On Sheet 5, Row 21, the EOR appended the qualifying statement: '(Parameters listed here for the record and to close out the transmittal "
        "from the Vantree laboratory report. Governing serviceability check is presented on Sheet 3.)'"
    )
    add_p(
        "On Sheet 3 ('ELASTIC / IMMEDIATE SETTLEMENT — Schmertmann Method'), the EOR evaluated immediate elastic settlement in the granular "
        "and cohesive sublayers beneath footing base (El. 740.5 ft) to depth 2B, obtaining computed immediate elastic settlements ranging "
        "from Si = 0.71 in (F-C4) to Si = 0.90 in (interior footing F-C6), with an adjacent differential immediate settlement of 0.08 in and a "
        "diagonal differential of 0.20 in. On Rows 64–70 of Sheet 3, the EOR compared these immediate elastic values directly against the project "
        "tolerances (0.90 in ≤ 1.0 in, utilization 90%; 0.20 in ≤ 0.5 in, utilization 40%) and concluded: 'Block C spread footing serviceability — "
        "SATISFACTORY.' This conclusion is fundamentally flawed and represents a fatal omission: the EOR evaluated only the short-term elastic "
        "distortion occurring during initial load application and completely omitted the primary consolidation settlement of the underlying "
        "normally consolidated 18-ft clay stratum. This directly violates the mandatory directive of Kelbrook Geotechnical Report Rev.2 §9.1, "
        "which instructed the EOR to 'explicitly compute consolidation settlement of the clay under the stress increase q at mid-depth of the clay.'"
    )

    # Finding 2
    add_subsec_heading("Finding 2: Independent Geotechnical Working — Magnitude of Primary Consolidation and Total Settlement Exceedance")
    add_p(
        "Citation: Vantree Report VMT-2025-0109-CON, Summary Sheet; Kelbrook GIR Rev.2, Section 8.1 and Table 8-1; Calculation CB-GEO-007 Rev.0, "
        "Sheet 2 (Rows 11–12, 19–31, 39–41); Specification Section 31 20 00 Article 3.6.A."
    )
    add_p(
        "To establish the true magnitude of settlement demand on Block C, an independent one-dimensional consolidation analysis was performed "
        "using classical Terzaghi consolidation theory and the validated laboratory parameters from Vantree Report VMT-2025-0109-CON. "
        "The governing geotechnical parameters across the Stratum 2 clay stratum beneath Block C are:"
    )
    add_bullet("H = 18.0 ft = 216 inches (extending from top of clay at El. 738.0 ft to top of confined aquifer at El. 720.0 ft).", "Clay Stratum Thickness: ")
    add_bullet("e0 = 0.92 (measured identically on undisturbed Shelby tubes B-06 U3 and B-08 U2).", "Initial In-Situ Void Ratio: ")
    add_bullet("Cc = 0.28 (virgin compression index on log10 base, Casagrande construction).", "Virgin Compression Index: ")
    add_bullet("Cr = 0.045 (recompression / swelling index on log10 base, laboratory rebound branch).", "Recompression Index: ")
    add_bullet("σ'0 = 1,850 psf (computed at mid-clay elevation El. 729.0 ft under long-term water table El. 742.0 ft).", "Effective Overburden Pressure at Mid-Depth: ")
    add_bullet("σ'p = 1,900 psf (Casagrande preconsolidation pressure; OCR = σ'p / σ'0 = 1,900 / 1,850 = 1.027 ≈ 1.03, essentially normally consolidated).", "Preconsolidation Pressure: ")
    add_bullet("Δσ = 900 psf at mid-layer depth El. 729.0 ft (established on CB-GEO-007 Sheet 2 Row 12 and Row 40 via Boussinesq superposition of overlapping stress bulbs from adjacent footings at interior mid-block; 2:1 stress dissipation check).", "Net Vertical Service Stress Increase: ")
    add_bullet("σ'final = σ'0 + Δσ = 1,850 psf + 900 psf = 2,750 psf.", "Final Effective Vertical Stress at Mid-Depth: ")

    add_p(
        "Because the initial effective overburden pressure σ'0 (1,850 psf) is slightly less than the preconsolidation pressure σ'p (1,900 psf), "
        "the vertical stress increment Δσ spans two distinct compression regimes: (i) a minor recompression increment of Δσ1 = σ'p − σ'0 = 50 psf "
        "governed by Cr = 0.045, and (ii) a major virgin compression increment of Δσ2 = σ'final − σ'p = 850 psf governed by Cc = 0.28. "
        "The primary one-dimensional consolidation settlement Sc is rigorously formulated as:"
    )
    add_p(
        "Sc = [ H / (1 + e0) ] · [ Cr · log₁₀(σ'p / σ'0)  +  Cc · log₁₀((σ'0 + Δσ) / σ'p) ]",
        size=10, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER
    )
    add_p(
        "Substituting the laboratory parameters into the recompression and virgin compression components yields:"
    )
    add_bullet(
        "Sc,recomp = [ 216 in / (1 + 0.92) ] · 0.045 · log₁₀(1,900 psf / 1,850 psf)\n"
        "Sc,recomp = 112.50 in · 0.045 · log₁₀(1.027027)\n"
        "Sc,recomp = 5.0625 in · 0.011584 = 0.0586 inches (1.49 mm).",
        "Recompression Component (1,850 to 1,900 psf): "
    )
    add_bullet(
        "Sc,virgin = [ 216 in / (1 + 0.92) ] · 0.28 · log₁₀(2,750 psf / 1,900 psf)\n"
        "Sc,virgin = 112.50 in · 0.28 · log₁₀(1.447368)\n"
        "Sc,virgin = 31.50 in · 0.160578 = 5.0582 inches (128.48 mm).",
        "Virgin Compression Component (1,900 to 2,750 psf): "
    )
    add_bullet(
        "Sc = Sc,recomp + Sc,virgin = 0.0586 in + 5.0582 in = 5.1168 inches ≈ 5.12 inches (130.0 mm).",
        "Total Primary Consolidation Settlement (Governing Method): "
    )
    add_bullet(
        "If the clay is modeled as purely normally consolidated from the initial overburden pressure σ'0 = 1,850 psf (consistent with the "
        "statement of applicability on Row 38 of VMT-2025-0109-CON and Table 8-1 of GIR Rev.2):\n"
        "Sc,NC = [ 216 in / (1 + 0.92) ] · 0.28 · log₁₀(2,750 psf / 1,850 psf)\n"
        "Sc,NC = 31.50 in · log₁₀(1.486486) = 31.50 in · 0.172163 = 5.4231 inches ≈ 5.42 inches (137.7 mm).\n"
        "(Note: Kelbrook GIR Rev.2 Table 8-1 tabulates Sc = 3.8 in at Δσ = 600 psf and Sc = 5.9 in at Δσ = 1,000 psf; logarithmic "
        "interpolation at Δσ = 900 psf yields exactly 5.42 inches).",
        "Alternative Pure Normally Consolidated Formulation: "
    )
    add_p(
        "Total Settlement Demand: Coupling the immediate elastic settlement computed by the Schmertmann method on Sheet 3 of CB-GEO-007 "
        "(Si = 0.90 in for governing interior footing F-C6, and Si = 0.82 in for F-C7) with the primary consolidation settlement yields:"
    )
    add_bullet(
        "S_total = Si + Sc = 0.90 in (elastic) + 5.12 in (consolidation) = 6.02 inches (152.9 mm).\n"
        "(Under the pure normally-consolidated model: S_total = 0.90 in + 5.42 in = 6.32 inches / 160.5 mm).",
        "Total Long-Term Settlement (F-C6): "
    )
    add_p(
        "Reconciliation Against Specification 31 20 00 Article 3.6.A: The specified maximum allowable total settlement is 1.0 inch. "
        "The calculated total settlement of 6.02 inches represents a capacity utilization of 602% (an exceedance of 502%, or over six times "
        "the allowable limit). Even if immediate elastic settlement were entirely neglected, primary consolidation settlement alone (5.12 in) "
        "exceeds the contract tolerance by 412%. The Block C spread-footing foundation design is fundamentally non-conforming to the contract "
        "serviceability criteria."
    )

    # Finding 3
    add_subsec_heading("Finding 3: Severe Exceedance of Differential Settlement and Angular Distortion Limits")
    add_p(
        "Citation: Calculation CB-GEO-007 Rev.0, Sheet 2 and Sheet 3; Specification Section 31 20 00 Article 3.6.A; Specification "
        "Section 09 21 16 Articles 2.2.B and 3.3.C; Design Basis Memorandum CB-DBM-001 Rev.2 Section 4.1; AISC Design Guide 3."
    )
    add_p(
        "In addition to gross total settlement, differential settlement between adjacent footings across the Block C structural grid will vastly "
        "exceed the contract tolerance (0.5 inch maximum over 30 ft per Spec 31 20 00 §3.6.A) and the structural angular distortion limit "
        "(1/500 per AISC Design Guide 3 and Bjerrum limits cited on CB-GEO-007 Cover Sheet):"
    )
    add_bullet(
        "Interior footings F-C6 and F-C7 support heavily loaded interior columns (service D+L = 432 kips and 412 kips, respectively; footing size "
        "10.5 ft × 10.5 ft). Due to four-way stress superposition from surrounding bays, the net stress increase at mid-clay reaches Δσ ≈ 900 psf, "
        "generating Sc ≈ 5.12 in and S_total ≈ 6.02 in. In contrast, corner footings F-C1, F-C4, F-C9, and F-C12 support substantially smaller "
        "tributary areas (service D+L = 264 to 346 kips; footing size 8.5 ft × 8.5 ft). Because corner footings have adjacent framing in only two "
        "orthogonal directions, 3D Boussinesq stress dissipation is rapid; the net stress increase at mid-clay beneath corner footings is on the "
        "order of Δσ ≈ 350 to 450 psf, yielding Sc ≈ 2.1 to 2.7 in and S_total ≈ 2.8 to 3.4 in.",
        "Spatial Variation of Stress Increase (Interior vs. Corner): "
    )
    add_bullet(
        "The predicted total differential settlement across the Block C footprint (interior column C-7 versus southeast corner column C-12) is:\n"
        "ΔS_block = S_total(C-7) − S_total(C-12) ≈ 6.02 in − 3.20 in ≈ 2.82 inches (71.6 mm).\n"
        "This exceeds the 0.5-inch contract differential tolerance by 464% (utilization 564%).",
        "Overall Footprint Differential Settlement: "
    )
    add_bullet(
        "Between adjacent column lines along the 24.0-ft north-south bays (e.g., from interior column C-6 to edge column C-10, or interior "
        "column C-7 to north edge column C-3), the predicted differential settlement is on the order of ΔS_adj ≈ 1.0 to 1.5 inches.\n"
        "The resulting angular distortion between adjacent columns is evaluated as:\n"
        "δ / L ≈ 1.20 in / (24 ft · 12 in/ft) = 1.20 in / 288 in = 1 / 240 = 0.00417 rad.\n"
        "This angular distortion of 1/240 is more than double the permissible threshold of 1/500 (0.00200 rad), representing an exceedance of 108%.",
        "Adjacent Column Differential Settlement and Angular Distortion: "
    )
    add_bullet(
        "The structural framing of Block C supports brittle interior finishes and exterior cladding that cannot accommodate an angular distortion "
        "of 1/240. Specification Section 09 21 16 Article 2.2.B and Article 3.3.C mandate head-of-wall deflection slip tracks engineered for a "
        "maximum vertical movement allowance of 3/4 inch (0.75 in). An adjacent differential settlement of 1.0 to 1.5 in exceeds this slip "
        "allowance by 33% to 100%, causing the tracks to bottom out or pull free, which will induce stud buckling, severe diagonal shear cracking "
        "in gypsum board partitions, and cracking/debonding of ceramic wall tile. Furthermore, this distortion will cause structural cracking "
        "in full-height interior CMU masonry partitions, racking and binding of architectural door frames, extensive cracking of the exterior "
        "masonry veneer (specified at 55 psf of wall area per DBM Section 4.1), and shearing or reverse-sloping of rigid sanitary and storm drainage piping.",
        "Severe Architectural and Serviceability Damage: "
    )

    # Finding 4
    add_subsec_heading("Finding 4: Multi-Year Consolidation Time-Rate and Post-Construction Residual Movement")
    add_p(
        "Citation: Vantree Report VMT-2025-0109-CON, Summary Sheet (Rows 17–19); Kelbrook Geotechnical Investigation Report KGI-2024-0417 Rev.2, "
        "Section 8.1 (Page 15)."
    )
    add_p(
        "To evaluate whether consolidation will occur during construction or persist into building occupancy, a Terzaghi one-dimensional "
        "time-rate analysis was performed. Laboratory incremental loading consolidation testing on undisturbed specimens B-06 U3 and B-08 U2 "
        "established the coefficient of consolidation in the virgin compression range as cv = 4.4×10⁻⁴ cm²/s (using the Taylor square-root-of-time "
        "construction), which converts to cv = 0.04088 ft²/day = 14.93 ft²/year. The 18-ft clay stratum is bounded above by Stratum 1 SP-SM "
        "sand (free-draining) and below by Stratum 3 SW-GW dense sand and gravel (confined aquifer), establishing an ideal double-drainage "
        "boundary condition with a maximum drainage path of Hdr = H / 2 = 18.0 ft / 2 = 9.0 ft (108 in). The dimensionless time factor is "
        "Tv = cv·t / Hdr², yielding the characteristic drainage time parameter Hdr² / cv = (9.0 ft)² / (0.04088 ft²/day) = 1,981.4 days."
    )
    add_p(
        "The theoretical progress of primary consolidation settlement at interior footing F-C6 (governing Sc = 5.12 in) is compiled below:"
    )

    # Time-rate Table (Total width 6.75 in)
    time_data = [
        ("10%", "0.0079", "15.6 d", "0.5 mo", "0.04 yr", "0.51 in", "Initial consolidation during subgrade backfill and Level-1/2 framing."),
        ("20%", "0.0314", "62.2 d", "2.0 mo", "0.17 yr", "1.02 in", "Exceeds 1.0 in contract tolerance on consolidation alone at ~2.0 months."),
        ("30%", "0.0707", "140.1 d", "4.6 mo", "0.38 yr", "1.54 in", "Consolidation accrued during superstructure framing erection."),
        ("40%", "0.1257", "249.0 d", "8.2 mo", "0.68 yr", "2.05 in", "Mid-construction stage; finishes and cladding commencing."),
        ("50%", "0.1963", "389.0 d", "12.8 mo", "1.06 yr", "2.56 in", "Substantial completion / scheduled occupancy milestone (~1.06 years)."),
        ("60%", "0.2827", "560.2 d", "18.4 mo", "1.53 yr", "3.07 in", "Post-occupancy consolidation; partition cracking intensifying."),
        ("70%", "0.4028", "798.1 d", "26.2 mo", "2.18 yr", "3.58 in", "Active post-occupancy settlement; exterior veneer distress."),
        ("80%", "0.5671", "1,123.6 d", "36.9 mo", "3.08 yr", "4.09 in", "Long-term settlement continuing past 3 years of student occupancy."),
        ("90%", "0.8480", "1,680.2 d", "55.2 mo", "4.60 yr", "4.61 in", "Substantial completion of primary consolidation requires 4.60 years."),
        ("95%", "1.1289", "2,236.8 d", "73.5 mo", "6.12 yr", "4.86 in", "Ultimate primary consolidation approaches asymptote at ~6.1 years.")
    ]

    t_time = doc.add_table(rows=len(time_data) + 1, cols=7)
    col_w_time = [Inches(0.55), Inches(0.55), Inches(0.65), Inches(0.60), Inches(0.55), Inches(0.65), Inches(3.20)]
    format_table(t_time, col_w_time)
    
    headers_time = ["Degree U", "Time Tv", "t (days)", "t (months)", "t (years)", "Sc,U (in)", "Project Milestone & Serviceability Impact"]
    for c_idx, h_text in enumerate(headers_time):
        cell = t_time.cell(0, c_idx)
        set_cell_props(cell, fill="EAECEE", top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.name = 'Calibri'
        r.font.size = Pt(8.5)
        r.bold = True

    for r_idx, row_data in enumerate(time_data):
        row = t_time.rows[r_idx + 1]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            fill_color = "F9FAFB" if r_idx % 2 == 1 else "FFFFFF"
            set_cell_props(cell, fill=fill_color, top=50, bottom=50, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx < 6 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = 'Calibri'
            r.font.size = Pt(8.5)

    add_p(
        "Engineering Significance: The time-rate analysis demonstrates that primary consolidation requires 389 days (~1.06 years) to reach "
        "50% completion and 1,680 days (~4.60 years) to reach 90% completion. Because the construction duration of Block C is nominally "
        "12 to 14 months, more than 70% of the consolidation settlement (over 3.6 inches of downward movement) will occur AFTER the building "
        "is fully enclosed, partitions and finishes are installed, and student occupancy has commenced. This completely refutes any notion "
        "that settlement will stabilize prior to substantial completion."
    )

    # Finding 5
    add_subsec_heading("Finding 5: Comprehensive Correlation with Field Settlement Monitoring Records (SM-BLKC-2026-Rev14)")
    add_p(
        "Citation: Settlement Monitoring Records — Block C Spread Footings, Workbook SM-BLKC-2026-Rev14 (Rounds 1–15, 12/12/2025 to 06/26/2026); "
        "Thelbridge Progress Meeting Minutes No. 26, Item 26.7.1; Monthly Progress Report No. 14, Section 5.5."
    )
    add_p(
        "Field monitoring of Block C spread footings has been conducted by Rowan Bay Constructors Survey Crew 3 under the supervision of "
        "Dennis Halloran, PLS (Ohio LS #S-8642). Twelve brass monitoring pins (MP-1 through MP-12) were epoxy-set into finished column "
        "pedestals on December 12, 2025 (Round 1 baseline) following spread footing completion and backfill. Leveling is executed using a "
        "Leica LS15 digital level and 2 m Invar bar-coded staff following precise closed-loop differential leveling from primary control "
        "benchmark BM-SITE-A1 (reinforced concrete monument with brass disc, NAVD88 El. 752.483 ft), carrying BM-SITE-A2 (granite wall cap, "
        "El. 751.926 ft) as an independent check. All 15 rounds closed well within the primary loop tolerance of 0.004 ft √K, and benchmark "
        "stability has been verified within ±0.003 ft across the entire monitoring window."
    )
    add_p(
        "The cumulative settlements recorded across all twelve monitoring points at Round 15 (June 26, 2026; 196 elapsed days after baseline) "
        "are tabulated below, together with column locations, footing marks, and design service loads:"
    )

    # Monitoring Data Table (Total width 6.75 in)
    mon_data = [
        ("MP-1", "Column C-1 (grid A/1)", "NW corner footing FTG-C1 (8.5×8.5 ft)", "272 kips", "-0.42 in", "42.0%"),
        ("MP-2", "Column C-2 (grid B/1)", "North edge footing FTG-C2 (9.5×9.5 ft)", "352 kips", "-0.51 in", "51.0%"),
        ("MP-3", "Column C-3 (grid C/1)", "North edge footing FTG-C3 (9.5×9.5 ft)", "344 kips", "-0.38 in", "38.0%"),
        ("MP-4", "Column C-4 (grid D/1)", "NE corner footing FTG-C4 (8.5×8.5 ft)", "265 kips", "-0.55 in", "55.0%"),
        ("MP-5", "Column C-5 (grid A/2)", "West edge footing FTG-C5 (10.5×10.5 ft)", "423 kips", "-0.47 in", "47.0%"),
        ("MP-6", "Column C-6 (grid B/2)", "Interior footing FTG-C6 (10.5×10.5 ft)", "432 kips", "-0.58 in", "58.0%"),
        ("MP-7", "Column C-7 (grid C/2)", "Interior footing FTG-C7 (10.5×10.5 ft)", "412 kips", "-0.61 in", "61.0%"),
        ("MP-8", "Column C-8 (grid D/2)", "East edge footing FTG-C8 (10.5×10.5 ft)", "400 kips", "-0.54 in", "54.0%"),
        ("MP-9", "Column C-9 (grid A/3)", "SW corner footing FTG-C9 (9.5×9.5 ft)", "346 kips", "-0.44 in", "44.0%"),
        ("MP-10", "Column C-10 (grid B/3)", "South edge footing FTG-C10 (9.5×9.5 ft)", "338 kips", "-0.36 in", "36.0%"),
        ("MP-11", "Column C-11 (grid C/3)", "South edge footing FTG-C11 (8.5×8.5 ft)", "268 kips", "-0.49 in", "49.0%"),
        ("MP-12", "Column C-12 (grid D/3)", "SE corner footing FTG-C12 (8.5×8.5 ft)", "264 kips", "-0.31 in", "31.0%")
    ]

    t_mon = doc.add_table(rows=len(mon_data) + 1, cols=6)
    col_w_mon = [Inches(0.65), Inches(1.20), Inches(1.90), Inches(0.85), Inches(1.10), Inches(1.05)]
    format_table(t_mon, col_w_mon)
    
    headers_mon = ["Point ID", "Column / Grid", "Footing Mark & Plan Size", "Service D+L", "Round 15 (06/26/2026)", "Tolerance Util."]
    for c_idx, h_text in enumerate(headers_mon):
        cell = t_mon.cell(0, c_idx)
        set_cell_props(cell, fill="EAECEE", top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.name = 'Calibri'
        r.font.size = Pt(8.5)
        r.bold = True

    for r_idx, row_data in enumerate(mon_data):
        row = t_mon.rows[r_idx + 1]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            fill_color = "FDEBD0" if val in ["-0.61 in", "61.0%"] else ("F9FAFB" if r_idx % 2 == 1 else "FFFFFF")
            set_cell_props(cell, fill=fill_color, top=50, bottom=50, left=80, right=80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 or c_idx >= 3 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = 'Calibri'
            r.font.size = Pt(8.5)
            if val in ["-0.61 in", "61.0%"]:
                r.bold = True

    add_p(
        "Empirical Settlement Trends and Critical Analysis:"
    )
    add_bullet(
        "As of June 26, 2026 (Round 15), the maximum recorded cumulative settlement is -0.61 inches at interior monitoring point MP-7 "
        "(column C-7, footing FTG-C7), followed closely by -0.58 inches at interior point MP-6 (column C-6). Cumulative settlement has already "
        "consumed 61% of the contract total settlement tolerance of 1.0 inch.",
        "Maximum Cumulative Settlement: "
    )
    add_bullet(
        "Across the entire block footprint, differential settlement between interior point MP-7 (-0.61 in) and southeast corner point MP-12 "
        "(-0.31 in) has reached 0.30 inches. Between adjacent columns along the 24-ft grid, differential settlement has reached 0.23 inches "
        "between MP-3 (-0.38 in) and MP-7 (-0.61 in), giving an angular distortion of δ/L = 0.23 in / 288 in = 1/1,252. Between MP-8 (-0.54 in) "
        "and MP-12 (-0.31 in), differential settlement is also 0.23 inches (1/1,252), and between MP-6 (-0.58 in) and MP-10 (-0.36 in), "
        "it is 0.22 inches (1/1,309). Scaled to the contract baseline span of 30 ft (Spec 31 20 00 §3.6.A), the measured adjacent differential "
        "settlement corresponds to 0.23 in · (30 ft / 24 ft) = 0.288 inches, which has already consumed 57.5% of the 0.5-inch differential tolerance.",
        "Monitored Differential Settlement and Angular Distortion: "
    )
    add_bullet(
        "An analysis of round-to-round incremental settlements at governing point MP-7 demonstrates that the settlement rate is NOT stabilizing. "
        "In Rounds 2 through 4 (December 2025 to January 2026), the incremental settlement was -0.03 in per 14-day round (-0.0021 in/day). "
        "In Rounds 5 through 10 (February to April 2026), the rate held at -0.04 in/round (-0.0029 in/day). In Rounds 11 and 12 (May 2026), "
        "it increased to -0.05 in/round (-0.0036 in/day). In Rounds 13 and 14 (May to June 2026), it reached -0.06 in/round (-0.0043 in/day), "
        "and in Round 15 (June 12–26, 2026), it peaked at -0.07 in/round (-0.0050 in/day). The settlement rate has increased by 133% over the "
        "observation period. The field trend curve exhibits downward (concave-down) curvature and has not entered a decelerating phase.",
        "Non-Stabilizing Settlement Rate: "
    )
    add_bullet(
        "The construction sequence recorded in field books FB-C-01 to 04 confirms that the load applied to date represents only a fraction "
        "of the total permanent dead load and zero live load. Construction completed during the monitoring period comprises: spread footings "
        "and pedestals backfilled (12/2025); Level-1 columns and Level-2 framing (01–02/2026); Level-2 CMU partitions, Level-3 framing, and "
        "roof steel (03–05/2026); and podium slab-on-grade (06/2026). Unapplied permanent dead loads include interior gypsum board partitions "
        "and ceilings (Spec 09 21 16), MEP fittings, floor finishes, and the heavy exterior unit masonry veneer (55 psf of wall area per DBM §4.1). "
        "Unapplied live loads comprise 100% of residential dormitory live load (40 psf) and corridor/lobby live load (80–100 psf). "
        "That cumulative settlement has reached 0.61 in under partial dead load alone confirms that active consolidation is underway and validates "
        "the reviewer's theoretical prediction that total settlement will severely exceed project tolerances.",
        "Partial Construction Loading State: "
    )

    # Finding 6
    add_subsec_heading("Finding 6: Contractual and Procedural Non-Conformance with Specification 31 20 00 Article 3.6")
    add_p(
        "Citation: Project Specification Section 31 20 00 Article 3.6, Paragraphs B and C; Package A Submittal Register and RFI Log; "
        "Thelbridge Review Comment and Verification Register Item 051."
    )
    add_p(
        "Specification Section 31 20 00 Article 3.6.B explicitly governs non-conforming settlement conditions: 'Where predicted or monitored "
        "settlements exceed the tolerances of Paragraph A, the Structural Engineer of Record shall be notified in writing and no additional "
        "load shall be applied until a written disposition is issued.' Paragraph C further stipulates that cumulative settlement approaching "
        "either tolerance limit shall be reported immediately."
    )
    add_p(
        "A review of the project record confirms that as of July 20, 2026: (a) neither Rowan Bay Constructors nor Calloway Braddock Structural "
        "Engineers has issued the formal written notification required under Article 3.6.B, despite monitored settlement reaching 0.61 inches "
        "(61% of total tolerance) and 0.288 in / 30 ft differential (58% of differential tolerance); (b) the EOR has not issued an engineering "
        "disposition addressing the settlement exceedance; (c) calculation CB-GEO-007 has remained unrevised at Rev.0; and (d) superstructure "
        "framing and slab concrete placement over Block C have proceeded without contractual authorization. This represents an active, material "
        "contractual non-conformance under Specification Section 31 20 00."
    )

    # ----------------- 5. CONCLUSION AND RECOMMENDATION -----------------
    add_sec_heading("5.  CONCLUSION AND RECOMMENDATION")
    
    # Disposition Callout Box
    t_disp = doc.add_table(rows=1, cols=1)
    format_table(t_disp, [Inches(6.75)], border_color="003366")
    set_callout_borders(t_disp, border_color="003366", bg_color="F4F7FA")
    p_disp = t_disp.cell(0, 0).paragraphs[0]
    p_disp.paragraph_format.space_before = Pt(4)
    p_disp.paragraph_format.space_after = Pt(4)
    r_disp_lbl = p_disp.add_run("FORMAL VERIFICATION DETERMINATION — ITEM 051:\n")
    r_disp_lbl.font.name = 'Calibri'
    r_disp_lbl.font.size = Pt(10.5)
    r_disp_lbl.bold = True
    r_disp_lbl.font.color.rgb = RGBColor(0, 51, 102)
    
    r_disp_val = p_disp.add_run("DISPOSITION: NOT VERIFIED\n")
    r_disp_val.font.name = 'Calibri'
    r_disp_val.font.size = Pt(12)
    r_disp_val.bold = True
    r_disp_val.font.color.rgb = RGBColor(180, 0, 0)
    
    r_disp_desc = p_disp.add_run(
        "Register Item 051 (Block C spread-footing foundations and long-term settlement of clay beneath them) CANNOT BE VERIFIED. "
        "Calculation CB-GEO-007 Rev.0 fatally omits consolidation analysis of the underlying 18-ft normally consolidated CL clay stratum. "
        "Independent geotechnical calculations demonstrate that total serviceability settlement will reach 6.02 to 6.32 inches (exceeding the "
        "1.0-inch contract tolerance by 502%), with adjacent differential settlement reaching 1.0 to 1.5 inches (angular distortion 1/240, "
        "exceeding the 1/500 limit by 108% and exceeding the 3/4-inch partition head-of-wall slip allowance per Spec 09 21 16). Field monitoring "
        "records (SM-BLKC-2026-Rev14) confirm that cumulative settlement has already reached 0.61 inches under partial dead load alone, with an "
        "accelerating rate, directly corroborating the theoretical consolidation model."
    )
    r_disp_desc.font.name = 'Calibri'
    r_disp_desc.font.size = Pt(9.5)

    add_p(
        "Mandatory Action Plan — Deliverables Required Prior to Closure of Item 051:",
        space_before=10, bold=True
    )
    add_p(
        "In accordance with Specification Section 31 20 00 Article 3.6.B and Thelbridge project oversight protocols, Item 051 cannot be closed "
        "and no additional load may be applied to Block C until the following specific deliverables are produced, submitted, and verified by "
        "Thelbridge Project Management Services:"
    )

    # Subsections by entity
    add_subsec_heading("A.  Action Required from Structural Engineer of Record (Gregory Nash, PE / Calloway Braddock Structural Engineers, LLC):")
    add_bullet(
        "In strict accordance with Specification Section 31 20 00 Article 3.6.B, issue an immediate written notice to Thornbury State University "
        "(Owner), Thelbridge Project Management Services, and Rowan Bay Constructors acknowledging that predicted and monitored settlements "
        "at Block C exceed the tolerances of Article 3.6.A.",
        "1. Formal Written Notice of Settlement Exceedance: "
    )
    add_bullet(
        "Prepare, sign, and seal a comprehensive revision to Calculation CB-GEO-007 (to be issued as Rev.1) that: (i) explicitly populates "
        "Sheet 4 with rigorous one-dimensional primary consolidation calculations across the full 18-ft thickness of Stratum 2 CL clay, "
        "sublayered into increments of not more than 3.0 ft to account for depth-dependent Boussinesq stress attenuation Δσ(z); (ii) models "
        "consolidation settlement for all twelve footing marks (F-C1 through F-C12); (iii) couples Schmertmann elastic settlement and Terzaghi "
        "consolidation settlement to establish governing total settlement; (iv) evaluates differential settlement and angular distortion across "
        "all adjacent column pairs; and (v) models time-rate consolidation progress using cv = 4.4×10⁻⁴ cm²/s and double drainage.",
        "2. Comprehensive Resubmission of Calculation CB-GEO-007 (Rev.1): "
    )
    add_bullet(
        "Prepare and issue a formal engineering evaluation report, signed and sealed by Ohio PE, evaluating foundation remediation and superstructure "
        "serviceability. The report must address: (i) structural feasibility of foundation underpinning (e.g., retrofitting spread footings with "
        "micropiles or driven closed-end steel pipe piles penetrating through the clay to bear in the dense SW-GW sand and gravel aquifer below "
        "El. 720.0 ft, consistent with Block B design CB-GEO-004); (ii) alternative ground-improvement or tieback/strap grade-beam systems; "
        "(iii) finite-element superstructure stress analysis evaluating frame integrity under differential settlements; (iv) architectural damage "
        "mitigation for interior partitions (Spec 09 21 16), CMU walls, and exterior brick veneer (55 psf); and (v) provisions for structural "
        "jacking or re-leveling prior to building enclosure.",
        "3. Block C Foundation Remediation & Superstructure Serviceability Disposition Report: "
    )

    add_subsec_heading("B.  Action Required from General Contractor (Steven Kendrow / Marcus Whitfield / Rowan Bay Constructors, Inc.):")
    add_bullet(
        "In strict accordance with Specification Section 31 20 00 Article 3.6.B, immediately suspend the application of any additional permanent "
        "dead loads, interior drywall partitions, CMU masonry, floor toppings, MEP equipment, and exterior unit masonry veneer on Block C. "
        "No additional structural concrete placement or load transfer over Block C shall occur until the EOR's disposition is reviewed and "
        "verified in writing by Thelbridge.",
        "1. Immediate Stop-Work / Load-Hold on Block C Superstructure: "
    )
    add_bullet(
        "Increase the settlement monitoring frequency on Block C monitoring pins MP-1 through MP-12 from bi-weekly (14 days) to weekly (7 days). "
        "Monitoring shall continue utilizing precise closed-loop digital leveling referenced to BM-SITE-A1 per SM-BLKC-2026-Rev14 procedures. "
        "Weekly survey reduction sheets shall be transmitted directly to Thelbridge and the EOR within 24 hours of each reading round.",
        "2. Accelerated Weekly Settlement Monitoring Protocol: "
    )
    add_bullet(
        "Install optical crack tell-tales / witness marks across beam-column connections, slab joints, and CMU partition interfaces at Level 2 "
        "and Level 3 in bays adjacent to interior columns C-6 and C-7. Monitored movements shall be logged weekly concurrently with leveling.",
        "3. Installation of Superstructure Crack Tell-Tales: "
    )

    add_subsec_heading("C.  Action Required from Geotechnical Consultant of Record (Kelbrook Geotechnical, Inc.):")
    add_bullet(
        "Perform a peer review of Calloway Braddock's revised calculation CB-GEO-007 Rev.1 and proposed foundation remediation concepts. "
        "Kelbrook shall confirm that proposed remedial works (e.g., pile underpinning) maintain stability against confined aquifer artesian head "
        "(piezometric head El. 738.0 ft acting at aquifer top El. 720.0 ft) and issue a formal concurrence memorandum.",
        "1. Geotechnical Concurrence Review: "
    )

    add_subsec_heading("D.  Action Required from Project Engineer / Owner's Representative (Adrian Vance / Thelbridge):")
    add_bullet(
        "Record the formal disposition of Item 051 as NOT VERIFIED on the Package A Verification Register. Transmit this memorandum to "
        "Rachel Marlbeck (Thornbury State University) and Gregory Nash, PE (EOR).",
        "1. Verification Register Update and Notification to Owner: "
    )
    add_bullet(
        "Interface with July 22, 2026 Level-3 Concrete Placement Hold-Point: As documented in Schedule Row 5 of the Verification Register, "
        "the Level-3 placement scheduled for 0530 on July 22, 2026, is physically located on the Block A/B podium slab. Block C is structurally "
        "segregated from the Block A/B basement mat and podium framing. While the Block A/B Level-3 placement may proceed provided that hold-point "
        "critical materials acceptance items (Items 052, 053, and 057) are closed, Adrian Vance shall issue an explicit pre-pour directive "
        "to Rowan Bay Constructors confirming that Block C is under an absolute contractual STOP-WORK HOLD regarding any further structural "
        "loading, finish installation, or cladding placement pursuant to Specification Section 31 20 00 Article 3.6.B.",
        "2. Enforcement of Block C Load-Hold and Segregation from Level-3 Placement: "
    )

    # ----------------- SIGN-OFF BLOCK -----------------
    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.space_before = Pt(20)
    p_sig.paragraph_format.space_after = Pt(2)
    p_sig.paragraph_format.line_spacing = 1.15
    p_sig.paragraph_format.keep_with_next = True
    
    r_name = p_sig.add_run("Rahul Nimkar\n")
    r_name.font.name = 'Calibri'
    r_name.font.size = Pt(10)
    r_name.bold = True
    
    r_title = p_sig.add_run("Geotechnical Reviewer\n")
    r_title.font.name = 'Calibri'
    r_title.font.size = Pt(10)
    
    r_org = p_sig.add_run("Thelbridge Project Management Services — Owner's Representative\n")
    r_org.font.name = 'Calibri'
    r_org.font.size = Pt(10)
    
    r_date = p_sig.add_run("Date: 07/20/2026")
    r_date.font.name = 'Calibri'
    r_date.font.size = Pt(10)

    # Save document
    out_path = "Thelbridge_Verification_Memo_Item051_BlockC.docx"
    doc.save(out_path)
    print(f"Successfully generated {out_path}!")

if __name__ == '__main__':
    create_memo()
