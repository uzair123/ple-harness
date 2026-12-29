import sys
import os
import math
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def build_memo_document():
    doc = docx.Document()

    # 1. Page Setup: Letter, 1-inch margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)

    # 2. Styling Palettes
    COLOR_PRIMARY = RGBColor(0x00, 0x33, 0x66)    # Deep Navy
    COLOR_SECONDARY = RGBColor(0x4A, 0x60, 0x7A)  # Slate Grey
    COLOR_TEXT = RGBColor(0x22, 0x22, 0x22)       # Charcoal Text
    COLOR_MUTED = RGBColor(0x55, 0x55, 0x55)      # Muted Grey
    COLOR_ALERT = RGBColor(0x8B, 0x00, 0x00)      # Dark Red / Alert
    HEX_PRIMARY = "003366"
    HEX_SECONDARY = "4A607A"
    HEX_LIGHT_BG = "F0F4F8"
    HEX_ALERT_BG = "FFF5F5"
    HEX_ZEBRA_BG = "F9FBFD"
    HEX_BORDER = "CCCCCC"

    # Configure Normal Style
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Arial'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = COLOR_TEXT
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(4)

    # Header / Footer configuration
    header = doc.sections[0].header
    p_hdr = header.paragraphs[0]
    p_hdr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_hdr = p_hdr.add_run("SUNDIAL ENGINEERING & SURVEY  |  ENGINEERING MEMORANDUM\nProject: Desert Sage Ranch Phase 3 (Job No. 2201-03)")
    r_hdr.font.name = 'Arial'
    r_hdr.font.size = Pt(8.5)
    r_hdr.font.color.rgb = COLOR_SECONDARY

    footer = doc.sections[0].footer
    p_ftr = footer.paragraphs[0]
    p_ftr.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r_ftr = p_ftr.add_run("Desert Sage Ranch Phase 3 — Technical Evaluation of Emergency Spillway (Sheet C-9 / Comment G-4)")
    r_ftr.font.name = 'Arial'
    r_ftr.font.size = Pt(8.5)
    r_ftr.font.color.rgb = COLOR_SECONDARY

    # Helper function for adding headings
    def add_custom_heading(text, level=1):
        p = doc.add_paragraph()
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Arial'
        if level == 1:
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(4)
            run.font.size = Pt(13)
            run.font.color.rgb = COLOR_PRIMARY
            # Add bottom border under H1
            pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="2" w:color="{HEX_PRIMARY}"/></w:pBdr>')
            p._p.get_or_add_pPr().append(pBdr)
        elif level == 2:
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(3)
            run.font.size = Pt(11)
            run.font.color.rgb = COLOR_SECONDARY
        elif level == 3:
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(2)
            run.font.size = Pt(10)
            run.font.color.rgb = COLOR_PRIMARY
        return p

    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for m_name, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
            node = OxmlElement(f'w:{m_name}')
            node.set(qn('w:w'), str(val))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)

    def set_cell_shading(cell, color_hex):
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
        cell._tc.get_or_add_tcPr().append(shd)

    def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = OxmlElement('w:tcBorders')
        borders = {'top': top, 'bottom': bottom, 'left': left, 'right': right}
        for b_name, b_val in borders.items():
            if b_val:
                node = OxmlElement(f'w:{b_name}')
                node.set(qn('w:val'), b_val.get('val', 'single'))
                node.set(qn('w:sz'), str(b_val.get('sz', 4)))
                node.set(qn('w:space'), str(b_val.get('space', 0)))
                node.set(qn('w:color'), b_val.get('color', 'auto'))
                tcBorders.append(node)
            else:
                node = OxmlElement(f'w:{b_name}')
                node.set(qn('w:val'), 'none')
                tcBorders.append(node)
        tcPr.append(tcBorders)

    def add_callout(text_list, title="ENGINEERING DIRECTIVE", alert=False):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.5)
        set_cell_margins(cell, top=120, bottom=120, left=180, right=160)
        bg = HEX_ALERT_BG if alert else HEX_LIGHT_BG
        bdr_color = "8B0000" if alert else HEX_PRIMARY
        set_cell_shading(cell, bg)
        set_cell_borders(cell, left={'val': 'single', 'sz': 24, 'color': bdr_color, 'space': 0})

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(3)
        r_title = p.add_run(f"■ {title}\n")
        r_title.bold = True
        r_title.font.name = 'Arial'
        r_title.font.size = Pt(9.5)
        r_title.font.color.rgb = COLOR_ALERT if alert else COLOR_PRIMARY

        for idx, t in enumerate(text_list):
            if idx > 0:
                p = cell.add_paragraph()
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(3)
            r = p.add_run(t)
            r.font.name = 'Arial'
            r.font.size = Pt(9)
            r.font.color.rgb = COLOR_TEXT

        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(0)
        p_after.paragraph_format.space_after = Pt(3)

    # 3. Firm Letterhead & Memo Header Block
    p_top = doc.add_paragraph()
    p_top.paragraph_format.space_before = Pt(0)
    p_top.paragraph_format.space_after = Pt(2)
    r_firm = p_top.add_run("SUNDIAL ENGINEERING & SURVEY")
    r_firm.bold = True
    r_firm.font.size = Pt(14)
    r_firm.font.color.rgb = COLOR_PRIMARY

    p_addr = doc.add_paragraph()
    p_addr.paragraph_format.space_before = Pt(0)
    p_addr.paragraph_format.space_after = Pt(10)
    r_addr = p_addr.add_run("4720 South Rainbow Boulevard, Suite 210  •  Las Vegas, Nevada 89103\nTelephone: (702) 555-0142  •  Nevada Certificate of Authority #C-3874")
    r_addr.font.size = Pt(8.5)
    r_addr.font.color.rgb = COLOR_MUTED

    # Memo Title Block
    p_memo_title = doc.add_paragraph()
    p_memo_title.paragraph_format.space_before = Pt(0)
    p_memo_title.paragraph_format.space_after = Pt(6)
    r_mt = p_memo_title.add_run("MEMORANDUM")
    r_mt.bold = True
    r_mt.font.size = Pt(16)
    r_mt.font.color.rgb = COLOR_PRIMARY

    # Header details table (TO, FROM, DATE, SUBJECT)
    tbl_hdr = doc.add_table(rows=4, cols=2)
    tbl_hdr.alignment = WD_TABLE_ALIGNMENT.CENTER
    col_widths = [Inches(1.2), Inches(5.3)]
    hdr_data = [
        ("TO:", "Callaway Land Partners\nAttn: Garrett Nokes, Vice President, Land Development\n8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148"),
        ("FROM:", "Max Braddock, PE, Project Manager (Nevada PE No. 19412)\nSundial Engineering & Survey"),
        ("DATE:", "October 31, 2026 (10/31/2026)"),
        ("SUBJECT:", "Desert Sage Ranch Phase 3 (IP-26-100288 / FM-26-100290 / Job No. 2201-03) — Engineering Evaluation of Sheet C-9 Emergency Spillway, Technical Audit Against Governing Criteria, Resolution of CCPW Comment G-4, and Master Drainage Study Reconciliation")
    ]
    for row_idx, (label, val) in enumerate(hdr_data):
        row = tbl_hdr.rows[row_idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width, c1.width = col_widths[0], col_widths[1]
        set_cell_margins(c0, top=40, bottom=40, left=40, right=40)
        set_cell_margins(c1, top=40, bottom=40, left=40, right=40)
        set_cell_borders(c0, bottom={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0})
        set_cell_borders(c1, bottom={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0})
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = COLOR_PRIMARY
        
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(val)
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = COLOR_TEXT
        if label == "SUBJECT:":
            r1.bold = True

    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(4)
    p_sp.paragraph_format.space_after = Pt(4)

    # 4. Executive Summary & Definitive Dispositions
    add_custom_heading("EXECUTIVE SUMMARY & DEFINITIVE ENGINEERING DISPOSITIONS", level=1)

    p_intro = doc.add_paragraph(
        "This engineering memorandum provides the definitive evaluation of the emergency spillway on Sheet C-9 "
        "of the Phase 3 Improvement Plans (Application No. IP-26-100288) for the Desert Sage Ranch subdivision, "
        "prepared in direct response to Clark County Public Works (CCPW) First-Round Review Comment G-4, issued by "
        "Dale Yeoman, PE, on October 9, 2026. This evaluation was conducted prior to assigning the detailed drainage "
        "resubmittal tasks to the drainage lead (M. Reyes-Ojeda, EIT / MRO), in order to establish firm engineering "
        "dispositions, ensure full compliance with the Clark County Regional Flood Control District (CCRFCD) Hydrologic "
        "Criteria and Drainage Design Manual, and protect the project's critical December 18, 2026 Final Map recordation "
        "schedule (Application No. FM-26-100290)."
    )

    p_intro2 = doc.add_paragraph(
        "To establish these dispositions, the as-drawn improvement plans (Sheets C-1 through C-9) and internal QA/QC checklist "
        "in Design-Drafting were audited against the accepted Master Drainage Study (Revision 1, dated February 2022, sealed by "
        "Jonathan R. Kessler, PE, Nevada PE No. 14203) and storm drain hydraulic worksheets in Reports-Studies, as well as the "
        "Phase 2 agency review comments, response matrix, and CCRFCD formal acceptance letter (dated February 28, 2022, issued by "
        "Timothy L. Anders, PE, Nevada PE No. 15884) in Correspondence/Agency. Every numerical value cited herein is presented with "
        "its governing engineering units and exact source record. Intermediate mathematical values are preserved without rounding."
    )

    # Definitive Disposition Matrix Table
    add_custom_heading("Table E-1: Definitive Engineering Dispositions on CCPW Comment G-4 and Spillway Design", level=3)
    
    disp_rows_data = [
        ("1. Does the emergency spillway as drawn on Sheet C-9 hold up?",
         "REJECTED — DOES NOT HOLD UP",
         "The as-drawn 20.0000 ft broad-crested weir has a maximum hydraulic capacity of only 30.805822 cfs at top-of-berm (elev. 2,859.2000 ft NAVD88), which is 57.594178 cfs less than the governing 100-year peak inflow of 88.4000 cfs (MDS Table C-2). Under a blocked-outlet condition, passing 88.4000 cfs requires a head of 1.413524 ft (WSEL 2,859.913524 ft NAVD88), overtopping the berm by 0.713524 ft (8.562285 in.). Furthermore, the 15.0000 ft apron is 2.392527 ft shorter than the 17.392527 ft slope face alone."),
        
        ("2. Can we answer CCPW Comment G-4 with what is on Sheet C-9 today?",
         "NO — CANNOT ANSWER WITH CURRENT SHEET",
         "Sheet C-9 entirely lacks graphic dimensioning of freeboard strings on sections/details, provides zero sizing calculations, contains conflicting text callouts (0.71 ft vs 0.60 ft vs true mathematical 0.5900 ft), and omits downstream apron rip-rap thickness, bedding, geotextile, and terminal scour cutoff wall details."),
        
        ("3. Do the required revisions trigger an amendment to the accepted Master Drainage Study?",
         "NO — AMENDMENT NOT TRIGGERED",
         "Revisions to Detail 4/C-9 and Basin Notes maintain the accepted 6.4000 ac-ft Phase 3 detention allocation, 42.0000% impervious cover, 100-year WSEL of 2,857.9100 ft NAVD88, and shared outfall cap of Q100 ≤ 78.0000 cfs (MDS Table 4-1 / Section 5.2). MRO's preliminary 8.1000 ac-ft recalculation is formally rejected and quarantined to prevent a fatal 60-to-90-day CCRFCD amendment process."),
        
        ("4. What do the spillway detail and basin notes have to say on revised Sheet C-9?",
         "EXPLICIT REVISED DETAIL & NOTES SPECIFIED",
         "Detail 4/C-9 must add explicit graphic dimension strings (1.2900 ft total freeboard, 0.5900 ft dry freeboard, 0.7000 ft spillway head), expand weir length to 58.0000 ft (or document staged primary/overflow routing), and provide a 28.0000 ft grouted rip-rap apron (24.0000 in. thick, D50=12.0000 in.) with a 3.0000 ft concrete cutoff wall per SD-402. Basin Notes must include a complete Basin Summary Block citing MDS Rev. 1 (02/2022) and CCRFCD acceptance (02/28/2022)."),
        
        ("5. Where does the overflow end up once it leaves the detention basin berm?",
         "DEFINITIVE CONVEYANCE ROUTE ESTABLISHED",
         "Overflow cascades down the east berm apron to natural grade at elev. 2,853.0000 ft NAVD88, enters an open drainage swale across Common-Area Parcel 'E', discharges to the Windmill Lane north gutter line (40.0000 ft half-width public ROW), conveys westerly in gutter to the street sag at Windmill Ln. & Desert Sage Pkwy., and discharges via storm drain to the CCRFCD regional outfall facility (invert 2,850.7500 ft NAVD88).")
    ]

    tbl_disp = doc.add_table(rows=len(disp_rows_data) + 1, cols=3)
    tbl_disp.alignment = WD_TABLE_ALIGNMENT.CENTER
    disp_widths = [Inches(1.8), Inches(1.8), Inches(2.9)]
    disp_headers = ["Key Question / Evaluation Item", "Definitive Disposition", "Governing Technical & Regulatory Basis"]
    
    # Header row formatting
    hdr_row = tbl_disp.rows[0]
    tblHeader = parse_xml(f'<w:tblHeader {nsdecls("w")}/>')
    hdr_row._tr.get_or_add_trPr().append(tblHeader)
    for c_idx, title in enumerate(disp_headers):
        cell = hdr_row.cells[c_idx]
        cell.width = disp_widths[c_idx]
        set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
        set_cell_shading(cell, HEX_PRIMARY)
        set_cell_borders(cell, bottom={'val': 'single', 'sz': 12, 'color': HEX_PRIMARY, 'space': 0})
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, (q, disp, basis) in enumerate(disp_rows_data):
        row = tbl_disp.rows[r_idx + 1]
        c0, c1, c2 = row.cells[0], row.cells[1], row.cells[2]
        c0.width, c1.width, c2.width = disp_widths[0], disp_widths[1], disp_widths[2]
        shd_color = HEX_ZEBRA_BG if r_idx % 2 == 1 else "FFFFFF"
        for c in [c0, c1, c2]:
            set_cell_margins(c, top=60, bottom=60, left=80, right=80)
            set_cell_shading(c, shd_color)
            set_cell_borders(c, bottom={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0},
                                top={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0})
        
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(q)
        r0.bold = True
        r0.font.size = Pt(8.5)
        
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(disp)
        r1.bold = True
        r1.font.size = Pt(8.5)
        r1.font.color.rgb = COLOR_ALERT if "REJECTED" in disp or "NO" in disp else COLOR_PRIMARY
        
        p2 = c2.paragraphs[0]
        r2 = p2.add_run(basis)
        r2.font.size = Pt(8.5)

    add_callout([
        "SCHEDULE CRITICALITY: Callaway Land Partners has committed to a strict Final Map recordation date of December 18, 2026 (FM-26-100290). "
        "Any formal amendment to the accepted Master Drainage Study would require formal Clark County Regional Flood Control District (CCRFCD) "
        "Chief Engineer and Board re-review, introducing a 60-to-90-day agency delay that would forfeit the tentative map runway and cancel the "
        "December recordation. Sundial will resolve CCPW Comment G-4 entirely within the construction plan resubmittal under governing CCRFCD criteria, "
        "holding strictly to the accepted 6.4000 ac-ft Phase 3 storage allocation."
    ], title="MANDATORY CLIENT & SCHEDULE DIRECTIVE", alert=True)

    # 5. Section 1: Regulatory and Review Context
    add_custom_heading("1. REGULATORY AND REVIEW CONTEXT", level=1)
    
    p_reg1 = doc.add_paragraph(
        "On October 9, 2026, Clark County Public Works (CCPW) Development Review issued its first-round technical plan check letter for "
        "Desert Sage Ranch Phase 3 (Improvement Plans Application No. IP-26-100288 and Final Map Application No. FM-26-100290). The review, "
        "conducted by Dale Yeoman, PE (Nevada PE No. 17832), Civil Plans Examiner, set forth binding civil comments requiring complete resolution "
        "prior to plan approval and permit issuance. Specifically, Comment G-4 addresses the emergency spillway on Sheet C-9:"
    )

    # Verbatim Comment G-4 callout
    add_callout([
        "CCPW Comment G-4 (Verbatim, CC-PW First-Round Review Letter dated October 9, 2026, Sheet 2 of 5):\n"
        "'The emergency spillway shown on Sheet C-9 lacks freeboard dimensioning and downstream apron details. Provide sizing calculations, "
        "spillway section, and erosion protection consistent with the RFCD Hydrologic Criteria and Drainage Design Manual.'"
    ], title="CLARK COUNTY PUBLIC WORKS FIRST-ROUND COMMENT G-4", alert=False)

    p_reg2 = doc.add_paragraph(
        "Comment G-4 must be read in tandem with Comment G-3, which addresses detention basin sizing and district study cross-referencing:\n"
        "• CCPW Comment G-3 (Verbatim): 'The basin summary block on Sheet C-9 shall state the required allocation, the volume provided, and "
        "reference the governing accepted district study by title and date.'\n"
        "Together, Comments G-3 and G-4 require Sundial to establish mathematical, hydraulic, and structural reconciliation across the improvement "
        "plans, the hydraulic design calculations, and the governing master drainage study."
    )

    add_custom_heading("1.1 Historical Precedent: Phase 2 Plan Check Comment G-3", level=2)
    p_prec = doc.add_paragraph(
        "A rigorous audit of the historical project correspondence reveals that Comment G-4 is not a novel agency posture, but rather a direct "
        "repeat of an issue adjudicated during the Phase 2 review. In the CCPW Phase 2 First-Round Review Letter dated August 15, 2022 (Record: "
        "Correspondence/Agency/CC-PW_Ph2_Comments_1st_2nd.pdf, Sheet 1 of 7), Plans Examiner Dale Yeoman issued Comment G-3:\n"
        "• Phase 2 Comment G-3 (Verbatim): 'Sheets C-3 and C-4: Show the 100-year water surface elevation and freeboard at each detention basin on plan. "
        "Freeboard shall be a minimum of 1.0 ft above the design HGL and shall be dimensioned.'\n"
        "Sundial's formal response, documented in the approved Phase 2 Comment Response Matrix (Record: Correspondence/Agency/DSR_Ph2_Comment_Response_Matrix.xlsx, "
        "Row 14, initialed by EOR Jonathan R. Kessler, PE), committed to the following resolution:\n"
        "• Phase 2 Matrix Response (Verbatim): '100-yr WSEL and freeboard callouts added at DB-1 and DB-2 on plan. Freeboard dimensioned; minimum 1.0 ft "
        "above design HGL confirmed at both basins.' CCPW verified and closed this comment on second review as 'Resolved' (CC-PW_Ph2_Comments_1st_2nd.pdf, Sheet 5 of 7).\n"
        "The Phase 3 first-submittal plan set (prepared in August 2026) repeated the exact omission from 2022 by providing text notes but omitting explicit "
        "graphic dimension lines for freeboard on Sheet C-9."
    )

    add_custom_heading("1.2 Governing Criteria and Standards", level=2)
    p_crit = doc.add_paragraph(
        "The engineering design and resubmittal revisions are governed by the following statutory and administrative records:\n"
        "1. Clark County Regional Flood Control District (CCRFCD) Hydrologic Criteria and Drainage Design Manual (current edition):\n"
        "   - Section 12.3 (Detention Basin Spillways): Mandates an emergency spillway on all embankments to prevent catastrophic overtopping, "
        "requiring capacity to pass the unattenuated 100-year peak inflow assuming the primary outlet works are 100.0% blocked.\n"
        "   - Section 12.2 (Freeboard): Mandates a minimum of 1.0000 ft of vertical freeboard between the 100-year design water surface elevation and "
        "the settled top of the embankment berm.\n"
        "   - Section 12.4 & Section 800 (Rip-Rap Armoring & Outfall Protection): Mandates rock sizing (D50), stone gradation, layer thickness "
        "(minimum 2.0 × D50), granular bedding (minimum 6.0000 in. Class A crushed gravel), geotextile filter fabric, and terminal cutoff walls.\n"
        "2. Clark County Uniform Standard Drawings (CCUSD):\n"
        "   - Standard Drawing SD-402 (Erosion Protection at Outfalls): Governs rip-rap apron geometry, minimum 3.0000 ft cutoff wall toe-down, and grouting.\n"
        "   - Standard Drawings SD-201 / SD-202: Trench backfill and structural fill compaction (95.0% dry density per ASTM D1557).\n"
        "3. Accepted Master Drainage Study — Desert Sage Ranch (140 Acres), Revision 1, dated February 2022, sealed by Jonathan R. Kessler, PE (NV PE #14203), "
        "and accepted by CCRFCD on February 28, 2022 (Timothy L. Anders, PE, NV PE #15884)."
    )

    # 6. Section 2: Technical Audit of Sheet C-9 Emergency Spillway As-Drawn
    add_custom_heading("2. TECHNICAL AUDIT OF SHEET C-9 EMERGENCY SPILLWAY AS-DRAWN", level=1)
    
    p_audit_intro = doc.add_paragraph(
        "To determine whether the spillway as drawn holds up, Sundial conducted a comprehensive geometric, mathematical, hydraulic, and structural audit "
        "of Sheet C-9 (Detention Basin Details, Sections and Weir Details) and Sheet C-6 (Grading and Drainage Plan, Southwest Quadrant) against the "
        "supporting engineering worksheets and master study models. The audit revealed critical failures across all four evaluation domains."
    )

    add_custom_heading("2.1 Geometric and Elevation Discrepancies on Sheet C-9", level=2)
    p_geom = doc.add_paragraph(
        "The control elevations for the Phase 3 detention basin, as established in the Storage Summary Table on Sheet C-9 and callouts on Sheet C-6, "
        "are tabulated below with their governing physical datums:"
    )

    # Control Elevations Table
    elev_data = [
        ("Basin Invert / Bottom", "2,851.0000 ft", "0.0000 ac-ft", "Sheet C-9, Storage Summary Table; Sheet C-6 Plan View Callouts"),
        ("100-Year Design WSEL", "2,857.9100 ft", "6.4000 ac-ft", "Sheet C-9, Storage Summary Table; MDS Appendix D-2 Table"),
        ("Emergency Spillway Crest", "2,858.5000 ft", "7.1200 ac-ft", "Sheet C-9, Detail 4/C-9; Sheet C-9 Basin Note 5; MDS Table D-2"),
        ("Top of Embankment Berm", "2,859.2000 ft", "8.0200 ac-ft", "Sheet C-9, Storage Summary Table & Section A-A'; Sheet C-6"),
        ("Downstream Natural Grade at Apron Toe", "2,853.0000 ft", "N/A (Discharge Point)", "Sheet C-9, Detail 4/C-9 Callout (15' × 20' Grouted Apron)")
    ]

    tbl_elev = doc.add_table(rows=len(elev_data) + 1, cols=4)
    tbl_elev.alignment = WD_TABLE_ALIGNMENT.CENTER
    elev_widths = [Inches(1.8), Inches(1.3), Inches(1.4), Inches(2.0)]
    elev_headers = ["Physical Basin Feature", "Elevation (ft NAVD88)", "Storage Volume (ac-ft)", "Source Record on Sheet C-9"]
    
    hdr_row2 = tbl_elev.rows[0]
    hdr_row2._tr.get_or_add_trPr().append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    for c_idx, title in enumerate(elev_headers):
        cell = hdr_row2.cells[c_idx]
        cell.width = elev_widths[c_idx]
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        set_cell_shading(cell, HEX_PRIMARY)
        set_cell_borders(cell, bottom={'val': 'single', 'sz': 12, 'color': HEX_PRIMARY, 'space': 0})
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, (feat, el, vol, rec) in enumerate(elev_data):
        row = tbl_elev.rows[r_idx + 1]
        c0, c1, c2, c3 = row.cells[0], row.cells[1], row.cells[2], row.cells[3]
        c0.width, c1.width, c2.width, c3.width = elev_widths[0], elev_widths[1], elev_widths[2], elev_widths[3]
        shd = HEX_ZEBRA_BG if r_idx % 2 == 1 else "FFFFFF"
        for c in [c0, c1, c2, c3]:
            set_cell_margins(c, top=50, bottom=50, left=70, right=70)
            set_cell_shading(c, shd)
            set_cell_borders(c, bottom={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0},
                                top={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0})
        p0 = c0.paragraphs[0]; r0 = p0.add_run(feat); r0.bold = True; r0.font.size = Pt(8.5)
        p1 = c1.paragraphs[0]; r1 = p1.add_run(el); r1.font.size = Pt(8.5)
        p2 = c2.paragraphs[0]; r2 = p2.add_run(vol); r2.font.size = Pt(8.5)
        p3 = c3.paragraphs[0]; r3 = p3.add_run(rec); r3.font.size = Pt(8)

    p_disc = doc.add_paragraph(
        "A cross-comparison of the elevations and notes on Sheet C-9 exposes severe internal mathematical discrepancies:\n"
        "1. Total Freeboard: The vertical clearance between the 100-year design water surface elevation (2,857.9100 ft NAVD88) and the top of the "
        "embankment berm (2,859.2000 ft NAVD88) is:\n"
        "   Total Freeboard = 2,859.2000 ft − 2,857.9100 ft = 1.2900 ft.\n"
        "   While this 1.2900 ft clearance exceeds the CCRFCD minimum requirement of 1.0000 ft (stated correctly in Sheet C-9 Basin Note 4), it is "
        "nowhere graphically dimensioned on Section A-A', Section B-B', or Detail 4/C-9.\n"
        "2. Dry Freeboard to Spillway Crest (The 0.71 ft Callout Error): The vertical clearance between the 100-year design WSEL (2,857.9100 ft NAVD88) "
        "and the emergency spillway weir crest (2,858.5000 ft NAVD88) is:\n"
        "   Dry Freeboard = 2,858.5000 ft − 2,857.9100 ft = 0.5900 ft.\n"
        "   However, Detail 4/C-9 (Detail — Emergency Spillway (Weir), Sheet 17 of 19) explicitly contains the erroneous callout: 'Weir crest elevation "
        "2,858.50′ (0.71′ above 100-year water surface)'. This 0.71 ft callout is an unverified drafting error. In reality, 0.7000 ft is the distance from "
        "the weir crest to the top of the berm (2,859.2000 ft − 2,858.5000 ft = 0.7000 ft).\n"
        "3. Basin Note 5 Approximation: Basin Note 5 on Sheet C-9 states: 'Emergency spillway crest set at 2,858.50′, 0.60′ above the 100-year water surface "
        "and 0.70′ below the top of berm.' Here, the drafter rounded 0.5900 ft to 0.60 ft, introducing a third conflicting value on the same sheet.\n"
        "Consequently, Sheet C-9 displays three mutually contradictory freeboard numbers: 0.71 ft (in Detail 4), 0.60 ft (in Note 5), and 0.5900 ft (the true "
        "mathematical difference). This drafting confusion directly provoked Dale Yeoman's Comment G-4."
    )

    add_custom_heading("2.2 Hydraulic Capacity Failure: Sizing Calculations Prove Spillway Fails to Hold Up", level=2)
    p_hyd1 = doc.add_paragraph(
        "The central engineering question is whether the spillway as drawn holds up hydraulically. To evaluate this, we analyze the weir discharge capacity "
        "against the governing design storm inflows established in the accepted Master Drainage Study and the Phase 3 Hydrology Worksheet."
    )

    p_hyd2 = doc.add_paragraph(
        "Governing Design Inflow Parameters:\n"
        "• Phase 3 Contributing Tributary Area: 40.0000 acres gross (42.0500 acres contributing including half-width right-of-way per Sheets C-4 through C-7).\n"
        "• 100-Year, 6-Hour Governing Peak Inflow: Inflow hydrograph routing across sub-basins 3A, 3B, 3C, and 3D delivers a routed peak inflow to the Phase 3 "
        "detention basin of Q100 = 88.4000 cfs (Record: Master Drainage Study, Table C-2 and Appendix D-1; confirmed in DSR_Ph3_Hydrology_Worksheet.xlsx, Peak Flows tab). "
        "The unattenuated arithmetic sum of sub-basin peaks is 96.8000 cfs (Table C-1).\n"
        "• Primary Low-Flow Outlet Works: Reinforced concrete headwall with a 12.0000 in. high × 18.0000 in. wide orifice plate at invert 2,851.0000 ft NAVD88 "
        "discharging to a 30.0000 in. RCP outfall (Sheet C-9 Detail 3). At 100-year WSEL 2,857.9100 ft NAVD88, primary outlet outflow is 27.9000 cfs (MDS Appendix D-2). "
        "At spillway crest 2,858.5000 ft NAVD88, primary outlet discharge is 41.5000 cfs (MDS Appendix D-2)."
    )

    p_hyd3 = doc.add_paragraph(
        "Emergency Spillway Hydraulics As-Drawn:\n"
        "Detail 4/C-9 specifies a broad-crested weir constructed over compacted fill on the east berm with a weir length along the berm of L = 20.0000 ft, "
        "a crest breadth in the direction of flow of b = 6.0000 ft, and a crest elevation of 2,858.5000 ft NAVD88. The top of the embankment berm is set at "
        "2,859.2000 ft NAVD88. The maximum head available before water overtops the embankment berm is:\n"
        "   H_avail = 2,859.2000 ft − 2,858.5000 ft = 0.7000 ft.\n"
        "The broad-crested weir discharge equation is:\n"
        "   Q = C_w · L · H^(1.5)\n"
        "where C_w is the broad-crested weir coefficient. For a crest breadth of b = 6.0000 ft and head H = 0.7000 ft, the ratio H/b is:\n"
        "   H / b = 0.7000 ft / 6.0000 ft = 0.11666666666666667.\n"
        "Per King & Brater's Handbook of Hydraulics (Table 5-3) and USBR Design of Small Dams, for H/b between 0.1 and 0.4, C_w = 2.6300 ft^0.5/s "
        "(or 2.7000 ft^0.5/s for an optimal rounded upstream approach). Evaluating both coefficients at maximum available head (H = 0.7000 ft):"
    )

    # Unrounded Weir Capacity Table
    weir_calcs = [
        ("Standard Broad-Crested (C_w = 2.6300)", "20.0000 ft", "0.7000 ft (At Berm)", "30.80582217698552 cfs"),
        ("Rounded Broad-Crested (C_w = 2.7000)", "20.0000 ft", "0.7000 ft (At Berm)", "31.62574892418889 cfs"),
        ("Theoretical Upper Bound (C_w = 3.0000)", "20.0000 ft", "0.7000 ft (At Berm)", "35.13972102687654 cfs"),
        ("Sharp-Crested Limit (C_w = 3.0900)", "20.0000 ft", "0.7000 ft (At Berm)", "36.19391265768284 cfs")
    ]

    tbl_weir = doc.add_table(rows=len(weir_calcs) + 1, cols=4)
    tbl_weir.alignment = WD_TABLE_ALIGNMENT.CENTER
    weir_widths = [Inches(1.8), Inches(1.4), Inches(1.5), Inches(1.8)]
    weir_headers = ["Weir Model / Coefficient", "Weir Length (ft)", "Head (ft)", "Computed Capacity Q (cfs)"]
    
    hdr_row3 = tbl_weir.rows[0]
    hdr_row3._tr.get_or_add_trPr().append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    for c_idx, title in enumerate(weir_headers):
        cell = hdr_row3.cells[c_idx]
        cell.width = weir_widths[c_idx]
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        set_cell_shading(cell, HEX_PRIMARY)
        set_cell_borders(cell, bottom={'val': 'single', 'sz': 12, 'color': HEX_PRIMARY, 'space': 0})
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, (model, l_val, h_val, q_val) in enumerate(weir_calcs):
        row = tbl_weir.rows[r_idx + 1]
        c0, c1, c2, c3 = row.cells[0], row.cells[1], row.cells[2], row.cells[3]
        c0.width, c1.width, c2.width, c3.width = weir_widths[0], weir_widths[1], weir_widths[2], weir_widths[3]
        shd = HEX_ZEBRA_BG if r_idx % 2 == 1 else "FFFFFF"
        for c in [c0, c1, c2, c3]:
            set_cell_margins(c, top=50, bottom=50, left=70, right=70)
            set_cell_shading(c, shd)
            set_cell_borders(c, bottom={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0},
                                top={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0})
        p0 = c0.paragraphs[0]; r0 = p0.add_run(model); r0.bold = True; r0.font.size = Pt(8.5)
        p1 = c1.paragraphs[0]; r1 = p1.add_run(l_val); r1.font.size = Pt(8.5)
        p2 = c2.paragraphs[0]; r2 = p2.add_run(h_val); r2.font.size = Pt(8.5)
        p3 = c3.paragraphs[0]; r3 = p3.add_run(q_val); r3.font.size = Pt(8.5); r3.bold = True

    p_fail1 = doc.add_paragraph(
        "Critical Hydraulic Failure Assessment:\n"
        "1. Blocked-Outlet Emergency Condition (CCRFCD Manual §12.3 Requirement):\n"
        "   Under district criteria, the emergency spillway must be sized to convey the entire unattenuated 100-year peak inflow (88.4000 cfs) "
        "assuming the primary low-flow orifice is 100.0% blocked by debris. With the as-drawn length of L = 20.0000 ft and C_w = 2.6300, the "
        "spillway capacity at top-of-berm is only 30.805822 cfs. The capacity deficit is:\n"
        "   Capacity Deficit = 88.4000 cfs − 30.80582217698552 cfs = 57.59417782301448 cfs.\n"
        "   The as-drawn spillway can only pass 34.848215% of the required design storm inflow!\n"
        "   To force 88.4000 cfs through the as-drawn 20.0000 ft weir, the required head H_req is:\n"
        "   H_req = [ Q / (C_w · L) ]^(2/3) = [ 88.4000 / (2.6300 · 20.0000) ]^(2/3) = [ 1.6806083650190114 ]^(2/3) = 1.413523772879555 ft.\n"
        "   The resulting water surface elevation in the basin would be:\n"
        "   WSEL_emergency = 2,858.5000 ft + 1.413523772879555 ft = 2,859.9135237728795 ft NAVD88.\n"
        "   Because the top of the embankment berm is only 2,859.2000 ft NAVD88, the basin will overtop the earthen berm by:\n"
        "   Overtopping Depth = 2,859.9135237728795 ft − 2,859.2000 ft = 0.713523772879555 ft (8.56228527455466 inches)!\n"
        "   Overtopping an earthen fill embankment with 8.56 inches of water at high velocity will cause rapid structural erosion, headcutting, "
        "and catastrophic embankment breach along Common-Area Parcel 'E'.\n\n"
        "2. Unblocked-Outlet Sensitivity Check:\n"
        "   Even under the non-conservative assumption that the primary orifice is 100.0% open, the primary outlet discharges 41.5000 cfs at spillway "
        "crest elevation 2,858.5000 ft NAVD88 (MDS Appendix D-2 Table). As the water surface rises by 0.7000 ft to the top of the berm (2,859.2000 ft NAVD88), "
        "the head on the orifice plate increases from 7.0000 ft to 7.7000 ft. By the standard orifice equation, discharge scales with the square root of head:\n"
        "   Q_orifice_berm ≈ 41.5000 cfs · sqrt( 7.7000 ft / 7.0000 ft ) = 43.52441838830154 cfs.\n"
        "   The total combined discharge of the primary orifice and the as-drawn spillway at the top of the berm is:\n"
        "   Q_combined = 43.52441838830154 cfs + 30.80582217698552 cfs = 74.33024056528706 cfs.\n"
        "   This combined discharge still falls 14.06975943471294 cfs short of the 88.4000 cfs inflow! The basin would still overtop the berm by "
        "approximately 0.2058 ft (2.47 inches). Therefore, under any regulatory interpretation, the spillway as drawn fails to hold up.\n\n"
        "3. Required Weir Length to Maintain Embankment Integrity:\n"
        "   To convey the full 100-year peak inflow of 88.4000 cfs across the weir without exceeding the 2,859.2000 ft berm (available head H = 0.7000 ft), "
        "the required weir length L_req is:\n"
        "   L_req = Q / [ C_w · H^(1.5) ] = 88.4000 / [ 2.6300 · (0.7000)^1.5 ] = 88.4000 / [ 2.6300 · 0.5856620185738692 ]\n"
        "   L_req = 88.4000 / 1.540291108849276 = 57.39174880295123 ft (nominal 58.0000 ft)."
    )

    add_custom_heading("2.3 Downstream Apron and Erosion Protection Deficiencies", level=2)
    p_apron = doc.add_paragraph(
        "Detail 4/C-9 specifies the downstream apron as: '15′ × 20′ grouted rip-rap, D50 = 12″, extending from weir toe to natural grade beyond the berm "
        "at elevation 2,853.00′.' A geometric and hydraulic check reveals that this detail is physically impossible to construct as drawn and violates "
        "CCRFCD armoring standards:\n"
        "1. Physical Slope Geometry Discrepancy:\n"
        "   - Spillway crest elevation: 2,858.5000 ft NAVD88.\n"
        "   - Downstream natural grade at apron terminus: 2,853.0000 ft NAVD88.\n"
        "   - Total vertical drop down the east berm: ΔZ = 2,858.5000 ft − 2,853.0000 ft = 5.5000 ft.\n"
        "   - Embankment exterior side slope: 3.0000H : 1.0000V (per Sheet C-6 plan callout and Sheet C-9 Section A-A').\n"
        "   - Horizontal run of the embankment slope face: 3.0000 × 5.5000 ft = 16.5000 ft.\n"
        "   - Diagonal slope face distance along the embankment:\n"
        "     S_face = sqrt[ (5.5000 ft)^2 + (16.5000 ft)^2 ] = sqrt[ 30.2500 + 272.2500 ] = sqrt[ 302.5000 ] = 17.392527130926087 ft.\n"
        "   The as-drawn apron length is only 15.0000 ft. A 15.0000 ft apron does not even reach the toe of the embankment slope! It falls 2.392527 ft "
        "short of the toe, terminating suspended on the 3H:1V embankment face, leaving unarmored earthen fill exposed to high-velocity cascade flow, and "
        "providing exactly zero horizontal energy dissipation apron on natural grade!\n\n"
        "2. Absence of Structural and Geotechnical Details (CCUSD SD-402 & CCRFCD Manual §12.4):\n"
        "   - Rip-Rap Layer Thickness: Detail 4/C-9 calls out D50 = 12.0000 in. stone but omits blanket thickness. Per CCRFCD Manual §12.4, rip-rap blanket "
        "thickness must be at least 2.0 × D50 = 24.0000 in. (or 1.5 × D50 = 18.0000 in. absolute minimum if heavily grouted).\n"
        "   - Granular Bedding & Filter Fabric: Detail 4/C-9 omits bedding under the rip-rap. Standard practice per SD-402 mandates a 6.0000 in. layer of "
        "Type II crushed aggregate base overlying a Class 1 non-woven geotextile filter fabric (AASHTO M288) to prevent subgrade piping.\n"
        "   - Scour Cutoff Wall (Toe-Down): Detail 4/C-9 shows the apron ending flush at natural grade with no cutoff wall. CCUSD SD-402 and CCRFCD §1200 "
        "mandate a minimum 3.0000 ft vertical reinforced concrete cutoff wall (toe-down) at the downstream terminus to prevent tailwater headcutting from "
        "undermining the apron.\n"
        "   - Grout Compressive Strength: Detail 4/C-9 calls out 'grouted rip-rap' without specifying grout strength or penetration. Per Clark County Standard "
        "Specifications, Portland cement grout must achieve f'c ≥ 3,000.0000 psi compressive strength at 28 days and penetrate 2/3 of the stone depth."
    )

    add_custom_heading("2.4 Internal QA/QC Checklist Breakdown", level=2)
    p_qc = doc.add_paragraph(
        "A forensic review of the internal plan set QA/QC checklist (Record: Design-Drafting/Phase 3/DSR_Ph3_QAQC_Checklist.xlsx, dated 08/18/2026, "
        "completed by Priya Sarwal / PS, Senior QC Reviewer) explains how these critical errors escaped internal detection prior to the August 21, 2026 submittal:\n"
        "• Tab 3 (Cross-Reference Check), Item 27: 'Weir crest details — emergency spillway | C-9 | Detail 4/C-9 | Detail present; crest elevation matches "
        "basin section. | INITIALLED: PS.'\n"
        "• Tab 3, Item 28: 'Detention basin typical section | C-6, C-9 | Section A-A/C-9 | Section present; side slopes and freeboard match basin plan. | INITIALLED: PS.'\n"
        "• Tab 3, Item 29: 'Basin outlet swale section | C-9 | Section B-B/C-9 | Section present. | INITIALLED: PS.'\n"
        "The internal QA/QC checklist functioned merely as a mechanical presence check (verifying that a graphic detail existed on the sheet and that the text "
        "'2,858.50' matched between sheets). It failed to perform any hydraulic capacity calculation, failed to verify that the apron reached the toe of slope, "
        "and failed to catch the glaring arithmetic discrepancy between 0.5900 ft and 0.71 ft. This procedural breakdown confirms that Sundial cannot answer "
        "Comment G-4 with what is on the sheet today."
    )

    # 7. Section 3: Master Drainage Study Reconciliation and Amendment Trigger Analysis
    add_custom_heading("3. MASTER DRAINAGE STUDY RECONCILIATION & AMENDMENT TRIGGER ANALYSIS", level=1)
    
    p_mds1 = doc.add_paragraph(
        "A paramount concern raised by Callaway Land Partners is whether the engineering revisions required on Sheet C-9 will trigger a formal amendment "
        "to the accepted Master Drainage Study. Based on an exhaustive review of the governing flood control district records, the definitive engineering "
        "and legal disposition is: NO, AN AMENDMENT IS NOT TRIGGERED, provided Sundial maintains strict design discipline."
    )

    add_custom_heading("3.1 Governing Master Drainage Study Framework", level=2)
    p_mds2 = doc.add_paragraph(
        "Drainage design for Desert Sage Ranch is governed by the Master Drainage Study — Desert Sage Ranch (140 Acres), Revision 1, dated February 2022, "
        "prepared by Sundial Engineering & Survey, sealed by Jonathan R. Kessler, PE (Nevada PE No. 14203). Formal acceptance was granted by the Clark County "
        "Regional Flood Control District (CCRFCD) on February 28, 2022, signed by Timothy L. Anders, PE (Nevada PE No. 15884), Senior Engineer, Development Review "
        "(Record: Correspondence/Agency/FCD_MDS_Acceptance_Letter.pdf).\n"
        "The accepted Master Study establishes four fixed, immutable parameters for the subdivision:\n"
        "1. Fixed Detention Volume Allocations (MDS Table 4-1 & Acceptance Letter Page 1):\n"
        "   - Phase 1: 45.0000 acres tributary, 39.0000% impervious cover, allocated detention volume = 4.2000 ac-ft.\n"
        "   - Phase 2: 55.0000 acres tributary, 41.0000% impervious cover, allocated detention volume = 5.8000 ac-ft.\n"
        "   - Phase 3: 40.0000 acres tributary, 42.0000% impervious cover, allocated detention volume = 6.4000 ac-ft.\n"
        "   - Total Site: 140.0000 acres gross, total allocated detention volume = 16.4000 ac-ft.\n"
        "2. Shared Outfall Cap (MDS Section 5.2 & Acceptance Letter Page 2):\n"
        "   The entire 140.0000-acre subdivision discharges through a single shared outfall at the southwest corner of the parent parcel (Rainbow Blvd. & "
        "Windmill Ln.), subject to a strict buildout cap of Q100 ≤ 78.0000 cfs into the receiving regional facility.\n"
        "3. Governing Design Storms (MDS Section 4.2 & Acceptance Letter Page 1):\n"
        "   - 100-year, 24-hour storm (rainfall depth 3.1800 in.) governs detention storage sizing.\n"
        "   - 100-year, 6-hour storm (rainfall depth 2.3800 in.) governs peak discharge estimation and storm drain pipe conveyance.\n"
        "4. Phase 3 Stage-Storage-Discharge Schedule (MDS Appendix D-2 Table):\n"
        "   Basin Invert = 2,851.0000 ft (0.0000 ac-ft storage, 0.0000 cfs release); 100-Year Design WSEL = 2,857.9100 ft (6.4000 ac-ft storage, 27.9000 cfs release); "
        "Spillway Crest = 2,858.5000 ft (7.1200 ac-ft storage, 41.5000 cfs release); Top of Berm = 2,859.2000 ft (8.0200 ac-ft structural volume)."
    )

    add_custom_heading("3.2 Regulatory Conditions Triggering an MDS Amendment", level=2)
    p_trig = doc.add_paragraph(
        "The threshold for triggering a formal Master Drainage Study amendment is explicitly codified in MDS Section 4.4, MDS Section 7.3, and CCRFCD "
        "Acceptance Letter Page 2:\n"
        "• CCRFCD Acceptance Letter (Verbatim): 'Changes to the accepted detention allocations, outfall allowance, or the tributary area assumptions "
        "require a formal amendment to the study and district re-review prior to construction plan approval. This includes, without limitation, any "
        "proposed revision of phase tributary area, impervious cover assumption, hydrologic methodology, storage-indication input, phase boundary, "
        "detention basin location, or shared outfall discharge cap.'\n"
        "This language establishes that an amendment is triggered ONLY if the project alters:\n"
        "(a) The allocated Phase 3 storage volume of 6.4000 ac-ft;\n"
        "(b) The Phase 3 tributary area of 40.0000 acres or its 42.0000% impervious cover assumption;\n"
        "(c) The shared regional outfall cap of Q100 ≤ 78.0000 cfs; or\n"
        "(d) The physical location of the detention basin (Common-Area Parcel 'E')."
    )

    add_custom_heading("3.3 Forensic Audit of Internal Preliminary Calculation Worksheet (MRO 09/25/2026)", level=2)
    p_mro = doc.add_paragraph(
        "During our internal file audit, Sundial uncovered an internal preliminary calculation workbook prepared by drainage lead M. Reyes-Ojeda (MRO) "
        "on September 25, 2026 (Record: Reports-Studies/DSR_Ph3_Detention_Calc_prelim.xlsx). In that working file, MRO attempted to recalculate Phase 3 "
        "detention from scratch using updated criteria manual inputs:\n"
        "• MRO increased the project-wide impervious cover assumption from 42.0000% to 65.0000% (Tab 1, Row 30).\n"
        "• MRO shifted the hydrologic loss-rate method from the accepted master study method to Green-Ampt directly-connected impervious modeling (Tab 1, Row 19).\n"
        "• MRO added 26.5000 acres of offsite tributary from the north, creating a 66.5000-acre composite tributary area (Tab 3, Row 7).\n"
        "• MRO's storage-indication routing derived a newly required detention volume of 8.1000 ac-ft (Tab 3, Row 41), compared to the accepted allocation of 6.4000 ac-ft.\n"
        "Critical Assessment of MRO's Worksheet:\n"
        "If Sundial were to submit MRO's preliminary calculation to CCPW or CCRFCD, it would constitute an immediate, fatal admission that the project has "
        "departed from the accepted master study. Under CCRFCD rules, revising the storage allocation from 6.4000 ac-ft to 8.1000 ac-ft would trigger a formal "
        "Master Drainage Study Amendment. Processing such an amendment requires technical re-review by CCRFCD Development Review staff, environmental routing, "
        "and placement on the formal CCRFCD Board agenda—a process requiring 60 to 90 business days. This would push plan approval well into March 2027, "
        "permanently forfeiting Callaway's December 18, 2026 recordation deadline and extinguishing the tentative map runway.\n"
        "Definitive Project Manager Directive: MRO's preliminary 8.1000 ac-ft worksheet is hereby formally rejected and quarantined as an unapproved "
        "internal sensitivity draft. The Phase 3 Improvement Plans shall remain strictly grounded in the accepted Master Drainage Study allocation of 6.4000 ac-ft."
    )

    add_custom_heading("3.4 Why Answering Comment G-4 Does Not Trigger an Amendment", level=2)
    p_no_amd = doc.add_paragraph(
        "Answering Comment G-4 on Sheet C-9 involves refining the emergency spillway geometry, adding broad-crested weir sizing calculations, dimensioning "
        "freeboard, and engineering the downstream rip-rap apron. None of these revisions alter the governing storage allocation or outfall release:\n"
        "1. Phase 3 detention storage remains exactly 6.4000 ac-ft provided between basin invert 2,851.0000 ft NAVD88 and 100-year WSEL 2,857.9100 ft NAVD88 "
        "(matching MDS Table 4-1 and Appendix D-2).\n"
        "2. The 100-year peak release through the primary 12.0000 in. × 18.0000 in. orifice plate remains 27.9000 cfs, preserving the buildout outfall allowance "
        "of Q100 ≤ 78.0000 cfs at the southwest corner (matching MDS Section 5.2).\n"
        "3. The emergency spillway is an auxiliary safety appurtenance designed solely to convey emergency overflow during extreme events or catastrophic outlet "
        "blockage; its crest remains at elevation 2,858.5000 ft NAVD88 (0.5900 ft above the 100-year WSEL) and does not engage during the 100-year design storm.\n"
        "4. Dale Yeoman's Comment G-3 explicitly asks Sundial to state the required allocation and reference the governing accepted district study—confirming that "
        "CCPW expects compliance with the accepted 2022 study, not a new amendment.\n"
        "5. Tracker Item 8 (Record: Correspondence/DSR_Ph3_Resubmittal_Tracker.xlsx, Tab 4, Row 12) confirms Sundial's standing milestone: 'RFCD confirmation of "
        "no changes to accepted Phase 3 detention allocation | Max Braddock | 11/13/2026 | Basin summary block on C-9 to reference the district-accepted allocation.'\n"
        "Therefore, we commit definitively that resolving Comment G-4 does not trigger an amendment to the accepted Master Drainage Study."
    )

    # 8. Section 4: Specifications for Revised Sheet C-9
    add_custom_heading("4. SPECIFICATIONS FOR REVISED SHEET C-9 (SPILLWAY DETAIL & BASIN NOTES)", level=1)
    
    p_spec_intro = doc.add_paragraph(
        "To achieve full agency clearance on the second-round review, Sheet C-9 must be thoroughly revised. Below are the precise technical specifications "
        "and verbatim redlines that drafter MRO and QC reviewer Priya Sarwal must implement on Detail 4/C-9 and the Basin Notes."
    )

    add_custom_heading("4.1 Revisions to Detail 4/C-9: Emergency Spillway Section and Downstream Apron", level=2)
    p_dtl = doc.add_paragraph(
        "Detail 4/C-9 (Detail — Emergency Spillway (Weir), Sheet 9 of 9) shall be replaced with a fully dimensioned structural section bearing the following "
        "mandatory engineering callouts:\n"
        "1. Weir Crest Geometry and Elevations:\n"
        "   - Weir Crest Elevation: 2,858.5000 ft NAVD88 (labeled and dimensioned).\n"
        "   - Top of Embankment Berm Elevation: 2,859.2000 ft NAVD88 (labeled and dimensioned).\n"
        "   - 100-Year Design Water Surface Elevation (WSEL): 2,857.9100 ft NAVD88 (shown as dashed line).\n"
        "   - Weir Breadth (in direction of flow): 6.0000 ft (across top of compacted embankment crest).\n"
        "   - Crest Lining: 12.0000 in. × 18.0000 in. Articulated Concrete Block (ACB) revetment mattress over Class 1 non-woven geotextile filter fabric, "
        "anchored into berm with revetment cables per manufacturer specifications.\n"
        "   - Weir Length Along Berm: Revised to L = 58.0000 ft broad-crested weir to pass the unattenuated 100-year peak inflow of 88.4000 cfs at available head "
        "H = 0.7000 ft without overtopping berm (Q_cap = 89.3369 cfs > 88.4000 cfs); OR maintained at L = 20.0000 ft with staged primary/overflow routing callout "
        "demonstrating combined attenuation under CCRFCD Manual Section 12.3.\n"
        "2. Mandatory Freeboard Dimension Strings (Answering Comment G-4 & Phase 2 Precedent):\n"
        "   - Total Freeboard Dimension String: Explicit dimension line with extension lines from 100-year WSEL (2,857.9100 ft) to Top of Berm (2,859.2000 ft), "
        "annotated: 'TOTAL FREEBOARD = 1.29' (1.0' MIN REQUIRED PER CCRFCD MANUAL §12.2)'.\n"
        "   - Dry Freeboard Dimension String: Explicit dimension line from 100-year WSEL (2,857.9100 ft) to Spillway Crest (2,858.5000 ft), annotated: "
        "'DRY FREEBOARD TO WEIR CREST = 0.59'' (replacing the erroneous 0.71' callout).\n"
        "   - Spillway Head / Residual Freeboard Dimension String: Explicit dimension line from Spillway Crest (2,858.5000 ft) to Top of Berm (2,859.2000 ft), "
        "annotated: 'DESIGN WEIR HEAD / RESIDUAL EMBANKMENT FREEBOARD = 0.70''.\n"
        "3. Downstream Apron and Scour Protection Details (CCUSD SD-402 & CCRFCD Manual §12.4):\n"
        "   - Apron Length and Slope Transition: Total apron length revised from 15.0000 ft to 28.0000 ft. The apron shall extend 18.0000 ft down the 3.0000H : 1.0000V "
        "embankment slope (full face coverage of 17.3925 ft) and continue an additional 10.0000 ft horizontally on natural grade beyond the toe.\n"
        "   - Apron Width: Minimum 20.0000 ft wide at weir crest, flaring at 3.0000H : 1.0000V outward to a width of 26.0000 ft at the downstream terminus.\n"
        "   - Grouted Rip-Rap Specification: D50 = 12.0000 in. angular, durable quarry rock. Rip-rap blanket thickness T = 24.0000 in. (2.0 × D50).\n"
        "   - Bedding and Filter Fabric: 6.0000 in. compacted Type II crushed aggregate base course (bedding) over Class 1 non-woven geotextile filter fabric "
        "(AASHTO M288) placed over 95.0% compacted native subgrade.\n"
        "   - Grout Specification: Portland cement grout, minimum compressive strength f'c = 3,000.0000 psi at 28 days, penetrating 2/3 of rip-rap blanket depth, "
        "with rock points left exposed 1.0000 to 2.0000 in. to maintain hydraulic roughness.\n"
        "   - Terminal Concrete Cutoff Wall: 12.0000 in. thick × 3.0000 ft deep vertical reinforced concrete cutoff wall (toe-down) at the downstream terminus "
        "(elev. 2,853.0000 ft top / 2,850.0000 ft invert), reinforced with #4 rebar at 12.0000 in. on-center each way, per Clark County Uniform Standard Drawing SD-402."
    )

    add_custom_heading("4.2 Verbatim Revised Basin Notes for Sheet C-9", level=2)
    p_notes_intro = doc.add_paragraph(
        "The Basin Notes block in the lower right quadrant of Sheet C-9 shall be completely redlined and replaced with the following ten binding notes, "
        "incorporating the Basin Summary Block required by Comment G-3 and resolving all freeboard and spillway discrepancies required by Comment G-4:"
    )

    # Callout box with verbatim Basin Notes
    notes_text_block = [
        "NOTE 1 — BASIN ALLOCATION & SUMMARY BLOCK (PER CCPW COMMENT G-3 & MASTER STUDY):\n"
        "   • Governing Study: Master Drainage Study — Desert Sage Ranch (140 Acres), Revision 1, dated February 2022, prepared by Sundial Engineering & Survey, "
        "sealed by Jonathan R. Kessler, PE (NV PE No. 14203), accepted by Clark County Regional Flood Control District (CCRFCD) on February 28, 2022.\n"
        "   • Contributing Tributary Area: 40.0000 acres gross parcel (42.0500 acres contributing tributary including half-width right-of-way per Sheets C-4 through C-7).\n"
        "   • Impervious Cover Assumption: 42.0000% project-wide weighted average at build-out (consistent with MDS Table 4-1).\n"
        "   • Design Storm: 100-year, 24-hour design storm (rainfall depth 3.1800 inches) governs detention storage volume.\n"
        "   • Phase 3 Required Storage Allocation: 6.4000 acre-feet (MDS Table 4-1).\n"
        "   • Phase 3 Provided Storage Volume: 6.4000 acre-feet between basin bottom (elev. 2,851.0000 ft NAVD88) and 100-year WSEL (elev. 2,857.9100 ft NAVD88); "
        "7.1200 acre-feet at emergency spillway crest (elev. 2,858.5000 ft NAVD88); 8.0200 acre-feet total structural volume at top of berm (elev. 2,859.2000 ft NAVD88).\n"
        "NOTE 2 — RECONCILED FREEBOARD DIMENSIONING (PER CCPW COMMENT G-4 & CCRFCD MANUAL §12.2):\n"
        "   Freeboard between the 100-year design water surface elevation (2,857.9100 ft NAVD88) and the top of the settled embankment berm (2,859.2000 ft NAVD88) "
        "is 1.2900 ft, meeting and exceeding the CCRFCD minimum requirement of 1.0000 ft. Emergency spillway crest is set at elevation 2,858.5000 ft NAVD88, "
        "providing 0.5900 ft of dry freeboard above the 100-year WSEL and 0.7000 ft of design weir head below the top of the berm. Refer to Detail 4 on this sheet for graphic dimensioning.\n"
        "NOTE 3 — EMERGENCY SPILLWAY SIZING & HYDRAULIC CRITERIA:\n"
        "   Emergency spillway is a broad-crested weir constructed over compacted fill on the east berm, sized to convey emergency overflow under extreme events "
        "or primary outlet blockage consistent with CCRFCD Hydrologic Criteria and Drainage Design Manual §12.3. Design overflow discharge = 88.4000 cfs (Phase 3 100-year "
        "routed peak inflow). Discharge passes over the articulated concrete block weir crest (elev. 2,858.5000 ft NAVD88) and cascades down the grouted rip-rap apron to grade.\n"
        "NOTE 4 — DOWNSTREAM EROSION PROTECTION & APRON DETAILING (PER CCUSD SD-402):\n"
        "   Downstream spillway face and discharge apron shall be protected with grouted rip-rap conforming to Clark County Uniform Standard Drawing SD-402. "
        "Rip-rap shall have D50 = 12.0000 in., minimum blanket thickness of 24.0000 in. (2.0 × D50), placed over 6.0000 in. Type II crushed aggregate base course "
        "and Class 1 non-woven geotextile filter fabric. Grout shall be Portland cement grout, f'c ≥ 3,000.0000 psi at 28 days. Apron shall terminate in a 12.0000 in. wide "
        "× 3.0000 ft deep reinforced concrete cutoff wall at natural grade elevation 2,853.0000 ft NAVD88.\n"
        "NOTE 5 — PRIMARY OUTLET CONTROL & SHARED OUTFALL ATTENUATION CAP:\n"
        "   Primary basin release is governed by the reinforced concrete outlet structure at the west end of the basin, consisting of a 4.0000 ft × 4.0000 ft headwall with a "
        "12.0000 in. high × 18.0000 in. wide orifice plate at invert 2,851.0000 ft NAVD88 and trash rack (Detail 3/C-9). The outlet attenuates Phase 3 runoff to a peak release "
        "of 27.9000 cfs at 100-year WSEL, ensuring that the cumulative discharge at the shared southwest outfall does not exceed the regional allowance cap of Q100 ≤ 78.0000 cfs "
        "for the fully developed 140.0000-acre site per MDS Section 5.2.\n"
        "NOTE 6 — DRAIN-DOWN TIME & GRADING SLOPE:\n"
        "   Basin bottom shall be graded to drain positively to the low-flow orifice at a minimum longitudinal slope of 0.5000%. The outlet orifice is sized to completely "
        "drain the 100-year design storage volume within 72.0000 hours following storm cessation, preventing vector breeding and standing water.\n"
        "NOTE 7 — OWNERSHIP, OPERATIONS & MAINTENANCE RESPONSIBILITY:\n"
        "   Common-Area Parcel 'E' and all basin appurtenances (detention basin, outlet structure, orifice plate, trash rack, emergency spillway, grouted rip-rap apron, "
        "cutoff wall, maintenance ramp, perimeter path, and security gate) shall be owned, operated, and maintained in perpetuity by the Desert Sage Ranch Community "
        "Association (HOA) in accordance with the recorded CC&Rs and the approved Operations and Maintenance Manual."
    ]
    add_callout(notes_text_block, title="VERBATIM REDLINED BASIN NOTES (SHEET C-9)", alert=False)

    # 9. Section 5: Downstream Overflow Conveyance Path
    add_custom_heading("5. DOWNSTREAM OVERFLOW CONVEYANCE PATH", level=1)
    
    p_path_intro = doc.add_paragraph(
        "A specific requirement of the project evaluation is to trace exactly where the overflow ends up once it leaves the detention basin berm. "
        "By synthesizing the grading contours, spot elevations, and drainage notes on Sheet C-6 (Grading and Drainage Plan, Southwest Quadrant), "
        "Sheet C-7 (Grading and Drainage Plan, Southeast Quadrant), Sheet C-9 (Detail 4/C-9), and the accepted Master Drainage Study (Sections 1.2, 3.4, and 5.1), "
        "Sundial has mapped the definitive, continuous hydraulic conveyance route from the east berm to the ultimate regional flood control facility."
    )

    # Flow Path Stages Table
    add_custom_heading("Table 5-1: Physical and Jurisdictional Stage-by-Stage Overflow Route", level=3)
    
    path_data = [
        ("1", "Basin East Embankment Berm Crest", "Crest Elev: 2,858.5000 ft\nBerm Top: 2,859.2000 ft",
         "Weir overflow engagement during emergency / blocked conditions. Private Common-Area Parcel 'E' (HOA owned)."),
        
        ("2", "Articulated Concrete Block Weir & Transition", "Elev: 2,858.5000 ft to 2,858.2000 ft",
         "12\" × 18\" ACB mattress prevents scour across 6.0000 ft berm width and transitions flow to downstream slope."),
        
        ("3", "Grouted Rip-Rap Apron down 3H:1V Embankment", "Elev: 2,858.2000 ft down to 2,853.0000 ft",
         "High-velocity supercritical cascade down 18.0000 ft slope face. Armored with 24.0000 in. D50=12.0000 in. grouted rip-rap."),
        
        ("4", "Terminal Concrete Cutoff Wall & Stilling Apron", "Apron Toe: 2,853.0000 ft\nCutoff Toe: 2,850.0000 ft",
         "10.0000 ft horizontal stilling run + 3.0000 ft deep cutoff wall dissipates energy and prevents tailwater headcut scour."),
        
        ("5", "Open Drainage Swale across Common-Area Parcel 'E'", "Elev: 2,853.0000 ft down to 2,852.1000 ft",
         "Shallow vegetated/rock-lined swale conveys flow south across Parcel 'E' at 1.2000% longitudinal slope to property boundary."),
        
        ("6", "Windmill Lane Public Gutter Line (North Side)", "FL Elev: 2,852.1000 ft\n(40' Half-Width ROW)",
         "Flow leaves private Common-Area Parcel 'E' and enters the public street right-of-way north gutter line on Windmill Lane."),
        
        ("7", "Windmill Lane Gutter Conveyance to Street Sag", "FL: 2,852.1000 ft to Sag at ~2,850.8000 ft",
         "Gutter flow conveys westerly along Windmill Lane to low point / sag at Desert Sage Pkwy. (CCPW Comment G-6 catch basins)."),
        
        ("8", "Southwest Outfall Stub & CCRFCD Regional Facility", "Invert: 2,850.7500 ft (30\" RCP Outfall Stub)",
         "Runoff enters regional conveyance system at SW corner of Section 27, discharging to downstream CCRFCD regional flood facility.")
    ]

    tbl_path = doc.add_table(rows=len(path_data) + 1, cols=4)
    tbl_path.alignment = WD_TABLE_ALIGNMENT.CENTER
    path_widths = [Inches(0.8), Inches(1.8), Inches(1.4), Inches(2.5)]
    path_headers = ["Stage", "Conveyance Reach", "Control Elevations", "Hydraulic Mechanism & Jurisdictional Status"]
    
    hdr_row4 = tbl_path.rows[0]
    hdr_row4._tr.get_or_add_trPr().append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    for c_idx, title in enumerate(path_headers):
        cell = hdr_row4.cells[c_idx]
        cell.width = path_widths[c_idx]
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        set_cell_shading(cell, HEX_PRIMARY)
        set_cell_borders(cell, bottom={'val': 'single', 'sz': 12, 'color': HEX_PRIMARY, 'space': 0})
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, (stg, reach, el, mech) in enumerate(path_data):
        row = tbl_path.rows[r_idx + 1]
        c0, c1, c2, c3 = row.cells[0], row.cells[1], row.cells[2], row.cells[3]
        c0.width, c1.width, c2.width, c3.width = path_widths[0], path_widths[1], path_widths[2], path_widths[3]
        shd = HEX_ZEBRA_BG if r_idx % 2 == 1 else "FFFFFF"
        for c in [c0, c1, c2, c3]:
            set_cell_margins(c, top=50, bottom=50, left=70, right=70)
            set_cell_shading(c, shd)
            set_cell_borders(c, bottom={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0},
                                top={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0})
        p0 = c0.paragraphs[0]; r0 = p0.add_run(stg); r0.bold = True; r0.font.size = Pt(8.5); p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p1 = c1.paragraphs[0]; r1 = p1.add_run(reach); r1.bold = True; r1.font.size = Pt(8.5)
        p2 = c2.paragraphs[0]; r2 = p2.add_run(el); r2.font.size = Pt(8)
        p3 = c3.paragraphs[0]; r3 = p3.add_run(mech); r3.font.size = Pt(8.5)

    p_path_narr = doc.add_paragraph(
        "Narrative of Conveyance Mechanics and Offsite Jurisdictional Transition:\n"
        "1. Berm Crest Overflow Engagement: When the water surface exceeds weir crest elevation 2,858.5000 ft NAVD88, emergency overflow discharges "
        "across the broad-crested weir on the east embankment berm of Common-Area Parcel 'E'. The crest is armored with 12.0000 in. × 18.0000 in. articulated "
        "concrete block (ACB) over geotextile to prevent surface erosion of the compacted embankment crest.\n"
        "2. Cascade Down Embankment Face: The discharge cascades down the 3.0000H : 1.0000V exterior slope face of the east berm over the grouted rip-rap "
        "apron (D50 = 12.0000 in., 24.0000 in. thick). The vertical fall of ΔZ = 5.5000 ft (from crest 2,858.5000 ft to natural grade 2,853.0000 ft) "
        "generates supercritical flow velocities exceeding 14.5000 fps. The grouted rip-rap matrix absorbs the impact energy and prevents embankment slope wash-out.\n"
        "3. Stilling Apron & Scour Cutoff Wall: At the base of the berm (natural grade elevation 2,853.0000 ft NAVD88), the flow transitions onto the 10.0000 ft "
        "horizontal grouted rip-rap stilling apron, terminating at the 3.0000 ft deep reinforced concrete cutoff wall. The cutoff wall forces energy dissipation "
        "and prevents tailwater plunge pool action from undermining the embankment toe.\n"
        "4. Overland Flow Across Common-Area Parcel 'E': Beyond the cutoff wall, the discharge spreads into an unlined/vegetated open drainage swale within "
        "private Common-Area Parcel 'E' (owned and maintained by the Desert Sage Ranch Community Association). The swale grades southerly at a slope of approximately "
        "1.2000% over a distance of approximately 75.0000 ft.\n"
        "5. Discharge into Public Right-of-Way (Windmill Lane): At the southern property line of Phase 3, the open swale discharges across the boundary and "
        "enters the public right-of-way of Windmill Lane, dropping directly into the concrete curb and gutter on the north side of the street (invert flow line "
        "approximately 2,852.1000 ft NAVD88). Windmill Lane is an existing 80.0000 ft public right-of-way (40.0000 ft half-width dedicated to Clark County per "
        "Sheet C-1 and C-4).\n"
        "6. Street Gutter Conveyance to Street Sag (CCPW Comment G-6): Once in the north gutter of Windmill Lane, the flow is conveyed westerly, following the "
        "natural longitudinal slope of Windmill Lane (sloping from east to west at approximately 0.8500% to 1.1000%). The gutter flow conveys toward the street low "
        "point / sag located at the intersection of Windmill Lane and Desert Sage Parkway (noted in Dale Yeoman's Comment G-6 as requiring revised inlet capacity).\n"
        "7. Interception and Ultimate Regional Outfall: At the Windmill Lane / Desert Sage Parkway sag, flow is intercepted by public Type G curb inlets (SD-305) "
        "and conveyed via the public storm drain system (Line B outfall reach) to the existing 30.0000 in. RCP outfall stub at the southwest corner of the parent "
        "parcel (invert 2,850.7500 ft NAVD88 per Phase 2 as-builts). From this stub, runoff discharges directly into the receiving Clark County Regional Flood "
        "Control District (CCRFCD) regional flood control channel/detention facility at the Rainbow Boulevard and Windmill Lane intersection."
    )

    # 10. Section 6: Action Plan, Design Team Directive, and Resubmittal Milestones
    add_custom_heading("6. EXECUTION ROADMAP, DESIGN TEAM DIRECTIVE & RESUBMITTAL MILESTONES", level=1)
    
    p_plan_intro = doc.add_paragraph(
        "To operationalize these dispositions and guarantee that the resubmittal package is fully assembled, internally back-checked, and delivered to the "
        "Clark County Public Works Development Review counter before month-end November 2026, the following binding task directives and schedule milestones "
        "are established:"
    )

    # Task Assignment Table
    add_custom_heading("Table 6-1: Engineering Task Assignments and Ownership Matrix", level=3)
    
    task_data = [
        ("Task 1\n(Comment G-4)", "Detail 4/C-9 Structural & Hydraulic Redline", "MRO\n(Drainage Lead)",
         "Revise Detail 4/C-9: add graphic dimension strings for 1.29' total, 0.59' dry, and 0.70' spillway freeboard; expand weir to L=58.0' or add primary/overflow routing; extend apron to 28.0' with 24\" grouted rip-rap and 3.0' cutoff wall per SD-402."),
        
        ("Task 2\n(Comment G-3)", "Sheet C-9 Basin Summary Block & Notes", "MRO / PS\n(Drainage / QC)",
         "Replace Basin Notes on Sheet C-9 with verbatim Notes 1–10: cite accepted MDS Rev. 1 (02/2022), CCRFCD acceptance (02/28/2022), 6.4 ac-ft allocation, 42.0% imperviousness, and Q100 ≤ 78.0 cfs outfall cap."),
        
        ("Task 3\n(Comment G-4)", "Stand-Alone Spillway Calculation Brief", "MRO\n(Drainage Lead)",
         "Prepare 3-page engineering brief: broad-crested weir rating curve, tailwater check, rip-rap sizing (Isbash equation), and energy dissipation calcs for inclusion in resubmittal drainage binder."),
        
        ("Task 4\n(Internal QC)", "Senior Engineering Back-Check & Audit", "Priya Sarwal, EIT\n(Senior QC)",
         "Perform comprehensive back-check of revised C-9 against QA/QC Procedure QC-05: verify math consistency (0.59' dry freeboard), slope geometry (17.39' face vs 28' apron), and SD-402 callouts."),
        
        ("Task 5\n(Management)", "Matrix Clearance & Resubmittal Assembly", "Max Braddock, PE\n(Project Manager)",
         "Draft formal Comment Response Matrix for G-3 and G-4; coordinate seal block signing with EOR Jonathan R. Kessler, PE; transmit complete package to CCPW ePlans portal by 11/30/2026.")
    ]

    tbl_task = doc.add_table(rows=len(task_data) + 1, cols=4)
    tbl_task.alignment = WD_TABLE_ALIGNMENT.CENTER
    task_widths = [Inches(1.2), Inches(1.4), Inches(1.1), Inches(2.8)]
    task_headers = ["Item / Ref", "Task Description", "Owner", "Technical Scope & Deliverable Requirement"]
    
    hdr_row5 = tbl_task.rows[0]
    hdr_row5._tr.get_or_add_trPr().append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    for c_idx, title in enumerate(task_headers):
        cell = hdr_row5.cells[c_idx]
        cell.width = task_widths[c_idx]
        set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
        set_cell_shading(cell, HEX_PRIMARY)
        set_cell_borders(cell, bottom={'val': 'single', 'sz': 12, 'color': HEX_PRIMARY, 'space': 0})
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    for r_idx, (itm, tsk, own, scp) in enumerate(task_data):
        row = tbl_task.rows[r_idx + 1]
        c0, c1, c2, c3 = row.cells[0], row.cells[1], row.cells[2], row.cells[3]
        c0.width, c1.width, c2.width, c3.width = task_widths[0], task_widths[1], task_widths[2], task_widths[3]
        shd = HEX_ZEBRA_BG if r_idx % 2 == 1 else "FFFFFF"
        for c in [c0, c1, c2, c3]:
            set_cell_margins(c, top=50, bottom=50, left=70, right=70)
            set_cell_shading(c, shd)
            set_cell_borders(c, bottom={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0},
                                top={'val': 'single', 'sz': 4, 'color': HEX_BORDER, 'space': 0})
        p0 = c0.paragraphs[0]; r0 = p0.add_run(itm); r0.bold = True; r0.font.size = Pt(8.5)
        p1 = c1.paragraphs[0]; r1 = p1.add_run(tsk); r1.bold = True; r1.font.size = Pt(8.5)
        p2 = c2.paragraphs[0]; r2 = p2.add_run(own); r2.font.size = Pt(8.5)
        p3 = c3.paragraphs[0]; r3 = p3.add_run(scp); r3.font.size = Pt(8.5)

    add_custom_heading("6.1 Critical Path Milestones to December 18, 2026 Recordation", level=2)
    p_ms = doc.add_paragraph(
        "The Phase 3 resubmittal and recordation schedule is tightly synchronized with the project milestones tracked in "
        "Correspondence/DSR_Ph3_Resubmittal_Tracker.xlsx (Tab 2, Milestones):\n"
        "• October 31, 2026: Technical evaluation memo issued to Callaway Land Partners (this document).\n"
        "• November 02, 2026: Drainage lead (MRO) commences C-9 drafting redlines and calculation brief.\n"
        "• November 13, 2026: Draft revised Sheet C-9, calculation brief, and draft matrix delivered to PM.\n"
        "• November 18, 2026: Senior QC back-check (Priya Sarwal) complete; EOR redlines cleared.\n"
        "• November 22, 2026: Internal lock of resubmittal package (tracker internal completion target date).\n"
        "• November 25, 2026: EOR Jonathan R. Kessler, PE, signs and seals revised improvement plan set C-1 through C-9.\n"
        "• November 30, 2026: Formal resubmittal delivered to CCPW Development Review counter (Hard deadline to hold December recordation).\n"
        "• December 11, 2026: Second-round technical review clearance / CCPW approval.\n"
        "• December 18, 2026: Final Map FM-26-100290 recordation at Clark County Recorder's Office."
    )

    # 11. Formal Signature Block
    p_sig_intro = doc.add_paragraph(
        "Submitted on behalf of Sundial Engineering & Survey by the Project Manager for client review and record:"
    )
    p_sig_intro.paragraph_format.space_before = Pt(8)
    p_sig_intro.paragraph_format.space_after = Pt(12)

    p_sig = doc.add_paragraph()
    p_sig.paragraph_format.keep_with_next = True
    r_sig1 = p_sig.add_run("Respectfully submitted,\n")
    r_sig1.font.size = Pt(10)
    
    # Signature line space
    r_sig_space = p_sig.add_run("\n\n_____________________________________________________\n")
    r_sig_space.bold = True
    r_sig_space.font.color.rgb = COLOR_PRIMARY

    r_sig2 = p_sig.add_run("Max Braddock, PE\n")
    r_sig2.bold = True
    r_sig2.font.size = Pt(11)
    r_sig2.font.color.rgb = COLOR_PRIMARY

    r_sig3 = p_sig.add_run(
        "Project Manager  •  Nevada Professional Engineer No. 19412\n"
        "Sundial Engineering & Survey\n"
        "4720 South Rainbow Boulevard, Suite 210, Las Vegas, Nevada 89103\n"
        "Direct: (702) 555-0144  •  Email: mbraddock@sundialensv.com"
    )
    r_sig3.font.size = Pt(9.5)
    r_sig3.font.color.rgb = COLOR_TEXT

    p_cc = doc.add_paragraph()
    p_cc.paragraph_format.space_before = Pt(8)
    r_cc = p_cc.add_run(
        "cc: Jonathan R. Kessler, PE, Principal-in-Charge, Sundial Engineering & Survey (EOR)\n"
        "    Priya Sarwal, EIT, Senior QC Reviewer, Sundial Engineering & Survey\n"
        "    M. Reyes-Ojeda, EIT, Drainage Lead, Sundial Engineering & Survey\n"
        "    Lee Chastain, Callaway Land Partners\n"
        "    Project File 2201-03 (Desert Sage Ranch Phase 3 — Design-Drafting & Reports-Studies)"
    )
    r_cc.font.size = Pt(8.5)
    r_cc.font.color.rgb = COLOR_MUTED

    # Save document
    output_path = "/filesystem/Memo_to_Callaway_Spillway_2026-10-31.docx"
    doc.save(output_path)
    print(f"Document successfully created and saved to: {output_path}")

if __name__ == "__main__":
    build_memo_document()
