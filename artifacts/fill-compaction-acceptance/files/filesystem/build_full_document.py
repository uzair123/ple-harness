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

def set_cell_margins(cell, top=100, bottom=100, left=120, right=120):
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

# 1. Update Header Paragraphs P3-P6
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

# Locate section placeholders
p8 = doc.paragraphs[8]
p11 = doc.paragraphs[11]
p14 = doc.paragraphs[14]
p17 = doc.paragraphs[17]
p20 = doc.paragraphs[20]

# --- SECTION 1: PURPOSE ---
add_p_runs(p8, [
    {'text': '1.1 Verification Thread and Item Identification: ', 'bold': True},
    {'text': 'This Materials Acceptance Record is issued by Thelbridge Project Management Services ("Thelbridge"), acting as the Owner\'s Representative Engineer for Thornbury State University, to evaluate and formally disposition Item 054 on the Package A Review Comment and Verification Register for the Birchwood Village Expansion Program. Item 054 covers the compaction verification of engineered structural fill placed beneath the Block A slab-on-grade, specifically evaluating field density and moisture content testing conducted on July 8, 2026, and reported in Vantree Materials Testing, LLC ("Vantree") Field Density Test Report No. SF-26-0708, dated July 9, 2026.'}
])

add_p_runs(p8, [
    {'text': '1.2 Program Milestone Context and Closure Mandate: ', 'bold': True},
    {'text': 'In accordance with the formal verification directive issued by University Program Director Rachel Marlbeck on July 6, 2026 (Ref: 20260706_Marlbeck_Verification_Directive), and reaffirmed under Action Item AI-26-04 of Progress Meeting No. 26 (held July 9, 2026; due July 16, 2026), Register Item 054 must close before July 20, 2026. This review directly affects the critical path to the impending contractual hold-point established for the Level-3 elevated concrete placement scheduled for 05:30 on July 22, 2026. On July 14, 2026, Contractor Project Executive Steven Kendrow (Rowan Bay Constructors, Inc.) issued a formal Pour-Readiness Notification citing Report SF-26-0708 as compliant, asserting that "all four tests exceed 95% requirement." Under the Owner\'s directive, no permanent work on Package A may proceed without written verification from Thelbridge, and any non-conforming work must be identified and corrected before the hold-point may be released.'}
])

add_p_runs(p8, [
    {'text': '1.3 Scope of Determination: ', 'bold': True},
    {'text': 'This record provides a definitive technical and contractual materials acceptance determination regarding: (a) the validity and contractual compliance of Vantree Field Density Report No. SF-26-0708; (b) the acceptability of the compaction effort and in-place physical properties achieved on Lift 6 (the final subgrade lift at finished fill grade El. 748.6) across the 11,400-square-foot Block A slab-on-grade pad, as placed and documented by Rowan Bay Constructors, Inc. in Fill Placement Record No. RB-FPR-BA-2026; (c) the correlation of field density and moisture measurements against the governing requirements of Contract Specification Section 31 20 00, "Earth Moving" (Revision 3, dated March 6, 2026), with specific reference to Article 3.4.B (Acceptance Criteria), Article 1.4.C (Placed-Material Correspondence), and Article 3.4.D (Interpretation); (d) an assessment of whether the testing performed and recorded is sufficient to support an acceptance determination; and (e) the establishment of all mandatory engineering and quality prerequisites that must be in hand before any permanent construction—including the 3/4-inch crushed stone capillary break course, underslab vapor retarder, reinforcement, or slab-on-grade concrete—may proceed on this structural fill pad.'}
])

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

p11._p.getparent().remove(p11._p)

# --- SECTION 3: BASIS OF REVIEW ---
add_p_runs(p14, [
    {'text': '3.1 Governing Specification Articles Cited: ', 'bold': True},
    {'text': 'The technical and contractual evaluation of structural fill compaction under Package A is governed by Specification Section 31 20 00, "Earth Moving" (Revision 3, dated March 6, 2026), authored by Gregory Nash, PE, of Calloway Braddock Structural Engineers, LLC. The specific articles governing this review comprise:'}
])

