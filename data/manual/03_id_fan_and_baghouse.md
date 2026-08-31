# Indus Cement · DG Khan Line 2 — Equipment Manual · Volume 3: Kiln ID Fan & Baghouse
*Document IC-MM-VOL3 · Rev 7 · Effective 2026-03-02 · Owner: Mechanical Maintenance*

## [FAN-301] Kiln induced-draught fan IDF-01 — description · Manual p. 25
*Effective 2026-03-02 · Owner: Mechanical Maintenance*

IDF-01 is a double-inlet centrifugal fan (1,250,000 m³/h at 165 °C, 720 mmH2O) drawing kiln and calciner gases through the preheater tower and conditioning tower. Drive: 2.8 MW medium-voltage motor M-IDF01 fed from breaker CB-K12 in substation SS-4, through a fluid coupling. Flow control is by the variable-speed drive as primary control and by the fan inlet damper GD-104 as the isolation and start-up element — GD-104 is a multi-louvre damper on the common inlet box, motor-actuated, with a mechanical pinning point for maintenance isolation (see FAN-304 and SOP-KILN-012).

The fan casing carries access doors on both inlet boxes and at the casing bottom for impeller inspection. The rotor runs on two spherical-roller bearings in split plummer blocks: drive-end (DE) bearing BRG-IDF-DE and non-drive-end (NDE) bearing BRG-IDF-NDE, both oil-bath lubricated with circulating cooling water coils (lubricant specification in LUB-604).

## [FAN-302] IDF-01 bearing monitoring and limits · Manual p. 26
*Effective 2026-03-02 · Owner: Reliability*

Both plummer-block bearings carry duplex PT100 elements and velocity transducers wired to the CCR:

| Parameter | Normal | Alarm | Trip |
|---|---|---|---|
| Bearing metal temperature | 55–78 °C | 85 °C (ALM-2214) | 95 °C |
| Vibration, overall velocity | ≤ 2.8 mm/s RMS | 4.5 mm/s | 7.1 mm/s |
| Oil-bath level (sight glass) | mid-glass ± 5 mm | low mark | — |
| Cooling-water return temp | ≤ 45 °C | 50 °C | — |

A bearing running hot with normal vibration usually indicates cooling-water restriction or oil-level error — check the sight glass and the water return line temperature first. Rising temperature WITH rising vibration indicates bearing distress: apply alarm response card ALM-702 and prepare for an inspection stop. Temperature rate-of-rise above 2 °C per 10 minutes at steady load is treated as incipient failure regardless of absolute value.

Bearing inspection or replacement requires full isolation of the fan per SOP-KILN-012 — the fan will windmill in the stack draft if the damper is not closed and pinned, and a windmilling rotor has crushed hands in this industry.

## [FAN-303] Impeller — dust buildup, wear and balance · Manual p. 27
*Effective 2026-03-02 · Owner: Reliability*

Process dust builds unevenly on the impeller blades and sheds in patches; the signature is a step change in vibration that partially recovers, then repeats. Persistent vibration above alarm with an abnormal noise from the casing (a low rumble or periodic scrape) indicates either heavy buildup contacting the casing or blade-liner wear — schedule an internal inspection at the next opportunity; do not run through a trip-level vibration event.

Internal inspection (fan isolated per SOP-KILN-012): photograph each blade against the numbered blade map, measure liner thickness at the marked points (minimum 6 mm), check for cracks at blade-to-backplate welds with a torch and mirror, and remove buildup by wooden scraper and compressed air only — never a steel chisel against the blade plate. After any buildup removal or liner work, a check-balance run is mandatory before returning to full speed.

## [FAN-304] Inlet damper GD-104 — actuator, limits and pinning · Manual p. 28
*Effective 2026-03-02 · Owner: Electrical / Mechanical*

GD-104 is the multi-louvre inlet damper on the IDF-01 common inlet box: 12 opposed louvres on a common linkage, driven by motorised actuator ACT-GD104 with position feedback 0–100% to the CCR. Limit switches: LS-CLOSED (louvre fully shut) and LS-OPEN. The damper is the fan's isolation element for gas flow — but actuator closure alone is NOT maintenance isolation.

