### Deliverable Saved
- **Path:** `/filesystem/CFDME-2025-041_transient_solve_disposition_revA.docx` (`447,637` bytes, 11 pages)
- **Format:** Signed Word technical note on **THE CFD ME** letterhead (`4820 E River Rd, Suite 220, Tucson, AZ 85718`, `AZ PE #48213`), dated **`10/10/2025`**, with **Gordon Selby, PE** (`AZ #48213`) authorizing block, **Marguerite Falk, PE** (`AZ #42798`) technical reviewer concurrence block, verbatim stamp boundary language (*"CFD thermal analysis only. Fire-resistance rating certified separately by others."*), strict SI units on every value, and two embedded 300-DPI engineering figures.

---

### Summary of Key Engineering Results

#### 1. Attempt 3 Residual Plateau & Existence of a Steady Solution
- **Physical Cause:** The residual plateau beginning near outer iteration `400` (`Ux` cycling `3 × 10⁻⁴` to `8 × 10⁻⁴`, `p` cycling `2 × 10⁻⁵` to `3 × 10⁻⁵`, with `~40 K` temperature and `~2.4 m/s` vertical velocity oscillations at Probe 0) is not numerical noise—it is the physical **buoyancy-driven Rayleigh–Taylor / Kelvin–Helmholtz puffing instability** of the `30.1 MW`, `D = 3.00 m` plume.
- **Frequency & Period Agreement:**
  - **Theoretical (Cetegen–Ahmed, Fire Standard §4):** $f = 1.5\,D^{-1/2} = 0.8660\text{ Hz} \rightarrow \mathbf{0.87\text{ Hz}}$; $T = 1/f = 1.1547\text{ s} \rightarrow \mathbf{1.15\text{ s}}$.
  - **Attempt 3 Observed (Autocorrelation):** $T_{\text{obs}} = \mathbf{1.15\text{ s}}$; $f_{\text{obs}} = 0.8696\text{ Hz} \rightarrow \mathbf{0.87\text{ Hz}}$.
  - **Closeness:** **`0.41%` difference** (`−0.41%` period / `+0.41%` frequency), i.e., **`99.59%` agreement** against the exact theoretical value (`0.00%` at 2 decimals).
- **Steady Solution Existence:** **No steady solution exists.** All three SOW §3.1 crosswind speeds (`5.0 m/s`, `8.0 m/s`, `12.0 m/s`) yield mixed-convection Froude numbers $Fr = U/\sqrt{gD} =$ **`0.92`**, **`1.47`**, and **`2.21`** (all inside `0.5 ≤ Fr ≤ 5`, where `CFDME_Modeling_Standards_Fire_rev4.pdf` §2 forbids steady RANS and mandates transient LES). **Attempt 3 is rejected and Attempt 4 is halted immediately.**

#### 2. Compliance Audit of Delivered Setup vs. Firm Standards
- **Non-Conforming / Modify Items:**
  - **Solver Regime (§2, §3.6, §4):** Forced steady SIMPLE loop (`nOuterCorrectors 1`) → must run full transient PIMPLE `fireFoam` LES.
  - **Turbulence Closure (§5):** `RAS kEpsilon` (Attempt 3) and `RAS kOmegaSST` (DWA archive) → must run **LES with WALE SGS** (preferred where walls carry major thermal load; Dynamic Smagorinsky with `2Δ` test filter is the sole alternative).
  - **Time-Control Block (§4 & Reference Dict):** Non-conforming steady controls (`endTime 2000`, `adjustTimeStep no`, `maxCo`/`maxDeltaT` omitted) → replace with authorized transient `controlDict` below.
  - **CHT & Solid Assembly (§6, §3.5):** Single-region fluid-only solve (omitting 4 solid/cavity mesh zones) → must run **5-region coupled CHT** (`atmosphere`, `outerLeaf`, `cavity`, `innerLeaf`, `ties`) with `chtMultiRegion*` matched $T$/$q''$, participating cavity `fvDOM`, `≥ 4×` tie refinement, and temperature-dependent solid properties.
  - **Combustion (§3.3):** `EDC` (`C7H16` surrogate, `Cgamma = 2.1377`, `Cnum = 0.4083`) throttled every 5 outer iterations → retain `EDC` + `C7H16`, **remove the every-5-step throttle**.
  - **Radiation (§3.4 & App. A):** `fvDOM` (`32 rays`, `greyMeanCombustion`) fluid-only → verify/upgrade to **Appendix A 2-band spectral split at `2.50 μm`** and extend into `cavity`.
  - **Discretization (§4) & Provenance (§7):** Replace steady bounded/under-relaxed schemes with 2nd-order transient LES schemes; discard `residualControlOverride.dict` and quarantine `system_archive/OAS_case_setup_from_DWA.txt`.
  - **Geometry Baseline (SOW §3):** Enforce `OAS-WUI-01_revC` (`revD` out of scope absent change order).

