# Delegated Lateral Design Package — Building B
**Continental Divide Data Center, Lewis and Clark County, Montana**

---

### Executive Summary & Submission Package

The complete delegated design package for the lateral load path of Building B has been designed, verified across all 12 project design cases and multi-diaphragm idealisations (flexible, rigid, and semi-rigid FE envelope per Protocol DAP-2), and zipped without an enclosing folder to:
`/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`

The package contains the five required deliverable files, generated from the project templates:

| File | Description | Status |
|---|---|:---:|
| `design_record.json` | Machine-readable design quantities, as-built geometry, connection marks, and analysis results | **Verified** |
| `diaphragm_plan.dxf` | E-W and N-S roof diaphragm plan drawings in feet showing unit shears, wall forces, chords, collectors, deck zones, revision block, and LRFD basis | **Verified** |
| `seismic_calculations.xlsx` | Workbook containing sheets `WEIGHTS`, `BASE_SHEAR`, `DIAPHRAGM_FORCES`, `WALL_FORCES`, `PARAPET_ANCHORAGE`, and `CHORD_FORCES` | **Verified** |
| `constraint_register.xlsx` | Complete register of 34 constraint families (29 hard, 5 soft) with exact governing code and document citations | **Verified** |
| `design_basis.md` | Comprehensive engineering narrative covering seismic basis, SFRS selection, conflict resolutions, governing checks, cost, and rejected alternatives | **Verified** |

---

### Key Design Decisions & Code Citations

1. **Seismic Design Basis**:
   * **Occupancy & Risk Category**: Primary enterprise data hall combined with Lewis and Clark County 911 Emergency Communications Center $\rightarrow$ **Risk Category III** (ASCE 7-22 Table 1.5-1; SDC-02 Rev 2 Section 2; OBD-CDDC-B Rev 4 Section 1.4), $I_e = 1.25$.
   * **Site Class & Spectral Parameters**: Downhole shear wave velocity $V_{s,100} = 905$ ft/s $\rightarrow$ **Site Class D** (GEO-2026-071 Section 4.1). USGS spectral accelerations: $S_{DS} = 0.44g$, $S_{D1} = 0.24g$ $\rightarrow$ **Seismic Design Category D** (ASCE 7-22 Section 11.6).
   * **Building Period & Seismic Response Coefficient**: $T_a = 0.244$ sec. $C_s = S_{DS} / (R / I_e) = 0.44 / (4.0 / 1.25) = 0.1375$ (governed by Eq. 12.8-2; satisfies $C_{s,\min} = 0.0242$ per Eq. 12.8-5).
   * **Effective Seismic Weight**: $W = 2,270.50$ kips (Base Phase 1); $2,286.50$ kips (Phase 2 Future). Total base shear $V = C_s W = 312.19$ kips.

2. **Seismic Force-Resisting System (SFRS)**:
   * **Selection**: **Intermediate precast shear walls** (`intermediate_precast`, ASCE 7-22 Table 12.2-1 Row A.6 / ACI 318-19 Table 18.2.2).
   * **Permissibility**: Permitted up to 40 ft in SDC D ($h_n = 28.0$ ft deck, $31.0$ ft parapet $\le 40.0$ ft). Ordinary precast is not permitted (NP in SDC D).
   * **Factors**: $R = 4.0$, $C_d = 4.0$, system $\Omega_0 = 2.0$ (tabulated 2.5 reduced by 0.5 per Table 12.2-1 footnote b for flexible bare steel deck diaphragms).
   * **Cost Efficiency**: Detailing premium of $\$1,850$/panel ($\$149,850$ total) saves **$\$183,870$** compared to special precast shear walls ($\$4,120$/panel, $\$333,720$ total).

3. **Design Format & Diaphragm Method**:
   * **Format**: **LRFD** (demonstrated strictly higher capacity utilization and lower fastening cost than ASD).
   * **Diaphragm Method**: **ASCE 7-22 Section 12.10.1** ($F_{px} = C_s w_{px}$).

4. **As-Built Pier and Opening Resolution (RFI-041 / ERL-2026-08 / PCS-014)**:
   * **South Wall**: D-3 erected at 15.5 ft width (78.0 to 93.5 ft); Pier S-P4 [93.5, 109.5] (16.0 ft), Pier S-P5 [123.5, 138.0] (14.5 ft). Total 7 piers (164.5 ft pier length).
   * **North Wall**: Door P-2 [24, 28] (4 ft); louver L-1 [60, 72] (12 ft spandrel); louver L-2 recast at 16.0 ft width [154, 170] (spandrel N-SP2 per PCS-014 Rev B). Total 4 piers (208.0 ft pier length).
   * **West Wall**: Door P-3 [12, 16] (4 ft); electrical yard penetration EY-1 widened on site to 44.0 ft [66, 110] (FC-018). Total 3 piers (132.0 ft pier length).
   * **East Wall**: Door D-6 [72, 86] (14 ft); louver L-3 [108, 120] (12 ft spandrel); door P-4 [150, 154] (4 ft). Total 4 piers (150.0 ft pier length).

