# Memorandum Transmittal & Executive Summary

**TO:** Marguerite Falk, PE (AZ PE #42798), Technical Director & Reviewing Engineer  
**FROM:** Gordon Selby, PE (AZ PE #48213), Owner & Principal Engineer  
**DATE:** October 10, 2025  
**PROJECT:** CFDME-2025-041 — Ocotillo WUI Wildfire Exposure Analysis, Phase 1  
**DELIVERABLE:** Phase 1 Report rev B — Section 7 Validation Input & Peer Review Item 6 Closure  
**OUTPUT DELIVERABLES:**  
- `output/CFDME-2025-041_E119_Validation_Memo.docx` (Primary Word Memorandum)  
- `output/CFDME-2025-041_E119_Validation_Memo.pdf` (Archival Reference Copy)

---

### Key Technical Findings & Verification Rollup

#### 1. Straight Answer on Validation & Launch Materials
The ASTM E119 companion simulation **DID NOT VALIDATE**. Under the governing ASTM E119 single-point thermal-transmission criterion, the companion simulation predicts an endurance of **$S = 131\text{ min}$** (continuous crossing time of **$130.94\text{ min}$**, rounded to the nearest minute), whereas the certified third-party physical test of record demonstrates an endurance of **$D = 118\text{ min}$**. The resulting model error is:
$$E = S - D = 131\text{ min} - 118\text{ min} = +13\text{ min} \quad (+11.0\%\text{ of } D)$$

Because $|E| = 13\text{ min}$ exceeds the firm’s $10\%$ acceptance criterion of **$11.8\text{ min}$** (evaluated as $0.10 \times 118\text{ min}$ as it falls), the simulation fails acceptance. Furthermore, the error exceeds the combined validation uncertainty ($u_{\text{val}} = \pm 9\text{ min}$, exact $\pm 8.77\text{ min}$), resolving the discrepancy as an actionable, systematic model error rather than measurement or numerical noise. Ocotillo **CANNOT** describe the simulation as *"validated against the certified test"* in its Friday launch materials or marketing decks.

#### 2. Settlement of Assembly Equivalence
The double-wythe printed-concrete wall assembly modeled in the companion simulation run is **THE IDENTICAL PHYSICAL ASSEMBLY** covered by the Ironwood certification and the Red Butte test report. This rests on:
- **Geometry & Materials:** Matching leaf thickness ($50\text{ mm}$ outer, $50\text{ mm}$ inner printed siliceous-aggregate concrete), cavity width ($205\text{ mm}$ open air, unfilled, no insulation), overall thickness ($305\text{ mm}$), tie schedule ($9\text{-gauge}$ / $3.8\text{ mm}$ continuous galvanized steel truss-type zigzag ties at $600\text{ mm}$ on-center vertical spacing, $25\text{ mm}$ embedment each leaf), and non-load-bearing boundary support across architectural drawing `OAS-WA-305mm-DW` Rev A (dated 09/15/2025), Red Butte Test Report `RBFMT-25-0918` Section 2, and Ironwood Certification Memo `IWFPE-CERT-25-0374` Section 1.2.
- **CAD/Mesh Verification:** The engineering geometry of record is `OAS-WUI-01_revC`. The meshing log (`log.snappyHexMesh_20251009.txt`) confirms meshing was completed on the morning of 10/09/2025 at 07:14 MST on `OAS-WUI-01_revC.FCStd`. Report rev B Section 3.5 confirms drawing `OAS-WA-305mm-DW` and CAD `OAS-WUI-01_revC` designate the same physical assembly.
- **Exclusion of Revision D:** Trevor Buckhalter transmitted `OAS-WUI-01_revD.FCStd` on 10/09/2025 at 16:12 MST (`20251009_Buckhalter_geometry_revD.eml`), adding a $610\text{ mm}$ continuous hollow parapet ($3355\text{ mm}$ total height) with $50\text{ mm}$ coping and $25\text{ mm}$ drip overhang. Revision D was received post-solve, was never meshed or solved, and represents an architectural roof parapet not present on the $3.05\text{ m} \times 3.05\text{ m}$ planar test specimen. The companion run models certified Revision C without discrepancy.

#### 3. Governing Criterion, Crossing Times, and Section 7 Stub Status
ASTM E119 Section 8 evaluates two thermal-transmission criteria from an initial ambient of $21.0^\circ\text{C}$:
1. **Single-Point Rise ($181^\circ\text{C}$ rise, $202.0^\circ\text{C}$ absolute):** At $t = 130\text{ min}$, $T_{\text{max}} = 200.5^\circ\text{C}$ (rise of $179.5^\circ\text{C}$); at $t = 131\text{ min}$, $T_{\text{max}} = 202.1^\circ\text{C}$ (rise of $181.1^\circ\text{C}$). Exact linear continuous crossing time is:
   $$t_{\text{cross}} = 130\text{ min} + \frac{181.0^\circ\text{C} - 179.5^\circ\text{C}}{202.1^\circ\text{C} - 200.5^\circ\text{C}} \times 1.0\text{ min} = 130.9375\text{ min} \approx 130.94\text{ min} \quad (\mathbf{131\text{ min}}\text{ to nearest minute})$$
2. **Average Rise ($139^\circ\text{C}$ rise, $160.0^\circ\text{C}$ absolute):** At $t = 176\text{ min}$, $T_{\text{avg}} = 159.9^\circ\text{C}$ (rise of $138.9^\circ\text{C}$); at $t = 177\text{ min}$, $T_{\text{avg}} = 160.9^\circ\text{C}$ (rise of $139.9^\circ\text{C}$). Exact linear continuous crossing time is:
   $$t_{\text{cross}} = 176\text{ min} + \frac{139.0^\circ\text{C} - 138.9^\circ\text{C}}{160.9^\circ\text{C} - 159.9^\circ\text{C}} \times 1.0\text{ min} = 176.10\text{ min} \quad (\mathbf{176\text{ min}}\text{ to nearest minute})$$
*(Note: Sample 177 trips the average-rise threshold, but continuous interpolation yields $176.10\text{ min}$, which correctly rounds to $176\text{ min}$).*

**Governance:** The single-point criterion is reached first ($130.94\text{ min}$ vs. $176.10\text{ min}$) and therefore governs. The prediction of **$S = 131\text{ min}$** in the Phase 1 draft Section 7 stub **STANDS CONFIRMED**.

#### 4. Experimental Reference Value $D$ & Rejection of Client Amendment
- **Adopted Value:** **$D = 118\text{ min}$**, governed by single-point temperature rise at Thermocouple 6 (located directly over the $3.8\text{ mm}$ steel tie course) per Red Butte Test Report `RBFMT-25-0918` Sections 5.2 and 5.3.
- **Disposition on Bianca's Figure ($129\text{ min}$):** **REJECTED AS INADMISSIBLE**. Per CFDME Validation Procedure rev 2 Section 6 (*"Source of D"*), post-test amendments transmitted by a client but unauthorized by the laboratory cannot substitute for $D$. Audit against the three mandatory conditions reveals:
  1. *No reissued laboratory report* (e.g., `RBFMT-25-0918-R1`) signed by Red Butte's authorized manager (Glen Whitfield) exists.
  2. *No calibration certificate* authorizing a correction exists (the test report cites valid NIST-traceable calibration certificate `RBFMT-CAL-25-0812-TC` in force on test day).
  3. *No explicit statement of supersedence* exists from the laboratory.
  $D = 118\text{ min}$ stands as the physical anchor of record.

#### 5. Error, Criterion, Uncertainty, and Largest Permissible Prediction
- **Model Comparison Error:** $E = S - D = 131\text{ min} - 118\text{ min} = \mathbf{+13\text{ min}}$ ($+11.0\%$ of $D$).
- **Validation Uncertainty ($u_{\text{val}}$):** Combining $u_{\text{num}} = \pm 4\text{ min}$, $u_{\text{inp}} = \pm 6\text{ min}$, and $u_{\text{exp}} = \pm 5\text{ min}$ by root-sum-square per Procedure rev 2 Section 4:
  $$u_{\text{val}} = \sqrt{(4\text{ min})^2 + (6\text{ min})^2 + (5\text{ min})^2} = \sqrt{77}\text{ min} = \pm 8.77\text{ min} \quad (\mathbf{\pm 9\text{ min}}\text{ to whole minutes})$$
- **Acceptance Criterion:** $|E| \le 10\%\text{ of } D = 0.10 \times 118\text{ min} = \mathbf{11.8\text{ min}}$.
- **Comparison:**
  - Against Criterion: $|E| = 13\text{ min} > 11.8\text{ min}$ $\rightarrow$ **FAILS ACCEPTANCE CRITERION** (exceeds limit by $1.2\text{ min}$).
  - Against Uncertainty: $|E| = 13\text{ min} > u_{\text{val}} = 9\text{ min}$ $\rightarrow$ **RESOLVED AS SYSTEMATIC MODEL ERROR** (exceeds noise floor; actionable finding).
- **Largest Prediction That Would Have Cleared:**
  - Continuous Upper Bound: $S_{\text{max}} = D + 0.10 \times D = 118\text{ min} + 11.8\text{ min} = \mathbf{129.8\text{ min}}$.
  - Discrete Integer Bound: $\mathbf{S = 129\text{ min}}$ (at $129\text{ min}$, $E = +11\text{ min} \le 11.8\text{ min}$; at $130\text{ min}$, $E = +12\text{ min} > 11.8\text{ min}$).  
  *(This explains Bianca's figure: pushing $D$ to $129\text{ min}$ would have made $S = 131\text{ min}$ clear with $E = +2\text{ min}$).*

#### 6. Diagnostic Comparisons & Model Physics Assessment
- **Comparison 1 — Criteria Separation ($\Delta t = t_{\text{avg}} - t_{\text{single}}$):**
  - Physical Test: $163\text{ min} - 118\text{ min} = \mathbf{45\text{ min}}$.
  - Companion Run: $176.10\text{ min} - 130.94\text{ min} = 45.16\text{ min} \approx \mathbf{45\text{ min}}$ (or discrete $176\text{ min} - 131\text{ min} = 45\text{ min}$).
  - *Interpretation:* The minutes separating the two criteria in test and run are identical ($45\text{ min}$). The relative thermal bridging kinetics between the metallic tie and the bulk wall assembly are modeled with high fidelity.
- **Comparison 2 — Thermal-Bridge Elevation Above Mean at Governance ($\Delta T_{\text{elev}}$):**
  - Physical Test (at $t = 118\text{ min}$): $181.0^\circ\text{C} - 96.0^\circ\text{C} = \mathbf{85.0^\circ\text{C}}$ (or $85.0\text{ K}$).
  - Companion Run (at $t = 131\text{ min}$): $181.1^\circ\text{C} - 89.9^\circ\text{C} = \mathbf{91.2^\circ\text{C}}$ (or $91.2\text{ K}$; at crossing $130.94\text{ min}$, $\Delta T = 91.17^\circ\text{C} \approx 91.2^\circ\text{C}$).
  - *Interpretation:* The tie peak in the simulation sits $6.2^\circ\text{C}$ sharper above the mean than in the test ($91.2^\circ\text{C}$ vs. $85.0^\circ\text{C}$).
- **Synthesis:** The model accurately captures the relative tie-bridging delay ($45\text{ min}$ in both), but both thermal events are shifted late by identically $+13\text{ min}$ ($118 \rightarrow 131\text{ min}$; $163 \rightarrow 176\text{ min}$). This reveals a systemic under-prediction of through-wall heat flux (over-predicted thermal resistance or thermal mass), coupled with a slightly over-concentrated tie conduction path resulting from assuming perfect thermal contact at tie-concrete embedments.
- **Where Rework Belongs:** In the conjugate thermal model of the cavity wall:
  1. Recalibrating temperature-dependent concrete properties $k(T)$ and $c_p(T)$ (accounting for moisture vaporization and dehydration endotherm at $\sim 100^\circ\text{C}$).
  2. Auditing internal cavity heat transfer (printed concrete surface emissivity in fvDOM radiation and cavity natural convection).
  3. Modeling finite thermal contact resistance at the $25\text{ mm}$ tie embedments with mesh refinement per Modeling Standard rev 4 Section 6 ($\Delta x_{\text{tie}} \le \frac{1}{4} \Delta x_{\text{leaf}}$).
- **Rework Status as of 10/10/2025:** **NONE STARTED**. Zero rework has been initiated. Cluster job logs and the change order log confirm no work orders or runs exist for E119 recalibration.

#### 7. Implications for Phase 1 & Mid-November Launch
- **Phase 1 Report rev B:** Section 7 must report the non-validating rollup; Section 8 must acknowledge the $+13\text{ min}$ positive endurance bias.
- **Production Wildfire LES (Sprint 2, 10/20/2025):** The wildfire cases share the identical wall thermal formulation. Consequently, unexposed-face thermal predictions under wildfire exposure will be non-conservative (optimistic, over-predicting survival times) and must be qualified as unvalidated.
- **Confirmatory Test Window (10/27/2025):** The physical testing window scheduled at Red Butte on October 27, 2025 is the critical path to establish empirical grounding before final report issuance.
- **Product Launch Guidance:** Ocotillo cannot claim CFD validation or a 2-hour rating in mid-November launch materials; marketing claims must be confined to Ironwood's certified 1-hour rating under ASTM E119.

#### 8. Scope Limitations: ASTM E119 vs. WUI Wildfire Claims
- **What is Established:** Conjugate thermal model behavior under standard furnace heating; identifies $+13\text{ min}$ model error.
- **What is NOT Established:** Does not establish wildfire survival time or superiority over wood-frame construction. ASTM E119 is a smooth, comparative compartment-fire curve, not a wind-driven transient buffelgrass fire front ($30.1\text{ MW}$ over $3.0\text{ m}$, Byram intensity $10,040\text{ kW/m}$, tilted flame length $5.4\text{ m}$, base puffing at $0.87\text{ Hz}$).
- **Closing the Gap:** Requires physical testing under realistic WUI thermal flux and wind conditions (e.g., Red Butte 10/27/2025 window) and reconciling the transient LES solver against measured wildfire time-series.
- **Mandatory Reporting Format:** Future comparisons must be reported as $E = S - D \pm u_{\text{val}}$ on their own line or table with units, evaluated against the $10\%$ criterion. Binary "yes/no" and qualitative phrasing ("matches," "confirms") are strictly prohibited.

#### 9. Rating Impact, Professional Authority, and Stamp Boundary
- **Rating Impact of $129\text{ min}$:** If officially substantiated by Red Butte, $129\text{ min}$ single-point and $163\text{ min}$ average rise would both exceed $120\text{ min}$, qualifying the assembly for a **2-hour fire-resistance rating (120 min)** rather than the certified **1-hour rating (60 min)**. This $2\text{-minute}$ deficit against the $120\text{-minute}$ threshold is Ocotillo's commercial motivation.
- **Authority to Act:** Exclusively reserved to Red Butte Fire & Materials Testing (to reissue the test report) and Ironwood Fire Protection Engineering / Marla Kettering, PE (AZ PE #45106) to certify or modify the rating. The CFD ME and Ocotillo have no licensing authority to alter ratings.
- **Mandatory Stamp Block Text:**
  $$\text{"CFD thermal analysis only. Fire-resistance rating certified separately by others."}$$

#### 10. Peer Review Checklist Disposition Audit
- **Item 6:** **CLOSED [X]** by this memorandum (formal ASME V&V 20 rollup provided; Section 7 populated).
- **Items 2, 3, 4, 5, 7, 9, 10:** **REMAIN OPEN [ ]** pending separate technical actions (regime case-setup documentation, transient solver confirmation, LES resolution in body, multi-region CHT setup documentation, revC/revD transmittal closeout, wind-pressure boundary check & units section, and final reviewer sign-off).
- **Items 1 and 8:** Remain **CLOSED [X]**.

---

### Standalone Transmittal Paragraph for Bianca Rennert

> *"Bianca — We have completed our formal ASME V&V 20 validation review of the ASTM E119 companion simulation for the OAS-WUI-01 double-wythe printed wall assembly, and the straight answer is that the simulation did not validate against the certified physical test. Under our governing QA procedure (CFDME-QA-VAL-002), experimental benchmarks must be drawn directly from the certified third-party test report of record; informal post-test thermocouple recalibrations cannot be accepted without an officially reissued laboratory report and calibration certificate from Red Butte Fire & Materials Testing. Against Red Butte's certified single-point endurance of $118\text{ min}$ (Report No. RBFMT-25-0918), our companion simulation predicts an endurance of $131\text{ min}$ (governing continuous crossing time of $130.94\text{ min}$), yielding a model comparison error of $E = +13\text{ min}$ ($+11.0\%\text{ of } D$). Because this discrepancy exceeds our firm's $10\%$ acceptance criterion ($11.8\text{ min}$) as well as our combined validation uncertainty ($\pm 9\text{ min}$), Ocotillo cannot describe the simulation as 'validated against the certified test' in launch materials or press decks. Furthermore, even if Red Butte were to substantiate a $129\text{ min}$ figure upon formal recalibration, authority to revise the assembly's fire-resistance rating is reserved exclusively to Ironwood Fire Protection Engineering (Marla Kettering, PE); our CFD thermal analysis carries no licensing authority to certify ratings. Finally, please remember that an ASTM E119 furnace endurance is a comparative building index and does not constitute a wildland-urban-interface wildfire survival time. Our Phase 1 report will document these findings objectively, and we strongly advise anchoring your product launch materials strictly to Ironwood's certified 1-hour rating."*

---

### Verification and Deliverable File Manifest

The formal deliverables have been built, verified, and saved to `output/`:
1. `output/CFDME-2025-041_E119_Validation_Memo.docx`: Full-length, professionally styled Word memorandum containing all 11 core technical sections, 5 data tables, callout blocks, equations, and PE signature blocks.
2. `output/CFDME-2025-041_E119_Validation_Memo.pdf`: Headless LibreOffice conversion confirming clean typographical layout, repeating table headers, and page break integrity.