#### 3. Authorized Transient `controlDict` & Comparison vs. Mulshi Delivery
- **Governing Reference Dictionary:** `Firm/Standards/Reference_Cases/fireFoam_transient_controlDict.txt` governs the case-specific ceiling **`maxDeltaT = 0.01 s`** left open by Standard §4, along with `deltaT = 0.001 s`, `maxCo = 0.9`, `startFrom = latestTime`, and `writePrecision = 8`.
- **Largest Permitted `writeInterval`:** $T_{\text{pred}}/25 = 1.154701/25 = 0.046188\text{ s} \rightarrow \mathbf{0.0461\text{ s}}$ (floored to 4 decimals giving `25.05 ≥ 25` samples/cycle; `0.0462 s` yields `24.99 < 25`).
- **Shortest Permitted `endTime`:** $t_{\text{startup}} + 20\,T_{\text{pred}} = 8.00\text{ s} + 23.0940\text{ s} = 31.0940\text{ s} \rightarrow \mathbf{31.10\text{ s}}$ (ceiled to 2 decimals giving `20.005 ≥ 20` full cycles; `31.09 s` yields `19.997 < 20`).
- **9 Entries Differ vs. Mulshi's `Case/system/controlDict`** (`8` match):
  1. `startFrom`: `startTime` → `latestTime`
  2. `endTime`: `2000` (iter; stopped at `800`) → `31.10` (`31.10 s`)
  3. `deltaT`: `0.01` (pseudo-time) → `0.001` (`0.001 s`)
  4. `writeControl`: `timeStep` → `adjustableRunTime`
  5. `writeInterval`: `100` (steps) → `0.0461` (`0.0461 s`)
  6. `writePrecision`: `6` → `8`
  7. `adjustTimeStep`: `no` → `yes`
  8. `maxCo`: `<OMITTED>` → `0.9`
  9. `maxDeltaT`: `<OMITTED>` → `0.01` (`0.01 s`)

