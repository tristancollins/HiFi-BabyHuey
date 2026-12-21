# BoM review (December 2026)

## Where to order

Stock was checked live on **21 December 2026**, for one amp. **All 55 lines can come from either supplier**, in one order:

| | Digikey | Mouser |
|---|---|---|
| Order list, for upload | [order-digikey.csv](../bom/order-digikey.csv) | [order-mouser.csv](../bom/order-mouser.csv) |
| Stock and prices | [digikey-stock.csv](digikey-stock.csv) | [mouser-stock.csv](mouser-stock.csv) |
| Differences from the BoM | Five substitutes, below | 38 mm heatsink is the version without screw holes: drill one |

Both sets of order numbers are in the main sheet of `BabyHuey.xlsx`. After changing it, run `tools/orders.py` to remake the lists. Not in either: valves, valve sockets, transformers and standoffs, nor the panel LED (discontinued; Tristan is reusing the existing one).

Digikey substitutes:

| Ref | BoM part | Digikey | Notes |
|---|---|---|---|
| C206, C211, C304, C305, C404, C405 | EEU-EE2C470 | EEU-ED2C470 | Same maker, value and voltage. 10 mm wide, 5 mm pitch |
| C208 | UPM2W100MHD | UPS2W100MHD1TN | 16 mm wide, 7.5 mm pitch, 105 °C. Discontinued, 250 left |
| C302, C303, C402, C403 | WIMA MKP1J032205F00JYSD | TDK B32653A6224J000 | Polypropylene, 630 V DC, 26.5 x 8.5 mm, 22.5 mm pitch |
| D101-D104 | SF51-B | SB550A-E3/54 | 5 A, 50 V, same package, but a Schottky, so the loop breaker conducts at a lower voltage |
| HS202, and the spare for HS201 | HSE-B20250-040H | HSE-B20254-035H | Same 25.4 mm pin spacing, screw holes at 13.5 and 18.3 mm: use the upper one. On Q201 it leaves only about 2.5 mm to bend the middle leg |

None of the substitutes has been tried on a board. Several makers sell a "2N5551" and a "UF4007": the Digikey list uses onsemi's.

