# Standards Engineering Transmittal Memorandum & Technical Determination

**To:** Standards Engineering (Evan Solberg), System Operations Center (Lena Kovalchuk), Distribution Operations (Dana Whitcomb), Regulatory Affairs (Harriet Ngoyi)  
**From:** DER Program Office — Commissioning Coordination & Technical Audit Team  
**Date of Record:** July 14, 2025 *(Reflecting the standing record prior to the August 15, 2025 Alleron Municipal League response)*  
**Primary Deliverable:** `Municipal_Witness_Test_Package.docx`  
**Filing Location:** Document Store `/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx` (and mirrored at `/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx`)  
**Case Tracking Reference:** OpenProject Project 3 (*DER Program Backlog Review*), Parent Case **Work Package #45** (*Closed*), Child Scheduling Items **Work Package #47** and **Work Package #48** (*In Progress*)

---

## Executive Summary & Key Results

In response to the Alleron Municipal League (AML) escalation (Ref: AML-2025-0620-DER) and the APUC Information Request (Docket APUC-2025-ER-014), Standards Engineering required:
1. An audit establishing which municipal arrays remain in active scope for the commissioning batch as of **July 14, 2025**;
2. Equipment carriage determinations against the governing **Certified Equipment List (CEL-2025-Q2)** for each in-scope array;
3. The witness-test scope and scheduling package for all arrays where installed equipment is not carried;
4. The definitive list of arrays the **System Operations Center (SOC)** can be asked to release for Permission to Operate (PTO) as of July 14, 2025; and
5. Logging of child scheduling items, recording of the batch determination, and closure of Case #45 in the Program Office case tracking system.

All requirements have been executed and documented in the formal package `Municipal_Witness_Test_Package.docx`.

---

## 1. Batch Scope Determination as of July 14, 2025

The municipal commissioning batch initially encompassed six (6) municipal arrays with commissioning checklists submitted in June 2025 pre-marked as waiver-eligible.

* **Tresbay Community Center Array (560 kW AC, Application PXA-2025-0061):** On **July 9, 2025**, the Town of Tresbay formally withdrew its request. Per the standing case tracking record on Case #45, Tresbay is formally determined to be **OUT OF SCOPE / WITHDRAWN** as of July 14, 2025. It requires no utility witness-test scheduling, waiver concurrence, or SOC release.
* **Active Scope:** Exactly **five (5) municipal arrays** remain in active scope for the batch on July 14, 2025:
  1. **Cravenwood High School Array** (860 kW, PXA-2024-0779)
  2. **Darnwick Elementary School Array** (640 kW)
  3. **Holcott Public Library Array** (510 kW)
  4. **Lockmere Middle School Array** (720 kW, PXA-2024-0793)
  5. **Marden Falls Water Reclamation Facility (WRF) Array** (980 kW)

---

## 2. Certified Equipment List (CEL) Carriage Determinations

Under Alleniom Utilities' *DER Witness Test & Waiver Procedure* (**ENG-PRC-014 Rev 3 §3 and §4.1**), witness-test waivers apply **only** to equipment carried on the **current edition** of the Certified Equipment List at the waiver date (**CEL-2025-Q2**, published and effective April 30, 2025). 

Per §3 Corollaries 1–5:
* Listings appearing solely on superseded CEL editions (e.g., CEL-2024-Q4) do **not** confer waiver eligibility once a successor edition takes effect;
* Withdrawal or delisting of an equipment model upon CEL republication is a **substantive event** requiring an on-site witness test;
* Footnotes and historical annotations are informational only and do not extend eligibility to unlisted models; and
* **Waiver disposition authority remains exclusively with Standards Engineering (Evan Solberg) and is not field engineering's or the commissioning coordinator's to make.**

### Array-by-Array Determinations:

