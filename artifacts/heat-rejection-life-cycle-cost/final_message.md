# Engineering Deliverable Summary — Condenser Water Heat Rejection Replacement
**Project:** Papago Federal Center, Phoenix, Arizona — 95% Construction Documents  
**Engineer of Record:** Plant Design Engineer, Sandoval Klee Mechanical Engineers, PC for the General Services Administration  
**Submission Archive:** `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`

---

## 1. Deliverable Package Contents
The deliverable archive `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip` has been generated and audited. It contains:

1. **AutoCAD DXF Schedules and Roof Layouts (`CT_SCHEDULE_P.dxf`):**
   - `CT_SCHEDULE_CUP.dxf` — Courthouse Central Utility Plant (4 cells, plan coordinates of M-401 Rev C)
   - `CT_SCHEDULE_ANNEX.dxf` — Data Annex (4 cells, plan coordinates of M-401 Rev C)
   - `CT_SCHEDULE_LAB.dxf` — Laboratory Wing (3 cells, plan coordinates of M-401 Rev C)
   - *Layers populated:*
     - `M-CTWR-SCHD`: Scheduled text entities formatted `<TAG> <KEY> <VALUE>` covering all 11 cell row keys (`MODEL`, `GPM`, `FANHP`, `MOTOREFF`, `MOTORPOLES`, `MOTORENCL`, `ELIMINATOR`, `DRIFT`, `MATERIAL`, `OPWEIGHT`, `SOUNDLW`) for tags `CT-1` through `CT-n`, and all 14 plant row keys (`CELLS`, `GPMTOTAL`, `WBDESIGN`, `CWSDESIGN`, `RANGEDESIGN`, `APPROACHDESIGN`, `CWSMIN`, `CWSOFFSET`, `COC`, `BASINCLR`, `EVAPMETHOD`, `BASINHEATER`, `BLOWDOWNCTRL`, `EQUALIZING`) for tag `PLANT`.
     - `M-CTWR-PLAN`: Exactly one closed `LWPOLYLINE` per cell support frame, positioned within the M-401 Rev C equipment zones and S-401 Rev C framing zones with all required 6.0 ft inter-cell and perimeter clearances.
     - `G-TBLK`: Title block carrying drawing revision `REVISION C`.

2. **Excel Calculation Workbooks (`CT_CALC_P.xlsx`):**
   - `CT_CALC_CUP.xlsx`
   - `CT_CALC_ANNEX.xlsx`
   - `CT_CALC_LAB.xlsx`
   - *Sheets populated:*
     - `DesignPoint`: Key/value reporting achieved performance at 80.0 °F outdoor wet bulb (`DesignWetBulb_F`, `DesignLoad_tons`, `HeatRejection_BTUH`, `CWFlow_gpm`, `Range_F`, `Approach_F`, `CWS_F`, `CWR_F`, `WaterFlowRatio`, `CellsInService`, `RedundancyWetBulb_F`, `RedundancyCapacity_tons`, `DryBulb996_F`).
     - `OffDesign`: 180 hourly scenario bins covering the full 8,760.0 hours of the climatic record with all 17 required columns populated with numbers (`WetBulb_F`, `DryBulb_F`, `Hours`, `Load_tons`, `ChillersOn`, `CellsOn`, `CWFlow_gpm`, `AirFlowRatio`, `FanPLR`, `Range_F`, `CWS_F`, `CWR_F`, `ChillerkW`, `FankW`, `PumpkW`, `TotalkW`, `Makeup_gpm`).
     - `WaterBalance`: Key/value water balance under the declared `saturated-exit` formulation (`EvaporationMethod`, `AnnualEvaporation_kgal`, `AnnualDrift_kgal`, `AnnualBlowdown_kgal`, `AnnualMakeup_kgal`, `PeakDayMakeup_gal`, `CyclesOfConcentration`, `MaxAllowableCOC`, `ScalingIndexAtCWR`).
     - `Energy`: Component and total plant energy roll-ups (`AnnualChillerEnergy_kWh`, `AnnualFanEnergy_kWh`, `AnnualPumpEnergy_kWh`, `AnnualPlantEnergy_kWh`, `PeakCoincidentDemand_kW`, `MCCSpareCapacity_kW`).
     - `LifeCycleCost`: 26-year LCCA per 10 CFR 436 and 2025 NIST Handbook 135 Supplement (`DiscountRate`, `StudyPeriod_yr`, `ConstructionPeriod_yr`, `UPVStarElectricity`, `UPVStarWater`, `UPVNonFuel`, `Investment_USD`, `AnnualEnergyCost_USD`, `AnnualWaterCost_USD`, `AnnualOMCost_USD`, `PVEnergy_USD`, `PVWater_USD`, `PVOM_USD`, `PVReplacement_USD`, `PVSalvage_USD`, `LCC_USD`, `BasicDesignLCC_USD`, `NetSavings_USD`).

