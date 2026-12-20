# BoM review (December 2026)

Stock was checked live through Mouser's API on **18 December 2026**, for one board. Every line is in [mouser-stock.csv](mouser-stock.csv).

**53 of 56 order lines are in stock and current**, counting FCPF11N60F for **Q201**. The original FQPF8N60C has no stock and is end of life.

## Changed

These keep the same value and footprint. They are updated in `BabyHuey.xlsx`, the schematic and the board file.

| Ref | Was | Now | Why |
|---|---|---|---|
| C206, C211, C304, C305, C404, C405 | UPS2C470MHD1TO | EEU-EE2C470 | End of life. The new part is 10 mm wide on a 12.5 mm footprint, same 5 mm pitch |
| C207, C306, C406 | UVR1E470MDD1TD | EEU-FR1E470 | End of life |
| C209 | 517D106M160CC6AE3 | UCS2C100MPD | Obsolete |
| C302, C303, C402, C403 | MKP10-.226305P22 | MKP1J032205F00JYSD | No stock. Same WIMA range; its size matches the footprint |
| J101-J106, J108-J111 | 5441537 | 1935161 | End of life. The new part is the one the footprint is named after |
| 2N5551 (12) | Central | Diotec | Central's was not listed. **Compare the pin order (E-B-C) with the datasheet before soldering** |
| R308, R309, R408, R409 | 5083NW220K0JA100 | FMF200FTE52-220K | Spreadsheet only; the schematic already had this |
| 1k, 1k 2W and 47k 2W resistors | Distributor codes | Manufacturer part numbers | Same or equivalent parts, now easier to look up |

Also in the spreadsheet:

- Replaced part numbers are kept in the Notes column.
- The parts not fitted (C301, C401, R301, R401) and the undecided R213 are listed again at the bottom. They were in the first BoMs in 2021.
- R323/R423: 22k, 33k and 39k are alternatives for the shunt feedback. Fit one value; 22k is the default and 33k has also been used (#125, #165).
- `Mouser` sheet: 100r is now 10 and the 500R trimmer is now 3, to match the board.

## Still to decide

| Ref | Issue | Suggestion |
|---|---|---|
| Q201 | No stock, end of life | Use FCPF11N60F, with a taller heatsink. See below |
| Q305, Q308, Q405, Q408 | STU9HN65M2 is end of life; 709 left | Keep it while it lasts. The alternative is STU7N60M2 (2,824 in stock), see below |
| C208 | UPM2W100MHD is end of life; 4,573 left | Keep for now. UCY2W100MPD is current, but needs a 5 mm pitch footprint |
| Off-board LED | LXH387USBD-150 is obsolete | Choose another |
| R302/R402 and RV301/RV401 | The BoM lists both, but only one of each pair should be fitted (#138) | Now noted in the spreadsheet. The schematic already says "Populate only one" |
| R213 | "TBD" in the schematic | Give it a value or mark it DNP |

### STU7N60M2 instead of STU9HN65M2

It should work the same, with no other changes, but nobody has tried it here. Both are ST MDmesh M2 parts in the same package, with the same pin order.

| | STU9HN65M2 | STU7N60M2 | What the circuit needs |
|---|---|---|---|
| Voltage | 650 V | 600 V | About 90 V at idle, well under 300 V with signal |
| Current | 5.5 A | 5 A | About 1.5 mA |
| Gate threshold | 2 to 4 V | 2 to 4 V | The bias trimmers take up any difference |
| Input capacitance | 325 pF | 271 pF | Lower is slightly easier to drive |

They are source followers, so gain hardly depends on the FET. Set the bias again after changing them, and use the same type in all four places. The STU9HN65M2 figures are from the STF9HN65M2 datasheet (the same FET in another package), because ST's own file would not download.

## Rating changes, for the rev 3 layout

Applied to the schematic, board and spreadsheet on 19 and 20 December 2026. All were in stock on the day.

| Ref | Was | Now | Max body | Holes | Why |
|---|---|---|---|---|---|
| R208 (22R) | LR1F22R | PR02000202209JR500, 2 W flameproof | 12.0 x 3.9 mm | 15.24 mm | Issue #6. Runs at 0.6 to 1 W. Stand it at least 5 mm off the board |
| R209 (10R) | LR1F10R | PR01000101009JR500, 1 W flameproof | 8.0 x 2.5 mm | 10.16 mm | Carries about 22 mA, so 2 W isn't needed |
| R202 (1M) | MF0207FRE52-1M | HVR2500001004FR500, 0.25 W, 1,600 V | 7.5 x 2.5 mm | 10.16 mm | Sees about 420 V and 0.18 W |
| R210 (330k) | LR1F330K | HVR3700003303JR500, 0.5 W, 3,500 V | 12.0 x 4.0 mm | 15.24 mm | Sees about 350 V and 0.37 W |
| R206, R207 (were 100R, now 1k) | MF0207FRE52-100R | MBB02070C1001FRP00, 0.6 W | Same as before | 10.16 mm | Issue #6. The same part as the other 1k resistors |
| C205, C210, C307, C407 (47u) | EEU-EE2W470S, 450 V | 500LXW47MEFR18X25, 500 V | 18 x 25 mm nominal, as before | 7.5 mm | With no valves fitted, C205 is estimated at 443 V |

**Capacitor check:** C205's ripple current is calculated at about 0.37 A. Distributors list this part at 0.51 A at 120 Hz. Rubycon's current table no longer lists 47u in this size (it shows 56u, also 0.51 A), so it may be an older listing. Check stock before relying on it. The common alternative, UCY2H470MHD6, is 30.5 mm tall.

Sizes are from the Vishay datasheets: [PR01/PR02](https://www.vishay.com/docs/28729/pr010203.pdf), [HVR25/HVR37](https://www.vishay.com/docs/30260/hvr2537.pdf).

## Q201: the alternative FET

Updated on 19 December 2026 after reading the [diyAudio build thread](https://www.diyaudio.com/community/threads/stereo-el34-baby-huey-build-log-an-engineers-baby-huey.383564/) from a paraphrased summary. Check the original posts before relying on a detail.

**Suggestion: FCPF11N60F, with C208 left at 10u.** Pete Millett suggested it in post #219. In #226 Eliad fitted it with a new D209, new resistors and a bigger heatsink, and it survived a fast off-and-on restart. It is an isolated package, so it needs no insulating kit. Mouser had 260 on 20 December 2026, and onsemi lists it as active.

**Heating check.** The [datasheet](https://www.onsemi.com/pdf/datasheet/fcpf11n60f-d.pdf) thermal curve was combined with the simulation below. FCPF11N60F sheds heat slightly less well than the original (3.5 against 2.6 °C/W, worst case).

Estimated chip temperature rise above its case:

| | FQPF8N60C | FCPF11N60F |
|---|---|---|
| Cold start | 44 °C | 53 °C |
| Restart after 1.5 s | 52 °C | 62 °C |
| Restart after 4 s | 57 °C | 68 °C |

A cold start is comfortable. A fast restart begins with the heatsink already hot, and then the 150 °C limit is close. See the heatsink below.

### What builders found

| FET | Result | Posts |
|---|---|---|
| FQPF8N60C (original) | Still working in Tristan's amp, with the original R208, when #92 was written | #92 |
| STF5N62K3 | Failed repeatedly, with R208 and D209 damaged | #63-#99 |
| SPP17N80C3 | One still working (#223). One failed after a fast restart, with R208 and D209 burnt | #121, #213-#215, #223 |
| FCPF11N60F | Working, and survived a fast restart. One build, early days | #226 |
| No FET: 1 H 300 mA choke instead | Worked, with low hum | #108, #221 |

### Why switch-on is hard on it

While C210, C307 and C407 charge, Q201 has high voltage across it and carries high current. After a quick off-and-on the valves are still hot and draw current at once, so it lasts longer.

A simulation, assuming the valves draw 210 mA at 360 V, settles at 359 V. Post #103 measured 357 V with Q201 bypassed.

| C208 = 10u, R208 = 22R | Peak power in Q201 | Total heat | Time above 25 W |
|---|---|---|---|
| Cold start | 65 W | 10 J | 140 ms |
| Restart after 1.5 s | 68 W | 20 J | 220 ms |
| Restart after 4 s | 78 W | 22 J | 240 ms |

The datasheet thermal figures alone don't predict the SPP17N80C3 failure, so thermal resistance is not enough to choose by. The exact cause was not proved in the thread.

### Earlier suggestion withdrawn

This document previously suggested SPA17N80C3 with C208 at 47u. Don't use it:

- It is the same silicon family as the SPP17N80C3 that failed, in a package that sheds heat less well.
- C208 at 47u lowers the peak (about 28 W), but doubles the heat after a fast restart (about 38 J). Pete Millett advises a **short** gate delay, no more than about 20 ms (#219).
- Nobody in the thread reports trying it.

### Parts around Q201

- **R208: 22R, 2 W.** It dissipates about 0.6 W at the 160 mA measured in #103, and about 1 W at the 210 mA worked out in #188. The original was 0.6 W. Don't reduce its value: it limits the switch-on current.
- **R206: 1k**, as issue #6. If B+ is shorted, C208 discharges through R206 and D209. At 100R that is about 4 A through a 0.5 W zener; at 1k it is about 0.4 A. Both values ran normally (#130), though 100R gave a shorter hum at switch-on (#165).
- **If Q201 fails, replace Q201, D209 and R208 together.** An open D209 leaves the new FET's gate unprotected.
- **Heatsink:** both SPP17N80C3 and FCPF11N60F builders fitted a larger one. Q201 runs at about 2 W at 160 mA and 2.8 W at 210 mA. The table is for 2.8 W, with 40 °C air inside the chassis and a restart after 4 s. The last column should stay under 150 °C. These [taller versions](https://cdn.eicom.ru/media/PDF/8022585.pdf) have the same profile and the same 25.4 mm pins, so the board doesn't change.

| Heatsink | Height | Stock, price | Heatsink temperature | FCPF11N60F chip, peak |
|---|---|---|---|---|
| HSE-B20250-040H (now) | 25 mm | 385, £0.81 | about 87 °C | about 166 °C |
| HSE-B20380-040H-01 | 38 mm | 440, £0.90 | about 73 °C | about 152 °C |
| HSE-B20500-040H | 50 mm | 1,759, £1.17 | about 68 °C | about 148 °C |

  There isn't 50 mm of height in Tristan's chassis, so 38 mm is the one to measure for. It has no screw holes, so the FET needs a clip, or a hole drilled. It is on the BoM as an extra line, to order alongside the 25 mm one. HSE-B20381-035H (38 mm, 5,103 in stock, £1.02) has holes and the same pin spacing, but a different profile: check the FET still lines up before using it.
- **Avoid quick off-and-on.** Let the valves cool for a minute or so first.

Datasheets: [SPP17N80C3 and SPA17N80C3](https://www.infineon.com/dgdl/Infineon-SPP_A17N80C3-DS-v02_07-en.pdf), [FCPF11N60F](https://www.onsemi.com/products/discrete-power-modules/mosfets/fcpf11n60f), [WIMA MKP 10](https://www.wima.de/wp-content/uploads/media/e_WIMA_MKP_10.pdf).
