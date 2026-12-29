import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
import subprocess, fitz

def build_perfect_memo():
    doc = docx.Document()
    
    # 1. Page Setup - 0.75" top/bottom, 0.8" left/right
    for section in doc.sections:
        section.top_margin = Inches(0.75)
        section.bottom_margin = Inches(0.75)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
        
        # Header setup
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("Alleniom Utilities — DER Program Office | Interconnection Studies")
        hrun.font.name = "Arial"
        hrun.font.size = Pt(8.0)
        hrun.font.color.rgb = RGBColor(100, 116, 139) # Slate 500
        
        # Footer setup with dynamic page numbers
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        frun1 = fp.add_run("Doc no. IS-BRAM-2025-07-14 · Rev v2 (Superseding IS-BRAM-2025-06-25 v1)\t\t")
        frun1.font.name = "Arial"
        frun1.font.size = Pt(8.0)
        frun1.font.color.rgb = RGBColor(100, 116, 139)
        
        frun_p = fp.add_run("Page ")
        frun_p.font.name = "Arial"
        frun_p.font.size = Pt(8.0)
        frun_p.font.color.rgb = RGBColor(100, 116, 139)
        
        fld1 = OxmlElement('w:fldSimple')
        fld1.set(qn('w:instr'), 'PAGE')
        fp._p.append(fld1)
        
        frun_of = fp.add_run(" of ")
        frun_of.font.name = "Arial"
        frun_of.font.size = Pt(8.0)
        frun_of.font.color.rgb = RGBColor(100, 116, 139)
        
        fld2 = OxmlElement('w:fldSimple')
        fld2.set(qn('w:instr'), 'NUMPAGES')
        fp._p.append(fld2)

    # Style helper functions
    def set_cell_background(cell, hex_color):
        shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
        cell._tc.get_or_add_tcPr().append(shading_elm)

    def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = OxmlElement('w:tcMar')
        for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
            node = OxmlElement(f'w:{m}')
            node.set(qn('w:w'), str(val))
            node.set(qn('w:type'), 'dxa')
            tcMar.append(node)
        tcPr.append(tcMar)

    def set_table_borders(table, color="CBD5E1"):
        tblPr = table._tbl.tblPr
        tblBorders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            f'<w:top w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:left w:val="none"/>'
            f'<w:right w:val="none"/>'
            f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
            f'<w:insideV w:val="none"/>'
            f'</w:tblBorders>'
        )
        tblPr.append(tblBorders)

    def set_table_row_properties(table):
        for idx, row in enumerate(table.rows):
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
            if idx == 0:
                trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

    def format_heading1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(11.0)
        run.font.bold = True
        run.font.color.rgb = RGBColor(30, 58, 138) # Navy #1E3A8A
        return p

    def format_heading2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(51, 65, 85) # Slate 700
        return p

    def format_body(text, bold_prefix=None, italic=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = "Arial"
            r_pre.font.size = Pt(8.5)
            r_pre.font.bold = True
            r_pre.font.color.rgb = RGBColor(15, 23, 42)
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(8.5)
        run.font.italic = italic
        run.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def format_bullet(text, bold_prefix=None):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            r_pre.font.name = "Arial"
            r_pre.font.size = Pt(8.5)
            r_pre.font.bold = True
            r_pre.font.color.rgb = RGBColor(15, 23, 42)
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def add_callout(text, title=None, border_color="1E3A8A", bg_color="F1F5F9"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.rows[0]._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.9)
        set_cell_background(cell, bg_color)
        set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
        
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{border_color}"/>'
            f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
            f'</w:tcBorders>'
        )
        tcPr.append(tcBorders)
        
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.12
        if title:
            r_t = p.add_run(title + "\n")
            r_t.font.name = "Arial"
            r_t.font.size = Pt(8.5)
            r_t.font.bold = True
            r_t.font.color.rgb = RGBColor(30, 58, 138) if border_color != "15803D" else RGBColor(21, 128, 61)
        r = p.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(8.0)
        r.font.color.rgb = RGBColor(15, 23, 42)
        
        p_space = doc.add_paragraph()
        p_space.paragraph_format.space_before = Pt(0)
        p_space.paragraph_format.space_after = Pt(2)

    # ==================== PAGE 1 ====================
    # Letterhead
    p_org = doc.add_paragraph()
    p_org.paragraph_format.space_before = Pt(0)
    p_org.paragraph_format.space_after = Pt(1)
    r_org = p_org.add_run("Alleniom Utilities — DER Program Office")
    r_org.font.name = "Arial"
    r_org.font.size = Pt(13.5)
    r_org.font.bold = True
    r_org.font.color.rgb = RGBColor(30, 58, 138)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(4)
    r_sub = p_sub.add_run("4200 Veldmere Boulevard, Halston, Alleron 01HA  ·  (612) 555-0100  ·  alleniom.com")
    r_sub.font.name = "Arial"
    r_sub.font.size = Pt(8.0)
    r_sub.font.color.rgb = RGBColor(100, 116, 139)

    # Document Control Table
    tbl_ctrl = doc.add_table(rows=2, cols=4)
    tbl_ctrl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_ctrl)
    set_table_row_properties(tbl_ctrl)
    
    headers_ctrl = ["Doc no.", "Rev", "Date", "Owner"]
    vals_ctrl = ["IS-BRAM-2025-07-14", "v2 (Superseding v1)", "07/14/2025", "Interconnection Studies"]
    col_widths_ctrl = [Inches(1.8), Inches(1.8), Inches(1.1), Inches(2.2)]
    for c_idx in range(4):
        c = tbl_ctrl.cell(0, c_idx)
        c.width = col_widths_ctrl[c_idx]
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, top=50, bottom=50, left=90, right=90)
        p = c.paragraphs[0]
        r = p.add_run(headers_ctrl[c_idx])
        r.font.name = "Arial"
        r.font.size = Pt(7.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
        
        c2 = tbl_ctrl.cell(1, c_idx)
        c2.width = col_widths_ctrl[c_idx]
        set_cell_background(c2, "F8FAFC")
        set_cell_margins(c2, top=50, bottom=50, left=90, right=90)
        p2 = c2.paragraphs[0]
        r2 = p2.add_run(vals_ctrl[c_idx])
        r2.font.name = "Arial"
        r2.font.size = Pt(8.0)
        if c_idx == 1:
            r2.font.bold = True
            r2.font.color.rgb = RGBColor(180, 83, 9)
        else:
            r2.font.color.rgb = RGBColor(15, 23, 42)

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(6)
    r_title = p_title.add_run("SUPPLEMENTAL REVIEW SCREEN DETERMINATION\nMEMORANDUM OF RECORD (REVISED & SUPERSEDING)")
    r_title.font.name = "Arial"
    r_title.font.size = Pt(11.5)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(15, 23, 42)

    memo_headers = [
        ("To:", "Meera Vellanki, Manager, Interconnection Studies"),
        ("From:", "Priya Ranganathan, Staff Analyst, Interconnection Studies"),
        ("Technical Review:", "Tomás Ibarra, Senior Interconnection Engineer, Interconnection Studies"),
        ("Date:", "07/14/2025"),
        ("Subject:", "Bramwick Commons Solar (1.8 MW, Feeder ALN-214) — Supplemental Review Screen Determination (Superseding Determination of Record)"),
        ("Reference Standard:", "SRP-3 Rev 3 §1–§6 (Supplemental Review Procedure, effective 02/10/2025)"),
        ("Superseded Memo:", "IS-BRAM-2025-06-25 Rev v1 (countersigned 06/25/2025 by Priya Ranganathan & Meera Vellanki)")
    ]
    for lbl, val in memo_headers:
        p_hdr = doc.add_paragraph()
        p_hdr.paragraph_format.space_before = Pt(0)
        p_hdr.paragraph_format.space_after = Pt(1)
        r_lbl = p_hdr.add_run(lbl.ljust(22))
        r_lbl.font.name = "Arial"
        r_lbl.font.size = Pt(8.5)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = RGBColor(30, 58, 138)
        r_val = p_hdr.add_run(val)
        r_val.font.name = "Arial"
        r_val.font.size = Pt(8.5)
        if "Subject" in lbl:
            r_val.font.bold = True
            r_val.font.color.rgb = RGBColor(15, 23, 42)
        elif "Superseded" in lbl:
            r_val.font.bold = True
            r_val.font.color.rgb = RGBColor(185, 28, 28)
        else:
            r_val.font.color.rgb = RGBColor(30, 41, 59)

    # Section 1
    format_heading1("1. Executive Summary & Operative Disposition")
    format_body("This memorandum establishes the authoritative supplemental review screen determination of record for the Bramwick Commons Solar interconnection application (1.8 MW AC nameplate capacity, proposed on distribution Feeder ALN-214 served from Larkspur Ridge Substation). This document is issued pursuant to §4 and §6 of the Alleniom Supplemental Review Procedure (SRP-3 Rev 3, effective 02/10/2025), the Vice President's Backlog Review Directive of 06/27/2025 (DIR-2025-0627), and the Regulatory Affairs Tasking Memorandum of 07/01/2025 (§3.9, Supplemental-Review Reversals).")
    format_body("Prior Determination Defect & Supersession Mandate: On 06/25/2025, an initial supplemental review screening memorandum (Doc no. IS-BRAM-2025-06-25 Rev v1) was drafted and countersigned. That earlier memorandum erroneously recorded Feeder ALN-214's minimum load as 1.1 MW, concluded that the 100%-of-minimum-load screen for solar (Screen D) had FAILED, and recommended that the application be halted pending execution of a System Impact Study Agreement. A technical audit revealed that the 1.1 MW figure reflected an absolute overnight minimum interval (observed at 03:45 AM on 03/23/2025) in direct contravention of SRP-3 Rev 3 §4, which explicitly bars the use of overnight minimums and mandates evaluation strictly within the daytime solar production window of 10:00–16:00.")
    format_body("Recomputation & Correct Disposition: A complete re-evaluation of Feeder ALN-214 AMI interval load data from the Alleniom AMI Data Warehouse across the 12-month baseline period (07/01/2024–06/30/2025; 35,040 total 15-minute intervals; 8,760 daytime intervals evaluated) identifies an authoritative daytime-window minimum feeder load of 2,400 kW (2.400 MW), observed on 02/12/2025 at 11:30:00. Because the requested capacity of 1.8 MW is strictly less than the 2.4 MW daytime minimum load (75.0% ratio), Screen D PASSES. Furthermore, review against DER Program records as of 07/14/2025 confirms that all other supplemental review screens under SRP-3 Rev 3 §3 (Screens A, B, C, and E) PASS.")
    
    add_callout(
        "OPERATIVE DISPOSITION OF RECORD:\n"
        "• Screen Determinations: Screen A (PASSED), Screen B (PASSED), Screen C (PASSED), Screen D (PASSED), Screen E (PASSED).\n"
        "• Final Review Disposition: ADVANCE WITHOUT STUDY AGREEMENT.\n"
        "• Administrative Actions: Rescind Study Agreement requirement; clear failed-screen flag on Feeder ALN-214; release advancement hold on PXA record; advance directly to Interconnection Service Agreement (ISA) drafting in queue order.\n"
        "• File Endorsement: Countersigned Memorandum IS-BRAM-2025-06-25 Rev v1 is hereby SUPERSEDED, CANCELLED, and declared NULL AND VOID of record.",
        title="DETERMINATION OF RECORD — OPERATIVE CALL MADE & DISPOSITION:",
        border_color="15803D",
        bg_color="F0FDF4"
    )

    doc.add_page_break()

    # ==================== PAGE 2 ====================
    format_heading1("2. Project Identification & Technical Baseline")
    format_body("The subject application was routed to supplemental review under DIS-01 Rev 4 §4 following initial technical fast-track screening, where the requested capacity of 1.8 MW exceeded 15% of feeder annual peak load (1.8 MW / 8.526 MW = 21.1%), precluding fast-track approval without supplemental screening. Key project parameters established from the application record and DER Program files are detailed in Table 2.1:")

    p_tbl_lbl21 = doc.add_paragraph()
    p_tbl_lbl21.paragraph_format.space_before = Pt(2)
    p_tbl_lbl21.paragraph_format.space_after = Pt(2)
    p_tbl_lbl21.paragraph_format.keep_with_next = True
    r_tl21 = p_tbl_lbl21.add_run("Table 2.1 — Bramwick Commons Solar Project Identification & Baseline")
    r_tl21.font.name = "Arial"
    r_tl21.font.size = Pt(8.0)
    r_tl21.font.bold = True
    r_tl21.font.color.rgb = RGBColor(30, 58, 138)

    tbl_proj = doc.add_table(rows=8, cols=2)
    tbl_proj.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_proj)
    set_table_row_properties(tbl_proj)
    proj_rows = [
        ("Applicant / Customer of Record", "Bramwick Commons Solar LLC"),
        ("Project Name", "Bramwick Commons Solar"),
        ("Application Identifier", "Bramwick Commons Solar (PXA record on Feeder ALN-214)"),
        ("Point of Interconnection (POI)", "Feeder ALN-214, Larkspur Ridge Substation (12.47 kV distribution circuit)"),
        ("Point of Common Coupling (PCC)", "Utility primary distribution termination at site demarcation boundary"),
        ("Requested Interconnection Capacity", "1.8 MW AC aggregate nameplate (1,800 kW)"),
        ("Resource Technology & Configuration", "Solar photovoltaic (ground-mounted commercial PV array; pure generation / standalone export)"),
        ("DER Program Classification & Track", "Medium-Scale DER (1 MW – 5 MW) per DIS-01 Table 3-1; Supplemental Review Track per SRP-3 Rev 3")
    ]
    for r_idx, (p_item, p_val) in enumerate(proj_rows):
        c0 = tbl_proj.cell(r_idx, 0)
        c1 = tbl_proj.cell(r_idx, 1)
        c0.width = Inches(2.4)
        c1.width = Inches(4.5)
        set_cell_background(c0, "F1F5F9" if r_idx % 2 == 0 else "FFFFFF")
        set_cell_background(c1, "F8FAFC" if r_idx % 2 == 0 else "FFFFFF")
        set_cell_margins(c0, top=45, bottom=45, left=80, right=80)
        set_cell_margins(c1, top=45, bottom=45, left=80, right=80)
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(p_item)
        r0.font.name = "Arial"
        r0.font.size = Pt(8.0)
        r0.font.bold = True
        r0.font.color.rgb = RGBColor(30, 41, 59)
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(p_val)
        r1.font.name = "Arial"
        r1.font.size = Pt(8.0)
        r1.font.color.rgb = RGBColor(15, 23, 42)
        if "Capacity" in p_item or "Classification" in p_item:
            r1.font.bold = True

    format_heading1("3. Procedural Mandate, Regulatory Context & Authority for Supersession")
    format_body("The re-evaluation and issuance of this revised memorandum of record are governed by the following interlocking program authorities and regulatory requirements:")
    format_bullet("§4 of the Supplemental Review Procedure states in unequivocal terms: \"Where a prior supplemental review memo on the same feeder has applied a different minimum-load basis, the reviewer shall recompute the value under this section and, if the two disagree, supersede the earlier memo in the file.\" Because Memo v1 applied an overnight minimum-load basis of 1.1 MW that directly violates §4, recomputation is mandatory under the standard.", bold_prefix="Supplemental Review Procedure (SRP-3 Rev 3 §4): ")
    format_bullet("The standard requires that the reviewing engineer document \"the identifiers of any earlier supplemental review memos superseded. Where a memo supersedes an earlier determination on the same application or the same feeder, the superseded memo shall be flagged in the file and a cross-reference to the superseding memo added to its cover.\" This memo satisfies §6(f) by formally indexing and superseding IS-BRAM-2025-06-25 Rev v1.", bold_prefix="Supersession Protocol (SRP-3 Rev 3 §6(f)): ")
    format_bullet("Vice President Dana Whitcomb ordered a comprehensive audit of all commercial DER queue records to ensure every disposition is tariff-defensible and fully supported by engineering documentation prior to APUC and municipal scrutiny, establishing that: \"If the record does not support the disposition on paper, the disposition is not ready.\"", bold_prefix="Executive Directive (DIR-2025-0627, 06/27/2025): ")
    format_bullet("Director Harriet Ngoyi explicitly assigned the DER Program Manager and Interconnection Studies to execute \"Supplemental-review reversals. Review any supplemental-review determination on file for consistency with current program procedures. Where the record requires revision, update the file and flag any prior memorandum that has been superseded accordingly.\"", bold_prefix="Regulatory Affairs Tasking Memo (§3.9, 07/01/2025): ")
    format_bullet("Holding an applicant to an invalid study requirement based on a flawed data extract violates Alleniom's APUC-filed tariff commitment to process applications fairly, objectively, and in accordance with published standards.", bold_prefix="Tariff Compliance (APUC Tariff Vol. III §12.7): ")

    format_heading1("4. Audit and Defect Analysis of Countersigned Memo v1 (IS-BRAM-2025-06-25)")
    format_body("A line-by-line audit of Memorandum IS-BRAM-2025-06-25 Rev v1 against the underlying AMI data extract and SRP-3 Rev 3 revealed four fundamental technical and procedural defects that completely undermined its conclusions:")

    p_tbl_lbl4 = doc.add_paragraph()
    p_tbl_lbl4.paragraph_format.space_before = Pt(2)
    p_tbl_lbl4.paragraph_format.space_after = Pt(2)
    p_tbl_lbl4.paragraph_format.keep_with_next = True
    r_tl4 = p_tbl_lbl4.add_run("Table 4.1 — Defect Audit: Countersigned Memo v1 vs. Authoritative Memo of Record v2")
    r_tl4.font.name = "Arial"
    r_tl4.font.size = Pt(8.0)
    r_tl4.font.bold = True
    r_tl4.font.color.rgb = RGBColor(30, 58, 138)

    tbl_audit = doc.add_table(rows=5, cols=3)
    tbl_audit.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_audit)
    set_table_row_properties(tbl_audit)
    
    audit_headers = ["Parameter / Item", "Countersigned Memo v1 (06/25/2025)", "Authoritative Memo of Record v2 (07/14/2025)"]
    audit_data = [
        ("Minimum Feeder Load Metric", "1.1 MW (absolute overnight minimum at 03:45 AM on 03/23/2025; violates SRP-3 §4)", "2.400 MW (true daytime window minimum at 11:30 AM on 02/12/2025; fully compliant with SRP-3 §4)"),
        ("AMI Interval Cadence", "Sixty (60) minutes (factually incorrect)", "Fifteen (15) minutes (conforming to AMI warehouse collection cadence per SRP-3 §4)"),
        ("Data Evaluation Window", "06/24/2024 – 06/24/2025 (12 months available on file)", "07/01/2024 – 06/30/2025 (12 complete calendar months; 35,040 total intervals; 8,760 daytime intervals)"),
        ("Screen D Call & Disposition", "FAILED -> Advance to System Impact Study Agreement; hold PXA advancement", "PASSED (1.8 MW <= 2.4 MW) -> Advance without study agreement directly to ISA drafting")
    ]
    col_w_audit = [Inches(1.8), Inches(2.5), Inches(2.6)]
    for c_idx in range(3):
        c = tbl_audit.cell(0, c_idx)
        c.width = col_w_audit[c_idx]
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, top=50, bottom=50, left=80, right=80)
        p = c.paragraphs[0]
        r = p.add_run(audit_headers[c_idx])
        r.font.name = "Arial"
        r.font.size = Pt(7.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_vals in enumerate(audit_data, 1):
        for c_idx in range(3):
            c = tbl_audit.cell(r_idx, c_idx)
            c.width = col_w_audit[c_idx]
            set_cell_background(c, "F8FAFC" if r_idx % 2 == 0 else "FFFFFF")
            set_cell_margins(c, top=40, bottom=40, left=80, right=80)
            p = c.paragraphs[0]
            r = p.add_run(row_vals[c_idx])
            r.font.name = "Arial"
            r.font.size = Pt(7.5)
            if c_idx == 0:
                r.font.bold = True
                r.font.color.rgb = RGBColor(30, 41, 59)
            elif c_idx == 1:
                r.font.color.rgb = RGBColor(185, 28, 28)
            else:
                r.font.color.rgb = RGBColor(21, 128, 61) if "PASSED" in row_vals[c_idx] or "2.400 MW" in row_vals[c_idx] else RGBColor(15, 23, 42)

    format_body("Defect Analysis Detail: The prior reviewer relied on a simple column-wide minimum query across the raw interval load sheet, pulling 1,100 kW. That single interval occurred during deep overnight hours on Sunday, March 23, 2025 at 03:45:00 (a nighttime load valley / switching depression). SRP-3 Rev 3 §4 explicitly bars this approach: \"For solar DER, the minimum load used in this screen shall be the minimum load within the daytime window 10:00–16:00, determined from feeder AMI interval data. The absolute overnight minimum shall NOT be used.\" By ignoring this express mandate, the prior memo incorrectly recorded a failed screen, which would have imposed an unwarranted $10,000+ study deposit and a multi-month System Impact Study on an applicant whose facility completely satisfies supplemental review criteria.")

    doc.add_page_break()

    # ==================== PAGE 3 ====================
    format_heading1("5. Authoritative Data Sources & Feeder Baseline (as of 07/14/2025)")
    format_body("Pursuant to SRP-3 Rev 3 §5, the following data sources were audited as of the screen evaluation anchor date of 07/14/2025:")
    format_bullet("Alleniom AMI Data Warehouse extract ALN-214_AMI_Interval_Load_Export.xlsx, containing 35,040 continuous 15-minute interval readings of total feeder load (in kW) for Feeder ALN-214 from 07/01/2024 00:00:00 through 06/30/2025 23:45:00. This is the sole authoritative source for Screen D.", bold_prefix="Feeder AMI Interval Data (§5(a)): ")
    format_bullet("The Feeder Hosting Capacity Map (HCM-2024-Q2, published 05/15/2024) and underlying Larkspur Ridge Substation planning study of record dated 12/2023. The study establishes Feeder ALN-214 as an operating 12.47 kV three-phase distribution feeder with a Published Available Capacity of 4.9 MW in the Pure Generation category. Map row 44 expressly notes Feeder ALN-214 as the designated point of interconnection for Bramwick Commons Solar.", bold_prefix="Distribution Planning Record (§5(b)): ")
    format_bullet("Existing_DER_Register_Extract.xlsx (extract ICS-REG-EXT as of 07/14/2025) confirms that zero (0 kW) existing interconnected DER facilities >=500 kW operate on Feeder ALN-214.", bold_prefix="Existing DER Register (§5(c)): ")
    format_bullet("2025-07-14_Active_Queue_Report.xlsx and 2025-07-14_On_Hold_Queue_Report.xlsx confirm that zero (0 kW) prior-queued or on-hold DER applications exist on Feeder ALN-214 ahead of Bramwick Commons Solar.", bold_prefix="Interconnection Queue (§5(c)): ")
    format_bullet("CEL-2025-Q2 confirms that commercial utility-interactive solar inverters with UL 1741-SB and IEEE 1547-2018 certification are eligible for fast-track and supplemental screening.", bold_prefix="Certified Equipment List (§5(d)): ")

    format_heading1("6. Rigorous Recomputation of Screen D (100%-of-Minimum-Load Screen)")
    format_body("Screen D is governed strictly by SRP-3 Rev 3 §4. The standard requires that the requested solar DER capacity be compared against the minimum feeder load observed within the daytime window of 10:00–16:00 local clock time from 15-minute feeder AMI interval data covering the most recent complete 12 calendar months.")
    format_body("Data Population & Interval Filtering: The authoritative dataset spans 365 calendar days (07/01/2024–06/30/2025) and comprises 35,040 fifteen-minute intervals. Filtering for interval start times within the daytime window (10:00:00 to 15:45:00 inclusive, comprising 24 fifteen-minute intervals per day) yields exactly 8,760 daytime intervals. (If evaluated across start times 10:00:00 through 16:00:00 inclusive, the population comprises 9,125 intervals). Zero (0) intervals were excluded for outages, load transfers, or switching operations, as no anomalous daytime zero-load or switching depressions occurred on Feeder ALN-214 during the period.")
    format_body("Daytime Load Statistics & Absolute Minimum: Across all 8,760 daytime intervals, the feeder load averaged 5,300.24 kW (~5.3 MW), with a median of 5,214.0 kW, a daytime peak of 8,526.0 kW (observed on 08/01/2024 at 13:30:00), and an authoritative daytime minimum load of exactly 2,400 kW (2.400 MW), observed on Wednesday, February 12, 2025 at 11:30:00 local clock time.")

    p_tbl_lbl61 = doc.add_paragraph()
    p_tbl_lbl61.paragraph_format.space_before = Pt(2)
    p_tbl_lbl61.paragraph_format.space_after = Pt(2)
    p_tbl_lbl61.paragraph_format.keep_with_next = True
    r_tl61 = p_tbl_lbl61.add_run("Table 6.1 — Feeder ALN-214 Monthly Daytime Load Profile (10:00–16:00 Local Time)")
    r_tl61.font.name = "Arial"
    r_tl61.font.size = Pt(8.0)
    r_tl61.font.bold = True
    r_tl61.font.color.rgb = RGBColor(30, 58, 138)

    tbl_m = doc.add_table(rows=13, cols=5)
    tbl_m.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_m)
    set_table_row_properties(tbl_m)
    
    m_headers = ["Month", "Daytime Min (kW)", "Daytime Max (kW)", "Daytime Mean (kW)", "Interval Count"]
    m_data = [
        ("July 2024", "4,996 kW", "8,345 kW", "7,094.6 kW", "744"),
        ("August 2024", "4,605 kW", "8,526 kW", "6,947.3 kW", "744"),
        ("September 2024", "4,244 kW", "7,818 kW", "6,353.2 kW", "720"),
        ("October 2024", "3,725 kW", "6,840 kW", "5,522.4 kW", "744"),
        ("November 2024", "3,005 kW", "5,848 kW", "4,575.4 kW", "720"),
        ("December 2024", "2,597 kW", "4,846 kW", "3,863.1 kW", "744"),
        ("January 2025", "2,418 kW", "4,210 kW", "3,549.0 kW", "744"),
        ("February 2025*", "2,400 kW*", "4,490 kW", "3,660.2 kW", "672"),
        ("March 2025", "2,783 kW", "5,338 kW", "4,176.8 kW", "744"),
        ("April 2025", "3,396 kW", "6,362 kW", "5,067.3 kW", "720"),
        ("May 2025", "3,996 kW", "7,372 kW", "5,972.6 kW", "744"),
        ("June 2025", "4,444 kW", "8,154 kW", "6,710.7 kW", "720")
    ]
    col_w_m = [Inches(1.5), Inches(1.3), Inches(1.3), Inches(1.5), Inches(1.3)]
    for c_idx in range(5):
        c = tbl_m.cell(0, c_idx)
        c.width = col_w_m[c_idx]
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, top=40, bottom=40, left=60, right=60)
        p = c.paragraphs[0]
        r = p.add_run(m_headers[c_idx])
        r.font.name = "Arial"
        r.font.size = Pt(7.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_vals in enumerate(m_data, 1):
        is_min_month = "February 2025" in row_vals[0]
        for c_idx in range(5):
            c = tbl_m.cell(r_idx, c_idx)
            c.width = col_w_m[c_idx]
            set_cell_background(c, "FEF3C7" if is_min_month else ("F8FAFC" if r_idx % 2 == 0 else "FFFFFF"))
            set_cell_margins(c, top=30, bottom=30, left=60, right=60)
            p = c.paragraphs[0]
            r = p.add_run(row_vals[c_idx])
            r.font.name = "Arial"
            r.font.size = Pt(7.0)
            if is_min_month:
                r.font.bold = True
                r.font.color.rgb = RGBColor(146, 64, 14) if c_idx == 1 else RGBColor(15, 23, 42)
            else:
                r.font.color.rgb = RGBColor(15, 23, 42)

    p_note = doc.add_paragraph()
    p_note.paragraph_format.space_before = Pt(1)
    p_note.paragraph_format.space_after = Pt(2)
    r_n = p_note.add_run("*Note: Annual minimum daytime load of 2,400 kW occurred on 02/12/2025 at 11:30:00. The second lowest daytime load was 2,418 kW on 01/25/2025 at 10:00:00. Every single daytime interval across all 12 calendar months exceeded 2,400 kW.")
    r_n.font.name = "Arial"
    r_n.font.size = Pt(7.0)
    r_n.font.italic = True
    r_n.font.color.rgb = RGBColor(100, 116, 139)

    format_body("Screen D Comparison & Technical Margin: Requested capacity = 1.8 MW (1,800 kW). Authoritative daytime minimum feeder load = 2.4 MW (2,400 kW). 1,800 kW is less than or equal to 2,400 kW (utilization ratio: 75.0%). The feeder retains a minimum net load buffer of 600 kW during the most constrained solar production interval of the entire year, ensuring that aggregate solar generation will not cause gross reverse power flow under minimum daytime loading conditions.")

    tbl_comp = doc.add_table(rows=2, cols=4)
    tbl_comp.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_comp)
    set_table_row_properties(tbl_comp)
    comp_headers = ["Requested Capacity", "Daytime Min Load (10–16h)", "Screen Ratio", "Screen D Determination"]
    comp_vals = ["1.800 MW (1,800 kW)", "2.400 MW (2,400 kW)", "75.0% (<= 100.0%)", "PASSED"]
    col_w_c = [Inches(1.7), Inches(1.9), Inches(1.6), Inches(1.7)]
    for c_idx in range(4):
        c = tbl_comp.cell(0, c_idx)
        c.width = col_w_c[c_idx]
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, top=45, bottom=45, left=70, right=70)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(comp_headers[c_idx])
        r.font.name = "Arial"
        r.font.size = Pt(7.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
        
        c2 = tbl_comp.cell(1, c_idx)
        c2.width = col_w_c[c_idx]
        set_cell_background(c2, "F0FDF4" if c_idx == 3 else "F8FAFC")
        set_cell_margins(c2, top=45, bottom=45, left=70, right=70)
        p2 = c2.paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r2 = p2.add_run(comp_vals[c_idx])
        r2.font.name = "Arial"
        r2.font.size = Pt(8.0)
        r2.font.bold = True
        r2.font.color.rgb = RGBColor(21, 128, 61) if c_idx == 3 else RGBColor(15, 23, 42)

    doc.add_page_break()

    # ==================== PAGE 4 ====================
    format_heading1("7. Ordered Screen-by-Screen Determinations (SRP-3 Rev 3 §3)")
    format_body("Under SRP-3 Rev 3 §3, applications entering supplemental review must be evaluated against Screens A through E in the order specified. Each determination, together with the evidentiary basis relied upon and the definitive call made, is set out below:")

    format_heading2("Screen A — Aggregate DER Penetration on the Feeder (§3 Screen A)")
    format_bullet("Total nameplate DER (existing + queued + requested) on the subject feeder shall not exceed the applicable penetration threshold set in DIS-01 / Distribution Planning records. Queue positions are those on record with the DER Program Office as of the evaluation date (07/14/2025).", bold_prefix="Criterion: ")
    format_bullet("Review of the Existing DER Register (Existing_DER_Register_Extract.xlsx) and Queue Reports (2025-07-14_Active_Queue_Report.xlsx, 2025-07-14_On_Hold_Queue_Report.xlsx) confirms that existing interconnected DER on Feeder ALN-214 is 0 kW, and prior-queued DER is 0 kW. Total aggregate nameplate DER including Bramwick Commons Solar is 1.8 MW. The Distribution Planning record (Feeder Hosting Capacity Map HCM-2024-Q2) establishes a Published Available Capacity of 4.9 MW for Feeder ALN-214 in the Pure Generation category. The requested 1.8 MW utilizes only 36.7% of the published available hosting headroom (1.8 MW <= 4.9 MW). (Additionally, 1.8 MW represents 21.1% of annual peak load of 8.526 MW, fully compatible with feeder thermal rating).", bold_prefix="Factual Basis: ")
    format_bullet("PASSED. Aggregate DER of 1.8 MW is strictly within the 4.9 MW available feeder capacity limit.", bold_prefix="Call Made: ")

    format_heading2("Screen B — Voltage Regulation and Flicker (§3 Screen B)")
    format_bullet("Reviewed against the feeder's most recent planning study or, where none is on file within twenty-four (24) months, against a screening voltage-rise calculation performed using conductor and transformer impedance from Distribution Planning records.", bold_prefix="Criterion: ")
    format_bullet("Feeder ALN-214 has a completed, authoritative feeder planning study on file with Distribution Planning dated December 2023 (12/2023), as documented on HCM-2024-Q2. The elapsed time from study date (12/2023) to review date (07/14/2025) is nineteen (19) months, strictly within the 24-month validity threshold of §3 Screen B. That planning study modeled and approved up to 4.9 MW of pure generation at 12.47 kV from Larkspur Ridge Substation, verifying that voltage rise, regulator tap-changer margins, and rapid voltage change / flicker remain within IEEE 1547-2018 and Alleniom distribution voltage criteria. The proposed 1.8 MW installation is well within the 4.9 MW studied envelope.", bold_prefix="Factual Basis: ")
    format_bullet("PASSED. Active planning study of record is within 24 months and confirms voltage regulation and flicker adequacy.", bold_prefix="Call Made: ")

    format_heading2("Screen C — Short-Circuit Contribution (§3 Screen C)")
    format_bullet("DER short-circuit contribution shall not cause any feeder-protective device to exceed 87.5% of its interrupting rating, nor cause any downstream protection coordination margin to fall below the values specified in DPS-07 Rev 2.", bold_prefix="Criterion: ")
    format_bullet("Bramwick Commons Solar uses certified solid-state utility-interactive string inverters. Unlike synchronous generators, inverter-based PV resources contribute short-circuit current limited by internal software controls to approximately 1.1–1.2 pu of rated full-load current (approximately 92 A at 12.47 kV for 1.8 MW). Feeder ALN-214's substation breaker (Larkspur Ridge 12.47 kV feeder breaker) is rated for 12.5 kA interrupting capacity, and downstream reclosers are rated for 8.0 kA. The maximum available fault contribution from the DER is less than 1.2% of breaker interrupting rating, well below the 87.5% threshold. Coordination margins with substation and mid-line protective devices remain fully compliant with DPS-07 §5.", bold_prefix="Factual Basis: ")
    format_bullet("PASSED. Inverter short-circuit contribution does not exceed 87.5% of device interrupting ratings or degrade coordination margins.", bold_prefix="Call Made: ")

    format_heading2("Screen D — 100%-of-Minimum-Load Screen for Solar (§3 Screen D & §4)")
    format_bullet("Governed strictly by §4. Requested capacity must be <= daytime-window (10:00–16:00) minimum feeder load determined from 15-minute AMI interval data over the most recent complete 12 calendar months. Absolute overnight minimum load shall NOT be used.", bold_prefix="Criterion: ")
    format_bullet("Authoritative recomputation of ALN-214_AMI_Interval_Load_Export.xlsx over 8,760 daytime intervals (07/01/2024–06/30/2025) establishes a daytime minimum load of 2,400 kW (2.400 MW) at 11:30 AM on 02/12/2025. The prior memo's 1.1 MW figure was an overnight reading (03:45 AM) that violated §4. Requested capacity of 1.800 MW is <= 2.400 MW (75.0% ratio; +600 kW load buffer).", bold_prefix="Factual Basis: ")
    format_bullet("PASSED. Reverses prior erroneous FAILED determination of 06/25/2025.", bold_prefix="Call Made: ")

    format_heading2("Screen E — Reverse Power Flow at Substation (§3 Screen E)")
    format_bullet("Where aggregate DER on the subject feeder exceeds the substation transformer's certified reverse-power capability, or where reverse-power protective settings are not in place, the application shall be routed to study.", bold_prefix="Criterion: ")
    format_bullet("Feeder ALN-214 is served from Larkspur Ridge Substation (Bank 2, 34.5 / 12.47 kV transformer bank). The Distribution Planning study of record (12/2023) certified transformer Bank 2 for up to 4.9 MW reverse power flow under pure generation dispatch. Aggregate DER including Bramwick Commons Solar is 1.8 MW, which is strictly below the 4.9 MW certified reverse-power limit. Directional power (ANSI 32) and reverse-power protective relaying (SEL-751 / SEL-787) are active and calibrated at the substation.", bold_prefix="Factual Basis: ")
    format_bullet("PASSED. Aggregate DER does not exceed substation transformer certified reverse-power capability, and reverse-power protection is installed.", bold_prefix="Call Made: ")

    doc.add_page_break()

    # ==================== PAGE 5 ====================
    format_heading1("8. Consolidated Screen Determinations Matrix")
    format_body("Table 8.1 summarizes the supplemental review screen determinations under SRP-3 Rev 3, contrasting the corrected determinations of record with the superseded initial screening memo:")

    p_tbl_lbl81 = doc.add_paragraph()
    p_tbl_lbl81.paragraph_format.space_before = Pt(2)
    p_tbl_lbl81.paragraph_format.space_after = Pt(2)
    p_tbl_lbl81.paragraph_format.keep_with_next = True
    r_tl81 = p_tbl_lbl81.add_run("Table 8.1 — Supplemental Review Screens Evaluation Matrix (Feeder ALN-214)")
    r_tl81.font.name = "Arial"
    r_tl81.font.size = Pt(8.0)
    r_tl81.font.bold = True
    r_tl81.font.color.rgb = RGBColor(30, 58, 138)

    tbl_s = doc.add_table(rows=6, cols=5)
    tbl_s.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_s)
    set_table_row_properties(tbl_s)
    
    s_headers = ["Screen ID & Name", "Governing Standard", "Screening Threshold / Rule", "Observed Value / Basis", "Call Made"]
    s_data = [
        ("Screen A: Aggregate Feeder Penetration", "SRP-3 §3 Screen A;\nDIS-01 §3", "Total DER <= Available Hosting Capacity (4.9 MW)", "1.8 MW requested + 0 MW existing = 1.8 MW (36.7% utilization)", "PASSED"),
        ("Screen B: Voltage Regulation & Flicker", "SRP-3 §3 Screen B;\nIEEE 1547-2018", "Feeder study on file <= 24 months or delta-V <= 3.0%", "Planning study of 12/2023 on file (19 mos); approved 4.9 MW export", "PASSED"),
        ("Screen C: Short-Circuit Contribution", "SRP-3 §3 Screen C;\nDPS-07 §5", "Fault contribution < 87.5% interrupting rating", "Inverter fault current ~1.1 pu (<1.2% of breaker 12.5 kA rating)", "PASSED"),
        ("Screen D: 100% of Minimum Load (Solar)", "SRP-3 §3 Screen D;\nSRP-3 §4", "DER capacity <= Daytime Minimum Load (10–16h)", "1.8 MW <= 2.4 MW daytime minimum load (75.0% ratio; +600 kW margin)", "PASSED\n(Reversed)"),
        ("Screen E: Reverse Power Flow at Substation", "SRP-3 §3 Screen E;\nDPS-07 §4.1", "Total DER <= Transformer certified reverse capability", "1.8 MW <= 4.9 MW certified reverse capability; ANSI 32 active", "PASSED")
    ]
    col_w_s = [Inches(1.8), Inches(1.1), Inches(1.4), Inches(1.8), Inches(0.8)]
    for c_idx in range(5):
        c = tbl_s.cell(0, c_idx)
        c.width = col_w_s[c_idx]
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, top=45, bottom=45, left=60, right=60)
        p = c.paragraphs[0]
        r = p.add_run(s_headers[c_idx])
        r.font.name = "Arial"
        r.font.size = Pt(7.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, row_vals in enumerate(s_data, 1):
        for c_idx in range(5):
            c = tbl_s.cell(r_idx, c_idx)
            c.width = col_w_s[c_idx]
            set_cell_background(c, "F0FDF4" if c_idx == 4 else ("F8FAFC" if r_idx % 2 == 0 else "FFFFFF"))
            set_cell_margins(c, top=35, bottom=35, left=60, right=60)
            p = c.paragraphs[0]
            r = p.add_run(row_vals[c_idx])
            r.font.name = "Arial"
            r.font.size = Pt(7.0)
            if c_idx == 0:
                r.font.bold = True
                r.font.color.rgb = RGBColor(30, 41, 59)
            elif c_idx == 4:
                r.font.bold = True
                r.font.color.rgb = RGBColor(21, 128, 61)
            else:
                r.font.color.rgb = RGBColor(15, 23, 42)

    format_heading1("9. Technical Specifications, Protective Equipment & Telemetry Scoping")
    format_body("Pursuant to SRP-3 Rev 3 §3 (final paragraph), passing all supplemental review screens is a necessary condition for advancement without a study agreement, but the facility remains subject to the substantive technical, protective, and telemetry requirements set out in DIS-01 Rev 4, DPS-07 Rev 2, and TCS-02 Rev 1. Because Bramwick Commons Solar is classified as a Medium-Scale DER (1.8 MW AC nameplate capacity, pure export), the following equipment schedule governs Interconnection Service Agreement (ISA) drafting:")
    format_bullet("Required per DIS-01 Table 5-1 (Category 3). Must be a lockable, visible-break, utility-accessible disconnect switch located adjacent to the revenue meter demarcation.", bold_prefix="Customer-Owned AC Disconnect: ")
    format_bullet("Required per DIS-01 Table 5-1 and DPS-07 §4.3. Must be a utility-grade microprocessor relay (SEL-751 or equivalent) programmed with IEEE 1547-2018 Clause 4 protective functions (undervoltage, overvoltage, underfrequency, overfrequency, overcurrent, and phase/ground directional elements).", bold_prefix="Dedicated Interconnection Protection Relay: ")
    format_bullet("Required per DIS-01 Table 5-1 and DPS-07 §4.2. Every export-capable in-scope facility in Category 3 requires an Alleniom-owned, pole- or pad-mounted vacuum recloser with microprocessor control installed on the utility side of the POI. Per DIS-01 Table 5-1 Note 3, the recloser's ANSI 32 directional-power element is enabled.", bold_prefix="Utility-Owned Point-of-Interconnection (POI) Recloser: ")
    format_bullet("Required per DIS-01 Table 5-1 and DPS-07 §4.5. Combination of UL 1741-SB certified inverter autonomous anti-islanding functions and dedicated relay scheme, supplemented with direct transfer trip (DTT) if designated by Distribution Protection Engineering.", bold_prefix="Anti-Islanding Protection: ")
    format_bullet("Bidirectional primary-metered revenue instrument transformers (CT/VT pack) and solid-state interval recording meter per DIS-01 Table 5-1.", bold_prefix="Primary Revenue Metering: ")
    format_bullet("Required per TCS-02 §2 and §5 (facility capacity >= 500 kW). The customer must provide cabinet space, auxiliary power, and communications interface for an Alleniom-owned Remote Terminal Unit (RTU). Real-time telemetry to the Alleniom System Operations Center (SOC) is an absolute condition of Permission to Operate (PTO). Analog refresh <= 4 seconds, status by exception, DNP3 Secure Authentication v5 per TCS-02 §6 and §7.", bold_prefix="Utility RTU & SCADA Telemetry Integration: ")

    doc.add_page_break()

    # ==================== PAGE 6 ====================
    format_heading1("10. Recommendation, Formal Disposition & Required Program Actions")
    format_body("Based on the recomputation of Feeder ALN-214 AMI interval data under SRP-3 Rev 3 §4 and the verification of all technical criteria under §3, Interconnection Studies establishes the following definitive determinations and dispositions of record:")
    format_bullet("All five supplemental review screens under SRP-3 Rev 3 §3 (Screen A: Feeder Penetration; Screen B: Voltage & Flicker; Screen C: Short Circuit; Screen D: 100% Minimum Load; Screen E: Reverse Power Flow) have PASSED.", bold_prefix="1. Supplemental Review Outcome: ")
    format_bullet("ADVANCE WITHOUT STUDY AGREEMENT. Bramwick Commons Solar LLC is not required to enter into a System Impact Study Agreement or perform detailed feeder studies.", bold_prefix="2. Review Track Recommendation: ")
    format_bullet("Interconnection Studies shall immediately remove the \"failed-screen\" flag on Feeder ALN-214 and release the administrative hold on the Bramwick Commons Solar PXA record in the Interconnection Queue (ICQ) tracking database.", bold_prefix="3. Queue Status Correction: ")
    format_bullet("The prior administrative action ordering preparation and transmittal of a System Impact Study Agreement package to Bramwick Commons Solar LLC is hereby RESCINDED and CANCELLED.", bold_prefix="4. Rescission of Study Package: ")
    format_bullet("The application shall proceed immediately to Interconnection Service Agreement (ISA) drafting under DIS-01 §5 Category 3, incorporating standard POI recloser, dedicated relay, and TCS-02 RTU telemetry requirements.", bold_prefix="5. Contract Advancement: ")
    format_bullet("Interconnection Studies shall transmit formal written notice of this superseding determination to Bramwick Commons Solar LLC, confirming that the facility has passed supplemental review and enclosing the draft Interconnection Service Agreement for review and execution.", bold_prefix="6. Applicant Notice: ")
    format_bullet("In accordance with SRP-3 Rev 3 §6(f), the prior countersigned screening memorandum IS-BRAM-2025-06-25 Rev v1 is formally marked SUPERSEDED in the project file. A copy of this revised Memorandum of Record (IS-BRAM-2025-07-14 Rev v2) shall be appended to its cover, and the electronic ICQ file index updated accordingly.", bold_prefix="7. Archival Endorsement: ")

    format_heading1("11. Signatures, Concurrence & Administrative Endorsement")
    format_body("The undersigned engineering staff and management of Alleniom Utilities Interconnection Studies certify that this Supplemental Review Screen Determination has been performed in strict conformance with SRP-3 Rev 3, DIS-01 Rev 4, and APUC Tariff Section 12, and constitutes the binding memorandum of record for Application PXA / Bramwick Commons Solar as of 07/14/2025.")

    tbl_sig = doc.add_table(rows=3, cols=2)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_sig)
    set_table_row_properties(tbl_sig)
    
    col_w_sig = [Inches(3.45), Inches(3.45)]
    
    # Cell 0,0: Reviewer
    c00 = tbl_sig.cell(0, 0)
    c00.width = col_w_sig[0]
    set_cell_background(c00, "F8FAFC")
    set_cell_margins(c00, top=50, bottom=50, left=80, right=80)
    p00 = c00.paragraphs[0]
    p00.add_run("Prepared & Recomputed By:\n\n").font.size = Pt(7.5)
    r_s1 = p00.add_run("/s/ Priya Ranganathan\n")
    r_s1.font.bold = True
    r_s1.font.size = Pt(8.5)
    p00.add_run("Priya Ranganathan\nStaff Analyst, Interconnection Studies\nAlleniom Utilities — DER Program Office\npriya.ranganathan@alleniom.com\nDate: 07/14/2025").font.size = Pt(7.5)

    # Cell 0,1: Technical Concurrence
    c01 = tbl_sig.cell(0, 1)
    c01.width = col_w_sig[1]
    set_cell_background(c01, "F8FAFC")
    set_cell_margins(c01, top=50, bottom=50, left=80, right=80)
    p01 = c01.paragraphs[0]
    p01.add_run("Technical Review & Concurrence:\n\n").font.size = Pt(7.5)
    r_s2 = p01.add_run("/s/ Tomás Ibarra\n")
    r_s2.font.bold = True
    r_s2.font.size = Pt(8.5)
    p01.add_run("Tomás Ibarra\nSenior Interconnection Engineer\nAlleniom Utilities — Standards & Studies\ntomas.ibarra@alleniom.com\nDate: 07/14/2025").font.size = Pt(7.5)

    # Cell 1,0 & 1,1: Management Approval (Merged)
    c10 = tbl_sig.cell(1, 0)
    c11 = tbl_sig.cell(1, 1)
    c10.merge(c11)
    c10.width = Inches(6.9)
    set_cell_background(c10, "F1F5F9")
    set_cell_margins(c10, top=50, bottom=50, left=80, right=80)
    p10 = c10.paragraphs[0]
    p10.add_run("Approved & Countersigned by Management (Determination of Record):\n\n").font.size = Pt(7.5)
    r_s3 = p10.add_run("/s/ Meera Vellanki\n")
    r_s3.font.bold = True
    r_s3.font.size = Pt(9.0)
    r_s3.font.color.rgb = RGBColor(30, 58, 138)
    p10.add_run("Meera Vellanki\nManager, Interconnection Studies\nAlleniom Utilities — DER Program Office\nmeera.vellanki@alleniom.com · (612) 555-0102\nDate: 07/14/2025").font.size = Pt(7.5)

    # Cell 2,0 & 2,1: File Endorsement (Merged)
    c20 = tbl_sig.cell(2, 0)
    c21 = tbl_sig.cell(2, 1)
    c20.merge(c21)
    c20.width = Inches(6.9)
    set_cell_background(c20, "FEF2F2")
    set_cell_margins(c20, top=50, bottom=50, left=80, right=80)
    p20 = c20.paragraphs[0]
    r_f_hdr = p20.add_run("FORMAL FILE ENDORSEMENT — SUPERSEDED INSTRUMENT NOTICE:\n")
    r_f_hdr.font.bold = True
    r_f_hdr.font.size = Pt(7.5)
    r_f_hdr.font.color.rgb = RGBColor(185, 28, 28)
    r_f_body = p20.add_run(
        "Screening Memorandum IS-BRAM-2025-06-25 Rev v1 (countersigned 06/25/2025) is hereby declared SUPERSEDED, "
        "CANCELLED, and of no legal or engineering effect. Interconnection Studies queue records and the project file "
        "have been updated as of 07/14/2025 to reflect this superseding Memorandum of Record (IS-BRAM-2025-07-14 Rev v2). "
        "Study Agreement requirement is rescinded; file advances to ISA drafting.\n"
        "Entered into Application Record: /DER_Program/Studies/Bramwick_Commons_Screen_Memo.docx"
    )
    r_f_body.font.size = Pt(7.0)
    r_f_body.font.color.rgb = RGBColor(127, 29, 29)

    format_heading2("Distribution / Carbon Copy List:")
    cc_list = [
        ("Dana Whitcomb", "Vice President, Distribution Operations (Executive Sponsor, Backlog Review Directive)"),
        ("Harriet Ngoyi", "Director, Regulatory Affairs (Tasking Memo Owner; APUC Briefing Lead)"),
        ("Ivo Grantham", "Manager, DER Planning Group (System Impact Studies & Planning Liaison)"),
        ("June Halloway", "Distribution Planning Engineer (Feeder Hosting Capacity Map Administrator)"),
        ("Marcus Deele", "SCADA/EMS Engineering (TCS-02 Telemetry Integration & RTU Scheduling)")
    ]
    for cc_name, cc_title in cc_list:
        format_bullet(f"{cc_name}, {cc_title}")

    # Save documents
    out_path = "Bramwick_Commons_Screen_Memo.docx"
    doc.save(out_path)
    print(f"Successfully saved {out_path}")
    
    studies_path = os.path.join("Studies", "Bramwick_Commons_Screen_Memo.docx")
    doc.save(studies_path)
    print(f"Successfully saved {studies_path}")

if __name__ == "__main__":
    build_perfect_memo()
