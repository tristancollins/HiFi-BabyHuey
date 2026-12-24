# Build checklist: shortest to tallest

For the rev 3 board ("Dec 2026"), with the parts ordered from Digikey. All 187 fitted parts, in soldering order, with the heatsinks last. 3xx parts are channel 1 and 4xx are channel 2.

Heights are how far each part stands above the board: from Digikey where it lists them ([list](digikey-heights.csv)), otherwise from datasheets. **\*** means an estimate, so check those against the real parts.

**Leave empty:** C301, C401, R301 and R401 (not used), R302 and R402 (the trimmers RV301 and RV401 replace them), and R213 (sets the panel LED brightness: choose it when the LED is connected). J107 is a pad for a soldered wire.

## 1. Zener diodes (1.9 mm, 6 parts)

The banded end goes to the square pad.

| Value | Qty | Fitted |
|---|---|---|
| BZX79C10 | 6 | ☐&nbsp;D209 ☐&nbsp;D210 ☐&nbsp;D303 ☐&nbsp;D304 ☐&nbsp;D403 ☐&nbsp;D404 |

## 2. Small resistors (2.3–2.5 mm, 64 parts)

R334 and R434 are slim but long: they go in the wider-spaced holes.

| Value | Qty | Fitted |
|---|---|---|
| 10R 1% | 4 | ☐&nbsp;R328 ☐&nbsp;R329 ☐&nbsp;R428 ☐&nbsp;R429 |
| 10R 1W flameproof (PR01) | 1 | ☐&nbsp;R209 |
| 10R 2W (G003) | 2 | ☐&nbsp;R334 ☐&nbsp;R434 |
| 100R | 8 | ☐&nbsp;R317 ☐&nbsp;R318 ☐&nbsp;R319 ☐&nbsp;R320 ☐&nbsp;R417 ☐&nbsp;R418 ☐&nbsp;R419 ☐&nbsp;R420 |
| 270R | 4 | ☐&nbsp;R332 ☐&nbsp;R333 ☐&nbsp;R432 ☐&nbsp;R433 |
| 390R | 4 | ☐&nbsp;R321 ☐&nbsp;R322 ☐&nbsp;R421 ☐&nbsp;R422 |
| 470R | 2 | ☐&nbsp;R304 ☐&nbsp;R404 |
| 1k | 14 | ☐&nbsp;R206 ☐&nbsp;R207 ☐&nbsp;R306 ☐&nbsp;R307 ☐&nbsp;R310 ☐&nbsp;R311 ☐&nbsp;R326 ☐&nbsp;R327 ☐&nbsp;R406 ☐&nbsp;R407 ☐&nbsp;R410 ☐&nbsp;R411 ☐&nbsp;R426 ☐&nbsp;R427 |
| 22k | 4 | ☐&nbsp;R201 ☐&nbsp;R203 ☐&nbsp;R314 ☐&nbsp;R414 |
| 47k | 3 | ☐&nbsp;R211 ☐&nbsp;R305 ☐&nbsp;R405 |
| 100k | 2 | ☐&nbsp;R303 ☐&nbsp;R403 |
| 220k | 4 | ☐&nbsp;R315 ☐&nbsp;R316 ☐&nbsp;R415 ☐&nbsp;R416 |
| 330k | 2 | ☐&nbsp;R205 ☐&nbsp;R212 |
| 1M high-voltage (HVR25) | 10 | ☐&nbsp;R202 ☐&nbsp;R204 ☐&nbsp;R312 ☐&nbsp;R313 ☐&nbsp;R335 ☐&nbsp;R336 ☐&nbsp;R412 ☐&nbsp;R413 ☐&nbsp;R435 ☐&nbsp;R436 |

## 3. UF4007 diodes (2.7 mm, 8 parts)

The banded end goes to the square pad. They do not all face the same way.

| Value | Qty | Fitted |
|---|---|---|
| UF4007 | 8 | ☐&nbsp;D201 ☐&nbsp;D202 ☐&nbsp;D203 ☐&nbsp;D204 ☐&nbsp;D205 ☐&nbsp;D206 ☐&nbsp;D207 ☐&nbsp;D208 |

## 4. Larger resistors (3.5–4 mm, 15 parts)

R210 is the high-voltage 330k (HVR37), not one of the small 330k. R208 looks like these but stands off the board: keep it for step 11.

