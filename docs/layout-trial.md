# Layout trial

**A complete re-route of the board, first tried on the `layout-trial` branch. It is now the rev 3 layout, merged to `master` on 21 December 2026. No board has been built from it yet.**

![Before and after](images/layout-trial.png)

Only R426 and D209 have moved, and the circuit is unchanged. The heater tracks only shift slightly at the EL34 sockets. The routing was first done by a script, then tidied by hand. The heater tracks are now locked so KiCad's clean-up can't remove them.

## What changed

1. **Ground plane kept whole.** High-voltage tracks moved to the bottom, with short hops on top where they have to cross. Low-voltage tracks may use the top where that gives a direct route, because they only cut a slot about 1.5 mm wide (5.5 mm for high voltage).
2. **Rectifier ground currents kept out of the plane.** D203/D204, D205 and D207 now each have their own 2 mm ground track straight to C205, C202 and C204. The only join to the plane is at the capacitor.
3. **Simpler supply feeds.**
   - B+ runs in one line from R208 to C210, and channel 1 taps off on the way, as it did originally. The shared 30 mm or so of track is about 15 mΩ, which is negligible.
   - Channel 1's B+out goes straight across the top from R334 to the transformer terminal, then down to C307, with no vias. Channel 2 can't copy this, because R434 is over by the power supply.
   - V_Driver goes from D206 to C203 first, then on to the rest. R205 joins the track between them.
   - V_Bias runs from R209 past D210 and R212 to C211. Channel 1 taps off near R209.
