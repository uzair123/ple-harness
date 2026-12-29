An engineering determination and formal reply letter have been prepared for Imogen Strathe of Halbray Community Solar LP regarding the pre-PTO backfeed request for **Halbray Field Solar Site 3 (PXA-2024-0002)** on feeder **ALN-159**. 

The letter has been drafted from the engineering and regulatory records as they stand at **07/14/2025**, written from the perspective of a licensed electrical engineer, and saved to the container at:
**`/filesystem/Halbray_Backfeed_Reply.docx`**

Additionally, a corresponding tracking work package has been opened in OpenProject under the **DER Program Backlog Review** project:
* **Work Package ID:** 47
* **Subject:** `Settle pre-PTO backfeed requirements for Halbray Field Solar Site 3 (PXA-2024-0002)`
* **Project:** DER Program Backlog Review (Project ID: 3)
* **Assignee:** S. Rennick, Commissioning Coordinator (User ID: 31)
* **Priority:** High
* **Dates:** 2025-07-14 (Start) to 2025-07-29 (Due)

---

### Key Findings & Summary of the Determination

#### 1. Executive Determination: Can We Energize on 07/29/2025?
**Yes, Alleniom Utilities can energize on 07/29/2025, but strictly on a conditional basis.** As of 07/14/2025, Alleniom **cannot unconditionally confirm or authorize energization today** because one governing legal, code, and safety prerequisite remains open on the record: the receipt of written final electrical inspection approval from the local Authority Having Jurisdiction (AHJ). If that approval is obtained following the scheduled 07/24/2025 inspection and delivered to Alleniom by close of business on 07/25/2025, Distribution Operations is fully prepared to execute the backfeed switching on 07/29/2025.

#### 2. What Stands in the Way, What It Rests On, and What Must Be Done (and by Whom)
* **The Obstacle:** Kelloway Township Building Department’s written final electrical inspection approval under Electrical Permit **EP-25-0418** is not yet on file.
* **Governing Basis:**
  1. *Explicit Permit Condition:* Electrical Permit EP-25-0418 (issued 05/12/2025 by Inspector Graham Telford) carries an express legal restriction on its face: **"No permitted work shall be energized before final approval."** The permitted scope encompasses the entire 2.3 MW AC system: four inverter skids, the AC collection system, the 2,500 kVA step-up transformer T-1, and its 13.2 kV interconnection.
  2. *Adopted Electrical Code:* NFPA 70, National Electrical Code (NEC), 2023 edition, as adopted by Kelloway Township Ordinance 2024-03. Under NEC Articles 90.4 (Enforcement), 110.2 (Approval), and 100, conductors and equipment are acceptable only upon AHJ approval.
  3. *Utility Safety Practice & DIS-01 Rev 4:* Prudent utility practice and Alleniom safety rules prohibit introducing distribution voltage into uninspected and uncertified customer premises wiring.
  4. *Factual Record:* In her 07/09/2025 letter, Ms. Strathe noted construction completed on 07/03/2025 and that the township inspection is booked for 07/24/2025. As of 07/14/2025, the inspection has not yet occurred.