spec_articles = [
    ("Article 1.2.A.1 (ASTM D698 Disqualification)", "Explicitly states: 'ASTM D698 — Standard Test Methods for Laboratory Compaction Characteristics of Soil Using Standard Effort (Standard Proctor). Cited for historical borrow characterization only; not the acceptance basis for Package A structural fill.'"),
    ("Article 1.2.A.2 (ASTM D1557 Designation)", "Explicitly states: 'ASTM D1557 — Standard Test Methods for Laboratory Compaction Characteristics of Soil Using Modified Effort (Modified Proctor). Governing laboratory reference for Package A structural fill.'"),
    ("Article 1.2.A.3 (ASTM D6938 Field Test Method)", "Establishes ASTM D6938 (shallow depth nuclear gauge method) as the governing field test standard for in-place dry density and water content."),
    ("Articles 1.3.A & 1.3.E (Definitions)", "Defines Structural Fill as engineered soil placed and compacted in controlled lifts beneath building foundations and slabs-on-grade meeting material and compaction requirements; defines Placed Material as the specific soil material actually placed in the field, whose laboratory maximum dry density and optimum moisture content have been established by ASTM D1557 Method C prior to placement."),
    ("Articles 1.4.A & 1.4.B (Quality Assurance)", "Mandates testing by the Owner's independent testing laboratory (Vantree), documented operator competence in ASTM D6938 direct-transmission procedures, annual gauge factory calibration, and daily standard-count checks."),
    ("Article 1.4.C (Placed-Material Correspondence)", "Mandates: 'The laboratory maximum dry density and optimum moisture content used as the acceptance denominators for any test location shall be those determined by ASTM D1557 Method C on the material actually placed at that location. Where the placed material differs materially from the previously characterized borrow, a new ASTM D1557 Method C test shall be performed on the new material before further fill placement is accepted.'"),
    ("Articles 1.6.A & 1.6.B (Sequencing)", "Prohibits structural fill placement until the underlying subgrade has been proof-rolled in the presence of the Laboratory and accepted in writing by the Owner's Representative Engineer; mandates that no fill placement proceed on any lift until the preceding lift has been tested and accepted per Article 3.4."),
    ("Articles 2.1.A, 2.1.B, & 2.1.D (Structural Fill Material)", "Specifies well-graded granular fill classified SM or SW-SM, <=12% passing No. 200 sieve, plasticity index <=6, free of organic or deleterious matter. Mandates that the Laboratory determine maximum dry density and optimum moisture content by ASTM D1557 Method C prior to placement, establishing the denominators against which Article 3.4.B criteria are evaluated."),
    ("Articles 3.3.A, 3.3.B, & 3.3.C (Placement Requirements)", "Restricts loose lift thickness to 12 inches maximum; mandates moisture-conditioning of each lift by wetting or drying and mixing prior to compaction so that moisture content is within the Article 3.4.B range; requires compaction equipment sized and operated to achieve density and moisture throughout the full lift thickness."),
    ("Article 3.4.A (Compaction Method Statement)", "Requires placement in controlled lifts; requires compaction equipment operated in overlapping passes matching the pattern established during the pre-production test strip; mandates lift testing and acceptance per Article 3.4.B before next lift placement."),
    ("Article 3.4.B (Acceptance Criteria)", "Mandates: 'Structural fill shall be placed and compacted to a dry density of not less than 95% of the maximum dry density determined by ASTM D1557 Method C for the placed material, AND shall be placed at a moisture content within −1% to +2% of the optimum moisture content determined by the same test. Both criteria must be satisfied for each test location. Field density shall be measured per ASTM D6938 (nuclear gauge, direct-transmission mode) at a frequency of one test per 5,000 sf per lift.'"),
    ("Article 3.4.C (Failing Tests)", "Mandates that where either density or moisture is not satisfied at any test location: (1) the affected area shall be reworked (scarified, moisture-conditioned, and recompacted) at the Contractor's expense; (2) reworked areas shall be retested, satisfying both density and moisture before the lift is accepted; (3) isolated failing tests may not be averaged with adjacent passing tests to demonstrate compliance; acceptance is evaluated at each test location independently."),
    ("Article 3.4.D (Interpretation)", "Mandates: 'No test location shall be accepted on the basis of density alone. No test location shall be accepted on the basis of moisture alone. Compliance requires that both the density criterion and the moisture criterion of Article 3.4.B be independently satisfied at that test location, as measured against the ASTM D1557 Method C laboratory maximum dry density and optimum moisture content of the material actually placed at that location.'"),
    ("Articles 3.6.A & 3.6.B (Settlement Tolerance)", "Establishes foundation and slab-on-grade performance limits of 1.0 inch maximum total settlement and 0.5 inch maximum differential settlement over 30 feet, requiring immediate notification and hold on loading if predicted or monitored settlements approach either limit."),
    ("Article 3.7.A.1 (Field Testing Frequency)", "Requires one ASTM D6938 test per 5,000 sf per lift, and not fewer than three tests per lift regardless of lift area."),
    ("Article 3.7.B (Reporting Requirements)", "Mandates field density reports issued within 24 hours of testing, identifying for each test location the ASTM D1557 Method C denominators, measured dry density, measured moisture content, percent compaction, moisture deviation from optimum, and disposition (accept or reject) against Article 3.4.B."),
    ("Article 3.7.C (Non-Conforming Work)", "Mandates: 'Any lift not meeting Article 3.4.B, or any lift for which the ASTM D1557 Method C denominators used in reporting do not correspond to the material actually placed, shall be reworked as required by Article 3.4.C before any additional lift is placed.'"),
    ("Article 3.8.A (Subgrade Protection)", "Requires protection of accepted subgrade and completed structural fill from disturbance, softening by precipitation, freezing, desiccation, and construction traffic until covered by permanent construction.")
]

for art_title, art_desc in spec_articles:
    add_p_runs(p14, [
        {'text': f'•  {art_title}: ', 'bold': True},
        {'text': art_desc}
    ], space_after=3)

add_p_runs(p14, [
    {'text': '3.2 Acceptance Basis Applied and Resulting Technical Limits: ', 'bold': True},
    {'text': 'The governing acceptance basis applied to this evaluation is ASTM D1557-12(2021) Method C (Modified Proctor Compactive Effort, 56,000 ft-lbf/ft³) per Specification Section 31 20 00 Article 3.4.B, utilizing Vantree Laboratory Report No. VMT-25-0918-P04 (dated 09/18/2025). The laboratory characterization of the placed material establishes the following baseline denominators and mandatory acceptance thresholds:'}
])

add_p_runs(p14, [
    {'text': '•  Governing Laboratory Denominators: ', 'bold': True},
    {'text': 'Maximum Dry Density (γd,max) = 128.4 pcf; Optimum Moisture Content (wopt) = 9.2%.'}
], space_after=2)

add_p_runs(p14, [
    {'text': '•  In-Place Dry Density Limit: ', 'bold': True},
    {'text': 'Dry density shall be not less than 95.0% of γd,max: 0.95 × 128.4 pcf = 121.98 pcf (reported as 122.0 pcf). Calculated compaction = (In-Place Dry Density ÷ 128.4 pcf) × 100 ≥ 95.0%.'}
], space_after=2)

add_p_runs(p14, [
    {'text': '•  In-Place Moisture Content Window: ', 'bold': True},
    {'text': 'Moisture content shall be within −1.0% to +2.0% of wopt (9.2%): Lower Limit = 9.2% − 1.0% = 8.2%; Upper Limit = 9.2% + 2.0% = 11.2%. Moisture deviation from optimum (Δw = wfield − wopt) must satisfy −1.0% ≤ Δw ≤ +2.0%.'}
], space_after=2)

add_p_runs(p14, [
    {'text': '•  Dual-Criterion Conformance Rule: ', 'bold': True},
    {'text': 'Both the density criterion (≥ 121.98 pcf) AND the moisture criterion (8.2% to 11.2%) must be independently satisfied at each test location. In accordance with Article 3.4.D, density compliance alone does not constitute acceptance. In accordance with Article 3.4.C.3, spatial averaging of failing tests with passing tests is strictly prohibited.'}
], space_after=4)

add_p_runs(p14, [
    {'text': '3.3 What in the Project Record Establishes This Acceptance Basis for This Fill: ', 'bold': True},
    {'text': 'The project record establishes unequivocally that ASTM D1557 Method C (Report VMT-25-0918-P04) is the sole governing acceptance basis for this fill placement through five corroborating project records:'}
])

