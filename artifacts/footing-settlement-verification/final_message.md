### Verification Memorandum Summary

**Deliverable File:** `Thelbridge_Verification_Memo_Item051_BlockC.docx`  
*(A companion PDF export, `Thelbridge_Verification_Memo_Item051_BlockC.pdf`, was also generated and verified in the project directory).*

**Memorandum Header:**
* **To:** Adrian Vance, Project Engineer (Structural/Geotechnical), Owner's Representative
* **From:** Rahul Nimkar, Geotechnical Reviewer, Thelbridge Project Management Services
* **Cc:** Rachel Marlbeck, University Program Director, Thornbury State University (Owner)
* **Date:** 07/20/2026 *(due date, two business days prior to the 07/22/2026 Level-3 placement hold-point)*
* **Subject:** Package A Verification Register Item 051 — Block C Spread Footings and Long-Term Clay Settlement Review

---

### Key Technical Determinations & Findings

#### 1. Scope & Register Alignment (Section 1 — Purpose)
Item 051 on the Package A Verification Register requires verification of the Block C foundation design—comprising twelve isolated reinforced concrete spread footings (F-C1 through F-C12) bearing within Stratum 1 upper sand (SP-SM) at approximate underside elevation El. 740.5 ft—against long-term consolidation settlement of the underlying 18-ft-thick compressible clay aquitard (Stratum 2, CL, El. 738.0 to El. 720.0 ft) under an applied mid-layer net service stress increase of $\Delta\sigma \approx 900\text{ psf}$. The review reconciles the design calculations against the contract settlement tolerances (Specification 31 20 00 Article 3.6.A: 1.0 in maximum total settlement, 0.5 in maximum differential settlement over 30 ft; angular distortion limit 1/500), evaluates correlation with field settlement monitoring records through Round 15 (06/26/2026, recording 0.61 in cumulative at MP-7), establishes the formal disposition, and assigns required deliverables.

#### 2. Project Record Review (Section 2 — Documents Reviewed)
Sixteen project documents were systematically evaluated and tabulated, including:
* **Geotechnical & Laboratory Basis:** Kelbrook Geotechnical Investigation Report Rev.2 (KGI-2024-0417, 02/14/2025, specifically §§4.1, 4.3, 5.2, 5.4, 6.3, 8.1, Table 8-1, and §9.1); Boring Logs and Groundwater Monitoring Records (Appendix A, specifically Boring B-09 drilled at the center of Block C); Vantree Laboratory Consolidation Test Report (VMT-2025-0109-CON, 01/09/2025, samples B-06 U3 and B-08 U2); and Vantree Geotechnical Index Test Data (VMT-2024-0917-PkgA-INDEX).
* **Structural Design Basis & Calculations:** Calloway Braddock Calculation CB-GEO-007 Rev.0 (*Block C Spread Footing Settlement*, sealed 09/30/2025 by Gregory Nash, PE); Design Basis Memorandum Rev.2 (CB-DBM-001 Rev.2, 11/14/2025); and Structural Drawings S-101 Rev.4 (*Foundation Plan*) and S-201 Rev.4 (*Foundation Sections & Details*, Detail 3/S-201).
* **Specifications & Standards:** Project Specification Section 31 20 00 Rev.3 (*Earth Moving*, Article 3.6); Specification Section 09 21 16 Rev.2 (*Gypsum Board Assemblies and Partitions*, Articles 2.2.B and 3.3); and AISC Design Guide 3 / Bjerrum (1963) angular distortion criteria.
* **Field Records & Program Directives:** Rowan Bay Settlement Monitoring Records (SM-BLKC-2026-Rev14, Rounds 1–15 through 06/26/2026); Progress Meeting Minutes No. 26 (07/10/2026, Item 26.7.1); Monthly Progress Report No. 14 (07/06/2026, §5.5); Package A Verification Register (updated 07/15/2026); Owner Directive Email (R. Marlbeck, 07/06/2026); and Pour Readiness Notification (S. Kendrow, 07/14/2026).

#### 3. Basis of Review (Section 3)
The review enforced the mandatory serviceability requirements of Specification Section 31 20 00 Article 3.6 (1.0 in total / 0.5 in differential over 30 ft; Paragraph B load-hold mandate); DBM Rev.2 §§6.3, 7.3, and 9; Kelbrook GIR Rev.2 §9.1 (mandatory instruction for EOR to explicitly compute clay consolidation under footing stress increase); Specification 09 21 16 Articles 2.2.B and 3.3.C (head-of-wall slip track 3/4-in maximum vertical movement allowance; L/480 partition-attachment deflection limit); AISC Design Guide 3 / Bjerrum angular distortion limit $\delta/L \le 1/500$; classical Terzaghi one-dimensional consolidation and time-rate theory (ASTM D2435); and Thelbridge Verification Conventions (VERIFIED / VERIFIED WITH COMMENT / NOT VERIFIED).

