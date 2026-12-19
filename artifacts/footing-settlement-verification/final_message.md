### Deliverable Issued
- **File Path:** `/filesystem/Thelbridge_Verification_Memo_Item051_BlockC.docx`
- **Format & Structure:** Prepared directly from `Thelbridge_Verification_Memo_TEMPLATE_v1.docx`, preserving its letterhead, memorandum block (**From:** Rahul Nimkar, Geotechnical Reviewer; **To:** Adrian Vance, Project Engineer; **Cc:** Rachel Marlbeck, University Program Director; **Date:** `07/20/2026`), all five numbered sections (**1. PURPOSE**, **2. DOCUMENTS REVIEWED**, **3. BASIS OF REVIEW**, **4. FINDINGS**, **5. CONCLUSION AND RECOMMENDATION**), embedded engineering figure (`Figure 4-1`), summary tables, and signature block.

---

### Disposition & Hold-Point Determination
- **Package A Verification Register Item 051 Disposition:** **`NOT VERIFIED`** (Status remains **`Open`**; per Thelbridge Verification Register conventions, "approved" is reserved to the EOR).
- **Level-3 Concrete Placement Hold-Point (`07/22/2026`):** **Recommend withholding release** for Level-3 concrete placement (and any other superimposed permanent load) over **Block C**. Specification Section 31 20 00 (Rev. 3), Article 3.6.B expressly mandates that *"where predicted or monitored settlements exceed the tolerances of Paragraph A, the Structural Engineer of Record shall be notified in writing and no additional load shall be applied until a written disposition is issued."*

---

### Key Engineering Findings & Working Summary

1. **Complete Omission of Clay Consolidation Settlement in `CB-GEO-007` (Rev. 0, `09/30/2025`):**
   - Although the Structural Engineer of Record (Gregory Nash, PE — Calloway Braddock Structural Engineers, LLC) transcribed all ASTM D2435 consolidation parameters from Vantree Report `VMT-2025-0109-CON` ($C_c = 0.28$, $C_r = 0.045$, $e_0 = 0.92$, $\sigma'_0 = 1,850\text{ psf}$, $\sigma'_p = 1,900\text{ psf}$, $\text{OCR} = 1.03$, $H = 18\text{ ft}$, double drainage) and compiled a mid-clay net stress increase of $\Delta\sigma = 900\text{ psf}$ (El. 729.0) on Sheets 2 and 5, **Sheet 4 (*Consolidation*) was left entirely blank (`"—"`)** with the note: *"Not computed. Serviceability taken from the immediate settlement result on Sheet 3."*
   - Omitting consolidation settlement of the 18-ft normally-consolidated CL clay aquitard (El. 738.0 to El. 720.0) directly contravenes `KGI-2024-0417` Rev. 2 §§ 8.1 and 9.1, Vantree's Design Statement of Applicability, and Design Basis Memorandum `CB-DBM-001` Rev. 2.

