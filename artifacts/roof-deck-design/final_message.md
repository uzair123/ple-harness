# DC-2 Helena Data Centre (Building A) — Roof Deck Design for Gravity and Lateral Loads

The complete engineering design for the roof deck of Building A of the DC-2 data centre in Lewis and Clark County, Montana has been finalized, fully documented, and packaged into the deliverable zip archive:

**Deliverable File:** `/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`

---

## Deliverable Archive Contents

At the root of `submission.zip`, the archive contains:

1. **`deck_design.xlsx`** — Complete structural design workbook containing all six required sheets:
   - **`Zones`**: 11 axis-aligned non-overlapping rectangles on 6 ft multiples covering all 42,192 sf of net deck area across two zones (`Z-EDGE-9` and `Z-MID-7`), both using 18 gage deck.
   - **`DesignBasis`**: All 17 design basis key-value pairs derived from governing documents.
   - **`Drifts`**: Exact peak drift surcharges and extent bands for `MEP-PH-1` (W), `SCR-N` (S), `PARAPET` (N), and `RTU-1` (E).
   - **`CalcSummary`**: Maximum demands, capacities, and governing design scenarios for each zone (`S09` governing `Z-EDGE-9`, `S02` governing `Z-MID-7`).
   - **`Diaphragm`**: Complete in-plane lateral analysis results for all five lateral scenarios (`S05`, `S06`, `S07`, `S08`, `S10`).
   - **`BOM`**: Exact bill of materials quantified per Cost Plan CP-RD-2026 formulas.

2. **`roof_deck_plan.dxf`** — 2D roof framing and deck plan in project grid feet (origin at 1-A):
   - Layer `S-DECK-ZONE`: 11 closed `LWPOLYLINE` entities delineating each zone rectangle.
   - Layer `S-DECK-TEXT`: `TEXT` labels for `Z-EDGE-9` and `Z-MID-7` placed inside zone boundaries.
   - Layer `S-FRAMING`: Joist girders along lines A–G, joists at 6 ft on centre, and opening trimmer/header beams.
   - Layer `S-OPENING`: Closed `LWPOLYLINE` entities enclosing framed roof openings RO-1, RO-2, and RO-3.

3. **`constraint_register.xlsx`** — Sheet `Register` containing 64 rigorous requirement entries citing only governing documents (`EOR-DC-RD-01 Rev 2`, `LAT-2026-003 Rev 1`, `SNOW-2026-014 Rev 0`, `CP-RD-2026 Rev 0`, `Deck Stock Availability 2026-07`, `NORDECK B-36 Catalogue 2026`, `DC2-A-STR Rev C`, `UFC 3-301-01`, and `29 CFR 1926.754`) with exact numerical values and targets.

4. **`design_basis.md`** — Comprehensive technical narrative detailing document precedence, snow drift analyses, wind uplift and lateral loads, seismic base shear and diaphragm inertia distribution, in-plane finite element modelling, semi-rigid classification, collector capacity limits, constructability optimization, and scenario verification.

---

## Key Design Results Summary

### 1. Document Precedence & Geometry
- **Governing Model:** `DC2-A-STR Rev C` governs three-dimensional geometry over 2D drawings (including relocated screen walls SCR-N at $y = 164.0$ ft and SCR-E at $x = 216.0$ ft). Dimensions are $240.0 \text{ ft} \times 180.0 \text{ ft}$ (40 joist bays of 6 ft by 6 girder bays of 30 ft).
- **Framed Roof Openings (Cell Elimination):** Openings eliminate every 6x6 ft cell they touch:
  - RO-1 ($[96, 108] \times [48, 60]$ ft): 4 cells (144 sf)
  - RO-2 ($[132, 144] \times [120, 132]$ ft): 4 cells (144 sf)
  - RO-3 ($[180, 210] \times [60, 80]$ ft, touching row up to $y = 84$ ft): 20 cells (720 sf)
  - Net Deck Area: $43,200 - 1,008 = 42,192 \text{ sf}$ (1,172 cells).

### 2. Design Basis Parameters (`DesignBasis`)
| Key | Value | Description |
| :--- | :---: | :--- |
| `PG_PSF` | **63.0** | Ground snow load (`SNOW-2026-014 Rev 0`) |
| `CE` | **0.90** | Exposure factor (Exposure C, fully exposed roof) |
| `CT` | **1.00** | Thermal factor (heated building) |
| `IS` | **1.10** | Snow importance factor (Risk Category III) |
| `PF_PSF` | **43.66** | Balanced flat roof snow ($0.7 C_e C_t I_s p_g$) |
| `GAMMA_PCF` | **22.19** | Snow density ($0.13 p_g + 14$) |
| `LR_PSF` | **20.0** | Unreduced roof live load on deck (`EOR-DC-RD-01 Rev 2` cl. 4.2) |
| `QH_PSF` | **29.93** | Wind velocity pressure at mean roof height 32 ft ($V = 115$ mph) |
| `A_ZONE_FT` | **12.8** | Wind edge zone dimension $a = \min(0.1 b, 0.4 h)$ |
| `SDS` | **0.44** | Design spectral response acceleration, short period |
| `IE` | **1.25** | Seismic importance factor (Risk Category III) |
| `R` | **3.25** | Response modification coefficient (Ordinary Concentrically Braced Frames) |
| `W_SEISMIC_PSF` | **26.73** | Effective seismic weight ($18.0 \text{ psf DL} + 0.20 \times 43.66 \text{ psf snow}$) |
| `FPX_KIP` | **195.4** | Diaphragm seismic design force ($C_s W = 0.1692 \times 1,154.8$ kip) |
| `WIND_X_KIP` | **118.0** | Total roof wind force along x (59.0 kip at East and West walls) |
| `WIND_Y_KIP` | **152.0** | Total roof wind force along y (76.0 kip at North and South walls) |
| `DIAPHRAGM_CLASS`| **semi-rigid** | Computed classification ($\text{MDD} \le 2.0 \times \text{ADVE}$ per cl. 9.3) |

