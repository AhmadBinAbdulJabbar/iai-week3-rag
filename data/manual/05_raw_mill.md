# Indus Cement · DG Khan Line 2 — Equipment Manual · Volume 5: Raw Mill
*Document IC-MM-VOL5 · Rev 5 · Effective 2026-01-05 · Owner: Mechanical Maintenance*

## [RM-501] Raw mill RM-02 — overview · Manual p. 40
*Effective 2026-01-05 · Owner: Process*

RM-02 is a vertical roller mill (VRM), 420 t/h raw meal, drying-grinding with kiln exit gas. Three grinding rollers ride on a rotating table driven through the mill gearbox GB-RM02 by a 3.4 MW motor. Ground material is swept by the gas stream to the dynamic separator; rejects return to the table by the internal circulation. The mill operates under negative pressure from the mill fan; mill inlet gas temperature is controlled to hold mill outlet at 90–105 °C.

The mill stops with the kiln group or independently; on mill stop, kiln gas diverts through the conditioning tower directly to the baghouse — this is why baghouse inlet temperature control (PH-207) matters most in "mill-off" operation. Start-up and shutdown sequences are automated; manual intervention in the sequence requires the process engineer.

## [RM-502] Grinding rollers and table liners · Manual p. 41
*Effective 2026-01-05 · Owner: Mechanical Maintenance*

Roller tyres and table liner segments are wear parts, hard-faced in place on a planned cycle by the welding contractor. Measure wear profiles monthly through the mill door (mill isolated per SOP-RM-004) with the profile gauges; record at the numbered points. Local wear steps above 20 mm flatten grinding efficiency and raise vibration (RM-504) — plan hard-facing before the step reaches 25 mm.

Check roller tyre bolts (10% sample, marked sequence) and liner clamp bolts at every inspection; a loose liner segment announces itself as a periodic knock at table frequency, distinct from grinding rumble, audible at the mill body. Any loose-liner suspicion is a stop-and-inspect condition — a liberated liner segment destroys the roller tyre within minutes.

## [RM-503] Mill gearbox GB-RM02 — oil system and analysis · Manual p. 42
*Effective 2026-01-05 · Owner: Reliability*

GB-RM02 is a bevel-planetary mill gearbox with combined thrust-bearing pads carrying the table load. Lubrication is by the dedicated oil skid: ISO VG 320 EP, dual pumps, cooler, and 10 µm duplex filtration; oil specification and analysis limits are in LUB-605. Supply pressure interlock: the mill cannot start below 2.1 bar oil pressure, and trips below 1.6 bar with a 10-second grace.

Monthly oil analysis is mandatory and trended: viscosity at 40 °C (±10% of fresh), water below 300 ppm, iron trend flat or falling after any liner work settles in. A rising PQ index with flat spectrographic iron means large particles — stop and inspect the strainer and magnetic plugs the same week; that signature has preceded every planetary-stage failure this OEM has published.

## [RM-504] Mill vibration — causes and limits · Manual p. 43
*Effective 2026-01-05 · Owner: Process / Reliability*

Mill body vibration (velocity RMS at the reducer flange) is the VRM's primary protective measurement: alarm 6.0 mm/s, trip 9.0 mm/s (2-second). Vibration in a VRM is mostly a process signature: too-dry or too-fine feed bed, water-injection failure (RM-507), feed interruption, or excessive hot-gas temperature all thin the grinding bed and set the rollers hammering.

Response order in the CCR: verify feed rate and moisture, verify water injection flow, raise bed-depth (dam ring reference) awareness, and only then suspect mechanical causes. Mechanical causes — loose liner (RM-502), roller bearing distress, foreign body — show as vibration that persists across process corrections or arrives with a metallic knock. Foreign-body events (tramp metal through the feed gate) also show on the feed-belt magnet log; check it before opening the mill.

## [RM-505] Feed gate and rotary airlock · Manual p. 44
*Effective 2026-01-05 · Owner: Mechanical Maintenance*

Raw material enters through the triple-gate feed valve which also seals mill negative pressure against false air. Rotor pocket wear and side-plate clearance above 4 mm measurably increase false air — survey clearances quarterly and after any tramp event. The feed-belt magnet and metal detector ahead of the gate are protective devices for the mill: test the metal-detector reject sequence weekly with the test piece; a bridged or bypassed detector is a category-A defect, repaired before the next shift.

Airlock maintenance requires isolation per SOP-RM-004 plus the feed-group conveyors locked out — the gate has rotated on stored material and injured a fitter clearing a jam at a sister plant. Never clear a jam by hand through an open inspection door with the drive energised.

## [RM-506] Dynamic separator · Manual p. 45
*Effective 2026-01-05 · Owner: Mechanical Maintenance*

The separator rotor classifies product fineness by speed; guide-vane condition and rotor blade edges decide the sharpness of separation. Rising residue at constant rotor speed usually means blade edge wear or vane erosion — inspect at each planned mill stop through the separator door: blade edge radius (replace segments above 5 mm rounding), vane surfaces, and the rotor seal gap (design 8–12 mm; false air through a worn seal short-circuits coarse material to product).

Separator bearing temperature and vibration are on the monthly route. Any separator speed oscillation under steady control output is investigated electrically first (drive tuning), then mechanically (bearing or imbalance from buildup on the rotor blades).

## [RM-507] Water injection system · Manual p. 46
*Effective 2026-01-05 · Owner: Process*

Water injection onto the grinding bed stabilises the bed and controls mill outlet temperature. The skid: duplex filters, dosing pump, flow control valve, and spray lances entering above the table. Daily: verify actual flow against setpoint at three operating points; weekly: inspect lance tips for coking and spray-pattern distortion (a coked lance drips instead of atomising and destabilises the bed locally — a common hidden cause of RM-504 vibration alarms).

Winter note: trace-heating on the supply line is energised below 5 °C ambient; verify the circuit each November. Lance replacement is done mill-stopped under SOP-RM-004; the lance gallery door is a pinch-point zone — use the door prop.