4. **PlateA moved away from the input:** 6.4 mm from the input track, up from 3.4 to 3.8 mm.
5. **Wider supply tracks:** see [Track widths](#track-widths).
6. **Second ground area on the bottom**, covering the same part of each channel (around C307 and C407) and linked across the middle, below the rectifier tracks. 65 vias join it to the top plane. It lowers the resistance of the supply returns, and is shaped to stay clear of the rectifier ground tracks and the input sockets. It isn't a copy of the top zone, because that would merge with the rectifier ground tracks.
7. **Ground pulled back from Q201's heatsink:** 2.25 mm at first; now 2.5 mm, set in the heatsink footprint, with R202 moved 0.25 mm. HS202 uses 1.0 mm.
8. **R426 moved 2.3 mm towards its socket,** to match R326, R327 and R427. It was further away in the original too.
9. **Heaters moved away from the EL34 screen pins.** The 2 mm runs shift 0.36 to 0.54 mm sideways at each socket, so the gap to pin 4 is 2.51 mm (was 1.97 to 2.15). Widths and layers are unchanged, and + still runs below −. The gap to the grid pin is now 1.7 mm (was about 2.1).
10. **New Q201 footprint,** `TO-220F-3_Vertical_MidLegForward2.54mm-TC`. The middle leg (drain) bends 2.54 mm forward, away from the heatsink, so the pins are 1.69 mm apart instead of 0.64. D209 moves 2.3 mm to keep clear. The outer pins and heatsink haven't moved.
11. **Longer footprints for R208 and R210** (15.24 mm between holes), added after the results below. R211 moves up 1 mm, and the tracks around R208 and TH201 are re-routed. R208's pad is 2.7 mm from the heatsink outline. DRC still shows 35 clearance errors, and the HT smoothing figure rises to 57 µV per amp.

## Track widths

Everything is 0.5 mm unless listed. With 35 µm copper, that carries about 1.4 A for a 10 °C rise (IPC-2221 estimate), far more than any signal, bias or driver track needs.

| Tracks | Width |
|---|---|
| HT, bias and driver supply inputs, B+, B+A, B+B, B+out | 1 mm |
| ULA, ULB | 0.8 mm |
| Rectifier ground tracks | 2 mm |
| Loop breaker | 3 mm |
| Heaters (widths unchanged) | 2 mm, with 1 mm links |

- Both halves of each pair now match. B+A and ULA had been widened but not B+B and ULB, and the same went for some transformer inputs.
- Q201's source track stays at 0.5 mm, because there is no room for more between its pins. It is about 10 mm long.
- The heaters are the busiest tracks. If all six valves are fed from one connector, about 6.6 A flows in the short 2 mm track beside it: roughly 30 °C rise by the same estimate. That is acceptable, but 70 µm (2 oz) copper would help if you reorder.

## Results

| | Before | Trial |
|---|---|---|
| Signal and supply track on top | 799 mm | 467 mm |
| Signal and supply track, both sides | 4,065 mm | 4,098 mm |
| Vias | 3 | 94 (65 join the two ground areas) |
| Ground plane area, top | 31,192 mm² | 32,716 mm² |
| Ground area, bottom | none | 9,954 mm² |
| Unconnected | 0 | 0 |
| Clearance errors | 45 | 35 (see below) |

Calculated ground noise between the two inputs, in µV per amp of current:

| Source | Before | Trial |
|---|---|---|
| Bias rectifier | 178 | 0 |
| HT rectifier | 29 | 0 |
| Driver rectifier | 27 | 0 |
| Channel 1 supply return | 446 | **560 (worse)** |
| Channel 2 supply return | 345 | 368 (slightly worse) |
| HT smoothing, C205 to C210 | 45 | 51 (slightly worse) |

These come from a simple resistance model of the ground copper. They leave out magnetic pick-up, and nothing has been built or measured. The zeros mean "none through the plane", not "no noise".

### Is the supply return noise audible?

**Almost certainly not.** It was 724 before the bottom ground area was added. The original board does better partly because channel 1's V_neg track cuts the plane and steers this current away from the input.

- **Playing loud:** 100 mA of audio current in the return would give about 56 µV between the inputs, against 45 µV on the original. With a 1 V input signal that is about 85 dB down, and only while the music is loud.
- **Idle:** 1 mA of ripple would give about 0.6 µV, or 120 dB down.

Both currents are assumed, not measured. This voltage also only matters where the source joins the two input grounds. Copying the original's cut in the plane would gain a little more, but isn't worth breaking up the ground for.

## Direct or on the bottom?

The first version avoided the top layer too strongly, so some tracks took long detours. This version lets low-voltage tracks take the direct route on either side.

| Track | Original | First version | Now |
|---|---|---|---|
| Ch 1 GridB | 61 mm | 82 mm | 59 mm |
| Ch 2 V_neg | 203 mm | 277 mm | 233 mm |
| Ch 1 V_neg | 192 mm | 223 mm | 207 mm |
| V_Driver | 293 mm | 296 mm | 237 mm |

**PlateA** is longer than the original on purpose (77 mm, was 55). It goes round the input instead of past it.

## ERC and DRC messages

- **ERC:** no errors. About 60 warnings remain, nearly all because KiCad's current symbols differ from the 2022 copies stored in the schematic.
- **DRC:** 35 clearance errors remain. 24 are the small transistors' base and emitter pins (0.43 mm, normally under 1 V apart) and 4 are Q202's pins (0.64 mm, normally a few volts). The other 7 are Q201's pins and the tracks to them: 1.69 mm at the tightest, against a 2.5 mm rule. The library mismatch warnings are only differences from KiCad's current footprints.
- Don't use "Update Footprints from Library" on the whole board. It could change pads and holes that are known to fit.

## Still to look at

- The two channels' tracks don't match exactly.
- The bottom ground area puts ground close to joints on the solder side. High-voltage copper keeps its 2.5 mm gap, but take care when soldering.
- Check that no via sits under metal or somewhere awkward for soldering.
- When fitting Q201, bend the middle leg forward before soldering. Check the bend against a real part before ordering boards.
- The current Gerbers were re-exported from this layout on 20 December 2026. The README pictures are regenerated by GitHub Actions.