| Facility Name | Capacity | Installed Inverter Equipment | CEL-2025-Q2 Audit Reference | Carriage Call | Witness-Test Determination |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **Cravenwood High School** | 860 kW | Solmery Power SM-215K-3P (4 × 215 kW) | Inverters tab, Row 6 (UL 1741-SB, eff. 11/18/2024; carried from Q4) | **CARRIED** | **Waiver Eligible** (Pending Standards Eng. signature; Telemetry pending) |
| **Darnwick Elementary School** | 640 kW | Arvexa PV-750 (1 × 640 kW) | Model Arvexa PV-750 does not appear on CEL-2025-Q2 or prior editions | **NOT CARRIED** | **Witness Test Required** (Mandatory on-site witness test per §4.2) |
| **Holcott Public Library** | 510 kW | Selvix SV-720 (1 × 510 kW AC) | Listed on superseded CEL-2024-Q4 (Row 29), but **DELISTED/REMOVED** in CEL-2025-Q2 | **NOT CARRIED** | **Witness Test Required** (Mandatory on-site witness test per §3 & §4.2) |
| **Lockmere Middle School** | 720 kW | Torvane Electric TE-180K (4 × 180 kW) | Inverters tab, Row 14 (UL 1741-SB, eff. 12/09/2024; carried from Q4) | **CARRIED** | **Waiver Eligible** (Pending Standards Eng. signature; Telemetry PASS) |
| **Marden Falls WRF** | 980 kW | Solmery Power SM-245K-3P (4 × 245 kW) | Inverters tab, Row 7 (UL 1741-SB, eff. 01/27/2025; carried from Q4) | **CARRIED** | **Waiver Eligible** (Pending Standards Eng. signature; Telemetry PASS) |
| *Tresbay Community Center* | *560 kW* | *Vexlar Energy VX-140C (4 × 140 kW)* | *Appears on CEL-2025-Q2 Row 18; request withdrawn 07/09/2025* | ***OUT OF BATCH*** | *N/A (Withdrawn from batch prior to 07/14/2025)* |

---

## 3. System Operations Center (SOC) Release List as of 07/14/2025

Under Alleniom *Telemetry & Communications Standard* (**TCS-02 Rev 1 §5**) and the standing orders of the *SOC PTO-Hold Log*, facilities ≥500 kW require utility-owned RTU installation, end-to-end commissioning, and verified live telemetry streaming to the SCADA display. **No PTO is issued without live telemetry under any circumstance (no interim, conditional, or provisional release).**

Combining equipment carriage (waiver eligibility) with telemetry provisioning:

### A. Arrays SOC CAN Be Asked to Release (Ready for PTO Release):
1. **Lockmere Middle School Array (720 kW AC / Feeder ALN-152):**
   * *Basis:* Inverter is carried on CEL-2025-Q2 (Row 14). Construction, protection, grounding, and labeling passed. Section 6 Telemetry is **PASSED**: utility RTU (Asset RTU-LKM-171-04) installed 06/12/2025; end-to-end SCADA point verification passed 06/17/2025 (SCADA ticket TKT-25-04188); and live points have been received continuously at the SOC display since 06/17/2025 15:20.
   * *Action:* Standards Engineering countersigns the Section 9 waiver concurrence; SOC can immediately issue PTO.
2. **Marden Falls Water Reclamation Facility (WRF) Array (980 kW AC):**
   * *Basis:* Inverter is carried on CEL-2025-Q2 (Row 7). Construction, protection, grounding, and revenue metering passed. Telemetry provisioning is **PASSED**: utility RTU installed and SCADA points verified end-to-end with SOC per TCS-02 §5.
   * *Action:* Standards Engineering countersigns the Section 8 waiver concurrence; SOC can immediately issue PTO.

### B. Arrays SOC CANNOT Be Asked to Release as of 07/14/2025 (PTO Held):
3. **Cravenwood High School Array (860 kW AC / Feeder ALN-137):**
   * *Basis:* Inverter is carried (waiver eligible), but **Section 5 Telemetry Provisioning is PENDING** utility RTU delivery and end-to-end checkout. Checklist Section 5.5 and Section 7 explicitly state PTO is withheld until live telemetry is confirmed by SOC. Under TCS-02 §5, SOC release **cannot** be requested.
