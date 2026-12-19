### Deliverable Issued
- **File Path:** `/filesystem/Bramwick_Commons_Screen_Memo.docx`
- **Document Control:** Document No. `IS-BRAM-2025-07-14` | Revision `v2` (Superseding Memo of Record) | Date: `07/14/2025`
- **Supersedes:** `IS-BRAM-2025-06-25`, Rev `v1` (`06/25/2025`) — `/filesystem/Studies/Bramwick_Commons_Screening_Memo_v1.docx` was left unmodified and flagged for `SUPERSEDED` marking in the application file with a cover cross-reference to `IS-BRAM-2025-07-14` (v2) within five (5) business days (on or before **07/21/2025**) per **SRP-3 Rev 3 §4 & §6(f)**.

---

### Unambiguous Disposition Call
**ADVANCE TO STUDY AGREEMENT** — strictly pursuant to **SRP-3 Rev 3 §2** (*"Where a supplemental-review screen result is inconclusive on the record before the engineer, the application shall be advanced to a study agreement rather than passed or failed under this procedure"*).

- **Critical Scope Change from Memo v1:** Memo v1 routed the application to a Study Agreement based on an **erroneous Screen D failure** (`1.8 MW > 1.1 MW`). On proper application of SRP-3 Rev 3 §4 to the authoritative AMI interval dataset, **Screen D PASSES** (`1.80 MW <= 2.40 MW`) and is **removed from Study Agreement scope**. The Study Agreement scope is confined to resolving **Screens A, B, C, and E**, which are **INCONCLUSIVE** on the DER Program records as they stand on **07/14/2025**.

---

### Audit of Superseded Memo v1 (`IS-BRAM-2025-06-25`)
Seven procedural and analytical defects require supersession under **SRP-3 Rev 3 §4 & §6(f)**:
1. **Prohibited overnight minimum used for Screen D (SRP-3 §4):** Used `1.1 MW` (`1,100 kW` on `03/23/2025 at 03:45`, Excel row `25,460`, an isolated 15-minute dip vs. adjacent `3,882 kW` / `3,568 kW`), directly violating *"The absolute overnight minimum shall NOT be used."*
2. **Misstated interval cadence (SRP-3 §4 & §6(c)):** Stated *"Sixty (60) minutes"* instead of the required 15-minute AMI cadence; moreover, the 60-minute hourly-mean minimum is `2,025.0 kW` (`01/19/2025 07:00`), making `1.1 MW` internally inconsistent with a 60-minute basis.
3. **Non-calendar-month data window (SRP-3 §4):** Used `06/24/2024 – 06/24/2025` instead of the most recent complete 12 calendar months (`07/01/2024 – 06/30/2025`).
4. **Omitted interval count and exclusions (SRP-3 §6(c)):** Did not report total intervals evaluated or exclusions applied.
5. **Omitted mandatory Screens A, B, C, and E (SRP-3 §3 & §6(b)):** Evaluated only Screen D instead of all five screens in sequence.
6. **Omitted Application Identifier / PXA ID (SRP-3 §6(a)):** No PXA identifier recorded; Bramwick Commons Solar is absent from the `07/14/2025` Active Queue Report.
7. **Erroneous routing basis:** Routed to Study Agreement on a false Screen D failure rather than the actual inconclusive record on Screens A, B, C, and E.

---

### Summary of All Five Supplemental Review Determinations (SRP-3 Rev 3 §3–§5, as of 07/14/2025)

