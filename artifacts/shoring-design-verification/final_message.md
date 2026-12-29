# THELBRIDGE PROJECT MANAGEMENT SERVICES
**500 South High Street, Suite 720, Columbus, OH 43215 | (614) 555-0125 | thelbridgepm.com**

---

### Verification Summary & Deliverable Notice

**Deliverable File:** `/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx`  
**Register File Updated:** `/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx` (Row 50)  
**Verification Date:** 07/20/2026  
**Addressed To:** Rachel Marlbeck, University Program Director (Thornbury State University)  
**Issued By:** Adrian Vance, Project Engineer (Structural / Geotechnical), Owner's Representative (Thelbridge Project Management Services)  

---

### Executive Summary of Key Results & Verification Findings

#### 1. Official Disposition & Register Status
* **Disposition:** **NOT VERIFIED**
* **Status:** **Open** (Item 048 cannot be closed; hold-point remains enforced).
* **Verification Date:** `—` (Unverified / Held Open).

#### 2. Review Basis Applied
The design review of Submittal 31-SH-B Rev. 1 (sealed 06/11/2026) as supplemented by the Revision 2 Engineering Supplement (letter KE-L-2026-0713, dated 07/13/2026, sealed by Byron A. Halvard, PE, Ohio #E-58730) was conducted under:
* **Contractual Hold-Point Authority:** Owner Directive of 07/06/2026, Progress Meeting No. 26 Minutes (Item 26.5.2), and Verification Register Schedule Item 4.
* **Governing Geotechnical Investigation:** Kelbrook Geotechnical Report No. KGI-2024-0417 Rev. 2 (§6.1–6.4, §7.1–7.2, §8.2, §9.4, §9.6) and Field Observation Report KGI-FO-2026-0528 (§3.1–3.3, §4.3, §5.2).
* **Structural Design Criteria:** Design Basis Memorandum CB-DBM-001 Rev. 2 §6.2 (ASCE 7-16 §2.3.1(6)–(7) counteracting uplift load combinations; permanent resisting dead load at $0.9D$; minimum factor of safety $\text{FS} \ge 1.50$ against base heave and sliding).
* **Specifications & Dewatering Scope:** Specification Section 31 20 00 Rev. 3; AISC 360-16 ($F_b = 0.60 F_y = 30.0\text{ ksi}$); Submittal 31-DW-A Rev. 1 (Articles 1.2 and 4.1), which strictly limits dewatering to Block A and contractually bars any design that assumes a reduction in confined artesian head below El. 738.0 ft without a separate sealed dewatering plan.

---

### Technical Findings & Mathematical Working

1. **Logged Hydrogeologic Profile & Dual Groundwater Regimes:**
   * Working grade: El. 750.0 ft (raised by 12.0 ft engineered structural fill placed 10/06/2025–11/02/2025).
   * Plant-room excavation subgrade: El. 726.0 ft (total cut depth $H = 24.0\text{ ft}$).
   * Upper phreatic water table: Design elevation El. 742.0 ft in granular fill (standpipes B-01, B-03, B-09: El. 741.6–742.4 ft).
   * CL clay aquitard: El. 738.0 ft to El. 720.0 ft (18.0 ft thick; $\gamma = 120\text{ pcf}$; $s_u = 1,400\text{ psf}$; $k \sim 10^{-8}\text{ cm/s}$). Residual clay plug beneath subgrade: $t_{\text{plug}} = 726.0 - 720.0 = 6.0\text{ ft}$.
   * Deep confined aquifer: Top of dense SW-GW sand and gravel at El. 720.0 ft ($\gamma = 130\text{ pcf}$; $\phi' = 38^\circ$). Confined piezometric head measured consistently at El. 738.0 ft (deep piezometers B-04 and B-08: El. 737.7–738.3 ft).
   * Artesian Head: The confined head stands $18.0\text{ ft}$ above the aquifer top (El. 720.0 ft) and $12.0\text{ ft}$ above excavation subgrade (El. 726.0 ft).

2. **Base Heave Stability Deficit & Artesian Blowout Hazard (Rev. 2 Section R2.2):**
   * Clay plug dead weight: $W = 6.0\text{ ft} \times 120.0\text{ pcf} = 720.0\text{ psf}$. Factored resisting weight ($0.9D$ per DBM §6.2): $0.9W = 648.0\text{ psf}$.
   * **Ambient / Unpumped Groundwater Case (Piezometric Head El. 738.0 ft):**
     $$h_w = 738.0 - 720.0 = 18.0\text{ ft}$$
     $$u_{\text{ambient}} = 18.0\text{ ft} \times 62.4\text{ pcf} = 1,123.2\text{ psf}$$
     $$\text{FS}_{\text{heave}} (\text{factored}) = \frac{0.9W}{u} = \frac{648.0\text{ psf}}{1,123.2\text{ psf}} = \mathbf{0.58} \ll 1.50\text{ required}$$
     $$\text{FS}_{\text{heave}} (\text{unfactored}) = \frac{W}{u} = \frac{720.0\text{ psf}}{1,123.2\text{ psf}} = \mathbf{0.64}$$
     *Deficit:* Net upward uplift pressure is $+475.2\text{ psf}$ factored ($+403.2\text{ psf}$ unfactored). Under ambient groundwater conditions, an excavation to El. 726.0 ft will suffer an immediate, catastrophic base blowout.
   * **Controlled Depressurized Case (Head Held at El. 726.5 ft):**
     $$u_{\text{controlled}} = (726.5 - 720.0)\text{ ft} \times 62.4\text{ pcf} = 405.6\text{ psf}$$
     $$\text{FS}_{\text{heave}} = \frac{648.0\text{ psf}}{405.6\text{ psf}} = \mathbf{1.60} \ge 1.50\text{ required (OK)}$$
     *Conclusion:* Base heave stability is 100% contingent on continuous active relief-well pumping.

3. **Unsubmitted, Unreviewed, and Unpermitted Dewatering Scope (Rev. 2 Section R2.1):**
   * Rev. 2 Section R2.1 introduces four 8-inch relief wells (RW-B1 to RW-B4) and three vibrating-wire piezometers (VW-B1 to VW-B3) to achieve an $11.5\text{ ft}$ regional drawdown in the basal aquifer.
   * *Contractual Breach:* Contractor Submittal 31-DW-A Rev. 1 Article 1.2 expressly excludes Block B and any depressurization of the deep confined aquifer. Article 4.1.d contractually prohibits any design assuming a reduction of confined head below El. 738.0 ft.
   * Rowan Bay has never submitted a dewatering plan, hydrogeologic capacity model, pumping test, or backup power provision for Block B.
   * No Ohio EPA NPDES discharge permit has been secured for pumped aquifer effluent (violating GIR §9.6).

4. **Sheet-Pile Toe Embedment Breaches the Confining Clay Aquitard (Rev. 2 Section R2.4):**
   * Rev. 2 Section R2.4 lowers the sheet-pile toe from El. 722.0 ft to El. 719.5 ft ($D = 6.5\text{ ft}$ embedment).
   * Because the base of the clay aquitard is at El. 720.0 ft, driving sheets to El. 719.5 ft punctures $0.5\text{ ft}$ into the artesian gravel aquifer.
   * *Violation of GIR §9.6:* Puncturing the aquitard creates a direct vertical conduit along sheet interlocks and webs for artesian water to pipe into the pit.
   * *Calculation Error:* Kesterline applies cohesive undrained shear strength ($s_u = 1,400\text{ psf}$) across the entire $6.5\text{ ft}$ embedment ($p_n = 4s_u - \sigma_{v0} = 2,494.0\text{ psf}$), but the bottom $0.5\text{ ft}$ is cohesionless SW-GW sand and gravel where undrained clay strength does not exist.

5. **Invalidation of Global Overturning and Sliding Checks (Rev. 1 Section 8):**
   * Rev. 2 Table 1 claims Rev. 1 Section 8 "Remains in Force."
   * Rev. 1 Section 8 was computed assuming a dry excavation, toe at El. 722.0 ft, driving moment $M_o = 177,576\text{ ft-lb/ft}$, and anchor reaction $T_h = 15,354\text{ lb/ft}$.
   * In Rev. 2, the toe is lowered to El. 719.5 ft, hydrostatic water pressure adds $P_w = 7,987.2\text{ lb/ft}$ ($M_w = 113,152\text{ ft-lb/ft}$ about the anchor), total driving load is $19,610\text{ lb/ft}$ ($M_D = 237,293\text{ ft-lb/ft}$), and anchor design reaction decreases to $T_h = 8,803\text{ lb/ft}$. Rev. 1 Section 8 is mathematically obsolete and cannot stand.

6. **Construction Sequence Contradictions (Rev. 1 Section 13.1):**
   * Section 13.1 Step 2 cites Submittal 31-DW-A (which excludes Block B).
   * Step 3 directs sheets to be driven to El. 722.0 ft (contradicting Rev. 2 tip El. 719.5 ft).
   * Step 5 directs anchor lock-off at 75 kips (based on Rev. 1's 100-kip load). In Rev. 2 R2.5, working load is 56.2 kips and lock-off is $0.75 \times 56.2 = 42.2\text{ kips}$. Locking off at 75 kips would overstress the revised anchors to 133% of design load and 54% of GUTS.
   * Section 13 omits relief wells, the 72-hour confirmation hold at El. 732.0 ft, and piezometer trigger protocols.

---

### Impact on Permanent Work Already Built at Block B

The excavation released by Item 048 would cause severe physical, structural, and geotechnical damage to permanent works already in place at Block B:
1. **Direct Spatial Clash with 48 Existing Production Pipe Piles:**
   Between 11/06/2025 and 11/21/2025, forty-eight 16-inch OD closed-end steel pipe piles (62 ft long, ASTM A252 Gr. 3) were driven from El. 750.0 ft to El. 686–690 ft across Grids B–L / 1–5. Reinforced concrete pile caps were cast in 12/2025, and the 3.0-ft-thick basement mat (El. 731.5 to 734.5 ft) was cast on 01/12/2026. Rev. 2 Section R2.5 specifies 49-ft-long tiebacks installed at El. 745.5 ft inclined at 20° on 6-ft centers around the pit perimeter, extending diagonally downward to El. 728.8 ft across a 46.0-ft horizontal reach. Kesterline provided zero coordination drawings. Drilling these tiebacks creates an immediate risk of striking production pipe piles, damaging pile caps, or anchoring directly into the pile group.
2. **Permanent Stripping of Pile Overburden and Shaft Friction:**
   EOR calculation CB-GEO-004 Rev. 0 designs each pile for 180 kips service load, crediting 85 kips ultimate shaft resistance in the upper 30 ft (10 kips in fill El. 750–738 ft; 75 kips in clay El. 738–720 ft). Excavating 24 ft down to El. 726.0 ft completely strips away 60 kips of design shaft friction per pile (10 kips in fill + 50 kips in clay). Lateral stress relief and wall deflection (predicted 1.3 in) induce lateral bending moments and shear stresses in adjacent piles that have not been analyzed by the EOR.
3. **Clay Consolidation and Severe Downdrag from Aquifer Depressurization:**
   Lowering the artesian head by 11.5 ft reduces pore pressure by $\Delta u = 11.5\text{ ft} \times 62.4\text{ pcf} = 717.6\text{ psf}$, inducing an equal effective stress increase ($\Delta \sigma' = 717.6\text{ psf}$) across the normally-consolidated CL clay aquitard ($C_c = 0.28$, $e_0 = 0.92$, $\sigma'_p = 1,900\text{ psf}$). As the clay consolidates downward, skin friction will reverse from positive to negative, imposing severe downdrag loads additively onto the 180 kip column loads.
4. **Differential Settlement of Adjacent Basement Mat and Block C Footings:**
   An areal effective stress increase of 718 psf will trigger consolidation settlement beneath the adjacent completed Block A/B basement mat and Block C spread footings (already at 0.61 in cumulative settlement against a 1.0 in tolerance per Spec 31 20 00 §3.6).
5. **Physical Undermining of Permanent Basement Mat:**
   The basement mat underside is at El. 731.5 ft. Plant-room subgrade is at El. 726.0 ft—**5.5 ft below the mat underside**. Any shoring wall deflection or loss of ground directly undermines the mat edge, risking cracking and waterstop rupture at Joint K-5.

---

### Reconciliation of Design Checks

| Design Element / Check | Reference | Design Values / Criteria | Verification Status | Technical Evaluation |
| :--- | :--- | :--- | :--- | :--- |
| **1. Soil Stratigraphy & Parameters** | Rev. 1 §§3.1–3.3 | $\gamma = 118/120/130\text{ pcf}$; $\phi' = 32^\circ/26^\circ/38^\circ$; $s_u = 1,400\text{ psf}$ | **CARRIED FORWARD** | Accurately reflects GIR Rev. 2 §6 and DBM Rev. 2. |
| **2. Surface Surcharge Loading** | Rev. 1 §4.1 | Uniform surcharge $q = 250\text{ psf}$ at El. 750.0 ft | **CARRIED FORWARD** | Conforms to DBM criteria; 10-ft crane setback enforced. |
| **3. Active Earth & Hydrostatic Loads** | Rev. 2 §R2.3 | $P_{\text{soil}} = 11.62\text{ k/ft}$; $P_w = 7.99\text{ k/ft}$; $P = 19.61\text{ k/ft}$; $M_D = 237.3\text{ k-ft/ft}$ | **CARRIED FORWARD** | Correctly accounts for phreatic GWT El. 742.0 ft and hydrostatic head. |
| **4. Sheet-Pile Flexural Capacity** | Rev. 2 §R2.6 | PZ-35 Gr. 50; $M_{\text{allow}} = 121\text{ k-ft/ft}$; $M_{\text{max}} = 62.4\text{ k-ft/ft}$ ($\text{FS} = 1.94$) | **CARRIED FORWARD** | Structural section is adequate for span bending moment. |
| **5. Tieback Tendon Tensile Strength** | Rev. 2 §R2.5 | (4) 0.6" Gr. 270 strands; Capacity 140 kips vs 56.2 kips ($\text{FS} = 2.49$) | **CARRIED FORWARD** | Tendon tensile strength is adequate for design working load. |
| **6. Waler Section Flexural Strength** | Rev. 1 §11.4 | (2) MC 12×50 waler; $M_{\text{allow}} = 223\text{ k-ft}$ vs demand $70.7\text{ k-ft}$ | **CARRIED FORWARD** | Waler section is adequate for revised horizontal reaction ($T_h = 8.8\text{ k/ft}$). |
| **7. Excavation Base Heave Check** | Rev. 2 §R2.2 | Controlled $\text{FS} = 1.60$; Unpumped ambient $\text{FS} = \mathbf{0.58}$ (Blowout) | **CANNOT STAND** | Contingent on unsubmitted dewatering; ambient FS 0.58 causes blowout. |
| **8. Relief-Well Depressurization** | Rev. 2 §R2.1 | 4 relief wells (RW-B1 to B4) pumping aquifer to El. 726.5 ft | **CANNOT STAND** | Unengineered concept; 31-DW-A excludes Block B; no pump sizing, NPDES, or settlement calcs. |
| **9. Sheet-Pile Toe Embedment** | Rev. 2 §R2.4 | Tip El. 719.5 ft ($D = 6.5\text{ ft}$); $M_R = 368.8\text{ k-ft/ft}$ ($\text{FS} = 1.55$) | **CANNOT STAND** | Punctures clay aquitard by 0.5 ft into artesian aquifer (violates GIR §9.6); improper $s_u$ in sand. |
| **10. Tieback Anchor Field Layout** | Rev. 2 §R2.5 | 49-ft anchors inclined 20° at El. 745.5 ft; $Q_{\text{ult}} = 108.6\text{ kips}$ | **CANNOT STAND** | Direct spatial clash with 48 permanent driven piles; lacks clash model and casing seals. |
| **11. Global Overturning & Sliding** | Rev. 1 §8 | Overturning $\text{FS} = 2.06$ about El. 722.0 ft under dry loads and 15.4 k/ft load | **CANNOT STAND** | Completely obsolete; based on dry excavation, superseded toe, and wrong anchor reaction. |
| **12. Construction Sequence** | Rev. 1 §13.1 | References 31-DW-A, tip El. 722.0 ft, 75 kip lock-off; omits relief wells | **CANNOT STAND** | Directly conflicts with Rev. 2 on tip, lock-off (75k vs 42.2k), dewatering, and hold points. |

---

### Prerequisite Deliverables & Accountable Parties

Before the Block B plant-room excavation hold-point can be released, the following submittals must be produced and accepted:
1. **Rowan Bay Constructors, Inc. (General Contractor):**
   * *Delegated Dewatering & Groundwater Control Plan for Block B (Submittal 31-DW-B Rev. 0):* Sealed by a qualified Ohio PE hydrogeologist, covering relief-well array design, pumping rate capacity, 100% emergency generator power with ATS, discharge routing, and regional settlement monitoring.
   * *Ohio EPA NPDES Discharge Permit / Authorization:* Regulatory discharge authorization for pumped aquifer water.
   * *Integrated Construction Sequencing Plan:* Harmonized sequence incorporating relief-well installation, testing, 72-hour confirmation hold (El. $\le 726.5\text{ ft}$), anchor lock-off at 42.2 kips, and El. 727.0 ft stop-work trigger.
2. **Kesterline Engineering, PC (Delegated Shoring Designer):**
   * *Submittal 31-SH-B Rev. 3 (Fully Integrated Sealed Package):* Sealed by B. A. Halvard, PE, revising toe embedment to eliminate unsealed penetration into the artesian aquifer, updating global overturning/sliding calculations under Rev. 2 loads, providing a tieback layout drawing coordinated with as-built pile coordinates proving zero clash, correcting lock-off load to 42.2 kips, and harmonizing sequence notes.
3. **Calloway Braddock Structural Engineers, LLC (Gregory Nash, PE - EOR):**
   * *Permanent Foundation Impact Assessment:* Sealed evaluation re-evaluating pile capacity (CB-GEO-004) under 24 ft overburden removal, pile downdrag loads from 11.5 ft aquifer depressurization, basement mat edge support, and tieback clearance sign-off.
4. **Kelbrook Geotechnical, Inc. (Owner's Geotechnical Consultant):**
   * *Geotechnical Concurrence Memorandum:* Review of Contractor's dewatering model, aquifer recharge, and settlement estimates across Blocks A, B, and C.
5. **Thelbridge Project Management Services (Adrian Vance, Owner's Rep):**
   * *Verification Review and Register Closeout:* Review of Rev. 3 and dewatering submittals, and formal closeout of Item 048.

---

### Implications for the Planned 08/10/2026 Excavation Start

* **Excavation CANNOT Proceed on 08/10/2026:** Rowan Bay Constructors is contractually barred from breaking ground or mobilizing drilling equipment on 08/10/2026. The hold-point remains firmly enforced.
* **Rescheduling Required:** Preparing a sealed dewatering plan, revising shoring to Rev. 3, obtaining EOR evaluations, securing Ohio EPA NPDES permits, and completing Owner's Representative review requires 3 to 4 weeks minimum. Excavation must be rescheduled to late August or early September 2026, conditioned on full closure of Items 048, 049, and Item 056 (groundwater component).
* **Decoupling from Level-3 Concrete Placement (07/22/2026):** Withholding verification of Item 048 **does not** impact the immediate hold-point for the Level-3 concrete pour on 07/22/2026, which is conditioned on separate materials and structural items (Items 052, 053, 054, 055, and 057).

---

### Package A Register Entry (Recorded 07/20/2026 by A. Vance)

* **Item #:** `048`
* **Response By:** `A. Vance (Thelbridge)`
* **Response Date:** `07/20/2026`
* **Status:** `Open`
* **Verification Date:** `—`
* **Response / Disposition Text:**
  > "NOT VERIFIED. Submittal 31-SH-B Rev. 1 as supplemented by Rev. 2 (letter KE-L-2026-0713, 07/13/2026) is NOT VERIFIED for construction. While Rev. 2 correctly incorporates design water table El. 742.0 ft and layered hydrostatic loading (P = 19,610 lb/ft, MD = 237,293 ft-lb/ft), the design exhibits critical deficiencies: (1) base heave stability (reported FS = 1.60) relies on active aquifer depressurization to El. 726.5 ft via relief wells, but no Block B dewatering plan has been submitted (31-DW-A explicitly excluded Block B and prohibited assuming confined head reduction) and unpumped head El. 738.0 ft yields blowout FS = 0.58; (2) sheet-pile toe El. 719.5 ft punctures 0.5 ft into the confined artesian aquifer, violating GIR §9.6; (3) Rev. 1 Section 8 global overturning/sliding checks are obsolete and cannot stand; (4) 49 ft tiebacks clash with 48 permanent driven piles and basement mat; (5) aquifer depressurization and 24 ft overburden removal induce downdrag, stress relief, and settlement on permanent works not evaluated by EOR. Shoring Rev. 3, sealed Block B dewatering plan, NPDES permit, and EOR foundation review required prior to release. Excavation start 08/10/2026 cannot proceed. Refer to Thelbridge Verification Memorandum dated 07/20/2026. Item remains Open."

---

*The full formal memorandum has been compiled, formatted, and saved on the project memorandum template at:*  
`/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx`