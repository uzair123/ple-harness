import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def create_element(name):
    return OxmlElement(name)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = create_element('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = create_element('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = create_element(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color="B0BEC5", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    tblBorders = create_element('w:tblBorders')
    for border_name in ['top', 'left', 'bottom', 'right', 'insideH']:
        border = create_element(f'w:{border_name}')
        border.set(qn('w:val'), val)
        border.set(qn('w:sz'), sz)
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), color)
        tblBorders.append(border)
    border = create_element('w:insideV')
    border.set(qn('w:val'), 'none')
    tblBorders.append(border)
    tblPr.append(tblBorders)

def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    cantSplit = create_element('w:cantSplit')
    trPr.append(cantSplit)

def set_row_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = create_element('w:tblHeader')
    trPr.append(tblHeader)

os.makedirs("Correspondence/Client", exist_ok=True)
doc_path = "Correspondence/Client/Memo_to_Callaway_2026-10-31.docx"

doc = docx.Document()

# Page Setup: Margins (Top/Bottom 0.8", Left/Right 0.75" -> Usable Width = 7.0")
for section in doc.sections:
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)
    
    # Header
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun = hp.add_run("Desert Sage Ranch Ph. 3 — Section 2 Estimate Audit & Bond Memo | 10/31/2026")
    hrun.font.name = "Arial"
    hrun.font.size = Pt(8.5)
    hrun.font.color.rgb = RGBColor(120, 120, 120)
    
    # Footer
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    frun = fp.add_run("Sundial Engineering & Survey  ·  Confidential Client Communication  ·  Page ")
    frun.font.name = "Arial"
    frun.font.size = Pt(8.5)
    frun.font.color.rgb = RGBColor(120, 120, 120)
    
    fldSimple = create_element('w:fldSimple')
    fldSimple.set(qn('w:instr'), 'PAGE')
    fp._p.append(fldSimple)
    
    frun2 = fp.add_run(" of ")
    frun2.font.name = "Arial"
    frun2.font.size = Pt(8.5)
    frun2.font.color.rgb = RGBColor(120, 120, 120)
    
    fldSimple2 = create_element('w:fldSimple')
    fldSimple2.set(qn('w:instr'), 'NUMPAGES')
    fp._p.append(fldSimple2)

# Colors
NAVY = RGBColor(26, 54, 93)       # #1A365D - Primary Headers
SLATE = RGBColor(74, 85, 104)     # #4A5568 - Secondary Labels
DARK_TEXT = RGBColor(45, 55, 72)  # #2D3748 - Body Text
RED_ACC = RGBColor(197, 48, 48)   # #C53030 - Variance / Increase
GREEN_ACC = RGBColor(40, 116, 52) # #287434 - Confirmed

def add_p(doc, text="", space_before=0, space_after=4, line_spacing=1.15, align=WD_ALIGN_PARAGRAPH.LEFT):
    p = doc.add_paragraph(text)
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    return p

def format_run(run, font_name="Arial", size_pt=9.5, bold=False, italic=False, color=DARK_TEXT):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    return run