record_proofs = [
    ("Contract Specifications", "Spec 31 20 00 Articles 1.2.A.2, 1.4.C, 2.1.A, 2.1.D, and 3.4.B universally designate ASTM D1557 Method C as the sole governing standard for Package A structural fill and explicitly bar ASTM D698."),
    ("Contractor's Placement Log (RB-FPR-BA-2026)", "The Cover sheet (Row 23 & Row 24) and Notes sheet (Notes 4 & 5) of the Contractor's own placement record explicitly record that the structural fill was drawn from the stockpile north of Block C (approved under RFI 079) and that the 'Governing Proctor reference' carried for this work is Vantree Report VMT-25-0918-P04, ASTM D1557 Method C, γd,max = 128.4 pcf, wopt = 9.2%. Cover Row 25 explicitly cites Specification Section 31 20 00, Article 3.4.B, as the compaction acceptance basis."),
    ("Project RFI Closeouts", "RFI 014 (closed 06/23/2025) directed Rowan Bay that engineered fill borrow acceptance is governed by ASTM D1557 Method C per Spec 31 20 00 Article 3.4.B. RFI 079 (closed 10/10/2025) authorized reuse of the borrow stockpile north of Block C for structural fill, which contains the Larchwood Pit SM/SW-SM granular material characterized under Report VMT-25-0918-P04."),
    ("Geotechnical Investigation Report (KGI-2024-0417 Rev. 2)", "Section 9.5 (Pages 19–20) explicitly specifies that structural fill beneath foundations and slabs-on-grade must achieve 95 percent of the ASTM D1557 (Modified Proctor) maximum dry density with a moisture window from −1 percent to +2 percent of optimum, mandating that density and moisture must both be satisfied for acceptance."),
    ("Laboratory Proctor Report Certification (VMT-25-0918-P04)", "Section 7 of Report VMT-25-0918-P04 explicitly certifies: 'The reported maximum dry density of 128.4 pcf and optimum moisture content of 9.2 % constitute the laboratory reference values for percent-compaction determinations on Package A structural fill placed from the Larchwood Pit source. This result supersedes any earlier Proctor result for structural fill on Package A. Field compaction acceptance shall be evaluated against these values in accordance with Specification Section 31 20 00, Article 3.4.B.'"),
    ("Exclusion of Inapplicable Standard Proctor", "Specification Article 1.2.A.1 explicitly excludes ASTM D698 from structural fill acceptance. Furthermore, Vantree Report VMT-2024-0403-P1B represents a historical April 2024 qualification of an off-site clay borrow (Wexford Ridge, USCS CL-ML silty clay, 68% passing No. 200 sieve, PI = 11) that was never placed in Block A and has no physical or geotechnical relevance to the granular SM/SW-SM structural fill placed on this pad.")
]

for rp_title, rp_desc in record_proofs:
    add_p_runs(p14, [
        {'text': f'•  {rp_title}: ', 'bold': True},
        {'text': rp_desc}
    ], space_after=3)

add_p(p14, "Table 1 below contrasts the governing Contract Specification basis against the invalid reference basis applied by Vantree in Field Density Report SF-26-0708:", space_before=2, space_after=4)

# Table 1: Governing Basis vs Report SF-26-0708 Basis
tbl1 = doc.add_table(rows=11, cols=4)
tbl1.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(tbl1)
cant_split(tbl1.rows[0])
set_table_header(tbl1.rows[0])

tbl1_headers = ["Parameter", "Contract Specification Governing Basis", "Vantree Report SF-26-0708 Basis", "Compliance / Technical Status"]
for c_idx, h_text in enumerate(tbl1_headers):
    cell = tbl1.cell(0, c_idx)
    set_cell_background(cell, "EAEAEA")
    set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(h_text)
    r.font.name = "Calibri"
    r.font.size = Pt(8.5)
    r.bold = True

tbl1_data = [
    ("Compaction Standard", "ASTM D1557-12(2021) Method C\n(Modified Proctor Effort, 56,000 ft-lbf/ft³)", "ASTM D698 Method A\n(Standard Proctor Effort, 12,375 ft-lbf/ft³)", "NON-CONFORMING\nExplicitly prohibited by Spec 31 20 00 Article 1.2.A.1"),
    ("Compactive Effort", "56,000 ft-lbf/ft³ (2,700 kN·m/m³)", "12,375 ft-lbf/ft³ (592 kN·m/m³)", "NON-CONFORMING\nLaboratory effort deficient by 78% of contract requirement"),
    ("Reference Curve of Record", "VMT-25-0918-P04 (dated 09/18/2025)\nSample LWP-PA-SF-2025-01", "VMT-2024-0403-P1B (dated 04/03/2024)\nSample VMT-24-0325-138", "NON-CONFORMING\nOutdated 2024 borrow curve superseding clause ignored"),
    ("Source Material Description", "Larchwood Pit / Block C Stockpile: Well-graded silty sand & gravel (SM / SW-SM), 9.4% fines, NP", "Wexford Ridge Borrow: Silty clay of low plasticity (CL-ML), 68% passing No. 200 sieve, PI = 11", "NON-CONFORMING\nViolates Placed-Material Correspondence (Article 1.4.C)"),
    ("Maximum Dry Density (γd,max)", "128.4 pcf", "118.6 pcf", "NON-CONFORMING\nDenominator understated by 9.8 pcf (−7.6%)"),
    ("Optimum Moisture Content (wopt)", "9.2%", "12.1%", "NON-CONFORMING\nOptimum moisture overstated by 2.9% (+31.5%)"),
    ("Minimum Required In-Place Dry Density (95%)", "122.0 pcf (0.95 × 128.4 pcf = 121.98 pcf)", "112.7 pcf (0.95 × 118.6 pcf = 112.67 pcf)", "NON-CONFORMING\nAcceptance threshold understated by 9.3 pcf"),
    ("Specified Moisture Window", "8.2% to 11.2%\n(−1.0% to +2.0% of wopt = 9.2%)", "None cited; omitted entirely from report narrative and evaluation table", "NON-CONFORMING\nTotal omission of contract requirement (Article 3.4.B)"),
    ("Governing Acceptance Criterion", "Dual Independent Criteria:\nDensity ≥ 95% AND Moisture within −1% to +2%", "Density Alone:\nPercent compaction ≥ 95% of standard Proctor", "NON-CONFORMING\nViolates Spec 31 20 00 Articles 3.4.B, 3.4.D, and 3.7.B"),
    ("Testing Frequency Required", "1 test per 5,000 sf; minimum 3 tests per lift\n(11,400 sf pad requires ≥ 3 tests)", "4 tests performed on Lift 6\n(FD-14 through FD-17; 1 test per 2,850 sf)", "CONFORMING\nNumerical testing frequency satisfied (Article 3.7.A.1)")
]

col_widths_tbl1 = [Inches(1.4), Inches(2.0), Inches(1.8), Inches(1.55)]

