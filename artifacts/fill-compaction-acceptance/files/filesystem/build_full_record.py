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

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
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

def add_p_with_runs(target_p, runs_data, space_before=0, space_after=6, line_spacing=1.15):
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

def ensure_tab_stop(p, pos_dxa=1200):
    pPr = p._p.get_or_add_pPr()
    tabs = pPr.find(qn('w:tabs'))
    if tabs is None:
        tabs = parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="left" w:pos="{pos_dxa}"/></w:tabs>')
        pPr.append(tabs)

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

# Find placeholder paragraphs and section headings
# Let's verify indexes
print("Original paragraphs:")
for i, p in enumerate(doc.paragraphs):
    if any(h in p.text for h in ['1.  PURPOSE', '2.  DOCUMENTS REVIEWED', '3.  BASIS OF REVIEW', '4.  FINDINGS', '5.  CONCLUSION AND RECOMMENDATION', 'Name', 'Title']):
        print(f"Index {i}: {p.text}")