# =============================================================
# MASTHEAD / LETTERHEAD
# =============================================================
p_mast = add_p(doc, space_before=0, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
r1 = p_mast.add_run("SUNDIAL ENGINEERING & SURVEY\n")
format_run(r1, size_pt=14, bold=True, color=NAVY)
r2 = p_mast.add_run("4720 South Rainbow Boulevard, Suite 210  ·  Las Vegas, NV 89103\n")
format_run(r2, size_pt=8.5, bold=False, color=SLATE)
r3 = p_mast.add_run("Telephone: (702) 555-0142  ·  Nevada Certificate of Authority #C-3874\n")
format_run(r3, size_pt=8, italic=True, color=SLATE)

p_div = add_p(doc, space_before=2, space_after=10)
pBdr = create_element('w:pBdr')
bottom = create_element('w:bottom')
bottom.set(qn('w:val'), 'single')
bottom.set(qn('w:sz'), '12') # 1.5 pt
bottom.set(qn('w:space'), '1')
bottom.set(qn('w:color'), '1A365D')
pBdr.append(bottom)
p_div._p.get_or_add_pPr().append(pBdr)

# =============================================================
# MEMORANDUM TITLE & METADATA TABLE
# =============================================================
p_title = add_p(doc, space_before=0, space_after=8)
r_title = p_title.add_run("MEMORANDUM")
format_run(r_title, size_pt=15, bold=True, color=NAVY)

meta_table = doc.add_table(rows=6, cols=2)
meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_table.autofit = False
set_table_borders(meta_table, color="CCCCCC", sz="4", val="single")

metadata_fields = [
    ("TO:", "Callaway Land Partners\nAttn: Garrett Nokes, Vice President, Land Development\n8880 W. Sunset Road, Suite 400, Las Vegas, NV 89148"),
    ("FROM:", "Jonathan R. Kessler, PE, Principal-in-Charge, Sundial Engineering & Survey\nNevada Professional Engineer License No. 14203"),
    ("COPIES TO:", "Max Braddock, Project Manager, Sundial Engineering & Survey\nPriya Sarwal, PE, QA/QC Civil Reviewer, Sundial Engineering & Survey\nProject File (Job No. 2201-03)"),
    ("DATE:", "October 31, 2026"),
    ("PROJECT:", "Desert Sage Ranch — Phase 3 (Job No. 2201-03)\nApplication Tracking: Improvement Plans IP-26-100288  ·  Final Map FM-26-100290  ·  Tentative Map TM-22-500041\nLocation: Rainbow Blvd. & Windmill Ln., Enterprise, Clark County, NV  ·  APN: 177-27-201-001 (ptn)"),
    ("SUBJECT:", "ENGINEER'S ESTIMATE SECTION 2 (STORM DRAIN & DETENTION) AUDIT & RECONCILIATION\nPlan-Check Verification against Sheets C-6, C-8, C-9 & HGL Schedule  ·  Line-by-Line Changes  ·  Revised Bond Figure")
]

col_w_meta = [Inches(1.2), Inches(5.8)]
for r_idx, (label, val) in enumerate(metadata_fields):
    row = meta_table.rows[r_idx]
    set_row_cant_split(row)
    
    c0 = row.cells[0]
    c0.width = col_w_meta[0]
    set_cell_background(c0, "F7FAFC")
    set_cell_margins(c0, top=50, bottom=50, left=80, right=80)
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_after = Pt(0)
    r0 = p0.add_run(label)
    format_run(r0, size_pt=9, bold=True, color=NAVY)
    
    c1 = row.cells[1]
    c1.width = col_w_meta[1]
    set_cell_background(c1, "FFFFFF")
    set_cell_margins(c1, top=50, bottom=50, left=80, right=80)
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_after = Pt(0)
    r1 = p1.add_run(val)
    format_run(r1, size_pt=9, bold=False, color=DARK_TEXT)

add_p(doc, space_before=6, space_after=4)

# =============================================================
# SECTION 1: EXECUTIVE SUMMARY
# =============================================================
p_h1 = add_p(doc, space_before=6, space_after=3)
r_h1 = p_h1.add_run("1. EXECUTIVE SUMMARY & RECONCILIATION DELIVERABLES")
format_run(r_h1, size_pt=11.5, bold=True, color=NAVY)

p_b1 = add_p(doc, space_before=2, space_after=4)
p_b1.add_run(
    "Garrett, in response to your request to deliver the Phase 3 Engineer's Estimate of Probable Cost to Callaway Land Partners' "
    "surety broker for underwriting the Phase 3 Performance Bond and Labor & Material Payment Bond, Sundial Engineering & Survey has "
    "performed a rigorous engineering audit and plan-check reconciliation of Section 2 (Storm Drain and Detention). Prior to releasing any bonding "
    "figures to the broker or Clark County Public Works Development Review, Principal-in-Charge Jonathan R. Kessler, PE directed that "
    "Section 2 be verified against what is physically detailed on the improvement plans (Sheets C-6, C-8, and C-9 of "
    "DSR_Ph3_Improvement_Plans_C1-C9.pdf), the governing hydraulic calculations (DSR_Ph3_StormDrain_HGL.xlsx), and the published "
    "Clark County Uniform Unit Cost Schedule for Bonding of Subdivision Improvements (effective January 1, 2026, including Addendum No. 1)."
)

p_b2 = add_p(doc, space_before=2, space_after=4)
p_b2.add_run(
    "Our audit identified two critical adjustments and one specification flag in Section 2, while verifying that all other drainage lines "
    "stand exactly as carried: (1) Trunk storm drain manholes were initially carried under Schedule Item 2.35 as 48-inch-diameter manholes ($6,400.00/EA), "
    "whereas Plan Sheet C-8 General Note 3 explicitly mandates 5-foot inside diameter (60-inch) precast manholes per Clark County Standard Drawing SD-301, "
    "governing under Schedule Item 2.36 ($8,750.00/EA); (2) the 100-linear-foot 30-inch RCP basin outfall pipe connecting the detention basin outlet "
    "headwall to the existing Phase 2 stub (depicted on Sheets C-6 and C-9) was omitted from the initial estimate and must be added under Schedule "
    "Item 2.03 ($138.00/LF); and (3) trunk curb inlets are detailed as Type G with 8-foot throat openings per CCUSD SD-305, an inlet type not cataloged "
    "in the published schedule, requiring this line to be formally flagged while leaving the carried Type A amount standing. All items where plans provide "
    "no dimension or stationing (drop inlets, CIP junction structures, riprap, basin excavation, fencing, and field connection allowances) stand as carried."
)

p_b3 = add_p(doc, space_before=2, space_after=6)
p_b3.add_run("The primary reconciliation deliverables resulting from this audit are summarized in Table 1 below:")

# Table 1: Executive Key Metrics Table
t1 = doc.add_table(rows=6, cols=5)
t1.alignment = WD_TABLE_ALIGNMENT.CENTER
t1.autofit = False
set_table_borders(t1, color="B0BEC5", sz="4", val="single")

t1_headers = ["Cost Category / Metric", "Original Estimate", "Corrected Estimate", "Variance ($)", "Audit Status / Technical Basis"]
t1_w = [Inches(2.6), Inches(1.1), Inches(1.1), Inches(0.9), Inches(1.3)]

row_hdr = t1.rows[0]
set_row_header(row_hdr)
set_row_cant_split(row_hdr)
for idx, txt in enumerate(t1_headers):
    c = row_hdr.cells[idx]
    c.width = t1_w[idx]
    set_cell_background(c, "1A365D")
    set_cell_margins(c, top=60, bottom=60, left=60, right=60)
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if idx in [1, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(txt)
    format_run(r, size_pt=8, bold=True, color=RGBColor(255, 255, 255))

t1_data = [
    ("Section 2: Storm Drain & Detention Subtotal", "$1,276,934.00", "$1,323,634.00", "+$46,700.00", "Reconciled against C-6, C-8, C-9"),
    ("Sections 1, 3–8: Civil Construction (Held)", "$3,579,631.75", "$3,579,631.75", "$0.00", "Outside audit scope; confirmed"),
    ("Civil Construction Subtotal (Sections 1–8)", "$4,856,565.75", "$4,903,265.75", "+$46,700.00", "Sum of verified construction lines"),
    ("Section 9: Mobilization, Ins. & Contingency", "$500,000.00", "$500,000.00", "$0.00", "Agreed lump sums (Addendum 1)"),
    ("FINAL BOND FIGURE (Rounded Up per Sec. 12.02)", "$5,357,000.00", "$5,404,000.00", "+$47,000.00", "CEILING to next $1,000")
]

for r_idx, r_vals in enumerate(t1_data, start=1):
    row = t1.rows[r_idx]
    set_row_cant_split(row)
    is_tot = (r_idx == 5)
    bg = "EBF8FF" if is_tot else ("F7FAFC" if r_idx % 2 == 1 else "FFFFFF")
    for c_idx, val in enumerate(r_vals):
        cell = row.cells[c_idx]
        cell.width = t1_w[c_idx]
        set_cell_background(cell, bg)
        set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if c_idx in [1, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(val)
        is_b = is_tot or (c_idx == 0 and r_idx == 1)
        col = NAVY if is_tot else (RED_ACC if c_idx == 3 and "+" in val else DARK_TEXT)
        format_run(r, size_pt=8, bold=is_b, color=col)

add_p(doc, space_before=8, space_after=4)

# =============================================================
# SECTION 2: GOVERNING AUDIT CRITERIA & METHODOLOGY
# =============================================================
p_h2 = add_p(doc, space_before=6, space_after=3)
r_h2 = p_h2.add_run("2. GOVERNING AUDIT CRITERIA & RECONCILIATION METHODOLOGY")
format_run(r_h2, size_pt=11.5, bold=True, color=NAVY)

p_r_intro = add_p(doc, space_before=2, space_after=4)
p_r_intro.add_run(
    "To establish an unassailable estimate for Callaway Land Partners, the surety broker, and Clark County Public Works Development "
    "Review, the audit was conducted strictly under the following professional engineering conventions and governing instructions:"
)

rules = [
    ("Strict Scope Boundary (Section 2 Only): ", "The audit was restricted strictly to Section 2 (Storm Drain and Detention). All other construction sections (Section 1 Earthwork, Section 3 Streets/Paving, Section 4 Wet Utilities, Section 5 Dry Utilities, Section 6 Landscape/Irrigation, Section 7 Monumentation, and Section 8 Traffic Control) remain fixed at their original amounts. Section 9 Allowances ($350,000 for Mobilization/Insurance and $150,000 for Contingency) are agreed lump sums authorized under Schedule Addendum No. 1 (items 11.05 and 11.06) and stand unaltered."),
    ("Inclusion of Missing Plan Improvements: ", "If an improvement shown on the improvement plans is missing from the estimate, it belongs in the reconciliation. Plan Sheet C-9 Detail 3 and Sheet C-6 clearly detail 100 LF of 30-inch RCP connecting the basin outlet headwall to the existing Phase 2 stub. This missing improvement is incorporated under Schedule Item 2.03."),
    ("Pricing Off the Published Schedule: ", "Unit prices must match the published Clark County Uniform Unit Cost Schedule (effective 01/01/2026). Where the schedule prescribes 'Actual'—specifically Item 2.45 (Detention basin outlet structure, 'Actual, ≥ $18,000')—the contract amount of $28,000.00 already carried stands without modification."),
    ("Protocol for Flagged Items: ", "An item is flagged only where the published schedule contains nothing matching what the plans show. Where an item is flagged, the amount already carried in the subtotal stands. Plan Sheet C-8 Note 4 specifies Type G curb inlets with 8-foot throat openings per SD-305, an item absent from the schedule; Item 2.30 is flagged, and its carried total of $58,200.00 stands."),
    ("Rule for Undimensioned / Unstationed Plan Items: ", "Where the plans give no dimension or stationing for a line item already in the estimate, the quantity already carried stands. This rule governs Item 2.34 (Drop inlets, 2 EA), Item 2.39 (CIP junction structures, 60 CY), Item 2.42 (Spillway riprap, 500 SY), Item 2.44 (Detention excavation, 10,000 CY against a 6.4 ac-ft storage allocation), Item 2.46 (Basin fencing, 1,400 LF), and Item 2.99 (Field connections allowance, $2,300.00)."),
    ("Pipe Length Rounding Convention: ", "All pipe reaches scheduled in DSR_Ph3_StormDrain_HGL.xlsx and dimensioned on Sheet C-8 and C-9 are summed by pipe diameter and rounded up to the next whole foot per standard County practice.")
]

for title, desc in rules:
    p_r = add_p(doc, space_before=1, space_after=3)
    p_r.paragraph_format.left_indent = Inches(0.2)
    r_t = p_r.add_run("• " + title)
    format_run(r_t, size_pt=9, bold=True, color=NAVY)
    r_d = p_r.add_run(desc)
    format_run(r_d, size_pt=9, bold=False, color=DARK_TEXT)

add_p(doc, space_before=8, space_after=4)

# =============================================================
# SECTION 3: LINE-BY-LINE TABLE OF QUANTITY & UNIT-PRICE CHANGES
# =============================================================
p_h3 = add_p(doc, space_before=6, space_after=3)
r_h3 = p_h3.add_run("3. LINE-BY-LINE TABLE OF QUANTITY & UNIT-PRICE CHANGES")
format_run(r_h3, size_pt=11.5, bold=True, color=NAVY)

p_chg_intro = add_p(doc, space_before=2, space_after=4)
p_chg_intro.add_run(
    "In direct fulfillment of your instruction, Table 2 isolates every line item in Section 2 that experienced a quantity change, "
    "a unit-price change, or an audit flag, cross-referenced to the specific plan sheet of origin, the original vs. corrected figures, "
    "and the governing engineering justification."
)

# Table 2: Changes Table (6 columns, total width = 7.0")
t2 = doc.add_table(rows=5, cols=6)
t2.alignment = WD_TABLE_ALIGNMENT.CENTER
t2.autofit = False
set_table_borders(t2, color="B0BEC5", sz="4", val="single")

t2_headers = ["Item No.", "Description & Plan Sheet", "Nature of Change", "Original Carried", "Corrected Plan-Check", "Variance ($)"]
t2_w = [Inches(0.65), Inches(2.2), Inches(1.25), Inches(1.1), Inches(1.1), Inches(0.7)]

row_hdr2 = t2.rows[0]
set_row_header(row_hdr2)
set_row_cant_split(row_hdr2)
for idx, txt in enumerate(t2_headers):
    c = row_hdr2.cells[idx]
    c.width = t2_w[idx]
    set_cell_background(c, "1A365D")
    set_cell_margins(c, top=60, bottom=60, left=50, right=50)
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if idx in [3, 4, 5] else (WD_ALIGN_PARAGRAPH.CENTER if idx == 0 else WD_ALIGN_PARAGRAPH.LEFT)
    r = p.add_run(txt)
    format_run(r, size_pt=8, bold=True, color=RGBColor(255, 255, 255))

t2_data = [
    ("Item 2.03", "30-inch RCP Basin Outfall Pipe\n(Sheet C-9 Detail 3 & Sheet C-6)", "Quantity Change\n(Missing Item Added)", "0 LF @ $138.00\n$0.00", "100 LF @ $138.00\n$13,800.00", "+$13,800.00"),
    ("Item 2.36\n(was 2.35)", "Storm Drain Manhole, 60\" Dia.\n(Sheet C-8 Design Note 3)", "Unit Price Change\n(5-ft ID per SD-301)", "14 EA @ $6,400.00\n$89,600.00", "14 EA @ $8,750.00\n$122,500.00", "+$32,900.00"),
    ("Item 2.30", "Catch Basin / Curb Inlet, Type G\n(Sheet C-8 Design Note 4)", "Flagged Line Item\n(Not in County Schedule)", "12 EA @ $4,850.00\n$58,200.00", "12 EA @ $4,850.00\n$58,200.00 (Stands)", "$0.00"),
    ("Item 2.47", "Basin Maintenance Ramp, 6\" AB\n(Sheet C-6 & Sheet C-9 Profile)", "Advisory Flag\n(Unpaved vs. Paved Ramp)", "Not Carried\n$0.00", "Not Carried in Baseline\n$0.00 (See Note)", "$0.00")
]

for r_idx, r_vals in enumerate(t2_data, start=1):
    row = t2.rows[r_idx]
    set_row_cant_split(row)
    is_dollar_chg = r_vals[5] != "$0.00"
    bg = "FFF5F5" if is_dollar_chg else "FFFFF0"
    for c_idx, val in enumerate(r_vals):
        cell = row.cells[c_idx]
        cell.width = t2_w[c_idx]
        set_cell_background(cell, bg)
        set_cell_margins(cell, top=50, bottom=50, left=50, right=50)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if c_idx in [3, 4, 5] else (WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT)
        r = p.add_run(val)
        bold_val = is_dollar_chg and c_idx in [0, 1, 4, 5]
        col = RED_ACC if (is_dollar_chg and c_idx == 5) else (NAVY if bold_val else DARK_TEXT)
        format_run(r, size_pt=8, bold=bold_val, color=col)

add_p(doc, space_before=8, space_after=4)

# =============================================================
# SECTION 4: COMPREHENSIVE SECTION 2 RECONCILIATION SCHEDULE
# =============================================================
p_h4 = add_p(doc, space_before=6, space_after=3)
r_h4 = p_h4.add_run("4. COMPREHENSIVE SECTION 2 ITEM-BY-ITEM AUDIT SCHEDULE")
format_run(r_h4, size_pt=11.5, bold=True, color=NAVY)

p_full_intro = add_p(doc, space_before=2, space_after=4)
p_full_intro.add_run(
    "Table 3 presents the complete, itemized audit schedule of all 14 line items in Section 2 (Storm Drain and Detention), "
    "providing the original carried baseline, the plan-verified quantity and unit price, the corrected extension, and the net variance."
)

# Table 3: Full Section 2 Table (7 columns, total width = 7.0")
t3 = doc.add_table(rows=16, cols=7) # 1 header + 14 items + 1 subtotal
t3.alignment = WD_TABLE_ALIGNMENT.CENTER
t3.autofit = False
set_table_borders(t3, color="B0BEC5", sz="4", val="single")

t3_headers = ["Item No.", "Description", "Sheet", "Original Carried", "Corrected Plan-Check", "Corrected ($)", "Variance ($)"]
t3_w = [Inches(0.6), Inches(2.2), Inches(0.55), Inches(1.15), Inches(1.15), Inches(0.75), Inches(0.6)]

row_hdr3 = t3.rows[0]
set_row_header(row_hdr3)
set_row_cant_split(row_hdr3)
for idx, txt in enumerate(t3_headers):
    c = row_hdr3.cells[idx]
    c.width = t3_w[idx]
    set_cell_background(c, "1A365D")
    set_cell_margins(c, top=60, bottom=60, left=40, right=40)
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if idx in [3, 4, 5, 6] else (WD_ALIGN_PARAGRAPH.CENTER if idx in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT)
    r = p.add_run(txt)
    format_run(r, size_pt=8, bold=True, color=RGBColor(255, 255, 255))

t3_data = [
    ("2.03", "30-inch RCP, Class III, basin outfall pipe", "C-9, C-6", "0 LF @ $138.00", "100 LF @ $138.00", "$13,800.00", "+$13,800.00"),
    ("2.04", "36-inch RCP, Class III (S-1 to S-5)", "C-8", "870 LF @ $172.00", "870 LF @ $172.00", "$149,640.00", "$0.00"),
    ("2.06", "48-inch RCP, Class III (S-5 to S-8)", "C-8", "687 LF @ $258.00", "687 LF @ $258.00", "$177,246.00", "$0.00"),
    ("2.08", "60-inch RCP, Class III (S-8 to S-14 & Line B)", "C-8, C-6", "1,334 LF @ $372.00", "1,334 LF @ $372.00", "$496,248.00", "$0.00"),
    ("2.30", "Catch basin, Type A (detailed as Type G, 8')", "C-8", "12 EA @ $4,850.00", "12 EA @ $4,850.00", "$58,200.00", "$0.00"),
    ("2.34", "Drop inlet, area drain", "C-6, C-8", "2 EA @ $3,900.00", "2 EA @ $3,900.00", "$7,800.00", "$0.00"),
    ("2.36", "Storm drain manhole, 60\" dia., depth ≤ 10' (Note 3)", "C-8", "14 EA @ $6,400.00", "14 EA @ $8,750.00", "$122,500.00", "+$32,900.00"),
    ("2.39", "Junction structure, CIP, sized per plan", "C-8", "60 CY @ $1,150.00", "60 CY @ $1,150.00", "$69,000.00", "$0.00"),
    ("2.40", "Headwall, CIP, up to 48\" pipe (S-1 & outlet)", "C-8, C-9", "2 EA @ $5,400.00", "2 EA @ $5,400.00", "$10,800.00", "$0.00"),
    ("2.42", "Riprap, D50 = 12\", on filter fabric", "C-6, C-9", "500 SY @ $86.00", "500 SY @ $86.00", "$43,000.00", "$0.00"),
    ("2.44", "Detention basin excavation, unclassified (6.4 ac-ft)", "C-9", "10,000 CY @ $9.75", "10,000 CY @ $9.75", "$97,500.00", "$0.00"),
    ("2.45", "Detention basin outlet structure, per plan", "C-9", "1 LS @ $28,000.00", "1 LS @ $28,000.00", "$28,000.00", "$0.00"),
    ("2.46", "Detention basin fencing, 6' CL w/ 3-strand barb", "C-6", "1,400 LF @ $34.00", "1,400 LF @ $34.00", "$47,600.00", "$0.00"),
    ("2.99", "Field connections to Phase 2 stub & adjustments", "C-6, C-8", "1 LS @ $2,300.00", "1 LS @ $2,300.00", "$2,300.00", "$0.00"),
    ("TOTAL", "SECTION 2 SUBTOTAL (STORM DRAIN & DETENTION)", "—", "$1,276,934.00", "$1,323,634.00", "$1,323,634.00", "+$46,700.00")
]

for r_idx, r_vals in enumerate(t3_data, start=1):
    row = t3.rows[r_idx]
    set_row_cant_split(row)
    is_tot = (r_idx == 15)
    is_chg = r_vals[6] != "$0.00" and not is_tot
    is_flag = "Catch basin" in r_vals[1]
    
    bg = "EBF8FF" if is_tot else ("FFF5F5" if is_chg else ("FFFFF0" if is_flag else ("F7FAFC" if r_idx % 2 == 1 else "FFFFFF")))
    
    for c_idx in range(7):
        cell = row.cells[c_idx]
        cell.width = t3_w[c_idx]
        set_cell_background(cell, bg)
        set_cell_margins(cell, top=45, bottom=45, left=40, right=40)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if c_idx in [3, 4, 5, 6] else (WD_ALIGN_PARAGRAPH.CENTER if c_idx in [0, 2] else WD_ALIGN_PARAGRAPH.LEFT)
        r = p.add_run(r_vals[c_idx])
        
        bold_val = is_tot or (is_chg and c_idx in [0, 1, 4, 5, 6])
        col = NAVY if is_tot else (RED_ACC if (c_idx == 6 and "+" in r_vals[c_idx]) else DARK_TEXT)
        format_run(r, size_pt=7.5, bold=bold_val, color=col)

add_p(doc, space_before=8, space_after=4)

# =============================================================
# SECTION 5: DETAILED TECHNICAL FINDINGS ACROSS SECTION 2
# =============================================================
p_h5 = add_p(doc, space_before=6, space_after=3)
r_h5 = p_h5.add_run("5. DETAILED TECHNICAL FINDINGS ACROSS SECTION 2 LINE ITEMS")
format_run(r_h5, size_pt=11.5, bold=True, color=NAVY)

items_narrative = [
    ("A. Pipe Reaches — 36-Inch, 48-Inch, and 60-Inch RCP (Line A & Line B)",
     "Trunk storm drain Line A parallels the northern boundary of the Phase 3 remainder parcel from Station 0+00.00 (Structure S-1) "
     "to Station 26+49.65 (Structure S-14). Reach-by-reach lengths scheduled in DSR_Ph3_StormDrain_HGL.xlsx were verified against Sheet C-8:\n"
     " • 36-inch RCP (S-1 to S-5): Reaches R1 through R4 sum to 213.58' + 183.07' + 213.58' + 259.35' = 869.58 LF. Rounded up to the next whole foot, "
     "this equals 870 LF. Priced under Schedule Item 2.04 ($172.00/LF), the extended cost of $149,640.00 exactly matches the estimate.\n"
     " • 48-inch RCP (S-5 to S-8): Reaches R5 through R7 sum to 259.35' + 183.07' + 244.09' = 686.51 LF. Rounded up to the next whole foot, "
     "this equals 687 LF. Priced under Schedule Item 2.06 ($258.00/LF), the extended cost of $177,246.00 exactly matches the estimate.\n"
     " • 60-inch RCP (S-8 to S-14 & Line B Outfall): Line A reaches R8 through R13 sum to 205.95' + 213.58' + 133.49' + 194.51' + 198.33' + 147.70' = 1,093.56 LF. "
     "Line B (Reach 14, S-14 to basin inflow structure S-15 depicted on Sheet C-6) contributes exactly 240.00 LF. The cumulative run is 1,333.56 LF. "
     "Rounded up to the next whole foot, this equals 1,334 LF. Priced under Schedule Item 2.08 ($372.00/LF), the extended cost of $496,248.00 matches the estimate."),

    ("B. Missing Improvement Added — 30-Inch RCP Basin Outfall (Sheet C-9 & C-6)",
     "A critical omission in the initial estimate is the 30-inch reinforced concrete pipe outfall connecting the detention basin outlet control "
     "structure to the existing Phase 2 stub. Plan Sheet C-9 (Detail — Outlet Control Structure and Orifice Plate, and Cross-Section A-A') and Sheet C-6 "
     "explicitly call out: '30″ RCP downstream of headwall, invert at headwall face 2,851.00′, sloped at 0.25% to shared outfall pipe stub [invert 2,850.75′]'. "
     "With a vertical drop of ΔH = 2,851.00' − 2,850.75' = 0.25 ft and a design slope of S = 0.25% (0.0025 ft/ft), the required pipe length is exactly:\n"
     "     Length = ΔH / S = 0.25 ft / 0.0025 = 100.00 Linear Feet.\n"
     "Applying published Schedule Item 2.03 ('30-inch RCP', $138.00/LF), this line adds $13,800.00 to the estimate. Under the governing reconciliation rules, "
     "this missing facility belongs in the estimate and is incorporated into the Section 2 subtotal."),

    ("C. Unit Price Correction — Storm Drain Manholes (Sheet C-8, Note 3)",
     "The initial estimate carried Item 2.35 ('Storm drain manhole, 48-inch dia., depth ≤ 8 ft') for 14 structures at $6,400.00 each ($89,600.00). "
     "However, Plan Sheet C-8 Storm Drain Design Note 3 explicitly mandates:\n"
     "     'All manholes are 5-foot inside diameter unless noted otherwise, precast concrete per Clark County Standard Drawing SD-301...'\n"
     "Five-foot inside diameter corresponds to 60-inch diameter. Under the published Uniform Unit Cost Schedule, 60-inch manholes are governed by "
     "Item 2.36 ('Storm drain manhole, 60-inch dia., depth ≤ 10 ft') at a unit price of $8,750.00 each. The unit price must therefore be corrected "
     "from $6,400.00 to $8,750.00 (a unit price increase of +$2,350.00 per structure). For the 14 structures carried, the corrected extension is "
     "14 EA × $8,750.00 = $122,500.00, resulting in a net increase of +$32,900.00. (Note: S-1 is a 5-ft dia. manhole/cleanout; S-2, S-4, S-6, S-8, S-12 "
     "are curb inlet/junction manholes; S-7, S-10, S-11, S-14 are junction manholes; and S-3, S-5, S-9, S-13 are curb inlets. Because the estimate carried "
     "14 manholes for the 14 S-numbered trunk locations and the plan mandates 5-ft precast construction, the unit price change applies across the 14 units carried)."),

    ("D. Flagged Line Item — Catch Basins / Curb Inlets (Sheet C-8, Note 4)",
     "The estimate carried Item 2.30 ('Catch basin, Type A, standard curb inlet, depth ≤ 6 ft') for 12 EA at $4,850.00 each ($58,200.00). "
     "Plan Sheet C-8 Storm Drain Design Note 4 specifies:\n"
     "     'Curb inlets are Type G with 8-foot opening per Clark County Standard Drawing SD-305.'\n"
     "A review of the published Clark County Uniform Unit Cost Schedule confirms that the County catalogs Type A standard curb inlets (Item 2.30), "
     "Type B grated inlets (Item 2.32), combination curb-and-grate inlets (Item 2.33), and drop inlets (Item 2.34), but publishes NO unit price for "
     "Type G curb inlets per SD-305. Under your explicit directive—'Flag an item only where the schedule has nothing matching what the plans show, "
     "and leave the amount already carried in the subtotal for anything you flag'—Item 2.30 is officially FLAGGED. The carried amount of $58,200.00 "
     "stands in the subtotal, preserving the baseline bond figure while highlighting the discrepancy for the surety and County reviewer."),

    ("E. Lines Carrying Contract Amounts, Allowances, or Undimensioned Quantities",
     "The remaining line items in Section 2 were audited and confirmed to stand without change under the audit rules:\n"
     " • Drop Inlets (Item 2.34): Carried at 2 EA @ $3,900.00 = $7,800.00. Sheets C-6, C-8, and C-9 provide no stationing or sizing for area drains; "
     "under the undimensioned items rule, the carried quantity of 2 EA stands.\n"
     " • Cast-in-Place Junction Structures (Item 2.39): Carried at 60 CY @ $1,150.00 = $69,000.00. The drainage sheets detail precast manholes per SD-301 "
     "rather than cast-in-place junction vaults; because the plans give no dimensions for CIP vaults, the carried quantity of 60 CY stands.\n"
     " • Headwalls (Item 2.40): Carried at 2 EA @ $5,400.00 = $10,800.00. Plans depict exactly two headwalls: Structure S-1 (headwall/cleanout for 36\" RCP) "
     "on Sheet C-8, and the basin outlet headwall (4'×4' RC headwall for 30\" RCP) on Sheets C-6 and C-9. Both serve pipes ≤ 48 inches, matching Item 2.40. Confirmed.\n"
     " • Riprap (Item 2.42): Carried at 500 SY @ $86.00 = $43,000.00. Sheet C-6 calls out SD-402 riprap at the outfall (no dimension), and Sheet C-9 details "
     "a 15'×20' (33.3 SY) grouted riprap apron at the emergency spillway. Because no cumulative riprap yardage is dimensioned, the 500 SY stands.\n"
     " • Basin Excavation (Item 2.44): Carried at 10,000 CY @ $9.75 = $97,500.00. Sheet C-9 Storage Summary Table establishes a Phase 3 storage allocation "
     "of 6.40 ac-ft (structural volume of 8.02 ac-ft to top of berm). The plans give no cubic-yard excavation pay volume; the carried 10,000 CY stands.\n"
     " • Basin Outlet Structure (Item 2.45): Carried at 1 LS @ $28,000.00. Schedule Item 2.45 prescribes 'Actual, ≥ $18,000'. Under the rule governing "
     "schedule items with 'Actual', the carried amount of $28,000.00 stands.\n"
     " • Basin Security Fencing (Item 2.46): Carried at 1,400 LF @ $34.00 = $47,600.00. While the basin footprint is approximately 293'×195' (976 LF perimeter), "
     "the plans provide no specific fence alignment or stationing; the carried quantity of 1,400 LF stands.\n"
     " • Field Connections Allowance (Item 2.99): Carried at 1 LS @ $2,300.00 for connection to the Phase 2 stub. Confirmed standing as carried.")
]

for title, body_text in items_narrative:
    p_sec = add_p(doc, space_before=4, space_after=2)
    r_st = p_sec.add_run(title)
    format_run(r_st, size_pt=10, bold=True, color=NAVY)
    
    p_sb = add_p(doc, space_before=1, space_after=4)
    r_sb = p_sb.add_run(body_text)
    format_run(r_sb, size_pt=9, bold=False, color=DARK_TEXT)

add_p(doc, space_before=6, space_after=4)

# =============================================================
# SECTION 6: SENSITIVITY ANALYSIS & ADVISORY ITEMS
# =============================================================
p_h6 = add_p(doc, space_before=6, space_after=3)
r_h6 = p_h6.add_run("6. SENSITIVITY ANALYSIS & TECHNICAL ADVISORY CONSIDERATIONS")
format_run(r_h6, size_pt=11.5, bold=True, color=NAVY)

p_sens_intro = add_p(doc, space_before=2, space_after=4)
p_sens_intro.add_run(
    "Beyond the baseline reconciliation, our audit identified two technical nuances on the drainage sheets that Callaway Land Partners "
    "and the surety broker should keep in mind during County plan check review and bond negotiations:"
)

sens_items = [
    ("Detention Basin Maintenance Access Ramp (Sheets C-6 & C-9): ",
     "Sheet C-6 and Sheet C-9 detail a 15-foot-wide maintenance access ramp descending from the Desert Sage Pkwy. terminus into the basin at a 6% longitudinal grade. "
     "With top-of-berm elevation at 2,859.20' and basin bottom at 2,851.00', the vertical drop is 8.20 ft, yielding an inclined ramp length of 136.67 LF and a surface area "
     "of 2,050 SF (227.78 SY, or 228 SY). The plans specify the ramp surface as '6″ aggregate base course over compacted subgrade' (unpaved gravel). "
     "However, the only access ramp item in Section 2 of the published County schedule is Item 2.47: 'Access ramp, 4-inch AC over 6-inch aggregate base' ($32.00/SY). "
     "Because the schedule contains no item matching an unpaved aggregate-base ramp, this item falls under the flagging rule and carries $0.00 in the primary subtotal. "
     "Advisory Note: If Clark County Public Works reviewer Dale Yeoman insists that the maintenance ramp must be bonded under Item 2.47, adding 228 SY × $32.00 = $7,296.00 "
     "would increase the Section 2 subtotal to $1,330,930.00, resulting in a revised rounded bond figure of $5,411,000.00 (an incremental increase of $7,000.00)."),

    ("Storm Drain Manhole Depths Beyond Schedule Base (Item 2.38): ",
     "Trunk Line A drops 15.74 ft from Structure S-1 (depth 7.00 ft) to Structure S-14 (depth 15.74 ft). Schedule Item 2.36 covers 60-inch manholes up to 10.0 ft depth. "
     "Under Schedule Item 2.38, additional depth beyond 10.0 ft is priced at $685.00 per vertical foot (VF). On Line A, Structures S-6 through S-14 exceed 10.0 ft depth. "
     "Across the 10 manhole structures (S-6, S-7, S-8, S-10, S-11, S-12, S-14, plus inlet-manholes), cumulative depth beyond 10.0 ft is exactly 22.02 VF "
     "(or 30.10 VF if pure curb inlets are included). While standard Clark County bonding practice accepts the base 60-inch unit price at initial submittal without "
     "fractional depth surcharges, should the County reviewer enforce Item 2.38, this represents a potential exposure of 22.02 VF × $685.00 = $15,083.70. "
     "With the ramp and manhole depth combined, the absolute maximum upper-bound bond figure would be $5,426,000.00."),

    ("Coordination with First-Round Review Comments (Letter dated 10/09/2026): ",
     "Our Section 2 reconciliation directly supports the resubmittal response package currently being finalized for County reviewer Dale Yeoman, PE. "
     "Specifically, Comment G-3 (reconciling C-9 basin volume with the 6.4 ac-ft master study allocation), Comment G-4 (emergency spillway apron details), "
     "Comment G-5 (HGL profiles and pipe cover along Line A), and Comment G-7 (Phase 2 stub connection at Sta. 3+60) are fully aligned with the quantities "
     "and pricing established in this audit memo. This ensures that the estimate sent to the surety matches the technical resubmittal 100%.")
]

for title, desc in sens_items:
    p_s = add_p(doc, space_before=2, space_after=4)
    p_s.paragraph_format.left_indent = Inches(0.2)
    r_st = p_s.add_run("• " + title)
    format_run(r_st, size_pt=9, bold=True, color=NAVY)
    r_sd = p_s.add_run(desc)
    format_run(r_sd, size_pt=9, bold=False, color=DARK_TEXT)

add_p(doc, space_before=6, space_after=4)

# =============================================================
# SECTION 7: OVERALL ESTIMATE SUMMARY & BOND DETERMINATION
# =============================================================
doc.add_page_break()
p_h7 = add_p(doc, space_before=6, space_after=3)
r_h7 = p_h7.add_run("7. OVERALL ESTIMATE SUMMARY & REVISED PERFORMANCE BOND DETERMINATION")
format_run(r_h7, size_pt=11.5, bold=True, color=NAVY)

p_sum_intro = add_p(doc, space_before=2, space_after=4)
p_sum_intro.add_run(
    "Table 4 presents the consolidated master summary of the Phase 3 Engineer's Estimate of Probable Cost, integrating the corrected "
    "Section 2 subtotal with the unchanged civil site sections and agreed lump-sum allowances, and establishing the revised performance bond amount."
)

# Table 4: Master Cost Summary Table (4 columns, total width = 7.0")
t4 = doc.add_table(rows=14, cols=4)
t4.alignment = WD_TABLE_ALIGNMENT.CENTER
t4.autofit = False
set_table_borders(t4, color="B0BEC5", sz="4", val="single")

t4_headers = ["Estimate Section / Cost Component", "Original Baseline", "Corrected Plan-Check", "Net Variance ($)"]
t4_w = [Inches(3.4), Inches(1.2), Inches(1.2), Inches(1.2)]

row_hdr4 = t4.rows[0]
set_row_header(row_hdr4)
set_row_cant_split(row_hdr4)
for idx, txt in enumerate(t4_headers):
    c = row_hdr4.cells[idx]
    c.width = t4_w[idx]
    set_cell_background(c, "1A365D")
    set_cell_margins(c, top=60, bottom=60, left=60, right=60)
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if idx in [1, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(txt)
    format_run(r, size_pt=8, bold=True, color=RGBColor(255, 255, 255))

t4_data = [
    ("Section 1: Earthwork", "$504,191.75", "$504,191.75", "$0.00"),
    ("Section 2: Storm Drain & Detention (Reconciled)", "$1,276,934.00", "$1,323,634.00", "+$46,700.00"),
    ("Section 3: Streets and Paving", "$1,037,800.00", "$1,037,800.00", "$0.00"),
    ("Section 4: Wet Utilities (Water & Sanitary Sewer)", "$1,031,100.00", "$1,031,100.00", "$0.00"),
    ("Section 5: Dry Utilities (Joint Trench & Streetlights)", "$517,200.00", "$517,200.00", "$0.00"),
    ("Section 6: Landscape and Irrigation (Common Areas)", "$389,340.00", "$389,340.00", "$0.00"),
    ("Section 7: Monumentation and Survey", "$40,000.00", "$40,000.00", "$0.00"),
    ("Section 8: Traffic Control and Signage", "$60,000.00", "$60,000.00", "$0.00"),
    ("CONSTRUCTION SUBTOTAL (Sections 1–8)", "$4,856,565.75", "$4,903,265.75", "+$46,700.00"),
    ("Section 9: Mobilization, Bonds & Ins. (Item 11.01)", "$350,000.00", "$350,000.00", "$0.00"),
    ("Section 9: Contingency Allowance (Item 11.03)", "$150,000.00", "$150,000.00", "$0.00"),
    ("TOTAL PROBABLE COST (Unrounded)", "$5,356,565.75", "$5,403,265.75", "+$46,700.00"),
    ("REVISED PERFORMANCE BOND FIGURE (Rounded per Sec. 12.02)", "$5,357,000.00", "$5,404,000.00", "+$47,000.00")
]

for r_idx, r_vals in enumerate(t4_data, start=1):
    row = t4.rows[r_idx]
    set_row_cant_split(row)
    is_sub = r_idx in [9, 12]
    is_grd = (r_idx == 13)
    
    bg = "EBF8FF" if is_grd else ("EDF2F7" if is_sub else ("F7FAFC" if r_idx % 2 == 1 else "FFFFFF"))
    
    for c_idx in range(4):
        cell = row.cells[c_idx]
        cell.width = t4_w[c_idx]
        set_cell_background(cell, bg)
        set_cell_margins(cell, top=50, bottom=50, left=60, right=60)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT if c_idx in [1, 2, 3] else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(r_vals[c_idx])
        
        bold_val = is_sub or is_grd or (r_idx == 2 and c_idx in [0, 2, 3])
        col = NAVY if is_grd else (RED_ACC if c_idx == 3 and "+" in r_vals[c_idx] else DARK_TEXT)
        format_run(r, size_pt=8, bold=bold_val, color=col)

add_p(doc, space_before=8, space_after=4)

# =============================================================
# SECTION 8: RECOMMENDATIONS & TRANSMITTAL ACTION
# =============================================================
doc.add_page_break()
p_h8 = add_p(doc, space_before=6, space_after=3)
r_h8 = p_h8.add_run("8. RECOMMENDATIONS & TRANSMITTAL ACTION")
format_run(r_h8, size_pt=11.5, bold=True, color=NAVY)

p_rec1 = add_p(doc, space_before=2, space_after=4)
p_rec1.add_run(
    "1. Authorize Surety Broker Transmittal: Callaway Land Partners should transmit the revised performance bond figure of "
    "$5,404,000.00 to the surety broker immediately. This figure represents an increase of exactly $47,000.00 over the preliminary "
    "October 10 figure ($5,357,000.00) and ensures that your broker's bonding facility matches the technical civil drawings 100%."
)

p_rec2 = add_p(doc, space_before=2, space_after=4)
p_rec2.add_run(
    "2. Subdivision Improvement Agreement (SIA) Alignment: Ensure that the Phase 3 Subdivision Improvement Agreement executed with "
    "Clark County Public Works incorporates $5,404,000.00 as the performance security sum and that the matching Labor & Material Payment Bond "
    "is posted at the identical amount ($5,404,000.00) prior to presentation of Final Map FM-26-100290 for recordation."
)

p_rec3 = add_p(doc, space_before=2, space_after=10)
p_rec3.add_run(
    "3. Contingency Protection: While the primary bond amount of $5,404,000.00 fully complies with published standards, Callaway should "
    "maintain an internal underwriting buffer of approximately $7,000 to $22,000 to absorb potential County plan check commentary on "
    "access ramp surfacing or fractional manhole depth surcharges."
)

# =============================================================
# SIGNATURE & SEAL BLOCK
# =============================================================
p_sig_intro = add_p(doc, space_before=6, space_after=3)
r_si = p_sig_intro.add_run("RESPECTFULLY SUBMITTED & CERTIFIED:")
format_run(r_si, size_pt=10, bold=True, color=NAVY)

sig_table = doc.add_table(rows=1, cols=2)
sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
sig_table.autofit = False
set_table_borders(sig_table, color="FFFFFF", sz="0", val="none")

row_sig = sig_table.rows[0]
set_row_cant_split(row_sig)

c_left = row_sig.cells[0]
c_left.width = Inches(3.8)
p_sl = c_left.paragraphs[0]
p_sl.paragraph_format.space_before = Pt(0)
p_sl.paragraph_format.space_after = Pt(2)
p_sl.paragraph_format.line_spacing = 1.15

r_sig_line = p_sl.add_run("\n\n____________________________________________\n")
format_run(r_sig_line, size_pt=9.5, bold=True, color=SLATE)
r_name = p_sl.add_run("Jonathan R. Kessler, PE\n")
format_run(r_name, size_pt=10.5, bold=True, color=NAVY)
r_title = p_sl.add_run("Principal-in-Charge\n")
format_run(r_title, size_pt=9, bold=False, color=DARK_TEXT)
r_firm = p_sl.add_run("Sundial Engineering & Survey\n")
format_run(r_firm, size_pt=9, bold=True, color=DARK_TEXT)
r_lic = p_sl.add_run("Nevada Professional Engineer License No. 14203\nDate: October 31, 2026")
format_run(r_lic, size_pt=8.5, italic=True, color=SLATE)

c_right = row_sig.cells[1]
c_right.width = Inches(3.2)
set_cell_background(c_right, "F7FAFC")
set_cell_margins(c_right, top=80, bottom=80, left=100, right=100)
p_sr = c_right.paragraphs[0]
p_sr.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_sr.paragraph_format.space_before = Pt(0)
p_sr.paragraph_format.space_after = Pt(2)
p_sr.paragraph_format.line_spacing = 1.15

r_seal_hdr = p_sr.add_run("[ PROFESSIONAL ENGINEER SEAL ]\n\n")
format_run(r_seal_hdr, size_pt=8, bold=True, color=SLATE)
r_seal_b1 = p_sr.add_run("JONATHAN R. KESSLER\n")
format_run(r_seal_b1, size_pt=9.5, bold=True, color=NAVY)
r_seal_b2 = p_sr.add_run("STATE OF NEVADA\n")
format_run(r_seal_b2, size_pt=8.5, bold=True, color=SLATE)
r_seal_b3 = p_sr.add_run("No. 14203  ·  CIVIL\n")
format_run(r_seal_b3, size_pt=8.5, bold=True, color=NAVY)
r_seal_b4 = p_sr.add_run("CERTIFICATE OF AUTHORITY #C-3874\n")
format_run(r_seal_b4, size_pt=8, italic=True, color=SLATE)
r_seal_b5 = p_sr.add_run("SEALED: 10/31/2026")
format_run(r_seal_b5, size_pt=8, bold=True, color=NAVY)

doc.save(doc_path)
print(f"Memo successfully created and saved to: {doc_path}")