for r_idx, row_data in enumerate(tbl1_data, start=1):
    row = tbl1.rows[r_idx]
    cant_split(row)
    for c_idx, val in enumerate(row_data):
        cell = row.cells[c_idx]
        set_cell_margins(cell, top=70, bottom=70, left=100, right=100)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx < 3 else WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(val)
        r.font.name = "Calibri"
        r.font.size = Pt(8.0)
        if "NON-CONFORMING" in val:
            r.bold = True
            r.font.color.rgb = RGBColor(180, 0, 0)
        elif "CONFORMING" in val:
            r.bold = True
            r.font.color.rgb = RGBColor(0, 120, 0)

for row in tbl1.rows:
    for c_idx, w in enumerate(col_widths_tbl1):
        row.cells[c_idx].width = w

p14._p.addprevious(tbl1._tbl)
p14._p.getparent().remove(p14._p)

print("Section 3 and Table 1 populated.")

# --- SECTION 4: FINDINGS ---

# Finding 1
add_p_runs(p17, [
    {'text': 'Finding 1: Description of Work, Subgrade Preparation, Lift Geometry, and Material Sourcing\n', 'bold': True},
    {'text': 'Citations: ', 'bold': True, 'italic': True},
    {'text': 'Fill Placement Records Block A Slab-on-Grade (Record No. RB-FPR-BA-2026, Cover, Daily Placement Log, Notes 1–4); Spec Section 31 20 00 Articles 1.1.A, 1.3.A, 1.6.A, 3.2.A–C, 3.3.A, 3.4.A.\n', 'italic': True},
    {'text': 'Rowan Bay Constructors\' placement record RB-FPR-BA-2026 establishes that structural fill placement across the Block A slab-on-grade footprint (11,400 sf, column grids B–G / 1–5) commenced on June 22, 2026, and concluded on July 8, 2026. Topsoil and uncontrolled fill were stripped to native subgrade at El. 745.0. On June 18, 2026, the exposed subgrade was proof-rolled with a loaded tandem-axle dump truck in the presence of Vantree, and written acceptance was issued by Thelbridge under Memorandum TPM-26-063 (satisfying Articles 1.6.A and 3.2.B). A pre-production test strip was executed on June 19, 2026, establishing a rolling pattern of six (6) passes of a Caterpillar CS56B vibratory smooth-drum roller followed by four (4) passes of a Caterpillar PS-150C pneumatic-tire roller at an 8-inch loose lift thickness (satisfying Article 3.4.A). Six (6) controlled lifts of 8 inches loose (~7.2 inches compacted) were placed to raise grade from El. 745.0 to finished fill grade El. 748.6 (3.6 ft total fill thickness, ~1,520 CY compacted in place). Lift 6 was placed and compacted on July 8, 2026, to El. 748.6 (±0.1 ft), intended as the direct subgrade for the 3/4-inch crushed stone capillary break course (Article 2.3). The fill material was hauled from the on-site stockpile north of Block C, which was approved for structural fill reuse under RFI 079 (closed 10/10/2025) and consists of well-graded silty sand and gravel (USCS SM / SW-SM, non-plastic, 9.4% passing No. 200 sieve) from the Larchwood Pit source.'}
], space_after=6)

# Finding 2
add_p_runs(p17, [
    {'text': 'Finding 2: Field Testing Execution, Nuclear Gauge Methodology, and Numerical Frequency Compliance\n', 'bold': True},
    {'text': 'Citations: ', 'bold': True, 'italic': True},
    {'text': 'Field Density Report SF-26-0708, Sections 1 and 2, Page 1; Spec Section 31 20 00 Articles 1.4.A, 1.4.B, 3.4.B, 3.7.A.1.\n', 'italic': True},
    {'text': 'On July 8, 2026, Vantree field technician J. Rennick performed field density and water content testing on Lift 6 between 07:15 and 11:30 using a Troxler Model 3440 surface moisture-density gauge (Serial No. 34-047162). Gauge records confirm current factory calibration (dated 02/06/2026, within the 12-month interval required by Article 1.4.B). On-site standard counts performed on July 8, 2026, yielded 2,478 (density) and 738 (moisture), both within manufacturer tolerances. Testing was executed in direct-transmission mode at a 6-inch probe depth with 60-second counts, complying with ASTM D6938 and Article 3.4.B. Four (4) tests were conducted at random locations across the pad: FD-14 (Grid B-3), FD-15 (Grid D-5), FD-16 (Grid F-4), and FD-17 (Grid G-2), all at elevation El. 748.6. For an 11,400 sf lift area, the contract frequency requirement of one test per 5,000 sf dictates 11,400 / 5,000 = 2.28 (3 tests minimum), with Article 3.7.A.1 mandating not fewer than three tests per lift regardless of area. The four tests taken satisfy the numerical testing frequency requirement (averaging 1 test per 2,850 sf).'}
], space_after=6)

# Finding 3
add_p_runs(p17, [
    {'text': 'Finding 3: Major Testing Laboratory Non-Conformance — Erroneous Application of Inapplicable Standard Proctor\n', 'bold': True},
    {'text': 'Citations: ', 'bold': True, 'italic': True},
    {'text': 'Field Density Report SF-26-0708, Sections 3 and 4, Page 1; Spec Section 31 20 00 Articles 1.2.A.1, 1.4.C, 2.1.D, 3.7.C; Proctor Report VMT-2024-0403-P1B, Pages 1–3; Proctor Report VMT-25-0918-P04, Pages 1–4.\n', 'italic': True},
    {'text': 'In Section 3 of Report SF-26-0708, Vantree evaluated field results against ASTM D698 Method A (Standard Proctor), citing Curve VMT-2024-0403-P1B (dated 04/03/2024) with γd,max = 118.6 pcf and wopt = 12.1%. This constitutes a fundamental testing laboratory error and contractual non-conformance:\n'},
    {'text': '(a) Contract Disqualification: ', 'bold': True},
    {'text': 'Specification Section 31 20 00 Article 1.2.A.1 explicitly bars ASTM D698 from structural fill acceptance: "Cited for historical borrow characterization only; not the acceptance basis for Package A structural fill." Article 1.2.A.2 designates ASTM D1557 as the governing laboratory reference.\n'},
    {'text': '(b) Material Mismatch: ', 'bold': True},
    {'text': 'Curve VMT-2024-0403-P1B represents a historical April 2024 qualification of an off-site borrow source (Wexford Ridge Borrow, Phase 1), which is a low-plasticity silty clay (USCS CL-ML, 68% passing No. 200 sieve, Liquid Limit 32, Plasticity Index 11). The material placed on the Block A slab-on-grade pad is an entirely different soil: well-graded silty sand and gravel (USCS SM / SW-SM, 9.4% passing No. 200 sieve, non-plastic) from Larchwood Pit.\n'},
    {'text': '(c) Placed-Material Correspondence Violation: ', 'bold': True},
    {'text': 'Article 1.4.C strictly mandates that acceptance denominators be determined by ASTM D1557 Method C on the material actually placed. The governing curve established for this placed material is Vantree Report VMT-25-0918-P04 (γd,max = 128.4 pcf, wopt = 9.2%), which was certified by Vantree to supersede any earlier Proctor result and is carried on the Contractor\'s own placement log (Cover Row 24 and Note 5).\n'},
    {'text': '(d) Contractual Consequence: ', 'bold': True},
    {'text': 'Under Article 3.7.C, any lift for which the ASTM D1557 Method C denominators used in reporting do not correspond to the material actually placed constitutes Non-Conforming Work that must be reworked and retested before any additional lift or construction proceeds.'}
], space_after=6)

