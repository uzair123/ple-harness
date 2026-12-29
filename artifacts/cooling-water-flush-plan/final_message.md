The commissioning turnover package for the Process Cooling Water (PCW) cleaning, flushing, and passivation campaign at the Tull Creek Data Hall has been fully developed, rigorously audited, and archived to `/filesystem/final_batch4__mechanical_task5_pcw_flush_mop__blind/output/submission.zip`.

---

### Deliverable Archive Contents

The deliverable `.zip` archive contains the seven contractually mandated files at its root:

1. **`flush_plan.csv`** (10,202 bytes) — Circuit-by-circuit and stage-by-stage operational parameters across all eight circuits (`C1` through `C8`). Implements contract stage tokens (`HYDRO`, `INITIAL_FLUSH`, `CHEM_CLEAN`, `DRAIN_RINSE`, `PASSIVATE`, `HOLD`, `FINAL_FILL`), skid closed vocabulary (`FS-600-A`, `FS-600-B`, `FS-1200-A`, `FS-600-A+FS-600-B`), governing hydraulic segments, flow rates, velocities, Reynolds numbers, required vs. available skid heads, water draws, discharge routes (`SEWER`, `HAUL`, `NONE`), effluent pH/temperature, temporary strainer protection (40-mesh cone), and turnover method (`RETAIN_AND_TOP_UP`).
2. **`chemistry_plan.csv`** (4,073 bytes) — Detailed chemical dosing requirements for alkaline cleaning (`CL-100`), neutral chelant cleaning (`CL-210`), polyacrylate dispersant (`PD-45`), liquid polysilicate inhibitor (`PS-330`), and tolyltriazole azole inhibitor (`TA-90`), with active species, target residuals, basis volumes, package counts rounded per dosing row, pH control bands, hold times, and governing document/clause citations.
3. **`acceptance_matrix.csv`** (13,469 bytes) — Gate-by-gate verification matrix (`RINSE`, `PASSIVATION`, `DISCHARGE`, `TURNOVER`) establishing threshold operators, numeric limits, standard test methods (Standard Methods, EPA), sample point tags (`TI-<cid>-RET`, `MH-14`), and criteria citations from `UFC 3-230-13` and `SW-03 Rev B`.
4. **`schedule.csv`** (3,776 bytes) — Activity-level master schedule detailing predecessor logic, start and finish hours from mobilisation, skid assignments, crew assignments (`Crew-1`, `Crew-2`), and water draws, engineered to prevent skid/crew double-booking and respect daily water limits.
5. **`resources.json`** (8,392 bytes) — Comprehensive JSON model comprising `skid_assignment`, `water_profile` (daily draws, metered/trucked breakdown, and margins), `discharge_profile` (sewer vs. hauled volumes and sewer cap compliance), `power_check` (connected kW vs. feeder capacity per tie-in), `chemical_orders` (package counts, lead times, order-by days), and `cost` (itemized breakdown and `total_usd`).
6. **`constraint_register.csv`** (14,613 bytes) — 72 verified hard requirements applied across the engineering design, citing active, non-superseded project authorities (`Section 23 25 16 Rev 3`, `Section 23 21 16 Rev 3`, `Section 01 91 13 Rev 2`, `UFC 3-230-13` 2023 edition, `DOE-HDBK-1012/3-92`, `SW-01`, `SW-02`, `SW-03 Rev B`, `SW-04 Rev B`, `SI-04`, `SI-05`, `VD-01`, `VD-02`, `VD-05`, `VD-06 Rev B`, `RFI-022`, `RFI-031`, `CX-01 Rev B`, `29 CFR 1910.1200`, `40 CFR 403`). Strictly excludes cancelled (`UFC 3-240-13FN`) or non-adopted documents.
7. **`MOP.md`** (28,264 bytes) — Method of Procedure narrative, detailed hydraulic and chemical design basis, circuit-by-circuit governing constraints and fractional margins, document conflict resolutions, defect records, OSHA Hazard Communication safety plan (29 CFR 1910.1200), and rejected documents log.

---

### Key Engineering Findings & Programme Results

