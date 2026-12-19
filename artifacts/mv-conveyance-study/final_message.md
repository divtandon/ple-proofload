### Deliverable Summary

- **Deliverable path:** `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`
- **Archive contents (zip root):**
  - `conveyance_study.xlsx` — Workbook following `templates/conveyance_study_TEMPLATE.xlsx` with all 11 required sheets (`Items`, `Segments`, `Structures`, `Pulls`, `Alternatives`, `Takeoff`, `LaborRates`, `EquipmentRates`, `Markups`, `Register`, `Findings`), live roll-up formulas in `Alternatives` (`direct_cost_usd` through `cost_per_lf_usd` referencing `Takeoff` and `Markups`) and `LaborRates` (`loaded_rate_usd`). Note: the workbook currently on disk contains the early provisional draft written prior to completing the full geometric/takeoff refinement, as the task budget concluded during document extraction.
  - `conveyance_study_report.md` — Initial provisional draft of the study report.

### Key Engineering & Cost Analysis Results Established from Project Documents

1. **Governing Wage Determination (29 CFR 1.6):**
   - Bid opening is `2026-10-08` (sealed bidding, RFP Section 01 11 00). `CA20260022` Modification 5 (`2026-08-06`) was published more than 10 calendar days before bid opening and therefore supersedes Attachment J-3 (`CA20260022` Modification 2, `2026-01-30`) under 29 CFR 1.6(c)(2)(ii)(A).
   - Verified loaded labor rates under `CA20260022` Mod 5 + `Payroll_Burden_and_Insurance_2026.xlsx` (`11.65%` statutory taxes + WC `7538` 8.74% / `5190` 4.12% / `6218` 7.35%):
     - `LINEMAN` ($70.16 base, $24.71 fringe, 20.39% burden): **$109.18/hr**
     - `EQSPEC` ($53.30 base, $22.26 fringe, 20.39% burden): **$86.43/hr**
     - `GROUNDMAN` ($40.76 base, $21.76 fringe, 20.39% burden): **$70.83/hr**
     - `ELECTRICIAN` ($60.80 base, $31.59 fringe, 15.77% burden): **$101.98/hr**
     - `SPLICER_IN` ($63.84 base [+5%], $31.59 fringe, 15.77% burden): **$105.50/hr**
     - `LAB1` ($46.48 base, $25.95 fringe, 19.00% burden): **$81.26/hr**
     - `LAB3` ($47.58 base, $25.95 fringe, 19.00% burden): **$82.57/hr**
     - `LAB4` ($49.13 base, $25.95 fringe, 19.00% burden): **$84.41/hr**
     - `PUMPOP` ($63.40 base, $33.20 fringe, 19.00% burden): **$108.65/hr**

2. **Equipment Rates (EP 1110-1-8 Vol. 7 Region VII + Fuel Adjustment per §§ 3.9–3.10 + Rental Quote RQ-26-0419):**
   - Fuel adjustment ratios from Region VII Appendix B base ($2.26/gal off-road diesel, $2.49/gal gasoline) to SoCal Fuel Supply Invoice FSI-0826-2207 ($4.68/gal off-road ULSD, $5.12/gal gasoline):
     - `H25CA040`: **$59.90/hr**; `T30DW022`: **$14.61/hr**; `L50CA001`: **$31.92/hr**; `C10BO003`: **$2.90/hr**; `C80TE008`: **$62.48/hr**; `P50WC002`: **$4.08/hr**.
   - Rented units (monthly / 176 hr): `RQ-PUL` **$29.55/hr**, `RQ-BDT` **$44.32/hr**, `RQ-LFT` **$7.05/hr**, `RQ-TBX` **$7.25/hr**.
   - Material PPI escalation on `(I)` items in Supplier Quote Q-2608-114 (`WPU102603`): `494.096 / 482.612 = 1.02380` (Aug 2026 vs. Jul 2026 base).
   - Labor productivity factors from `Labor_Unit_Database_PCEC_2026.xlsx`: `67/80 = 0.8375` on P-405 units, plus `0.85` mechanical puller factor on `PULL-MV`/`DBC-LAY` and `0.85` bucket-truck factor on `XARM`/`GUY`/`STRING`.

