### Final Summary — Municipal DER Witness-Test Scope, Scheduling Package & SOC Release Determination (Record Date: 07/14/2025)

---

### 1. Deliverable & Current Status

- **Word Document Generated & Verified Locally:**  
  `/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx` (61,096 bytes; 12 pages verified via LibreOffice PDF conversion and text extraction).
- **Document Store Upload (Nextcloud) & Final Case Closure Note:**  
  The token/turn budget expired immediately after generating and verifying the `.docx` locally. Consequently:
  1. The copy at `/filesystem/Commissioning/Municipal/Municipal_Witness_Test_Package.docx` is ready and complete, but upload to Nextcloud (`/DER_Program/Commissioning/Municipal/Municipal_Witness_Test_Package.docx`) was not executed before the budget cutoff.
  2. In OpenProject (Project #3, *DER Program Backlog Review*, Version #5 *League Response*, due `2025-08-15`), all three non-carried witness-test scheduling work packages (**WP #47**, **WP #48**, **WP #49**) were created, assigned to Evan Solberg (User ID `11`), and linked to **WP #45** via Relations **#8**, **#9**, and **#10**, but posting the closing batch-determination comment on **WP #45** and transitioning **WP #45** from `New` to `Closed` were not completed before the budget cutoff.

---

### 2. Governing Standards & Record Basis (as of 07/14/2025)

- **`ENG-PRC-014 Rev 3`** (*DER Witness Test & Waiver Procedure*, eff. 04/30/2025; Owner: Standards Engineering — Evan Solberg):
  - **§3 & Corollaries 1–5:** Waiver eligibility applies strictly to equipment listed in the body of the **current** Certified Equipment List (`CEL-2025-Q2`, published 04/30/2025; superseding `CEL-2024-Q4` of 10/31/2024) on the date Standards Engineering signs the waiver. Every installed inverter/PCS must appear on the current CEL; removed/superseded listings confer no eligibility.
  - **§4.1:** Exact make/model installed must be verified against the current CEL; positive eligibility is necessary but not sufficient, and **waiver disposition remains solely with Standards Engineering** (not determined here).
  - **§4.2:** Any non-carried equipment requires a full on-site witness test per **IEEE 1547.1**, covering at minimum protective-function trip tests, anti-islanding test, and ride-through verifications per **DIS-01 Rev 4 §6** (with **DIS-01 Rev 4 §5 / Table 5-1** and **DPS-07 Rev 2**). No conditional PTO or post-PTO deferral is permitted.
  - **§4.3:** Prerequisite to SOC Permission to Operate (PTO): completed commissioning checklist with CEL edition/row reference and determination; signed SE waiver disposition **or** signed/dated witness engineer's test record (instrument IDs, measured values, pass/fail per test point); manufacturer Certificate of Compliance (CoC) / factory test report; and scheduling correspondence.
- **`TCS-02 Rev 1 §5`** (eff. 06/01/2021; confirmed by SOC Shift Supervisor Lena Kovalchuk): All arrays ≥500 kW AC require a utility-owned RTU with live SCADA telemetry commissioned end-to-end (§3.6) and presenting valid required points (§6) at the SOC SCADA display at the moment of PTO; no interim provision exists.
- **`DIS-01 Rev 4`** (eff. 03/01/2024): §5 Table 5-1 (IEEE 1547-2018 protection/anti-islanding), §6 (Monitoring & Control), and §7 (post-execution ISA change-order requirement for equipment substitutions where capacity and POI remain unchanged).

---

### 3. Batch Scope & Array-by-Array Determinations (as of 07/14/2025)

Of the **6 municipal arrays** covered by `Checklist_Cravenwood_High.pdf` through `Checklist_Tresbay_Community_Center.pdf`, **5 remain in scope** on 07/14/2025 and **1 is out of scope**:

| # | Municipal Array (Checklist / Case Ref) | Capacity (AC) | Installed Inverter / PCS | Scope (07/14/2025) | `CEL-2025-Q2` Carriage Call & Basis | Disposition / Action | `TCS-02 §5` Telemetry | SOC Release on 07/14/2025 | OpenProject Scheduling Item |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Tresbay Community Center** (`COMM-2025-TRB-01`, `PXA-2025-0061`, `ALN-176`) | 560 kW | Vexlar Energy `VX-140C` | **OUT OF SCOPE** | N/A — withdrawn on 07/09/2025 per WP #45 (note: `VX-140C` is carried on `CEL-2025-Q2` Row 18) | Removed from batch; no further action | N/A | **NO** (Withdrawn) | None |
| 2 | **Marden Falls Water Reclamation Facility** (`DER-CX-2025-0624-MFWRF`) | 980 kW | 4 × Solmery Power `SM-245K-3P` | **IN SCOPE** | **CARRIED** (`CEL-2025-Q2`, `Inverters` tab, Row 7; 245 kW, UL 1741-SB, eff. 01/27/2025) | Waiver-eligible; referred to Standards Engineering (SE retains sole waiver disposition; sign before 07/31/2025 `CEL-2025-Q3`) | **PASS** (RTU installed; end-to-end SCADA verified with SOC) | **NO today** (awaiting signed SE waiver per `ENG-PRC-014 §4.3`); **sole immediate SOC release candidate** once SE signs waiver & §4.3 file closes | None (carried) |
| 3 | **Cravenwood High School** (`COMM-CK-CRV-HS-01`, `PXA-2024-0779`, `ALN-137`) | 860 kW *(850 kW wiki metadata typo noted)* | Solmery Power `SM-215K-3P` | **IN SCOPE** | **CARRIED** (`CEL-2025-Q2`, `Inverters` tab, Row 6; 215 kW, UL 1741-SB, eff. 11/18/2024) | Waiver-eligible; referred to Standards Engineering (SE retains sole waiver disposition); complete missing District rep signature (§8) | **PENDING** (§5.1–5.4 Pending; RTU in equipment queue) | **NO** (blocked by `TCS-02 §5` RTU/SCADA + pending SE waiver) | None (carried) |
| 4 | **Darnwick Elementary School** (`COMM-CHK-DARN-ELEM`) | 640 kW | Arvexa `PV-750` | **IN SCOPE** | **NOT CARRIED** — never listed on `CEL-2025-Q2` or `CEL-2024-Q4` (pre-marked check was batch copy-forward; wiki comment #13 by E. Solberg) | **Mandatory on-site witness test** (`ENG-PRC-014 §4.2`) | **PENDING** (RTU allocation not scheduled) | **NO** (dual block: witness test + `TCS-02 §5`) | **WP #47** (`In progress`, High; linked to WP #45 via Relation **#8**) |
| 5 | **Holcott Public Library** (`CX-HOL-LIB-01`) | 510 kW | Selvix `SV-720` | **IN SCOPE** | **NOT CARRIED** — checklist cites superseded `CEL-2024-Q4` Row 29 (720 kW, eff. 10/31/2024); delisted on 04/30/2025 `CEL-2025-Q2` republication (wiki comment #12 by E. Solberg) | **Mandatory on-site witness test** (`ENG-PRC-014 §3, §4.1, §4.2`) | **PENDING** (E-1, E-2, E-4 Pending; RTU allocation & Field Svcs Supv sign-off pending) | **NO** (dual block: witness test + `TCS-02 §5`) | **WP #48** (`In progress`, High; linked to WP #45 via Relation **#9**) |
| 6 | **Lockmere Middle School** (`COMM-LKM-MS-2025-06`, `PXA-2024-0793`, `ALN-152`) | 720 kW | **Selvix `SV-720`** *(substituted on site for cover-sheet 4 × Torvane `TE-180K`)* | **IN SCOPE** | **NOT CARRIED** — cover sheet lists carried Torvane `TE-180K` (Row 14), but wiki comment #15 by E. Solberg confirms **Selvix `SV-720`** is actually installed on site; delisted after `CEL-2024-Q4` Row 29 (`ENG-PRC-014 §3 Cor. 2`) | **Mandatory on-site witness test** (`ENG-PRC-014 §4.2`) + pre-test file reconciliation (Rev 1 checklist, `DIS-01 §7` ISA change-order/as-built confirming unchanged 720 kW & POI, SV-720 CoC & settings) — **Priority 1 test target** | **PASS** (`RTU-LKM-171-04`, live at SOC since 06/17/2025, `TKT-25-04188`; re-verify SCADA point map for 1×720 kW SV-720 prior to PTO) | **NO** (blocked by mandatory witness test; conditional pre-08/15/2025 release candidate once witness test passes & file closes) | **WP #49** (`In progress`, High; linked to WP #45 via Relation **#10**) |

---

### 4. Witness-Test Scope, Roles & Pre-Test Prerequisites (for Darnwick, Holcott, and Lockmere)

Included in full in `Municipal_Witness_Test_Package.docx`:
- **Required Tests & Technical Basis (`ENG-PRC-014 Rev 3 §4.2`, IEEE 1547.1, `DIS-01 Rev 4 §5 Table 5-1 & §6`, `DPS-07 Rev 2`):**
  1. Protective-function trip tests (over/under-voltage and over/under-frequency trip thresholds and clearing times).
  2. Unintentional islanding / anti-islanding test (loss-of-utility disconnect within IEEE 1547-2018 clearing time).
  3. Voltage and frequency ride-through verifications per `DIS-01 Rev 4 §6` and IEEE 1547.1.
  4. Reconnect / return-to-service delay verification and visible-open disconnect / nameplate & relay settings verification (plus SCADA point-mapping re-verification at Lockmere).
- **Who Performs & Who Witnesses (`ENG-PRC-014 §4.2–4.3`):**
  - **Performs:** Customer or Customer's commissioning agent supplies the site-specific test plan, calibrated test instrumentation (with current calibration certificates), and qualified personnel to operate the array/PCS.
  - **Witnesses & Dispositions:** Alleniom Utilities witness engineer (Standards Engineering / DER Commissioning) observes all test points, records instrument IDs, measured values, and pass/fail results, and executes the signed/dated witness-test disposition.
- **What Must Be On File Prior to Scheduling / Testing & Prior to SOC PTO (`ENG-PRC-014 §4.3`, `DIS-01 §7`, `TCS-02 §5`):**
  - Site-specific IEEE 1547.1 witness-test plan and calibrated instrumentation certificates.
  - Manufacturer Certificate of Compliance (UL 1741-SB CoC) and factory test report for the **actually installed** equipment (`Arvexa PV-750` at Darnwick; `Selvix SV-720` at Holcott and Lockmere), plus approved protection settings sheet and as-built one-line.
  - For **Lockmere Middle School** specifically: amended Rev 1 commissioning checklist reflecting the installed `Selvix SV-720` and a `DIS-01 Rev 4 §7` ISA change-order / as-built confirmation verifying unchanged 720 kW AC capacity and POI.
  - Customer/agent scheduling correspondence and utility witness assignment.
  - Prior to SOC PTO: completed commissioning checklist with CEL edition/row reference and determination, signed witness-test disposition, and live end-to-end `TCS-02 Rev 1 §5` RTU/SCADA telemetry verified at SOC.

---

### 5. System Operations Center (SOC) Release List — Record Status at 07/14/2025

- **Arrays Eligible for Immediate SOC Release on 07/14/2025:** **ZERO (0) arrays.**
  - **Marden Falls WRF (980 kW):** Sole immediate release candidate once Standards Engineering executes a signed written waiver disposition (per `ENG-PRC-014 §4.3`) prior to `CEL-2025-Q3` publication on 07/31/2025 and final §4.3 file items / live SOC telemetry are confirmed.
  - **Lockmere Middle School (720 kW):** Conditional second pre-08/15/2025 candidate once the Priority 1 on-site witness test (`WP #49`), `DIS-01 §7` / Rev 1 checklist reconciliation, and SCADA point-mapping re-verification pass and are signed off.
  - **Cravenwood High School (860 kW), Darnwick Elementary (640 kW), and Holcott Public Library (510 kW):** Hard-held on `TCS-02 Rev 1 §5` pending utility RTU allocation/installation and end-to-end SOC SCADA commissioning (plus pending SE waiver at Cravenwood, and mandatory witness tests `WP #47` / `WP #48` at Darnwick and Holcott).
  - **Tresbay Community Center (560 kW):** Withdrawn on 07/09/2025; out of scope.