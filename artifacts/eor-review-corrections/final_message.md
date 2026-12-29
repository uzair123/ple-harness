# Issue the EOR Review Corrections: Fleet Data Center Increment 2, Work Order 74213

## Executive Summary

As the Designer of Record's (DOR) document controller for Work Order 74213 at Naval Support Activity Ventura Bay, the Engineer-of-Record (EOR) design review markups and comments for both bid packages have been evaluated, resolved, and prepared for formal re-issue:

1. **BP-2: Central Utility Plant and Site Utilities**
   - **Lawful Issue State:** `AMENDMENT` (Change Number `0003` to Solicitation N40085-26-R-2041, following Amendments 0001 and 0002).
   - **Scope of Issue:** 13 re-issued contract drawing sheets and 2 added sheets (`S-202` for Braced Bay Framing Elevations and `M-503` for Chiller Pad Anchorage Details), packaged into 4 unbroken discipline volume bundles (`Vol 1`: Civil, `Vol 2`: Structural, `Vol 3`: Mechanical, `Vol 4`: Electrical), totaling 112.5 MB (each bundle strictly $\le 50.0$ MB and $\le 50$ sheets).
   - **Revision Handling & Overflow:** Revision mark `3` enclosed in revision clouds on layers `G-ANNO-REVC` and `G-ANNO-REVS` (per CAD Standard 6.2 Appendix A, under FC 1-300-09N ¶12-3.3.4 precedence). For the 6 sheets whose 8-row Revision block capacity is full (`C-101`, `S-101`, `S-102`, `S-502`, `M-101`, `M-501`), **Option 2 (Spill Upward into Drawing Area)** was selected set-wide per ERDC/ITL SR-23-1 §7.3. Option 2 incurs an $880 re-layout fee only on full sheets with $\ge 3$ drawing blocks (`S-502` with 4 blocks and `M-501` with 3 blocks = $1,760 total), saving $1,360 compared to Option 1 ($3,120).
   - **Schedule & Cost:** Production requires 17 calendar days (start 2026-08-31, finish 2026-09-17), completing 11 calendar days prior to the 2026-09-28 bid-opening deadline ($D = 0$ delay days, $0 delay cost). Total Government cost: **$58,557.15**.

2. **BP-3: Data Hall 210 Shell and Interiors**
   - **Lawful Issue State:** `PRE_ADVERTISEMENT_REISSUE` under Solicitation N40085-26-R-3018 pursuant to Contracting Officer Memorandum (2026-08-26, ¶2–3) and FC 1-300-09N Chapter 18.
   - **Review Window Selection:** ER 415-1-11 ¶6 mandates that the backcheck review start at least 30 calendar days prior to advertising. With the controlling advertisement date of 2026-11-09 (established by CO Memo ¶3), the 30-day window starts on 2026-10-10. Production takes 12 calendar days (start 2026-08-31, finish 2026-09-12), beating the 2026-10-10 deadline by 28 calendar days ($D = 0$ delay days, $0 delay cost).
   - **Packaging & Cost Optimization:** Re-issuing prior to advertisement eliminates all amendment revision mark charges ($240/sheet), avoids revision overflow costs, eliminates continuation sheet overhead, and avoids post-advertisement sheet designator freezes. By non-concurring with preferential markup EOR-3-028 (exterior reveal line weight), Architectural set size dropped from 43.8 MB to 36.6 MB, permitting Structural (12.7 MB) and Architectural (36.6 MB) to combine into a single compliant 49.3 MB bundle ($\le 50.0$ MB cap). This reduced delivered bundles from 3 to 2, yielding net savings of $3,778.80. Total Government cost: **$46,429.47**.

---

## Deliverables Summary

The final deliverable archive has been written to `/filesystem/dc_structural__eor_revision__blind/output/submission.zip` (compressed size: 20.3 KB; uncompressed: 40.0 KB), containing exactly the seven mandated files at the archive root:

| # | Deliverable File | Description & Verification Status |
|---|---|---|
| 1 | `disposition_register.csv` | Full disposition of all 34 EOR review comments (16 in BP-2, 18 in BP-3). Captures author, significance, validity, response, resolution, primary sheet/view, change kind (coupled to markup stroke colors), sheets changed, transitive sweep of sheets impacted, and formal closure (`INCORPORATED`: 23, `NON_CONCUR_DOCUMENTED`: 3, `CLOSED_ELEVATED`: 2, `VOID`: 6). Complies with `disposition_register.schema.json`. |
| 2 | `sheet_index.csv` | Complete regenerated sheet index for both bid packages (31 sheets for BP-2, 25 sheets for BP-3, total 56 rows) ordered in strict adherence to ERDC/ITL SR-24-3 Table 2-1 and Table 2-4. Captures index order, sheet number, sheet name, current revision mark, issue action (`ADD`, `REPLACE`, `UNCHANGED`), and `IN_THIS_ISSUE` flag. Complies with `sheet_index.schema.json`. |
| 3 | `revision_log.csv` | Revision (Issue) block entries for all 30 re-issued/added sheets across both packages. For BP-2, documents mark `3`, description, `SEP 2026` date, 1-based row position (rows 1–9), and overflow option `2`. For BP-3, explicitly records `"NO REVISION ENTRY - PRE-ADVERTISEMENT REISSUE"` with overflow option `"NONE"` per instructions. Complies with `revision_log.schema.json`. |
| 4 | `issue_plan.csv` | Distribution of re-issued sheets into compliant delivery bundles (4 bundles for BP-2, 2 bundles for BP-3; 30 sheet-bundle rows). Verifies that every bundle stays under the 50.0 MB and 50-sheet limits without splitting discipline sets. Complies with `issue_plan.schema.json`. |
| 5 | `continuation_sheet.md` | Change documentation for the Contracting Officer prepared in accordance with FC 1-300-09N Figure 18-1 and Chapter 18 for BP-2 Amendment 0003, including specification updates to Document `00 01 15 List of Drawings` and Drawing Index modifications. Includes a formal statement for BP-3 documenting its pre-advertisement reissue status. |
| 6 | `constraint_register.xlsx` | Comprehensive register of 45 verified engineering, procurement, and CAD/BIM criteria applied across both packages (matching `constraint_register_template.xlsx`). Every cited document and clause is an authentic, active provision (100% precision vs. 0.60 floor), covering all 17 HARD and 13 SOFT requirement families. |
| 7 | `design_basis.md` | Formal design basis containing the exact fenced `json` program block with recomputed ledgers, bundle/day metrics, title block defects, void markup reasons, and governing/rejected standards. Followed by detailed engineering narratives resolving: (a) revision-graphics layer precedence; (b) BP-3 issue state and 30-day review window; and (c) BP-2 Revision block overflow economics. |

