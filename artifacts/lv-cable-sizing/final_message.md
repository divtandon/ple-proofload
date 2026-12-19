### Final Summary — Building 4210 Low-Voltage Wire Schedule (`P-4210`)

#### Deliverable Status
The step/token budget expired immediately after completing the exact global MILP optimization and engineering verification, prior to packaging `/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip`. No files were written to `output/submission.zip`; the full engineering model, parsed project data, and exact solver scripts reside in `/tmp/`:
- `/tmp/build_model.py` — complete extraction of all 32 circuits, equipment termination limits, orthogonal + riser + 16 ft termination lengths, Cascadia Wire §4.2–4.4 tables, conduit tables, and 2026 unit prices.
- `/tmp/test_db1.py` — exact Neher-McGrath underground duct bank solver (`DB-1` and `DB-2`), conduit fill/jam-ratio audit, and exhaustive duct-placement search.
- `/tmp/solve_global.py` — global MILP optimizer (`scipy.optimize.milp` / HiGHS) across all 32 circuits simultaneously enforcing every governing constraint.

---

#### Key Verified Engineering Results

1. **Codes of Record & Governance**
   - Adopted by `UFC 1-200-01` (1 Sep 2022, Change 4, 17 Dec 2024): **NFPA 70 (NEC) 2023** and **IBC 2024**.
   - Governing criteria: `UFC 3-501-01` (27 Nov 2024), `UFC 3-520-01` (16 Jan 2025), `NSA-WR EDS-26 Rev 4` (12 Jun 2026), Specs `26 05 19`, `26 05 33`, `26 24 16`, and Basis of Design cable data `Cascadia Wire Engineering Data Section 4 (2026-1)`.
   - Precedence: most restrictive requirement governs (`EDS-26 Rev 4 §1.1`, `G-001`). Superseded/non-governing documents rejected: `EDS-26 Rev 2`, `E-601 Rev A`, `Meridian Cable MC-BW-2025`, native soil resistivity `0.95 K·m/W`, and logged ground probe temperatures.

2. **Environmental & Thermal Parameters**
   - NOAA station `USW00003145`: outdoor design dry-bulb `42°C` (`ceil(106.8°F = 41.56°C)`), roof tray ambient `46°C` (`42 + 4 K`), earth ambient `27.45°C` (`24.45°C` annual mean + `3 K`).
   - Thermal resistivities: engineered thermal backfill `0.60 K·m/W`, concrete encasement `0.55 K·m/W`, underground load factor `1.00`, roof solar irradiance `1030 W/m²`.
   - Ampacity basis: Neher-McGrath engineering supervision method per **NFPA 70 Article 310.14(B)** (`EDS-26 Rev 4 §5.1`).

3. **Optimal Global Solution (`$151,248.76` installed, `41,032 ft >= 38,000 ft` qualifying for the `-6%` campus conductor quantity break)**
   - **Standardisation (`EDS-26 Rev 4 §3.4.2`)**: **4 distinct phase-conductor sizes > #1 AWG** (`2/0`, `4/0`, `500 kcmil`, `600 kcmil`), within the 5-size limit.
   - **Service Entrance & DB-1 (`10` available ducts `D1–D10`; `D11–D12` reserved)**:
     - `SE-1` (`T-1` to `MSB-1`, `320 ft`, `2000 A` design / `1600 A` VD load): `6 × 500 kcmil CU`, `4/0 CU` EGC, ducts `D1, D2, D5, D6, D9, D10` (`348.0 A/set = 2088 A`, `VD = 1.043%`).
     - `F-10` (`MSB-1` to `ATS-1`, `318 ft`, `600 A`): `2 × 500 kcmil AL`, `#1 CU` EGC, ducts `D4, D8` (`302.2 A/set = 604.4 A`, `VD = 1.734%`, `Cum VD = 2.777% <= 3.0%`), separated from `SE-1` by empty buffer column `D3/D7` (max mutual heating rise `31.09 K` in `DB-1`).
   - **DB-2 (`3` available ducts `E1–E3`; `E4` reserved)**:
     - `F-05` (`MSB-1` to `DP-3`, `716 ft`, `400 A`): `3 × 600 kcmil AL`, `250 kcmil CU` EGC (proportionally upsized per NEC `250.122(B)`), ducts `E1, E2, E3` (`336.0 A/set = 1008 A`, `VD = 1.538%`, `Cum VD = 2.581% <= 3.0%`, max mutual heating rise `1.54 K`).
   - **Roof Cable Tray `CT-R1` (`18 in` usable width, `90%` limit = `16.2 in`, `N_ccc = 18`)**:
     - `F-04` (`2 × 4/0 AL`, `#3 CU` EGC), `F-08` (`1 × 4/0 AL`, `#6 CU` EGC), `F-12` (`2 × 4/0 AL`, `#3 CU` EGC), `F-13` (`1 × 4/0 AL`, `#6 CU` EGC): `171.9 A/set`, total cable OD = `12.22 in` including EGCs (`10.40 in` phase-only) `<= 16.2 in`.
   - **Key Interior Feeders & Branches (all interior RSC sized at Cascadia §4.4 reference trade sizes per `EDS-26 Rev 4 §6.1`, all cumulative VDs from `T-1` secondary lugs with no transformer reset)**:
     - `F-01`: `2 × 500 kcmil AL` (`#1 CU` EGC, `4.0"` RSC, `Cum VD = 2.575%`)
     - `F-02`: `1 × 500 kcmil CU` (`#3 CU` EGC, `4.0"` RSC, `Cum VD = 1.407%`)
     - `F-03` (Fire Pump): `1 × #1 CU` (`#6 CU` EGC, `2.0"` RSC, `Cum VD = 1.339% <= 5%` FLA, `~3.0% <= 15%` LRA)
     - `F-06` (`K-13` primary, `287.26 A` VD load incl. +6% losses): `2 × 2/0 CU` (`#3 CU` EGC, `2.5"` RSC, `Cum VD = 1.599%`)
     - `F-07` (`K-13` to `LP-1`, `60°C` lug limit at `LP-1`, `781.25 A` design): `3 × 500 kcmil AL` (`1/0 CU` EGC, `4.0"` RSC, `263.0 A/set = 789 A`, `Cum VD = 2.801% <= 3.0%`)
     - All 18 branch circuits (`B-01`–`B-18`) satisfy ampacity, 60°C/75°C lug limits, NEC `250.122(B)` proportional EGC upsizing, reference RSC sizing, `<= 3.0%` individual VD, and `<= 5.0%` cumulative VD (`max Cum VD = 4.928%` on `B-17`).