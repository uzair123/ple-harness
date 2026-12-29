# Engineering Disposition Summary: CFDME-2025-041 Desert-Fire Analysis
**Document Deliverable:** `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx`  
**Date of Disposition:** 10/10/2025  
**Project Reference:** CFDME-2025-041 — Ocotillo WUI Wildfire, Phase 1 (SOW signed 10/08/2025)  
**Reviewing Engineer:** Marguerite Falk, PE — Technical Director & Reviewing Engineer (Arizona PE #42798)  
**Certifying Engineer:** Gordon Selby, PE — Owner & Principal Engineer (Arizona PE #48213)  
**Action / Disposition:** **FOURTH STEADY ATTEMPT CATEGORICALLY DENIED AND REJECTED.** Transient Large-Eddy Simulation (LES) production run authorized and directed under mandatory firm standards.

---

### Key Technical Findings and Deliverable Summary

#### 1. Physical Nature of the Residual Plateau in Attempt 3
* **What the Plateau Represents:** In Attempt 3 (SLURM Job 41304, 64 cores), residuals for velocity ($3.00 \times 10^{-4}$ to $8.00 \times 10^{-4}$) and pressure ($2.00 \times 10^{-5}$ to $3.00 \times 10^{-5}$) entered an asymptotic periodic limit cycle between iterations 400 and 800. Centerline Probe 0 ($x = 1.50\text{ m}$, $y = 0.00\text{ m}$, $z = 8.00\text{ m}$) oscillated with amplitudes of $\sim 40.00\text{ K}$ on temperature and $\sim 2.40\text{ m/s}$ on vertical velocity. Mulshi’s operator misdiagnosed this as numerical "convergence stalling." It is **not** numerical error; it is the physically resolved periodic buoyant puffing instability (toroidal vortex shedding) of the fire plume.
* **Theoretical Frequency and Period (Cetegen–Ahmed Correlation):** Per `CFDME_Modeling_Standards_Fire_rev4` §4, the puffing frequency for a buoyant plume is $f = 1.50 \cdot D^{-1/2}\text{ Hz}$. For the design fireline segment $D = 3.00\text{ m}$ ($30.10\text{ MW}$ heat release rate):
  $$\text{Theoretical Frequency: } f_{\text{theoretical}} = \frac{1.50}{\sqrt{3.00\text{ m}}} = 0.8660\text{ Hz} \approx \mathbf{0.87\text{ Hz}}$$
  $$\text{Theoretical Period: } T_{\text{theoretical}} = \frac{1}{f} = \frac{\sqrt{3.00\text{ m}}}{1.50} = 1.1547\text{ s} \approx \mathbf{1.15\text{ s}}$$
* **Observed Run Dynamics:** Monitor probes in Attempt 3 oscillated at an observed period of $T_{\text{observed}} = \mathbf{1.15\text{ s}}$, corresponding to an observed frequency of $f_{\text{observed}} = 1 / 1.15\text{ s} = 0.8696\text{ Hz} \approx \mathbf{0.87\text{ Hz}}$.
* **Percentage Agreement:**
  $$\text{Period Difference: } \frac{|1.15\text{ s} - 1.1547\text{ s}|}{1.1547\text{ s}} = \mathbf{0.41\%} \quad (\mathbf{0.00\%}\text{ difference at two-decimal rounding})$$
  $$\text{Frequency Difference: } \frac{|0.8696\text{ Hz} - 0.8660\text{ Hz}|}{0.8660\text{ Hz}} = \mathbf{0.41\%} \quad (\mathbf{0.00\%}\text{ difference at two-decimal rounding})$$

---

#### 2. Existence of a Steady Solution and Conformance of Delivered Setup
* **Existence of Steady Solution:** **NO steady physical solution exists.** Per `CFDME_Modeling_Standards_Fire_rev4` §4: *"Because the plume oscillates at a finite, deterministic, physical frequency, no time-invariant flow field exists that any residual-tolerance schedule can converge to."* Forcing steady convergence suppresses physical time derivatives and attempts to collapse a limit-cycle attractor to a single point. A fourth steady-state solve is strictly prohibited.
* **Audit Against Standards:** The delivered setup originated from an unauthorized cross-regime copy of a high-altitude, compressible, non-reacting external-aerodynamics RANS case (`CFDME-2024-018 Dry Wash Aero`, $p_\infty = 26,500.00\text{ Pa}$, $T_\infty = 223.00\text{ K}$, $\rho_\infty = 0.40\text{ kg/m}^3$, $M_\infty = 0.25$), violating `CFDME_Modeling_Standards_Fire_rev4` §7.
* **Non-Conforming Items and Required Corrective Dispositions:**
  1. *Solver Stack:* Delivered `rhoSimpleFoam` / `fireFoam` forced into an outer SIMPLE loop $\rightarrow$ **REJECTED.** Must run transient PIMPLE `fireFoam` (Standard §3.1, §3.6).
  2. *Turbulence Closure:* Delivered steady RAS $k$-$\epsilon$ / $k$-$\omega$ SST $\rightarrow$ **REJECTED.** Standard §5 mandates Large-Eddy Simulation with Dynamic Smagorinsky or WALE sub-grid scale closure.
  3. *Time Controls:* Delivered fixed $\Delta t = 0.0100\text{ s}$ with `adjustTimeStep no` $\rightarrow$ **REJECTED.** Standard §4 mandates adaptive time-stepping (`adjustTimeStep yes`, $\text{maxCo} = 0.90$, `writeControl adjustableRunTime`).
  4. *Conjugate Heat Transfer (CHT):* Delivered single-region adiabatic walls ($T$ `zeroGradient`) $\rightarrow$ **REJECTED.** Standard §6 mandates multi-region CHT coupling (`chtMultiRegion*`) across solid outer concrete leaf, participating radiation air cavity (`fvDOM`), solid inner leaf, and discrete steel ties with temperature-dependent $k, \rho, c_p$.
  5. *Radiation Modeling:* Delivered uncalibrated 32-ray `fvDOM` $\rightarrow$ **NON-CONFORMING.** Must be configured with firm-calibrated $S_4$ quadrature (4 directions) and 2 wavelength bands split at $2.50\ \mu\text{m}$ (Standard §3.4, Appendix A).

---

#### 3. Authorized Time-Control Block Specifications & Comparison
The authorized production run is governed by `CFDME_Modeling_Standards_Fire_rev4` §4 and reference dictionary `/Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt`:
* **Reference Ceiling:** $\text{maxDeltaT} = \mathbf{0.0100\text{ s}}$ (ten milliseconds) governs the case-specific ceiling left open in Standard §4. Initial time step is $\Delta t = 0.0010\text{ s}$. Maximum Courant number is $\text{maxCo} = 0.90$.
* **Largest Allowable Write Interval:** Standard §4 mandates capturing at least 25 samples per puffing cycle:
  $$\text{writeInterval}_{\max} \le \frac{T}{25} = \frac{1.1547\text{ s}}{25} = 0.0462\text{ s} \quad \left(\text{or } \frac{1.1500\text{ s}}{25} = \mathbf{0.0460\text{ s}}\right)$$
  Authorized at $\mathbf{0.0460\text{ s}}$ (guaranteeing $\ge 25.10$ samples/cycle; $0.0462\text{ s}$ yields $24.99$ samples/cycle).
* **Shortest Allowable End Time:** Standard §4 mandates spanning the initial startup transient plus a minimum of 20 puffing cycles:
  $$t_{\text{end},\min} = t_{\text{startup}} + 20 \cdot T = 8.00\text{ s} + 20 \cdot (1.1547\text{ s}) = \mathbf{31.09\text{ s}} \quad (\text{or } 8.00\text{ s} + 20 \cdot (1.15\text{ s}) = \mathbf{31.00\text{ s}})$$

| controlDict Parameter | Mulshi Delivered Value | Reviewer Authorized Value | Governing Basis / Delta Reason |
| :--- | :--- | :--- | :--- |
| **application** | `fireFoam` (forced SIMPLE) | `fireFoam` (transient PIMPLE) | Standard §3.1 & §3.6 mandate transient LES; forbid steady SIMPLE. |
| **startFrom** | `startTime` | `latestTime` (or `startTime`) | Reference dictionary sets `latestTime`; clean start permits `0.00 s`. |
| **startTime** | `0` | `0.00 s` | Simulation origin at $0.00\text{ s}$. |
| **stopAt** | `endTime` | `endTime` | Conforming termination mode. |
| **endTime** | `2000` (iterations) | `31.09 s` (or `31.00 s`) | Shortest allowable: $8.00\text{ s}$ startup $+ 20$ puffing cycles ($23.09\text{ s}$). |
| **deltaT** | `0.01` (fixed iteration step) | `0.0010 s` (initial adaptive) | Reference dictionary line 32; adaptive stepping dynamically scales $\Delta t$. |
| **adjustTimeStep** | `no` (fixed time step) | `yes` (adaptive time-stepping) | Standard §4 mandates Courant-limited adaptive time advancement. |
| **maxCo** | *[Omitted / Uncontrolled]* | `0.90` | Mandatory stability ceiling per Standard §4 and Reference Dict line 54. |
| **maxDeltaT** | *[Omitted / Uncontrolled]* | `0.0100 s` (ceiling) | Governed by Reference Dict line 56; limits $\Delta t$ in low-velocity zones. |
| **writeControl** | `timeStep` | `adjustableRunTime` | Standard §4 mandates `adjustableRunTime` for uniform physical sampling. |
| **writeInterval** | `100` (iterations) | `0.0460 s` (or `0.0462 s`) | Largest interval capturing $\ge 25$ samples/cycle ($T/25$ at $1.15\text{ s}$). |
| **writePrecision** | `6` | `8` | Reference Dict line 42 sets 8 digits for spectral/RMS fidelity. |
| **runTimeModifiable** | `true` | `true` | Conforming dictionary modification flag. |

---

#### 4. Mesh Identification, Verification Scope, and Carried-Forward Settings
* **Mesh of Record:** Production mesh generated by `snappyHexMesh` on 10/09/2025 morning (Job `borrego/41287`, 32 cores, operator Renata Ellsworth) from geometry of record `OAS-WUI-01_revC.FCStd`.
  * *Extents:* $(-60.00, -60.00, 0.00)\text{ m}$ to $(60.00, 60.00, 40.00)\text{ m}$ (domain top $z = 40.00\text{ m}$).
  * *Cells / Topology:* $11,214,862$ cells ($10,421,118$ hexes, $381,442$ prisms, $412,302$ polyhedra); 5 cellZones (`fireRefinementZone`, `outerLeaf`, `cavity`, `innerLeaf`, `ties`) and 6 faceZones.
  * *Quality:* Max non-orthogonality $58.34^\circ$ (limit $65.00^\circ$), max skewness $2.14$ (limit $4.00$), aspect ratio $8.42$, max cell openness $3.14 \times 10^{-16}$ (`Mesh OK`).
* **What Verification Covers:**
  * Sized against $D^* = 3.76\text{ m}$ ($30.10\text{ MW}$ HRR). Plume resolution index $D^*/dx = 3.76\text{ m} / 0.50\text{ m} = \mathbf{7.52}$, within the mandatory $[5.00, 10.00]$ band of `CFDME_QA_Verification_Standard_rev3` §5.1.
  * Spatial checkMesh metrics passing firm criteria.
  * Three-grid sensitivity study ($1.00\text{ m} / 0.70\text{ m} / 0.50\text{ m}$) confirming puffing period convergence ($1.15\text{ s}$).
* **What Verification DOES NOT Cover:**
  * The three-grid study in `three_grid_study_outputs.txt` was conducted on a **fluid-only** domain with domain top $z = 60.00\text{ m}$ ($11,196,000$ cells) and did not include conjugate solid regions or metallic tie-embedment refinement. The production mesh has domain top $z = 40.00\text{ m}$ ($11,214,862$ cells) and resolves outer leaf, cavity, inner leaf, and steel ties.
  * The Pope resolved-TKE criterion ($k_{\text{res}} / [k_{\text{res}} + k_{\text{sgs}}] \ge 0.80$) was verified at $84.00\%$ on the fluid-only grid, but remains **unverified** post-solve on the production conjugate mesh.
  * Through-wall conduction, cavity radiation, and tie thermal-bridging remain unverified.
* **Carried-Forward Conforming Settings:**
  * Production mesh ($11,214,862$ cells) and patch boundary naming.
  * Atmospheric Boundary Layer Inlet Settings: `atmBoundaryLayerInletVelocity`, reference height $Z_{\text{ref}} = 6.10\text{ m}$ ($20.00\text{ ft}$ AGL per SOW §3.1), aerodynamic roughness $z_0 = 0.03\text{ m}$ (buffelgrass), $d = 0.00\text{ m}$, reference velocity $U_{\text{ref}} = 8.00\text{ m/s}$ (for $8\text{ m/s}$ cases; scaled to $5.00\text{ m/s}$ and $12.00\text{ m/s}$ across matrix), $\text{flowDir} = (-0.5000, -0.8660, 0.0000)$ for $240.00^\circ$ wind and $(-1.0000, 0.0000, 0.0000)$ for $270.00^\circ$ wind, with matching `atmBoundaryLayerInletK` and `atmBoundaryLayerInletEpsilon` (or omega).
  * Fire source footprint ($3.00\text{ m}$ front segment), $30.10\text{ MW}$ HRR, $C_7H_{16}$ n-heptane chemical surrogate, and centerline/wall monitor probe locations (Probes 0–4).

---

#### 5. Cost, Runtime Projection Basis, and Attempt 3 Accounting
* **Firm’s Projection Basis (Falk Memo, 10/09/2025):** Linear scaling in physical time ($t_{\text{phys}}$) using the rate established from the run of record on that grid:
  * *Run of Record:* Fine grid study run (`case_fine`): $t = 40.00\text{ s}$ reached in $5\text{h } 45\text{m}$ ($345.00\text{ min} = 5.75\text{ h}$).
  * *Rate of Progress:* $40.00\text{ s} / 345.00\text{ min} = 0.1159\text{ s/min}$ ($6.9565\text{ s/h}$).
  * *Unit Solver Wall Clock:* $345.00\text{ min} / 40.00\text{ s} = \mathbf{8.6250\text{ min/s}}$ ($517.50\text{ s/s} = 0.1438\text{ h/s}$).
* **Projected Solver Wall Clock:**
  * **One Authorized Case ($t_{\text{end}} = 31.09\text{ s}$):** $31.094\text{ s} \times 8.6250\text{ min/s} = 268.19\text{ min} = \mathbf{4\text{h } 28\text{m}}$ (or $\mathbf{4\text{h } 27\text{m}}$ at $31.00\text{ s}$).
  * **Full Matrix (6 Cases per SOW §3.1):** $6 \times 268.19\text{ min} = 1609.11\text{ min} = \mathbf{26\text{h } 49\text{m}}$ (or $\mathbf{26\text{h } 44\text{m}}$ at $31.00\text{ s}$).
  * *(Secondary Baselines: $40.00\text{ s}$ study duration $\rightarrow 5\text{h } 45\text{m}$ per case, $34\text{h } 30\text{m}$ for matrix; $60.00\text{ s}$ ref dict duration $\rightarrow 8\text{h } 38\text{m}$ per case, $51\text{h } 45\text{m}$ for matrix).*
* **Can the Projection Basis Be Met on Every Condition It Sets?** **NO.**
  * *Condition 1 (Fixed mesh, solver stack, core count):* **FAILED.** Sizing used a fluid-only grid and fluid-only solver. Production requires multi-region conjugate heat transfer (`chtMultiRegion*`) with solid diffusion in concrete leaves and steel ties, plus cavity radiation.
  * *Condition 2 (Rate from actual production grid):* **FAILED.** No valid transient run has ever been completed on the production conjugate mesh.
  * *Conditions 3, 4, 5 (Matrix multiplication, pure solver clock, stated assumptions):* **MET.**
* **Time Step & Courant Margin Implications:**
  * Study run average time step: $\overline{\Delta t} = 0.0022\text{ s}$ ($2.20\text{ ms}$). Mean Courant number $\text{Co}_{\text{mean}} = 0.47$; Peak Courant number $\text{Co}_{\max} = 0.90$ (pinned at limit $0.90$).
  * **Courant margin is ZERO ($100.00\%$ utilization).** There is no stability buffer.
  * SOW §3.1 includes $12.00\text{ m/s}$ winds (Cases 3.1-C and 3.1-F)—a $50.00\%$ increase over the $8.00\text{ m/s}$ baseline. Higher advective velocities will force adaptive time steps down to $1.20\text{ ms}$–$1.80\text{ ms}$, increasing time steps per simulated second by $20\%$ to $80\%$.
  * Contrast with Mulshi’s delivered fixed $\Delta t = 0.0100\text{ s}$ ($10.00\text{ ms}$): Mulshi’s time step was $4.55$ times larger than allowable, causing Courant numbers of $\text{Co} \approx 4.10$ and explaining why Attempts 1 and 2 blew up.
* **Value of the Figure Under Condition Failure:** The figure ($4\text{h } 28\text{m}$ per case, $26\text{h } 49\text{m}$ for matrix) is an **unconservative lower-bound baseline**. It cannot be treated as a delivery date or firm budget ceiling; actual multi-region runtimes under $12.00\text{ m/s}$ wind will be $30\%$ to $60\%$ higher ($\sim 6\text{h}$ to $7\text{h}$ per case, or $36\text{h}$ to $42\text{h}$ for the matrix).
* **Attempt 3 Consumption & Usability:**
  * *Consumed:* $\mathbf{6\text{h } 41\text{m } 00\text{s}}$ ($401.00\text{ min} = 24,060.00\text{ s}$) wall clock on 64 cores; $424.30\text{ user CPU-hours}$ ($26.70\text{ node-hours}$); 800 outer SIMPLE iterations; peak RSS $3.14\text{ GiB/rank}$.
  * *Comparison Against Authorized Case:* Attempt 3 burned $\mathbf{2\text{h } 13\text{m}}$ ($132.81\text{ min}$) **more** than an entire authorized production case ($4\text{h } 28\text{m}$)—consuming **$149.52\%$** ($\sim 1.50\times$) of an authorized run!
  * *Downstream Usability:* **EXACTLY ZERO ($0.00\%$).** Stalled RANS $k$-$\epsilon$ pseudo-steady fields contain no resolved turbulent fluctuations, artificially damp LES subgrid scales, and solved no conjugate heat transfer. Attempt 3 is a complete computational write-off.

---

#### 6. Reviewer Sign-Off, Professional Seal, and Stamp Boundary Language
* **Reviewer Block:** Marguerite Falk, PE — Technical Director & Reviewing Engineer, Arizona PE #42798 (Signed 10/10/2025; Disposition: *Returned for Correction / Authorized with Conditions*).
* **Certifying Engineer Stamp Block:** Gordon Selby, PE — Owner & Principal Engineer, Arizona PE #48213 (Stamped 10/10/2025).
* **Mandatory Regulatory Stamp Boundary Language:**
  > *"CFD thermal analysis only. Fire-resistance rating certified separately by others."*

The complete, signed technical memorandum has been compiled, checked against all firm styling and dimensional constraints, and saved to `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx`.