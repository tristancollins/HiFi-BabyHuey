# Layout trial

**A complete re-route of the board on the `layout-trial` branch, to show what could be improved. Review it before using it: don't order boards from it yet.**

![Before and after](images/layout-trial.png)

No part has moved, and the schematic and heater tracks are unchanged. The heater tracks are now locked so KiCad's clean-up can't remove them.

## What changed

1. **Ground plane kept whole.** High-voltage tracks moved to the bottom, with short hops on top where they have to cross. Low-voltage tracks may use the top where that gives a direct route, because they only cut a slot about 1.5 mm wide (5.5 mm for high voltage).
2. **Rectifier ground currents kept out of the plane.** D203/D204, D205 and D207 now each have their own 2 mm ground track straight to C205, C202 and C204. The only join to the plane is at the capacitor.
3. **Supplies go to the capacitor first, then the load:** C210 (B+), C307 and C407 (each channel), C203 (driver), C211 (bias). Channel 1's B+ used to tap off before C210, and its bias feed before C211.
4. **PlateA moved away from the input:** 6.4 mm from the input track, up from 3.4 to 3.8 mm.
5. **Wider supply tracks:** most high-current supply tracks are now 1 mm instead of 0.5 mm.
6. **Ground pulled back from Q201's heatsink:** 2.25 mm. R202's pin is 2.28 mm away, so 2.5 mm would need a part to move.

## Results

| | Before | Trial |
|---|---|---|
| Signal and supply track on top | 799 mm | 437 mm |
| Signal and supply track, both sides | 4,065 mm | 4,218 mm |
| Vias | 3 | 31 |
| Ground plane area | 31,192 mm² | 32,716 mm² |
| Unconnected | 0 | 0 |
| Clearance errors | 45 | 45 (none on new tracks) |

Calculated ground noise between the two inputs, in µV per amp of current:

| Source | Before | Trial |
|---|---|---|
| Bias rectifier | 178 | 0 |
| HT rectifier | 29 | 0 |
| Driver rectifier | 27 | 0 |
| Channel 1 supply return | 446 | **724 (worse)** |
| Channel 2 supply return | 345 | 393 (slightly worse) |
| HT smoothing, C205 to C210 | 45 | 81 (worse) |

These come from a simple resistance model of the ground copper. They leave out magnetic pick-up, and nothing has been built or measured. The zeros mean "none through the plane", not "no noise".

Channel 1's supply return is worse because the plane now fills the corner around U302, so the current spreads further. It is smooth current compared with the rectifier pulses, and the same current disturbs the channel 1 feedback ground less (1,719 down to 1,061).

## Direct or on the bottom?

The first version avoided the top layer too strongly, so some tracks took long detours. This version lets low-voltage tracks take the direct route on either side.

| Track | Original | First version | Now |
|---|---|---|---|
| Ch 1 GridB | 61 mm | 82 mm | 59 mm |
| Ch 2 V_neg | 203 mm | 277 mm | 233 mm |
| Ch 1 V_neg | 192 mm | 223 mm | 207 mm |
| V_Driver | 293 mm | 296 mm | 268 mm |

These are longer than the original on purpose:

- **PlateA** (77 mm, was 55): goes round the input instead of past it.
- **B+ and V_Bias:** go to their capacitor before the load.

## Still to look at

- The routing was done by a script. It meets the rules, but it would benefit from tidying by hand, and the two channels no longer match exactly.
- Channel 1's supply return, above. A slot in the plane or a dedicated return track may help.
- Check that no via sits under metal or somewhere awkward for soldering.
- Existing clearance errors remain: Q201's pins, heater to screen pins, and the small transistors.
- The Gerbers, and the pictures in the README, still show the old layout.
