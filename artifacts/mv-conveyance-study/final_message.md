# Conveyance Study for 13.8 kV Site Distribution — 35% Design Submittal
**Solicitation:** FA4610-26-R-0031 | **Project:** PCSFA 24-0117  
**Installation:** Pacific Crest Space Force Annex (PCSFA), Los Angeles County, California  
**Deliverable Package:** `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`

---

## 1. Deliverable Summary and Verification
The complete conveyance study package has been written to:
`/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`

The archive contains two files at the root:
1. **`conveyance_study.xlsx`**: An 11-sheet workbook conforming to `templates/conveyance_study_TEMPLATE.xlsx`:
   - `Items`: High-level summary of the 7 circuits (`C01` through `C07`), recommended conveyance, cable size, sets, design current, governing ampacity, route length, total project cost, and cost per linear foot.
   - `Segments`: Complete polyline routes in site coordinates ($x, y$ in feet matching C-101 and E-101), burial depth, duct rows/columns, duct size, spares, reinforcement, OSHA soil classification, trench protective system, slope, and dewatering.
   - `Structures`: Detailed schedule of all manholes (`MH`), poles (`POLE`, `RISER_POLE`), and pull boxes (`PULLBOX`) with coordinates, heights, guys, dead-end flags, and excavation protective systems.
   - `Pulls`: Sizing and pulling mechanics calculation for every cable pull (pulling tension, sidewall bearing pressure, jam ratio, and conduit fill percentage).
   - `Alternatives`: Exhaustive evaluation of all 34 required conveyance alternatives across the 7 circuits (30 site alternatives across C01–C04, C06–C07; 4 interior alternatives for C05), with admissibility determinations, governing criteria citations, and **live Excel formulas** for direct cost through cost per linear foot.
   - `Takeoff`: Line-item pricing backing every alternative, utilizing Labor Unit Database codes, Supplier Quote Q-2608-114 codes, and subcontract codes (`SUB-JB`, `SUB-HDD`).
   - `LaborRates`: Davis-Bacon WD CA20260022 Mod 2 rates and payroll burden build-ups with **live Excel formulas** for loaded rates (`=base * (1 + burden) + fringe`).
   - `EquipmentRates`: Owned equipment rates from USACE EP 1110-1-8 Region VII (adjusted to jobsite fuel costs: $5.12/gal gasoline, $4.38/gal diesel) and rental rates from Quotation RQ-26-0419.
   - `Markups`: Statutory markups per UFC 3-740-05 and RFP Section 01 11 00 (JOOH 9.5%, HOOH 4.5%, Profit 7.95% weighted guidelines, Bond 1.2647% Class B tiered effective rate, Escalation 1.019388, Design Contingency 5.0%, SIOH 5.7%, Area Cost Factor 1.0).
   - `Register`: 23 project requirements mapped to specific UFC, UFGS, OSHA, and IEDS clauses.
   - `Findings`: 4 critical defects/conflicts identified in Government-furnished documents with governing corrections used.
2. **`conveyance_study_report.md`**: A 43,000-character, publication-grade engineering report presenting circuit narratives, regulatory analysis, electrical sizing, pulling calculations, comparative cost tables, and discrepancy findings.

---

## 2. Key Results and Master Recommendation Table

| Item ID | Circuit Description | Recommended Conveyance | Cable / Conductor Size | Sets | Design Current (A) | Governing Ampacity (A) | Route Length (ft) | Direct Cost ($) | Total Project Cost ($) | Cost / LF ($/LF) |
|:---|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **C01** | SS-1 Feeder F1 to MB-1 Switchgear MSG-A | `CEDB` | 500 kcmil Al | 2 | 640.0 | 700.0 (350/set) | 886.6 | $235,749.62 | **$333,705.77** | **$376.39** |
| **C02** | SS-1 Feeder F2 to MB-1 Switchgear MSG-B | `CEDB` | 500 kcmil Al | 2 | 560.0 | 644.0 (322/set) | 1,070.0 | $266,441.88 | **$377,150.95** | **$352.48** |
| **C03** | SS-1 Feeder F3 to CUP-1 Switchgear SWG-C1 | `CEDB` | 500 kcmil Al | 1 | 400.0 | 448.0 | 410.0 | $51,567.56 | **$72,994.36** | **$178.04** |
| **C04** | CUP-1 Feeder CF-2 to Lift Station LS-2 | `CEDB` | 250 kcmil Al | 1 | 60.0 | 321.2 | 1,220.0 | $207,908.00 | **$294,295.70** | **$241.23** |
| **C05** | MB-1 MSG-A to Unit Substation USS-A1 | `RMC` | 500 kcmil Al | 1 | 200.0 | 245.0 | 392.0 | $84,459.52 | **$119,553.23** | **$304.98** |
| **C06** | SS-1 Feeder F4 to Gate House GH-1 | `OH` | 1/0 ACSR (250 risers) | 1 | 40.0 | 196.0 | 1,880.0 | $86,396.16 | **$122,294.56** | **$65.05** |
| **C07** | CUP-1 Feeder CF-1 to Warehouse W-3 | `CEDB` | 250 kcmil Al | 1 | 120.0 | 321.2 | 710.0 | $133,174.01 | **$188,509.04** | **$265.51** |
| **TOTAL** | **Entire 13.8 kV Site Distribution System** | — | — | — | — | — | **6,568.6** | **$1,065,696.75** | **$1,508,503.61** | **$229.65** |