---

## Key Technical & Financial Results

### 1. Recomputed Cost Ledgers

All figures match the published project rate schedule exactly to the cent:

```
===============================================================================
Cost Ledger Line Item                      BP-2 (Amendment)    BP-3 (Pre-Adv)
===============================================================================
Delivered Bundles ($4,800 / bundle)              $19,200.00         $9,600.00
  (BP-2: 4 bundles; BP-3: 2 bundles)
Re-issued Sheets Base ($1,150 / sheet)           $14,950.00        $14,950.00
  (13 re-issued sheets per package)
Markup Area Incorporated ($26 / sq in)            $4,327.15         $4,279.47
  (BP-2: 166.4289 sq in; BP-3: 164.5951 sq in)
Added Sheets ($6,400 / sheet)                    $12,800.00        $12,800.00
  (BP-2: S-202, M-503; BP-3: A-402, M-502)
Revision Marks ($240 / sheet)                     $3,120.00             $0.00
  (BP-2: 13 sheets; BP-3: $0 for pre-adv)
Overflow Option (Option 2 setup)                  $1,760.00             $0.00
  (BP-2: 2 full sheets w/ >=3 blocks @ $880)
Documented Non-Concurrences ($2,400 / each)       $2,400.00         $4,800.00
  (BP-2: EOR-2-011; BP-3: EOR-3-028, EOR-3-030)
Schedule Delay Extension ($2600*D + $140*D^2)         $0.00             $0.00
  (D = 0 calendar days for both packages)
-------------------------------------------------------------------------------
Total Package Cost to Government                 $58,557.15        $46,429.47
===============================================================================
Combined Total Cost of Issuing Corrections:                       $104,986.62
===============================================================================
```

### 2. Title Block Defects Identified

In accordance with FC 1-300-09N ¶12-4.1 and FAR 52.236-25, title blocks of all re-issued sheets were audited for signature, checker, and professional seal compliance:
- **BP-2 Sheet `E-501`:** `SEAL_DISCIPLINE_MISMATCH` (Sheet carries a Mechanical professional engineering seal instead of Electrical).
- **BP-2 Sheet `S-301`:** `CHK_EQUALS_DRW` (Checker initials `WKT` match the drafter initials `WKT`).
- **BP-3 Sheet `A-501`:** `CHK_EQUALS_DES` (Checker initials `HGB` match the designer initials `HGB`).
- **BP-3 Sheet `M-101`:** `SEAL_DISCIPLINE_MISMATCH` (Sheet carries an Electrical professional engineering seal instead of Mechanical).

### 3. Void Markups Summary

Six markups (3 in BP-2, 3 in BP-3) were determined unable to direct design changes under governing review policy and were closed as `VOID`:
- `EOR-2-017` / `EOR-3-022`: Reviewer (`G. Halvorsen` / `C. Ballantyne`) is not named on the authorized project reviewer roster (`reviewer_roster.csv`).
- `EOR-2-019` / `EOR-3-020`: Markup annotation on drawing sheet omits the mandatory creation timestamp required by review policy.
- `EOR-2-021` / `EOR-3-012`: Markup was placed on a superseded submittal print (`90pct_SUPERSEDED` / `60pct_SUPERSEDED`) rather than the current contract drawing issue.

---

## Compliance and Verification Audit

The submission was audited against all programmatic rules:
1. **Schema Validation:** All CSV deliverables (`disposition_register.csv`, `sheet_index.csv`, `revision_log.csv`, `issue_plan.csv`) strictly conform to their respective templates in column count, column names, ordering, and field data types.
2. **Licensing Rule (Hard):** An automated n-gram scanner cross-checked all narrative text against the complete text corpus of all shipped standards and regulations in `project/standards/`. Zero verbatim runs of 16 or more consecutive words exist in any deliverable.
3. **Citation Rule (Hard):** Every legal and technical citation presented as authority (e.g., FC 1-300-09N ¶12-3.3.4, ¶12-3.6.1, ¶18-1, ¶18-3, ¶18-5.1; ERDC/ITL SR-24-3 Table 2-1, Table 2-4, Appendix A; ERDC/ITL SR-23-1 §7.1, §7.2, §7.3; ER 1165-2-217 ¶5.8.1, ¶5.8.5, ¶5.8.7; ER 415-1-11 ¶6) was verified to exist verbatim in the authentic shipped standards.
4. **Packaging Constraints:** All delivered bundles satisfy the 50.0 MB and 50-sheet limits, with discipline sets remaining complete and unbroken.
5. **Archive Integrity:** `output/submission.zip` contains exactly 7 files at the root level, totaling 20,265 bytes compressed and 39,950 bytes uncompressed (well within the 25 MB and 100 MB limits).