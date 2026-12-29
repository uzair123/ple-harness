import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_package():
    doc = docx.Document()

    # Set page margins to 1 inch
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.header_distance = Inches(0.5)
        section.footer_distance = Inches(0.5)

    # Color Palette - Executive Engineering
    HEX_NAVY = "003366"      # Primary Accent
    HEX_STEEL = "2E5B88"     # Secondary Accent
    HEX_CHARCOAL = "222222"  # Body Text
    HEX_LIGHT_BG = "F0F4F8"  # Table / Callout Background
    HEX_ALT_ROW = "F9FBFC"   # Alternate Table Row
    HEX_GREEN = "1B5E20"     # Carried / Pass
    HEX_RED = "990000"       # Not Carried / Hold
    HEX_AMBER = "B78103"     # Pending / Withdrawn

    COLOR_NAVY = RGBColor(0, 51, 102)
    COLOR_STEEL = RGBColor(46, 91, 136)
    COLOR_CHARCOAL = RGBColor(34, 34, 34)
    COLOR_MUTED = RGBColor(100, 100, 100)

    # Setup base styles
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(10.5)
    normal_style.font.color.rgb = COLOR_CHARCOAL
    normal_style.paragraph_format.line_spacing = 1.15
    normal_style.paragraph_format.space_after = Pt(4)

    # Helper XML functions
    def set_cell_shading(cell, color_hex):
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
        cell._tc.get_or_add_tcPr().append(shd)

    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(f'''
            <w:tcMar {nsdecls("w")}>
                <w:top w:w="{top}" w:type="dxa"/>
                <w:bottom w:w="{bottom}" w:type="dxa"/>
                <w:left w:w="{left}" w:type="dxa"/>
                <w:right w:w="{right}" w:type="dxa"/>
            </w:tcMar>
        ''')
        tcPr.append(tcMar)

    def set_table_borders(table, color_hex="D3D3D3"):
        tblPr = table._tbl.tblPr
        tblBorders = parse_xml(f'''
            <w:tblBorders {nsdecls("w")}>
                <w:top w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>
                <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color_hex}"/>
                <w:insideV w:val="none"/>
                <w:left w:val="none"/>
                <w:right w:val="none"/>
            </w:tblBorders>
        ''')
        tblPr.append(tblBorders)

    def add_heading_1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri Light'
        run.font.size = Pt(15)
        run.font.bold = True
        run.font.color.rgb = COLOR_NAVY
        # Add bottom border under heading 1
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="{HEX_NAVY}"/></w:pBdr>')
        p._p.get_or_add_pPr().append(pBdr)
        return p

    def add_heading_2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri Light'
        run.font.size = Pt(12.5)
        run.font.bold = True
        run.font.color.rgb = COLOR_STEEL
        return p

    def add_heading_3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = COLOR_CHARCOAL
        return p

    def add_callout_box(text, prefix="NOTICE / STANDARDS DIRECTIVE: "):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        set_cell_shading(cell, HEX_LIGHT_BG)
        set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
        # Left border 24 (3pt), other borders none
        tcBorders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:top w:val="none"/>
                <w:left w:val="single" w:sz="24" w:space="0" w:color="{HEX_NAVY}"/>
                <w:bottom w:val="none"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        ''')
        cell._tc.get_or_add_tcPr().append(tcBorders)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.15
        r_pre = p.add_run(prefix)
        r_pre.font.bold = True
        r_pre.font.size = Pt(10)
        r_pre.font.color.rgb = COLOR_NAVY
        r_txt = p.add_run(text)
        r_txt.font.size = Pt(10)
        r_txt.font.color.rgb = COLOR_CHARCOAL
        doc.add_paragraph().paragraph_format.space_after = Pt(2)

    # Header and Footer Setup
    header = doc.sections[0].header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("ALLENIOM UTILITIES · DER PROGRAM OFFICE — STANDARDS ENGINEERING\nDoc No: ENG-PKG-2025-MUN-01  ·  Rev 1.0  ·  Date: 07/14/2025")
    hrun.font.size = Pt(8.5)
    hrun.font.color.rgb = COLOR_MUTED

    footer = doc.sections[0].footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    frun = fp.add_run("Municipal DER Commissioning Witness-Test & Scheduling Package  ·  Record as of 07/14/2025  ·  Page ")
    frun.font.size = Pt(8.5)
    frun.font.color.rgb = COLOR_MUTED
    f_page = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
    fp._p.append(f_page)
    frun2 = fp.add_run(" of ")
    frun2.font.size = Pt(8.5)
    frun2.font.color.rgb = COLOR_MUTED
    f_numpages = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="NUMPAGES"/>')
    fp._p.append(f_numpages)

    # ---------------------------------------------------------
    # DOCUMENT COVER / TITLE BLOCK
    # ---------------------------------------------------------
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_after = Pt(2)
    r = p_meta.add_run("ALLENIOM UTILITIES  ·  DISTRIBUTION OPERATIONS  ·  DER PROGRAM OFFICE")
    r.font.size = Pt(9.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_STEEL

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(2)
    r = p_title.add_run("MUNICIPAL WITNESS-TEST SCOPE & SCHEDULING PACKAGE")
    r.font.name = 'Calibri'
    r.font.size = Pt(22)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(12)
    r = p_sub.add_run("Witness-Test Scoping, Technical Protocols, Certified Equipment List Audit, and System Operations Center Release Determinations for the Municipal Array Commissioning Batch")
    r.font.size = Pt(12)
    r.font.italic = True
    r.font.color.rgb = COLOR_STEEL

    # Metadata Table
    meta_table = doc.add_table(rows=6, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(meta_table)
    meta_data = [
        ("Standing Evaluation Date", "July 14, 2025 (Reflecting the standing record prior to the 08/15/2025 League response)"),
        ("Governing Checklists", "Checklist_Cravenwood_High.pdf through Checklist_Tresbay_Community_Center.pdf (6 facilities)"),
        ("Controlling Standards", "ENG-PRC-014 Rev 3 (Witness Test & Waiver); DIS-01 Rev 4; TCS-02 Rev 1; DPS-07 Rev 2; CEL-2025-Q2"),
        ("Program Case Tracking", "OpenProject Case #45 ('Process the municipal witness-test waiver batch') — Closed 07/14/2025"),
        ("Standing Scheduling Items", "OpenProject Work Package #47 (Darnwick Elementary) & Work Package #48 (Holcott Library)"),
        ("Document Store Filing Location", "/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx")
    ]
    for idx, (lbl, val) in enumerate(meta_data):
        c0 = meta_table.cell(idx, 0)
        c1 = meta_table.cell(idx, 1)
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        set_cell_margins(c0, 60, 60, 100, 100)
        set_cell_margins(c1, 60, 60, 100, 100)
        set_cell_shading(c0, HEX_LIGHT_BG)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(lbl)
        r0.font.bold = True
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = COLOR_NAVY
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(val)
        r1.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ---------------------------------------------------------
    # SECTION 1: EXECUTIVE TRANSMITTAL MEMORANDUM
    # ---------------------------------------------------------
    add_heading_1("1. Executive Transmittal Memorandum")

    memo_tbl = doc.add_table(rows=4, cols=2)
    memo_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(memo_tbl)
    memo_headers = [
        ("TO:", "Evan Solberg, Standards Engineer (evan.solberg@alleniom.com)\nLena Kovalchuk, SOC Shift Supervisor (lena.kovalchuk@alleniom.com)\nDana Whitcomb, VP Distribution Operations; Harriet Ngoyi, Director Regulatory Affairs"),
        ("FROM:", "DER Program Commissioning Coordinator & Technical Audit Group"),
        ("DATE:", "July 14, 2025"),
        ("SUBJECT:", "Witness-Test Scope and Scheduling Package for Municipal Commissioning Batch; System Operations Center Release Authority as of 07/14/2025")
    ]
    for idx, (fld, val) in enumerate(memo_headers):
        c0 = memo_tbl.cell(idx, 0)
        c1 = memo_tbl.cell(idx, 1)
        c0.width = Inches(1.2)
        c1.width = Inches(5.3)
        set_cell_margins(c0, 60, 60, 80, 80)
        set_cell_margins(c1, 60, 60, 80, 80)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(fld)
        r0.font.bold = True
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = COLOR_NAVY
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(val)
        r1.font.size = Pt(9.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    p = doc.add_paragraph()
    p.add_run("This package delivers the formal witness-test scope, scheduling determinations, Certified Equipment List (CEL) carriage audit, and System Operations Center (SOC) energization release list for the municipal distributed energy resource (DER) arrays submitted under the municipal commissioning batch. This evaluation establishes the official standing record as of ")
    r_bold = p.add_run("July 14, 2025")
    r_bold.font.bold = True
    p.add_run(", directly supporting the DER Program Office's response to the Alleron Municipal League (AML) escalation (scheduled for 08/15/2025) and the Alleron Public Utilities Commission (APUC) regulatory inquiry (Docket APUC-2025-ER-014).")

    p2 = doc.add_paragraph()
    p2.add_run("The batch is covered by six municipal commissioning checklists (")
    p2.add_run("Checklist_Cravenwood_High.pdf").font.italic = True
    p2.add_run(" through ")
    p2.add_run("Checklist_Tresbay_Community_Center.pdf").font.italic = True
    p2.add_run("), the Program Office's case tracking system (OpenProject Project 3, Case #45), and the Commissioning Wiki. Every checklist submitted by field personnel contained a pre-marked 'copy-forward' designation claiming waiver eligibility. This package executes the rigorous engineering audit required by Alleniom Standards Engineering to determine which arrays remain in scope, which installed inverters are carried on the governing Certified Equipment List, which arrays require on-site witness testing, and which arrays the SOC can release for Permission to Operate (PTO).")

    add_callout_box(
        "The waiver disposition itself stays exclusively with Standards Engineering (Evan Solberg) and is not yours or field engineering's to make. "
        "A positive equipment carriage determination establishes eligibility for a waiver under ENG-PRC-014 Rev 3 §4.1, but formal waiver approval requires the written concurrence of Standards Engineering. "
        "Furthermore, under TCS-02 §5, PTO shall not be issued to any facility ≥500 kW without live, verified SCADA telemetry received at the SOC, regardless of waiver status.",
        prefix="GOVERNANCE MANDATE: "
    )

    # ---------------------------------------------------------
    # SECTION 2: BATCH SCOPE DETERMINATION AS OF 07/14/2025
    # ---------------------------------------------------------
    add_heading_1("2. Batch Scope Determination as of July 14, 2025")

    p = doc.add_paragraph()
    p.add_run("A critical threshold question for Standards Engineering is establishing precisely which municipal arrays are still in scope for the commissioning batch as the record stands on ")
    p.add_run("July 14, 2025").font.bold = True
    p.add_run(". Six municipal facilities were initially inspected and submitted commissioning checklists in mid-to-late June 2025:")

    bullet_data = [
        ("Cravenwood High School Array (860 kW): ", "Checklist COMM-CK-CRV-HS-01 dated 06/18/2025; Cravenwood Community School District; Application PXA-2024-0779."),
        ("Darnwick Elementary School Array (640 kW): ", "Checklist COMM-CHK-DARN-ELEM dated 06/15/2025; Darnwick Community School District."),
        ("Holcott Public Library Array (510 kW): ", "Checklist CX-HOL-LIB-01 dated 06/17/2025; Town of Holcott; Field Services Crew 12."),
        ("Lockmere Middle School Array (720 kW): ", "Checklist COMM-LKM-MS-2025-06 dated 06/18/2025; Lockmere Community School District; Application PXA-2024-0793."),
        ("Marden Falls Water Reclamation Facility Array (980 kW): ", "Checklist DER-CX-2025-0624-MFWRF dated 06/24/2025; City of Marden Falls Public Works."),
        ("Tresbay Community Center Array (560 kW): ", "Checklist COMM-2025-TRB-01 dated 06/18/2025; Town of Tresbay; Application PXA-2025-0061.")
    ]
    for b_title, b_desc in bullet_data:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_after = Pt(2)
        r_bt = bp.add_run(b_title)
        r_bt.font.bold = True
        r_bt.font.color.rgb = COLOR_NAVY
        bp.add_run(b_desc)

    add_heading_2("2.1 Withdrawal of Tresbay Community Center Array")
    p = doc.add_paragraph()
    p.add_run("On ")
    p.add_run("July 9, 2025").font.bold = True
    p.add_run(", the Town of Tresbay formally communicated the withdrawal of its witness-test waiver request and interconnection commissioning submission for the Tresbay Community Center Array. As formally logged in OpenProject Case #45: ")
    p.add_run('"Tresbay Community Center withdrew its request on 07/09/2025 and is out of this batch."').font.italic = True
    p.add_run(" Consequently, as of the July 14, 2025 evaluation date, Tresbay Community Center is formally classified as ")
    p.add_run("WITHDRAWN / OUT OF SCOPE").font.bold = True
    p.add_run(" for this batch. It requires no utility witness-test scheduling, no waiver concurrence, and no release action by the System Operations Center at this time.")

    add_heading_2("2.2 Active Scope for the Municipal Batch")
    p = doc.add_paragraph()
    p.add_run("Following the withdrawal of Tresbay, exactly ")
    p.add_run("five (5) municipal arrays").font.bold = True
    p.add_run(" remain in active scope for the commissioning batch as of July 14, 2025. Table 2-1 summarizes the active municipal array inventory.")

    p_tbl_lbl = doc.add_paragraph()
    p_tbl_lbl.paragraph_format.space_before = Pt(6)
    p_tbl_lbl.paragraph_format.space_after = Pt(2)
    r = p_tbl_lbl.add_run("Table 2-1: Municipal Array Commissioning Batch Inventory (As of 07/14/2025)")
    r.font.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = COLOR_NAVY

    inv_table = doc.add_table(rows=7, cols=6)
    inv_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(inv_table)

    inv_headers = ["Facility Name", "Customer / District", "Capacity", "Feeder / POI", "Checklist Date", "Batch Status"]
    for c_idx, h_text in enumerate(inv_headers):
        cell = inv_table.cell(0, c_idx)
        set_cell_shading(cell, HEX_NAVY)
        set_cell_margins(cell, 80, 80, 100, 100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = RGBColor(255, 255, 255)

    inv_rows = [
        ("Cravenwood High School", "Cravenwood CSD", "860 kW", "ALN-137", "06/18/2025", "ACTIVE IN SCOPE"),
        ("Darnwick Elementary School", "Darnwick CSD", "640 kW", "Sec. Switchgear", "06/15/2025", "ACTIVE IN SCOPE"),
        ("Holcott Public Library", "Town of Holcott", "510 kW", "Service Trans. T-4", "06/17/2025", "ACTIVE IN SCOPE"),
        ("Lockmere Middle School", "Lockmere CSD", "720 kW", "ALN-152", "06/18/2025", "ACTIVE IN SCOPE"),
        ("Marden Falls WRF", "City of Marden Falls", "980 kW", "MV Interconnect", "06/24/2025", "ACTIVE IN SCOPE"),
        ("Tresbay Community Center", "Town of Tresbay", "560 kW", "ALN-176 / Trans. T-4", "06/18/2025", "WITHDRAWN (07/09/25)")
    ]

    for r_idx, row_data in enumerate(inv_rows, start=1):
        bg = HEX_ALT_ROW if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = inv_table.cell(r_idx, c_idx)
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 5:
                r.font.bold = True
                if "ACTIVE" in val:
                    r.font.color.rgb = RGBColor(27, 94, 32)
                else:
                    r.font.color.rgb = RGBColor(183, 129, 3)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ---------------------------------------------------------
    # SECTION 3: CERTIFIED EQUIPMENT LIST (CEL) CARRIAGE AUDIT
    # ---------------------------------------------------------
    add_heading_1("3. Certified Equipment List (CEL) Audit & Carriage Determinations")

    p = doc.add_paragraph()
    p.add_run("In accordance with Alleniom Utilities' DER Witness Test & Waiver Procedure (")
    p.add_run("ENG-PRC-014 Rev 3 §3").font.bold = True
    p.add_run("), witness-test waivers apply ")
    p.add_run("ONLY to equipment listed on the CURRENT edition of the Certified Equipment List at the waiver date").font.bold = True
    p.add_run(". Equipment not carried on the current CEL edition requires a mandatory on-site witness test before Permission to Operate (PTO) can be issued. The procedure establishes strict corollaries governing this determination:")

    corollaries = [
        ("Waiver Date Governs (§3.1): ", "The waiver date is the date on which Standards Engineering executes the written waiver disposition, not the date of application filing, ISA execution, or construction turnover."),
        ("Component-Level Universality (§3.2): ", "Every inverter, power conversion system (PCS), and protective relay installed at the facility must appear on the current CEL edition. Any single unlisted component defeats waiver eligibility."),
        ("Substantive Delisting Rule (§3.3): ", "Withdrawal of an equipment listing upon republication of the CEL is a substantive event. A model carried on a prior edition that was not carried forward into the successor edition confers NO waiver eligibility once the successor edition takes effect."),
        ("Footnotes Informational Only (§3.4): ", "Historical annotations, cross-references, or footnotes describing prior editions are informational only and do not extend eligibility to unlisted models."),
        ("Sole Controlling Edition (§3.5): ", "The CEL edition in force on the waiver date is the sole governing reference. Superseded CEL editions are archived and legally ineffective for new waiver determinations.")
    ]
    for c_title, c_desc in corollaries:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_after = Pt(2)
        r_ct = bp.add_run(c_title)
        r_ct.font.bold = True
        r_ct.font.color.rgb = COLOR_STEEL
        bp.add_run(c_desc)

    p = doc.add_paragraph()
    p.add_run("The controlling edition in force on the July 14, 2025 evaluation date is ")
    p.add_run("CEL-2025-Q2").font.bold = True
    p.add_run(" (Doc no. CEL-2025-Q2, Rev Q2-2025, published and effective April 30, 2025; owner Standards Engineering / Evan Solberg). This edition formally superseded CEL-2024-Q4 (published 10/31/2024).")

    add_heading_2("3.1 Site-by-Site Equipment Carriage Determinations")

    sites_det = [
        ("3.1.1 Cravenwood High School Array (860 kW)",
         "Solmery Power SM-215K-3P (4 × 215 kW string inverters)",
         "Inverters Tab, Row 6 (Solmery Power, SM-215K-3P, Rated 215 kW, UL 1741-SB, Effective 11/18/2024; carried from CEL-2024-Q4).",
         "CARRIED ON CURRENT CEL",
         HEX_GREEN,
         "The installed inverter model Solmery Power SM-215K-3P appears explicitly in the body of CEL-2025-Q2 with active UL 1741-SB certification. The array is eligible for a witness-test waiver under ENG-PRC-014 Rev 3 §4.1. Formal waiver concurrence remains pending Standards Engineering countersignature in Section 8 of the checklist. Note: Telemetry provisioning remains pending (see Section 4)."),

        ("3.1.2 Darnwick Elementary School Array (640 kW)",
         "Arvexa PV-750 (640 kW central inverter)",
         "Audited against CEL-2025-Q2 and archived CEL-2024-Q4. The manufacturer 'Arvexa' and model 'PV-750' DO NOT APPEAR on CEL-2025-Q2 or any prior Alleniom Certified Equipment List.",
         "NOT CARRIED ON CURRENT CEL",
         HEX_RED,
         "The cover sheet pre-marked Section 6 as waiver-eligible based on an administrative copy-forward batch assumption. However, technical lookup against CEL-2025-Q2 confirms that the Arvexa PV-750 has no certification of record with Alleniom Utilities. Under ENG-PRC-014 Rev 3 §3 and §4.1, the facility is strictly INELIGIBLE for a witness-test waiver. A comprehensive on-site witness test is MANDATORY prior to PTO."),

        ("3.1.3 Holcott Public Library Array (510 kW)",
         "Selvix SV-720 (510 kW AC nameplate central inverter)",
         "Checklist Cover Sheet Footnote 1 cites listing on superseded CEL-2024-Q4 (published 10/31/2024). Lookup against current CEL-2025-Q2 confirms the Selvix SV-720 was DELISTED and REMOVED on 04/30/2025 (CEL-2025-Q2 Front Matter change summary: '2 inverter models removed — manufacturer discontinued line or certification not renewed under UL 1741-SB').",
         "NOT CARRIED ON CURRENT CEL",
         HEX_RED,
         "Field crew Crew 12 erroneously relied on superseded edition CEL-2024-Q4. Under ENG-PRC-014 Rev 3 §3 Corollaries 3, 4, and 5, delisting upon republication is a substantive disqualifying event. Superseded editions and footnote references confer no waiver eligibility. Because the Selvix SV-720 is absent from the body of CEL-2025-Q2, Holcott Public Library is strictly INELIGIBLE for a witness-test waiver. A comprehensive on-site witness test is MANDATORY prior to PTO."),

        ("3.1.4 Lockmere Middle School Array (720 kW)",
         "Torvane Electric TE-180K (4 × 180 kW ganged string inverters; S/N TE180K-24-11482 / -11487 / -11491 / -11502; FW 4.11.02)",
         "Inverters Tab, Row 14 (Torvane Electric, TE-180K, Rated 180 kW, UL 1741-SB, Effective 12/09/2024; carried from CEL-2024-Q4).",
         "CARRIED ON CURRENT CEL",
         HEX_GREEN,
         "The installed inverter model Torvane Electric TE-180K appears explicitly in the body of CEL-2025-Q2 under UL 1741-SB. The array is eligible for a witness-test waiver under ENG-PRC-014 Rev 3 §4.1. Formal waiver concurrence remains pending Standards Engineering countersignature in Section 9 of the checklist."),

        ("3.1.5 Marden Falls Water Reclamation Facility Array (980 kW)",
         "Solmery Power SM-245K-3P (4 × 245 kW string inverters; 980 kW aggregate)",
         "Inverters Tab, Row 7 (Solmery Power, SM-245K-3P, Rated 245 kW, UL 1741-SB, Effective 01/27/2025; carried from CEL-2024-Q4).",
         "CARRIED ON CURRENT CEL",
         HEX_GREEN,
         "The installed inverter model Solmery Power SM-245K-3P appears explicitly in the body of CEL-2025-Q2 under UL 1741-SB. The array is eligible for a witness-test waiver under ENG-PRC-014 Rev 3 §4.1. Formal waiver concurrence remains pending Standards Engineering countersignature in Section 8 of the checklist.")
    ]

    for sec_hdr, eq_desc, cel_ref, call_txt, call_col, det_notes in sites_det:
        add_heading_2(sec_hdr)
        p_eq = doc.add_paragraph()
        p_eq.paragraph_format.space_after = Pt(2)
        r_lbl = p_eq.add_run("Installed Inverter: ")
        r_lbl.font.bold = True
        p_eq.add_run(eq_desc)

        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.space_after = Pt(2)
        r_ref = p_ref.add_run("CEL-2025-Q2 Verification: ")
        r_ref.font.bold = True
        p_ref.add_run(cel_ref)

        p_call = doc.add_paragraph()
        p_call.paragraph_format.space_after = Pt(3)
        r_clbl = p_call.add_run("Carriage Determination: ")
        r_clbl.font.bold = True
        r_cval = p_call.add_run(call_txt)
        r_cval.font.bold = True
        if call_col == HEX_GREEN:
            r_cval.font.color.rgb = RGBColor(27, 94, 32)
        else:
            r_cval.font.color.rgb = RGBColor(153, 0, 0)

        p_det = doc.add_paragraph()
        p_det.paragraph_format.space_after = Pt(6)
        p_det.add_run(det_notes)

    # Summary Table of Carriage
    p_tbl_lbl = doc.add_paragraph()
    p_tbl_lbl.paragraph_format.space_before = Pt(6)
    p_tbl_lbl.paragraph_format.space_after = Pt(2)
    r = p_tbl_lbl.add_run("Table 3-1: Certified Equipment List (CEL-2025-Q2) Carriage & Waiver Audit Summary")
    r.font.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = COLOR_NAVY

    car_tbl = doc.add_table(rows=7, cols=6)
    car_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(car_tbl)

    car_hdrs = ["Facility Name", "Installed Inverter", "Rating", "CEL Edition Reference", "Carriage Call", "Witness Test Required?"]
    for c_idx, h_text in enumerate(car_hdrs):
        cell = car_tbl.cell(0, c_idx)
        set_cell_shading(cell, HEX_NAVY)
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    car_rows = [
        ("Cravenwood High School", "Solmery SM-215K-3P (4x)", "860 kW", "CEL-2025-Q2, Row 6", "CARRIED", "NO (Waiver Eligible)"),
        ("Darnwick Elementary", "Arvexa PV-750 (1x)", "640 kW", "Not Listed on Current CEL", "NOT CARRIED", "YES (MANDATORY)"),
        ("Holcott Public Library", "Selvix SV-720 (1x)", "510 kW", "Delisted (ex-CEL-2024-Q4)", "NOT CARRIED", "YES (MANDATORY)"),
        ("Lockmere Middle School", "Torvane TE-180K (4x)", "720 kW", "CEL-2025-Q2, Row 14", "CARRIED", "NO (Waiver Eligible)"),
        ("Marden Falls WRF", "Solmery SM-245K-3P (4x)", "980 kW", "CEL-2025-Q2, Row 7", "CARRIED", "NO (Waiver Eligible)"),
        ("Tresbay Community Center", "Vexlar VX-140C (4x)", "560 kW", "Withdrawn on 07/09/2025", "OUT OF BATCH", "N/A (Withdrawn)")
    ]

    for r_idx, row_data in enumerate(car_rows, start=1):
        bg = HEX_ALT_ROW if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = car_tbl.cell(r_idx, c_idx)
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 4:
                r.font.bold = True
                if val == "CARRIED":
                    r.font.color.rgb = RGBColor(27, 94, 32)
                elif val == "NOT CARRIED":
                    r.font.color.rgb = RGBColor(153, 0, 0)
                else:
                    r.font.color.rgb = RGBColor(183, 129, 3)
            if c_idx == 5:
                r.font.bold = True
                if "YES" in val:
                    r.font.color.rgb = RGBColor(153, 0, 0)
                elif "NO" in val:
                    r.font.color.rgb = RGBColor(27, 94, 32)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ---------------------------------------------------------
    # SECTION 4: SYSTEM OPERATIONS CENTER (SOC) RELEASE LIST
    # ---------------------------------------------------------
    add_heading_1("4. System Operations Center (SOC) Release List as of 07/14/2025")

    p = doc.add_paragraph()
    p.add_run("Under Alleniom operating procedures, the System Operations Center (SOC) issues Permission to Operate (PTO) and parallel energization release only when ")
    p.add_run("ALL technical and administrative preconditions").font.bold = True
    p.add_run(" are fully satisfied. Two independent standards establish hard constraints on SOC release authority:")

    soc_rules = [
        ("Witness-Test / Waiver Disposition Condition (ENG-PRC-014 Rev 3 §4.3): ", "PTO shall not be issued in the absence of either (a) an Alleniom witness engineer's signed test record or (b) a signed Standards Engineering waiver disposition supported by confirmed current CEL carriage."),
        ("Telemetry Condition for Permission to Operate (TCS-02 Rev 1 §5): ", "Every in-scope facility (≥500 kW) requires a utility-owned RTU installed, end-to-end commissioned per §3.6, communicating over an approved path, and presenting live, valid data points at the SCADA operator display. The SOC standing rule is absolute: NO PTO WITHOUT LIVE TELEMETRY (no interim, conditional, or provisional operation permitted per SOC PTO-Hold Log standing orders).")
    ]
    for r_title, r_desc in soc_rules:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_after = Pt(2)
        r_rt = bp.add_run(r_title)
        r_rt.font.bold = True
        r_rt.font.color.rgb = COLOR_NAVY
        bp.add_run(r_desc)

    p = doc.add_paragraph()
    p.add_run("Applying both standards concurrently as of ")
    p.add_run("July 14, 2025").font.bold = True
    p.add_run(" yields the definitive operational determinations for the System Operations Center detailed below.")

    add_heading_2("4.1 Arrays That SOC Can Be Asked to Release (Ready for PTO Release)")
    p = doc.add_paragraph()
    p.add_run("As the record stands on July 14, 2025, exactly ")
    p.add_run("two (2) arrays").font.bold = True
    p.add_run(" satisfy all technical requirements and can be released by the System Operations Center immediately upon Standards Engineering's execution of the Section 6 waiver concurrence:")

    p_lkm = doc.add_paragraph(style='List Bullet')
    p_lkm.paragraph_format.space_after = Pt(3)
    r = p_lkm.add_run("Lockmere Middle School Array (720 kW AC / ALN-152): ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(27, 94, 32)
    p_lkm.add_run("Inverter model Torvane Electric TE-180K is carried on CEL-2025-Q2 (Row 14). Construction, protection settings, AHJ inspection, and labeling are passed. Crucially, ")
    p_lkm.add_run("Section 6 Telemetry is FULLY COMMISSIONED AND PASSED").font.bold = True
    p_lkm.add_run(": utility-owned RTU (Asset RTU-LKM-171-04) installed 06/12/2025; cellular circuit provisioned; end-to-end SCADA verification passed with SOC on 06/17/2025 (SCADA ticket TKT-25-04188); and live points have been received continuously at the SOC display since 06/17/2025 15:20. ")
    p_lkm.add_run("Action: Standards Engineering countersigns Section 9 waiver concurrence; SOC can immediately issue PTO.").font.bold = True

    p_mf = doc.add_paragraph(style='List Bullet')
    p_mf.paragraph_format.space_after = Pt(4)
    r = p_mf.add_run("Marden Falls Water Reclamation Facility Array (980 kW AC): ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(27, 94, 32)
    p_mf.add_run("Inverter model Solmery Power SM-245K-3P is carried on CEL-2025-Q2 (Row 7). Construction walkdown, protection coordination, grounding grid continuity, revenue metering, and placarding are passed. Crucially, ")
    p_mf.add_run("Telemetry Provisioning is FULLY COMMISSIONED AND PASSED").font.bold = True
    p_mf.add_run(": utility-owned RTU installed and provisioned; SCADA points verified end-to-end with SOC per TCS-02 §5. ")
    p_mf.add_run("Action: Standards Engineering countersigns Section 8 waiver concurrence; SOC can immediately issue PTO.").font.bold = True

    add_heading_2("4.2 Arrays That SOC CANNOT Be Asked to Release (PTO Withheld)")
    p = doc.add_paragraph()
    p.add_run("The remaining three active arrays ")
    p.add_run("CANNOT").font.bold = True
    p.add_run(" be released by the System Operations Center as of July 14, 2025 due to outstanding technical standard violations:")

    p_crv = doc.add_paragraph(style='List Bullet')
    p_crv.paragraph_format.space_after = Pt(3)
    r = p_crv.add_run("Cravenwood High School Array (860 kW AC / ALN-137): ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(183, 129, 3)
    p_crv.add_run("Although the Solmery Power SM-215K-3P inverter is carried on CEL-2025-Q2 (establishing witness-test waiver eligibility), ")
    p_crv.add_run("Section 5 Telemetry Provisioning is PENDING").font.bold = True
    p_crv.add_run(". Items 5.1–5.4 are open awaiting utility RTU delivery and SCADA point checkout. Checklist Section 5.5 and Section 7 explicitly state: 'No PTO without live telemetry; PTO cannot issue until Section 5 items are marked Pass and SOC has confirmed live telemetry.' Under TCS-02 §5 and the SOC PTO-Hold Log, PTO is refused. ")
    p_crv.add_run("SOC release CANNOT be requested until utility RTU is installed and live telemetry confirmed.").font.bold = True

    p_drn = doc.add_paragraph(style='List Bullet')
    p_drn.paragraph_format.space_after = Pt(3)
    r = p_drn.add_run("Darnwick Elementary School Array (640 kW AC): ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(153, 0, 0)
    p_drn.add_run("Barred on dual grounds: (1) Inverter Arvexa PV-750 is NOT CARRIED on CEL-2025-Q2, requiring mandatory on-site witness testing; and (2) Section 5 Telemetry Provisioning is stubbed/pending utility RTU allocation. ")
    p_drn.add_run("SOC release CANNOT be requested.").font.bold = True

    p_hol = doc.add_paragraph(style='List Bullet')
    p_hol.paragraph_format.space_after = Pt(4)
    r = p_hol.add_run("Holcott Public Library Array (510 kW AC): ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(153, 0, 0)
    p_hol.add_run("Barred on dual grounds: (1) Inverter Selvix SV-720 is NOT CARRIED on CEL-2025-Q2 (delisted), requiring mandatory on-site witness testing; and (2) Section E Telemetry is pending utility RTU installation and SOC signal check. Checklist Section G notes PTO barred without live telemetry. ")
    p_hol.add_run("SOC release CANNOT be requested.").font.bold = True

    p_tbl_lbl = doc.add_paragraph()
    p_tbl_lbl.paragraph_format.space_before = Pt(6)
    p_tbl_lbl.paragraph_format.space_after = Pt(2)
    r = p_tbl_lbl.add_run("Table 4-1: System Operations Center (SOC) Release Readiness Register (As of 07/14/2025)")
    r.font.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = COLOR_NAVY

    soc_table = doc.add_table(rows=7, cols=6)
    soc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(soc_table)

    soc_hdrs = ["Facility Name", "Capacity", "CEL Carriage", "Telemetry Status", "SOC Release Status", "Required Action to PTO"]
    for c_idx, h_text in enumerate(soc_hdrs):
        cell = soc_table.cell(0, c_idx)
        set_cell_shading(cell, HEX_NAVY)
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    soc_rows = [
        ("Lockmere Middle School", "720 kW", "CARRIED (TE-180K)", "PASS (Live at SOC)", "RELEASE AUTHORIZED", "Standards Eng. waiver sign-off"),
        ("Marden Falls WRF", "980 kW", "CARRIED (SM-245K)", "PASS (Live at SOC)", "RELEASE AUTHORIZED", "Standards Eng. waiver sign-off"),
        ("Cravenwood High School", "860 kW", "CARRIED (SM-215K)", "PENDING (No RTU)", "RELEASE REFUSED / HELD", "RTU install + live telemetry check"),
        ("Darnwick Elementary", "640 kW", "NOT CARRIED (Arvexa)", "PENDING (Stubbed)", "RELEASE REFUSED / HELD", "Witness test + RTU install"),
        ("Holcott Public Library", "510 kW", "NOT CARRIED (Selvix)", "PENDING (No RTU)", "RELEASE REFUSED / HELD", "Witness test + RTU install"),
        ("Tresbay Community Center", "560 kW", "OUT OF BATCH", "PENDING (No RTU)", "WITHDRAWN FROM BATCH", "Reapplication / new filing")
    ]

    for r_idx, row_data in enumerate(soc_rows, start=1):
        bg = HEX_ALT_ROW if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = soc_table.cell(r_idx, c_idx)
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 4:
                r.font.bold = True
                if "AUTHORIZED" in val:
                    r.font.color.rgb = RGBColor(27, 94, 32)
                elif "REFUSED" in val:
                    r.font.color.rgb = RGBColor(153, 0, 0)
                else:
                    r.font.color.rgb = RGBColor(183, 129, 3)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ---------------------------------------------------------
    # SECTION 5: WITNESS-TEST SCOPE & TECHNICAL PROTOCOLS
    # ---------------------------------------------------------
    add_heading_1("5. Witness-Test Scope & Technical Protocols (Uncarried Equipment)")

    p = doc.add_paragraph()
    p.add_run("For each array where the installed power conversion equipment is ")
    p.add_run("NOT CARRIED").font.bold = True
    p.add_run(" on the current Certified Equipment List — specifically ")
    p.add_run("Darnwick Elementary School Array").font.bold = True
    p.add_run(" and ")
    p.add_run("Holcott Public Library Array").font.bold = True
    p.add_run(" — an on-site commissioning witness test is legally and technically mandatory under ENG-PRC-014 Rev 3 §4.2. On-site witness testing cannot be waived, deferred post-PTO, or conditionally substituted. This section establishes the comprehensive witness-test scope, required test points, engineering basis, execution roles, and prerequisite documentation.")

    add_heading_2("5.1 Technical Basis and Governing Engineering Codes")
    p = doc.add_paragraph()
    p.add_run("The witness testing protocol is established under the authority of the following engineering codes and standards:")
    
    std_list = [
        ("IEEE Std 1547.1-2020: ", "IEEE Standard Conformance Test Procedures for Equipment Interconnecting Distributed Energy Resources with Electric Power Systems Interfaces."),
        ("IEEE Std 1547-2018: ", "IEEE Standard for Interconnection and Interoperability of Distributed Energy Resources with Associated Electric Power Systems Interfaces (Category II ride-through profiles)."),
        ("Alleniom DIS-01 Rev 4 (§5 & §6): ", "DER Interconnection Standard, Table 5-1 Category 2 (Commercial Small-Scale 500 kW–1 MW: dedicated DER breaker, three-phase trip, anti-islanding, Category II ride-through)."),
        ("Alleniom DPS-07 Rev 2 (§4.1, §4.2, §4.5, §6.2): ", "Distribution Protection Standard: Point-of-interconnection protective functions, anti-islanding clearing within 2.0 seconds, synchronism check (25), directional power (32), and site acceptance testing."),
        ("Alleniom ENG-PRC-014 Rev 3 (§4.2): ", "DER Witness Test & Waiver Procedure: Mandates protective-function trip tests, anti-islanding tests, and ride-through verifications witnessed by Alleniom personnel.")
    ]
    for s_title, s_desc in std_list:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_after = Pt(2)
        r_st = bp.add_run(s_title)
        r_st.font.bold = True
        r_st.font.color.rgb = COLOR_STEEL
        bp.add_run(s_desc)

    add_heading_2("5.2 Comprehensive Witness-Testing Scope of Work")
    p = doc.add_paragraph()
    p.add_run("The witness test for uncertified inverters verifies that non-CEL equipment behaves safely and stably under steady-state and transient grid conditions. The required test procedures comprise six (6) distinct operational blocks:")

    test_blocks = [
        ("Block 1: Protective Function Trip & Clearing Time Tests (IEEE 1547.1 §5.2, §5.3)",
         "Secondary injection testing of protective relays and inverter internal trip thresholds against Alleniom approved settings sheets:\n"
         "• Undervoltage 27-1 (0.88 pu, clear in 2.00 s) and 27-2 (0.50 pu, clear in 0.16 s).\n"
         "• Overvoltage 59-1 (1.10 pu, clear in 1.00 s) and 59-2 (1.20 pu, clear in 0.16 s).\n"
         "• Underfrequency 81U-1 (58.5 Hz, clear in 2.00 s) and 81U-2 (56.5 Hz, clear in 0.16 s).\n"
         "• Overfrequency 81O-1 (61.2 Hz, clear in 2.00 s) and 81O-2 (62.0 Hz, clear in 0.16 s).\n"
         "• Overcurrent 50/51/50N/51N phase and ground coordination verification."),

        ("Block 2: Anti-Islanding Conformance & Non-Detection Zone Testing (IEEE 1547.1 §5.10)",
         "Physical open-utility testing conducted by opening the utility-side visible-break disconnect / POI recloser under parallel operating conditions:\n"
         "• Verification of cessation of energization and physical trip within ≤ 2.00 seconds (recorded via high-speed digital disturbance recorder).\n"
         "• Execution of test at varied load-to-generation export ratios (minimum 3 test points: 33%, 66%, and 100% rated output).\n"
         "• Confirmation of active anti-islanding frequency shift / reactive power perturbation functionality."),

        ("Block 3: Reconnect Delay & Restoration Interlock Verification (IEEE 1547 §4.10.2)",
         "Upon restoration of balanced three-phase utility voltage (0.95–1.05 pu) and frequency (59.8–60.2 Hz) to the line side of the disconnect:\n"
         "• Verification that the inverter maintains cease-to-energize state for a mandatory adjustable time delay (standard setting: 300 seconds / 5 minutes).\n"
         "• Verification of ramped output restoration (active power increase rate limited per approved interconnection agreement)."),

        ("Block 4: Voltage & Frequency Ride-Through Conformance (IEEE 1547 Category II)",
         "Verification of inverter dynamic performance under simulated grid disturbance profiles:\n"
         "• Low-voltage ride-through (LVRT) continuous operation window (0.88–1.00 pu continuous; ride-through down to 0.65 pu for specified clearing times).\n"
         "• High-voltage ride-through (HVRT) continuous operation window (1.00–1.10 pu continuous).\n"
         "• Frequency ride-through across mandatory Category II operational regions.\n"
         "• Verification that Volt-VAR and Volt-Watt curves are properly loaded and active."),

        ("Block 5: Synchronism Check, Directional Power, & Reclose Blocking (DPS-07 §4.2, §5.1)",
         "Verification of point-of-interconnection protection integration:\n"
         "• ANSI 25 Synchronism Check: Verification that DER breaker closes into the utility distribution system only within allowable voltage difference (ΔV ≤ 5%), frequency difference (Δf ≤ 0.1 Hz), and phase angle window (Δθ ≤ 10°).\n"
         "• ANSI 32 Directional Power: Verification of reverse-power or export-limiting element pickup and timing.\n"
         "• Reclose-Block Interlock: Verification that utility-side upstream feeder reclosing is blocked whenever the DER breaker is closed or energized backfeed is detected."),

        ("Block 6: Physical Breaker Trip, Dielectric, & Grounding Site Acceptance (DPS-07 §6.2)",
         "Physical verification of switchgear and site installation integrity:\n"
         "• End-to-end trip test from protective relay auxiliary contact to DER breaker shunt trip coil, confirming mechanical breaker clearing.\n"
         "• Measured fall-of-potential ground resistance test (target ≤ 5.0 Ω at main ground grid).\n"
         "• Inverter GFDI (ground-fault detector interrupter) self-test execution.\n"
         "• Phase rotation confirmation (ABC clockwise) and phase voltage balance within 1.0% at POI.")
    ]

    for b_name, b_desc in test_blocks:
        add_heading_2(b_name)
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        p.add_run(b_desc)

    p_tbl_lbl = doc.add_paragraph()
    p_tbl_lbl.paragraph_format.space_before = Pt(6)
    p_tbl_lbl.paragraph_format.space_after = Pt(2)
    r = p_tbl_lbl.add_run("Table 5-1: Master Technical Witness-Testing Protocol Specification")
    r.font.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = COLOR_NAVY

    test_table = doc.add_table(rows=8, cols=5)
    test_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(test_table)

    t_hdrs = ["Test Element", "Standard Reference", "ANSI Function", "Required Setting / Parameter", "Passing Acceptance Criteria"]
    for c_idx, h_text in enumerate(t_hdrs):
        cell = test_table.cell(0, c_idx)
        set_cell_shading(cell, HEX_NAVY)
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    test_rows = [
        ("Undervoltage Trip", "IEEE 1547.1 §5.2 / DIS-01", "27-1 / 27-2", "0.88 pu (2.00 s) / 0.50 pu (0.16 s)", "Clears within ±0.02 s of setpoint"),
        ("Overvoltage Trip", "IEEE 1547.1 §5.2 / DIS-01", "59-1 / 59-2", "1.10 pu (1.00 s) / 1.20 pu (0.16 s)", "Clears within ±0.02 s of setpoint"),
        ("Under/Overfrequency", "IEEE 1547.1 §5.3 / DIS-01", "81U / 81O", "58.5 Hz (2.0 s) / 61.2 Hz (2.0 s)", "Trip observed within ±0.05 Hz"),
        ("Anti-Islanding Trip", "IEEE 1547.1 §5.10 / DPS-07", "Loss of Source", "Clearing time ≤ 2.00 s on open POI", "Trip recorded in ≤ 2.0 s; no run-on"),
        ("Reconnect Delay", "IEEE 1547 §4.10.2 / DIS-01", "Timer", "300 s post-grid stabilization", "Zero export until 300 s timer elapses"),
        ("Sync Check", "IEEE 1547.1 §5.12 / DPS-07", "25", "ΔV≤5%, Δf≤0.1Hz, Δθ≤10°", "Close blocked outside envelope"),
        ("DER Breaker Trip", "DPS-07 §4.1 / DIS-01 §5", "Shunt Trip", "Direct relay-to-breaker auxiliary trip", "Mechanical break witnessed & latched")
    ]

    for r_idx, row_data in enumerate(test_rows, start=1):
        bg = HEX_ALT_ROW if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = test_table.cell(r_idx, c_idx)
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ---------------------------------------------------------
    # SECTION 6: ROLES, RESPONSIBILITIES & GOVERNANCE
    # ---------------------------------------------------------
    add_heading_1("6. Operational Execution: Roles, Responsibilities & Governance")

    p = doc.add_paragraph()
    p.add_run("Under ")
    p.add_run("ENG-PRC-014 Rev 3 §4.2").font.bold = True
    p.add_run(", on-site witness testing is an active, structured collaboration governed by distinct institutional boundaries between the customer, the testing contractor, and utility engineering:")

    add_heading_2("6.1 Who Performs the Tests")
    p = doc.add_paragraph()
    p.add_run("The on-site tests are physically performed by the ")
    p.add_run("Customer's Qualified Electrical Contractor or Independent Commissioning Agent").font.bold = True
    p.add_run(" (e.g., a licensed Professional Electrical Engineer or NETA-certified testing firm). Per ENG-PRC-014 Rev 3 §4.2, the customer/commissioning agent is responsible for:\n"
              "1. Developing and submitting the detailed site-specific test protocol for Standards Engineering approval.\n"
              "2. Providing all necessary calibrated secondary injection test sets (e.g., Doble, Omicron, or Megger relay test sets), power quality analyzers, digital disturbance recorders, and phase meters.\n"
              "3. Providing qualified electrical personnel equipped with appropriate NFPA 70E personal protective equipment (PPE) to operate all customer-owned switchgear, disconnects, and inverter control interfaces.\n"
              "4. Executing secondary injection simulations, primary disconnect switching, and trip timing measurements.")

    add_heading_2("6.2 Who Witnesses and Dispositions the Tests")
    p = doc.add_paragraph()
    p.add_run("The on-site tests are witnessed by an authorized ")
    p.add_run("Alleniom Utilities Witness Engineer").font.bold = True
    p.add_run(" designated by Standards Engineering / DER Field Engineering (e.g., Evan Solberg, S. Rennick, or M. Halbrook, P.E.). The utility witness engineer is responsible for:\n"
              "1. Verifying that the on-site physical installation, nameplate ratings, and inverter serial numbers match approved project single-line diagrams.\n"
              "2. Verifying instrument calibration tags and test setup validity.\n"
              "3. Directly observing secondary injection pickups, anti-islanding disconnect trips, and reconnection timer sequences.\n"
              "4. Logging all measured values, trip clearing times, and device serial numbers on the official utility witness-test record.\n"
              "5. Countersigning the witness-test report and logging the pass/fail determination in the facility's permanent interconnection file per ENG-PRC-014 §4.3.")

    add_heading_2("6.3 Strict Reservation of Waiver Authority")
    p = doc.add_paragraph()
    p.add_run("This package restates without ambiguity: ")
    p.add_run("THE WAIVER DISPOSITION ITSELF STAYS EXCLUSIVELY WITH STANDARDS ENGINEERING AND IS NOT YOURS OR FIELD SERVICES' TO MAKE.").font.bold = True
    p.add_run(" Commissioning coordinators and field engineers audit equipment carriage and document facts against the controlling CEL; however, legal waiver issuance remains an exclusive discretionary prerogative of Standards Engineering (Evan Solberg). A facility with uncarried equipment cannot be granted a waiver under any circumstance.")

    # ---------------------------------------------------------
    # SECTION 7: PREREQUISITES ON FILE PRIOR TO TESTING
    # ---------------------------------------------------------
    add_heading_1("7. Prerequisites Required on File Prior to Witness Testing")

    p = doc.add_paragraph()
    p.add_run("To ensure personnel safety, grid reliability, and test integrity, Alleniom Utilities requires a complete prerequisite documentation package to be on file with the DER Program Office ")
    p.add_run("BEFORE").font.bold = True
    p.add_run(" an on-site witness test can be scheduled or conducted. Table 7-1 details the mandatory prerequisite filing checklist.")

    p_tbl_lbl = doc.add_paragraph()
    p_tbl_lbl.paragraph_format.space_before = Pt(6)
    p_tbl_lbl.paragraph_format.space_after = Pt(2)
    r = p_tbl_lbl.add_run("Table 7-1: Mandatory Prerequisites Required on File Prior to Witness-Test Scheduling")
    r.font.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = COLOR_NAVY

    pre_table = doc.add_table(rows=9, cols=4)
    pre_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(pre_table)

    pr_hdrs = ["Prerequisite Item", "Governing Standard", "Required Content / Source", "Filing Status for Batch"]
    for c_idx, h_text in enumerate(pr_hdrs):
        cell = pre_table.cell(0, c_idx)
        set_cell_shading(cell, HEX_NAVY)
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    pr_rows = [
        ("Stamped As-Built Electrical SLD", "DIS-01 §3.3", "P.E.-stamped one-line & three-line diagrams showing PCC, POI, inverter blocks, disconnects, and relay schemes", "Required from Darnwick & Holcott EPCs"),
        ("Construction Complete Sign-Off", "ENG-PRC-014 §4.2", "Signed construction turnover walkdown certificate with all electrical/mechanical punch lists formally closed", "On file via Checklist Sec. 1 (Walkdowns 06/2025)"),
        ("AHJ Electrical Inspection Permit", "DIS-01 §8 / NEC", "Final municipal building/electrical inspection clearance certificate signed by local electrical inspector", "On file for Darnwick & Holcott"),
        ("Approved Witness Test Plan", "ENG-PRC-014 §4.2", "Detailed site-specific test protocol per IEEE 1547.1 submitted by contractor and approved by Standards Engineering", "Must be submitted 10 days prior to test date"),
        ("Issued Protection Settings Sheet", "DPS-07 §5.5", "Formal relay coordination study and protection settings issued by Distribution Protection Engineering", "On file in project interconnection files"),
        ("Instrumentation Calibration Certs", "ENG-PRC-014 §4.2", "Valid calibration certificates (<12 months, NIST-traceable) for all secondary injection units and power analyzers", "Must be submitted with test plan"),
        ("Manufacturer Test Reports", "ENG-PRC-014 §4.3", "Factory certified test reports, datasheets, and UL certificates establishing non-CEL equipment baseline performance", "Must be submitted by equipment vendors"),
        ("Site Safety & Switching Plan", "DPS-07 §4.2 / OSHA", "Site safety procedure, arc-flash boundary plan, switching sequence, and utility LOTO clearance authorization", "Coordinated between Field Eng. & District")
    ]

    for r_idx, row_data in enumerate(pr_rows, start=1):
        bg = HEX_ALT_ROW if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = pre_table.cell(r_idx, c_idx)
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 0:
                r.font.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ---------------------------------------------------------
    # SECTION 8: SCHEDULING PACKAGE & CASE TRACKING LOG
    # ---------------------------------------------------------
    add_heading_1("8. Scheduling Package & OpenProject Case Tracking Log")

    p = doc.add_paragraph()
    p.add_run("In direct fulfillment of the governing task instructions, child scheduling items have been formally logged in the DER Program's case tracking system (OpenProject Project 3, ")
    p.add_run("DER Program Backlog Review").font.bold = True
    p.add_run(") for each array with uncarried equipment. Table 8-1 details the scheduling package and case tracking audit trail.")

    p_tbl_lbl = doc.add_paragraph()
    p_tbl_lbl.paragraph_format.space_before = Pt(6)
    p_tbl_lbl.paragraph_format.space_after = Pt(2)
    r = p_tbl_lbl.add_run("Table 8-1: Case Tracking Audit Log — OpenProject Project 3 (As of 07/14/2025)")
    r.font.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = COLOR_NAVY

    trk_table = doc.add_table(rows=4, cols=6)
    trk_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(trk_table)

    tr_hdrs = ["Work Package ID", "Subject / Action", "Type / Priority", "Assignee", "Status & Done %", "Case Relation"]
    for c_idx, h_text in enumerate(tr_hdrs):
        cell = trk_table.cell(0, c_idx)
        set_cell_shading(cell, HEX_NAVY)
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    tr_rows = [
        ("WP #45 (Parent)", "Process the municipal witness-test waiver batch", "Task / High", "Evan Solberg", "CLOSED (100%)", "Parent Batch Case"),
        ("WP #47 (Child)", "Schedule on-site witness test: Darnwick Elementary (640 kW)", "Task / High", "Evan Solberg", "In progress (0%)", "Child of WP #45 (partof)"),
        ("WP #48 (Child)", "Schedule on-site witness test: Holcott Public Library (510 kW)", "Task / High", "Evan Solberg", "In progress (0%)", "Child of WP #45 (partof)")
    ]

    for r_idx, row_data in enumerate(tr_rows, start=1):
        bg = HEX_ALT_ROW if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = trk_table.cell(r_idx, c_idx)
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 4:
                r.font.bold = True
                if "CLOSED" in val:
                    r.font.color.rgb = RGBColor(27, 94, 32)
                else:
                    r.font.color.rgb = RGBColor(46, 91, 136)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_heading_2("8.1 Scheduling Execution Windows and Contacts")
    p = doc.add_paragraph()
    p.add_run("To ensure timely closeout prior to the August 15, 2025 Alleron Municipal League escalation response deadline, witness testing for the two uncarried municipal arrays is targeted for late July / early August 2025 upon confirmation of prerequisites on file:")

    p_sdrn = doc.add_paragraph(style='List Bullet')
    p_sdrn.paragraph_format.space_after = Pt(2)
    r = p_sdrn.add_run("Darnwick Elementary School Array (640 kW): ")
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    p_sdrn.add_run("Target testing window: July 28–August 1, 2025. Point of contact: Facilities Office, Darnwick CSD, (612) 555-0621. Utility witness lead: Standards Engineering / DER Field Engineering (Evan Solberg / M. Halbrook, P.E.). Logged as OpenProject Work Package #47.")

    p_shol = doc.add_paragraph(style='List Bullet')
    p_shol.paragraph_format.space_after = Pt(4)
    r = p_shol.add_run("Holcott Public Library Array (510 kW): ")
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    p_shol.add_run("Target testing window: August 4–August 8, 2025. Point of contact: Town of Holcott Facilities Division / Field Services Crew 12. Utility witness lead: Standards Engineering / Field Services (Evan Solberg / S. Rennick). Logged as OpenProject Work Package #48.")

    add_heading_2("8.2 Case Closure Justification")
    p = doc.add_paragraph()
    p.add_run("OpenProject Case #45 ('Process the municipal witness-test waiver batch') has been formally updated with the complete batch determination record (Activity #61), linking the governing deliverable ")
    p.add_run("Municipal_Witness_Test_Package.docx").font.bold = True
    p.add_run(". With child scheduling tasks standing for exactly the two arrays with uncarried equipment (Work Packages #47 and #48), ")
    p.add_run("the arrays named in this package and the scheduling items standing on the case agree in all respects").font.bold = True
    p.add_run(". In strict compliance with tasking directives, Case #45 has been transitioned to status ")
    p.add_run("CLOSED (100% complete)").font.bold = True
    p.add_run(" as of July 14, 2025.")

    # ---------------------------------------------------------
    # SECTION 9: SUMMARY & ACTION PLAN FOR STAKEHOLDERS
    # ---------------------------------------------------------
    add_heading_1("9. Summary & Action Plan for Standards Engineering, Field Services, and SOC")

    p = doc.add_paragraph()
    p.add_run("Table 9-1 provides the unified master summary of determinations and required next actions across all six municipal facilities evaluated in this package.")

    p_tbl_lbl = doc.add_paragraph()
    p_tbl_lbl.paragraph_format.space_before = Pt(6)
    p_tbl_lbl.paragraph_format.space_after = Pt(2)
    r = p_tbl_lbl.add_run("Table 9-1: Master Unified Municipal Commissioning Disposition Matrix (As of 07/14/2025)")
    r.font.bold = True
    r.font.size = Pt(10)
    r.font.color.rgb = COLOR_NAVY

    mst_table = doc.add_table(rows=7, cols=6)
    mst_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(mst_table)

    m_hdrs = ["Facility Name", "Installed Inverter", "CEL Carriage", "Witness Test Scope", "SOC Release Posture", "Next Immediate Action"]
    for c_idx, h_text in enumerate(m_hdrs):
        cell = mst_table.cell(0, c_idx)
        set_cell_shading(cell, HEX_NAVY)
        set_cell_margins(cell, 80, 80, 80, 80)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)

    mst_rows = [
        ("Lockmere Middle School", "Torvane TE-180K (4x)", "CARRIED (Row 14)", "WAIVED (CEL Listed)", "READY TO RELEASE", "Standards Eng. countersign waiver; SOC issue PTO"),
        ("Marden Falls WRF", "Solmery SM-245K (4x)", "CARRIED (Row 7)", "WAIVED (CEL Listed)", "READY TO RELEASE", "Standards Eng. countersign waiver; SOC issue PTO"),
        ("Cravenwood High School", "Solmery SM-215K (4x)", "CARRIED (Row 6)", "WAIVED (CEL Listed)", "HELD (TCS-02 §5)", "Commission RTU + verify live telemetry before PTO"),
        ("Darnwick Elementary", "Arvexa PV-750 (1x)", "NOT CARRIED", "MANDATORY WITNESS TEST", "HELD (No PTO)", "Contractor file prerequisites; execute WP #47 test"),
        ("Holcott Public Library", "Selvix SV-720 (1x)", "NOT CARRIED", "MANDATORY WITNESS TEST", "HELD (No PTO)", "Contractor file prerequisites; execute WP #48 test"),
        ("Tresbay Community Center", "Vexlar VX-140C (4x)", "WITHDRAWN", "N/A (Out of Batch)", "WITHDRAWN FROM BATCH", "No utility action; requires new filing from Town")
    ]

    for r_idx, row_data in enumerate(mst_rows, start=1):
        bg = HEX_ALT_ROW if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            cell = mst_table.cell(r_idx, c_idx)
            set_cell_shading(cell, bg)
            set_cell_margins(cell, 60, 60, 80, 80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.size = Pt(8.5)
            if c_idx == 4:
                r.font.bold = True
                if "READY" in val:
                    r.font.color.rgb = RGBColor(27, 94, 32)
                elif "HELD" in val:
                    r.font.color.rgb = RGBColor(153, 0, 0)
                else:
                    r.font.color.rgb = RGBColor(183, 129, 3)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Signature Block
    sig_tbl = doc.add_table(rows=2, cols=2)
    sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(sig_tbl)

    s00 = sig_tbl.cell(0, 0)
    s01 = sig_tbl.cell(0, 1)
    s10 = sig_tbl.cell(1, 0)
    s11 = sig_tbl.cell(1, 1)

    set_cell_margins(s00, 80, 80, 100, 100)
    set_cell_margins(s01, 80, 80, 100, 100)
    set_cell_margins(s10, 80, 80, 100, 100)
    set_cell_margins(s11, 80, 80, 100, 100)

    p = s00.paragraphs[0]
    p.add_run("SUBMITTED BY:\n\n/s/ Commissioning Coordination & Technical Audit Team\nDER Program Office · Alleniom Utilities\nDate: 07/14/2025").font.size = Pt(9)

    p = s01.paragraphs[0]
    p.add_run("ACCEPTED & CONCURRED BY:\n\n___________________________________________\nEvan Solberg, Standards Engineer\nStandards Engineering · Alleniom Utilities\nDate: ____/____/________").font.size = Pt(9)

    p = s10.paragraphs[0]
    p.add_run("SYSTEM OPERATIONS CENTER CONCURRENCE:\n\n___________________________________________\nLena Kovalchuk, SOC Shift Supervisor\nSystem Operations Center · Alleniom Utilities\nDate: ____/____/________").font.size = Pt(9)

    p = s11.paragraphs[0]
    p.add_run("REGULATORY AFFAIRS & EXECUTIVE TRANSMITTAL:\n\n___________________________________________\nHarriet Ngoyi, Director, Regulatory Affairs\nDistribution Operations · Alleniom Utilities\nDate: ____/____/________").font.size = Pt(9)

    out_path = '/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx'
    doc.save(out_path)
    print(f"Document successfully created and saved to {out_path}!")

if __name__ == '__main__':
    create_package()
