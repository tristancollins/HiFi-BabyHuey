# Using vias to improve the routing

**Vias are safe to use here and would tidy the layout. The noise benefit is real but small.**

The Dec 2023 board has only three vias, all on V_Driver. Other layer changes happen at component pins, so long tracks end up on top and cut slots in the ground plane.

## Trial

Every signal net with top-side track was re-routed automatically on a scratch copy, except the parts around Q201. **The real board file has not changed.**

![Before and after](images/via-trial.png)

| | Now | Trial |
|---|---|---|
| Signal track on top | 799 mm | 214 mm |
| Vias | 3 | 46 |
| Ground plane area | 31,192 mm² | 33,196 mm² |
| Unconnected | 0 | 0 |
| Bias rectifier noise between the two inputs | 178 µV per amp | 78 µV per amp |
| Ch 2 output stage into its own input | 78 µV per amp | 59 µV per amp |
| Driver rectifier noise between the two inputs | 27 µV per amp | 90 µV per amp |

Most figures improve, but a few get slightly worse. Running D205 and D207 straight to their capacitors, already on the rev 3 list, should deal with the rectifier rows.

The trial is a guide, not a finished layout. It has 47 clearance errors on the new tracks, all short by 0.07 mm or less, and its tracks are untidy.

## Suggested rules

1. **Keep the top layer for ground.** Route on the bottom by default.
2. **Where tracks cross, hop the low-voltage one.** A high-voltage track needs a 5.5 mm wide slot in the plane; a low-voltage one needs 1.5 mm.
3. **Keep hops short**, about 10 mm or less, and don't line them up into one long slot.
4. **Use 1.2 mm vias with a 0.6 mm hole.** That is ample for these signal, bias and B+ currents.
5. **Give high-voltage vias the same 2.5 mm clearance as pads**, on both layers.
6. **No vias in the heater feeds or the ground loop breaker.** They carry high or fault current and don't need them.
7. **Avoid vias under heatsinks, valve sockets and metal hardware.**

## Where to use them first

| Track | Change | Crossings to hop |
|---|---|---|
| Ch 2 B+out (77 mm on top) | Move to the bottom | LV-, GridA, B+A |
| Ch 1 B+A (154 mm on top) | Move to the bottom | ULA, GridA, heater pair |
| Both B+DriverB (47 mm each) | Move to the bottom | V_pos and the C302/C402 track |
| Both V_neg (94 and 131 mm) | Move to the bottom | V_pos, grid and bias tracks |
| Ch 2 GridB (58 mm) | Move to the bottom | V_neg, heater pair |