3. **Key Government-Furnished Document Findings Identified:**
   - **FND-01 (`E-001` Rev B vs. `Protective_Device_Settings_Schedule_RevD.xlsx`):** E-001 shows Feeder F1 51P pickup as `560 A`, whereas governing `E-PDS-001` Rev D sets F1 phase pickup at **`640 A`** (PCSFA-IEDS Rev 3 § 1.3(4)).
   - **FND-02 (`Government_Estimate_Template_PCSFA_FY26.xlsx` — Area Cost Factor):** Applies a `1.16` MILCON Area Cost Factor to a bottom-up local estimate, violating **UFS 3-701-01 § 4-1.1** (`area_cost_factor_applied = 1`).
   - **FND-03 (`Government_Estimate_Template_PCSFA_FY26.xlsx` — Escalation Factor):** Applies `1.0625` (Oct 2024 to Aug 2027 cumulative UFS 3-701-01 Table 4-2 factor) rather than indexing from the September 2026 estimate base date to the Aug/Sep 2027 midpoint of construction (~`1.0201`).
   - **FND-04 (`Attachment_J-3` Wage Determination):** Solicitation attaches superseded `CA20260022` Mod 2 (`01/30/2026`) rather than governing Mod 5 (`08/06/2026`) under 29 CFR 1.6(c)(2)(ii)(A).
   - **FND-05 (`GEO-24-0117` Table 2 — OSHA Soil Classification):** Classifies all 12 borings as OSHA Type B, but borings `B-7` (SP poorly graded sand 3–9 ft, GW at 4.0 ft) and `B-10` (SM silty sand 2–12 ft, GW at 3.0 ft) are granular/submerged soils classified as **OSHA Type C** under 29 CFR 1926 Subpart P Appendix A (requiring `1.5H:1V` max slope instead of `1H:1V`).
   - **FND-06 (`C-101` Rev 4 vs. `SUE-24-0117`):** C-101 lists existing 12" water main `W-12` at 72 in top depth, whereas governing SUE QL-A test holes TH-1/TH-2 measured **56 in** top depth.
   - **FND-07 (`C-101` Rev 4 vs. `TS-24-0117` Arborist Tree Survey):** Retained protected tree **`T-208`** (14" DBH Jacaranda at `170, 395`; CRZ radius `11.2 ft`) is omitted from C-101 Rev 4.
   - **FND-08 (`SUB-33_71_02-07` Approved Cable Submittal vs. `TD-15AL-133` Datasheet):** Approved cable submittal reduces maximum allowable sidewall bearing pressure (SWBP) from catalog `1,000 lb/ft` to **`600 lb/ft`** for the copper-tape-shielded construction.

4. **Key Technical Criteria Governing Conveyance Selection:**
   - **Interior C05 (MB-1 MSG-A to USS-A1):** UFC 3-520-01 Article 328 prohibits open ladder tray (`TRAY-LD`) for interior MV cable; UFC 3-520-01 Article 392 requires 12 in headroom and 18 in side clearance for cable trays; PCSFA-IEDS prohibits `EMT` above 600 V; SCIF (`IT-1`) has a 10 ft keep-out boundary.
   - **Exterior C01–C04, C06–C07:** UFC 3-550-01 § 3-11.2/3-11.3/3-11.4 and PCSFA-IEDS Rev 3 govern concrete encasement, 5 in minimum primary conduit, ≥1/3 spare ducts (min 1), 400 ft nominal / 600 ft max manhole spacing, 50 in minimum cover under active rail spur `RR-SPUR-2` (UFGS 33 71 02 § 3.7.9) with jack-and-bore / jack-and-sleeve under "Do Not Open Cut" pavements and rail, USACE Section 404 no-open-cut crossing of `DC-1` drainage channel (25 ft bank buffer), and non-interpolation ampacity lookup per `TD-15AL-133_Ampacity_Tables.xlsx`.