2. **Severe Exceedance of Total Settlement Tolerance (`1.0 in` max, Spec 31 20 00 Art. 3.6.A):**
   - **EOR's compiled $\Delta\sigma = 900\text{ psf}$ (mid-depth El. 729.0):**
     - Virgin-compression equation (`KGI-2024-0417` § 8.1): $S_c = \frac{0.28 \times 216}{1.92}\log_{10}\!\left(\frac{1,850 + 900}{1,850}\right) = \mathbf{5.42\text{ in}}$ → Combined with EOR $S_i = 0.90\text{ in}$: **$S_{\text{total}} = 6.32\text{ in}$** ($6.3\times$ limit).
     - Two-branch equation ($C_r$ to $\sigma'_p = 1,900\text{ psf}$, $C_c$ above): $S_c = 0.059 + 5.058 = \mathbf{5.12\text{ in}}$ → **$S_{\text{total}} = 6.02\text{ in}$** ($6.0\times$ limit).
   - **Sensitivity & independent verification checks (all exceed `1.0 in` by `4.6×` to `9.1×`):**
     - Sustained dead load only ($DL / [D+L] = 74.5\% \Rightarrow \Delta\sigma = 671\text{ psf}$): $S_c = 3.93\text{–}4.23\text{ in}$ ($S_{\text{total}} = 4.60\text{–}4.90\text{ in}$).
     - Full 12-footing Boussinesq superposition beneath governing interior footing F-C6 (El. 740.5, $z = 11.5\text{ ft}$): $\Delta\sigma = 1,188\text{ psf} \Rightarrow S_c = 6.48\text{–}6.78\text{ in}$ ($S_{\text{total}} = 7.38\text{–}7.68\text{ in}$); 18-sublayer integration across El. 738.0–720.0 yields $S_c = 7.88\text{–}8.19\text{ in}$.
     - Sensitivity at Detail 3/S-201 bearing elevation (El. 746.0, $z = 17.0\text{ ft}$): Boussinesq superposition gives $\Delta\sigma = 763\text{ psf} \Rightarrow S_c = 4.42\text{–}4.73\text{ in}$.
   - **Infeasibility of shallow-footing resizing:** Keeping $S_c \le 1.00\text{ in}$ limits mid-clay $\Delta\sigma_{\max}$ to $140\text{–}185\text{ psf}$, whereas Block C's 12 columns impose $4,116\text{ kips}$ D+L ($3,126\text{ kips}$ DL alone) across ~5,100 sf (~806 psf average D+L; ~612 psf DL alone).

3. **Severe Exceedance of Differential Settlement Tolerance (`0.5 in` over `30 ft`, Spec 31 20 00 Art. 3.6.A):**
   - Full 12-footing Boussinesq superposition across F-C1 through F-C12 produces adjacent-column differential settlements over 24-ft spans up to **1.71 in** (F-C5 vs. F-C1, angular distortion $1/168$) and **1.64 in** (F-C7 vs. F-C11, $1/176$), with **2.17 in** overall differential (F-C6 vs. F-C12) — exceeding both the `0.5 in / 30 ft` and `1/500` limits by `3×` to `4.3×`.

4. **Time-Rate of Consolidation (Terzaghi 1D Theory):**
   - With $c_v = 4.4 \times 10^{-4}\text{ cm}^2/\text{s} = 0.0409\text{ ft}^2/\text{day}$ (range $4.0\text{–}5.0 \times 10^{-4}\text{ cm}^2/\text{s}$) and double drainage ($H_{\text{dr}} = 9.0\text{ ft}$): **$t_{50} \approx 390\text{ days}$ (`1.07 yr`)**, **$t_{90} \approx 1,679\text{ days}$ (`4.60 yr`, range `4.04–5.06 yr`)**, and **$t_{95} \approx 2,235\text{ days}$ (`6.12 yr`)**. Over the 196-day monitoring span (`12/12/2025`–`06/26/2026`), even Day-0 loads reach only $U \approx 35.5\%$, meaning most primary consolidation remains ahead.

5. **Field Monitoring Corroboration (`SM-BLKC-2026-Rev14.xlsx`, through `06/26/2026`):**
   - Under partial construction dead load alone (prior to Level-3 slab, finishes/façade, and live load), **MP-7 (FTG-C7) has already settled `-0.61 in`** (61% of tolerance) and **MP-6 (FTG-C6) `-0.58 in`**, with adjacent differential already at **`0.23 in` over 24 ft** (46% of limit).
   - The 14-day settlement rate at MP-7 has more than doubled from `-0.03 in/14 d` to **`-0.07 in/14 d` (`-0.0050 in/day` = `-0.15 in/month`)**, confirming active virgin clay consolidation. At the current rate with zero added load, MP-7 projects to **`~-0.74 in` by `07/22/2026`** and breaches **`-1.00 in` within ~78 days (~mid-September 2026)**. Round 16 (`07/10/2026`) is overdue in the transmittal record.

6. **Secondary Record & Technical Discrepancies Identified:**
   - Bearing elevation and footing geometry conflict between `CB-GEO-007` / as-built footings (8.5–10.5 ft square, underside **El. 740.5** — 1.5 ft below WT El. 742.0 and 2.5 ft above clay) and IFC Drawing `S-201` Rev. 4 Detail 3/S-201 (`7'-6" × 7'-6" × 2'-0"`, underside **El. 746.0**); `CB-GEO-007` also cites superseded `S-101` Rev. 2.
   - Sheet 3 Schmertmann errors (extending 18.5 ft into clay, sand modulus misassigned to `z = 0–5.25 ft`, clay $E_s = 150\text{ tsf} >$ sand $130\text{ tsf}$ contradicting narrative, uncited CU-triaxial test and non-existent GIR § 5.4, diagonal span F-C6–F-C12 misstated as `35.8 ft` vs. `57.3 ft`), unexplained `q_net` offset (`175–188 psf` below $(D+L)/B^2$), and governing column mismatch (`F-C6` vs. `FTG-C7`).

---

### Required Pre-Closure Deliverables & Responsible Parties (Before Item 051 Can Be Closed)
1. **Immediate Written Notice & Load-Hold Directive (Spec 31 20 00 Art. 3.6.B / 3.6.C):** **Adrian Vance** (Project Engineer, Thelbridge PM Services), copying R. Marlbeck (TSU) and S. Kendrow (Rowan Bay), issued immediately (`07/20/2026`).
2. **Overdue Survey Monitoring Update (Round 16 + Pre-Hold Reading), As-Built Bearing Elevation Confirmation, and Weekly Monitoring Protocol:** **Rowan Bay Constructors, Inc.** (**Marcus Whitfield**, Superintendent, and **Dennis Halloran, PLS**, Survey Party Chief, transmitted via **Steven Kendrow**, PX) within 48 hours (`07/22/2026`) and weekly thereafter.
3. **Revised, Sealed Settlement Calculation (`CB-GEO-007` Rev. 1):** **Gregory Nash, PE** (OH PE #E-63421, Structural Engineer of Record — Calloway Braddock Structural Engineers, LLC) — completing Sheet 4 consolidation & time-rate analysis for all 12 footings, resolving Sheet 3 / `q_net` / load-attribution errors, reconciling `S-101`/`S-201` Rev. 4 elevations, and checking punching/bearing capacity on the 2.5-ft sand cushion.
4. **Geotechnical Remediation / Underpinning Evaluation Letter:** **Alden Roscombe, PE** (OH PE #E-54118, Principal-in-Charge — Kelbrook Geotechnical, Inc.) — providing sealed geotechnical recommendations to bypass or stabilize Stratum 2 clay beneath the constructed Block C footings (e.g., micropiles to Stratum 3 SW-GW below El. 720.0 while preserving aquitard integrity per KGI § 9.6).
5. **Formal Sealed Written Engineering Disposition & Remedial Design Package (Spec 31 20 00 Art. 3.6.B):** **Gregory Nash, PE** (Calloway Braddock Structural Engineers, LLC) — including underpinning/remedial drawings (`S-101`/`S-201` Rev. 5), sequencing, and structural distress evaluation (plus **Keil & Draycott Architects, LLC** [AOR] and **Rachel Marlbeck** [TSU, Owner] written acceptance if any contract tolerance variance is requested).
6. **Independent Verification & Hold-Point Release Memorandum:** **Rahul Nimkar** (Geotechnical Reviewer) and **Adrian Vance** (Project Engineer) — Thelbridge Project Management Services, upon verification of Deliverables 2–5.