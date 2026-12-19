# BoM review (December 2026)

Stock was checked live through Mouser's API on **18 December 2026**, for one board. Every line is in [mouser-stock.csv](mouser-stock.csv).

**51 of 55 order lines are in stock and current.** The only on-board part with no stock is **Q201**.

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
| Q201 | No stock, end of life | FCPF11N60F, see below |
| Q305, Q308, Q405, Q408 | STU9HN65M2 is end of life; 709 left | Buy now, or change to STU7N60M2 (2,824 in stock, same package). Not tried in this circuit |
| C208 | UPM2W100MHD is end of life; 4,573 left | Keep for now. UCY2W100MPD is current, but needs a 5 mm pitch footprint |
| Off-board LED | LXH387USBD-150 is obsolete | Choose another |
| R302/R402 and RV301/RV401 | The BoM lists both, but only one of each pair should be fitted (#138) | Now noted in the spreadsheet. The schematic already says "Populate only one" |
| R213 | "TBD" in the schematic | Give it a value or mark it DNP |

## Rating changes, for the rev 3 layout

Applied to the schematic, board and spreadsheet on 19 December 2026. All were in stock that day.

| Ref | Was | Now | Max body | Holes | Why |
|---|---|---|---|---|---|
| R208 (22R) | LR1F22R | PR02000202209JR500, 2 W flameproof | 12.0 x 3.9 mm | 15.24 mm | Issue #6. Runs at 0.6 to 1 W. Stand it at least 5 mm off the board |
| R209 (10R) | LR1F10R | PR01000101009JR500, 1 W flameproof | 8.0 x 2.5 mm | 10.16 mm | Carries about 22 mA, so 2 W isn't needed |
| R202 (1M) | MF0207FRE52-1M | HVR2500001004FR500, 0.25 W, 1,600 V | 7.5 x 2.5 mm | 10.16 mm | Sees about 420 V and 0.18 W |
| R210 (330k) | LR1F330K | HVR3700003303JR500, 0.5 W, 3,500 V | 12.0 x 4.0 mm | 15.24 mm | Sees about 350 V and 0.37 W |

Sizes are from the Vishay datasheets: [PR01/PR02](https://www.vishay.com/docs/28729/pr010203.pdf), [HVR25/HVR37](https://www.vishay.com/docs/30260/hvr2537.pdf).

Not applied yet:

| Ref | Proposed | Why |
|---|---|---|
| R206, R207 | 1k, MBB02070C1001FRP00 | Issue #6 |
| C205 | 500LXW47MEFR18X25 (500 V) | More voltage margin, same footprint |

## Q201: the alternative FET

Updated on 19 December 2026 after reading the [diyAudio build thread](https://www.diyaudio.com/community/threads/stereo-el34-baby-huey-build-log-an-engineers-baby-huey.383564/) from a paraphrased summary. Check the original posts before relying on a detail.

**Suggestion: FCPF11N60F, with C208 left at 10u.** Pete Millett suggested it in post #219. In #226 Eliad fitted it with a new D209, new resistors and a bigger heatsink, and it survived a fast off-and-on restart. It is an isolated package, so it needs no insulating kit. Mouser had 260 on 19 December 2026, and onsemi lists it as active. Its safe operating area has not been checked here.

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
- **Heatsink:** both SPP17N80C3 and FCPF11N60F builders fitted a larger one. Allow room for it.
- **Avoid quick off-and-on.** Let the valves cool for a minute or so first.

Datasheets: [SPP17N80C3 and SPA17N80C3](https://www.infineon.com/dgdl/Infineon-SPP_A17N80C3-DS-v02_07-en.pdf), [FCPF11N60F](https://www.onsemi.com/products/discrete-power-modules/mosfets/fcpf11n60f), [WIMA MKP 10](https://www.wima.de/wp-content/uploads/media/e_WIMA_MKP_10.pdf).