| Value | Qty | Fitted |
|---|---|---|
| 1k 2W | 4 | ☐&nbsp;R330 ☐&nbsp;R331 ☐&nbsp;R430 ☐&nbsp;R431 |
| 22k 2W | 2 | ☐&nbsp;R323 ☐&nbsp;R423 |
| 47k 2W | 4 | ☐&nbsp;R324 ☐&nbsp;R325 ☐&nbsp;R424 ☐&nbsp;R425 |
| 220k 2W | 4 | ☐&nbsp;R308 ☐&nbsp;R309 ☐&nbsp;R408 ☐&nbsp;R409 |
| 330k high-voltage (HVR37) | 1 | ☐&nbsp;R210 |

## 5. Ground loop breaker diodes (5.3 mm, 4 parts)

The banded end goes to the square pad.

| Value | Qty | Fitted |
|---|---|---|
| SB550A (SF51-B on the board) | 4 | ☐&nbsp;D101 ☐&nbsp;D102 ☐&nbsp;D103 ☐&nbsp;D104 |

## 6. LEDs (5.6 mm, 4 parts)

These must be red. The long lead (anode) goes to the round pad, marked +.

| Value | Qty | Fitted |
|---|---|---|
| Red 3 mm | 4 | ☐&nbsp;D301 ☐&nbsp;D302 ☐&nbsp;D401 ☐&nbsp;D402 |

## 7. Test points (5.6 mm, 10 parts)

| Value | Qty | Fitted |
|---|---|---|
| Black (Keystone 5006) | 10 | ☐&nbsp;TP301 ☐&nbsp;TP302 ☐&nbsp;TP303 ☐&nbsp;TP304 ☐&nbsp;TP305 ☐&nbsp;TP401 ☐&nbsp;TP402 ☐&nbsp;TP403 ☐&nbsp;TP404 ☐&nbsp;TP405 |

## 8. Trimmers (6.4 mm, 10 parts)

Check the code on each one: 501, 102 or 503. RV301 and RV401 are fitted **instead of** R302 and R402. Before power-up, set them to 680R, measured across the empty R302 and R402 holes.

| Value | Qty | Fitted |
|---|---|---|
| 500R (code 501; 470r on the board) | 3 | ☐&nbsp;RV201 ☐&nbsp;RV302 ☐&nbsp;RV402 |
| 1k (code 102) | 2 | ☐&nbsp;RV301 ☐&nbsp;RV401 |
| 50k (code 503) | 5 | ☐&nbsp;RV202 ☐&nbsp;RV303 ☐&nbsp;RV304 ☐&nbsp;RV403 ☐&nbsp;RV404 |

## 9. Ground loop breaker resistor (7.9 mm, 1 part)

| Value | Qty | Fitted |
|---|---|---|
| 10R 5W | 1 | ☐&nbsp;R101 |

## 10. Small transistors (about 8–9 mm\*, 16 parts)

Match the shape to the printed outline: some are turned 180°. On the 2N5551s, bend the middle leg back slightly, towards the rounded side, and look for solder bridges between emitter and base. On the STU9HN65M2s, the metal tab is live.

| Value | Qty | Fitted |
|---|---|---|
| 2N5551BU | 12 | ☐&nbsp;Q301 ☐&nbsp;Q302 ☐&nbsp;Q303 ☐&nbsp;Q304 ☐&nbsp;Q306 ☐&nbsp;Q307 ☐&nbsp;Q401 ☐&nbsp;Q402 ☐&nbsp;Q403 ☐&nbsp;Q404 ☐&nbsp;Q406 ☐&nbsp;Q407 |
| STU9HN65M2 | 4 | ☐&nbsp;Q305 ☐&nbsp;Q308 ☐&nbsp;Q405 ☐&nbsp;Q408 |

## 11. Hot resistor, stood off the board (about 9 mm\*, 1 part)

Stand it at least 5 mm off the board, clear of C205.

| Value | Qty | Fitted |
|---|---|---|
| 22R 2W flameproof | 1 | ☐&nbsp;R208 |

## 12. Terminal blocks (10–11.3 mm\*, 12 parts)

Wire entry faces the board edge.

| Value | Qty | Fitted |
|---|---|---|
| 6-way | 2 | ☐&nbsp;J112 ☐&nbsp;J113 |
| 2-way | 10 | ☐&nbsp;J101 ☐&nbsp;J102 ☐&nbsp;J103 ☐&nbsp;J104 ☐&nbsp;J105 ☐&nbsp;J106 ☐&nbsp;J108 ☐&nbsp;J109 ☐&nbsp;J110 ☐&nbsp;J111 |

## 13. Small electrolytics (12.5–13.5 mm, 4 parts)

The long lead (+) goes to the square pad.

