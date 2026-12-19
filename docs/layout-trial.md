# Layout trial

**A complete re-route of the board on the `layout-trial` branch, to show what could be improved. Review it before using it: don't order boards from it yet.**

![Before and after](images/layout-trial.png)

No part has moved, and the schematic and heater tracks are unchanged. The heater tracks are now locked so KiCad's clean-up can't remove them.

## What changed

1. **Ground plane kept whole.** Long tracks moved from the top to the bottom, with short hops on top where tracks have to cross.
2. **Rectifier ground currents kept out of the plane.** D203/D204, D205 and D207 now each have their own 2 mm ground track straight to C205, C202 and C204. The only join to the plane is at the capacitor.
3. **Supplies go to the capacitor first, then the load:** C210 (B+), C307 and C407 (each channel), C203 (driver), C211 (bias). Channel 1's B+ used to tap off before C210, and its bias feed before C211.
4. **PlateA moved away from the input:** 6.4 mm from the input track, up from 3.4 to 3.8 mm.
5. **Wider supply tracks:** most high-current supply tracks are now 1 mm instead of 0.5 mm.
6. **Ground pulled back from Q201's heatsink:** 2.25 mm. R202's pin is 2.28 mm away, so 2.5 mm would need a part to move.

## Results

| | Before | Trial |
|---|---|---|
| Signal and supply track on top | 799 mm | 153 mm |
| Vias | 3 | 44 |
| Ground plane area | 31,192 mm² | 33,148 mm² |
| Unconnected | 0 | 0 |
| Clearance errors | 45 | 45 (the same ones) |

Calculated ground noise between the two inputs, in µV per amp of current:

| Source | Before | Trial |
|---|---|---|
| Bias rectifier | 178 | 0 |
| HT rectifier | 29 | 0 |
| Driver rectifier | 27 | 0 |
| Channel 1 supply return | 446 | **677 (worse)** |
| Channel 2 supply return | 345 | 334 |
| HT smoothing, C205 to C210 | 45 | 55 (slightly worse) |

These come from a simple resistance model of the ground copper. They leave out magnetic pick-up, and nothing has been built or measured. The zeros mean "none through the plane", not "no noise".

Channel 1's supply return is worse because the plane now fills the corner around U302, so the current spreads further. It is smooth current compared with the rectifier pulses, and the same current disturbs the channel 1 feedback ground less (1,719 down to 971).

## Still to look at

- The routing was done by a script. It meets the rules, but some tracks take odd detours, and the two channels no longer match exactly.
- Channel 1's supply return, above. A slot in the plane or a dedicated return track may help.
- Check that no via sits under metal or somewhere awkward for soldering.
- Existing clearance errors remain: Q201's pins, heater to screen pins, and the small transistors.
- The Gerbers, and the pictures in the README, still show the old layout.
