### Final Summary of Deliverables & Key Results

#### Deliverable Produced
- **Reply Letter (Word Document):** `/filesystem/Halbray_Backfeed_Reply.docx`
  - Addressed to **Imogen Strathe**, Project Manager, Halbray Community Solar LP, dated **07/14/2025**, from Alleniom Utilities DER Program Office (Commissioning), responding to her 07/09/2025 request for pre-PTO backfeed energization of **Halbray Field Solar Site 3 (`PXA-2024-0002`)** from feeder **ALN-159** on **07/29/2025**.
- **Note on OpenProject Work Package:** The OpenProject work package in *DER Program Backlog Review* (Project ID `3`) had not yet been created before the task budget cutoff. The complete list of items Halbray must settle before pre-PTO backfeed is itemized below and in Section 3 of `/filesystem/Halbray_Backfeed_Reply.docx`.

---

#### Determination as of 07/14/2025
**No — Alleniom Utilities cannot confirm or perform pre-PTO backfeed energization on 07/29/2025 based on the records as they stand on 07/14/2025.**

Alleniom's utility-side facilities and pre-backfeed work are complete or under separate review:
- **Executed ISA:** `ISA-Halbray-Field-Site-3` (11/18/2024) for 2.3 MW ac (2,300 kW) on feeder ALN-159, including a pre-PTO backfeed provision with inverters disabled.
- **Accepted Utility Equipment (Separate Review):** RTU (`YOT-8856`) end-to-end point-to-point test accepted by SCADA/EMS Engineering (Marcus Deele, 07/02/2025, `TCS-02 §3.6`); POI recloser SAT items 1–7 accepted in writing by Distribution Protection Engineering (N. Achterberg, P.E., 07/07/2025, `DPS-07 §6.2`); recloser settings and protection coordination study issued 06/16/2025 (`DPS-07 §5.1`); primary revenue meter `RM-0002` set by Alleniom Metering on 07/08/2025.
- **Separate-Review Items Acknowledged:** Recloser settings/coordination study (Distribution Protection Engineering), backfeed switching order (Distribution Operations), queue tracking (Meera Vellanki), and SIS/conditions (Interconnection Studies).

---

#### Items Standing in the Way of 07/29/2025 Energization (Record Basis & Required Actions)