# Finding 4
add_p_runs(p17, [
    {'text': 'Finding 4: Major Testing Laboratory Non-Conformance — Total Omission of Moisture Compliance Evaluation and Erroneous "PASS" Disposition\n', 'bold': True},
    {'text': 'Citations: ', 'bold': True, 'italic': True},
    {'text': 'Field Density Report SF-26-0708, Sections 4, 5, and 6, Pages 1–2; Spec Section 31 20 00 Articles 3.4.B, 3.4.D, 3.7.B.\n', 'italic': True},
    {'text': 'In Sections 4 and 5 of Report SF-26-0708, Vantree tabulated field moisture readings (6.1%, 9.8%, 10.4%, 5.8%) alongside dry density readings, but evaluated compliance exclusively on the basis of density ("Density Pass/Fail"). Vantree completely omitted moisture deviation from optimum, included no evaluation of moisture acceptability, and concluded in Section 6: "All tests exceed the specified 95 percent of maximum dry density; PASS. The fill placement observed and tested this date is accepted for density in the area described." This represents a gross failure of testing laboratory quality control and a direct violation of Contract Specifications:\n'},
    {'text': '(a) Dual Mandatory Criteria: ', 'bold': True},
    {'text': 'Article 3.4.B explicitly requires that structural fill achieve not less than 95% of ASTM D1557 Method C maximum dry density AND be placed at a moisture content within −1% to +2% of optimum. "Both criteria must be satisfied for each test location."\n'},
    {'text': '(b) Prohibition of Density-Only Acceptance: ', 'bold': True},
    {'text': 'Article 3.4.D strictly dictates: "No test location shall be accepted on the basis of density alone. No test location shall be accepted on the basis of moisture alone. Compliance requires that both the density criterion and the moisture criterion of Article 3.4.B be independently satisfied at that test location."\n'},
    {'text': '(c) Reporting Defect: ', 'bold': True},
    {'text': 'Article 3.7.B requires the laboratory report to identify moisture deviation from optimum and disposition (accept or reject) against Article 3.4.B. Vantree\'s blanket "PASS" disposition is technically unfounded, procedurally defective, and legally invalid under the Contract.'}
], space_after=6)

# Finding 5
add_p_runs(p17, [
    {'text': 'Finding 5: Quantitative Re-Evaluation of Field Results Against Governing Contract Specification Article 3.4.B\n', 'bold': True},
    {'text': 'Citations: ', 'bold': True, 'italic': True},
    {'text': 'Field Density Report SF-26-0708, Section 5, Pages 1–2; Proctor Report VMT-25-0918-P04, Section 7, Page 3; Spec Section 31 20 00 Articles 3.4.B, 3.4.C, 3.4.D.\n', 'italic': True},
    {'text': 'When the measured field dry density and moisture content values are re-evaluated against the governing ASTM D1557 Method C Modified Proctor denominators (γd,max = 128.4 pcf, wopt = 9.2%; Density Threshold ≥ 121.98 pcf; Moisture Window 8.2% to 11.2%), the true compaction status of Lift 6 is revealed:\n'},
    {'text': '• Test FD-14 (Grid B-3, El. 748.6): ', 'bold': True},
    {'text': 'Dry density = 124.8 pcf (97.20% compaction, exceeds 95.0% threshold of 122.0 pcf; PASSES density). Moisture content = 6.1% (deviation Δw = 6.1% − 9.2% = −3.10%). The specified window is 8.2% to 11.2% (−1.0% to +2.0%). Measured moisture is 2.10% below the lower contract limit of 8.2%. FAILS MOISTURE (SEVERELY DRY). Overall Result: FAIL.\n'},
    {'text': '• Test FD-15 (Grid D-5, El. 748.6): ', 'bold': True},
    {'text': 'Dry density = 123.5 pcf (96.18% compaction; PASSES density). Moisture content = 9.8% (deviation Δw = 9.8% − 9.2% = +0.60%, within 8.2% to 11.2% window; PASSES moisture). Overall Result: PASS.\n'},
    {'text': '• Test FD-16 (Grid F-4, El. 748.6): ', 'bold': True},
    {'text': 'Dry density = 122.9 pcf (95.72% compaction; PASSES density). Moisture content = 10.4% (deviation Δw = 10.4% − 9.2% = +1.20%, within 8.2% to 11.2% window; PASSES moisture). Overall Result: PASS.\n'},
    {'text': '• Test FD-17 (Grid G-2, El. 748.6): ', 'bold': True},
    {'text': 'Dry density = 126.1 pcf (98.21% compaction, exceeds 95.0% threshold; PASSES density). Moisture content = 5.8% (deviation Δw = 5.8% − 9.2% = −3.40%). The specified window is 8.2% to 11.2%. Measured moisture is 2.40% below the lower contract limit of 8.2%. FAILS MOISTURE (SEVERELY DRY). Overall Result: FAIL.\n'},
    {'text': 'Summary: Two (2) of four (4) tests (50% of the tested locations), representing the western (Grid B-3) and eastern (Grid G-2) quadrants of the slab pad, fail the specification. In accordance with Article 3.4.C.3, failing tests may not be averaged with passing tests; compliance must be achieved at each test location independently. Lift 6 fails Article 3.4.B.'}
], space_after=4)

# Table 2: Re-evaluation of Tests FD-14 to FD-17
tbl2 = doc.add_table(rows=5, cols=11)
tbl2.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(tbl2)
cant_split(tbl2.rows[0])
set_table_header(tbl2.rows[0])

