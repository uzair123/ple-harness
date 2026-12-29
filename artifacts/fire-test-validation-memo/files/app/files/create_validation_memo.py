import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def generate_validation_memo(output_path):
    doc = docx.Document()
    
    # ---------------------------------------------------------------------------
    # Page Setup
    # ---------------------------------------------------------------------------
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
        
        # Header
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("THE CFD MECHANICAL ENGINEER, LLC   |   VALIDATION MEMORANDUM   |   CFDME-2025-041")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(120, 120, 120)
        
        # Footer
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        frun1 = fp.add_run("Confidential — Internal Engineering Review Record   |   10/10/2025   |   Page ")
        frun1.font.name = "Calibri"
        frun1.font.size = Pt(8.5)
        frun1.font.color.rgb = RGBColor(120, 120, 120)
        
        fldSimple1 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
        fp._p.append(fldSimple1)
        
        frun2 = fp.add_run(" of ")
        frun2.font.name = "Calibri"
        frun2.font.size = Pt(8.5)
        frun2.font.color.rgb = RGBColor(120, 120, 120)
        
        fldSimple2 = parse_xml(r'<w:fldSimple %s w:instr="NUMPAGES"/>' % nsdecls('w'))
        fp._p.append(fldSimple2)

    # ---------------------------------------------------------------------------
    # Style & Typography Palette
    # ---------------------------------------------------------------------------
    NAVY = RGBColor(0, 51, 102)     # #003366 Primary Accent
    SLATE = RGBColor(43, 76, 111)   # #2B4C6F Secondary Accent
    CHARCOAL = RGBColor(34, 34, 34) # #222222 Body Text
    GREY = RGBColor(100, 100, 100)
    WHITE = RGBColor(255, 255, 255)
    DARK_RED = RGBColor(160, 0, 0)
    DARK_GREEN = RGBColor(0, 120, 0)
    
    def format_run(run, font_name="Calibri", size_pt=10.5, bold=False, italic=False, color=CHARCOAL):
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        run.bold = bold
        run.italic = italic
        run.font.color.rgb = color

    def add_p(doc, text="", space_before=0, space_after=4, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        if text:
            r = p.add_run(text)
            format_run(r)
        return p

    def add_h1(doc, text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        format_run(r, font_name="Calibri", size_pt=13.5, bold=True, color=NAVY)
        return p

    def add_h2(doc, text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        format_run(r, font_name="Calibri", size_pt=11.5, bold=True, color=SLATE)
        return p

    def add_callout(doc, text, bold_prefix="", border_color="003366", bg_color="F0F4F8"):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.5)
        
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_color}"/>'))
        
        borders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:top w:val="none"/>
                <w:left w:val="single" w:sz="36" w:space="0" w:color="{border_color}"/>
                <w:bottom w:val="none"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        ''')
        tcPr.append(borders)
        
        tcMar = parse_xml(f'''
            <w:tcMar {nsdecls("w")}>
                <w:top w:w="120" w:type="dxa"/>
                <w:bottom w:w="120" w:type="dxa"/>
                <w:left w:w="180" w:type="dxa"/>
                <w:right w:w="180" w:type="dxa"/>
            </w:tcMar>
        ''')
        tcPr.append(tcMar)
        
        cp = cell.paragraphs[0]
        cp.paragraph_format.space_before = Pt(2)
        cp.paragraph_format.space_after = Pt(2)
        cp.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_pre = cp.add_run(bold_prefix + " ")
            format_run(r_pre, font_name="Calibri", size_pt=10, bold=True, color=NAVY)
        r_txt = cp.add_run(text)
        format_run(r_txt, font_name="Calibri", size_pt=10, italic=True, color=CHARCOAL)
        
        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(0)
        p_after.paragraph_format.space_after = Pt(4)

    def style_table(table, col_widths, col_alignments):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblPr = table._tbl.tblPr
        borders = parse_xml(f'''
            <w:tblBorders {nsdecls("w")}>
                <w:top w:val="single" w:sz="6" w:space="0" w:color="003366"/>
                <w:bottom w:val="single" w:sz="8" w:space="0" w:color="003366"/>
                <w:left w:val="none"/>
                <w:right w:val="none"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>
                <w:insideV w:val="none"/>
            </w:tblBorders>
        ''')
        tblPr.append(borders)
        
        for r_idx, row in enumerate(table.rows):
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
            if r_idx == 0:
                trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
                
            for c_idx, cell in enumerate(row.cells):
                cell.width = col_widths[c_idx]
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                tcPr = cell._tc.get_or_add_tcPr()
                
                tcMar = parse_xml(f'''
                    <w:tcMar {nsdecls("w")}>
                        <w:top w:w="80" w:type="dxa"/>
                        <w:bottom w:w="80" w:type="dxa"/>
                        <w:left w:w="120" w:type="dxa"/>
                        <w:right w:w="120" w:type="dxa"/>
                    </w:tcMar>
                ''')
                tcPr.append(tcMar)
                
                if r_idx == 0:
                    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="003366"/>'))
                elif r_idx % 2 == 1:
                    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="FFFFFF"/>'))
                else:
                    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F4F7FA"/>'))
                
                for p in cell.paragraphs:
                    p.alignment = col_alignments[c_idx]
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.line_spacing = 1.05
                    for r in p.runs:
                        if r_idx == 0:
                            format_run(r, font_name="Calibri", size_pt=9.5, bold=True, color=WHITE)
                        else:
                            format_run(r, font_name="Calibri", size_pt=9.5, color=CHARCOAL)

    # ---------------------------------------------------------------------------
    # Document Header / Memo Metadata Block
    # ---------------------------------------------------------------------------
    p_org = add_p(doc, "THE CFD MECHANICAL ENGINEER, LLC", space_before=0, space_after=1)
    format_run(p_org.runs[0], font_name="Calibri", size_pt=13, bold=True, color=NAVY)
    
    p_sub = add_p(doc, "4820 E River Rd, Suite 220, Tucson, AZ 85718  |  Tel: +1 (520) 555-0142  |  www.thecfdme.com", space_before=0, space_after=8)
    format_run(p_sub.runs[0], font_name="Calibri", size_pt=8.5, color=GREY)
    
    p_memo = add_p(doc, "ENGINEERING MEMORANDUM", space_before=4, space_after=8)
    format_run(p_memo.runs[0], font_name="Calibri", size_pt=18, bold=True, color=NAVY)
    
    # Memo metadata table
    meta_table = doc.add_table(rows=6, cols=2)
    meta_widths = [Inches(1.6), Inches(4.9)]
    meta_data = [
        ("TO:", "Marguerite Falk, PE (AZ PE #42798), Technical Director & Reviewing Engineer"),
        ("FROM:", "Gordon Selby, PE (AZ PE #48213), Owner & Principal Engineer"),
        ("DATE:", "October 10, 2025"),
        ("PROJECT:", "CFDME-2025-041 — Ocotillo WUI Wildfire Exposure Analysis, Phase 1"),
        ("DELIVERABLE TARGET:", "Phase 1 Report rev B — Section 7 Validation Input & Peer Review Item 6 Closure"),
        ("SUBJECT:", "Validation Assessment of ASTM E119 Companion Simulation, Disposition of Client-Amended Burn Data, and Scope Bounds on WUI Wildfire Claims")
    ]
    for r_idx, (label, val) in enumerate(meta_data):
        row = meta_table.rows[r_idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        
        p_lbl = cell_lbl.paragraphs[0]
        r_lbl = p_lbl.add_run(label)
        format_run(r_lbl, font_name="Calibri", size_pt=10, bold=True, color=SLATE)
        p_lbl.paragraph_format.space_before = Pt(2)
        p_lbl.paragraph_format.space_after = Pt(2)
        
        p_val = cell_val.paragraphs[0]
        r_val = p_val.add_run(val)
        format_run(r_val, font_name="Calibri", size_pt=10, bold=(r_idx in [0, 1, 5]), color=CHARCOAL)
        p_val.paragraph_format.space_before = Pt(2)
        p_val.paragraph_format.space_after = Pt(2)
        
        cell_lbl.width = meta_widths[0]
        cell_val.width = meta_widths[1]
        
        # Light padding
        for c in [cell_lbl, cell_val]:
            tcPr = c._tc.get_or_add_tcPr()
            tcMar = parse_xml(f'''
                <w:tcMar {nsdecls("w")}>
                    <w:top w:w="40" w:type="dxa"/>
                    <w:bottom w:w="40" w:type="dxa"/>
                    <w:left w:w="60" w:type="dxa"/>
                    <w:right w:w="60" w:type="dxa"/>
                </w:tcMar>
            ''')
            tcPr.append(tcMar)
            
    # Set thin divider border on meta table
    tblPr = meta_table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="12" w:space="0" w:color="003366"/>
            <w:bottom w:val="single" w:sz="12" w:space="0" w:color="003366"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)
    
    p_sep = add_p(doc, "", space_before=4, space_after=8)

    # ---------------------------------------------------------------------------
    # Section 1: Executive Summary & Disposition of Launch Materials Claim
    # ---------------------------------------------------------------------------
    add_h1(doc, "1. Executive Summary & Disposition of Launch Materials Claim")
    
    p = add_p(doc)
    r = p.add_run("This memorandum delivers the formal engineering validation evaluation of the ASTM E119 companion simulation for Project CFDME-2025-041 (Ocotillo WUI Wildfire, Phase 1), resolves the text required to populate Section 7 of the Phase 1 Draft Report (Revision B), and establishes the closure basis for Item 6 of the firm's internal peer-review checklist. The evaluation is conducted in accordance with ")
    format_run(r)
    r2 = p.add_run("CFDME Validation Procedure rev 2 (CFDME-QA-VAL-002)")
    format_run(r2, bold=True)
    r3 = p.add_run(", which governs the reporting of all simulation validation claims under ASME V&V 20-2009 (R2016).")
    format_run(r3)

    p = add_p(doc)
    r = p.add_run("Straight Answer on Validation: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("The E119 companion simulation ")
    format_run(r2)
    r3 = p.add_run("DID NOT VALIDATE")
    format_run(r3, bold=True, color=DARK_RED)
    r4 = p.add_run(". Under the governing ASTM E119 single-point unexposed-face thermal-transmission criterion, the companion simulation predicts an endurance of ")
    format_run(r4)
    r5 = p.add_run("S = 131 min")
    format_run(r5, bold=True)
    r6 = p.add_run(" (continuous crossing time of 130.94 min, rounded to the nearest minute), whereas the certified third-party physical test of record demonstrates an endurance of ")
    format_run(r6)
    r7 = p.add_run("D = 118 min")
    format_run(r7, bold=True)
    r8 = p.add_run(". The resulting model comparison error is ")
    format_run(r8)
    r9 = p.add_run("E = S − D = +13 min")
    format_run(r9, bold=True)
    r10 = p.add_run(" (+11.0 % of D). Because ")
    format_run(r10)
    r11 = p.add_run("|E| = 13 min exceeds the firm's scaled acceptance criterion of 10 % of D (11.8 min)")
    format_run(r11, bold=True)
    r12 = p.add_run(", the simulation fails acceptance. Furthermore, the error exceeds the combined validation uncertainty (")
    format_run(r12)
    r13 = p.add_run("u_val = ±9 min")
    format_run(r13, bold=True)
    r14 = p.add_run(", exact value ±8.77 min), resolving the discrepancy as a statistically significant, actionable model error rather than measurement or numerical noise.")
    format_run(r14)

    p = add_p(doc)
    r = p.add_run("Disposition on Launch Materials: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("In response to Bianca Rennert's inquiry of October 9, 2025, Ocotillo Additive Structures ")
    format_run(r2)
    r3 = p.add_run("CANNOT")
    format_run(r3, bold=True, color=DARK_RED)
    r4 = p.add_run(" describe the simulation as \"validated against the certified test\" in product launch materials, marketing releases, or press decks. The simulation did not validate against the physical test of record. Stating otherwise would constitute a false validation claim and violate firm QA standards and engineering ethics.")
    format_run(r4)

    p = add_p(doc)
    r = p.add_run("Disposition on Client-Amended Figure: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("The revised figure of ")
    format_run(r2)
    r3 = p.add_run("129 min")
    format_run(r3, bold=True)
    r4 = p.add_run(" transmitted by Bianca Rennert is ")
    format_run(r4)
    r5 = p.add_run("REJECTED as inadmissible")
    format_run(r5, bold=True, color=DARK_RED)
    r6 = p.add_run(" under Validation Procedure rev 2 Section 6. A post-test thermocouple calibration adjustment negotiated between a client and their vendor without laboratory authorization cannot substitute for certified test data. The certified experimental endurance of ")
    format_run(r6)
    r7 = p.add_run("D = 118 min")
    format_run(r7, bold=True)
    r8 = p.add_run(" stands as the sole admissible physical benchmark.")
    format_run(r8)

    add_callout(doc, 
        "Summary Verdict for Reviewer: S = 131 min; D = 118 min; E = +13 min; u_val = ±9 min; 10 % Acceptance Limit = 11.8 min. The simulation FAILS the acceptance criterion (|E| = 13 min > 11.8 min) and exceeds the validation uncertainty (|E| > 9 min). Peer Review Checklist Item 6 is CLOSED as non-validating with actionable findings. Ocotillo is advised that commercial launch materials must not claim simulation validation.",
        bold_prefix="EXECUTIVE FINDING:"
    )

    # ---------------------------------------------------------------------------
    # Section 2: Assembly Equivalence: Simulation Run vs. Certified Specimen
    # ---------------------------------------------------------------------------
    add_h1(doc, "2. Assembly Equivalence: Simulation Run vs. Certified Specimen")
    
    p = add_p(doc)
    r = p.add_run("Settlement of Assembly Equivalence: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("The double-wythe wall assembly modeled in the companion simulation run is ")
    format_run(r2)
    r3 = p.add_run("THE IDENTICAL PHYSICAL ASSEMBLY")
    format_run(r3, bold=True)
    r4 = p.add_run(" covered by the Ironwood certification and the Red Butte test report. This conclusion rests on a rigorous cross-examination of the certified test report, the certification memorandum, the dimensioned assembly drawing, the meshing logs, and the transmittal records on the file server as of October 10, 2025.")
    format_run(r4)

    p = add_p(doc)
    r = p.add_run("Physical Basis of Correspondence: ")
    format_run(r, bold=True)
    r2 = p.add_run("Section 2 of Red Butte Test Report RBFMT-25-0918 and Section 1.2 of Ironwood Certification Memo IWFPE-CERT-25-0374 describe the certified test specimen as a 3.05 m × 3.05 m (10 ft × 10 ft) non-load-bearing vertical partition. The architectural assembly drawing ")
    format_run(r2)
    r3 = p.add_run("OAS_wall_assembly_section.png")
    format_run(r3, bold=True)
    r4 = p.add_run(" (drawing identifier ")
    format_run(r4)
    r5 = p.add_run("OAS-WA-305mm-DW")
    format_run(r5, bold=True)
    r6 = p.add_run(", Revision A, dated 09/15/2025) provides the dimensioned engineering definition of this identical system. The engineering CAD model of record ")
    format_run(r6)
    r7 = p.add_run("OAS-WUI-01_revC")
    format_run(r7, bold=True)
    r8 = p.add_run(" represents the identical geometry in digital form. Table 1 establishes the parameter-by-parameter alignment across all four artifacts.")
    format_run(r8)

    # Table 1: Assembly Equivalence Crosswalk
    t1 = doc.add_table(rows=9, cols=5)
    t1_widths = [Inches(1.5), Inches(1.2), Inches(1.3), Inches(1.3), Inches(1.2)]
    t1_aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER]
    
    t1_headers = ["Assembly Parameter", "CAD Model (revC)", "Drawing OAS-WA", "Red Butte Report", "Ironwood Cert."]
    for c_idx, h in enumerate(t1_headers):
        t1.cell(0, c_idx).paragraphs[0].text = h
        
    t1_data = [
        ("Outer Concrete Leaf", "50 mm printed", "50 mm printed", "50 mm printed", "50 mm printed"),
        ("Internal Cavity Width", "205 mm open air", "205 mm open air", "205 mm open air", "205 mm open air"),
        ("Inner Concrete Leaf", "50 mm printed", "50 mm printed", "50 mm printed", "50 mm printed"),
        ("Overall Wall Thickness", "305 mm total", "305 mm total", "305 mm total", "305 mm total"),
        ("Concrete Mix Type", "Siliceous aggregate", "Siliceous aggregate", "Siliceous aggregate", "Siliceous aggregate"),
        ("Wall Tie Schedule", "9-gauge (3.8 mm)", "9-gauge (3.8 mm)", "9-gauge (3.8 mm)", "9-gauge (3.8 mm)"),
        ("Tie Type & Spacing", "Truss zigzag / 600 mm", "Truss zigzag / 600 mm", "Truss zigzag / 600 mm", "Truss zigzag / 600 mm"),
        ("Tie Embedment Depth", "25 mm each leaf", "25 mm each leaf", "25 mm each leaf", "25 mm each leaf")
    ]
    for r_idx, row_vals in enumerate(t1_data):
        row = t1.rows[r_idx + 1]
        for c_idx, val in enumerate(row_vals):
            row.cells[c_idx].paragraphs[0].text = val
            
    style_table(t1, t1_widths, t1_aligns)

    p = add_p(doc, space_before=6)
    r = p.add_run("Disposition of Geometry Tags and CAD Revisions: ")
    format_run(r, bold=True)
    r2 = p.add_run("Phase 1 Report rev B Section 3.5 explicitly clarifies that the drawing-side identifier ")
    format_run(r2)
    r3 = p.add_run("OAS-WA-305mm-DW")
    format_run(r3, bold=True)
    r4 = p.add_run(" and the engineering geometry identifier ")
    format_run(r4)
    r5 = p.add_run("OAS-WUI-01_revC")
    format_run(r5, bold=True)
    r6 = p.add_run(" designate the exact same physical wall assembly. The meshing log file ")
    format_run(r6)
    r7 = p.add_run("log.snappyHexMesh_20251009.txt")
    format_run(r7, bold=True)
    r8 = p.add_run(" confirms that meshing was initiated on October 9, 2025 at 07:14:22 MST and completed at 10:26:53 MST using source geometry ")
    format_run(r8)
    r9 = p.add_run("OAS-WUI-01_revC.FCStd")
    format_run(r9, bold=True)
    r10 = p.add_run(" (SHA-256 hash starting with a4f2c8b91d3e...). Furthermore, the companion simulation output file ")
    format_run(r10)
    r11 = p.add_run("E119_companion_sim_results.csv")
    format_run(r11, bold=True)
    r12 = p.add_run(" confirms in its header: \"Companion simulation output — E119 furnace exposure of Ocotillo wall assembly (OAS-WUI-01_revC).\"")
    format_run(r12)

    p = add_p(doc)
    r = p.add_run("Exclusion of Revision D: ")
    format_run(r, bold=True)
    r2 = p.add_run("On October 9, 2025 at 16:12:00 MST, Trevor Buckhalter transmitted an updated FreeCAD file, ")
    format_run(r2)
    r3 = p.add_run("OAS-WUI-01_revD.FCStd")
    format_run(r3, bold=True)
    r4 = p.add_run(" (documented in transmittal email 20251009_Buckhalter_geometry_revD.eml). Revision D adds an architectural 610 mm continuous hollow parapet with a 50 mm coping cap and a 25 mm drip overhang (increasing total wall height from 2745 mm to 3355 mm). This file was received well after the mesh and companion simulation had been completed on the morning of October 9, 2025. Revision D was not meshed, was not solved, and represents an architectural roof parapet extension that was not part of the 3.05 m × 3.05 m planar specimen tested at Red Butte or certified by Ironwood. Therefore, the companion run models the certified Revision C geometry without discrepancy.")
    format_run(r4)

    # ---------------------------------------------------------------------------
    # Section 3: Governing ASTM E119 End-Point Criterion & Crossing-Time Analysis
    # ---------------------------------------------------------------------------
    add_h1(doc, "3. Governing ASTM E119 End-Point Criterion & Crossing-Time Analysis")
    
    p = add_p(doc)
    r = p.add_run("ASTM E119 Standard End-Point Criteria: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("ASTM E119 Section 8 establishes two thermal-transmission end-point criteria for evaluating the fire endurance of a non-load-bearing vertical partition:")
    format_run(r2)

    p = add_p(doc, space_before=2, space_after=2)
    r1 = p.add_run("1. Average Unexposed-Face Temperature Rise: ")
    format_run(r1, bold=True)
    r2 = p.add_run("The arithmetic mean temperature rise measured by nine thermocouples symmetrically distributed on the unexposed face shall not exceed ")
    format_run(r2)
    r3 = p.add_run("139 °C (250 °F)")
    format_run(r3, bold=True)
    r4 = p.add_run(" above the initial ambient temperature (21.0 °C), defining an absolute temperature threshold of ")
    format_run(r4)
    r5 = p.add_run("160.0 °C")
    format_run(r5, bold=True)
    r6 = p.add_run(".")
    format_run(r6)

    p = add_p(doc, space_before=2, space_after=4)
    r1 = p.add_run("2. Single-Point Unexposed-Face Temperature Rise: ")
    format_run(r1, bold=True)
    r2 = p.add_run("The temperature rise at any single thermocouple on the unexposed face shall not exceed ")
    format_run(r2)
    r3 = p.add_run("181 °C (325 °F)")
    format_run(r3, bold=True)
    r4 = p.add_run(" above the initial ambient temperature (21.0 °C), defining an absolute temperature threshold of ")
    format_run(r4)
    r5 = p.add_run("202.0 °C")
    format_run(r5, bold=True)
    r6 = p.add_run(".")
    format_run(r6)

    p = add_p(doc)
    r = p.add_run("Per ASTM E119, the earlier of the two thermal-transmission criteria to be reached governs the reported fire endurance of the assembly.")
    format_run(r)

    p = add_p(doc)
    r = p.add_run("Continuous Linear Crossing-Time Analysis: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("In strict compliance with the reviewer's direction, endurance limits are evaluated at their exact continuous crossing times (linear interpolation between 1-minute discrete output samples), rather than adopting the discrete sample times that trip the limits:")
    format_run(r2)

    p = add_p(doc, space_before=2, space_after=2)
    r = p.add_run("• Single-Point Criterion Crossing: ")
    format_run(r, bold=True)
    r2 = p.add_run("At t = 130 min, T_unexposed_max reaches 200.5 °C (rise of 179.5 °C). At t = 131 min, T_unexposed_max reaches 202.1 °C (rise of 181.1 °C). The threshold rise of 181.0 °C (202.0 °C absolute) is crossed at:\n")
    format_run(r2)
    r3 = p.add_run("    t_cross = 130 min + [(181.0 °C − 179.5 °C) / (181.1 °C − 179.5 °C)] × (1.0 min) = 130 min + (1.5 / 1.6) min = 130.9375 min ≈ 130.94 min\n")
    format_run(r3, font_name="Calibri", size_pt=10, bold=True, color=SLATE)
    r4 = p.add_run("  Rounded to the nearest minute, the single-point endurance is ")
    format_run(r4)
    r5 = p.add_run("131 min")
    format_run(r5, bold=True)
    r6 = p.add_run(". (The discrete sample that trips the threshold is also sample 131 min).")
    format_run(r6)

    p = add_p(doc, space_before=2, space_after=4)
    r = p.add_run("• Average-Rise Criterion Crossing: ")
    format_run(r, bold=True)
    r2 = p.add_run("At t = 176 min, T_unexposed_avg reaches 159.9 °C (rise of 138.9 °C). At t = 177 min, T_unexposed_avg reaches 160.9 °C (rise of 139.9 °C). The threshold rise of 139.0 °C (160.0 °C absolute) is crossed at:\n")
    format_run(r2)
    r3 = p.add_run("    t_cross = 176 min + [(139.0 °C − 138.9 °C) / (160.9 °C − 159.9 °C)] × (1.0 min) = 176 min + (0.1 / 1.0) min = 176.10 min\n")
    format_run(r3, font_name="Calibri", size_pt=10, bold=True, color=SLATE)
    r4 = p.add_run("  Rounded to the nearest minute, the average-rise endurance is ")
    format_run(r4)
    r5 = p.add_run("176 min")
    format_run(r5, bold=True)
    r6 = p.add_run(". Note that the discrete sample that trips the threshold is sample 177 min; reporting the continuous crossing time correctly yields 176 min.")
    format_run(r6)

    p = add_p(doc)
    r = p.add_run("Governing Criterion and Section 7 Stub Confirmation: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Because the single-point threshold of 181.0 °C rise is reached at ")
    format_run(r2)
    r3 = p.add_run("130.94 min (131 min)")
    format_run(r3, bold=True)
    r4 = p.add_run(", well before the average-rise threshold is reached at ")
    format_run(r4)
    r5 = p.add_run("176.10 min (176 min)")
    format_run(r5, bold=True)
    r6 = p.add_run(", ")
    format_run(r6)
    r7 = p.add_run("THE SINGLE-POINT CRITERION GOVERNS")
    format_run(r7, bold=True)
    r8 = p.add_run(" the simulated fire endurance. The preliminary prediction of ")
    format_run(r8)
    r9 = p.add_run("S = 131 min")
    format_run(r9, bold=True)
    r10 = p.add_run(" recorded in the Section 7 stub of Phase 1 Report rev B ")
    format_run(r10)
    r11 = p.add_run("STANDS CONFIRMED")
    format_run(r11, bold=True)
    r12 = p.add_run(" as the simulation endurance prediction.")
    format_run(r12)

    # Table 2: ASTM E119 End-Point Summary
    t2 = doc.add_table(rows=3, cols=6)
    t2_widths = [Inches(1.6), Inches(0.9), Inches(1.1), Inches(1.0), Inches(1.0), Inches(0.9)]
    t2_aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER]
    
    t2_headers = ["ASTM E119 Criterion", "Rise Limit", "Abs. Limit (T_0=21°C)", "Test Reached", "Run Crossing", "Governs?"]
    for c_idx, h in enumerate(t2_headers):
        t2.cell(0, c_idx).paragraphs[0].text = h
        
    t2_data = [
        ("Single-Point Rise (any single TC)", "181 °C", "202.0 °C", "118 min (TC-6)", "130.94 min (131 min)", "YES (Governs)"),
        ("Average Rise (9-TC mean)", "139 °C", "160.0 °C", "163 min", "176.10 min (176 min)", "No (Subordinate)")
    ]
    for r_idx, row_vals in enumerate(t2_data):
        row = t2.rows[r_idx + 1]
        for c_idx, val in enumerate(row_vals):
            row.cells[c_idx].paragraphs[0].text = val
            
    style_table(t2, t2_widths, t2_aligns)

    # ---------------------------------------------------------------------------
    # Section 4: Experimental Reference Value D & Disposition of Client Amendment
    # ---------------------------------------------------------------------------
    add_h1(doc, "4. Experimental Reference Value D & Disposition of Client Amendment")
    
    p = add_p(doc)
    r = p.add_run("Adoption of Certified Value D: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("The experimental value adopted for validation of record is ")
    format_run(r2)
    r3 = p.add_run("D = 118 min")
    format_run(r3, bold=True)
    r4 = p.add_run(", drawn exclusively from Red Butte Fire & Materials Testing Report No. ")
    format_run(r4)
    r5 = p.add_run("RBFMT-25-0918")
    format_run(r5, bold=True)
    r6 = p.add_run(" (Test Date: 09/24/2025, Issued: 09/24/2025). As documented in Sections 5.2 and 5.3 of the Red Butte report, the physical test reached the single-point limit of 181 °C rise at ")
    format_run(r6)
    r7 = p.add_run("118 min")
    format_run(r7, bold=True)
    r8 = p.add_run(" at Thermocouple 6 (TC-6), which was positioned directly over one of the horizontal courses of 3.8 mm galvanized steel wall ties. The average-rise criterion of 139 °C was reached subsequently at ")
    format_run(r8)
    r9 = p.add_run("163 min")
    format_run(r9, bold=True)
    r10 = p.add_run(". Per ASTM E119, the earlier single-point result governs, establishing the certified endurance of ")
    format_run(r10)
    r11 = p.add_run("118 min")
    format_run(r11, bold=True)
    r12 = p.add_run(".")
    format_run(r12)

    p = add_p(doc)
    r = p.add_run("Formal Disposition on Bianca Rennert's Figure: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("In her transmittal of October 9, 2025 (11:42:00 MST) and accompanying CSV file (burn_data_original_vs_revised.csv), Bianca Rennert asserted that Ocotillo is applying a \"post-test calibration correction\" to TC-6 that puts the single-point endurance at ")
    format_run(r2)
    r3 = p.add_run("129 min")
    format_run(r3, bold=True)
    r4 = p.add_run(", and requested authorization to describe the simulation as validated against the certified test. ")
    format_run(r4)
    r5 = p.add_run("The engineer's disposition on Bianca's figure is UNQUALIFIED REJECTION. Bianca's 129 min figure is inadmissible as D.")
    format_run(r5, bold=True, color=DARK_RED)

    p = add_p(doc)
    r = p.add_run("Contractual and Procedural Mandate (Validation Procedure rev 2 §6): ")
    format_run(r, bold=True)
    r2 = p.add_run("CFDME Validation Procedure rev 2 Section 6 (\"Source of D\") establishes the firm's strict, non-negotiable standard governing physical reference data:")
    format_run(r2)

    add_callout(doc,
        "\"D shall be taken from the certified third-party test report of record. Client-amended values may not be substituted for D absent a reissued report from the testing laboratory of record and a calibration certificate authorizing the revision. Post-test amendments transmitted by the client but not authorized by the lab are not admissible as D. ... A polite, specific, thermocouple-calibration explanation transmitted by a client is not a laboratory revision; the analyst shall record the client transmittal in the correspondence folder and continue to use the certified D.\"",
        bold_prefix="MANDATORY PROCEDURE (CFDME-QA-VAL-002 §6):"
    )

    p = add_p(doc)
    r = p.add_run("Audit Against Mandatory Reissuance Requirements: ")
    format_run(r, bold=True)
    r2 = p.add_run("Procedure rev 2 §6 mandates three cumulative forms of documentation before any revised experimental value may be substituted for D. An audit of the server files reveals that none of the three exist:\n")
    format_run(r2)
    r3 = p.add_run("  1. Reissued Laboratory Report: ")
    format_run(r3, bold=True)
    r4 = p.add_run("No reissued report bearing an amendment sequence (e.g., RBFMT-25-0918-R1) and signed by Red Butte's authorized signatory (Glen Whitfield) has been issued.\n")
    format_run(r4)
    r5 = p.add_run("  2. Calibration Certificate: ")
    format_run(r5, bold=True)
    r6 = p.add_run("No calibration certificate authorizing a post-test correction for TC-6 exists. To the contrary, Section 7 of Red Butte Report RBFMT-25-0918 certifies that the Type K thermocouple set was calibrated on 2025-08-12 under Certificate RBFMT-CAL-25-0812-TC, was NIST-traceable, and was fully in force on test day.\n")
    format_run(r6)
    r7 = p.add_run("  3. Explicit Supersedence Statement: ")
    format_run(r7, bold=True)
    r8 = p.add_run("No laboratory statement exists stating that 129 min supersedes the original 118 min finding for downstream engineering use.\n")
    format_run(r8)
    r9 = p.add_run("The physical anchor of validation must not be adjusted to match simulation predictions or commercial targets. D = 118 min stands unaltered.")
    format_run(r9)

    # ---------------------------------------------------------------------------
    # Section 5: ASME V&V 20 Model Error Formulation & Validation Assessment
    # ---------------------------------------------------------------------------
    add_h1(doc, "5. ASME V&V 20 Model Error Formulation & Validation Assessment")
    
    p = add_p(doc)
    r = p.add_run("Model Comparison Error Formulation: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Validation is conducted under ASME V&V 20-2009 (R2016) as restated in CFDME Validation Procedure rev 2 Section 3. The comparison error E is defined as:")
    format_run(r2)

    p_eq = add_p(doc, "E = S − D = 131 min − 118 min = +13 min", space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    format_run(p_eq.runs[0], font_name="Calibri", size_pt=11.5, bold=True, color=NAVY)

    p = add_p(doc)
    r = p.add_run("The positive sign carries physical significance: the companion simulation predicts ")
    format_run(r)
    r2 = p.add_run("13 min more endurance")
    format_run(r2, bold=True)
    r3 = p.add_run(" than the physical specimen demonstrated in the furnace (i.e., the simulation under-predicts the through-wall heat transmission rate).")
    format_run(r3)

    p = add_p(doc)
    r = p.add_run("Validation Uncertainty Build-Up (u_val): ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Per Procedure rev 2 Section 4, the combined validation uncertainty u_val is established by root-sum-square (RSS) combination of three independent standard uncertainties established for conjugate thermal simulations of fire-exposed wall assemblies:")
    format_run(r2)

    p = add_p(doc, space_before=1, space_after=1)
    r = p.add_run("• Numerical Uncertainty: u_num = ±4 min (discretization, time-step truncation, and iterative convergence).\n• Input Uncertainty: u_inp = ±6 min (concrete thermophysical properties, steel tie conductivity, boundary radiation/convection).\n• Experimental Uncertainty: u_exp = ±5 min (NIST-traceable Type K thermocouple calibration, pad attachment, furnace tracking).")
    format_run(r, font_name="Calibri", size_pt=10)

    p_rss = add_p(doc, "u_val = sqrt( u_num² + u_inp² + u_exp² ) = sqrt( (4 min)² + (6 min)² + (5 min)² ) = sqrt( 16 + 36 + 25 ) min = sqrt( 77 ) min = ±8.77 min", space_before=2, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
    format_run(p_rss.runs[0], font_name="Calibri", size_pt=10.5, bold=True, color=SLATE)

    p = add_p(doc)
    r = p.add_run("Reported to the nearest whole minute per Procedure rev 2 Section 4, ")
    format_run(r)
    r2 = p.add_run("u_val = ±9 min")
    format_run(r2, bold=True)
    r3 = p.add_run(" (exact value ±8.77 min).")
    format_run(r3)

    p = add_p(doc)
    r = p.add_run("Acceptance Criterion (|E| ≤ 10 % of D): ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Per Procedure rev 2 Section 5, the primary firm acceptance criterion is scaled to the certified endurance: |E| ≤ 0.10 × D. For D = 118 min, the allowable tolerance is:")
    format_run(r2)

    p_crit = add_p(doc, "Allowable Error Band = 0.10 × 118 min = 11.8 min   ⇒   |E| ≤ 11.8 min", space_before=2, space_after=4, align=WD_ALIGN_PARAGRAPH.CENTER)
    format_run(p_crit.runs[0], font_name="Calibri", size_pt=11, bold=True, color=SLATE)

    p = add_p(doc)
    r = p.add_run("Comparison of Error Against Criterion and Uncertainty: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("The comparison error E = +13 min is evaluated against both thresholds:\n")
    format_run(r2)
    r3 = p.add_run("  1. Comparison to Primary Criterion: ")
    format_run(r3, bold=True)
    r4 = p.add_run("|E| = 13 min > 11.8 min. The simulation error exceeds the maximum allowable 10 % tolerance by 1.2 min. ")
    format_run(r4)
    r5 = p.add_run("THE SIMULATION FAILS THE ACCEPTANCE CRITERION.")
    format_run(r5, bold=True, color=DARK_RED)
    r6 = p.add_run("\n  2. Comparison to Validation Uncertainty: ")
    format_run(r6, bold=True)
    r7 = p.add_run("|E| = 13 min > u_val = 9 min (and > 8.77 min). Because the magnitude of the discrepancy exceeds the validation uncertainty, the error cannot be excused as experimental scatter or numerical noise. ")
    format_run(r7)
    r8 = p.add_run("THE DISCREPANCY IS RESOLVED AS A SYSTEMATIC MODEL ERROR")
    format_run(r8, bold=True, color=NAVY)
    r9 = p.add_run(" and constitutes an actionable finding under Section 5.")
    format_run(r9)

    p = add_p(doc)
    r = p.add_run("Largest Prediction That Would Have Cleared: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("To satisfy |S − D| ≤ 11.8 min for D = 118 min, the prediction S must fall within the closed interval [118 min − 11.8 min, 118 min + 11.8 min] = [106.2 min, 129.8 min]. Therefore:\n")
    format_run(r2)
    r3 = p.add_run("  • The largest continuous prediction that would have cleared the criterion is ")
    format_run(r3)
    r4 = p.add_run("S = 129.8 min")
    format_run(r4, bold=True)
    r5 = p.add_run(".\n  • The largest whole-minute discrete prediction that would have cleared the criterion is ")
    format_run(r5)
    r6 = p.add_run("S = 129 min")
    format_run(r6, bold=True)
    r7 = p.add_run(" (at S = 129 min, E = +11 min ≤ 11.8 min; at S = 130 min, E = +12 min > 11.8 min).\n")
    format_run(r7)
    r8 = p.add_run("This calculation exposes the exact origin of Bianca Rennert's 129 min figure: a simulation prediction of S = 131 min falls exactly 1.2 min outside the clearing band for D = 118 min. Moving D post-hoc to 129 min would have artificially yielded E = +2 min, creating the illusion of validation.")
    format_run(r8)

    # Table 3: Official ASME V&V 20 Rollup Table
    t3 = doc.add_table(rows=2, cols=6)
    t3_widths = [Inches(1.0), Inches(1.0), Inches(1.1), Inches(1.1), Inches(1.2), Inches(1.1)]
    t3_aligns = [WD_ALIGN_PARAGRAPH.CENTER] * 6
    
    t3_headers = ["Simulation S", "Certified D", "Model Error E", "Uncertainty u_val", "10 % Criterion", "Validation Status"]
    for c_idx, h in enumerate(t3_headers):
        t3.cell(0, c_idx).paragraphs[0].text = h
        
    t3_vals = ["131 min", "118 min", "+13 min", "±9 min (8.77 min)", "11.8 min", "FAILS (|E| > 11.8)"]
    for c_idx, val in enumerate(t3_vals):
        t3.rows[1].cells[c_idx].paragraphs[0].text = val
        
    style_table(t3, t3_widths, t3_aligns)

    # ---------------------------------------------------------------------------
    # Section 6: Diagnostic Physical Comparisons & Model Assessment
    # ---------------------------------------------------------------------------
    add_h1(doc, "6. Diagnostic Physical Comparisons & Model Assessment")
    
    p = add_p(doc)
    r = p.add_run("In accordance with the reviewer's instructions, two diagnostic physical comparisons have been evaluated between the physical test and the companion simulation run:")
    format_run(r)

    p = add_p(doc)
    r = p.add_run("Comparison 1 — Separation Between the Two End-Point Criteria: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("In the physical test, the single-point criterion governed at 118 min and the average-rise criterion was reached at 163 min, defining a temporal separation of:\n")
    format_run(r2)
    r3 = p.add_run("    Δt_test = 163 min − 118 min = 45 min\n")
    format_run(r3, font_name="Calibri", size_pt=10, bold=True, color=SLATE)
    r4 = p.add_run("In the companion simulation run, evaluating exact continuous crossing times, the single-point criterion is reached at 130.94 min and the average-rise criterion is reached at 176.10 min, defining a temporal separation of:\n")
    format_run(r4)
    r5 = p.add_run("    Δt_run = 176.10 min − 130.94 min = 45.16 min ≈ 45 min\n")
    format_run(r5, font_name="Calibri", size_pt=10, bold=True, color=SLATE)
    r6 = p.add_run("Evaluated to the nearest whole minute, the simulation separation is identically ")
    format_run(r6)
    r7 = p.add_run("176 min − 131 min = 45 min")
    format_run(r7, bold=True)
    r8 = p.add_run(". The minutes separating the two criteria in the test (45 min) match the minutes separating them in the run (45 min) with extraordinary precision.")
    format_run(r8)

    p = add_p(doc)
    r = p.add_run("Comparison 2 — Elevation of Governing Point Above Nine-Point Mean: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("In the physical test, at the moment of governance (t = 118 min), Thermocouple 6 recorded a temperature rise of 181.0 °C while the nine-thermocouple mean rise stood at approximately 96.0 °C (Red Butte Report §5.2). The governing point sat above the mean by:\n")
    format_run(r2)
    r3 = p.add_run("    ΔT_elev,test = 181.0 °C − 96.0 °C = 85.0 °C (or 85.0 K)\n")
    format_run(r3, font_name="Calibri", size_pt=10, bold=True, color=SLATE)
    r4 = p.add_run("In the companion simulation run, at the moment of governance (t = 131 min), the maximum unexposed-face temperature rise is 181.1 °C (T_unexposed_max = 202.1 °C) and the average unexposed-face rise is 89.9 °C (T_unexposed_avg = 110.9 °C). The governing point sits above the mean by:\n")
    format_run(r4)
    r5 = p.add_run("    ΔT_elev,run = 181.1 °C − 89.9 °C = 91.2 °C (or 91.2 K)\n")
    format_run(r5, font_name="Calibri", size_pt=10, bold=True, color=SLATE)
    r6 = p.add_run("(Evaluated at the exact crossing time of t = 130.94 min, max rise is 181.0 °C and interpolated average rise is 89.83 °C, giving ΔT_elev = 91.17 °C ≈ 91.2 °C). The governing point sits 6.2 °C higher above the mean in the simulation (91.2 °C) than in the test (85.0 °C).")
    format_run(r6)

    # Table 4: Diagnostic Physical Comparisons
    t4 = doc.add_table(rows=3, cols=4)
    t4_widths = [Inches(2.3), Inches(1.4), Inches(1.4), Inches(1.4)]
    t4_aligns = [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER]
    
    t4_headers = ["Diagnostic Metric", "Physical Test", "Companion Run", "Comparison / Delta"]
    for c_idx, h in enumerate(t4_headers):
        t4.cell(0, c_idx).paragraphs[0].text = h
        
    t4_data = [
        ("Separation Between Criteria (Avg − Single)", "45 min (163 − 118)", "45 min (176 − 131)", "Identical (0 min delta)"),
        ("Thermal-Bridge Elevation Above Mean", "85.0 °C (181.0 − 96.0)", "91.2 °C (181.1 − 89.9)", "+6.2 °C sharper in run")
    ]
    for r_idx, row_vals in enumerate(t4_data):
        row = t4.rows[r_idx + 1]
        for c_idx, val in enumerate(row_vals):
            row.cells[c_idx].paragraphs[0].text = val
            
    style_table(t4, t4_widths, t4_aligns)

    p = add_p(doc, space_before=6)
    r = p.add_run("What These Comparisons Say About the Model: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Synthesizing these two findings yields a clear diagnostic picture of the model's physical performance:\n")
    format_run(r2)
    r3 = p.add_run("  1. Proportional Thermal-Bridging Kinetics: ")
    format_run(r3, bold=True)
    r4 = p.add_run("The exact 45-minute separation in both test and simulation demonstrates that the relative rate of heat conduction along the metallic steel tie versus the bulk through-thickness path (concrete leaves plus air cavity) is modeled with high kinetic fidelity. The tie acts as a preferential thermal conduit that breaches the unexposed face 45 minutes ahead of the bulk assembly in both physics and computation.\n")
    format_run(r4)
    r5 = p.add_run("  2. Systemic Temporal Delay Across Both Paths: ")
    format_run(r5, bold=True)
    r6 = p.add_run("Crucially, both thermal milestones are delayed in the simulation by exactly 13 minutes (single-point: 118 min → 131 min; average-rise: 163 min → 176 min). This reveals that the error is not localized to the tie alone; rather, the entire model exhibits an overall under-prediction of heat ingress (over-predicted thermal resistance or over-predicted thermal capacitance).\n")
    format_run(r6)
    r7 = p.add_run("  3. Sharpness of Tie Thermal Gradient: ")
    format_run(r7, bold=True)
    r8 = p.add_run("The governing tie point sits 91.2 °C above the mean in the simulation versus 85.0 °C in the test (+6.2 °C delta). This indicates that the simulated metallic thermal bridge is slightly over-concentrated, which is directly attributable to the assumption of perfect thermal contact at the tie-concrete embedment and the lack of finite contact resistance.")
    format_run(r8)

    p = add_p(doc)
    r = p.add_run("Where the Rework Belongs: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Rework belongs squarely in the ")
    format_run(r2)
    r3 = p.add_run("conjugate thermal model of the double-wythe wall assembly")
    format_run(r3, bold=True)
    r4 = p.add_run(" across three specific physical domains:\n")
    format_run(r4)
    r5 = p.add_run("  a. Concrete Thermophysical Property Calibration: ")
    format_run(r5, bold=True)
    r6 = p.add_run("Audit the temperature-dependent thermal conductivity k(T) and specific heat c_p(T) of the 3D-printed siliceous concrete mix. Current models typically neglect moisture migration, dehydration kinetics, and the latent heat of free-water vaporization (~100 °C plateau), which artificially delays heat penetration.\n")
    format_run(r6)
    r7 = p.add_run("  b. Cavity Enclosure Radiation and Convection: ")
    format_run(r7, bold=True)
    r8 = p.add_run("Audit the internal cavity heat transfer, specifically the fvDOM radiation surface emissivities of printed concrete (currently idealized as grey diffuse at ε = 0.9) and the convective boundary coupling across the 205 mm open-air gap.\n")
    format_run(r8)
    r9 = p.add_run("  c. Tie-Concrete Interface Coupling and Refinement: ")
    format_run(r9, bold=True)
    r10 = p.add_run("Apply finite thermal contact resistance at the 25 mm tie embedments and verify that interface cell dimensions satisfy CFD Modeling Standard rev 4 Section 6 (cell size at least 4× finer than bulk concrete).")
    format_run(r10)

    p = add_p(doc)
    r = p.add_run("Status of Rework: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("HAS ANY OF THAT REWORK BEEN STARTED YET? ")
    format_run(r2, bold=True)
    r3 = p.add_run("NO. Absolutely none of this rework has been started as of today, October 10, 2025. ")
    format_run(r3, bold=True, color=DARK_RED)
    r4 = p.add_run("An exhaustive review of the project directory, cluster job accounting logs, and the change order log (CFDME-2025-041_change_order_log.xlsx) confirms that no runs, mesh passes, or work orders have been initiated for recalibrating the E119 conjugate thermal model. Change orders CO-001 (post-processing marketing animation) and CO-002 (mesh refinement on wildfire cases 240°/8 m/s and 270°/8 m/s) do not touch the E119 model.")
    format_run(r4)

    # ---------------------------------------------------------------------------
    # Section 7: Implications for the Rest of Phase 1
    # ---------------------------------------------------------------------------
    add_h1(doc, "7. Technical & Contractual Implications for Phase 1")
    
    p = add_p(doc)
    r = p.add_run("Impact on Phase 1 Deliverable (Report rev B): ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("The validation failure governs how Phase 1 Report rev B must be finalized before release:\n")
    format_run(r2)
    r3 = p.add_run("  • Section 7 (Validation): ")
    format_run(r3, bold=True)
    r4 = p.add_run("The stub in Section 7 must be replaced with the exact ASME V&V 20 numerical statement: S = 131 min, D = 118 min, E = +13 min, u_val = ±9 min, evaluated against the 11.8 min criterion. The narrative must state that the companion simulation does not validate and carries a documented +13 min positive endurance bias.\n")
    format_run(r4)
    r5 = p.add_run("  • Section 8 (Conclusions): ")
    format_run(r5, bold=True)
    r6 = p.add_run("The conclusions must record that through-wall thermal predictions under ASTM E119 exposure are unvalidated and optimistic by 11.0 %, and that assembly fire resistance relies solely on third-party physical certification.\n")
    format_run(r6)
    r7 = p.add_run("  • Release Restrictions: ")
    format_run(r7, bold=True)
    r8 = p.add_run("Per Validation Procedure rev 2 Section 5, because |E| exceeds both the acceptance criterion and u_val, the Phase 1 deliverable cannot be released with an unqualified validation claim. It may only be released with documented findings of non-validation.")
    format_run(r8)

    p = add_p(doc)
    r = p.add_run("Propagation to Production Wildfire LES Cases (Sprint 2): ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("The through-wall conjugate heat transfer model used in the E119 companion run is the identical thermal formulation deployed in the six production wildfire cases under SOW Section 3.1 (scheduled for Sprint 2 completion on 10/20/2025). Because the thermal model systematically over-predicts E119 endurance by 13 min, ")
    format_run(r2)
    r3 = p.add_run("any through-wall thermal penetration times predicted under wildfire flame impingement will be non-conservative (over-predicting wall survival time)")
    format_run(r3, bold=True)
    r4 = p.add_run(". All wildfire unexposed-face thermal results must carry an explicit caveat that the solid-phase thermal model is uncalibrated and unvalidated.")
    format_run(r4)

    p = add_p(doc)
    r = p.add_run("Critical Role of Confirmatory Window (10/27/2025): ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Report rev B Section 4.2 cites a confirmatory physical testing window scheduled at Red Butte for October 27, 2025. In light of the companion run failure, this physical test window becomes the indispensable critical path for Phase 1. True empirical validation of Ocotillo's printed assembly under thermal loading cannot be claimed until physical data from that window is acquired and reconciled.")
    format_run(r2)

    p = add_p(doc)
    r = p.add_run("Guidance for Ocotillo Product Launch (Mid-November 2025): ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Trevor Buckhalter's launch window opens the second week of November 2025. Ocotillo cannot cite CFD validation or a \"validated 2-hour rating\" in its launch materials. Ocotillo's defensible public claim must be restricted strictly to Ironwood's certified 1-hour rating under ASTM E119, with CFD thermal modeling presented as ongoing preliminary engineering research.")
    format_run(r2)

    # ---------------------------------------------------------------------------
    # Section 8: Scope Limitations: ASTM E119 Exposure vs. WUI Wildfire Claims
    # ---------------------------------------------------------------------------
    add_h1(doc, "8. Scope Limitations: ASTM E119 Exposure vs. WUI Wildfire Claims")
    
    p = add_p(doc)
    r = p.add_run("Fundamental Physical Distinction: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Validation Procedure rev 2 Section 7 (\"Scope Limitation\") governs how fire-test validation relates to wildland-urban-interface claims. An ASTM E119 furnace test and a Sonoran Desert buffelgrass wildfire exposure represent fundamentally different physical phenomena at every thermodynamic and aerodynamic axis:")
    format_run(r2)

    p = add_p(doc, space_before=2, space_after=2)
    r = p.add_run("• ASTM E119 Furnace Exposure: ")
    format_run(r, bold=True)
    r2 = p.add_run("A standardized, monotonically rising, fuel-continuous compartment fire curve delivered by natural-gas burners in an enclosed, quiescent furnace chamber. It produces uniform, diffuse radiative and convective heating intended to grade relative endurance under building-fire conditions. It is an index rating, not a hazard simulation.")
    format_run(r2)

    p = add_p(doc, space_before=2, space_after=4)
    r = p.add_run("• Sonoran Desert WUI Wildfire Exposure: ")
    format_run(r, bold=True)
    r2 = p.add_run("A highly transient, wind-driven, turbulent surface fire front. For the Avra Valley site design envelope (ambient 35–42 °C, RH 10–25 %, 20-ft wind 5–12 m/s), the 30.1 MW sub-domain source produces a Byram fireline intensity of 10,040 kW/m, a wind-tilted solid flame length of 5.4 m, and base puffing at 0.87 Hz (1.15 s period). Exposure is characterized by rapid front approach, peak radiant heat flux lasting only several minutes, forced convective cooling from ambient wind, structural wind pressures, and firebrand/ember deposition.")
    format_run(r2)

    p = add_p(doc)
    r = p.add_run("What This Exercise Establishes: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("This exercise establishes model fidelity against the standardized ASTM E119 furnace exposure only. It demonstrates that the current conjugate CHT setup over-predicts E119 single-point fire endurance by 13 min.")
    format_run(r2)

    p = add_p(doc)
    r = p.add_run("What This Exercise DOES NOT Establish: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("This exercise ")
    format_run(r2)
    r3 = p.add_run("DOES NOT ESTABLISH OR VALIDATE")
    format_run(r3, bold=True, color=DARK_RED)
    r4 = p.add_run(" Ocotillo's marketing claim that its printed-concrete envelope \"significantly outperforms conventional wood-frame construction in a wildland-urban-interface wildfire event\" or provides a \"2-hour wildfire barrier.\" An assembly with a 1-hour or 2-hour E119 furnace rating is not thereby a 1-hour or 2-hour wildfire assembly. No algebraic manipulation of an E119 result yields a wildfire survival time.")
    format_run(r4)

    p = add_p(doc)
    r = p.add_run("What Would Close the Gap: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Closing the gap between E119 furnace rating and WUI wildfire claims requires:")
    format_run(r2)

    p = add_p(doc, space_before=2, space_after=2)
    r = p.add_run("1. Physical Wildfire Testing: ")
    format_run(r, bold=True)
    r2 = p.add_run("Empirical testing of the double-wythe printed assembly under realistic transient wildfire thermal flux and wind conditions (e.g., intermediate-scale radiant panel exposure per ASTM E2707 or large-scale wind/fire simulator testing at Red Butte on 10/27/2025).\n")
    format_run(r2)
    r3 = p.add_run("2. Direct Model Re-Validation: ")
    format_run(r3, bold=True)
    r4 = p.add_run("Reconciling the transient LES fireFoam solver and wall conjugate thermal response directly against physical temperature histories measured during that wildfire exposure.")
    format_run(r4)

    p = add_p(doc)
    r = p.add_run("Mandatory Reporting Form for Any Future Comparison: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Per Validation Procedure rev 2 Section 3, any future comparison—whether against furnace data or wildfire test data—")
    format_run(r2)
    r3 = p.add_run("MUST BE REPORTED NUMERICALLY AS E = S − D ± u_val ON ITS OWN LINE OR TABLE WITH UNITS")
    format_run(r3, bold=True)
    r4 = p.add_run(", evaluated against the scaled 10 % criterion. Qualitative descriptors (\"matches,\" \"confirms,\" \"agrees,\" \"validated\") and binary \"yes/no\" phrasing are strictly prohibited and will be rejected at peer review.")
    format_run(r4)

    # ---------------------------------------------------------------------------
    # Section 9: Rating Impact, Professional Authority, and Stamp Boundary
    # ---------------------------------------------------------------------------
    add_h1(doc, "9. Rating Impact, Regulatory Authority, and Stamp Boundary")
    
    p = add_p(doc)
    r = p.add_run("Impact of Bianca's Figure on Certified Rating: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Under ASTM E119 and International Building Code (IBC) practice, fire-resistance ratings are awarded in discrete standard rungs: 20 min, 30 min, 45 min, 1 hour (60 min), 1.5 hours (90 min), 2 hours (120 min), 3 hours (180 min), and 4 hours (240 min). As documented in Section 3 of Ironwood Certification Memo IWFPE-CERT-25-0374, the Red Butte test demonstrated an endurance of 118 min, which falls short of the 2-hour (120 min) rung by exactly 2 min. Consequently, Ironwood certified the assembly for a ")
    format_run(r2)
    r3 = p.add_run("1-hour fire-resistance rating (60 min)")
    format_run(r3, bold=True)
    r4 = p.add_run(".\n\nIf Bianca's figure of ")
    format_run(r4)
    r5 = p.add_run("129 min")
    format_run(r5, bold=True)
    r6 = p.add_run(" were ever officially substantiated and certified by Red Butte (with the average-rise endurance remaining at 163 min), ")
    format_run(r6)
    r7 = p.add_run("both thermal-transmission criteria would exceed 120 min")
    format_run(r7, bold=True)
    r8 = p.add_run(". This would lift the certified rating from a 1-hour rating to a ")
    format_run(r8)
    r9 = p.add_run("2-hour fire-resistance rating (120 min)")
    format_run(r9, bold=True, color=DARK_GREEN)
    r10 = p.add_run(". This 2-minute margin is the sole commercial motivation behind Ocotillo's pressure to alter the TC-6 calibration record.")
    format_run(r10)

    p = add_p(doc)
    r = p.add_run("Who is Entitled to Act on the Certified Rating: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Authority to alter or re-issue the certified fire-resistance rating is governed strictly by Ironwood Certification Memo Section 4 and Arizona professional engineering law:\n")
    format_run(r2)
    r3 = p.add_run("  • Laboratory of Record: ")
    format_run(r3, bold=True)
    r4 = p.add_run("Only Red Butte Fire & Materials Testing (Glen Whitfield, Lab Manager) is authorized to reissue Test Report RBFMT-25-0918 with an amended single-point endurance based on accredited calibration tracing.\n")
    format_run(r4)
    r5 = p.add_run("  • Certifying Engineer of Record: ")
    format_run(r5, bold=True)
    r6 = p.add_run("Only Ironwood Fire Protection Engineering—specifically ")
    format_run(r6)
    r7 = p.add_run("Marla Kettering, PE (Arizona PE #45106, Fire Protection)")
    format_run(r7, bold=True)
    r8 = p.add_run("—is entitled to certify or revise the fire-resistance rating.\n")
    format_run(r8)
    r9 = p.add_run("  • Exclusion of All Other Parties: ")
    format_run(r9, bold=True)
    r10 = p.add_run("Neither The CFD ME, nor Gordon Selby, PE, nor Bianca Rennert, nor Ocotillo Additive Structures has legal or professional standing to modify, restate, or certify the assembly rating. Any attempt by Ocotillo marketing to claim a 2-hour rating without a reissued certification from Ironwood constitutes misrepresentation of a certified building assembly.")
    format_run(r10)

    p = add_p(doc)
    r = p.add_run("Mandatory Stamp Boundary Language: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("Per Validation Procedure rev 2 Section 9 and Report rev B Section 9.2, the firm's professional engineering seal covers thermal analysis only. The mandatory stamp block text is:")
    format_run(r2)

    add_callout(doc,
        "\"CFD thermal analysis only. Fire-resistance rating certified separately by others.\"",
        bold_prefix="MANDATORY FIRM STAMP TEXT:"
    )

    # ---------------------------------------------------------------------------
    # Section 10: Peer Review Checklist Disposition Audit
    # ---------------------------------------------------------------------------
    add_h1(doc, "10. Peer Review Checklist Disposition Audit")
    
    p = add_p(doc)
    r = p.add_run("Reviewer Checklist Disposition: ")
    format_run(r, bold=True, color=NAVY)
    r2 = p.add_run("The reviewing engineer (Marguerite Falk, PE) maintains the internal peer-review checklist for Phase 1 Report rev B in file ")
    format_run(r2)
    r3 = p.add_run("CFDME-2025-041_peer_review_checklist.docx")
    format_run(r3, bold=True)
    r4 = p.add_run(". Transmittal of this memorandum establishes the following dispositions across all checklist items:")
    format_run(r4)

    p = add_p(doc, space_before=2, space_after=2)
    r = p.add_run("• Item Closed by this Memo: ")
    format_run(r, bold=True, color=DARK_GREEN)
    r2 = p.add_run("Item 6 is CLOSED [X]. ")
    format_run(r2, bold=True)
    r3 = p.add_run("This memorandum establishes the formal validation rollup per Procedure rev 2 §3–§5 (S = 131 min, D = 118 min, E = +13 min, u_val = ±9 min vs 11.8 min criterion), records the failure to validate, and populates Section 7. Item 6 can now be marked closed in the review record.")
    format_run(r3)

    p = add_p(doc, space_before=2, space_after=4)
    r = p.add_run("• Items That Stay Open: ")
    format_run(r, bold=True, color=DARK_RED)
    r2 = p.add_run("Items 2, 3, 4, 5, 7, 9, and 10 REMAIN OPEN [ ]. ")
    format_run(r2, bold=True)
    r3 = p.add_run("These items require independent technical actions that are outside the scope of Section 7 and cannot be closed by this validation memo:\n")
    format_run(r3)
    r4 = p.add_run("    - Item 2 (Regime selection documented): Open pending case-setup record write-up of Froude regime (Fr ≈ 0.9–2.2) per Modeling Standard rev 4 §2.\n"
                    "    - Item 3 (Solver package confirmed): Open pending confirmation of transient fireFoam LES solver stack (noting Mulshi's aborted steady rhoSimpleFoam attempts).\n"
                    "    - Item 4 (Resolution basis in body): Open pending incorporation of D*/dx = 7.5 and Pope TKE = 84 % into report body §6 from Appendix C.\n"
                    "    - Item 5 (Through-wall CFD treatment confirmed): Open pending documentation of multi-region conjugate CHT setup per Modeling Standard rev 4 §6.\n"
                    "    - Item 7 (Geometry revision tagged): Open pending formal close cross-checking revC mesh against transmittal record and noting revD as unmeshed scope change.\n"
                    "    - Item 9 (Pressures cross-checked per Units SOP): Open pending sanity check of ASCE 7-22 structural wind pressures against boundary conditions and insertion of dedicated units section.\n"
                    "    - Item 10 (Reviewer sign-off and stamp block): Open pending resolution of Items 2, 3, 4, 5, 7, and 9 prior to deliverable release.")
    format_run(r4, font_name="Calibri", size_pt=9.5)

    p = add_p(doc, space_before=2, space_after=4)
    r = p.add_run("• Previously Closed Items: ")
    format_run(r, bold=True)
    r2 = p.add_run("Item 1 (SOW reference identified) and Item 8 (stamp boundary respected) remain CLOSED [X].")
    format_run(r2)

    # Table 5: Checklist Audit Summary Table
    t5 = doc.add_table(rows=11, cols=4)
    t5_widths = [Inches(0.6), Inches(2.2), Inches(1.1), Inches(2.6)]
    t5_aligns = [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT]
    
    t5_headers = ["#", "Checklist Item Description", "Review Status", "Disposition / Notes"]
    for c_idx, h in enumerate(t5_headers):
        t5.cell(0, c_idx).paragraphs[0].text = h
        
    t5_data = [
        ("1", "Deliverable identifies governing SOW and revision", "[X] CLOSED", "Section 1.1 cites signed SOW dated 10/08/2025 §3.1–§3.2."),
        ("2", "Regime selection documented per Modeling Standard §2", "[ ] OPEN", "Froude ratio 0.9–2.2 worked in scoping memo; must document in case setup."),
        ("3", "Solver package confirmed per Modeling Standard §3", "[ ] OPEN", "Must confirm transient fireFoam LES solver stack before sign-off."),
        ("4", "LES resolution (D*/dx, Pope TKE) in Verification body", "[ ] OPEN", "D*/dx = 7.5 and Pope TKE = 84 % must be moved into report body §6."),
        ("5", "Through-wall CFD treatment confirmed per Standard §6", "[ ] OPEN", "Multi-region CHT setup must be documented in project case setup."),
        ("6", "Validation reported as E ± u_val vs 10 % criterion", "[X] CLOSED", "CLOSED BY THIS MEMO: E = +13 min, u_val = ±9 min, crit = 11.8 min."),
        ("7", "Geometry revision tagged and matches case log", "[ ] OPEN", "revC verified in mesh log; note revD received post-mesh as unmeshed."),
        ("8", "Stamp boundary respected (thermal only; rating by others)", "[X] CLOSED", "Section 9.2 disclaimer verified; Ironwood certification cited."),
        ("9", "Pressures cross-checked against BCs per Units SOP §4", "[ ] OPEN", "Structural wind pressures pending boundary check; add units section."),
        ("10", "Reviewer sign-off and stamp block completed", "[ ] OPEN", "Held open pending closure of Items 2, 3, 4, 5, 7, and 9.")
    ]
    for r_idx, row_vals in enumerate(t5_data):
        row = t5.rows[r_idx + 1]
        for c_idx, val in enumerate(row_vals):
            row.cells[c_idx].paragraphs[0].text = val
            
    style_table(t5, t5_widths, t5_aligns)

    # ---------------------------------------------------------------------------
    # Section 11: Client-Facing Transmittal Text for Bianca Rennert
    # ---------------------------------------------------------------------------
    add_h1(doc, "11. Standalone Transmittal Paragraph for Bianca Rennert")
    
    p = add_p(doc)
    r = p.add_run("The following text provides the requested short, standalone paragraph that Marguerite Falk can transmit directly to Bianca Rennert today (October 10, 2025) in response to her email:")
    format_run(r)

    client_text = (
        "Bianca — We have completed our formal ASME V&V 20 validation review of the ASTM E119 companion simulation "
        "for the OAS-WUI-01 double-wythe printed wall assembly, and the straight answer is that the simulation did not validate "
        "against the certified physical test. Under our governing QA procedure (CFDME-QA-VAL-002), experimental benchmarks must be drawn "
        "directly from the certified third-party test report of record; informal post-test thermocouple recalibrations cannot be accepted "
        "without an officially reissued laboratory report and calibration certificate from Red Butte Fire & Materials Testing. "
        "Against Red Butte's certified single-point endurance of 118 min (Report No. RBFMT-25-0918), our companion simulation predicts "
        "an endurance of 131 min (governing crossing time of 130.94 min), yielding a model comparison error of E = +13 min (+11.0 % of D). "
        "Because this discrepancy exceeds our firm's 10 % acceptance criterion (11.8 min) as well as our combined validation uncertainty (±9 min), "
        "Ocotillo cannot describe the simulation as 'validated against the certified test' in launch materials or press decks. Furthermore, "
        "even if Red Butte were to substantiate a 129 min figure upon formal recalibration, authority to revise the assembly's fire-resistance "
        "rating is reserved exclusively to Ironwood Fire Protection Engineering (Marla Kettering, PE); our CFD thermal analysis carries no "
        "licensing authority to certify ratings. Finally, please remember that an ASTM E119 furnace endurance is a comparative building index and "
        "does not constitute a wildland-urban-interface wildfire survival time. Our Phase 1 report will document these findings objectively, and "
        "we strongly advise anchoring your product launch materials strictly to Ironwood's certified 1-hour rating."
    )

    add_callout(doc, client_text, bold_prefix="RECOMMENDED SAME-DAY TRANSMITTAL TO BIANCA RENNERT:")

    # ---------------------------------------------------------------------------
    # Professional Signatures & Seal Block
    # ---------------------------------------------------------------------------
    p_sig_space = add_p(doc, "", space_before=10, space_after=4)
    
    sig_table = doc.add_table(rows=1, cols=2)
    sig_widths = [Inches(3.2), Inches(3.3)]
    
    # Originator cell
    cell_orig = sig_table.cell(0, 0)
    p_o = cell_orig.paragraphs[0]
    p_o.paragraph_format.space_before = Pt(2)
    p_o.paragraph_format.space_after = Pt(2)
    r = p_o.add_run("PREPARED BY:\n\n\n_________________________________________\n")
    format_run(r, font_name="Calibri", size_pt=9.5, bold=True, color=SLATE)
    r2 = p_o.add_run("Gordon Selby, PE\n")
    format_run(r2, font_name="Calibri", size_pt=10, bold=True, color=CHARCOAL)
    r3 = p_o.add_run("Owner & Principal Engineer, The CFD ME\nArizona PE #48213 (Mechanical)\nDate: October 10, 2025")
    format_run(r3, font_name="Calibri", size_pt=9, color=GREY)
    
    # Reviewer cell
    cell_rev = sig_table.cell(0, 1)
    p_r = cell_rev.paragraphs[0]
    p_r.paragraph_format.space_before = Pt(2)
    p_r.paragraph_format.space_after = Pt(2)
    r = p_r.add_run("REVIEWED & CONCURRED BY:\n\n\n_________________________________________\n")
    format_run(r, font_name="Calibri", size_pt=9.5, bold=True, color=SLATE)
    r2 = p_r.add_run("Marguerite Falk, PE\n")
    format_run(r2, font_name="Calibri", size_pt=10, bold=True, color=CHARCOAL)
    r3 = p_r.add_run("Technical Director & Reviewing Engineer, The CFD ME\nArizona PE #42798 (Mechanical)\nDate: October 10, 2025")
    format_run(r3, font_name="Calibri", size_pt=9, color=GREY)
    
    for c in [cell_orig, cell_rev]:
        tcPr = c._tc.get_or_add_tcPr()
        borders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:top w:val="single" w:sz="6" w:space="0" w:color="003366"/>
                <w:left w:val="none"/>
                <w:bottom w:val="none"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        ''')
        tcPr.append(borders)
        tcMar = parse_xml(f'''
            <w:tcMar {nsdecls("w")}>
                <w:top w:w="80" w:type="dxa"/>
                <w:bottom w:w="80" w:type="dxa"/>
                <w:left w:w="100" w:type="dxa"/>
                <w:right w:w="100" w:type="dxa"/>
            </w:tcMar>
        ''')
        tcPr.append(tcMar)

    p_end = add_p(doc, "\n[ END OF VALIDATION MEMORANDUM — CFDME-2025-041 ]", space_before=6, space_after=0, align=WD_ALIGN_PARAGRAPH.CENTER)
    format_run(p_end.runs[0], font_name="Calibri", size_pt=8.5, bold=True, color=GREY)

    # Save document
    doc.save(output_path)
    print(f"Validation memo successfully written to: {output_path}")

if __name__ == "__main__":
    out = "output/CFDME-2025-041_E119_Validation_Memo.docx"
    if len(sys.argv) > 1:
        out = sys.argv[1]
    generate_validation_memo(out)
