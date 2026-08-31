# Indus Cement · DG Khan Line 2 — Equipment Manual · Volume 6: Lubrication & Preventive Schedule
*Document IC-MM-VOL6 · Rev 8 · Effective 2026-04-01 · Owner: Reliability*

## [LUB-601] Lubrication program — rules and storage · Manual p. 47
*Effective 2026-04-01 · Owner: Reliability*

All lubrication on Line 2 is executed against this volume's schedule, recorded in the CMMS route, and closed with quantity actually applied — "topped up" is not a valid entry. Lubricant stores: sealed containers only, on the racking in stores aisle 8, FIFO by delivery date, decanting only with the dedicated labelled jugs and pumps (one per product — cross-contamination ruins EP additive packages). Every grease gun on the plant is colour-coded to a single product; a gun found loaded with the wrong product is emptied and flushed, not corrected by topping.

Sampling hardware (bottles, vacuum pump, tubing) lives with the reliability technician; sample points are labelled on the equipment and in LUB-605. Any lubricant substitution — brand or grade — is approved by the reliability engineer in writing before first use, with the compatibility rules of LUB-607 applied.

## [LUB-602] Girth gear GG-01 spray lubrication — product, interval and quantities · Manual p. 48
*Effective 2026-04-01 · Owner: Reliability*

The girth gear and pinion are lubricated by the automatic spray system with open-gear grease **KG-320** (graphited, high-viscosity base; stores part number **GRS-KG320-25**, 25 kg pail). The spray system fires automatically every 20 minutes of kiln rotation, delivering a metered shot to the pinion flank; the shot counter is logged by the CCR.

Service intervals for the system itself: the **girth gear spray-system service interval is every 500 operating hours** — clean and verify all spray nozzles, prove the pattern on the test card (full face-width coverage), check pump pressure against the commissioning value, and confirm shot-counter agreement with pump strokes. Reservoir top-up uses approximately **12 kg of KG-320 per 500-hour service**; a consumption trend above 15 kg per interval indicates a leaking line or over-firing controller, and below 9 kg indicates missed shots — both are investigated, not tolerated. A full manual re-grease after gear cleaning (planned stops only) consumes 40–45 kg.

Never substitute a standard EP gear grease for KG-320: open-gear products are formulated to build a cushioning film on slow, heavily loaded flanks, and the substitution shows up as flank scuffing within weeks (compatibility rules: LUB-607).

## [LUB-603] Kiln support rollers and thrust rollers — oil service · Manual p. 49
*Effective 2026-04-01 · Owner: Mechanical Maintenance*

Support-roller bearing housings run on circulating **ISO VG 680** mineral oil (stores part OIL-VG680-209, 209 L drum). Daily on the operator round: sight-glass level mid-mark, oil ring turning (visible through the inspection cap), and housing temperature logged (limits in KILN-103). Weekly: check oil colour against the reference strip — milky oil means water ingress from the cooling coils; pull a sample and pressure-test the coil the same day.

Oil change interval: 8,000 operating hours or on condemning limits from analysis, whichever first. Thrust-roller pivots and adjustment screws are greased monthly with the standard EP2 lithium grease (GRS-EP2-18) — sparingly; over-greasing a pivot masks the wear measurement.

## [LUB-604] IDF-01 fan bearings — oil bath service · Manual p. 50
*Effective 2026-04-01 · Owner: Mechanical Maintenance*

Both IDF-01 plummer-block bearings (BRG-IDF-DE, BRG-IDF-NDE) run oil-bath lubrication with water-cooled coils: **ISO VG 68** turbine-grade oil (stores part OIL-VG68-209). Level checks are on the daily operator round against the sight-glass mid-mark **with the fan running** — the static level reads ~4 mm higher. Top-up only through the filtered filler; record quantities in the CMMS (a bearing that "uses" oil has a leaking labyrinth — find it).

Oil change: every 4,000 operating hours, or immediately on a milky sample (cooling-coil leak) or a burnt smell with darkening (overheat event — also inspect the bearing per FAN-302 before restart). During every change, flush the bath, inspect the visible roller path with a borescope, and renew the labyrinth seal grease barrier with EP2 lithium (GRS-EP2-18). Bearing work beyond oil service requires isolation per SOP-KILN-012.