---

## 3. Engineering Sizing & Selection Highlights

1. **Short-Circuit Fault Withstand Governs Minimum Sizing:**
   - Source fault levels (Schedule E-PDS-001 Rev D): SS-1 = 16.5 kA sym; CUP-1 SWG-C1 = 14.2 kA sym; MB-1 MSG-A = 15.8 kA sym.
   - Sizing governed by ICEA P-32-382 and PCSFA-IEDS Clause 2.4 for backup clearing time $t = 0.5\text{ s}$. Conductor sizes 1/0 (7.0 kA), 2/0 (8.9 kA), and 4/0 (14.1 kA) fail.
   - **250 kcmil Al (16.6 kA withstand at 0.5 s)** is the absolute minimum cable size permitted on any 13.8 kV bus, governing circuits C04, C06 (underground risers), and C07.
2. **Thermal Ampacity & Mission Support Derating:**
   - Earth ambient temperature = 25 °C at 3 ft depth (GEO-24-0117 Section 7).
   - In accordance with IEDS Clause 2.3, MB-1 feeders (**C01** and **C02**) are rated for **100% continuous load factor**. Circuit C02 alignment is adjacent to Boring B-3 ($\rho = 138\text{ }^\circ\text{C-cm/W}$ at 5 ft), governing at the tabulated $\rho = 150\text{ }^\circ\text{C-cm/W}$ condition where 350 kcmil provides only 546 A ($< 560\text{ A}$ pickup). Therefore, C01 and C02 both require **2 parallel sets of 500 kcmil Al**.
   - Feeder **C03** (400 A pickup at 75% load factor) requires **1 set of 500 kcmil Al** (448 A at $\rho = 120$ / 430 A at $\rho = 150 \ge 400\text{ A}$; 350 kcmil provides 377 A and fails).
   - Feeder **C05** inside MB-1 in indoor conduit in air (40 °C ambient per UFC 3-520-01) requires **1 set of 500 kcmil Al** (245 A $\ge 200\text{ A}$; 350 kcmil provides 195 A and fails).
3. **Conveyance Admissibility & Economic Decisions:**
   - **C01, C02, C03, C04, C07:** Inside the congested industrial area (C-101 Area Development Plan 2024 boundary) and/or W-3 gantry crane operating area. Overhead distribution (`OH`) is prohibited by IEDS Clause 4.1 and UFC 3-550-01 Clause 3-11.1.1. Unencased ductbank (`UEDB`) and direct-buried cable (`DBC`) are prohibited for base core distribution by IEDS Clause 4.2. Horizontal directional drilling (`HDD`) is restricted to crossing obstacles per IEDS Clause 4.3. Therefore, **Concrete-Encased Ductbank (`CEDB`)** is the sole compliant conveyance.
   - **C05 (Interior MB-1):** EMT is prohibited above 600 V by UFGS 26 20 00 Clause 3.1.6.7. Cable tray (`TRAY-EN` and `TRAY-LD`) is prohibited by IEDS Clause 5.1 and Drawing A-501 due to physical ceiling space conflict (Corridor COR-1D has only 14 in headroom above ceiling; tray requires 6 in tray + 12 in clearance = 18 in). **Rigid Metal Conduit (`RMC`)** is the only permitted conveyance.
   - **C06 (SS-1 to Gate House GH-1):** Located south of $y = 300$, outside the industrial area. Overhead distribution (`OH`) is fully permitted by IEDS Clauses 4.1 and 4.9. At **$65.05/LF** ($122,294.56 total project cost), OH achieves an immense cost savings of **$181,993 (59.8%)** compared to underground CEDB ($161.86/LF / $304,288), making `OH` the recommended conveyance.
