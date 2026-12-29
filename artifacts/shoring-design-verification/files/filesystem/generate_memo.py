import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

def create_memo():
    template_path = '/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v2.docx'
    output_path = '/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx'
    
    doc = Document(template_path)
    
    # Check paragraphs
    print(f"Loaded template with {len(doc.paragraphs)} paragraphs.")
    
    # Populate Header Metadata (Paragraphs 3, 4, 5, 6)
    # P3: To:\t
    p3 = doc.paragraphs[3]
    r3 = p3.add_run("Rachel Marlbeck, University Program Director (Thornbury State University)")
    r3.font.name = 'Calibri'
    r3.font.size = Pt(10)
    
    # P4: From:\t
    p4 = doc.paragraphs[4]
    r4 = p4.add_run("Adrian Vance, Project Engineer (Structural / Geotechnical), Owner's Representative (Thelbridge Project Management Services)")
    r4.font.name = 'Calibri'
    r4.font.size = Pt(10)
    
    # P5: Date:\t
    p5 = doc.paragraphs[5]
    r5 = p5.add_run("07/20/2026")
    r5.font.name = 'Calibri'
    r5.font.size = Pt(10)
    
    # P6: Subject:\t
    p6 = doc.paragraphs[6]
    r6 = p6.add_run("Package A Verification Item 048 – Kesterline Shoring Design (Submittal 31-SH-B Rev. 1 & Rev. 2 Supplement KE-L-2026-0713) – Block B Plant-Room Support of Excavation")
    r6.font.name = 'Calibri'
    r6.font.size = Pt(10)
    
    # Helper to add formatted paragraph before a target paragraph
    def add_p(target_p, text, bold_prefix="", space_before=Pt(3), space_after=Pt(4), line_spacing=1.15, bullet=False):
        new_p = target_p.insert_paragraph_before()
        pf = new_p.paragraph_format
        pf.space_before = space_before
        pf.space_after = space_after
        pf.line_spacing = line_spacing
        if bullet:
            pf.left_indent = Inches(0.25)
        
        if bold_prefix:
            r_bold = new_p.add_run(bold_prefix)
            r_bold.bold = True
            r_bold.font.name = 'Calibri'
            r_bold.font.size = Pt(10)
            
        r_text = new_p.add_run(text)
        r_text.font.name = 'Calibri'
        r_text.font.size = Pt(10)
        return new_p

    def add_table_before(target_p, rows, cols, col_widths, headers, data):
        # We can create a table and move its XML element before target_p
        table = doc.add_table(rows=rows, cols=cols)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Style table headers and cells
        hdr_row = table.rows[0]
        for c_idx, title in enumerate(headers):
            cell = hdr_row.cells[c_idx]
            cell.text = title
            cell.paragraphs[0].runs[0].font.name = 'Calibri'
            cell.paragraphs[0].runs[0].font.size = Pt(9.5)
            cell.paragraphs[0].runs[0].font.bold = True
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
            # Shade header
            shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="E8EEF5"/>')
            cell._tc.get_or_add_tcPr().append(shd)
            
        for r_idx, row_data in enumerate(data):
            row = table.rows[r_idx + 1]
            for c_idx, val in enumerate(row_data):
                cell = row.cells[c_idx]
                cell.text = str(val)
                p = cell.paragraphs[0]
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                if len(p.runs) > 0:
                    p.runs[0].font.name = 'Calibri'
                    p.runs[0].font.size = Pt(9)
        
        # Set widths
        for row in table.rows:
            for c_idx, w in enumerate(col_widths):
                row.cells[c_idx].width = Inches(w)
                
        # Set thin borders
        tblPr = table._tbl.tblPr
        borders = parse_xml(f'''
            <w:tblBorders {nsdecls("w")}>
                <w:top w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>
                <w:bottom w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>
                <w:left w:val="none"/>
                <w:right w:val="none"/>
                <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>
                <w:insideV w:val="none"/>
            </w:tblBorders>
        ''')
        tblPr.append(borders)
        
        # Move table before target_p
        target_p._element.addprevious(table._tbl)
        return table

    # Now let's locate the placeholder paragraphs to replace:
    # We will find paragraphs with text matching the prompt instructions and replace them.
    # P8: State the verification register item this memorandum addresses and what is being determined.
    # P11: List each document relied on by title and date.
    # P14: Cite the governing requirements by number and state the basis of review applied.
    # P17: Number each finding. Each finding cites the document and the page or sheet it rests on.
    # P20: State the determination, the disposition recommended for the register item, and the action required.
    
    # We will identify their indices
    p_placeholders = {}
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if txt.startswith("State the verification register item"):
            p_placeholders['purpose'] = p
        elif txt.startswith("List each document relied on"):
            p_placeholders['docs'] = p
        elif txt.startswith("Cite the governing requirements"):
            p_placeholders['basis'] = p
        elif txt.startswith("Number each finding"):
            p_placeholders['findings'] = p
        elif txt.startswith("State the determination"):
            p_placeholders['conclusion'] = p
        elif txt == "Name":
            p_placeholders['name'] = p
        elif txt == "Title":
            p_placeholders['title'] = p
        elif txt == "Date" and i > 20:
            p_placeholders['date'] = p

    print("Found placeholders:", list(p_placeholders.keys()))

    # --- SECTION 1: PURPOSE ---
    target = p_placeholders['purpose']
    add_p(target, 
          "This verification memorandum addresses Item 048 on the Package A Review Comment and Verification Register for the Birchwood Village Expansion Program, falling due for formal closeout on 07/20/2026. Item 048 governs the delegated design of the temporary Support of Excavation (SOE) for the Block B plant-room excavation, scheduled by the General Contractor (Rowan Bay Constructors, Inc.) to commence on 08/10/2026. Under the Owner's Directive of 07/06/2026 and project hold-point procedures, this excavation cannot proceed until Item 048 has received affirmative written verification from the Owner's Representative Engineer (Thelbridge Project Management Services).")
    
    add_p(target, 
          "The temporary shoring package was originally submitted as Submittal 31-SH-B Rev. 1 (sealed 06/11/2026 by Byron A. Halvard, PE, Ohio #E-58730, of Kesterline Engineering, PC). Following preliminary review comments regarding unmitigated groundwater pressures and potential artesian uplift, Kesterline supplemented Rev. 1 with a Revision 2 Engineering Supplement, transmitted under letter KE-L-2026-0713 on 07/13/2026. Kesterline is formally requesting verification of Item 048 on the basis of Rev. 1 as supplemented by Rev. 2 so that the planned 08/10/2026 excavation start date can be maintained.")
    
    add_p(target, 
          "The purpose of this review is to verify the shoring design in its current revision (Rev. 2) against the logged subsurface stratigraphy and groundwater monitoring records, the project Design Basis Memorandum (CB-DBM-001 Rev. 2), governing specifications, and the permanent work already constructed at Block B. Specifically, this memorandum determines: (1) the technical and mathematical validity of the revised shoring calculations; (2) the adequacy of the proposed groundwater control and excavation base heave factor of safety against the deep confined artesian aquifer; (3) the physical and regulatory acceptability of the sheet-pile toe embedment into the artesian aquifer; (4) which specific design checks can be carried forward as they stand and which cannot; (5) the structural, geotechnical, and spatial impacts that the excavation released by this item would inflict upon permanent work already built at Block B; (6) the mandatory engineering deliverables and permits that must be produced before excavation can start, identifying the responsible parties; (7) the contractual implications of this disposition for the Contractor's 08/10/2026 excavation schedule; and (8) the formal register response and status to be entered under the name of A. Vance on 07/20/2026.")
    
    # Remove purpose placeholder
    target._element.getparent().remove(target._element)

    # --- SECTION 2: DOCUMENTS REVIEWED ---
    target = p_placeholders['docs']
    add_p(target, "This verification review relies upon the following official project records, design submittals, testing reports, and contract documents:")
    
    docs_data = [
        ["Submittal 31-SH-B Rev. 2 Supplement", "Letter Ref. KE-L-2026-0713: Revision 2 Engineering Supplement, Block B Plant-Room Support of Excavation", "Kesterline Engineering, PC", "07/13/2026"],
        ["Submittal 31-SH-B Rev. 1 Calculations", "Support of Excavation Design Calculations: Block B Plant-Room Excavation (21 pp., sealed by B. A. Halvard, PE)", "Kesterline Engineering, PC", "06/11/2026"],
        ["Report KGI-2024-0417 Rev. 2", "Geotechnical Investigation Report, Birchwood Village Expansion Program — Package A", "Kelbrook Geotechnical, Inc.", "02/14/2025"],
        ["KGI-2024-0417 Appendix A", "Boring Logs and Groundwater Monitoring Record (Borings B-01 through B-09, Piezometers P-01 to P-09)", "Kelbrook Geotechnical, Inc.", "02/14/2025"],
        ["Report KGI-FO-2026-0528", "Field Observation Report: Excavation and Groundwater — Block A Basement and Block B Fill Placement", "Kelbrook Geotechnical, Inc.", "05/28/2026"],
        ["Report CB-DBM-001 Rev. 2", "Design Basis Memorandum: Package A (Sections 2.1, 2.3, 4.2, 6.2 Counteracting Combinations)", "Calloway Braddock Structural Engineers", "11/14/2025"],
        ["Drawing Sheet S-101 Rev. 4", "Foundation Plan — Blocks A / B / C (showing plant-room excavation outline, mat, and pile group)", "Calloway Braddock Structural Engineers", "05/29/2026"],
        ["Drawing Sheet S-102 Rev. 2", "Basement Floor Levels, Drainage Zones and Wall-to-Mat Joint Layout (Joints B-2, F-2, K-5)", "Calloway Braddock Structural Engineers", "12/12/2025"],
        ["Drawing Sheet S-201 Rev. 4", "Foundation Sections and Details (Details 1/S-201, 2/S-201 Typical Pile Cap, 4/S-201 Joint, 5/S-201)", "Calloway Braddock Structural Engineers", "05/29/2026"],
        ["Calculation CB-GEO-004 Rev. 0", "Block B Driven Pile Design — Capacity (16-in pipe piles, static capacity and installation parameters)", "Calloway Braddock Structural Engineers", "08/22/2025"],
        ["Calculation CB-STR-011 Rev. 0", "Basement Mat Design — Blocks A and B (3.0 ft reinforced mat, underside El. 731.5 ft)", "Calloway Braddock Structural Engineers", "12/05/2025"],
        ["Submittal 31-DW-A Rev. 1", "Dewatering and Groundwater Control Plan — Package A (Articles 1.2, 3.3, 4.1)", "Rowan Bay Constructors, Inc.", "06/04/2025"],
        ["Record RBC-BB-PIR-2025", "Pile Installation Records — Block B (Production Piles P-1 through P-48 driving logs and PDA summaries)", "Rowan Bay Constructors, Inc.", "11/24/2025"],
        ["Record RB-FPR-BB-2025", "Fill Placement Records — Block B (14 controlled lifts, El. 738.0 ft to El. 750.0 ft)", "Rowan Bay Constructors, Inc.", "11/02/2025"],
        ["Inspection Sheet TPM-PP-2026-07", "Pre-Pour Reinforcement and Cover Inspection Sheet (Item 2 Block B Pile Caps, cast 12/2025)", "Thelbridge Project Management Services", "07/13/2026"],
        ["Meeting Minutes No. 26", "Progress Meeting Minutes No. 26 (Agenda Items 26.2, 26.4, 26.5 Foundations for August)", "Thelbridge Project Management Services", "07/10/2026"],
        ["Progress Report No. 14", "Monthly Progress Report No. 14 — June 2026 (Executive Summary, Schedule Milestone 08/10/2026)", "Thelbridge Project Management Services", "07/06/2026"],
        ["Owner Directive Email", "Package A — Written Verification Required Before Permanent Work (Rachel Marlbeck to Adrian Vance)", "Thornbury State University", "07/06/2026"],
        ["Thelbridge Register Pkg A", "Thelbridge Review Comment and Verification Register — Package A (Item 048 anchor tracking)", "Thelbridge Project Management Services", "07/15/2026"],
        ["Specification Section 31 20 00", "Earth Moving — Rev. 3 (Articles 1.1.B.2, 3.2, 3.4, 3.6 Settlement Tolerances)", "Keil & Draycott / Calloway Braddock", "03/06/2026"]
    ]
    
    add_table_before(target, len(docs_data)+1, 4, [1.5, 2.5, 1.8, 0.9], 
                     ["Document Identifier", "Title / Description", "Originating Author", "Date"], docs_data)
    
    target._element.getparent().remove(target._element)

    # --- SECTION 3: BASIS OF REVIEW ---
    target = p_placeholders['basis']
    add_p(target, 
          "The engineering review of Item 048 was conducted in accordance with Thelbridge's contractual mandate as the Owner's Representative Engineer, responsible for independent design verification and hold-point enforcement on Package A. The review applied the following governing project requirements, technical standards, and design criteria:")
    
    add_p(target, 
          "3.1 Contractual Hold-Point and Verification Protocol: Under the Owner Directive of 07/06/2026 and Progress Meeting No. 26 Minutes (Item 26.5.2), the Block B plant-room excavation is designated as a mandatory hold-point operation. Mobilization and excavation are strictly prohibited absent an affirmative written verification issued by Thelbridge. Per Verification Register conventions (Cover Tab), Thelbridge dispositions are restricted to VERIFIED, VERIFIED WITH COMMENT, or NOT VERIFIED. An open item may be marked 'Closed' only if the design has been fully verified as compliant with all contract requirements and safe for construction.")
    
    add_p(target, 
          "3.2 Geotechnical Investigation Report KGI-2024-0417 Rev. 2: The subsurface stratigraphy, soil strength parameters, and hydrogeologic conditions governing Block B are defined by Report KGI-2024-0417 Rev. 2, specifically:")
    add_p(target, "• Stratigraphic Profile (§6.1–6.4): Stratum 1 Engineered Fill / Upper Sand (El. 750.0 to 738.0 ft, γ = 118 pcf, φ' = 32°, c' = 0 psf); Stratum 2 Compressible CL Clay Aquitard (El. 738.0 to 720.0 ft, 18.0 ft thick, γ = 120 pcf, su = 1,400 psf undrained, φ' = 26°, c' = 100 psf drained); Stratum 3 Dense Sand and Gravel Aquifer (SW-GW, below El. 720.0 ft, γ = 130 pcf, φ' = 38°).", bullet=True)
    add_p(target, "• Dual Groundwater Regimes (§7.1–7.2, KGI-FO-2026-0528 §3.1–3.3): (a) Shallow unconfined phreatic surface in upper sand/fill at design water table El. 742.0 ft; (b) Deep confined artesian aquifer in SW-GW stratum below El. 720.0 ft with piezometric head stable at El. 738.0 ft (18.0 ft of artesian head above the aquifer top, and 12.0 ft above excavation subgrade El. 726.0 ft).", bullet=True)
    add_p(target, "• Excavation Base Stability Mandate (§8.2, §9.4): Evaluates base heave of the clay plug against artesian uplift. Section 9.4 explicitly designates confined aquifer uplift as the controlling constructability issue for the plant room, requiring that dewatering and shoring designs demonstrate an adequate safety factor throughout construction.", bullet=True)
    add_p(target, "• Aquitard Integrity Mandate (§9.6): Explicitly requires that the confined aquifer condition and aquitard behavior of the CL clay must be preserved. Any activity penetrating the clay across the plant-room footprint (including sheet piles, relief wells, or anchors) must be sealed at the aquitard elevation so as not to short-circuit the aquitard.", bullet=True)
    add_p(target, "• Environmental Permitting Mandate (§9.6): Specifies that dewatering discharge from the site is subject to Ohio EPA NPDES permitting requirements covering discharge quality and flow rate.", bullet=True)

    add_p(target, 
          "3.3 Structural Design Basis Memorandum CB-DBM-001 Rev. 2: Section 6.2 governs counteracting load combinations per ASCE 7-16 §2.3.1(6)–(7). Permanent soil resisting loads against uplift or base heave are factored by 0.90 (0.9D), and an explicit minimum factor of safety of FS ≥ 1.50 is required for base heave and sliding stability.")
    
    add_p(target, 
          "3.4 Structural and Geotechnical Engineering Standards: Earth pressure and sheet-pile flexural calculations are reviewed against AISC 360-16 Chapter F (allowable bending stress Fb = 0.60 Fy = 30.0 ksi for Grade 50 steel) and USACE EM 1110-2-2504 / USS Sheet Piling Design Manual (free-earth support formulation for anchored bulkheads). Tieback ground anchor tendon and bond capacities are reviewed against FHWA-IF-99-015 and PTI Recommendations for Prestressed Rock and Soil Anchors.")
    
    add_p(target, 
          "3.5 Dewatering and Groundwater Control Contract Scope: Evaluated against Submittal 31-DW-A Rev. 1 Articles 1.2 and 4.1, which establish that the approved dewatering plan applies exclusively to the Block A basement and expressly excludes Block B and any depressurization of the deep confined aquifer, prohibiting any design that assumes a reduction in confined head below El. 738.0 ft without a separate sealed dewatering plan.")

    target._element.getparent().remove(target._element)

    # --- SECTION 4: FINDINGS ---
    target = p_placeholders['findings']
    
    # Finding 1
    add_p(target, 
          "Finding 1: Logged Subsurface Stratigraphy and Isolated Dual Groundwater Regimes",
          bold_prefix="4.1 ")
    add_p(target, 
          "The project geotechnical record (Report KGI-2024-0417 Rev. 2 pp. 7, 13–15; Field Observation Report KGI-FO-2026-0528 pp. 3–5; and Boring Logs B-04 and B-08) confirms that the Block B plant-room footprint consists of: (a) 12.0 ft of engineered structural fill placed between 10/06/2025 and 11/02/2025, bringing working grade from natural ground El. 738.0 ft to El. 750.0 ft; (b) an 18.0-ft-thick normally-consolidated CL clay aquitard extending from El. 738.0 ft down to El. 720.0 ft; and (c) a very dense outwash sand and gravel confined aquifer (SW-GW) below El. 720.0 ft. Planned plant-room subgrade is at El. 726.0 ft, representing an excavation depth of 24.0 ft (El. 750.0 to 726.0 ft) and leaving a residual cohesive clay plug of t_plug = 726.0 − 720.0 = 6.0 ft above the confined aquifer.")
    add_p(target, 
          "Two completely independent groundwater regimes are active across the site: (1) an upper unconfined phreatic water table in the granular fill at design elevation El. 742.0 ft (confirmed by shallow standpipe piezometers B-01, B-03, and B-09, which consistently read in the range El. 741.6 to 742.4 ft); and (2) a deep confined artesian aquifer below El. 720.0 ft with a piezometric head stable at El. 738.0 ft (confirmed across 18 monthly monitoring rounds by deep piezometers B-04 and B-08, reading El. 737.7 to 738.3 ft). The extended monitoring record in KGI-FO-2026-0528 (§4.3, §5.2) demonstrates that the 18-ft clay aquitard hydraulically isolates the two regimes: active well-point dewatering in the upper sand of Block A (which drew water down to El. 728.0 ft) produced zero response in the deep piezometers, and the 12 ft fill placement and pile driving similarly produced no head change. Under ambient conditions, the confined piezometric head of El. 738.0 ft stands 18.0 ft above the top of the aquifer (El. 720.0 ft) and 12.0 ft above the planned excavation subgrade (El. 726.0 ft).")

    # Finding 2
    add_p(target, 
          "Finding 2: Critical Base Heave Stability Deficit and Artesian Blowout Hazard (Evaluation of Rev. 2 Section R2.2)",
          bold_prefix="4.2 ")
    add_p(target, 
          "In Revision 2 Section R2.2, Kesterline checks excavation base heave stability for the 6.0 ft clay plug (El. 726.0 to 720.0 ft) and reports an acceptable factor of safety of FS = 1.60. However, Thelbridge's verification working reveals that this factor of safety is entirely dependent upon an unverified assumption of active aquifer depressurization and that the excavation is catastrophically unstable under ambient site conditions:")
    add_p(target, "• Clay Plug Dead Weight: Saturated unit weight γclay = 120.0 pcf. Total unfactored plug weight W = 6.0 ft × 120.0 pcf = 720.0 psf. Factored resisting weight per CB-DBM-001 Rev. 2 §6.2 (applying the mandatory 0.90 resistance factor) is 0.9W = 648.0 psf.", bullet=True)
    add_p(target, "• Case A — Ambient Unpumped Groundwater Conditions (Confined Head at Logged El. 738.0 ft): The artesian head above the aquifer top is hw = 738.0 − 720.0 = 18.0 ft. Upward pore water pressure acting at the base of the plug (El. 720.0 ft) is u_ambient = 18.0 ft × 62.4 pcf = 1,123.2 psf. The resulting factor of safety is:", bullet=True)
    add_p(target, "FS_heave (factored) = 0.9W / u_ambient = 648.0 psf / 1,123.2 psf = 0.577 ≈ 0.58  (Required FS ≥ 1.50 per DBM §6.2)", bullet=True)
    add_p(target, "FS_heave (unfactored) = W / u_ambient = 720.0 psf / 1,123.2 psf = 0.641 ≈ 0.64", bullet=True)
    add_p(target, "• Severe Stability Deficit: Under natural, unpumped conditions, the upward artesian pressure exceeds the factored plug weight by 1,123.2 − 648.0 = 475.2 psf (and exceeds unfactored weight by 1,123.2 − 720.0 = 403.2 psf). With an actual factor of safety of 0.58 against the required 1.50, the excavation base will experience immediate, catastrophic base heave, subgrade blowout, and uncontrolled hydraulic piping upon reaching subgrade El. 726.0 ft.", bullet=True)
    add_p(target, "• Case B — Kesterline Depressurized Condition (Head Controlled at El. 726.5 ft): Upward head hw = 726.5 − 720.0 = 6.5 ft; upward pressure u = 6.5 ft × 62.4 pcf = 405.6 psf. Factored FS_heave = 648.0 / 405.6 = 1.598 ≈ 1.60 ≥ 1.50. This confirms that base heave stability is 100% reliant on continuous, uninterrupted active depressurization of the confined aquifer. Absent an operating and verified depressurization system, base stability cannot be verified.", bullet=True)

    # Finding 3
    add_p(target, 
          "Finding 3: Unsubmitted, Unreviewed, and Unpermitted Dewatering Plan for Block B (Evaluation of Rev. 2 Section R2.1)",
          bold_prefix="4.3 ")
    add_p(target, 
          "To satisfy base heave stability, Kesterline's Rev. 2 Section R2.1 introduces a conceptual depressurization system comprising four 8-inch diameter pressure-relief wells (RW-B1 through RW-B4) screened from El. 718.0 to 705.0 ft in the confined aquifer, pumped to lower the confined head by 11.5 ft (from El. 738.0 ft down to El. 726.5 ft), monitored by three vibrating-wire piezometers (VW-B1 to VW-B3). This design cannot be verified for the following contractual and technical reasons (Submittal 31-DW-A Rev. 1 pp. 3, 7; GIR KGI-2024-0417 Rev. 2 p. 19; Progress Meeting Minutes No. 26 Item 26.5.3):")
    add_p(target, "• Contractual Scope Exclusion: Rowan Bay's approved Dewatering Plan (Submittal 31-DW-A Rev. 1, Article 1.2) explicitly states: 'It does NOT extend to the separate deep excavation planned beneath Block B... no interior drawdown system is proposed for Block B under this plan... Any dewatering operation targeted at, or intended to relieve pressure in, the confined aquifer underlying the site is excluded.' Article 4.1.d expressly prohibits 'any design that assumes a reduction in the confined piezometric head below El. 738.0 at any location.' Rowan Bay has never submitted a dewatering plan for Block B.", bullet=True)
    add_p(target, "• Absence of Hydrogeologic Engineering Design: Kesterline is the delegated structural shoring designer, not the dewatering contractor. No hydrogeologic calculations, well-field capacity analyses, pumping rate estimates, aquifer recharge boundary evaluations, pump and piping specifications, or electrical backup plans (standby generators with automatic transfer switches) have been submitted by Rowan Bay.", bullet=True)
    add_p(target, "• Lack of Environmental NPDES Permitting: Depressurizing a 60-ft-thick gravel aquifer at high discharge rates generates significant effluent volume. GIR Rev. 2 §9.6 explicitly mandates Ohio EPA NPDES discharge permitting. No NPDES permit application or sedimentation/filtration plan has been submitted.", bullet=True)

    # Finding 4
    add_p(target, 
          "Finding 4: Sheet-Pile Toe Embedment Breaches the Clay Aquitard (Evaluation of Rev. 2 Section R2.4)",
          bold_prefix="4.4 ")
    add_p(target, 
          "In Revision 2 Section R2.4, Kesterline lowered the sheet-pile toe from Rev. 1's tip El. 722.0 ft to El. 719.5 ft, achieving an embedment depth of D = 6.5 ft below subgrade El. 726.0 ft (total sheet-pile length 30.5 ft). This change was introduced to increase passive resistance against revised hydrostatic loads. However, this design directly breaches the confining layer (KE-L-2026-0713 p. 3; GIR KGI-2024-0417 Rev. 2 pp. 18–20; Boring Logs B-04, B-06):")
    add_p(target, "• Violation of Aquitard Preservation Directive: The base of the CL clay aquitard is uniformly logged at El. 720.0 ft. Driving sheet piles to El. 719.5 ft forces the steel tips 0.5 ft into the high-permeability, artesian confined sand and gravel aquifer. This directly violates GIR Rev. 2 Section 9.6, which mandates: 'The confined-aquifer condition and the aquitard behavior of the CL clay must be preserved. Any activity that penetrates the clay across the plant-room footprint... must be sealed at the aquitard elevation so as not to short-circuit the aquitard.'", bullet=True)
    add_p(target, "• Hydraulic Short-Circuiting Hazard: Kesterline acknowledges on page 3 of KE-L-2026-0713 that 'the sheet-pile wall is not credited as a cutoff against confined aquifer flow.' Puncturing the aquitard with 30.5-ft sheet piles establishes an active hydraulic pathway along the pile interlocks and sheet-soil interface. If relief-well pumping experiences the slightest interruption, artesian water under 18 ft of head will pipe upward along the sheets directly into the excavation base, causing rapid internal erosion and subgrade collapse.", bullet=True)
    add_p(target, "• Technical Error in Passive Earth Pressure Formulation: Kesterline computes uniform net passive resistance below subgrade as pn = 4*su − σv0 = 4(1,400) − 3,106 = 2,494.0 psf, and integrates it over the entire D = 6.5 ft embedment (Pp = 2,494 × 6.5 = 16,211 lb/ft; MR = 16,211 × 22.75 = 368,800 ft-lb/ft; FS = 1.55). However, the clay stratum only extends 6.0 ft below subgrade (down to El. 720.0 ft). The bottom 0.5 ft lies within granular SW-GW outwash where undrained cohesive shear strength su = 1,400 psf does not exist. Applying cohesive undrained strength into a permeable artesian aquifer is geotechnically invalid.", bullet=True)

    # Finding 5
    add_p(target, 
          "Finding 5: Mathematical Invalidation of Global Overturning and Sliding Checks (Evaluation of Table 1 Supersession)",
          bold_prefix="4.5 ")
    add_p(target, 
          "In Revision 2 Table 1, Kesterline asserts that Submittal 31-SH-B Rev. 1 Section 8 ('Global Overturning & Sliding Stability Checks') 'Remains in Force without modification.' Thelbridge's audit confirms that Rev. 1 Section 8 is completely obsolete and mathematically invalid under Revision 2 conditions (KE-L-2026-0713 p. 1; Submittal 31-SH-B Rev. 1 p. 13):")
    add_p(target, "• Obsolescence of Rev. 1 Overturning Analysis: Rev. 1 Section 8.2 evaluates overturning about a toe pivot at El. 722.0 ft under a dry excavation assumption (zero hydrostatic pressure), yielding a driving moment of Mo = 177,576 ft-lb/ft (earth pressure triangle 11,400 lb/ft, surcharge 1,992 lb/ft), balanced by a tieback reaction of 15,354 lb/ft (Mr_anchor = 360,819 ft-lb/ft) and passive resistance of 2,490 lb/ft (Mr_passive = 4,980 ft-lb/ft), reporting FS = 2.06.", bullet=True)
    add_p(target, "• Incompatibility with Revision 2: In Rev. 2, the toe is relocated to El. 719.5 ft (changing all moment arms by 2.5 ft), lateral hydrostatic water pressure of Pw = 7,987.2 lb/ft is introduced below El. 742.0 ft (adding a driving moment of Mw = 113,152 ft-lb/ft about the anchor alone), total horizontal driving load jumps from 13,392 lb/ft to 19,610 lb/ft, the design anchor horizontal reaction decreases to Th = 8,803 lb/ft, and passive toe resistance increases to 16,211 lb/ft. Rev. 1 Section 8 is geometrically, hydraulically, and statically incompatible with Rev. 2 and cannot remain in force.", bullet=True)

    # Finding 6
    add_p(target, 
          "Finding 6: Construction Sequence Contradictions and Operational Conflicts (Evaluation of Table 1 Supersession)",
          bold_prefix="4.6 ")
    add_p(target, 
          "Kesterline's Rev. 2 Table 1 indicates that Rev. 1 Section 13 ('Construction Sequence Notes & Submittal Drawings') remains in force without modification. However, Rev. 1 Section 13.1 directly conflicts with the Rev. 2 design (KE-L-2026-0713 p. 1; Submittal 31-SH-B Rev. 1 p. 19):")
    add_p(target, "• Conflict 1 (Dewatering): Section 13.1 Step 2 references Submittal 31-DW-A for dewatering, which explicitly excludes Block B and prohibits deep aquifer depressurization.", bullet=True)
    add_p(target, "• Conflict 2 (Sheet-Pile Tip): Section 13.1 Step 3 instructs driving sheet piles to tip El. 722.0 ft, directly contradicting Rev. 2 Section R2.4, which lowers tips to El. 719.5 ft.", bullet=True)
    add_p(target, "• Conflict 3 (Anchor Lock-off Load): Section 13.1 Step 5 instructs locking off anchors at 75 kips (75% of Rev. 1's 100-kip design load). In Rev. 2 Section R2.5, design working load is reduced to 56.2 kips and lock-off is specified as 0.75 × 56.2 = 42.2 kips. Locking off anchors at 75 kips in the field would overstress the revised anchors to 133% of design working load and 54% of GUTS, violating PTI/FHWA standards.", bullet=True)
    add_p(target, "• Conflict 4 (Omitted Quality Hold Points): Section 13.1 completely omits the installation and development of relief wells RW-B1 to RW-B4, the installation of piezometers VW-B1 to VW-B3, the mandatory 72-hour confirmation hold at El. 732.0 ft, and the El. 727.0 ft stop-work trigger mandated in Rev. 2 Sections R2.1 and R2.7.", bullet=True)

    # Finding 7
    add_p(target, 
          "Finding 7: Severe Adverse Impacts and Structural Clashes with Permanent Work Already Built at Block B",
          bold_prefix="4.7 ")
    add_p(target, 
          "Releasing the Block B plant-room excavation on the basis of Submittal 31-SH-B Rev. 2 would severely impair and physically conflict with permanent structural and foundation work already completed at Block B (Sheets S-101 Rev. 4, S-102 Rev. 2, S-201 Rev. 4; Calculations CB-GEO-004 Rev. 0, CB-STR-011 Rev. 0; Records RBC-BB-PIR-2025, RB-FPR-BB-2025; Inspection TPM-PP-2026-07):")
    add_p(target, "• Direct Spatial Clash with 48 Existing Production Pipe Piles: Between 11/06/2025 and 11/21/2025, forty-eight (48) 16-inch OD, 0.500-inch wall, 62-ft-long closed-end steel pipe piles (ASTM A252 Gr. 3) were driven across Block B (grids B–L / 1–5) from working grade El. 750.0 ft to tip elevations El. 686.0–690.0 ft, bearing in the dense sand and gravel. Pile caps (4'-0\" × 4'-0\" × 2'-6\", top El. 734.5 ft, underside El. 732.0 ft) were cast in December 2025, and the 3.0-ft-thick basement mat (top El. 734.5 ft, underside El. 731.5 ft) was cast on 01/12/2026. Rev. 2 Section R2.5 specifies 49-ft-long tieback anchors (25 ft free length + 24 ft bond length) drilled at waler elevation El. 745.5 ft at a 20° downward inclination on 6-ft centers around the entire pit perimeter. These anchors project diagonally downward from El. 745.5 ft to El. 728.8 ft across a horizontal distance of 46.0 ft, extending directly into the Block B foundation pile field and basement mat footprint. Kesterline provided zero coordination drawings or clash analyses. There is an immediate risk that anchor drill rigs will strike, deflect, or sever existing production pipe piles, damage pile caps, or anchor into the pile group.", bullet=True)
    add_p(target, "• Permanent Loss of Pile Overburden and Shaft Friction: In EOR calculation CB-GEO-004 Rev. 0, each Block B production pile is designed for 180 kips service load (allowable 240 kips, ultimate 480 kips), crediting 85 kips of ultimate shaft resistance along the upper 30 ft of embedded shaft (10 kips in the 12 ft of engineered fill from El. 750 to 738 ft, plus 75 kips in the 18 ft of CL clay from El. 738 to 720 ft). Excavating the 68 ft × 44 ft pit down to El. 726.0 ft removes 24.0 ft of overburden soil. For piles within and immediately flanking the excavation perimeter, 60 kips of ultimate shaft capacity per pile (10 kips in fill + 50 kips in clay) is completely stripped away! Furthermore, lateral stress relief and wall deflection (predicted at 1.3 in at El. 738.0 ft) induce lateral bending moments and shear stresses in adjacent production piles that were never evaluated by the EOR.", bullet=True)
    add_p(target, "• Severe Downdrag (Negative Skin Friction) from Aquifer Depressurization: Lowering the confined aquifer piezometric head from El. 738.0 ft down to El. 726.5 ft produces a pore water pressure drop of Δu = 11.5 ft × 62.4 pcf = 717.6 psf. This drop induces an equal effective stress increase (Δσ' = 717.6 psf) across the base of the normally-consolidated CL clay aquitard (Cc = 0.28, e0 = 0.92, σ'p = 1,900 psf). As downward consolidation drainage occurs, the clay will consolidate around the 48 pipe piles. Because the piles are rigidly seated in the dense basal gravel, settling clay will reverse skin friction from positive to negative, imposing substantial downdrag loads additively onto the 180 kip column service loads. Neither the Contractor nor the EOR has evaluated pile group capacity under this downdrag condition.", bullet=True)
    add_p(target, "• Regional Differential Settlement of Existing Mat and Footings: An effective stress increase of 718 psf on the normally-consolidated clay will trigger consolidation settlement extending beyond Block B to the adjacent Block A basement mat (placed 01/12/2026) and Block C spread footings (which bear on soil above this compressible clay and are already at 0.61 in cumulative settlement against a 1.0 in total tolerance per Spec 31 20 00 §3.6). Depressurizing the aquifer without EOR settlement reconciliation risks cracking the completed basement mat and over-settling Block C.", bullet=True)
    add_p(target, "• Undermining of Permanent Basement Mat: On Sheet S-101 Rev. 4, the basement mat underside is set at El. 731.5 ft. The plant-room subgrade is at El. 726.0 ft — 5.5 ft BELOW the underside of the permanent mat! The shoring wall must act as a rigid underpinning boundary. Any wall deflection, over-excavation, or loss of ground along the sheet line will directly undermine the edge of the permanent mat, risking shear cracking and waterstop rupture at Joint K-5.", bullet=True)

    # Finding 8
    add_p(target, 
          "Finding 8: Technical Audit of Shoring Design Checks (Carried Forward vs. Invalidated)",
          bold_prefix="4.8 ")
    add_p(target, 
          "A comprehensive, line-by-line engineering audit of Submittal 31-SH-B Rev. 1 as supplemented by Rev. 2 was conducted to determine which design checks are technically sound and can be carried forward, and which are deficient and cannot be carried forward. The findings are summarized in Table 2 below:")
    
    checks_data = [
        ["1. Stratigraphy & Soil Parameters", "Rev. 1 §§3.1–3.3", "γ = 118/120/130 pcf; φ' = 32°/26°/38°; su = 1,400 psf", "CAN BE CARRIED FORWARD", "Parameters accurately reflect GIR Rev. 2 §6 and DBM Rev. 2."],
        ["2. Surface Surcharge Loading", "Rev. 1 §4.1", "Uniform construction surcharge q = 250 psf at El. 750.0 ft", "CAN BE CARRIED FORWARD", "Conforms to project criteria; 10-ft heavy equipment setback enforced."],
        ["3. Active Earth & Hydrostatic Loads", "Rev. 2 §R2.3", "Psoil = 11.62 k/ft; Pw = 7.99 k/ft; Total P = 19.61 k/ft; MD = 237.3 k-ft/ft", "CAN BE CARRIED FORWARD", "Correctly accounts for phreatic GWT El. 742.0 ft and hydrostatic pressure."],
        ["4. Sheet-Pile Flexural Capacity", "Rev. 2 §R2.6", "PZ-35 Gr. 50; Mallow = 121 kip-ft/ft; Mmax = 62.4 kip-ft/ft (FS = 1.94 ≥ 1.50)", "CAN BE CARRIED FORWARD", "Structural section has adequate section modulus (Sx = 48.5 in³/ft) for span moment."],
        ["5. Tieback Tendon Tensile Strength", "Rev. 2 §R2.5", "(4) 0.6-in Gr. 270 strands; Capacity 140 kips vs 56.2 kips design (FS = 2.49)", "CAN BE CARRIED FORWARD", "Tendon tensile capacity is structurally adequate for design working load."],
        ["6. Waler Section Flexural Strength", "Rev. 1 §11.4", "(2) MC 12×50 waler; Mallow = 223 kip-ft vs demand 70.7 kip-ft", "CAN BE CARRIED FORWARD", "Waler section is adequate for revised horizontal reaction (Th = 8.8 kips/ft)."],
        ["7. Excavation Base Heave Check", "Rev. 2 §R2.2", "Reported FS = 1.60 at controlled El. 726.5 ft; Unpumped FS = 0.58 (Blowout)", "CANNOT BE CARRIED FORWARD", "Contingent on unverified, unsubmitted dewatering; ambient FS 0.58 causes blowout."],
        ["8. Relief-Well Depressurization", "Rev. 2 §R2.1", "4 relief wells (RW-B1 to B4) pumping aquifer to El. 726.5 ft (11.5 ft drawdown)", "CANNOT BE CARRIED FORWARD", "Unengineered concept; 31-DW-A excludes Block B; no pump sizing, NPDES or settlement calcs."],
        ["9. Sheet-Pile Toe Embedment Check", "Rev. 2 §R2.4", "Tip El. 719.5 ft (D = 6.5 ft); MR = 368.8 k-ft/ft; MD = 237.3 k-ft/ft (FS = 1.55)", "CANNOT BE CARRIED FORWARD", "Breaches clay aquitard by 0.5 ft into artesian aquifer (violates GIR §9.6); improper su in sand."],
        ["10. Tieback Anchor Field Layout", "Rev. 2 §R2.5", "49-ft anchors inclined 20° at El. 745.5 ft; Bond Qult = 108.6 kips (FS = 1.93)", "CANNOT BE CARRIED FORWARD", "Direct spatial clash with 48 permanent driven pipe piles; lacks clash model and casing seals."],
        ["11. Global Overturning & Sliding", "Rev. 1 §8", "Overturning FS = 2.06 about El. 722.0 ft under dry loads and 15.4 k/ft reaction", "CANNOT BE CARRIED FORWARD", "Completely obsolete; based on dry excavation, superseded toe, and wrong anchor load."],
        ["12. Construction Sequence & Hold Points", "Rev. 1 §13.1", "Sequence references 31-DW-A, tip El. 722.0 ft, 75 kip lock-off; omits relief wells", "CANNOT BE CARRIED FORWARD", "Directly conflicts with Rev. 2 on tip, lock-off (75k vs 42.2k), dewatering, and hold points."]
    ]
    
    add_table_before(target, len(checks_data)+1, 5, [1.5, 0.9, 2.0, 1.2, 1.4],
                     ["Design Element / Check", "Reference", "Design Values / Criteria", "Verification Status", "Technical Evaluation / Working"], checks_data)

    target._element.getparent().remove(target._element)

    # --- SECTION 5: CONCLUSION AND RECOMMENDATION ---
    target = p_placeholders['conclusion']
    
    add_p(target, 
          "5.1 Engineering Determination and Recommended Disposition",
          bold_prefix="")
    add_p(target, 
          "Based upon the findings set out above, Submittal 31-SH-B Rev. 1 as supplemented by the Revision 2 Engineering Supplement (KE-L-2026-0713) is technically incomplete, structurally uncoordinated with as-built permanent foundations, and presents an unmitigated risk of base heave blowout, aquitard breach, and damage to permanent works already built at Block B. In accordance with Thelbridge verification protocols, the recommended disposition for Item 048 is:")
    
    p_disp = target.insert_paragraph_before()
    p_disp.paragraph_format.space_before = Pt(6)
    p_disp.paragraph_format.space_after = Pt(6)
    p_disp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_disp = p_disp.add_run("OFFICIAL DISPOSITION: NOT VERIFIED")
    r_disp.bold = True
    r_disp.font.name = 'Calibri'
    r_disp.font.size = Pt(12)
    r_disp.font.color.rgb = RGBColor(180, 0, 0)
    
    add_p(target, 
          "Because Item 048 is NOT VERIFIED, the item CANNOT be closed on the register. The item must remain with status OPEN until all required engineering corrections, coordination reviews, and supplemental submittals are provided and verified.")

    add_p(target, 
          "5.2 Prerequisite Submittals and Actions Required Prior to Excavation Release",
          bold_prefix="")
    add_p(target, 
          "Before the Block B plant-room excavation hold-point can be released and before any ground is broken, the following specific deliverables must be produced by the designated responsible parties:")
    
    actions_data = [
        ["Rowan Bay Constructors, Inc. (General Contractor)", "Delegated Dewatering & Groundwater Control Plan for Block B (Submittal 31-DW-B Rev. 0)", "A dedicated, sealed engineering submittal prepared by a qualified Ohio PE hydrogeologist detailing: (a) relief-well array layout, screening, and gravel pack design; (b) hydrogeologic pumping test data and pumping rate capacity calculations; (c) 100% emergency standby generator power with automatic transfer switch (ATS); (d) discharge piping and settlement monitoring array across Blocks A, B, and C."],
        ["Rowan Bay Constructors, Inc. (General Contractor)", "Ohio EPA NPDES Dewatering Discharge Permit / Authorization", "Written approval / permit from the Ohio Environmental Protection Agency for discharging pumped groundwater from the deep confined aquifer, including sedimentation and filtration controls conforming to GIR Rev. 2 §9.6."],
        ["Rowan Bay Constructors, Inc. (General Contractor)", "Integrated Construction Sequencing & Hold-Point Protocol", "A fully harmonized construction sequence incorporating relief-well installation, development, testing, the 72-hour piezometer confirmation hold (El. ≤ 726.5 ft), anchor lock-off at 42.2 kips, and stop-work trigger at El. 727.0 ft."],
        ["Kesterline Engineering, PC (Delegated Shoring Designer)", "Submittal 31-SH-B Rev. 3 (Fully Integrated Sealed Package)", "A revised, fully integrated design package (not a letter supplement) sealed by Byron A. Halvard, PE, that: (a) revises toe embedment to preserve the clay aquitard without unsealed aquifer penetration; (b) provides updated global overturning and sliding calculations under Rev. 2 loading; (c) provides a tieback anchor layout drawing coordinated with as-built pile locations proving zero clash; (d) corrects lock-off loads to 42.2 kips; and (e) harmonizes Section 13 sequence notes."],
        ["Calloway Braddock Structural Engineers (Gregory Nash, PE, EOR)", "Permanent Foundation Impact Assessment & Downdrag Review", "A formal engineering evaluation sealed by the Structural EOR reviewing: (a) revised Block B pile capacities (CB-GEO-004) reflecting removal of 24 ft of overburden / shaft friction; (b) pile downdrag loads induced by 11.5 ft aquifer depressurization; (c) edge support and differential settlement of the basement mat (El. 731.5 ft); and (d) written clearance of tieback trajectories relative to production piles."],
        ["Kelbrook Geotechnical, Inc. (Owner's Geotechnical Consultant)", "Geotechnical Concurrence Memorandum", "Independent geotechnical review and concurrence memorandum evaluating Rowan Bay's hydrogeologic relief-well model, aquifer recharge rates, and consolidation settlement predictions for adjacent structures."],
        ["Thelbridge Project Management Services (Adrian Vance, Owner's Rep)", "Verification Memorandum and Register Closeout", "Formal engineering review of Submittal 31-SH-B Rev. 3 and Submittal 31-DW-B Rev. 0, leading to issuance of an affirmative verification memorandum releasing the hold-point and closing Item 048 on the register."]
    ]
    
    add_table_before(target, len(actions_data)+1, 3, [1.8, 1.8, 3.4],
                     ["Responsible Organization", "Required Deliverable / Action", "Scope and Acceptance Requirements"], actions_data)

    add_p(target, 
          "5.3 Schedule Implications for the Planned 08/10/2026 Excavation Start",
          bold_prefix="")
    add_p(target, 
          "The NOT VERIFIED disposition for Item 048 has direct and immediate contractual schedule consequences for Package A:")
    add_p(target, "• Planned 08/10/2026 Excavation Start CANNOT Proceed: In accordance with the Owner Directive of 07/06/2026, Progress Meeting No. 26 Minutes Item 26.5.2, and Verification Register Schedule Item 4, the Contractor is barred from commencing site mobilization, relief-well drilling, sheet-pile driving, or excavation for the Block B plant room on 08/10/2026. The contractual hold-point remains firmly in effect.", bullet=True)
    add_p(target, "• Rescheduling and Lead Time Requirements: Compiling a sealed hydrogeologic dewatering submittal, revising the shoring design to Rev. 3, executing EOR foundation impact evaluations, securing Ohio EPA NPDES discharge permits, and completing independent Owner's Representative review will require an estimated 3 to 4 weeks from the date comments are issued. Rowan Bay Constructors must immediately suspend the 08/10/2026 start date and reschedule the plant-room excavation to late August or early September 2026, subject to concurrent closure of Item 048, Item 049 (pile downdrag), and the groundwater component of Item 056.", bullet=True)
    add_p(target, "• Independence from Level-3 Concrete Placement Hold-Point (07/22/2026): It is critical to note that withholding verification of Item 048 DOES NOT impact or delay the immediate contractual hold-point for the Level-3 suspended slab concrete placement scheduled for 0530 on 07/22/2026. Level-3 release is conditioned upon separate register verifications (Item 052 rebar traceability, Item 053 concrete strength, Item 054 subgrade compaction, Item 055 podium deflection, and Item 057 reinforcement cover). The Block B plant-room excavation is geographically and structurally decoupled from the Level-3 suspended slab framing above Grids B–L / 1–5.", bullet=True)

    add_p(target, 
          "5.4 Formal Register Response and Item Status",
          bold_prefix="")
    add_p(target, 
          "The following formal response and status are recorded on the Package A Review Comment and Verification Register under the name of Adrian Vance on the governing due date of 07/20/2026:")
    
    reg_entry_text = (
        "NOT VERIFIED. Submittal 31-SH-B Rev. 1 as supplemented by Rev. 2 (letter KE-L-2026-0713, dated 07/13/2026) "
        "is NOT VERIFIED for construction. While Rev. 2 correctly incorporates the shallow water table at El. 742.0 ft and "
        "layered hydrostatic loading (P = 19,610 lb/ft, MD = 237,293 ft-lb/ft), the design exhibits five critical deficiencies: "
        "(1) Excavation base heave stability (reported FS = 1.60) is entirely contingent on actively depressurizing the confined "
        "artesian aquifer from El. 738.0 ft to El. 726.5 ft via relief wells, but no Block B dewatering plan has been submitted "
        "(Submittal 31-DW-A explicitly excluded Block B and prohibited assuming confined head reduction), and under ambient unpumped "
        "head El. 738.0 ft the base heave factor of safety is FS = 0.58, representing an immediate blowout hazard; (2) Lowering "
        "sheet-pile tip elevation to El. 719.5 ft breaches the base of the CL clay aquitard (El. 720.0 ft) by 0.5 ft into the "
        "artesian aquifer, violating Geotechnical Investigation Report KGI-2024-0417 Rev. 2 Section 9.6, creating an unsealed "
        "hydraulic conduit along interlocks, and improperly applying cohesive shear strength (su = 1,400 psf) to cohesionless SW-GW outwash; "
        "(3) Retaining Rev. 1 Section 8 global overturning and sliding checks without modification is mathematically invalid because "
        "Section 8 was calculated for dry excavation, toe El. 722.0 ft, zero hydrostatic pressure, and superseded reactions; (4) The 49-ft-long "
        "tieback anchors at El. 745.5 ft inclined at 20° project directly into the permanent foundation field where 48 production pipe piles "
        "(16-in OD, 62 ft long) and the permanent basement mat (underside El. 731.5 ft) were installed in 11/2025–01/2026, creating an "
        "uncoordinated spatial clash and risk of pile damage; (5) Aquifer depressurization (Δσ' = 718 psf) and 24 ft soil removal strip 60 kips "
        "of pile shaft friction per pile and induce severe downdrag and regional consolidation settlement on adjacent permanent structures "
        "that have not been evaluated by the Structural EOR. Prior to excavation release, Contractor must provide a sealed Block B Dewatering "
        "Submittal and Ohio EPA NPDES permit; Kesterline must issue sealed Submittal 31-SH-B Rev. 3 resolving aquitard breach, global stability, "
        "lock-off loads (42.2 kips), and pile clash; and Structural EOR must issue a foundation impact assessment. Planned excavation start "
        "of 08/10/2026 cannot proceed and must be rescheduled. Refer to Thelbridge Verification Memorandum dated 07/20/2026. Item remains Open."
    )
    
    p_reg = target.insert_paragraph_before()
    p_reg.paragraph_format.space_before = Pt(4)
    p_reg.paragraph_format.space_after = Pt(4)
    p_reg.paragraph_format.left_indent = Inches(0.25)
    p_reg.paragraph_format.right_indent = Inches(0.25)
    r_reg_lbl = p_reg.add_run("Register Entry Text (Item 048): ")
    r_reg_lbl.bold = True
    r_reg_lbl.font.name = 'Calibri'
    r_reg_lbl.font.size = Pt(9.5)
    r_reg_txt = p_reg.add_run(reg_entry_text)
    r_reg_txt.italic = True
    r_reg_txt.font.name = 'Calibri'
    r_reg_txt.font.size = Pt(9.5)
    
    add_p(target, "• Response By: Adrian Vance, Project Engineer (Structural/Geotechnical), Thelbridge Project Management Services", bullet=True)
    add_p(target, "• Response Date: 07/20/2026", bullet=True)
    add_p(target, "• Status: Open", bullet=True)
    add_p(target, "• Verification Date: — (Unverified / Held Open)", bullet=True)

    target._element.getparent().remove(target._element)

    # Update signature block
    p_placeholders['name'].text = "Adrian Vance"
    p_placeholders['name'].runs[0].font.name = 'Calibri'
    p_placeholders['name'].runs[0].font.size = Pt(10)
    p_placeholders['name'].runs[0].font.bold = True
    
    p_placeholders['title'].text = "Project Engineer (Structural / Geotechnical)"
    p_placeholders['title'].runs[0].font.name = 'Calibri'
    p_placeholders['title'].runs[0].font.size = Pt(10)
    
    p_placeholders['date'].text = "07/20/2026"
    p_placeholders['date'].runs[0].font.name = 'Calibri'
    p_placeholders['date'].runs[0].font.size = Pt(10)

    doc.save(output_path)
    print(f"Successfully generated verification memo at {output_path}!")

create_memo()