1. **Missing Kelloway Township Final Electrical Approval (`EP-25-0418`)**
   - *Basis:* Electrical Permit `EP-25-0418` (issued 05/12/2025 under NFPA 70 / NEC 2023, Township Ordinance 2024-03) covers the transformer, ac collection system, four inverter skids, and 13.2 kV interconnection and expressly states: **"No permitted work shall be energized before final approval."** Final inspection is only scheduled for 07/24/2025 and has not been completed or approved (`CX-HB-03`).
   - *Required action / by whom:* **Halbray Community Solar LP** and **Tamsworth Electrical Constructors Inc. (Lic. #EC-11847)** must resolve Items 2–7 below, pass final (or re-)inspection with **Kelloway Township Building Department**, and deliver written final approval to **Alleniom Commissioning** prior to switching.

2. **CSB-1 Main Breaker (2,000 A) Undersized for Continuous PV Output Current (2,075 A Minimum)**
   - *Basis:* Drawing `E-201 Rev B` (`PXA-2024-0002_Halbray_Equipment_Schedule.xlsx`) specifies a `2,000 A` main breaker on a `2,500 A` bus with no 100%-rated assembly listing stated. Total inverter continuous output current is $2,300\text{ kW} / (\sqrt{3} \times 800\text{ V}) = 1,659.9\text{ A}$ ($4 \times 415\text{ A} = 1,660\text{ A}$). Under **NEC 2023 §690.8(A)(3), §690.9(B), §705.28(A), and §705.30(B)**, the minimum OCPD rating is $1.25 \times 1,660\text{ A} = \mathbf{2,075\text{ A}}$ (next standard size **2,500 A** per §240.6(A), which also matches the 2,500 A bus and complies with NEC Table 450.3(A) Note 1 for T-1's 1,804 A secondary FLA: $1.25 \times 1,804 = 2,255\text{ A} \to 2,500\text{ A}$).
   - *Required action / by whom:* **Tamsworth (R. Vance)** / **Halbray** must either submit UL 891 / manufacturer listing documentation verifying CSB-1 and its 2,000 A main breaker are listed for 100% continuous operation (updating E-201), or replace the main breaker with a listed 2,500 A breaker (coordinating with Alleniom Distribution Protection Engineering), inspected by **Kelloway Township**.

3. **CSB-1 Missing Multiple-Source Warning Label, Missing Power-Source Directory Plaques, and Non-Compliant PV System Disconnect Grouping/Marking**
   - *Basis:* Drawings `E-201 Rev B` and `E-301 Rev B`:
     - **NEC 2023 §705.12(B)(3)(3):** CSB-1 (2,500 A bus, 2,000 A main, four 600 A PV breakers, one 30 A load breaker `AUX-1`) fails the 100% and 120% busbar rules ($2,000 + 2,075 = 4,075\text{ A} > 3,000\text{ A}$) and relies solely on the sum-of-breakers rule ($2,400 + 30 = 2,430\text{ A} \le 2,500\text{ A}$), which **mandates** a permanent multiple-source busbar warning label on CSB-1 — omitted from the 07/02/2025 `Labels` record.
     - **NEC 2023 §705.10:** Permanent directory plaques at `CSB-1` and `PSW-1` showing all power source and disconnect locations are omitted.
     - **NEC 2023 §690.13(B), §690.13(D), and §690.54:** Marking the four remote skid disconnects `AD-1 to AD-4` (165 m–275 m from CSB-1) as *"the PV system disconnect"* violates the single-location grouping requirement (§690.13(D)). The grouped PV system disconnect must be designated and permanently marked at `CSB-1` (with rated ac output current and nominal operating voltage per §690.54), and `AD-1 to AD-4` relabeled as skid isolating disconnects (§690.15).
   - *Required action / by whom:* **Tamsworth** to install all required labels/plaques, revise E-201/E-301, and pass **Kelloway Township** inspection.

4. **Prohibited Aboveground Use of Single-Rated `Type USE-2` on Inverter Skids (`SK-1` to `SK-4`)**
   - *Basis:* Drawing `E-301 Rev B` (`PXA-2024-0002_Halbray_Inverter_Skid_Schedule.xlsx`) specifies twelve 800 V ac inverter output circuits (`4/0 AWG Cu` and `1 AWG Cu`) as `2 kV Type USE-2` in rigid steel conduit on the aboveground skid frame (not emerging from underground). **NEC 2023 §338.12(B)(2)** (and Table 310.4(A)) prohibits Type USE / USE-2 for aboveground installations except where emerging from grade to terminate in an outdoor enclosure.
   - *Required action / by whom:* **Tamsworth** must either submit UL/manufacturer documentation proving the installed wire is dual-rated `2 kV Type USE-2/RHW-2` (revising E-301) or replace all 12 inverter ac output circuits with 2 kV conductors permitted for aboveground raceways (e.g., `2 kV Type RHW-2` or `XHHW-2`), inspected by **Kelloway Township**.

5. **Outdoor Steel Strut Protected Solely by Green Enamel (`AUX-1` and `TC-1` to `TC-8`)**
   - *Basis:* Drawing `E-202 Rev B` (`PXA-2024-0002_Halbray_Auxiliary_Power_and_Controls_Schedule.xlsx`) specifies mounting outdoor NEMA 3R `AUX-1` and `TC-1 to TC-8` on `1-5/8 in. steel strut, green enamel finish`. **NEC 2023 §300.6(A)(1)** and **§300.6(D)** strictly prohibit ferrous metal supports and support hardware protected from corrosion solely by enamel outdoors or in wet locations.
   - *Required action / by whom:* **Tamsworth** must replace the green-enamel strut and hardware with outdoor corrosion-resistant framing (hot-dip galvanized steel, stainless steel, or aluminum strut and matching hardware), revise E-202, and pass **Kelloway Township** inspection.

6. **AUX-1 Remote Panelboard Exceeds Six-Disconnect Limit, Lacks Grounding Electrode, and Requires 800 V Qualified-Person Maintenance Documentation**
   - *Basis:* Drawings `E-201 Rev B` and `E-202 Rev B`: `AUX-1` at the array north edge is supplied by an outside underground feeder (30 A breaker in CSB-1) and has `100 A main lugs` with **eight** 3-pole 15 A branch breakers (`TC-1 to TC-8`), violating the **six-disconnect maximum** at a separate structure (**NEC 2023 §225.31, §225.33(A)**). The `GND` schedule provides ground rings only at the transformer pad and skid pads, omitting the **grounding electrode** required at a feeder-supplied separate structure (**NEC 2023 §250.32(A)**). Additionally, 800 V (>600 V between conductors) branch circuits to `TC-1 to TC-8` require qualified-person maintenance and supervision under **NEC 2023 §210.6(E)**.
   - *Required action / by whom:* **Tamsworth** must install a single main disconnecting means at or immediately ahead of `AUX-1` and an Article 250 Part III grounding electrode bonded to `AUX-1`'s EGC terminal bar (updating E-201/E-202 for **Kelloway Township** inspection); **Halbray** must document §210.6(E) qualified-person maintenance/supervision.

7. **Prohibited Exposed Installation of Plain `Type TC` Cable Along Tracker Row Piles (Blocks 1–8)**
   - *Basis:* Drawing `E-203 Rev B` (`PXA-2024-0002_Halbray_Tracker_Row_Wiring_Schedule.xlsx`) specifies 96 slew-drive circuits (48 V dc, 0.25 kW = 250 W > Class 2 limits) as `3 x 12 AWG Cu Type TC` run exposed along row piles outside any raceway or cable tray. **NEC 2023 §336.10 & §336.12(1)–(3)** prohibit installing plain Type TC outside a raceway or cable tray (except messenger-supported outdoors, or listed Type TC-ER emerging from a cable tray in qualified-person industrial installations), where exposed to physical damage, or exposed to direct sunlight unless identified as sunlight resistant.
   - *Required action / by whom:* **Tamsworth** must enclose all 96 drive circuits in an approved outdoor raceway or cable tray, or replace them with a Chapter 3 wiring method listed for exposed outdoor sunlight-resistant installation along piles, revise E-203, and pass **Kelloway Township** inspection.

#### Separate Note on Subsequent PTO
Pre-PTO backfeed requires all 12 inverters to remain disabled with no parallel operation. Separate PTO issuance will additionally require (1) witness-test disposition/waiver under `ENG-PRC-014 Rev 3 §3` evaluated against the CEL edition in force on the waiver date (`NG-XT-225` and `NG-XT-125` are on `CEL-2025-Q2`, with `CEL-2025-Q3` scheduled for 07/31/2025), and (2) SOC Shift Supervisor confirmation of live SCADA telemetry under `TCS-02 §5`.