For maintenance isolation the damper is closed from the CCR, the actuator is then electrically isolated at local disconnect DS-GD104, and the mechanical pin is inserted at the linkage pinning point and secured with a padlock (pin and hasp stored in the SS-4 lock station). The pin physically prevents louvre movement even under actuator failure or draft force. Verify LS-CLOSED indication AND physical louvre position through the sight port — louvre linkage has failed with the actuator reporting closed. Quarterly test: stroke the damper full travel, verify both limit switches and record actuator motor current signature.

## [BH-305] Process baghouse BH-01 — overview · Manual p. 29
*Effective 2026-03-02 · Owner: Mechanical Maintenance*

BH-01 filters the combined kiln/raw-mill gas stream: 8 compartments, 4,608 bags (PTFE-membrane on glass, Ø160 × 6,000 mm) on wire cages, pulse-jet cleaned. Design gas volume 1,400,000 m³/h at ≤ 180 °C continuous; excursions above 220 °C are protected by the emergency water spray (PH-207) and above 260 °C by bypass. Each compartment has inlet and outlet poppet dampers allowing on-line compartment isolation for bag work.

Hopper dust is evacuated by screw conveyors and airslides to the dust silo; hopper level switches alarm at 60% — a flooded hopper packs dust to the bag tips and shows as a sudden compartment ΔP rise. Compartment entry is confined-space work per SOP-BH-006.

## [BH-306] Bag replacement · Manual p. 30
*Effective 2026-03-02 · Owner: Mechanical Maintenance*

Locate failing bags by the compartment dust-emission pattern (opacity spike on the compartment's cleaning cycle) and confirm by fluorescent powder test during an offline check. Replace bags top-side: isolate the compartment (SOP-BH-006), remove the cage, collapse and bag the failed sleeve for disposal, inspect the tube-sheet hole for burrs, seat the new bag's snap-band with an audible click, and refit the cage without forcing.

Record every replacement on the compartment bag map. More than 6 failures in one compartment inside a month, or failures concentrated in one tube-sheet zone, indicates a distribution or cleaning-system problem — raise with reliability rather than continuing piecemeal replacement. Stock note: replacement bags and cages are inventory items FIL-BAG-160 and FIL-CAGE-160 (stores aisle 12).

## [BH-307] Pulse-jet cleaning system · Manual p. 31
*Effective 2026-03-02 · Owner: Instrumentation / Mechanical*

Each compartment carries 12 pulse headers with diaphragm valves PV-01 … PV-96 fired by solenoid pilots from the cleaning controller, at 5.5–6.0 bar dry air from the dedicated compressor set. Cleaning fires on ΔP demand (start 140 mmH2O) with a minimum interval guard; continuous cleaning at maximum rate that fails to hold ΔP indicates bag blinding, hopper flooding (BH-305) or pulse-air failure.

A failed diaphragm valve shows as either continuous air blow (ruptured diaphragm — audible at the header) or a dead header (no pulse report on the controller). Test-fire each header weekly on the controller's maintenance sequence and listen at the compartment roof; replace diaphragms with kit PV-DIA-40 only, and depressurise the header through its drain valve before opening any valve cover.

## [BH-308] Baghouse differential pressure — operating limits · Manual p. 32
*Effective 2026-03-02 · Owner: Process*

Compartment ΔP is the baghouse's primary health number. Operating bands, gas at design volume:

| Condition | ΔP (mmH2O) |
|---|---|
| Clean/new bags | 60–90 |
| Normal service | 100–140 |
| Cleaning demand start | 140 |
| High alarm (ALM-3105) | 180 |
| Maximum before derate | 220 |

Trend interpretation: slow drift up over weeks = normal bag ageing; step rise after a process upset = hopper flooding or moisture excursion (check dew point — operating within 15 °C of gas dew point risks bag blinding and hopper caking); sawtooth that no longer recovers after cleaning = blinding, plan a compartment-by-compartment offline clean. ΔP falling below 60 mmH2O with rising stack opacity = broken bags — apply BH-306.