#### 4. Mesh Identification, Verification Scope & Carry-Forward Items
- **Mesh Run in Attempt 3:** Production 5-region `snappyHexMesh` grid on `OAS-WUI-01_revC` (`log.snappyHexMesh_20251009.txt`): **`11,214,862` cells** (`atmosphere 9,872,108`, `outerLeaf 582,214`, `cavity 212,486`, `innerLeaf 460,872`, `ties 87,182`), `z_max = 40.00 m`, `V_min = 3.02 × 10⁻⁶ m³` (`Δx_min ≈ 0.0145 m`), max non-orthogonality `58.34°`, max skewness `2.14`, meshed in `3 h 12 min` on `32 cores`.
- **Verification Scope:** The 3-grid study (`case_fine`, `11,196,000` cells) verified Pope resolved-TKE (`84% ≥ 80%`), `D*/dx = 7.52` (in `5–10`), `8.00 s` startup time, and fluid-only plume GCI on a **separate** `60.00 m`-tall fluid-only grid (`V_min = 1.936 × 10⁻³ m³`, `45.3°` non-orth). It **does not cover** the 5-region CHT mesh, the reduced `40.00 m` domain ceiling, the `8.62×` finer wall/cavity/tie cells, `≥ 4×` tie refinement, cavity radiation, or `5.0`/`12.0 m/s` wind speeds.
- **Carries Forward:** Production 5-region mesh (`OAS-WUI-01_revC`), `fireFoam` v2312 executable, `hePsiThermo`/`C7H16` fluid thermophysics, 5 monitor probe coordinates, `scotch` decomposition template (`3.2%` imbalance), `EDC` (unthrottled), `fvDOM` (upgraded to 2-band + cavity), and **ABL inlet defining settings**: `atmBoundaryLayerInletVelocity`, `Uref = 8.0 m/s` (matrix: `5.0`, `8.0`, `12.0 m/s`), `Zref = 6.10 m` logged (`6.096 m` exact SI), `z0 = 0.03 m`, `d = 0.0 m`, `flowDir = (cos 240°, sin 240°, 0)` (matrix: `240°`, `270°` — verify compass sign/patches), `T = 308.15 K` (`35.00 °C`), replacing RANS `k`/`epsilon` inlet fields with LES inflow.

#### 5. Compute Cost, Projection Basis Audit & Attempt 3 Consumption
- **Firm Linear-Basis Projection** (`40.00 s` in `5 h 45 min` = `345 min` → `6.96 s/h` / `8.63 min/s`, solver wall clock only):
  - **One authorized case (`31.10 s`):** **`4 h 28 min`** (`268.24 min`).
  - **Full SOW §3.1 6-case matrix (`186.60 s`):** **`26 h 49 min`** (`1,609.43 min`).
- **Projection Basis Audit:**
  - **Fixed Mesh:** **NOT MET** (different topology, `641×` smaller `V_min`, `58.34°` vs. `45.3°` non-orth).
  - **Fixed Solver Stack:** **NOT MET** (fluid-only study vs. 5-region CHT + cavity `fvDOM` + unthrottled `EDC`).
  - **Fixed Core Count:** **NOT MET / UNDOCUMENTED** (`case_fine` logged `"borrego + cloud burst"` with no core count).
  - **Inlet Independence:** **STRAINED** at `12.0 m/s` under adaptive Courant control.
  - **Solver Wall Clock Only & Stated Assumption:** **MET IN REPORTING**.
- **Time Step, Courant Margin & Figure Value:** `case_fine` ran at $\overline{\Delta t} = 2.20 \times 10^{-3}\text{ s}$ (`22.0%` of `maxDeltaT = 0.01 s`) with `Co_mean = 0.47` and `Co_max = 0.90` (**`0.00` Courant margin**). Thus `maxDeltaT` is never binding; the solver is pinned on `maxCo = 0.90` with zero headroom against smaller wall/tie cells or `12.0 m/s` crosswinds. Consequently, **`4 h 28 min` / `26 h 49 min` is strictly an optimistic lower bound (floor)**—not a valid budget or schedule commitment—and requires an instrumented `2.00 s–5.00 s` pilot timing run on the 5-region CHT stack at a recorded core count.
- **Attempt 3 Consumption & Usability:** Consumed **`6 h 41 min`** (`401 min`, `64 cores`, `424.3 CPU-hours`, `26.73 node-hours`, `3.14 GiB/rank`) for **`0.00 s`** physical time—**`+2 h 13 min` (`1.49×`, `+49.5%`) more** than one authorized case on the firm's projection basis. **Zero solution fields are usable downstream** (neither for deliverables nor as an LES restart IC); only diagnostic puffing confirmation (`1.15 s` / `0.87 Hz`) and HPC sizing telemetry (`3.14 GiB/rank`, `3.2%` `scotch` imbalance) are salvaged.