#### 4. Findings with Supporting Working (Section 4)
* **Finding 1 — Fatal Omission in Design Calculation CB-GEO-007 Rev.0:** Gregory Nash, PE, correctly transcribed laboratory consolidation parameters on Sheet 5, but on Sheet 4 (*Consolidation*), all calculation fields were left blank and Row 15 explicitly stated: *"Not computed. Serviceability taken from the immediate settlement result on Sheet 3."* On Sheet 3, the EOR evaluated only Schmertmann immediate elastic settlement ($S_i = 0.71\text{ to }0.90\text{ in}$) and concluded serviceability was satisfactory ($0.90\text{ in} \le 1.0\text{ in}$). This directly violates Kelbrook GIR Rev.2 §9.1 and completely ignores the primary consolidation of the 18-ft clay stratum.
* **Finding 2 — Independent Consolidation & Total Settlement Working:** Using laboratory consolidation parameters ($H = 18.0\text{ ft} = 216\text{ in}$; $e_0 = 0.92$; $C_c = 0.28$; $C_r = 0.045$; $\sigma'_0 = 1,850\text{ psf}$; $\sigma'_p = 1,900\text{ psf}$; $\Delta\sigma = 900\text{ psf}$; $\sigma'_{\text{final}} = 2,750\text{ psf}$):
  * Recompression increment ($1,850\text{ to }1,900\text{ psf}$):  
    $$S_{c,\text{recomp}} = \frac{216}{1 + 0.92} \times 0.045 \times \log_{10}\left(\frac{1900}{1850}\right) = 112.50 \times 0.045 \times 0.011584 = 0.059\text{ in}$$
  * Virgin compression increment ($1,900\text{ to }2,750\text{ psf}$):  
    $$S_{c,\text{virgin}} = \frac{216}{1 + 0.92} \times 0.28 \times \log_{10}\left(\frac{2750}{1900}\right) = 112.50 \times 0.28 \times 0.160578 = 5.058\text{ in}$$
  * Primary consolidation settlement: $S_c = 0.059 + 5.058 = \mathbf{5.12\text{ inches}}$ *(or $5.42\text{ in}$ if modeled as purely normally consolidated from $\sigma'_0 = 1,850\text{ psf}$, directly matching Kelbrook Table 8-1)*.
  * Total settlement demand: $S_{\text{total}} = S_i + S_c = 0.90\text{ in} + 5.12\text{ in} = \mathbf{6.02\text{ inches}}$ *(up to $6.32\text{ in}$ under the pure NC model)*.
  * **Tolerance Utilization:** $6.02\text{ in} / 1.0\text{ in} = \mathbf{602\%}$ (an exceedance of $502\%$).
* **Finding 3 — Differential Settlement & Angular Distortion Exceedance:** Due to four-way stress bulb superposition at interior columns (C-6, C-7; $10.5\times 10.5\text{ ft}$ footings; $\Delta\sigma \approx 900\text{ psf}$; $S_{\text{total}} \approx 6.02\text{ in}$) versus rapid 3D stress dissipation at corner footings (C-1, C-4, C-9, C-12; $8.5\times 8.5\text{ ft}$ footings; $\Delta\sigma \approx 350\text{–}450\text{ psf}$; $S_{\text{total}} \approx 2.8\text{–}3.4\text{ in}$), overall block differential settlement reaches $\mathbf{2.82\text{ inches}}$ (exceeding the $0.5\text{-in}$ limit by $464\%$). Differential settlement between adjacent columns along 24-ft bays reaches $\mathbf{1.0\text{ to }1.5\text{ inches}}$, producing an angular distortion of:
  $$\delta / L \approx \frac{1.20\text{ in}}{288\text{ in}} = \mathbf{1 / 240}\quad (\text{exceeding the } 1/500 \text{ limit by } 108\%).$$
  This exceeds the $3/4\text{-in}$ slip allowance of partition head-of-wall deflection tracks (Spec 09 21 16), threatening severe shear cracking of drywall, debonding of ceramic tile, cracking of CMU partitions, racking of door frames, shear distress in exterior brick veneer ($55\text{ psf}$ per DBM §4.1), and plumbing pipe rupture.
* **Finding 4 — Multi-Year Consolidation Time-Rate:** With $c_v = 4.4\times 10^{-4}\text{ cm}^2/\text{s} = 0.04088\text{ ft}^2/\text{day}$ ($14.93\text{ ft}^2/\text{year}$) and double drainage ($H_{dr} = 9.0\text{ ft}$):
  * $U = 20\%$ requires $t = 62.2\text{ days}$ ($S_c = 1.02\text{ in}$, exceeding the total settlement limit on consolidation alone).
  * $U = 50\%$ requires $t = 389.0\text{ days}$ ($1.06\text{ years}$, $S_c = 2.56\text{ in}$).
  * $U = 90\%$ requires $t = 1,680.2\text{ days}$ ($\mathbf{4.60\text{ years}}$, $S_c = 4.61\text{ in}$).
  * Over $70\%$ of primary consolidation (more than $3.6\text{ inches}$) will occur post-construction, during student occupancy.
* **Finding 5 — Field Monitoring Correlation (SM-BLKC-2026-Rev14):** Precise leveling across 15 bi-weekly rounds (12/12/2025 to 06/26/2026, 196 days) reveals:
  * Maximum cumulative settlement at Round 15 is $\mathbf{-0.61\text{ inches}}$ at MP-7 (interior column C-7 / FTG-C7, heaviest tributary load), consuming $61\%$ of total tolerance. MP-6 is at $-0.58\text{ in}$.
  * Monitored adjacent differential settlement has reached $0.23\text{ in}$ over 24 ft (scaled to $0.288\text{ in}$ over 30 ft, consuming $57.5\%$ of differential tolerance), with monitored distortion already at $1/1,252$.
  * Incremental settlement at MP-7 is **accelerating**, increasing from $-0.03\text{ in}/14\text{ days}$ (Rounds 2–4) to $-0.07\text{ in}/14\text{ days}$ (Round 15), representing a $133\%$ rate increase with concave-downward curvature.
  * Because Block C has only received partial dead load (framing, Level-2 CMU, Level-3 steel, roof steel, slab-on-grade) with partitions, finishes, veneer, and $100\%$ of live load unapplied, measured movements empirically confirm active clay consolidation and corroborate the theoretical model.
* **Finding 6 — Contractual Non-Conformance:** Neither the Contractor nor the EOR has issued the formal written notification of settlement exceedance required under Specification Section 31 20 00 Article 3.6.B, nor has the EOR issued an engineering disposition. Ongoing structural erection over Block C without disposition violates contract requirements.

---

### Formal Disposition & Mandatory Action Plan (Section 5)

#### Formal Determination:
$$\mathbf{DISPOSITION:\quad NOT\ VERIFIED}$$

#### Mandatory Deliverables Required Prior to Item Closure:
1. **Structural Engineer of Record (Gregory Nash, PE / Calloway Braddock Structural Engineers, LLC):**
   * *Notice of Settlement Exceedance:* Issue immediate formal written notice pursuant to Specification 31 20 00 Article 3.6.B to Owner, Thelbridge, and Contractor.
   * *Calculation CB-GEO-007 Rev.1:* Resubmit calculation signed and sealed by Ohio PE, explicitly calculating 1D consolidation across Stratum 2 CL clay sublayered into $\le 3.0\text{-ft}$ increments for all twelve footings, coupled with Schmertmann elastic settlement, time-rate modeling, and adjacent differential/distortion checks.
   * *Block C Foundation Remediation & Superstructure Disposition Report:* Issue sealed engineering report evaluating remedial foundation alternatives (e.g., retrofitting spread footings with underpinning micropiles or driven closed-end steel pipe piles to bear in the dense SW-GW aquifer below El. 720.0 ft, matching Block B; tieback/strap grade beams or mat conversion; ground improvement); finite-element superstructure stress and serviceability evaluation; architectural damage risk assessment for partitions (Spec 09 21 16), CMU, brick veneer ($55\text{ psf}$), and utilities; and structural re-leveling/jacking procedures.
2. **General Contractor (Steven Kendrow / Marcus Whitfield / Rowan Bay Constructors, Inc.):**
   * *Immediate Stop-Work / Load-Hold:* Pursuant to Specification 31 20 00 Article 3.6.B, immediately suspend the application of any additional permanent dead load, interior partition framing, CMU, floor screeds, MEP equipment, or masonry veneer on Block C until the EOR's disposition is verified in writing by Thelbridge.
   * *Accelerated Monitoring Protocol:* Increase settlement monitoring frequency on pins MP-1 through MP-12 from bi-weekly (14 days) to weekly (7 days), transmitting survey reduction sheets closed on BM-SITE-A1 within 24 hours of each round.
   * *Superstructure Tell-Tales:* Install calibrated optical crack tell-tales across framing joints and CMU partition interfaces at Level 2 and Level 3 adjacent to columns C-6 and C-7, logging readings weekly.
3. **Geotechnical Consultant of Record (Kelbrook Geotechnical, Inc.):**
   * *Geotechnical Concurrence Review:* Perform peer review of CB-GEO-007 Rev.1 and proposed foundation remediation, confirming stability against confined aquifer artesian head (piezometric head El. 738.0 ft at aquifer top El. 720.0 ft).
4. **Project Engineer / Owner's Representative (Adrian Vance / Thelbridge):**
   * *Register Update & Hold-Point Segregation:* Update Register Item 051 to **NOT VERIFIED**. Transmit memo to Owner (Rachel Marlbeck) and EOR (Gregory Nash). Enforce the contractual load hold on Block C while clarifying that the July 22, 2026 Level-3 placement at 0530 (which is physically located on the Block A/B podium slab) may proceed independently provided hold-point critical materials acceptance items (Items 052, 053, and 057) are closed.

---

### Deliverable File Details
* **File Path:** `/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx`
* **Format:** Formatted Word Document (`.docx`) utilizing the official Thelbridge memorandum template, preserving all section numbering, Calibri typography, styled metadata headers, borders, callout shading, and table formatting (`<w:tblHeader/>` and `<w:cantSplit/>` enabled).
* **Sign-off:** Executed by Rahul Nimkar, Geotechnical Reviewer, Thelbridge Project Management Services — Owner's Representative, dated 07/20/2026.