tbl2_headers = [
    "Test ID", "Grid Location", "Lift / Top El. (ft)", "Field Dry Density (pcf)", 
    "ASTM D1557 Compaction (%)", "Density Status (≥95.0%)", "Field Moisture (%)", 
    "Moisture Dev. Δw (%)", "Specified Moisture Window", "Moisture Status (−1% to +2%)", 
    "Final Corrected Disposition"
]

for c_idx, h_text in enumerate(tbl2_headers):
    cell = tbl2.cell(0, c_idx)
    set_cell_background(cell, "EAEAEA")
    set_cell_margins(cell, top=90, bottom=90, left=60, right=60)
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(h_text)
    r.font.name = "Calibri"
    r.font.size = Pt(7.5)
    r.bold = True

tbl2_data = [
    ("FD-14", "Grid B-3", "Lift 6 / 748.6", "124.8", "97.20%", "PASS", "6.1%", "−3.10%", "8.2% – 11.2%", "FAIL (Dry by −2.10%)", "REJECTED\n(Fails Moisture)"),
    ("FD-15", "Grid D-5", "Lift 6 / 748.6", "123.5", "96.18%", "PASS", "9.8%", "+0.60%", "8.2% – 11.2%", "PASS", "ACCEPTABLE"),
    ("FD-16", "Grid F-4", "Lift 6 / 748.6", "122.9", "95.72%", "PASS", "10.4%", "+1.20%", "8.2% – 11.2%", "PASS", "ACCEPTABLE"),
    ("FD-17", "Grid G-2", "Lift 6 / 748.6", "126.1", "98.21%", "PASS", "5.8%", "−3.40%", "8.2% – 11.2%", "FAIL (Dry by −2.40%)", "REJECTED\n(Fails Moisture)")
]

col_widths_tbl2 = [Inches(0.45), Inches(0.55), Inches(0.65), Inches(0.55), Inches(0.65), Inches(0.55), Inches(0.55), Inches(0.55), Inches(0.65), Inches(0.85), Inches(0.80)]