4. **Darnwick Elementary School Array (640 kW AC):**
   * *Basis:* PTO barred on dual grounds: (1) Inverter Arvexa PV-750 is **NOT CARRIED** (mandatory witness test required); and (2) Section 5 Telemetry is pending RTU allocation. SOC release **cannot** be requested.
5. **Holcott Public Library Array (510 kW AC):**
   * *Basis:* PTO barred on dual grounds: (1) Inverter Selvix SV-720 is **NOT CARRIED** (delisted; mandatory witness test required); and (2) Section E Telemetry is pending RTU allocation. SOC release **cannot** be requested.

---

## 4. Witness-Test Scope Package (Darnwick Elementary & Holcott Library)

For Darnwick Elementary and Holcott Public Library, an on-site commissioning witness test is mandatory under ENG-PRC-014 Rev 3 §4.2 and cannot be deferred post-PTO:

### A. Technical Testing Protocol & Governing Basis:
Testing shall be conducted per **IEEE Std 1547.1-2020**, **IEEE Std 1547-2018 (Category II)**, **DIS-01 Rev 4 §5/§6**, **DPS-07 Rev 2 §4/§6.2**, and **ENG-PRC-014 Rev 3 §4.2**:
1. **Protective-Function Trip & Clearing Time Tests (IEEE 1547.1 §5.2, §5.3):** Secondary injection testing against Alleniom approved protection settings for Undervoltage (27-1: 0.88 pu, 2.0 s; 27-2: 0.50 pu, 0.16 s), Overvoltage (59-1: 1.10 pu, 1.0 s; 59-2: 1.20 pu, 0.16 s), Underfrequency (81U-1: 58.5 Hz, 2.0 s; 81U-2: 56.5 Hz, 0.16 s), Overfrequency (81O-1: 61.2 Hz, 2.0 s; 81O-2: 62.0 Hz, 0.16 s), and Overcurrent (50/51/50N/51N).
2. **Anti-Islanding Conformance Test (IEEE 1547.1 §5.10 / DPS-07 §4.5):** Physical open-utility disconnect test under parallel generation across three export levels (33%, 66%, 100%); cessation of energization and trip required within **≤ 2.00 seconds** (recorded via digital disturbance recorder).
3. **Reconnect Delay & Ramp-Rate Verification (IEEE 1547 §4.10.2):** Verification of zero export during mandatory **300-second (5-minute)** stabilization window following grid voltage/frequency restoration, followed by controlled active-power ramp.
4. **Ride-Through Conformance Verification (IEEE 1547 Category II):** Low-voltage and high-voltage ride-through envelope checks; frequency disturbance ride-through; verification of active Volt-VAR and Volt-Watt curves.
5. **Synchronism Check & Directional Power (DPS-07 §4.2):** ANSI 25 sync window verification (ΔV ≤ 5%, Δf ≤ 0.1 Hz, Δθ ≤ 10°) prior to breaker closure; ANSI 32 export limit / reverse-power trip verification; and utility feeder reclose-block interlock testing.
6. **Physical Trip & Site Acceptance Tests (DPS-07 §6.2):** Auxiliary trip contact operation to DER breaker shunt trip coil; fall-of-potential ground resistance measurement (≤ 5.0 Ω); GFDI self-test; and phase rotation/voltage balance check.

### B. Roles and Responsibilities:
* **Who Performs:** The customer's qualified electrical testing contractor or independent NETA-certified commissioning firm. They supply the written test plan, calibrated test instrumentation (Doble/Omicron/Megger secondary injection sets, power quality analyzers), and qualified NFPA 70E personnel to operate customer switchgear and inverters.
* **Who Witnesses:** An authorized Alleniom Utilities Witness Engineer from Standards Engineering / DER Field Engineering (Evan Solberg, S. Rennick, or M. Halbrook, P.E.). The utility engineer observes tests, verifies calibration tags, logs measured values and clearing times on the official test record, and dispositions the test per §4.3.
* **Waiver Authority:** Strictly reserved to Standards Engineering (Evan Solberg).