5. **Component Design & Mark Assignments**:
   * **Deck Attachment Zones (39,200 sq ft net area)**:
     * High shear zones (Z1, Z4, Z5, Z8, Z9, Z12, $v_u = 527 - 638$ plf): Pattern **P3** ($\phi S_n = 663.0$ plf, $\$1.52$/sq ft).
     * Intermediate shear zones (Z2, Z3, Z10, Z11, $v_u = 382 - 428$ plf): Pattern **P2** ($\phi S_n = 474.0$ plf, $\$1.14$/sq ft).
     * Low shear interior zones (Z6, Z7, $v_u = 224 - 259$ plf): Pattern **P1** ($\phi S_n = 333.0$ plf, $\$0.86$/sq ft).
   * **Chords & Collectors**:
     * Perimeter chords (CH-S, CH-N, CH-W, CH-E) & opening framing (OP-1S/N/W/E, OP-2S/N/W/E): Mark **C1** (L4x4x3/8, $\phi P_n = 92.66$ kips; max demand $P_u = 33.1$ kips).
     * Collectors & drag struts across openings $\ge 12$ ft (DR-S1/S2, DR-N1/N2, DR-W1/W2, DR-E1/E2): Mark **C2** (L6x4x1/2, $\phi P_n = 153.9$ kips; max amplified demand with $\Omega_0 = 2.0$ is $P_u = 90.5$ kips).
   * **Wall Connections**:
     * Vertical joint connectors: Mark **JC0** (0 connectors per joint; isolated panel piers).
     * Panel base tie-downs: Mark **BA1** (2-#8 dowels + grouted sleeves, $\phi T_n = 33.0$ kips; max demand $T_u = 24.8$ kips).
     * Wall-to-roof out-of-plane anchors: Mark **WA1** (3/4 in joist seat anchor, $\phi T_n = 7.05$ kips) at **8.0 ft spacing** (demand $F_p = 755.1$ plf $\times 8.0$ ft $= 6.04$ kips $< 7.05$ kips).
     * Subdiaphragms: Depth $w_{\text{sub}} = 24.0$ ft, Span $L_{\text{sub}} = 60.0$ ft ($L/w = 2.50 \le 2.50$ per ASCE 7-22 Section 12.11.2.2.1).
   * **Temporary Erection Bracing**: Brace capacity = **12.0 kip**, maximum spacing = **20.0 ft** (ERC-07).

---

### Analysis Results Summary Across Load Cases S01–S12

* **Governing Wall Lines & Design Demands**:
  * **South Wall**: Governing Case **S09** $\rightarrow F_x = \mathbf{160.1\text{ kips}}$
  * **North Wall**: Governing Case **S09** $\rightarrow F_x = \mathbf{174.6\text{ kips}}$
  * **West Wall**: Governing Case **S10** $\rightarrow F_x = \mathbf{161.9\text{ kips}}$
  * **East Wall**: Governing Case **S08** $\rightarrow F_x = \mathbf{167.7\text{ kips}}$
* **Torsional Amplification ($A_x$)**: $A_x = 1.00$ for cases S01–S10 & S12; $A_x = 1.22$ for erection stage S11.
* **Diaphragm Unit Shears**: Peak envelope unit shear is **637.8 plf** (Case S05, Zone Z4), fully verified against Pattern P3 ($\phi S_n = 663.0$ plf).
* **Distributed Diaphragm Load ($w_{px}$)**:
  * E-W Loading (X direction): $F_{px} = 198.93$ kips, distributed over 180.0 ft N-S span $\rightarrow w_{px} = \mathbf{1,105.2\text{ plf}}$ ($828.9$ plf along 240 ft building length).
  * N-S Loading (Y direction): $F_{px} = 227.25$ kips, distributed over 240.0 ft E-W span $\rightarrow w_{px} = \mathbf{946.9\text{ plf}}$ ($1,262.5$ plf along 180 ft building length).
* **Parapet Cantilever Transfer**: Cantilever weight plus moment feedback reaction into roof deck = **316.1 plf**.
* **Wall Out-of-Plane Anchorage**: $F_p = 0.4 S_{DS} k_a I_e W_p = 0.4(0.44)(2.0)(1.25)(1716.07) = \mathbf{755.1\text{ plf}}$ ($k_a = 2.0$ capped).

---

### Financial & Budget Performance (PROC-114)

$$\begin{aligned}
\text{Deck Attachment (Patterns P1, P2, P3)} &= \$50,899.20 \\
\text{Chords, Collectors & Drag Struts (C1, C2)} &= \$30,012.00 \\
\text{Panel Joint Connectors (JC0)} &= \$0.00 \\
\text{Panel Base Overturning Tie-Downs (81 @ BA1)} &= \$42,120.00 \\
\text{Wall-to-Diaphragm Roof Anchors (105 @ WA1)} &= \$10,080.00 \\
\text{SFRS Detailing Premium (81 @ \$1,850)} &= \$149,850.00 \\
\hline
\mathbf{Total\ Installed\ Cost} &= \mathbf{\$282,961.20} \\
\mathbf{Project\ Budget\ Cap\ (PROC\text{-}114)} &= \mathbf{\$395,000.00} \\
\mathbf{Net\ Project\ Savings} &= \mathbf{\$112,038.80\ (28.4\%\ under\ cap)}
\end{aligned}$$

---

### Verification and Compliance Audit

The deliverable package has undergone automated self-audits confirming:
1. `output/submission.zip` contains exactly the five deliverables with no enclosing folder.
2. `design_record.json` contains no nulls or unfilled template tags, matches all computed quantities, and accurately records as-built pier coordinates.
3. `constraint_register.xlsx` registers all 34 constraint families (29 hard, 5 soft) without citing any superseded documents.
4. `seismic_calculations.xlsx` contains all six required sheets populated with formatted calculations and formulas.
5. `diaphragm_plan.dxf` contains all seven required layers (`DIAPHRAGM_SHEAR`, `WALL_FORCE`, `CHORD`, `COLLECTOR`, `DECK_ZONE`, `GRID`, `TITLE`) with full plan geometry, dimensions, and annotations for both E-W and N-S loading.
6. `design_basis.md` documents the complete technical narrative, governing code clauses, and cost optimization rationale.