**2N5551BU pin order: checked, and it matches the board.** From [onsemi's datasheet](https://www.onsemi.com/pdf/datasheet/2n5551t-d.pdf) (case 135AN), with the flat face towards you and the legs down, it is emitter, base, collector from left to right. All 12 positions on the board are wired the same way. When fitting them:

- Match the flat face to the flat side of each printed outline. Some are turned 180° on the board.
- Bend the middle leg back slightly, towards the rounded side: its hole is set back 1.27 mm.
- Look for solder bridges between emitter and base, where the pads are 0.43 mm apart.

## Changed

These keep the same value and footprint. They are updated in `BabyHuey.xlsx`, the schematic and the board file.

| Ref | Was | Now | Why |
|---|---|---|---|
| C206, C211, C304, C305, C404, C405 | UPS2C470MHD1TO | EEU-EE2C470 | End of life. The new part is 10 mm wide on a 12.5 mm footprint, same 5 mm pitch |
| C207, C306, C406 | UVR1E470MDD1TD | EEU-FR1E470 | End of life |
| Q201 | FQPF8N60C | FCPF11N60F | End of life, no stock. [Why this one](#q201-the-alternative-fet) |
| C209 | 517D106M160CC6AE3 | UCS2C100MPD | Obsolete |
| C302, C303, C402, C403 | MKP10-.226305P22 | MKP1J032205F00JYSD | No stock. Same WIMA range; its size matches the footprint |
| J101-J106, J108-J111 | 5441537 | 1935161 | End of life. The new part is the one the footprint is named after |
| 2N5551 (12) | Central | Diotec | Central's was not listed. **Compare the pin order (E-B-C) with the datasheet before soldering.** Done for onsemi's 2N5551BU, [above](#where-to-order), but not for Diotec's |
| C101 | Labelled 100n | Labelled 150n | The part listed, R463I315040H2M, has always been 150n. It bypasses R101 in the ground loop breaker, so the value isn't critical |
| R308, R309, R408, R409 | 5083NW220K0JA100, then FMF200FTE52-220K | PR02000202203JR500 (Vishay PR02, Mouser 594-5083NW220K0J) | FMF200 has a 15.5 mm body, too long for the footprint's 15.24 mm hole spacing. PR02 is 10.0 × 3.9 mm max, the same resistor as the original, on a different reel |
| R204, R312, R313, R335, R336, R412, R413, R435, R436 (1M) | MF0207FRE52-1M | HVR2500001004FR500 | Not needed for voltage: it is the part R202 needs, so all ten 1M resistors are now one BoM line. Same 1% tolerance and footprint. Its higher noise limit (5 µV/V) and ±200 ppm/K drift don't matter in these positions |
| 1k, 1k 2W and 47k 2W resistors | Distributor codes | Manufacturer part numbers | Same or equivalent parts, now easier to look up |

Also in the spreadsheet:

- Replaced part numbers are kept in the Notes column.
- The parts not fitted (C301, C401, R301, R401) and R213 are listed again at the bottom. R213 stays "TBD" on purpose: it sets the panel LED brightness, chosen at build time with a trimmer to match the preamp. They were in the first BoMs in 2021.
- R323/R423: 22k, 33k and 39k are alternatives for the shunt feedback. Fit one value; 22k is the default and 33k has also been used (#125, #165). [Simulated comparison](#r323r423-shunt-feedback-value).
- `Mouser` sheet: 100r is now 10 and the 500R trimmer is now 3, to match the board.

## Still to decide

| Ref | Issue | Suggestion |
|---|---|---|
| Q201 | No stock, end of life | Use FCPF11N60F, with a taller heatsink. See below |
| Q305, Q308, Q405, Q408 | STU9HN65M2 is end of life; 709 left | Keep it while it lasts. The alternative is STU7N60M2 (2,824 in stock), see below |
| C208 | UPM2W100MHD is end of life; 4,573 left | Keep for now. UCY2W100MPD is current, but needs a 5 mm pitch footprint |
| R302/R402 and RV301/RV401 | The BoM lists both, but only one of each pair should be fitted (#138) | Now noted in the spreadsheet. The schematic already says "Populate only one" |

### STU7N60M2 instead of STU9HN65M2

It should work the same, with no other changes, but nobody has tried it here. Both are ST MDmesh M2 parts in the same package, with the same pin order.

| | STU9HN65M2 | STU7N60M2 | What the circuit needs |
|---|---|---|---|
| Voltage | 650 V | 600 V | About 90 V at idle, well under 300 V with signal |
| Current | 5.5 A | 5 A | About 1.5 mA |
| Gate threshold | 2 to 4 V | 2 to 4 V | The bias trimmers take up any difference |
| Input capacitance | 325 pF | 271 pF | Lower is slightly easier to drive |

They are source followers, so gain hardly depends on the FET. Set the bias again after changing them, and use the same type in all four places. The STU9HN65M2 figures are from the STF9HN65M2 datasheet (the same FET in another package), because ST's own file would not download.

### R323/R423: shunt feedback value

**22k stays as the default.** 33k and 39k stay on the BoM as options, because other builders have used them.

Simulated on 21 December 2026 with the repo's LTspice models, at 400 V B+, 40 mA per valve and an 8 ohm load:

| | 22k | 33k | 39k |
|---|---|---|---|
| Gain | 22.2 dB | 21.4 dB | 21.0 dB |
| Input for 20 W | 1.04 V rms | 1.16 V rms | 1.22 V rms |
| Output impedance | 5.7 ohm | 4.9 ohm | 4.6 ohm |
| Distortion at 1 W | 0.20% | 0.20% | 0.20% |
| Distortion at 10 W | 1.5% | 1.6% | 1.6% |
| Distortion at 20 W | 2.5% | 2.8% | 3.1% |
| Power at 3% distortion | 24 W | 21 W | 19.5 W |

A higher value gives more feedback: slightly less gain and lower output impedance, but more distortion near full power. It doesn't affect the bias. Match levels when comparing by ear.

The model leaves out supply sag, transformer saturation and real speaker loads, and uses a stand-in for the source follower FETs. Trust the differences more than the absolute figures. Nothing has been measured.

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
- C208 at 47u lowers the peak (about 28 W), but doubles the heat after a fast restart (about 38 J). Pete Millett advises a **short** gate delay, no more than about 20 ms (#219). See [Q201 history](#q201-history).
- Nobody in the thread reports trying it.

### Q201 history

**How we got here.** The Baby Huey copied the capacitance multiplier ripple filter from Pete Millett's designs, with his FET, FQPF8N60C. It is now end of life, and listings from marketplace sellers are often fakes. Builders tried substitutes from 2024 onwards. Some failed, all at switch-on or after a quick off-and-on, and usually took R208 and D209 with them (see the table above).

**Pete Millett's reply, post #219** ([original](https://www.diyaudio.com/community/threads/stereo-el34-baby-huey-build-log-an-engineers-baby-huey.383564/post-8207180)). In summary:

- At switch-on the source is at 0 V and the drain at the full unloaded supply voltage. Some MOSFETs go outside their safe operating area (SOA) then.
- SPP17N80C3 "doesn't look much worse than the R6004JNXC7G" that he used in his EL84 amp, where B+ is lower.
- "The old FQPF8N60A had a much better SOA... 1A 10mS was like 500V, compared to the new ones that are closer to 100V." So a new FQPF8N60C may not be as tough as the parts these designs were proved with.
- Most small FET datasheets don't show the SOA in this region. IXYS make some with an extended SOA. He found FCPF11N60F "looks promising". His link was to the [FCP16N60 datasheet](https://www.onsemi.com/pdf/datasheet/fcp16n60-d.pdf), a related part; the FCPF11N60F has [its own](https://www.onsemi.com/pdf/datasheet/fcpf11n60f-d.pdf).
- A 1000 V or 1200 V FET usually has a wider SOA, though not always by as much as you'd expect.
- Limit the current at switch-on. He noted the board already has an inrush limiter (TH201).
- The gate time constant should be "just enough for ripple rejection. Probably no more than 20mS". If it is too slow, the FET works in its linear region for longer.
- Simulate the switch-on in LTspice to see the actual voltage and current.
- Don't buy semiconductors from China: "at least half are fake and relabeled."

**What Pete uses now.** His 2025 EL84 Engineer's Amp has the same filter ([schematic](http://www.pmillett.com/file_downloads/meamp2_sch.pdf), [BoM](http://www.pmillett.com/file_downloads/meamp2_BOM.pdf)):

| | Baby Huey | Pete's EL84 amp, 2025 |
|---|---|---|
| FET | FQPF8N60C | Rohm R6004JNXC7G. His BoM lists STF6N60M2 as the alternative, noting "SOA is limiting factor!" |
| Supply into the filter | About 430 V | About 320 V |
| Gate network | R201 22k from the drain, C208 10u, R202 1M: about 0.2 s | 47k from the drain, 22u, 1M: about 1 s |
| Gate protection | D209, 10 V zener; R206 gate resistor, now 1k | 18 V zener; 1k gate resistor |
| Source resistor | R208, 22R | None |
| Switch-on current limit | TH201 | CL-140 thermistor |
| Heatsink | Not connected | Grounded, so a FET with a metal tab must be insulated |

His older DCPP designs used FQPF8N60C, and FQPF8N60CFT in the 2017 version. His newest valve designs use IXTP08N100D2 FETs, but not in this filter.

**The gate time constant.** Pete's 20 ms advice doesn't match his own EL84 amp, which is about 1 s. The model behind the table above was used to test it. These figures are from the model, with FCPF11N60F and 210 mA of valve current:

| Gate network | Restart after 4 s: peak power | Total heat | FCPF11N60F chip rise | B+ ripple |
|---|---|---|---|---|
| C208 10u, about 0.2 s (as built) | 78 W | 20 J | 68 °C | About 1.0 V p-p |
| C208 2.2u, about 50 ms | 98 W | 16 J | 77 °C | About 1.1 V p-p |
| C208 1u, about 20 ms | 98 W | 16 J | 76 °C | About 1.4 V p-p |

A faster gate lowers the total heat, but the FET turns on harder and the peak chip temperature goes up. It also filters less ripple. So C208 stays at 10u. This disagrees with Pete's rule of thumb, so treat it as a model result: nothing has been measured.

**Where that leaves Q201:**

- Fit FCPF11N60F, with the tallest heatsink that fits.
- Avoid quick off-and-on.
- If Q201 fails, replace it together with D209 and R208.
- Buy semiconductors only from authorised distributors.
- If Q201 keeps failing, a 1 H 300 mA choke instead of the filter is the most robust option. It worked in the thread (#108, #221).

### Parts around Q201

- **R208: 22R, 2 W.** It dissipates about 0.6 W at the 160 mA measured in #103, and about 1 W at the 210 mA worked out in #188. The original was 0.6 W. Don't reduce its value: it limits the switch-on current.
- **R206: 1k**, as issue #6. If B+ is shorted, C208 discharges through R206 and D209. At 100R that is about 4 A through a 0.5 W zener; at 1k it is about 0.4 A. Both values ran normally (#130), though 100R gave a shorter hum at switch-on (#165).
- **If Q201 fails, replace Q201, D209 and R208 together.** An open D209 leaves the new FET's gate unprotected.
- **Heatsink:** both SPP17N80C3 and FCPF11N60F builders fitted a larger one. Q201 runs at about 2 W at 160 mA and 2.8 W at 210 mA. The table is for 2.8 W, with 40 °C air inside the chassis and a restart after 4 s. The last column should stay under 150 °C. These [taller versions](https://cdn.eicom.ru/media/PDF/8022585.pdf) have the same profile and the same 25.4 mm pins, so the board doesn't change.

| Heatsink | Height | Stock, price | Heatsink temperature | FCPF11N60F chip, peak |
|---|---|---|---|---|
| HSE-B20250-040H (now) | 25 mm | 385, £0.81 | about 87 °C | about 166 °C |
| HSE-B20380-040H (first choice) | 38 mm | Digikey 71, £1.12; Mouser none | about 73 °C | about 152 °C |
| HSE-B20500-040H | 50 mm | 1,759, £1.17 | about 68 °C | about 148 °C |

  There isn't 50 mm of height in Tristan's chassis, so 38 mm is the first choice for HS201, subject to the height check below. The BoM orders one 38 mm and two 25 mm: one for HS202, and one for HS201 in case the 38 mm doesn't fit. From Digikey, order the standard HSE-B20380-040H ([drawing](https://www.sameskydevices.com/product/resource/hse-b20x.pdf)), which has screw holes. The [-01 version](https://www.sameskydevices.com/product/resource/hse-b20x-01.pdf), listed here before, has none, but Mouser has 440 at £0.90: if you use it, drill 3.2 mm, 19.9 mm up from the bottom edge, and deburr it. HSE-B20381-035H (38 mm, 5,103 in stock, £1.02) has holes and the same pin spacing, but a different profile: check the FET still lines up before using it.
- **Avoid quick off-and-on.** Let the valves cool for a minute or so first.

### Fitting Q201: use the upper screw hole

The 25 mm heatsink has screw holes 15 and 19.9 mm above the board, and the 38 mm one has a third at 25 mm. The Jan 2022 build uses the 15 mm hole. **Rev 3 needs the 19.9 mm hole on Q201**, because the middle leg has to be bent. From the FCPF11N60F datasheet drawing (case 221AT):

| | 15 mm hole | 19.9 mm hole |
|---|---|---|
| Body to board | about 2.4 mm | about 7.3 mm |
| Wide part of the legs (up to 1.47 mm wide, 3.2 mm long) | Hits the board: the holes are 1.2 mm | Ends about 4 mm above the board |
| Room to bend the middle leg | None | Enough |
| Leg below the board, for soldering | - | about 3 to 4 mm |

1. Bend the middle leg 2.54 mm forward, away from the heatsink, starting below the wide part. Grip the leg next to the body with pliers, so the bend doesn't stress the case.
2. Screw the FET to the heatsink, so the hole sets its height.
3. Fit both to the board, check the legs aren't strained, and solder last.

Q202 has straight legs and the standard footprint, so the bend doesn't apply to it.

### Heatsink height, and the wide alternative

The valve sockets are on the back of the board, so the heatsinks hang down into the chassis. Taking the standoffs as 1/4 inch (6.35 mm, to be confirmed) and the board as 1.6 mm, the board's component side is about 8 mm below the inside of the top panel. Leaving 4 mm below the heatsink:

| Heatsink height | Internal chassis height needed |
|---|---|
| 25.4 mm | about 37.5 mm |
| 38.1 mm | about 50 mm |
| 50.8 mm | about 63 mm |

**Tristan's chassis:** the front panel is 56 mm high. If it covers the edges of the top and bottom panels, the inside is about 50 mm with 3 mm panels, and the 38 mm heatsink just fits. To check on the existing amp (unplugged and discharged): there should be **41 mm or more** from the component side of the board, next to Q201, to the inside of the bottom panel, with no screw heads, feet fixings or wiring in the way.

If 38 mm doesn't fit, a **wider** 25.4 mm one should cool better than any height of the present profile up to 50 mm. **Not on the board or the BoM: this is an option.**

| | Size (W x D x H) | Rating, natural convection | Heatsink temperature | FCPF11N60F chip, peak |
|---|---|---|---|---|
| HSE-B20250-040H (now) | 34.5 x 12 x 25 mm | 15 °C/W | about 87 °C | about 166 °C |
| HSE-B20380-040H (first choice) | 34.5 x 12 x 38 mm | 10.1 °C/W | about 73 °C | about 152 °C |
| Fischer SK 129 25,4 STS | 42 x 25 x 25.4 mm | 6.5 °C/W | about 64 °C | about 143 °C |

- The SK 129 rating is from an RS listing, and another RS page gives 3.5. Check it with Fischer's datasheet. Its temperatures here assume 8.5 °C/W, because heatsinks do worse than their rating at low power. Same 2.8 W, 40 °C air and restart after 4 s as the table above.
- It has the same 25.4 mm pin spacing, and screw holes at 13.5 and 18.3 mm. [Drawing](https://www.triopak.fi/files/product/Fisher%20Elektronik/SK129-25STS.pdf).
- Aavid's 529802B02500G (38.1 mm, 3.7 °C/W) and 530002B02500G (63.5 mm, 2.6 °C/W) have nearly the same outline. The library already has a footprint for the 530002B02500G, which could be the starting point.
- **It needs a layout change.** In the present position it would hit R201, R202, R206, R208, D209, C208 and C210. Moved about 5.5 mm towards the input side, together with Q201, only C208 is in the way, by about 4 mm. Then re-route around Q201, refill, and repeat the release checks.

Datasheets: [SPP17N80C3 and SPA17N80C3](https://www.infineon.com/dgdl/Infineon-SPP_A17N80C3-DS-v02_07-en.pdf), [FCPF11N60F](https://www.onsemi.com/products/discrete-power-modules/mosfets/fcpf11n60f), [WIMA MKP 10](https://www.wima.de/wp-content/uploads/media/e_WIMA_MKP_10.pdf).
