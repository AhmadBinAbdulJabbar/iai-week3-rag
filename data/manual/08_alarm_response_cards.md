# Indus Cement · DG Khan Line 2 — Volume 8: Alarm Response Cards
*Document IC-OP-VOL8 · Rev 3 · Effective 2026-05-20 · Owner: Operations*

## [ALM-701] Alarm philosophy and priority bands · Manual p. 65
*Effective 2026-05-20 · Owner: Operations*

Line 2 averages roughly 400 annunciated alarms per shift — the alarm system is useful only if priority is honoured. Bands: **P1 (red)** — immediate action, personnel or major-equipment risk, response begun within 1 minute; **P2 (amber)** — prompt action, process deviation with equipment consequence, response within 10 minutes; **P3 (white)** — awareness, logged and reviewed by exception. Standing alarms are reviewed at every shift handover; an alarm standing longer than one shift is either resolved, or escalated to the shift engineer with a written note — silence-and-tolerate is the failure mode that buries the one alarm that matters.

Response cards in this volume cover the recurring P1/P2 alarms with a fixed first-response sequence. The card is the first five minutes, not the whole diagnosis: it exists so that the first response is the same at 03:00 as at 15:00. Deviations from a card are permitted to the shift engineer only, and are recorded.

## [ALM-702] ALM-2214 — IDF-01 bearing temperature high · Manual p. 66
*Effective 2026-05-20 · Priority P2 → P1 at trip approach · Owner: Operations*

Alarm at 85 °C on either IDF-01 bearing (trip 95 °C — limits and normal bands in FAN-302).

First response, in order: (1) confirm which bearing and read the trend — a step change of instrument origin (flat-line, spike) is verified against the local dial gauge by the field operator before any process action; (2) check cooling-water return temperature and flow sight glass at the bearing — restore flow if the line is throttled or airlocked; (3) check oil-bath level at the sight glass against LUB-604 (running mark); (4) read vibration — temperature rising WITH vibration is treated as bearing distress: begin controlled load reduction and alert the maintenance shift fitter; (5) if rate-of-rise exceeds 2 °C per 10 minutes at steady load, or 92 °C is reached, begin the controlled kiln-group ramp-down rather than waiting for the 95 °C trip — a tripped ID fan takes the kiln down without draft control and costs hours of thermal recovery.

Log every ALM-2214 with the cause found; three instrument-origin events on one bearing in a month condemns the transmitter loop for renewal.

## [ALM-703] ALM-1808 — preheater tower CO high · Manual p. 67
*Effective 2026-05-20 · Priority P1 · Owner: Operations*

Alarm at 0.3% CO at the tower analyser; 0.5% stops all clearing/poking work at the tower (PH-202) and inhibits the baghouse's electrostatic-adjacent equipment per the interlock schedule. CO at the tower means incomplete combustion or smouldering material: verify burner and calciner flame signals, verify no active blockage event (PH-202 symptoms), and sweep the tower cameras for smoulder glow.

Field response only on the CCR's instruction: no poke-hole or door is opened anywhere on the tower during a CO alarm — introducing air to a CO-rich hot zone is the explosion recipe. If CO persists above 0.3% for 15 minutes with flames verified, begin the fuel-trim sequence and prepare for a controlled calciner fuel cut. The analyser's own health (purge cycle, calibration date) is checked after every event — but always after the response, never instead of it.

## [ALM-704] ALM-3105 — baghouse compartment ΔP high · Manual p. 68
*Effective 2026-05-20 · Priority P2 · Owner: Operations*

Alarm at 180 mmH2O compartment ΔP (bands in BH-308). First response: (1) verify the cleaning system is firing — pulse pressure at the header gauge and the controller's cycle display (BH-307); (2) check the compartment hopper level and screw-conveyor running lights — a flooded hopper mimics blinding (BH-305); (3) compare against the other compartments — all-compartment rise points at gas condition (dew point, volume) rather than bags; (4) if one compartment only and cleaning is proven, schedule the offline clean per BH-308's trend guidance.

Derate criteria: sustained 220 mmH2O, or fan power at limit with falling gas volume. ΔP falling suddenly instead — with an opacity rise — is broken bags: isolate that compartment (SOP-BH-006 prerequisites) and apply BH-306.

## [ALM-705] ALM-1121 — kiln main drive torque high · Manual p. 69
*Effective 2026-05-20 · Priority P2 · Owner: Operations*

Alarm at 110% reference torque on GB-K01 motor current (trip 125%). Kiln torque is a process window into the burning zone: rising torque tracks heavier, stickier material load — commonly after rain wets the raw-material stockpiles and feed moisture climbs, after a coating collapse slug, or on over-thick coating growth. Falling torque with the same feed usually means the burning zone is over-hot.

First response: (1) trend torque against feed rate and fuel — a torque climb with rising feed moisture (check the raw-mill moisture analyser and the day's weather note in the shift log) is corrected by the process operator per the moisture recipe, not by mechanical intervention; (2) listen for the mechanical signature — torque oscillation at gear-mesh or once-per-revolution frequency, or any new noise at the drive, moves this from process to mechanical: apply KILN-106 checks and call the shift fitter; (3) sustained 118%+ despite process correction: begin controlled feed reduction. Log the event cause; torque events are reviewed weekly by process and reliability together.

## [ALM-706] ALM-4407 — cooler undergrate pressure low · Manual p. 70
*Effective 2026-05-20 · Priority P2 · Owner: Operations*

Alarm on any chamber's undergrate pressure falling 25% below its aeration-map setpoint at constant fan output. Low undergrate pressure means the air is escaping without lifting the bed: open grate-plate gaps or plate breakage (CC-402), a thin or one-sided bed (CC-406 precursor), or a hopper door/inspection door left open after work.

First response: (1) check bed-depth indication and the cooler cameras for a thinning or channelling bed; (2) check the affected chamber's hopper for grate riddlings — plate breakage announces itself there first; (3) verify all undergrate doors closed on the door-switch panel; (4) correct bed depth operationally and watch for red-river formation. A chamber that needs progressively more fan output for the same pressure over weeks is telegraphing plate wear — put it on the next stop's inspection list (CC-402).