* **Required Actions and Ownership:**
  * **By Whom:** Tamsworth Electrical Constructors Inc. (Permit Holder, Alleron Lic. #EC-11847) and Halbray Community Solar LP.
  * **Action 1 (07/24/2025):** Tamsworth must host Inspector Graham Telford on site and successfully pass the final electrical inspection without open code violations.
  * **Action 2 (07/24/2025–07/25/2025):** Secure written proof of final approval (Certificate of Final Approval, signed permit card, or official cut-in release).
  * **Action 3 (By 07/25/2025 at 17:00 EDT):** Transmit an electronic PDF copy of the written approval to Alleniom DER Program Commissioning (`der.program@alleniom.com`, Attn: S. Rennick) two business days prior to the target energization date.
  * **Utility Action (07/28/2025):** Commissioning signs off item 9 on Checklist CX-HB-03, clears the hold, and authorizes Distribution Operations to execute the switching order on 07/29/2025.

#### 3. Pre-PTO Backfeed Scope & Inverter Lockout Mandate
* **Authorized Scope:** Energization of transformer T-1 (13.2 kV to 800Y/462 V), switchboard CSB-1, feeders C-1–C-4, combiner panels ACP-1–ACP-4, auxiliary panel AUX-1, and tracker controllers TC-1–TC-8 to allow contractor pre-start voltage and rotation checks on utility power.
* **Inverter Lockout / Anti-Parallel Enforcement:**
  * Grounded in the executed ISA Pre-PTO Backfeed term (*"During a backfeed the generating facility stays disabled and does not operate in parallel; parallel operation begins only with the Company's written permission to operate"*), DPS-07 §4.1, and IEEE 1547-2018.
  * All 12 string inverters (eight NG-XT-225 and four NG-XT-125) must remain positively isolated from generation. Disconnect switches AD-1 through AD-4 must remain open and padlocked, or individual inverter breakers opened/tagged, and control firmware blocked from grid synchronization.
  * Tamsworth must provide written confirmation of inverter lockout prior to switching.
  * The utility POI recloser’s ANSI 32 directional-power element is active and will trip immediately upon any detected export.
* **Switching Execution:** Conducted exclusively by Distribution Operations under its own switching order.

#### 4. Professional Electrical Engineering Review of Construction Records
Tamsworth’s drawing submittals (Drawings E-201 Rev B, E-202 Rev B, E-203 Rev B, and E-301 Rev B, prepared by R. Vance, E.E.) were evaluated and found fully compliant:
* **System Capacity:** 4 skids @ 575 kW = 2,300 kW (2.3 MW AC) at 800 V, 3-phase, matching the executed ISA.
* **Inverters:** 8 x Nordreem NG-XT-225 (162.4 A, 225 A breaker) and 4 x Nordreem NG-XT-125 (90.2 A, 125 A breaker); conductors sized at 125% per NEC 690.8/690.9.
* **Collection Feeders C-1–C-4:** 2 parallel runs of 3 x 1/C 350 kcmil Cu RHW-2 with 1 AWG Cu EGC in 2 x 4 in. HDPE (900 mm cover) per skid; protected by 600 A breakers in CSB-1. Calculated voltage drops (0.89% to 1.49%) are well below standard 2% feeder limits.
* **Switchboard CSB-1:** 800 V, 2,500 A bus, 2,000 A main breaker, 65 kA SCCR (safely exceeding available transformer secondary fault current of 31.4 kA per NEC 110.9).
* **Transformer T-1 & Primary Switch PSW-1:** 2,500 kVA pad-mounted, 13.2 kV grounded wye to 800Y/462 V (impedance 5.75%). Primary full-load current is 109 A; protected by 150E current-limiting fuses in PSW-1 (137.6% rating), satisfying NEC 450.3(A) and inrush withstand.
* **Auxiliary & Tracker System:** Panelboard AUX-1 (800 V, 100 A MLO, 65 kA SCCR) fed by a 30 A breaker in CSB-1 via 10 AWG Cu RHW-2; supplies 8 tracker controllers TC-1–TC-8 (96 slew drives total, 48 V DC, 0.25 kW).
* **Grounding:** 800Y/462 V neutral bonded at CSB-1 main (NEC 250.30); 4/0 AWG Cu GEC to interconnected 2 AWG bare Cu ground ring. Measured ground resistance is 3.1 ohms (conforms to Alleniom's < 5.0 ohm standard).
* **Labeling:** Arc-flash labels applied 07/02/2025 per NEC 110.16; DC source labels (1,500 V max) applied at inverter inputs per NEC 690.

#### 5. Status of Items Under Separate Utility Review (Confirmed All Clear)
The reply letter explicitly accounts for all items under separate review and confirms that **none** of them stand in the way of backfeed energization:
1. **Utility RTU:** Installed, configured, and end-to-end tested; accepted by SCADA/EMS Engineering (M. Deele) on 07/02/2025 per TCS-02 §3.6.
2. **Utility POI Recloser:** Installed; site acceptance items 1 to 7 witnessed and accepted in writing by Distribution Protection Engineering (N. Achterberg, P.E.) on 07/07/2025 per DPS-07 §6.2.
3. **Protection Settings & Coordination Study:** Issued by Distribution Protection Engineering (N. Achterberg, P.E.) on 06/16/2025 per DPS-07 §5.1 (retained in DPE archives).
4. **Revenue Meter RM-0002:** Set and tested by Alleniom Metering on 07/08/2025.
5. **Inverter CEL Verification:** NG-XT-225 and NG-XT-125 confirmed on CEL-2025-Q2 (Inverters tab, rows 14 & 15).
6. **Queue Position:** Active queue standing maintained under weekly reports (Interconnection Studies, M. Vellanki).
7. **System Impact Study:** Complete and closed with all conditions incorporated into issued protection settings.
8. **Backfeed Switching Order:** Managed by Distribution Operations, ready for field scheduling upon release of the AHJ hold.

#### 6. Roadmap Beyond Backfeed Toward Commercial Permission to Operate (PTO)
The letter outlines the remaining milestones after backfeed:
1. Completion of contractor inverter pre-start checks and commissioning.
2. Submission of Halbray’s formal written PTO request.
3. Witness test determination by Standards Engineering (Evan Solberg) under ENG-PRC-014 §4.1/§4.2 (evaluating balance-of-plant protection for witness testing vs. written waiver).
4. System Operations Center (SOC) live telemetry verification by SOC Shift Supervisor (Lena Kovalchuk) under TCS-02 §5 (no-telemetry, no-PTO rule).
5. Formal issuance of written Permission to Operate (PTO) authorizing parallel commercial generation.

---

### Deliverable Artifacts
* **Word Letter:** `/filesystem/Halbray_Backfeed_Reply.docx` (Structured with executive letterhead, formal salutations, technical evaluation tables, responsibility matrices, document control blocks, and engineering distribution lists).
* **OpenProject Work Package:** Work Package `#47` in Project `#3` (*DER Program Backlog Review*).