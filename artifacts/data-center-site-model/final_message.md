### Deliverable
- **`submission/model.ifc`** — Valid ISO-10303-21 STEP Physical File (`IFC4`, `ViewDefinition[DesignTransferView]`, 166 entities, 10,870 bytes) containing the complete phased 3D BIM site model for `p6_002`.

### Site Layout & Building Program (`IfcBuilding` Solids)
All 7 program items are modeled as CCW simple-polygon `IfcExtrudedAreaSolid` (`Body` / `SweptSolid`) solids aggregated under `SITE_p6_002` with `IfcBuildingStorey` entities and `DCD_Layout` property sets (`LayoutId`, `LayoutType`, `Phase`, `HeightM`, `GrossFloorAreaM2`):

| Building | Type | Phase | Footprint (m) | Area (m²) | Storeys (Elev. m) | Height (m) | GFA (m²) | Min Setback (m) |
|---|---|---|---|---:|---|---:|---:|---:|
| `DH_P1` | `data_hall` | 1 | `[85, 175] × [29, 80]` | 4,590 | 2 (`0.0`, `4.5`) | 9.0 | 9,180 | 29.0 |
| `DH_P2` | `data_hall` | 2 | `[84, 174] × [189, 240]` | 4,590 | 2 (`0.0`, `4.5`) | 9.0 | 9,180 | 40.0 |
| `SUB` | `substation` | 1 | `[244, 276] × [172, 210]` | 1,216 | 1 (`0.0`) | 5.2 | 1,216 | 44.0 |
| `CTP` | `cooling_plant` | 1 | `[279, 301] × [196, 234]` | 836 | 1 (`0.0`) | 3.5 | 836 | 19.0 |
| `GEN` | `generator_yard` | 1 | `[208, 238] × [241, 260]` | 570 | 1 (`0.0`) | 3.5 | 570 | 20.0 |
| `BRM` | `berm` | 1 | L-shape `(198,231)–(244,236)–(198,261)` | 355 | 1 (`0.0`) | 8.5 | 355 | 19.0 |
| `RET` | `stormwater_retention` | 1 | `[205, 295] × [19, 45]` | 2,340 | 1 (`0.0`); solid `z ∈ [-0.3, 0.0]` | 0.0 | 2,340 | 19.0 |

### Networks & Connectivity (`DCD_Networks` on `IfcSite`)
- **Road (`R_P1_MAIN`, Phase 1, width 6.0 m):** Single approved south frontage entrance at `(183, 0)` routing north through the upland corridor between `WET1` and `WET2` to `(183, 225)` and east to `(268, 225)` (total length **310.00 m**).
- **Medium-Voltage Power:**
  - `MV_UTIL` (Phase 1): `(320, 195) -> (277, 171) -> (244, 171)` (`82.24 m`, `utility_feed` `POI -> SUB`).
  - `MV_P1` (Phase 1): `(244, 171) -> (176, 76)` (`116.83 m`, `power_feed` `SUB -> DH_P1`, crossing `WET2` legally and clear of all buildings).
  - `MV_P2` (Phase 2): `(244, 171) -> (175, 195)` (`73.05 m`, `power_feed` `SUB -> DH_P2`, clear of all buildings).
  - All three MV polylines meet at exact vertex `(244, 171)` (`1.0 m` south of `SUB`).

### Verified Compliance Across All 17 Binding Requirements (Phase 1 Standalone & Full Build-Out)
Validated via an independent STEP/IFC4 round-trip parser reading `submission/model.ifc` from disk and feeding the extracted geometry and networks into a full constraint checker:

- **Design-to-Cost Objective (`1.0 × MV + 0.3 × Road`):**
  - **Phase 1:** `199.07 + 0.3 × 310.00 = 292.07` (limit `≤ 314.0`, margin `21.93`)
  - **Full Build-Out (Phase 1 + 2):** `272.13 + 0.3 × 310.00 = 365.13` (limit `≤ 473.0`, margin `107.87`; `89.57` below reference cost `454.7`)
- **Setbacks & Coverage:** Every structure (including exempt `BRM` and `RET`) is `≥ 19.0 m` from all lot lines (`≥ 18 m`); full build-out lot coverage is `13.17%` (`≤ 15.1%`).
- **Wetlands:** Minimum building-to-wetland distance is `10.00 m` (`≥ 8 m`); minimum road outer-edge-to-wetland distance is `14.00 m` (`≥ 8 m`).
- **Access & Hazard Separation:** Single south frontage cut; all occupied/hazardous structures are `≤ 16.00 m` from the road (`≤ 18 m`); `GEN` is `≥ 31.58 m` from every occupied structure (`≥ 28 m`).
- **Stormwater Retention:** `RET` area (`2,340 m²`) provides `25.79%` of impervious area in Phase 1 and `17.13%` at full build-out (`≥ 11.8%`).
- **Acoustics & Visual Screening:**
  - Cumulative noise at `R1`: **37.49 dB(A)** (Phase 1) / **37.94 dB(A)** (Full) (`≤ 42.35 dB(A)`).
  - Cumulative noise at `R2`: **38.48 dB(A)** (Phase 1) / **38.50 dB(A)** (Full) (`≤ 42.35 dB(A)`).
  - `SUB` screens `CTP` from both `R1` and `R2`; the `8.5 m` L-shaped `BRM` alone blocks 3D lines of sight from both `R1` and `R2` (eye height `1.7 m`) to all corners and the centroid of `GEN` with `> 5.0 m` vertical margin.
- **IFC4 & Semantic Gates:** Unique valid 22-char GlobalIds on all 43 `IfcRoot` entities, SI `METRE` length unit, positive-volume simple CCW solids, matching `HeightM`/`GrossFloorAreaM2` and storey elevations, no `BoundingBox` representations, and schema-valid `DCD_Networks` JSON stored as `IFCTEXT`.