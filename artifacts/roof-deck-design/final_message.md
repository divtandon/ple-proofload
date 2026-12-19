### Deliverable Summary

The complete roof deck design package has been written to:
- **`/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`** (39,024 bytes), containing at its root:
  1. **`deck_design.xlsx`** — Complete workbook with exact template sheet names and headers (`Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, `BOM`).
  2. **`roof_deck_plan.dxf`** — Roof framing and deck zoning plan in feet in project grid coordinates (`x = 0..240 ft`, `y = 0..180 ft`), with 171 closed `LWPOLYLINE` zone rectangles on `S-DECK-ZONE`, 5 centered `TEXT` zone labels (`Z1`–`Z5`) on `S-DECK-TEXT`, roof framing on `S-FRAMING`, and framed openings (`RO-1`, `RO-2`, `RO-3`) on `S-OPENING`.
  3. **`constraint_register.xlsx`** — Sheet `Register` (78 rows, governing documents only, citing exact clauses and values across all project criteria, standards, schedules, and procurement documents).
  4. **`design_basis.md`** — Engineering narrative detailing document precedence and conflict resolution, gravity/snow drift/uplift bases, semi-rigid finite-element diaphragm analysis and classification, and cost-optimized zoning rationale.

---

### Key Design Basis & Results

- **Governing Documents & Geometry:**
  - Geometry governed by `DC2-A-STR_Roof_Structure_Model_RevC.ifc` (Rev C) per `OBD-DC2-A` and `T-118`, rejecting superseded `A-201 Rev B` (`SCR-N` relocated to `y = 164 ft`).
  - Design criteria governed by `EOR-DC-RD-01 Rev 2` (superseding Rev 1), `SNOW-2026-014 Rev 0` (`pg = 63 psf`), `LAT-2026-003 Rev 1`, `USGS ASCE 7-22 RC-III Site Class D`, `UFC 3-301-01`, `NORDECK B-36 (2026)`, and `Deck_Stock_Availability_2026-07.xlsx` (excluding 16 ga due to 14-week lead time exceeding the 9-week allowance).
  - Net roof deck area on the 6 ft × 6 ft checking grid excluding framed openings `RO-1`, `RO-2`, and `RO-3` (`28` cells = `1,008 sf`): **`42,192 sf`** (`1,172` cells).

- **Design Basis Parameters (`DesignBasis`):**
  - `PG_PSF = 63`, `CE = 0.90`, `CT = 1.0`, `IS = 1.10`, `PF_PSF = 43.66`, `GAMMA_PCF = 22.19`, `LR_PSF = 20`
  - `QH_PSF = 29.93`, `A_ZONE_FT = 12.8`, `SDS = 0.44`, `IE = 1.25`, `R = 3.25`, `W_SEISMIC_PSF = 26.73`
  - `FPX_KIP = 195.43`, `WIND_X_KIP = 118.0`, `WIND_Y_KIP = 152.0`, `DIAPHRAGM_CLASS = SEMI-RIGID`

- **Key Snow Drifts (`Drifts`):**
  - `MEP-PH-1` face `W`: `104.28 psf` peak surcharge, band `60.00 -> 41.20 ft` (leeward governs; total `D + S = 160.94 psf`, requiring 18 ga)
  - `SCR-N` face `S`: `89.46 psf`, band `163.67 -> 147.54 ft` (windward governs)
  - `PARAPET` face `N`: `34.01 psf`, band `179.33 -> 167.07 ft` (truncated windward)
  - `RTU-1` face `E`: `98.17 psf`, band `36.00 -> 53.70 ft` (windward governs)

- **Cost-Optimized Zoning (`2` gages, `3` attachment patterns, `5` zones — all compliant with Clause 10.2, Clause 10.4, and NORDECK Note 6.4):**
  - **`Z1`**: 22 ga, `36/4`, `2 #10` — `14,292 sf` (interior field; `S04` governs, `105.61 / 106.0 psf`)
  - **`Z2`**: 22 ga, `36/7`, `3 BP` — `7,056 sf` (perimeter & opening edges, plus South-central compliance strip; `S04` governs, `102.68 / 106.0 psf`)
  - **`Z3`**: 22 ga, `36/9`, `6 #10` — `8,892 sf` (high-shear/stiffness regions near braced frames; `S04` governs, `101.12 / 106.0 psf`; shear `673.6 / 714.0 plf`)
  - **`Z4`**: 18 ga, `36/4`, `2 #10` — `6,732 sf` (interior snow-drift zones; `S09` governs, `52.96 / 53.22 psf`; gravity `160.94 / 177.0 psf`)
  - **`Z5`**: 18 ga, `36/9`, `6 #10` — `5,220 sf` (Zone 3 corners, perimeter/opening heavy drifts, and East high-shear zone near `RO-3`/`BF-Y3/Y4`; `S08` governs, `1,124.4 / 1,176.0 plf`)

- **Semi-Rigid FE Diaphragm Performance (`Diaphragm`):**
  - `S05` (Wind X): max shear `532.9 plf`, deflection `0.519 in`, chord `12.48 kip`, collector `23.21 kip` (`SEMI-RIGID`)
  - `S06` (Wind Y): max shear `938.9 plf`, deflection `1.077 in`, chord `25.31 kip`, collector `19.76 kip` (`SEMI-RIGID`)
  - `S07` (Seismic X): max shear `793.4 plf`, deflection `0.778 in`, chord `18.69 kip`, collector `25.78 kip` (`SEMI-RIGID`)
  - `S08` (Seismic Y): max shear `1,124.4 plf`, deflection `1.321 in` (`<= 1.60 in`), chord `30.10 kip` (`<= 84.0 kip`), collector `20.05 kip` (`SEMI-RIGID`)
  - `S10` (Seismic X, `Omega_0 = 2.0`): collector **`51.56 kip <= 58.0 kip`** (`SEMI-RIGID`)
  - Regularization spring share `< 0.035%` (`<< 2%` limit).

- **Bill of Materials & Installed Cost (`BOM`):**
  - 22 gage deck: `30,240 sf`; 18 gage deck: `11,952 sf` (total `42,192 sf`)
  - `#12` support fasteners: `14,472 ea`; sidelap connectors: `8,216 ea` (`1,176` BP on 22 ga + `7,040` `#10` screws)
  - **Total installed cost:** **`$168,187.92`** (`$156,187.92` material/fasteners + `$12,000.00` setup).