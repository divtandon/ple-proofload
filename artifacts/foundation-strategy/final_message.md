### Status Summary

The task reached its time/token budget cutoff while completing the full document and criteria review prior to writing `/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`. As a result, **`output/submission.zip` has not been created on disk**.

### Key Engineering Parameters & Document Resolutions Verified from the Data Room

1. **Frost Protection & Bearing Depth**
   - Governing criteria: `UFC 3-220-01` §2-4.8.4 (1809.5) and Loudoun County AHJ letter `LC-BD-26-0774` Amendment 3, confirmed by `RFI-007`.
   - Station of record: NOAA NCEI `USC00444909` (LINCOLN, VA).
   - Current 1981–2010 normals product (`NOAA_NCEI_AFI_1981-2010_rtp_tavg_afzndx.txt`): 100-year AFI = **556 °F-days** (> 500 °F-days) → minimum foundation bearing depth = **42 in** below finished grade.
   - Superseded 1951–1980 product (`NOAA_NCEI_AFI_return_periods_1951-1980.xls` / PDF): 100-year AFI = **416 °F-days** (set aside).
   - Dimensioning rules (`Basis of Design Rev. 3` §4): plan dimensions, thickness, and pad-uniform bearing depth in 3-in increments; max bearing depth 15 ft (180 in); minimum footing thickness 12 in.

2. **Occupancy, Bearing Factor of Safety, and Tolerable Movement**
   - Governing criteria: `UFC 3-220-01` §2-4.5.1, Table 2-3, §2-4.5.2 & §2-4.6.4 (prohibiting the 3,000 psf preliminary presumptive value, confirmed by AHJ Amendment 4 and `RFI-009`), and §2-4.7.1 (minimum of three widely accepted bearing methods, `RFI-021`).
   - Minimum bearing FS (`UFC 3-220-01` Table 2-3 & `BOD Rev. 3` §2):
     - `CR-P1`, `CR-P2`, `CR-P3`, `CR-P6` (Light Industrial, Public): **FS = 3.5**
     - `CR-P4` (Apartments, Office): **FS = 3.0**
     - `CR-P5` (Warehouse): **FS = 2.5**
   - Tolerable movement (`UFC 3-220-01` §2-4.7.1): total post-construction settlement ≤ **1.0 in** and angular distortion ≤ **1/500** (`0.002`). Bridge limits in `FHWA GEC 6` (0.004–0.005 angular distortion, 1.5 in total settlement) are rejected as inapplicable to buildings.
   - Settlement method (`RFI-019` & `FHWA GEC 13` Eq. 5-14): layered elastic compression using 2V:1H rectangular stress distribution in uniform 0.25-ft layers to $\max(4B, 40\text{ ft})$ below bearing surface.

3. **Concrete Durability & Reinforcement**
   - Sulfate exposure condition from `EM 1110-2-2000` Table 2-2 (using the more severe of the two Stratum I samples per pad in `AV-CR-2604_laboratory_test_summary.xlsx`) and concrete class limits from `UFGS 03 30 00` §2.5.2:
     - `CR-P1` (0.14% → `S1`, `F1/S1/W1/C1`): max w/cm = **0.50**, min $f'_c$ = **4,000 psi** ($196/CY)
     - `CR-P2` (0.23% → `S2`, `F1/S2/W1/C1`): max w/cm = **0.45**, min $f'_c$ = **4,500 psi** ($211/CY)
     - `CR-P3` (0.07% → `S0`, `F1/S0/W1/C1`, `W1` governs): max w/cm = **0.50**, min $f'_c$ = **4,000 psi** ($196/CY)
     - `CR-P4` (0.11% → `S1`, `F1/S1/W1/C1`): max w/cm = **0.50**, min $f'_c$ = **4,000 psi** ($196/CY)
     - `CR-P5` (0.05% → `S0`, `F3/S0/W1/C1`, `F3` governs): max w/cm = **0.40**, min $f'_c$ = **5,000 psi** ($228/CY)
     - `CR-P6` (0.26% → `S2`, `F1/S2/W1/C1`): max w/cm = **0.45**, min $f'_c$ = **4,500 psi** ($211/CY)
   - Reinforcement (`BOD Rev. 3` §3, `UFC 3-220-01` §2-4.7.7, `UFC 3-301-01` §2-6.1): Grade 60 ($f_y = 60\text{ ksi}$), $d = h - 4\text{ in}$, minimum bar size No. 4, maximum spacing 12 in, project minimum $\rho = 0.0018$ per direction.

4. **Shear-Wall Stability & Load Combinations**
   - Governing combinations (`AV-CR-2604_load_combination_memo.docx`, `UFC 3-301-01` §2-4.3): `SERVICE_D_PLUS_L` for bearing/settlement, `STRENGTH_1.2D_1.6L` for shear/flexure, `0.6D_PLUS_W` for sliding, `SERVICE_D_PLUS_L_PLUS_W` for overturning (middle third, $e \le B/6$), `UPLIFT_W` for uplift.
   - Sliding FS: `UFC 3-220-01` §2-4.6.3 (**FS ≥ 2.0**) governs over `EM 1110-2-2502` Table 4-1 (1.5).

5. **Ground Improvement Parameters (`FHWA GEC 13` Ch. 5 & `Kettleridge Proposal KGS-26-0917`)**
   - Pier diameter = **30 in**, min clear spacing = **1.0 ft**, treatment depth = **8 to 25 ft** (whole feet), max top-of-pier stress = **18,000 psf**, stress concentration ratio $n_s \le \mathbf{10}$ (`FHWA GEC 13` §4.2.1, `RFI-011`), minimum replacement ratio $R_a \ge \mathbf{0.33}$ (`FHWA GEC 13` §4.2.1).
   - Tested pad stiffness moduli $k_g$: `CR-P1` 165, `CR-P2` 140, `CR-P3` 210, `CR-P4` 195, `CR-P5` 230, `CR-P6` 155 pci.
   - Rig mobilisation: **$40,000/rig**, max **2 pads per rig**; piers **$28/LF**; working platform **$2.40/SY**; production modulus test **$9,500/pad** (1 per improved pad).

6. **Documents Identified as Cancelled / Superseded / Inapplicable**
   - `UFC 3-220-01N` (2005, cancelled), `UFC 3-220-10N` (2005, cancelled), `FHWA GEC 6` (highway bridges), `Basis of Design Rev. 1` (superseded by Rev. 3), `Geotechnical Addendum 1` (superseded by GDR Rev. 2), `Adjacent Parcel Report Broadview Commons` (different parcel, `RFI-013`), `NOAA NCEI AFI 1951–1980` (superseded by 1981–2010), and `EM 1110-2-2104` Table 3-1 load factors (hydraulic structures only).

### Deliverables Status
- `/filesystem/dc_structural__foundation_strategy__blind/output/submission.zip`: **Not written** (budget exhausted before executing the sizing/optimisation script and generating the six archive files).