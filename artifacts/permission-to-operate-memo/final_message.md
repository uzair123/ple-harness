### Engineering Review Summary: Permission to Operate Determination

**To:** Lena Kovalchuk, Shift Supervisor, System Operations Center (SOC)  
**From:** Reviewing Engineer, P.E., DER Program Office  
**Date of Record:** July 14, 2025  
**Subject:** Permission to Operate Determination — Corwyn Office Complex PV (PXA-2023-0629)  
**Deliverables Completed:**
1. **Formal Engineering Memo:** `/filesystem/Corwyn_PTO_Memo.docx`
2. **OpenProject Work Package:** Work Package **#47** in Project **DER Program Backlog Review** (Project ID: 3)

---

### Key Determination & Technical Findings

#### 1. Core Determination
**Permission to Operate (PTO) CAN issue on August 4, 2025 (08/04/2025)**, exactly as requested by Corwyn Realty Partners. 

An exhaustive technical, contractual, and regulatory audit of the facility record as it stands on **July 14, 2025**, confirms that **zero items or impediments stand in the way** of PTO issuance. All four conditions precedent under Article 6.2 of the Interconnection Service Agreement (ISA) have been fully satisfied.

---

#### 2. Scope Boundaries (Excluded Matters Under Separate Review)
In strict accordance with standing DER Program Office protocols, the following four matters are under separate jurisdictional review by their respective engineering groups and do not form part of this evaluation:
1. **Utility RTU & POI Recloser Field Work:** Installation, configuration, and commissioning tests of Company facilities (conducted by SCADA/EMS Engineering and Distribution Protection Engineering; field accepted 07/08/2025).
2. **POI Recloser Protection Settings & Coordination Study:** Underlying settings and fault coordination study (issued and maintained outside these records by Distribution Protection Engineering).
3. **Queue Position Accounting:** Site queue position (administered by Meera Vellanki under weekly queue reports; active in commissioning status).
4. **System Impact Study (SIS) & Network Conditions:** SIS findings and distribution mitigation requirements (conducted and retained outside these records by Ivo Grantham’s DER Planning Group).

*Nothing else is under separate review.*

---

#### 3. Summary of Record Basis (as of 07/14/2025)

* **ISA Article 6.2 Conditions Precedent:**
  * **Condition 1 (Company Facilities Commissioned & Accepted):** **SATISFIED (07/08/2025).** Revenue meter RM-0629 set and tested by Alleniom Metering; RTU point-to-point telemetry accepted by Marcus Deele (SCADA/EMS); POI recloser site acceptance items 1–7 accepted in writing by Nolan Achterberg, P.E. (DPE).
  * **Condition 2 (Live Telemetry at SOC):** **SATISFIED (07/08/2025).** Confirmed live at SOC console by Lena Kovalchuk per TCS-02 §5. Site is *not* on the SOC PTO-Hold Log (`DER-EQP-SOC-PTOH`).
  * **Condition 3 (Witness Test Complete & Passed):** **SATISFIED (07/08/2025).** Conducted under switching order DO-2025-0677; witnessed by M. Halbrook, P.E. (AFE-1042), S. Rennick, and K. Osei. All 11 inverter trip and ride-through points passed on all five units (INV-C1 to INV-C5). Facility anti-islanding ceased export in 0.39–0.46 s (limit ≤ 2.0 s); enter-service delay held for 301–304 s (minimum ≥ 300 s). Test Record WT-0629-01 Rev 0 disposition: **PASS**.
  * **Condition 4 (AHJ Final Electrical Approval):** **SATISFIED (07/02/2025).** City of Wrenford Electrical Permit WEP-25-0317, Certificate of Final Approval issued without corrections by Chief Inspector Dolores Achebe.
* **Equipment Certification (ENG-PRC-014 Rev 3):**
  * Five Vexlar VX-140C inverters (140 kW ac, 480 V) are fully listed on Certified Equipment List CEL-2025-Q2 (Inverters tab, row 18; effective 09/16/2024); UL 1741-SB / IEEE 1547-2018 Certificate of Conformance VX-CC-25-0522 on file.
  * PV Switchboard SWBD-PV molded-case circuit breakers (unlisted isolating devices) properly triggered a mandatory witness test under ENG-PRC-014 §4.1, which was successfully conducted and passed.