## [LUB-605] Gearbox oils — specification and analysis limits · Manual p. 51
*Effective 2026-04-01 · Owner: Reliability*

Main kiln gearbox GB-K01 and raw-mill gearbox GB-RM02 both run **ISO VG 320 EP** gear oil (stores part OIL-VG320-209). Monthly samples from the marked live-line sample valves (never the sump drain), analysed for: viscosity at 40 °C (condemn at ±10% of fresh), water (condemn above 300 ppm), particle count (target ISO 4406 18/16/13), spectrographic wear metals (trend, with iron step-changes investigated), and PQ index (see RM-503 for the interpretation that matters).

Filter elements: duplex 10 µm on both boxes; change on ΔP indicator or annually. After any filter change, run 24 h and re-sample — a clean-oil step confirms the element seated; an unchanged count means bypass. Fresh-oil deliveries are sampled at the tanker before offload; a failed delivery certificate stops the offload.

## [LUB-606] Cooler drives, crusher and fan bearings — grease routes · Manual p. 52
*Effective 2026-04-01 · Owner: Mechanical Maintenance*

Monthly grease route (EP2 lithium, GRS-EP2-18, colour-code blue): cooler lane drive bearings, roll-crusher bearings (CC-404), cooling-fan bearings (CC-405), conveyor head/tail bearings on the clinker transport. Quantities are on the route card per point — respect them; a purged seal on a cooling-fan bearing lets clinker dust straight in, and over-greasing an electric-motor DE bearing pushes grease into the windings.

Half of all premature bearing failures trace to lubrication practice. The route exists so that no bearing depends on memory: scan the point's QR tag, apply the stated shots with the correct colour-coded gun, wipe the nipple before and after, and report any nipple that will not take grease (blocked line or packed housing — both are defects, not "skip and move on").

## [LUB-607] Grease compatibility — the substitution rule · Manual p. 53
*Effective 2026-04-01 · Owner: Reliability*

Greases are not interchangeable by NLGI number. Thickener chemistry decides compatibility: lithium/lithium-complex mix acceptably; polyurea mixed into lithium softens and runs out of the bearing; clay-based (bentone) greases mix with almost nothing. The plant's approved list is deliberately short — EP2 lithium (GRS-EP2-18) for the general routes, the open-gear product KG-320 (GRS-KG320-25) for the girth gear system only, and the high-temperature polyurea product (GRS-PU-HT-18) ONLY for the marked cooler-zone points, applied with its own red-coded gun.

On any change of product at a point: purge until fresh grease appears at the relief, shorten the next two intervals by half, and label the point with the changeover date. If the thickener families are incompatible (see table on the stores-room wall), the housing is opened and cleaned instead — mixing and hoping has seized motor bearings on this plant twice.

## [LUB-608] Lubricant inventory — approved products · Manual p. 54
*Effective 2026-04-01 · Owner: Stores / Reliability*

| Stores part no. | Product | Pack | Application | Min. stock |
|---|---|---|---|---|
| GRS-KG320-25 | KG-320 open-gear grease, graphited | 25 kg pail | Girth gear spray system only (LUB-602) | 4 pails |
| GRS-EP2-18 | EP2 lithium grease | 18 kg keg | General grease routes (LUB-606) | 6 kegs |
| GRS-PU-HT-18 | High-temp polyurea grease | 18 kg keg | Marked cooler-zone points only | 2 kegs |
| OIL-VG68-209 | ISO VG 68 turbine oil | 209 L drum | IDF-01 bearing baths (LUB-604) | 2 drums |
| OIL-VG320-209 | ISO VG 320 EP gear oil | 209 L drum | GB-K01, GB-RM02 (LUB-605) | 4 drums |
| OIL-VG680-209 | ISO VG 680 bearing oil | 209 L drum | Kiln support rollers (LUB-603) | 2 drums |
| OIL-HLP46-209 | ISO VG 46 hydraulic oil | 209 L drum | Cooler HPU (CC-403) | 3 drums |

Issues from stores are against a CMMS work order only. Minimum-stock breach triggers automatic reorder; do not "borrow" between applications — the colour-code system (LUB-601) exists to make the wrong pail hard to fit to the wrong gun.
