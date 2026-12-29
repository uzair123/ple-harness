# Device Takeoff and Priced Bill of Materials for Data Hall 1 (`ec_0205_d100`)
**Meridian Data Center — Phase 1, Data Hall 1**

---

### Deliverable Summary

The final submission package has been generated, internally verified, and packaged into:
`/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`

The zip archive contains exactly the five required deliverable files:
1. `takeoff.csv`: Device takeoff reporting exact counts for all 17 scheduled device types from the `E-001` legend.
2. `locations.csv`: Location matrix aggregated by structural grid bay per type mark per drawing sheet, with exact environmental and mounting condition assignments.
3. `bom.csv`: Priced bill of materials containing 59 attribution rows (priced work requirements) and 27 purchase rows (procurement quantities incorporating the 5% Owner's spare stock and whole-carton rounding).
4. `register.csv`: Compliance register with all 23 criteria manual clauses (E-01 through E-22, including 14 HARD clauses), citing governing documents, values, and satisfaction methods.
5. `basis.md`: Narrative documenting counting conventions, sheet-by-sheet census, governing addenda (`ADD-02`), unresolved symbols, condition splits, permitted specification assemblies, and basket reconciliation.

---

### Key Takeoff & Pricing Results

- **Total Scheduled Devices:** **210** across 17 symbol types
- **Priced Basket Total (Sum of Attribution Extended Prices):** **$16,327.51**

#### Scheduled Device Takeoff (`takeoff.csv`):
| Type Mark | Description | Quantity |
|:---|:---|---:|
| `R1` | RECEPTACLE, DUPLEX, 20 A, 125 V, WALL-MOUNTED | 43 |
| `R2` | RECEPTACLE, QUADRAPLEX, 20 A, 125 V, WALL-MOUNTED | 8 |
| `R3` | RECEPTACLE, DUPLEX, GROUND-FAULT CIRCUIT INTERRUPTER, 20 A | 8 |
| `R4` | RECEPTACLE, DUPLEX, ISOLATED GROUND, 20 A, 125 V | 5 |
| `R5` | RECEPTACLE, DUPLEX, WEATHER-RESISTANT, WITH EXTRA-DUTY WHILE-IN-USE COVER | 20 |
| `R6` | RECEPTACLE, DUPLEX, EMERGENCY BRANCH, 20 A, 125 V | 4 |
| `R7` | BOX, OUTLET, FLOOR, TWO-GANG, IN ACCESS FLOOR | 6 |
| `R8` | RECEPTACLE, SINGLE, 50 A, 250 V, WALL-MOUNTED | 0 |
| `J1` | BOX, JUNCTION, 100 MM SQUARE, CONCEALED | 27 |
| `P1` | BOX, PULL, 300 X 300 X 150 MM, SURFACE | 7 |
| `F1` | APPLIANCE, NOTIFICATION, VISIBLE, WALL-MOUNTED | 12 |
| `F2` | APPLIANCE, NOTIFICATION, AUDIBLE-VISIBLE, WALL-MOUNTED | 4 |
| `F3` | STATION, MANUAL, FIRE ALARM, WALL-MOUNTED | 3 |
| `F4` | DETECTOR, SMOKE, PHOTOELECTRIC, CEILING-MOUNTED | 6 |
| `F5` | DETECTOR, SMOKE, PHOTOELECTRIC, IN ACCESS FLOOR | 30 |
| `F6` | DETECTOR, SMOKE, PROJECTED BEAM, WALL-MOUNTED | 0 |
| `D1` | DETECTOR, SMOKE, DUCT, FURNISHED UNDER DIVISION 23 | 27 |
| **TOTAL** | **All Scheduled Device Types** | **210** |

---

### Key Governing Conventions & Conditions

1. **Governing Addendum (`ADD-02` dated 2026-08-07):**
   Postdates Revision 2 of sheet `E-201` (2026-07-27) and governs Bay A1: deletes 3 duplex receptacles (`R1`) serving withdrawn cabinet positions, adds 2 quadraplex receptacles (`R2`), and retains 1 emergency receptacle (`R6`).
2. **Keyed Notes Geometry Census:**
   - *Keynote <1>:* 8 visible appliances (`F1`) placed 1 per exterior column bay along North (D1–D4) and South (A1–A4) walls (`DRY-MASONRY`).
   - *Keynote <2>:* 20 weather-resistant GFCI receptacles (`R5`), including 4 in the Entry Vestibule (`DAMP`), 4 at perimeter CRAH condensate aprons (`DAMP`), and 12 at in-row CRAHs across equipment rows (`DRY-STUD`).
   - *Keynote <3>:* 6 dual-service floor boxes (`R7`) in access floor, 1 per PDU (PDU-01 through PDU-06 on `A-601`).
   - *Keynote <4>:* 4 visible appliances (`F1`) at exit doors: D-01 and D-02 in 2-hour partitions (`RATED-2HR`); D-04 and D-05 in drywall partitions (`DRY-STUD`).
3. **Unscheduled Drawing Symbols (Clauses E-04 / E-04b):**
   Unscheduled square symbols enclosing diagonal diamonds observed on `E-232` Detail 9 (Bay B4) and `E-233` Detail 13 (Bay C4) are not in the `E-001` legend; carried with quantity 0 and fully documented in `basis.md`.
4. **While-In-Use Covers:**
   Catalogue carries no while-in-use hood (`PLT-1G-WP`); per contract instructions, noted in `basis.md` with no line carried in the BOM.
5. **Procurement & Price Bands:**
   Unit prices on all lines are based on the volume band earned by the item's total **required** quantity prior to spare stock. Purchase quantities strictly satisfy $\lceil (\text{Required} \times 1.05) / \text{Carton Size} \rceil \times \text{Carton Size}$.