| Value | Qty | Fitted |
|---|---|---|
| 47µ 25V | 3 | ☐&nbsp;C207 ☐&nbsp;C306 ☐&nbsp;C406 |
| 10µ 200V | 1 | ☐&nbsp;C212 |

## 14. Inrush thermistor (about 14 mm\*, 1 part)

It runs hot. Keep the disc off the board and clear of its neighbours.

| Value | Qty | Fitted |
|---|---|---|
| CL-140 | 1 | ☐&nbsp;TH201 |

## 15. Film capacitors (16.5–17.6 mm, 5 parts)

| Value | Qty | Fitted |
|---|---|---|
| 220n 630V | 4 | ☐&nbsp;C302 ☐&nbsp;C303 ☐&nbsp;C402 ☐&nbsp;C403 |
| 150n X2 | 1 | ☐&nbsp;C101 |

## 16. Medium electrolytics (17.5–20 mm, 7 parts)

The long lead (+) goes to the square pad. **On all seven, that is ground.**

| Value | Qty | Fitted |
|---|---|---|
| 10µ 160V | 1 | ☐&nbsp;C209 |
| 47µ 160V | 6 | ☐&nbsp;C206 ☐&nbsp;C211 ☐&nbsp;C304 ☐&nbsp;C305 ☐&nbsp;C404 ☐&nbsp;C405 |

## 17. Valve sockets (other side of the board, 6 parts)

Fit these from the back (solder side) and solder them on the component side, before the tall capacitors get in the way: C203 and C204 are close to U402. Line up the key or gap with the printed outline, and check each socket sits square. They are not in the Digikey order.

| Value | Qty | Fitted |
|---|---|---|
| 9-pin, for ECC83 | 2 | ☐&nbsp;U301 ☐&nbsp;U401 |
| Octal, for EL34 | 4 | ☐&nbsp;U302 ☐&nbsp;U303 ☐&nbsp;U402 ☐&nbsp;U403 |

## 18. Tall electrolytics (26.5–27 mm, 9 parts)

The long lead (+) goes to the square pad. **On C202 that is ground.**

| Value | Qty | Fitted |
|---|---|---|
| 2200µ 25V | 2 | ☐&nbsp;C203 ☐&nbsp;C204 |
| 470µ 100V | 2 | ☐&nbsp;C201 ☐&nbsp;C202 |
| 47µ 500V | 4 | ☐&nbsp;C205 ☐&nbsp;C210 ☐&nbsp;C307 ☐&nbsp;C407 |
| 10µ 450V | 1 | ☐&nbsp;C208 |

## 19. Q202 and its heatsink (25 mm, 2 parts)

Screw Q202 to the heatsink first, using the **upper (18.3 mm)** hole, then fit both to the board and solder last. Legs stay straight.

| Value | Qty | Fitted |
|---|---|---|
| Heatsink, 25 mm (HSE-B20254-035H) | 1 | ☐&nbsp;HS202 |
| FQPF7P20 | 1 | ☐&nbsp;Q202 |

## 20. Q201 and its heatsink (38 mm, 2 parts)

The 38 mm heatsink needs 41 mm or more from the board to the bottom panel. If there is less, use the spare 25 mm one, with its 18.3 mm hole. Bend the middle leg 2.54 mm forward, away from the heatsink, starting below its wide part. Screw Q201 on using the **19.9 mm** hole, try it in the board, then solder last. [Details](bom-review.md#fitting-q201-use-the-upper-screw-hole).

| Value | Qty | Fitted |
|---|---|---|
| Heatsink, 38 mm (HSE-B20380-040H) | 1 | ☐&nbsp;HS201 |
| FCPF11N60F | 1 | ☐&nbsp;Q201 |

## Before power-up

- ☐ Every electrolytic has its + lead in the square pad. **C202, C206, C209, C211, C304, C305, C404 and C405 have + to ground**, because they are on negative supplies
- ☐ Every diode has its band at the square pad, and D301, D302, D401 and D402 have their long lead at +
- ☐ Both MOSFETs on heatsinks are screwed down, and nothing metal touches the ground copper near them
- ☐ RV301 and RV401 are set to 680R
- ☐ RV303, RV304, RV403 and RV404 are fully counter-clockwise
- ☐ Every joint is soldered, with no bridges, and lead offcuts are cleared away
- ☐ The HT fuse F101 (T500mA, off the board) is in series with one 275 V wire to J101, and sleeved
- ☐ The mains earth goes straight from the inlet to a chassis bolt

Then follow the [power-up procedure](../README.md#power-up-procedure), which starts with the valves out.