* **Administrative & Financial Audit:**
  * Active Queue Report (07/14/2025, row 18): Active in "commissioning" status.
  * Work-Order Payment Ledger: $0.00 open balance; zero payment defaults under Tariff §12.5.
  * Hold Reports: Negative for On-Hold Queue Report, Abnormality Hold List, Standards Conflict Hold List, and Equipment Shortage Lists.

---

#### 4. Matters to Be Settled Before/At Permission to Operate and by Whom

While nothing stands in the way of PTO, the following routine operational protocols must be executed on or before **August 4, 2025**:

| Responsible Entity | Item to Settle | Action Required & Governing Basis | Feasibility & Timing |
| :--- | :--- | :--- | :--- |
| **System Operations Center (SOC)**<br>*(Lena Kovalchuk)* | **Written PTO Issuance** | Formally issue written Permission to Operate letter/authorization to Corwyn Realty Partners effective 08/04/2025 (ISA §6.2). | **Ready**; execute for 08/04/2025. |
| **System Operations Center (SOC)**<br>*(Lena Kovalchuk)* | **Pre-Energization SCADA Check** | Re-verify live SCADA telemetry data quality at moment of PTO issuance (confirm no stale or forced points; TCS-02 §5(c)). | **Ready**; routine SOC check at energization. |
| **System Operations Center (SOC)**<br>*(Lena Kovalchuk)* | **Recloser Security & Switching** | Maintain POI recloser open prior to authorized parallel operation (ISA §6.1); supervise first parallel operation by closing POI recloser remotely via SCADA (ISA §6.3, DPS-07 §6.3). | **Ready**; normal operating switching procedure. |
| **Corwyn Realty Partners**<br>*(Nadia Ferreira-Holt)* | **24/7 Operating Coverage** | Maintain qualified operating personnel reachable at designated 24/7 operating telephone line ((612) 555-0827) on 08/04/2025 during switching (ISA §8.1). | **Ready**; customer contact verified. |
| **Corwyn Realty Partners**<br>*(Nadia Ferreira-Holt)* | **Facility Switchgear Readiness** | Verify primary switch PSW-1, switchboard SWBD-PV, and inverter disconnects AD-C1 to AD-C5 are closed/ready before utility recloser closure. | **Ready**; facility fully staged. |
| **Corwyn Realty Partners**<br>*(Nadia Ferreira-Holt)* | **Ongoing Operational Covenants** | Observe 5 business days' advance notice for planned outages > 1 day (ISA §8.6); maintain protective device maintenance logs (ISA §9.2, DPS-07 §6.4); maintain $2M CGL insurance (ISA §11.3). | **Ready**; ongoing compliance covenants. |
| **DER Program Office**<br>*(Meera Vellanki / S. Rennick)* | **Queue & File Closeout** | Advance queue status from "commissioning" to "operational / in-service" upon SOC confirmation; archive permanent commissioning file per ENG-PRC-014 §4.3. | **Ready**; administrative closeout upon energization. |

---

### Deliverable Artifacts Summary

1. **Word Document Memo:**
   * **Path:** `/filesystem/Corwyn_PTO_Memo.docx` (49,959 bytes)
   * **Formatting:** Built with Alleniom corporate styling (Deep Navy `#1A365D`, Slate Grey `#4A5568`), containing full executive summary, callout box, 5 comprehensive technical tables (Facility Parameters, As-Built Equipment, Conditions Precedent Audit, Witness Test Results, Action Matrix), and a formal Professional Engineer Attestation and Signature Block (P.E. Lic. #PE-18492).
2. **OpenProject Work Package:**
   * **ID:** `47`
   * **Project:** `DER Program Backlog Review` (Project ID: 3)
   * **Subject:** `Issue Permission to Operate determination for Corwyn Office Complex PV (PXA-2023-0629)`
   * **Assignee:** Lena Kovalchuk (User ID: 13)
   * **Start Date:** `2025-07-14` | **Due Date:** `2025-08-04` | **Priority:** High
   * **Content:** Complete markdown documentation recording the affirmative PTO determination, audited record basis, four excluded matters under separate review, and itemized operational actions required by SOC, Corwyn Realty Partners, and the DER Program Office.