### 3. Snow Drift Surcharges (`Drifts`)
| Location | Face | Peak Surcharge (`psf`) | Band From (`ft`) | Band To (`ft`) | Description |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `MEP-PH-1` | `W` | **104.28** | **60.00** | **41.20** | Enclosure west leeward drift ($h_d = 3.23$ ft) |
| `SCR-N` | `S` | **89.48** | **164.00** | **147.85** | Screen wall south leeward drift ($h_d = 2.77$ ft) |
| `PARAPET` | `N` | **34.01** | **179.33** | **167.07** | North inside parapet leeward drift ($h_d = 1.05$ ft) |
| `RTU-1` | `E` | **98.17** | **36.00** | **53.70** | RTU-1 east leeward drift ($h_d = 3.03$ ft) |

### 4. Deck Layout, Attachments & Constructability
- **Gage:** 18 gage ($t = 0.0474$ in, $2.5$ psf, Type B-36) used across the entire roof (16 gage is unavailable due to 14-week mill lead time; 20/22 ga fail peak drift loads of 165.9 psf).
- **Zone `Z-EDGE-9` (2 rectangles, 8,640 sf):** $y \in [0, 18]$ ft and $y \in [162, 180]$ ft. Pattern: `36/9`, `SCREW-10`, `3` sidelaps/span. Factored uplift capacity = $119.8$ psf $\ge 94.9$ psf (Zone 3 corner uplift). Shear capacity = $1162.0$ plf.
- **Zone `Z-MID-7` (9 rectangles, 33,552 sf):** $y \in [18, 162]$ ft outside openings. Pattern: `36/7`, `SCREW-10`, `3` sidelaps/span. Complies with boundary/opening rules ($\ge 36/7, \ge 3$). Factored uplift capacity = $93.1$ psf $\ge 67.9$ psf (Zone 2 edge uplift). Shear capacity = $1036.0$ plf.

### 5. In-Plane Lateral Diaphragm Analysis (`Diaphragm`)
Finite element analysis on 240 panels, 287 nodes, framing axial stiffnesses ($EA$), and discrete braced frame springs ($k$ from `LAT-2026-003 Rev 1` Table 3-1):

| Scenario | Direction | Max Shear (`plf`) | Max Deflection (`in`) | Chord Force (`kip`) | Collector Force (`kip`) | Classification |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **S05** (Wind X) | `x` | 319.3 | 1.48 | 8.41 | 14.82 | `semi-rigid` |
| **S06** (Wind Y) | `y` | 633.4 | 2.19 | 24.02 | 17.80 | `semi-rigid` |
| **S07** (Seismic X) | `x` | 536.3 | 2.42 | 13.65 | 28.78 | `semi-rigid` |
| **S08** (Seismic Y) | `y` | 823.1 | 2.81 | 30.82 | 21.96 | `semi-rigid` |
| **S10** (Seismic X, amplified) | `x` | 536.3 | 2.42 | 13.65 | **57.55** | `semi-rigid` |

- **Collector Splice Capacity Check:** Under S10 ($\Omega_0 = 2.0$), amplified collector force is **$57.55$ kip $\le 58.0$ kip** allowable splice capacity (99.2% utilization). Calibrating $G' = 26.8$ kip/in across the interior prevents over-stiffening, ensuring the collector splice is not overloaded.
- **Diaphragm Deflection Limit:** Midspan relative deflection $\text{MDD} = 1.359 \text{ in} \le 1.60 \text{ in}$ allowable (`EOR-DC-RD-01 Rev 2` cl. 9.2).

### 6. Calculation Summary (`CalcSummary`)
| Zone ID | Governing Scenario | Shear Demand (`plf`) | Shear Cap (`plf`) | Gravity Demand (`psf`) | Gravity Cap (`psf`) | Uplift Demand (`psf`) | Uplift Cap (`psf`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Z-EDGE-9` | **S09** | 823.1 | 1162.0 | 95.7 | 177.0 | **94.9** | **119.8** |
| `Z-MID-7` | **S02** | 823.1 | 1036.0 | **165.9** | **177.0** | 67.9 | 93.1 |

### 7. Bill of Materials & Installed Cost (`BOM`)
- `deck area 18 gage`: **42,192 sf** $\times \$4.42 = \$186,488.64$
- `support fasteners`: **17,368 ea** $\times \$1.35 = \$23,446.80$
- `sidelap connectors`: **7,032 ea** $\times \$1.15 = \$8,086.80$
- Setup Indirects (1 gage, 2 patterns, 2 zones, 11 rectangles): **$12,260.00**
- **Total Installed Cost:** **$230,282.24**