| Screen | Requirement | Determination | Basis in 07/14/2025 Records |
|---|---|---|---|
| **Screen A** | Aggregate DER penetration (existing + queued + pending vs. DIS-01 threshold) | **INCONCLUSIVE** | `2025-07-14_Active_Queue_Report.xlsx` shows `0` projects on ALN-214 (Bramwick itself is missing / lacks a PXA ID). `Hosting_Capacity_Map_Export_2024-05-15.xlsx` (`HCM-2024-Q2`, >14 months stale) reports `4.9 MW` available on ALN-214 as of `12/2023`, but `Existing_DER_Register_Extract.xlsx` lacks a Feeder column and excludes `<500 kW` systems; `2025-07-14_On_Hold_Queue_Report.xlsx` (140 projects, zero overlap with Active Queue) lacks a Feeder column (`Standards_Conflict_Hold_List.xlsx` has `0` on ALN-214); and `DIS-01 Rev 4` states no numeric feeder penetration % threshold on its face. |
| **Screen B** | Voltage regulation & flicker (planning study within 24 mos or impedance calc) | **INCONCLUSIVE** | `HCM-2024-Q2` cites `Last Study Date: 12/2023` (within 24 months), but no ALN-214 planning study exists in `/filesystem/Planning/` (only `ALN-108` is on file), and no ALN-214 conductor/transformer impedances or applicant SLD/POI coordinates are on file for fallback voltage/flicker calculation. |
| **Screen C** | Short-circuit contribution (≤ 87.5% interrupting rating; DPS-07 margins) | **INCONCLUSIVE** | No ALN-214 protective-device interrupting ratings, available fault currents, or DPS-07 relay coordination margins are on file; no applicant SLD, inverter fault data, or `CEL-2025-Q2` inverter verification is on file. |
| **Screen D** | 100%-of-minimum-load (solar daytime window `10:00–16:00` local clock, 15-min AMI, 12 complete calendar months) | **PASS** *(Reverses v1)* | `ALN-214_AMI_Interval_Load_Export.xlsx` covers `2024-07-01 00:00` through `2025-06-30 23:45` (**35,040** 15-min intervals, zero nulls/gaps; 24-hr peak `8,526 kW` on `08/01/2024 13:30`; 24-hr min `1,100 kW` on `03/23/2025 03:45`). Daytime window `[10:00, 16:00)` (`10:00–15:45`) contains **8,760 intervals** (`0` excluded; no outage/switching log on file; boundary check including `16:00` = **9,125 intervals**, identical result). Daytime minimum load = **2,400 kW (2.40 MW)** on **02/12/2025 at 11:30** (Excel row `21,747`; conservatively retained single-interval dip vs. next-lowest `2,418 kW` on `01/25/2025 10:00`). Applicant `1,800 kW (1.80 MW) <= 2,400 kW (2.40 MW)` (**75.0%**, **+600 kW / +0.60 MW headroom**, `0 of 8,760` intervals ≤ 1.80 MW). |
| **Screen E** | Substation reverse power at Larkspur Ridge (certified bank reverse-power rating & settings) | **INCONCLUSIVE** | No Larkspur Ridge substation transformer certified reverse-power capability or reverse-power protection settings status is on file. Risk is material because sister feeder **ALN-205** at Larkspur Ridge holds **7 active-queue applications totaling 9.23 MW** against `3.7 MW` HCM available. |

---

### Additional Technical & Procedural Determinations Included in the Memo
- **No Standards Conflict / No ERP-9 Form ER-11 Hold:** At **1.8 MW AC pure-export solar** (Medium-scale, 1–5 MW, Category 3), **both DIS-01 Rev 4 Table 5-1 and DPS-07 §4.2 require a utility-owned POI recloser**, plus ANSI 32 directional-power protection.
- **Mandatory SCADA / Telemetry (TCS-02 §2(a) & §5):** Utility-owned RTU and live SCADA telemetry are mandatory prior to Permission to Operate (PTO), subject to **OG-17** communications prioritization.
- **Action Plan & Filing Deadlines:** Assign/reconcile PXA ID and register in Active Queue; file `IS-BRAM-2025-07-14` (v2) and mark v1 `SUPERSEDED` by **07/21/2025**; obtain countersignature from **Meera Vellanki** (Manager, Interconnection Studies); request missing ALN-214 / Larkspur Ridge records from Distribution Planning (**June Halloway** / **Ivo Grantham**); collect applicant SLD, POI coordinates, and `CEL-2025-Q2` inverter certification; and execute the Study Agreement scoped exclusively to **Screens A, B, C, and E** under the **APUC Tariff §12.5** 90-day System Impact Study timeline.