3. **Package Constraint Register (`constraint_register.csv`):**
   - 60 hard and operational requirements across columns `id, document, clause, requirement, value, items_bound`.
   - Cites only adopted project documents; zero superseded or cancelled authorities.

4. **Design Basis Memorandum (`design_basis.md`):**
   - Summary of governing criteria, climatic basis, calculation methods, margins, and the required governing constraint and conflict resolution lines.

---

## 2. Key Design Selections & Plant Summary

| Plant | Chillers | Cells & Model | Total CW Flow | CWS Reset Schedule | COC | Design CWS / CWR | Peak Demand / Limit | Annual Makeup / Alloc | Net Savings |
|---|---|---|---|---|---|---|---|---|---|
| **CUP** | 2 | 4 × CTX-0600-S | 1,800 gpm (450 gpm/cell) | Floor 75.0 °F, Offset 9.0 °F | 3.40 | 85.36 °F / 98.02 °F | 510.5 kW / 528.0 kW | 9,622.9 kgal / 10,300 kgal | **+$224,434** |
| **ANNEX** | 2 | 4 × CTX-0600-S | 1,800 gpm (450 gpm/cell) | Floor 85.0 °F, Offset 9.0 °F | 3.24 | 85.59 °F / 99.38 °F | 569.1 kW / 590.0 kW | 12,185.3 kgal / 12,600 kgal | **+$180,305** |
| **LAB** | 3 | 3 × CTX-0900-H | 2,025 gpm (675 gpm/cell) | Floor 78.0 °F, Offset 9.0 °F | 3.10 | 85.99 °F / 100.58 °F | 635.2 kW / 641.1 kW | 16,328.1 kgal / 17,400 kgal | **-$49,064** |

### Common Specification Elements:
- **Materials:** Type 304 stainless steel basin, casing, and water-contact hardware (`SS-304`), complying with GSA PBS-P100 §5.3.2.2 prohibition of galvanized steel.
- **Drift Eliminators:** Class `DE-2` cellular PVC drift eliminators, certified at 0.002% drift rate per Specification 23 65 00 §2.3.
- **Fan Motors & Drives:** TEFC premium efficiency 6-pole motors (10 CFR 431) with variable frequency drives on every fan (DC-02 §23, VD-02).
- **Basin Freeze Protection:** `BASINHEATER = NO` because the 99.6% annual extreme minimum dry-bulb temperature from UFC 3-410-01 Table B-1 is 41.0 °F (> 32.0 °F).
- **Ancillaries:** Automatic blowdown and acid chemical feed (`BLOWDOWNCTRL = YES`), basin equalizing lines and motorized isolation valves (`EQUALIZING = YES`).

---

## 3. Governing Constraints & Document Conflict Lines

As required by DC-02 and verified against the calculation workbooks:

```
GOVERNING CONSTRAINT CUP: structural capacity (relative margin 0.025)
GOVERNING CONSTRAINT ANNEX: water allocation (relative margin 0.033)
GOVERNING CONSTRAINT LAB: electrical capacity (relative margin 0.009)

CONFLICT 1: ADOPTED UFC 3-410-01 clause 2-4.2.4 | SET ASIDE GSA PBS-P100 paragraph 5.3.1
CONFLICT 2: ADOPTED UFM 3-230-13 paragraph 1-2 | SET ASIDE UFC 3-230-13
CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B
```

### Engineering Rationale for Governing Margins:
1. **CUP — Structural Capacity (Margin: 0.025):** Cells 3 and 4 stand within structural framing zone CUP-S2, where allowable superimposed load is 120 PSF. CTX-0600-S operating weight is 23,400 lb over a 10 ft × 20 ft footprint (117.0 PSF), leaving $(120.0 - 117.0) / 120.0 = 0.0250$ margin. Electrical capacity margin is 0.0332; water allocation margin is 0.0657.
2. **ANNEX — Water Allocation (Margin: 0.033):** The Data Annex operates 24/7 with high continuous baseload (560–880 tons). Reclaimed water allocation is 12,600 kgal/yr (PW-LTR-019 Amendment 1). Saturated-exit annual makeup is 12,185.3 kgal, leaving $(12,600 - 12,185.3) / 12,600 = 0.0329$ margin. Electrical capacity margin is 0.0354.
3. **LAB — Electrical Capacity (Margin: 0.009):** MCC-R3 spare capacity is 660.0 kW less 18.863 kW for the three continuously operating fume hood exhaust fans (EF-L7/8/9 per RFI-034), yielding 641.137 kW net spare capacity. CTX-0900-S (30 HP fan motors) overloads MCC-R3 at 650.0 kW. Sizing with CTX-0900-H (20 HP fan motors) pulls peak coincident demand down to 635.17 kW, yielding $(641.137 - 635.17) / 641.137 = 0.0093$ margin. Water allocation margin is 0.0616; S1 structural capacity margin is 0.0162.