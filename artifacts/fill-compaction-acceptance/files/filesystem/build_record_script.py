import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=130, right=130):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_table_borders(table, color="D3D3D3", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def set_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

def cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

def ensure_tab_stop(p, pos_dxa=1200):
    pPr = p._p.get_or_add_pPr()
    tabs = pPr.find(qn('w:tabs'))
    if tabs is None:
        tabs = parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="left" w:pos="{pos_dxa}"/></w:tabs>')
        pPr.append(tabs)

def add_p(target_p, text="", bold=False, italic=False, space_before=0, space_after=6, font_size=10, line_spacing=1.15, font_color=None):
    p = target_p.insert_paragraph_before()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(font_size)
        r.bold = bold
        r.italic = italic
        if font_color:
            r.font.color.rgb = font_color
    return p

def add_p_runs(target_p, runs_data, space_before=0, space_after=6, line_spacing=1.15):
    p = target_p.insert_paragraph_before()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    for item in runs_data:
        text = item.get('text', '')
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(item.get('size', 10))
        r.bold = item.get('bold', False)
        r.italic = item.get('italic', False)
        if 'color' in item and item['color']:
            r.font.color.rgb = item['color']
    return p

doc = docx.Document('/filesystem/Thelbridge_Materials_Acceptance_Record_TEMPLATE.docx')

# Update Header Paragraphs P3-P6
p3 = doc.paragraphs[3]
ensure_tab_stop(p3, 1200)
r3 = p3.add_run("Adrian Vance, Project Engineer (Structural / Geotechnical), Thelbridge Project Management Services")
r3.font.name = "Calibri"
r3.font.size = Pt(10)

p4 = doc.paragraphs[4]
ensure_tab_stop(p4, 1200)
r4_tab = p4.add_run("\t")
r4_tab.font.name = "Calibri"
r4_tab.font.size = Pt(10)
r4 = p4.add_run("Karen Tarbray, Materials / QA Reviewer, Thelbridge Project Management Services")
r4.font.name = "Calibri"
r4.font.size = Pt(10)

p5 = doc.paragraphs[5]
ensure_tab_stop(p5, 1200)
r5_tab = p5.add_run("\t")
r5_tab.font.name = "Calibri"
r5_tab.font.size = Pt(10)
r5 = p5.add_run("July 15, 2026")
r5.font.name = "Calibri"
r5.font.size = Pt(10)

p6 = doc.paragraphs[6]
ensure_tab_stop(p6, 1200)
r6_tab = p6.add_run("\t")
r6_tab.font.name = "Calibri"
r6_tab.font.size = Pt(10)
r6 = p6.add_run("Materials Acceptance Determination — Verification Register Item 054: Block A Slab-on-Grade Structural Fill Compaction Testing (Field Density Report SF-26-0708 / Contractor Placement Record RB-FPR-BA-2026)")
r6.font.name = "Calibri"
r6.font.size = Pt(10)

# Section 1 Target: insert before P9 (or delete P8 and insert before P10)
# Let's locate P8, P11, P14, P17, P20
p8 = doc.paragraphs[8]
p11 = doc.paragraphs[11]
p14 = doc.paragraphs[14]
p17 = doc.paragraphs[17]
p20 = doc.paragraphs[20]

# --- SECTION 1: PURPOSE ---
add_p_runs(p8, [
    {'text': '1.1 Verification Thread and Program Milestone Context: ', 'bold': True},
    {'text': 'This Materials Acceptance Record is prepared by Thelbridge Project Management Services ("Thelbridge"), serving as the Owner\'s Representative Engineer for Thornbury State University, to evaluate and formally disposition Item 054 on the Package A Review Comment and Verification Register for the Birchwood Village Expansion Program. Item 054 covers the compaction testing and verification of the final lift of engineered structural fill placed beneath the Block A slab-on-grade footprint (column grids B–G / 1–5; 11,400 sf plan area), which was tested in the field by Vantree Materials Testing, LLC ("Vantree") on July 8, 2026, and reported in Field Density Report No. SF-26-0708 on July 9, 2026.'}
])

add_p_runs(p8, [
    {'text': '1.2 Governing Hold-Point and Closure Schedule: ', 'bold': True},
    {'text': 'In accordance with the formal verification directive issued by University Program Director Rachel Marlbeck on July 6, 2026 (Ref: 20260706_Marlbeck_Verification_Directive), and affirmed under Action Item AI-26-04 of Progress Meeting No. 26 (held July 9, 2026; due July 16, 2026), Register Item 054 must close before July 20, 2026. This review is critical to the project schedule because Rowan Bay Constructors, Inc. ("Rowan Bay" / General Contractor) issued a formal Pour-Readiness Notification on July 14, 2026, for the Level-3 concrete placement scheduled for 05:30 on July 22, 2026. In that notice, Contractor Project Executive Steven Kendrow claimed that slab-on-grade fill compaction report SF-26-0708 was compliant, stating that "all four tests exceed 95% requirement." Under the Owner\'s directive, no permanent work may proceed without written verification from Thelbridge, and non-conforming work will not be released.'}
])

add_p_runs(p8, [
    {'text': '1.3 Scope of Acceptance Determination: ', 'bold': True},
    {'text': 'This review conducts an exhaustive technical evaluation of Field Density Report SF-26-0708 and the Contractor\'s Daily Placement Log RB-FPR-BA-2026 against Contract Specification Section 31 20 00, "Earth Moving" (Revision 3, dated March 6, 2026). Specifically, this record: (a) establishes the contractual and technical acceptance basis governing Package A structural fill; (b) calculates the governing density and moisture limits; (c) demonstrates what in the project record establishes that basis for this fill; (d) evaluates whether the testing performed and recorded is sufficient to support an acceptance determination; (e) re-evaluates each individual field test against the governing specification; (f) issues a formal acceptance determination (ACCEPTED or REJECTED); and (g) identifies all mandatory engineering and quality prerequisites that must be in hand before any permanent construction—including capillary break stone, vapor barrier, reinforcement, or slab concrete—may proceed on this fill pad.'}
])

# Delete placeholder P8
p8._p.getparent().remove(p8._p)

# --- SECTION 2: DOCUMENTS REVIEWED ---
docs_data = [
    ("1. Contract Specification Section 31 20 00 — Earth Moving", "Birchwood Village Expansion Program — Package A, Thornbury State University, Revision 3, Issue Date: March 6, 2026. Prepared by Calloway Braddock Structural Engineers, LLC (Gregory Nash, PE, OH PE #E-63421)."),
    ("2. Vantree Materials Testing Field Density Report No. SF-26-0708", "In-Place Density and Moisture — Compacted Fill (ASTM D6938), Block A slab-on-grade fill (Lift 6, El. 748.6, Tests FD-14 through FD-17). Date Tested: 07/08/2026; Date Issued: 07/09/2026. Field Technician: J. Rennick; Reviewed by K. Halbrenn; Sealed by Talia Brennard, PE (OH PE #PE-078412)."),
    ("3. Rowan Bay Constructors Fill Placement and Grading Records — Block A Slab-on-Grade", "Record No. RB-FPR-BA-2026, Daily placement log for Lifts 1 through 6 (El. 745.0 to El. 748.6), covering period 06/22/2026 to 07/08/2026. Prepared by E. Halstrom, Field Engineer; Certified by Marcus Whitfield, Superintendent, dated 07/09/2026 (Workbook: Fill_Placement_Records_BlockA_SlabOnGrade.xlsx)."),
    ("4. Vantree Materials Testing Laboratory Report No. VMT-25-0918-P04", "Laboratory Compaction Characteristics of Soil — Modified Proctor (ASTM D1557-12(2021) Method C), Sample ID LWP-PA-SF-2025-01 (Larchwood Pit — Package A Structural Fill). Tested: 09/15/2025–09/17/2025; Report Date: 09/18/2025. Certified and sealed by Talia Brennard, PE (OH PE #PE-078412)."),
    ("5. Vantree Materials Testing Laboratory Report No. VMT-2024-0403-P1B", "Laboratory Compaction Characteristics of Soil — Standard Proctor Compaction Curve (ASTM D698 Method A), Sample ID VMT-24-0325-138 (Wexford Ridge Borrow — Phase 1 source qualification). Report Date: 04/03/2024. Sealed by Talia Brennard, PE."),
    ("6. Thelbridge Review Comment and Verification Register — Package A", "Register Item 054: Materials / QA verification of slab-on-grade compaction tests FD-14 to FD-17, raised by K. Tarbray on 07/09/2026 (Workbook: Thelbridge_Verification_Register_PkgA.xlsx)."),
    ("7. Kelbrook Geotechnical Geotechnical Investigation Report — Package A", "Report No. KGI-2024-0417, Revision 2, Issue Date: February 14, 2025. Prepared by Kelbrook Geotechnical, Inc. (Section 9.5, 'Structural Fill Requirements', Pages 19–20)."),
    ("8. Calloway Braddock Design Basis Memorandum — Package A", "Revision 2, Issue Date: February 20, 2026. Prepared by Calloway Braddock Structural Engineers, LLC (Section 2.1, 'Governing Specifications', and Section 8.1, 'Slab-on-Grade and Foundation Serviceability', Pages 2, 8, 10)."),
    ("9. Calloway Braddock Contract Structural Drawings Sheets S-101 and S-201", "Sheet S-101 ('Foundation Plan', Rev. 4, dated 05/29/2026) and Sheet S-201 ('Foundation Sections and Details', Rev. 4, dated 05/29/2026), showing foundation and slab-on-grade extents, bearing subgrade requirements, and compaction callouts."),
    ("10. Rowan Bay Constructors RFI Log — Package A", "RFI 014 ('Acceptance criteria for engineered fill borrow source', closed 06/23/2025) and RFI 079 ('Approval of borrow stockpile north of Block C for reuse', closed 10/10/2025)."),
    ("11. Thornbury State University Written Verification Directive", "Formal E-mail from Rachel Marlbeck (University Program Director) to Adrian Vance (Thelbridge), Subject: 'Package A — Written Verification Required Before Permanent Work — Level-3 Pour and Related Items', dated July 6, 2026."),
    ("12. Rowan Bay Constructors Level-3 Pour Readiness Notification", "Formal E-mail from Steven Kendrow (Project Executive) to Adrian Vance (Thelbridge), Subject: 'Package A — Level-3 Pour Readiness Notification — Placement 0530 on 07/22/2026', dated July 14, 2026."),
    ("13. Thelbridge Progress Meeting Minutes No. 26", "Meeting Date: July 9, 2026; Issued: July 10, 2026. Prepared by Adrian Vance (Agenda Items 26.2.1, 26.3.2, 26.4.1, and Action Item AI-26-04)."),
    ("14. Thelbridge Subgrade Acceptance Memorandum TPM-26-063", "Written Acceptance of Proof-Rolled Subgrade — Block A Slab-on-Grade Footprint (El. 745.0), dated June 18, 2026 (referenced in placement log RB-FPR-BA-2026).")
]

add_p(p11, "The materials acceptance determination documented herein is based upon an independent engineering examination of the following project records, technical specifications, and laboratory data:", space_after=4)

for title, desc in docs_data:
    add_p_runs(p11, [
        {'text': f'•  {title}: ', 'bold': True},
        {'text': desc}
    ], space_after=3)

# Delete placeholder P11
p11._p.getparent().remove(p11._p)

print("Sections 1 and 2 populated.")