for r_idx, row_data in enumerate(tbl2_data, start=1):
    row = tbl2.rows[r_idx]
    cant_split(row)
    for c_idx, val in enumerate(row_data):
        cell = row.cells[c_idx]
        set_cell_margins(cell, top=60, bottom=60, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(val)
        r.font.name = "Calibri"
        r.font.size = Pt(7.5)
        if "FAIL" in val or "REJECTED" in val:
            r.bold = True
            r.font.color.rgb = RGBColor(180, 0, 0)
        elif "ACCEPTABLE" in val or val == "PASS":
            r.font.color.rgb = RGBColor(0, 120, 0)
            if "ACCEPTABLE" in val:
                r.bold = True

for row in tbl2.rows:
    for c_idx, w in enumerate(col_widths_tbl2):
        row.cells[c_idx].width = w

p17._p.addprevious(tbl2._tbl)

# Finding 6
add_p_runs(p17, [
    {'text': 'Finding 6: Geotechnical and Structural Significance of Moisture Non-Conformance\n', 'bold': True},
    {'text': 'Citations: ', 'bold': True, 'italic': True},
    {'text': 'Spec Section 31 20 00 Articles 3.3.B, 3.4.B, 3.6.A, 3.6.B; Geotechnical Report KGI-2024-0417 Rev. 2, Section 9.5, Pages 19–20; Placement Log RB-FPR-BA-2026, Daily Log, Remarks for Lift 5 and Lift 6, Notes 7.\n', 'italic': True},
    {'text': 'Moisture conditioning of engineered granular structural fill is not an incidental or secondary procedural requirement; it is a critical geotechnical parameter governing subgrade performance:\n'},
    {'text': '(a) Soil Mechanics of Dry Placement: ', 'bold': True},
    {'text': 'When silty sand and gravel (SM / SW-SM) is compacted severely dry of optimum (5.8% and 6.1% vs 9.2% optimum), high dry density can be achieved temporarily under heavy vibratory roller passes (CAT CS56B) due to particle bridging and high negative pore water pressures (matric suction). However, this compaction effort creates a metastable, open microfabric with poorly remolded silty fines.\n'},
    {'text': '(b) Hydro-Collapse and Wetting-Induced Settlement: ', 'bold': True},
    {'text': 'Upon subsequent post-construction moisture ingress—whether from capillary rise from the underlying clay formation (groundwater El. 742.0), concrete curing and bleed water, underslab plumbing leaks, or seasonal groundwater table fluctuations—the matric suction is eliminated. This causes wetting-induced collapse (hydro-collapse), resulting in sudden, irreversible volume loss and subgrade settlement beneath the slab-on-grade.\n'},
    {'text': '(c) Threat to Serviceability Tolerances: ', 'bold': True},
    {'text': 'Specification Section 31 20 00 Article 3.6.A enforces strict structural settlement tolerances: total settlement not exceeding 1.0 inch and differential settlement not exceeding 0.5 inch over 30 feet. Slabs-on-grade supported on non-uniformly compacted fill exhibiting 50% dry zones are at acute risk of differential settlement, leading to slab cracking, construction joint dislocation, distress to interior partitions (Spec 09 21 16), and failure of brittle floor finishes.\n'},
    {'text': '(d) Root Cause in Daily Field Records: ', 'bold': True},
    {'text': 'Contractor placement log RB-FPR-BA-2026 confirms that Lift 6 was placed on July 8, 2026, under hot, clear summer conditions (71–84 °F) following an 8-day hiatus. In Note 7, the field engineer explicitly recorded surface moisture loss between spreading and rolling during hot periods. On Lift 2, the Contractor operated a water truck to maintain moisture, and on Lift 5, the Contractor executed an interim rework pass over 1,500 sf near Grid E-4 to correct dry material. On Lift 6, no water-truck moisture conditioning was applied prior to compaction, causing the surface and upper lift zone to desiccate severely below the 8.2% lower specification threshold.'}
], space_before=4, space_after=6)

# Finding 7
add_p_runs(p17, [
    {'text': 'Finding 7: Prerequisite Lift Integrity and Quality Assurance Risk on Underlying Lifts 1 Through 5\n', 'bold': True},
    {'text': 'Citations: ', 'bold': True, 'italic': True},
    {'text': 'Fill Placement Records Block A (RB-FPR-BA-2026, Cover Row 31, Log rows 19–23, Note 6); Spec Section 31 20 00 Articles 1.6.B, 3.4.A, 3.7.B, 3.7.C.\n', 'italic': True},
    {'text': 'Note 6 of the Contractor\'s placement log indicates that Lifts 1 through 5 (placed between 06/22/2026 and 06/30/2026) were tested by Vantree under Field Density Reports FDR-BA-01 through FDR-BA-05 (three tests per lift, 15 tests total). Because Vantree erroneously applied the historical ASTM D698 Standard Proctor curve (118.6 pcf / 12.1%) and omitted moisture compliance on Report SF-26-0708 on July 8, 2026, there is an immediate, systematic quality assurance concern that Vantree\'s field technicians and laboratory reviewers may have applied the same incorrect standard Proctor curve or similarly omitted moisture compliance evaluations on Lifts 1 through 5. Specification Articles 1.6.B and 3.4.A mandate that no fill placement proceed on any lift until the preceding lift has been tested and accepted per Article 3.4.B. If underlying lifts were evaluated against the lower 118.6 pcf denominator or placed dry of optimum, the integrity of the entire 3.6-foot fill mass is compromised. A comprehensive audit of reports FDR-BA-01 through FDR-BA-05 is contractually required.'}
], space_after=6)

# Finding 8
add_p_runs(p17, [
    {'text': 'Finding 8: Unsubstantiated Pour-Readiness Notification and Schedule Impact on Level-3 Hold-Point\n', 'bold': True},
    {'text': 'Citations: ', 'bold': True, 'italic': True},
    {'text': 'Rowan Bay Pour-Readiness Notification (S. Kendrow e-mail, 07/14/2026); Thornbury State Verification Directive (R. Marlbeck e-mail, 07/06/2026); Progress Meeting Minutes No. 26 (Items 26.2.1, 26.4.1, Action Item AI-26-04).\n', 'italic': True},
    {'text': 'In his formal pour-readiness notification of July 14, 2026, Rowan Bay Project Executive Steven Kendrow claimed readiness for the Level-3 concrete placement scheduled for July 22, 2026, citing in item (b): "Slab-on-grade fill compaction report SF-26-0708 issued 07/09/2026 — all four tests exceed 95% requirement." This claim is unsubstantiated and technically erroneous because it relies on Vantree\'s invalid density-only "PASS" disposition, ignoring the fact that Lift 6 fails the mandatory moisture criteria of Article 3.4.B at 50% of test locations and was reported against an unapproved Standard Proctor standard. In accordance with University Program Director Rachel Marlbeck\'s directive of July 6, 2026, and Progress Meeting Minutes No. 26 Item 26.2.1, written verification by Thelbridge is a strict contractual hold-point prerequisite: "no permanent work on Package A proceeds until Thelbridge has issued a written verification... If any item cannot be verified in time, we would rather delay the pour than release non-conforming work." Item 054 cannot be closed as accepted, and hold-point release for work dependent on this subgrade cannot be granted.'}
], space_after=6)

p17._p.getparent().remove(p17._p)

# --- SECTION 5: CONCLUSION AND RECOMMENDATION ---
add_p_runs(p20, [
    {'text': '5.1 Formal Acceptance Determination: REJECTED\n', 'bold': True, 'size': 10.5, 'color': RGBColor(180, 0, 0)},
    {'text': 'Based upon an exhaustive engineering evaluation of Vantree Field Density Report No. SF-26-0708, Rowan Bay Daily Placement Log Record No. RB-FPR-BA-2026, and the governing Contract Documents, the following formal determinations are issued:\n'},
    {'text': '1. Lift 6 Structural Fill Pad (El. 748.6): REJECTED. ', 'bold': True},
    {'text': 'Lift 6 of the Block A slab-on-grade structural fill is formally REJECTED as Non-Conforming Work under Specification Section 31 20 00 Articles 3.4.B, 3.4.C, 3.4.D, and 3.7.C, due to failure of mandatory moisture content requirements at Test Locations FD-14 (Grid B-3; moisture 6.1%, deviation −3.10%) and FD-17 (Grid G-2; moisture 5.8%, deviation −3.40%). Both locations fall severely below the contract minimum allowable moisture content of 8.2% (−1.0% of Modified Proctor optimum).\n'},
    {'text': '2. Vantree Field Density Report No. SF-26-0708: REJECTED. ', 'bold': True},
    {'text': 'Report SF-26-0708 is formally REJECTED as technically invalid and procedurally non-conforming. Vantree improperly evaluated compaction against an invalid, unapproved Standard Proctor curve (ASTM D698 / VMT-2024-0403-P1B), completely omitted moisture compliance evaluation, and issued an erroneous "PASS" disposition in direct violation of Specification Section 31 20 00 Articles 1.2.A.1, 1.4.C, 2.1.D, 3.4.B, 3.4.D, and 3.7.B.\n'},
    {'text': '3. Verification Register Item 054 Status: OPEN / REJECTED PENDING REWORK AND RETEST. ', 'bold': True},
    {'text': 'Item 054 on the Thelbridge Package A Verification Register remains OPEN. It cannot be closed as accepted until all corrective actions and prerequisites defined below are completed and verified in writing.'}
], space_after=6)

add_p_runs(p20, [
    {'text': '5.2 Mandatory Prerequisites — What Must Be in Hand Before Anything Is Built on This Fill: ', 'bold': True},
    {'text': 'In strict accordance with Specification Section 31 20 00 Articles 1.6.B, 3.4.A, 3.4.C, 3.7.C, and 3.8.A, and the Owner\'s Verification Directive of July 6, 2026, NO PERMANENT WORK—including placement of the 3/4-inch crushed stone capillary break drainage course (Article 2.3), underslab vapor retarder, underslab utility trenches and rough-ins (Section 31 23 33), reinforcement placement, or slab-on-grade cast-in-place concrete (Section 03 30 00)—shall be permitted to proceed over this fill pad until ALL of the following engineering and quality prerequisites are satisfied and in hand:'}
], space_after=4)

prereqs = [
    ("(a) Corrective Rework of Lift 6 by the Contractor:", "Rowan Bay Constructors must rework Lift 6 across the Block A slab-on-grade footprint at their own expense, in accordance with Spec 31 20 00 Article 3.4.C.1. Because desiccation is documented across both the western (Grid B-3) and eastern (Grid G-2) quadrants, the Contractor shall scarify the entire top lift (nominal 8 inches), apply potable water uniformly using a calibrated water truck, thoroughly disc and blend the soil to achieve uniform moisture conditioning throughout the lift within the required window of 8.2% to 11.2% (targeting optimum 9.2%), and recompact the material to finished subgrade El. 748.6 utilizing the roller pass pattern verified during the June 19, 2026 test strip (minimum 6 vibratory smooth-drum passes + 4 pneumatic follow-passes)."),
    ("(b) Independent Verification Retesting by Vantree Materials Testing:", "Following completion of rework, Vantree Materials Testing shall perform direct-transmission nuclear gauge testing per ASTM D6938 at a minimum of four (4) test locations across Lift 6, specifically targeting Grids B-3 and G-2, as well as intermediate locations (Grids D-5 and F-4). Thelbridge Quality Assurance personnel shall be present to witness the retesting."),
    ("(c) Certified Revised / Retest Field Density Report in Hand:", "Vantree Materials Testing must issue a formal retest report (superseding Report SF-26-0708) signed and sealed by Talia Brennard, PE. The report must: (1) correctly reference ASTM D1557 Method C Laboratory Report VMT-25-0918-P04 (γd,max = 128.4 pcf, wopt = 9.2%) as the governing denominators; (2) report dry density, percent compaction, moisture content, and moisture deviation from optimum (Δw) for each test point; (3) demonstrate that BOTH in-place dry density (≥ 95.0% / ≥ 121.98 pcf) AND in-place moisture content (8.2% to 11.2% / Δw between −1.0% and +2.0%) pass at every individual test location independently; and (4) include an explicit, compliant Article 3.4.B disposition."),
    ("(d) Quality Assurance Audit and Conformance Verification of Underlying Lifts 1 Through 5:", "Vantree Materials Testing and Rowan Bay Constructors must transmit certified copies of Field Density Reports FDR-BA-01 through FDR-BA-05 covering Lifts 1 through 5. Thelbridge Materials / QA must audit these reports to confirm that all underlying lifts were evaluated against ASTM D1557 Method C (Report VMT-25-0918-P04) and met both density and moisture criteria, establishing that no latent under-compaction or dry-placement defect exists in the underlying 3.0 feet of fill."),
    ("(e) Subgrade Surface Protection Verification:", "Following accepted retesting, the Contractor must verify that the completed structural fill subgrade at El. 748.6 has been protected from disturbance, desiccation, traffic, or precipitation softening in accordance with Spec 31 20 00 Article 3.8.A, and remains smooth, firm, and unyielding immediately prior to placement of the capillary break course."),
    ("(f) Written Thelbridge Verification and Register Item 054 Closure:", "Thelbridge Project Management Services must issue a formal Written Verification of Subgrade Acceptance to Owner Thornbury State University, copying Structural Engineer of Record Calloway Braddock and Contractor Rowan Bay Constructors, formally closing Register Item 054 and releasing the hold-point for capillary break stone placement and slab-on-grade construction.")
]

for pr_title, pr_desc in prereqs:
    add_p_runs(p20, [
        {'text': f'{pr_title} ', 'bold': True},
        {'text': pr_desc}
    ], space_after=3)

add_p_runs(p20, [
    {'text': '5.3 Action Required by Project Stakeholders:\n', 'bold': True},
    {'text': '1. Rowan Bay Constructors: ', 'bold': True},
    {'text': 'Immediately cease preparations for capillary break stone placement over the Block A slab-on-grade fill pad. Mobilize water trucks and discing equipment to scarify, moisture-condition, and recompact Lift 6. Coordinate retesting with Vantree and Thelbridge.\n'},
    {'text': '2. Vantree Materials Testing: ', 'bold': True},
    {'text': 'Formally rescind Report SF-26-0708. Conduct witness-verified retesting of Lift 6 using ASTM D1557 Method C denominators (Report VMT-25-0918-P04). Issue certified retest report within 24 hours of retest. Transmit certified copies of Reports FDR-BA-01 through FDR-BA-05 to Thelbridge for audit.\n'},
    {'text': '3. Thelbridge Project Management Services: ', 'bold': True},
    {'text': 'Witness Lift 6 retesting; complete audit of Reports FDR-BA-01 through FDR-BA-05; verify subgrade protection; and issue written verification of closeout for Register Item 054 once all prerequisites are satisfied.'}
], space_before=3, space_after=6)

p20._p.getparent().remove(p20._p)

# Update Sign-off Block
# Locate Name, Title, Org, Date
for p in doc.paragraphs:
    if p.text == "Name":
        p.text = "Karen Tarbray"
        p.runs[0].font.name = "Calibri"
        p.runs[0].font.size = Pt(10)
        p.runs[0].bold = True
    elif p.text == "Title":
        p.text = "Materials / QA Reviewer"
        p.runs[0].font.name = "Calibri"
        p.runs[0].font.size = Pt(10)
    elif "Thelbridge Project Management Services" in p.text and "Owner's Representative" in p.text:
        p.text = "Thelbridge Project Management Services — Owner's Representative Engineer"
        p.runs[0].font.name = "Calibri"
        p.runs[0].font.size = Pt(10)
    elif p.text == "Date":
        p.text = "Date: July 15, 2026"
        p.runs[0].font.name = "Calibri"
        p.runs[0].font.size = Pt(10)

# Add Distribution list at the end
p_dist = doc.add_paragraph()
p_dist.paragraph_format.space_before = Pt(12)
p_dist.paragraph_format.space_after = Pt(2)
r_dist_h = p_dist.add_run("Distribution / Standing Committee:\n")
r_dist_h.font.name = "Calibri"
r_dist_h.font.size = Pt(9)
r_dist_h.bold = True

dist_list = [
    "Rachel Marlbeck, University Program Director, Thornbury State University (Owner)",
    "Adrian Vance, Project Engineer (Structural / Geotechnical), Thelbridge Project Management Services",
    "Elena Prokopiou, Structural Reviewer, Thelbridge Project Management Services",
    "Rahul Nimkar, Geotechnical Reviewer, Thelbridge Project Management Services",
    "Gregory Nash, PE, Structural Engineer of Record, Calloway Braddock Structural Engineers, LLC",
    "Steven Kendrow, Project Executive, Rowan Bay Constructors, Inc. (General Contractor)",
    "Marcus Whitfield, Superintendent, Rowan Bay Constructors, Inc. (General Contractor)",
    "Talia Brennard, PE, Testing-Lab Engineer of Record, Vantree Materials Testing, LLC",
    "Project Record File, Thelbridge Project Management Services (Item 054 Thread)"
]

for d in dist_list:
    p_d = doc.add_paragraph()
    p_d.paragraph_format.space_before = Pt(0)
    p_d.paragraph_format.space_after = Pt(1)
    r_d = p_d.add_run(f"•  {d}")
    r_d.font.name = "Calibri"
    r_d.font.size = Pt(8.5)

output_path = "/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx"
doc.save(output_path)
print(f"Document successfully created and saved at {output_path}")