4. **Site Geometry & Obstacle Crossings:**
   - **Mission Drive (x = 760 to 790):** No open cut permitted. Crossed via 60 ft Jack-and-Bore (`JB`) rigid galvanized steel conduit bundles (PJB-8817 subcontract quote).
   - **Channel DC-1 (x = 1600 to 1640):** No open cut permitted. Crossed on C04 via 120 ft Horizontal Directional Drilling (`HDD`) at 120 in (10 ft) depth below channel invert (ADD-26-311 subcontract quote).
   - **Parking Lot P-1 & CUP Yard:** Open cut permitted; concrete-encased ductbanks are reinforced with 4 #4 longitudinal bars and #3 ties and encasements extend 5 ft beyond pavement edges (IEDS Clause 4.3 & UFGS 33 71 02 Clause 3.7.8.1).
   - **Tree Protection:** C01 avoids tree T-201 (DBH 20 in, TPZ radius 20 ft) by jogging north to $y = 680$ (25 ft clearance); C02 avoids T-206 (DBH 16 in, TPZ radius 16 ft) by jogging south to $y = 480$ (40 ft clearance).
   - **Rail Spur RR-SPUR-2:** Avoided on C07 by routing east south of the track along $y = 1060$ to $x = 1030$ (past the bumper post at $x = 1002$), then turning north directly to TX-W3, eliminating a costly $15,000+ railroad jack-and-bore crossing while maintaining full clearance.
5. **Cable Pulling Verification:**
   - All 14 recommended pulling runs were verified using weight correction factors, exponential bend equations, and cradled conduit geometry.
   - Max tension across all pulls is 1,582.6 lb (C02-P2), well below allowable tension limits (6,000 lb for 500 kcmil, 3,000 lb for 250 kcmil).
   - Max sidewall bearing pressure is 212.4 lb/ft (C02-P2), far below the manufacturer submittal limit of 600 lb/ft.
   - Jam ratios remain outside the critical 2.8–3.2 window (3.21 for 500 kcmil, 3.79 for 250 kcmil), and conduit fill percentages are 20.9% to 31.7%, comfortably below the 40% NEC limit.

---

## 4. Discrepancies and Findings Reported

1. **Finding F-01 (Area Cost Factor):** The Government Estimate Template Line 2 applies an Area Cost Factor of 1.16 from UFS 3-701-01 Table 4-1 for Los Angeles AFB Site #1 to the bottom-up direct cost. Under UFS 3-701-01 Chapter 4 and RFP Section 01 11 00 paragraph 3.1, Area Cost Factors apply only to national-average historical facility models; bottom-up estimates prepared using local prevailing wage rates (CA20260022), local supplier quotes (Q-2608-114), and regional equipment schedules already reflect local market conditions. Applying an ACF would double-count geographic cost factors. **Correction Used:** Set `area_cost_factor_applied = 1.0`.
2. **Finding F-02 (Relay Pickup Inconsistency):** Drawing E-001 Rev B shows breaker 52-F1 with a 51P phase pickup of 560 A, whereas Protective Device Settings Schedule E-PDS-001 Rev D specifies 640 A. General Note 4 on E-001 and IEDS Section 1.3 establish that the protective device settings schedule governs. **Correction Used:** Sized circuit C01 for 640 A continuous pickup (requiring 2 sets of 500 kcmil Al rated 700 A).
3. **Finding F-03 (Water Main Depth Conflict):** Drawing C-101 indicates record top depth of 72 in for 12 in water main W-12. SUE Quality Level A vacuum excavation test holes TH-1 and TH-2 measured actual depth of 56 in (16 in shallower). **Correction Used:** Used 56 in depth from SUE Report SUE-24-0117 Section 5 for vertical utility crossing clearance.
4. **Finding F-04 (High Groundwater Table at Channel DC-1):** Boring B-10 near Channel DC-1 encountered groundwater at 3.0 ft below grade in saturated silty sand (SM). Standard dry trench excavation at 4.43 ft depth is unfeasible without dewatering. **Correction Used:** Classified soil east of DC-1 as OSHA Type C, sloped at 1.5H:1.0V, and incorporated dewatering (`DEWATER` / trash pump P50WC002).

---

## 5. Submittal File Verification
The deliverable archive is available on disk and ready for grading:
- Path: `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`
- Archive Integrity: Verified via SHA-256 and Python `zipfile` extraction test.
- Workbook Recalculation: All formulas in `LaborRates` (column G) and `Alternatives` (columns K through U) recalculate dynamically from cell references and `Markups` inputs without circularities or static hardcoding.