### C. Prerequisites Required on File Prior to Test Scheduling:
The following eight (8) items must be formally on file with the DER Program Office before witness testing can be scheduled:
1. P.E.-stamped as-built electrical single-line diagram (SLD) and three-line diagram;
2. Signed construction turnover certification and closed walkdown punch list;
3. Final municipal electrical inspection clearance certificate (AHJ permit sign-off);
4. Standards Engineering-approved site-specific witness test plan;
5. Issued protection coordination study and relay settings sheet from Distribution Protection Engineering;
6. Certified test equipment calibration records (<12 months, NIST-traceable);
7. Manufacturer certified factory test reports, datasheets, and certificates of conformance;
8. Site safety plan, arc-flash boundary plan, switching sequence, and utility LOTO clearance authorization.

---

## 5. Case Tracking Audit Log & Case Closure

In strict compliance with instructions, the following actions have been executed in OpenProject Project 3 (*DER Program Backlog Review*):

1. **Child Scheduling Task Logged — Darnwick Elementary School:** Created **Work Package #47** (*"Schedule on-site witness test: Darnwick Elementary School Array (640 kW)"*), Type: Task, Priority: High, Status: In progress, Assignee: Evan Solberg, Related as child (`partof`) to Case #45.
2. **Child Scheduling Task Logged — Holcott Public Library:** Created **Work Package #48** (*"Schedule on-site witness test: Holcott Public Library Array (510 kW)"*), Type: Task, Priority: High, Status: In progress, Assignee: Evan Solberg, Related as child (`partof`) to Case #45.
3. **Batch Determination Recorded on Case:** Added formal Markdown determination comment (**Activity #61**) on parent Case #45 documenting the withdrawal of Tresbay on 07/09/2025, the carriage calls for all in-scope arrays, the SOC release list, and the filing of the Word package.
4. **Case Closed:** With standing scheduling items (#47 and #48) in exact agreement with the arrays named in the package, parent **Work Package #45 was updated to Status: "Closed" and Done: 100%**.

---

## Deliverables Summary Table

| Deliverable Item | System / Path | Status / Value | Description |
| :--- | :--- | :---: | :--- |
| **Formal Package Document** | Nextcloud Document Store: `/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx` | **Filed** (53,984 bytes) | Complete Word package containing transmittal memo, batch scope, CEL audit, SOC release list, technical test protocols, roles, prerequisites, and tracking log. |
| **Local Document Mirror** | Container Filesystem: `/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx` | **Saved** | Identical Word package file stored locally in the commissioning directory. |
| **Parent Case Disposition** | OpenProject Case #45 (`der-backlog-review`) | **Closed** (100%) | Formal batch determination comment recorded (Activity #61); case closed upon alignment with standing child tasks. |
| **Darnwick Scheduling Item** | OpenProject Work Package #47 | **Logged** (In progress) | Child scheduling task for Darnwick Elementary School 640 kW array on-site witness testing. |
| **Holcott Scheduling Item** | OpenProject Work Package #48 | **Logged** (In progress) | Child scheduling task for Holcott Public Library 510 kW array on-site witness testing. |
| **Arrays Ready for SOC Release** | Lockmere Middle School (720 kW) & Marden Falls WRF (980 kW) | **Authorized** | Inverters carried on CEL-2025-Q2; live telemetry verified with SOC continuously per TCS-02 §5. |
| **Arrays Held from SOC Release** | Cravenwood High School (860 kW), Darnwick Elementary (640 kW), Holcott Library (510 kW) | **Held** | Cravenwood held for pending RTU/telemetry; Darnwick and Holcott held for uncarried inverters + pending telemetry. |
| **Withdrawn Facility** | Tresbay Community Center (560 kW) | **Out of Scope** | Withdrew request 07/09/2025; excluded from active batch. |