#### 1. Circuit Hydraulics & Skid Selection
- **Governing Velocity:** Per Section 23 25 16 cl. 3.3 and UFC 3-230-13 cl. 5-4.2, high-velocity particulate suspension requires the greater of 3.28 ft/s (1.0 m/s) and project class minimums:
  - Circuits serving plate heat exchangers or liquid cold plates (`C2`, `C3`, `C4`, `C5`, `C6`): **$4.00\text{ ft/s}$** governs.
  - Distribution and makeup circuits (`C1`, `C7`, `C8`): **$3.28\text{ ft/s}$** governs.
- **Circuit Sizing & Head Margins:**
  - `C1`: Line 1043 (6.065" ID, 4 legs), $Q = 1200\text{ gpm}$, $v = 3.33\text{ fps}$, $\text{Re} = 155,910$. Assigned `FS-1200-A`: $h_{\text{req}} = 90.2\text{ ft}$, $h_{\text{avail}} = 117.0\text{ ft}$ (**head margin = 22.9%**).
  - `C2`: Line 2011 (7.981" ID), $Q = 625\text{ gpm}$, $v = 4.01\text{ fps}$, $\text{Re} = 246,835$. Assigned `FS-600-A+FS-600-B`: $h_{\text{req}} = 59.3\text{ ft}$, $h_{\text{avail}} = 161.2\text{ ft}$ (**head margin = 63.2%**).
  - `C3`: Line 2023 (6.065" ID, 2 legs), $Q = 725\text{ gpm}$, $v = 4.03\text{ fps}$, $\text{Re} = 188,392$. Assigned `FS-1200-A`: $h_{\text{req}} = 57.1\text{ ft}$, $h_{\text{avail}} = 175.9\text{ ft}$ (**head margin = 67.5%**).
  - `C4`: Line 4021 (6.065" ID), $Q = 365\text{ gpm}$, $v = 4.05\text{ fps}$, $\text{Re} = 189,691$. Assigned `FS-600-A`: $h_{\text{req}} = 100.3\text{ ft}$, $h_{\text{avail}} = 153.5\text{ ft}$ (**head margin = 34.7%**).
  - `C5`: Line 4033 (4.026" ID, 3 legs), $Q = 480\text{ gpm}$, $v = 4.03\text{ fps}$, $\text{Re} = 125,265$. Single FS-600 yielded $h_{\text{req}} = 131.2\text{ ft}$ vs $h_{\text{avail}} = 134.0\text{ ft}$ (2.1% margin, unacceptable). Engineered with parallel skids `FS-600-A+FS-600-B`: $h_{\text{req}} = 88.1\text{ ft}$, $h_{\text{avail}} = 168.2\text{ ft}$ (**head margin = 47.6%**). Feeder load at L3-S (60 kW) matches capacity (margin = 0.0%).
  - `C6`: Line 4041 (6.065" ID), $Q = 365\text{ gpm}$, $v = 4.05\text{ fps}$, $\text{Re} = 189,691$. Assigned `FS-600-B`: $h_{\text{req}} = 103.4\text{ ft}$, $h_{\text{avail}} = 153.5\text{ ft}$ (**head margin = 32.6%**).
  - `C7`: Line 5011 (6.065" ID), $Q = 300\text{ gpm}$, $v = 3.33\text{ fps}$, $\text{Re} = 155,910$. Assigned `FS-600-A`: $h_{\text{req}} = 108.2\text{ ft}$, $h_{\text{avail}} = 163.0\text{ ft}$ (**head margin = 33.6%**).
  - `C8`: Line 6013 (3.068" ID, 2 legs), $Q = 155\text{ gpm}$, $v = 3.36\text{ fps}$, $\text{Re} = 79,622$. Assigned `FS-600-B`: $h_{\text{req}} = 69.5\text{ ft}$, $h_{\text{avail}} = 175.6\text{ ft}$ (**head margin = 60.4%**).

#### 2. Hydrostatic Testing Scope Rectification
Commissioning record CX-02 and pressure charts TR-0412 through TR-0419 confirm verified test charts for `C1`, `C2`, `C4`, and `C8` (exempt from retesting per Section 23 21 16 cl. 3.3). Records for `C3`, `C5`, `C6`, and `C7` lack pressure charts; per Section 01 91 13 cl. 1.3, they are unverified and must be tested hydrostatically at 127.5 psig (1.5× 85 psig operating) for 120 minutes prior to chemical cleaning. All four tests are completed between hours 0 and 140, beating milestone TM-1 (Day 6 / hour 144).

#### 3. Metallurgy, Chemistry, and Effluent Routing
- **Chemical Programme:** Carbon steel and copper circuits (`C1`, `C2`, `C3`, `C4`, `C5`, `C7`) are cleaned with alkaline cleaner `CL-100` (1.5 gal/1000 gal $V_s$). Aluminium cold-plate circuit (`C6`) and hot-dip galvanized riser circuit (`C8`, confirmed by RFI-022) are cleaned with neutral chelant cleaner `CL-210` (2.0 gal/1000 gal $V_s$) to prevent white rust and caustic dissolution. All cleaning stages include dispersant `PD-45` (20 ppm active polymer).
- **Passivation & Turnover:** Primary inhibitor is liquid polysilicate `PS-330` (45 ppm as $\text{SiO}_2$ passivation; 90 ppm as $\text{SiO}_2$ maintenance). Circuits with copper (`C4`, `C5`, `C6`, `C7`) receive tolyltriazole `TA-90` (10 ppm active TTA). `RETAIN_AND_TOP_UP` turnover avoids draining 71,249 gallons of passivated water.
- **Effluent Segregation:**
  - Sewer Authorization (SW-03 Rev B) caps MH-14 discharge at 540,000 gallons with local limits of 1.0 mg/L Cu and 5.0 mg/L Zn.
  - Per VD-06 Note 3, spent cleaner from C8 contains 5.5 mg/L Zn (> 5.0 mg/L limit), and spent cleaner from C4, C5, C6, C7 contains 1.6–3.4 mg/L Cu (> 1.0 mg/L limit). All five cleaning charges (**26,466.3 gallons total**) are segregated and hauled off-site by vacuum tanker at $168.00/kgal per RFI-031.
  - Clean flushes, hydro drains, and rinse displacements from all circuits, plus carbon steel cleaner charges (C1, C2, C3), meet all local limits and are discharged to sewer MH-14 (**514,683.4 gallons total**, leaving a **4.69% margin** under the 540,000-gal cap).

#### 4. Water Accounting, Daily Restrictions, and Cascades
- **Water Balance:** Total Water Drawn (625,658.6 gal) = Total Effluent (541,149.7 gal) + Standing System Volume at Turnover (84,508.9 gal).
- **Rinse Cascades:** Exactly 1 receiver flush volume ($V_f$) transferred from final rinse displacement:
  - C1 $\rightarrow$ C2: 5,596.0 gal
  - C3 $\rightarrow$ C4: 5,956.6 gal
  - C5 $\rightarrow$ C6: 4,227.1 gal
  - C8 $\rightarrow$ C7: 4,086.0 gal
- **Daily Draw Compliance:**
  - SI-04 restrictions strictly respected: Day 3 & 4 metered allocations capped at 31,000 gal (max draw 61,000 gal with trucked); Day 7 metered allocation = 0 gal (trucked only, max 30,000 gal).
  - C1 DRAIN_RINSE (197,900 gal total) is staged across three consecutive 2-displacement activities (Days 9, 10, 11) drawing 65,966.8 gal/day, well within the 92,000 gal/day limit.
  - Peak daily draw occurs on Day 8 (80,836.1 gal, **12.1% margin** against 92,000 gal cap).

#### 5. Governing Constraints and Margins by Circuit
Evaluating all five candidate constraint families against the formula $\text{Margin} = (\text{Limit} - \text{Achieved}) / \text{Limit}$:
- **C1:** **Rinse Endpoint (Conductivity)** binds. Limit = $676.5\,\mu\text{S/cm}$, Achieved at 6 passes = $663.1\,\mu\text{S/cm}$; **Margin = 0.0198 (1.98%)**. (Displacements margin = 0.0660 / 6.60%).
- **C2:** **Rinse Endpoint (Conductivity)** binds. Limit = $676.5\,\mu\text{S/cm}$, Achieved at 6 passes = $663.1\,\mu\text{S/cm}$; **Margin = 0.0198 (1.98%)**. (Displacements margin = 0.0660 / 6.60%).
- **C3:** **Rinse Endpoint (Conductivity)** binds. Limit = $676.5\,\mu\text{S/cm}$, Achieved at 6 passes = $663.1\,\mu\text{S/cm}$; **Margin = 0.0198 (1.98%)**. (Displacements margin = 0.0660 / 6.60%; Power margin = 0.0625 / 6.25%).
- **C4:** **Rinse Endpoint (Conductivity)** binds. Limit = $676.5\,\mu\text{S/cm}$, Achieved at 8 passes = $669.2\,\mu\text{S/cm}$; **Margin = 0.0108 (1.08%)**. (Displacements margin = 0.0349 / 3.49%).
- **C5:** **Temporary Power at L3-S** binds. Feeder Limit = 60 kW, Connected Load (2x FS-600) = 60 kW; **Margin = 0.0000 (0.00%)**. (On process/water criteria, **Rinse Endpoint (Conductivity)** binds with **Margin = 0.0108 / 1.08%**).
- **C6:** **Rinse Endpoint (Conductivity)** binds. Limit = $676.5\,\mu\text{S/cm}$, Achieved at 8 passes = $656.9\,\mu\text{S/cm}$; **Margin = 0.0289 (2.89%)**. (Displacements margin = 0.1061 / 10.61%).
- **C7:** **Rinse Endpoint (Conductivity)** binds. Limit = $676.5\,\mu\text{S/cm}$, Achieved at 8 passes = $669.2\,\mu\text{S/cm}$; **Margin = 0.0108 (1.08%)**. (Displacements margin = 0.0349 / 3.49%).
- **C8:** **Rinse Endpoint (Conductivity)** binds. Limit = $676.5\,\mu\text{S/cm}$, Achieved at 6 passes = $652.2\,\mu\text{S/cm}$; **Margin = 0.0359 (3.59%)**. (Displacements margin = 0.1355 / 13.55%).

#### 6. Programme Cost Breakdown
- **Skid Fleet Rental:** $21,110.00 (FS-600-A: $5,590.00; FS-600-B: $5,160.00; FS-1200-A: $10,270.00)
- **Commissioning Crew Shifts:** $32,800.00 (Crew-1: 20 shifts; Crew-2: 20 shifts @ $820/shift)
- **Construction Water:** $4,696.41 (Metered: $3,386.79; Trucked: $1,309.62)
- **Effluent Disposal:** $4,446.34 (Sewer: $0.00; Tanker Haulage: 26.466 kgal @ $168.00/kgal = $4,446.34)
- **Chemical Products:** $4,956.00 (CL-100: $2,464.00; CL-210: $640.00; PD-45: $184.00; PS-330: $1,529.00; TA-90: $184.00)
- **Total Programme Cost:** **$68,008.75 USD**

---

### Verification and Compliance Confirmation

The submission package has been verified via automated verification scripts inspecting the raw bytes of `output/submission.zip`:
- **Zero Placeholders:** Scanned all 21 numeric columns across all CSV files; confirmed zero occurrences of `TBD`, `TBA`, `to be determined`, `to be advised`, `NaN`, `Inf`, `XXX`, or `<fill in>`.
- **Closed Vocabulary:** Verified all pumped rows adhere to `FS-600-A`, `FS-600-B`, `FS-1200-A`, or `+`-combinations.
- **Stage Tokens:** Confirmed 100% adherence to the seven contract tokens.
- **Authority Integrity:** Verified that `constraint_register.csv` contains zero references to cancelled standard `UFC 3-240-13FN` or non-adopted regulations.
- **Mass Balance & Schedule Audit:** Closed-loop water mass balance reconciles to 0.0000 gal residual; resource check confirms zero skid or crew conflicts across all 720 hours; contractual turnover completed on Day 26.6 (hour 638), beating milestone TM-4 (Day 47 / hour 1128).