# Design updates: Dec 2023 to rev 3

Corrections and improvements to the Dec 2023 design. Changes to the existing amp are in [build-alterations.md](build-alterations.md).

> **Do not order boards from the Dec 2023 Gerbers.** About 430 V is only 0.51 mm from ground. The Gerbers on this branch were re-exported on 20 December 2026, but the release checks below are not finished.

## Where things stand (21 December 2026)

**Start here when picking this up again.** The rev 3 design is complete enough to review, on the `build-and-rev3-lists` branch. No rev 3 board has been built or measured, and nothing is merged to `master`, which still holds the faulty Dec 2023 design. A set of PCBWay fabrication files (`BabyHuey.kicad_pcb.zip`: Gerbers, drill files, BoM and positions) was added on 21 December 2026. Its copper, masks, outline and holes are the same as in `Gerbers/`, and it gives the same clearance results. It was uploaded for a price only: nothing has been ordered. 2 oz copper was quoted at about $10 extra. Make a new set after any board change. The `layout-trial` and `bias-trimmer-resistors` branches are already merged into this one.

**Before ordering boards:**

1. Check there is 41 mm or more from the board to the bottom panel, for the 38 mm heatsink on Q201 ([details](bom-review.md#heatsink-height-and-the-wide-alternative)). Both heights are being ordered, so this only blocks the order if you might want the wide one instead, which needs a board change.
2. Choose Digikey or Mouser ([comparison](bom-review.md#where-to-order)), and repeat the stock check with `tools/digikey.py` or `tools/mouser.py`.
3. Merge to `master`, update the README warning, and close issues #6 and #7.

**Parts:** ordered from Digikey on 21 December 2026, with spares for Q201, Q202, D209 and R208. The panel LED, sockets and inlet on the chassis are not in that order.

**When the parts arrive, before soldering:** the 2N5551BU pin order is already checked ([how to fit them](bom-review.md#where-to-order)). For Q201, bend the middle leg of the FCPF11N60F 2.54 mm forward, use the heatsink's **19.9 mm** screw hole, and try it in the board ([how](bom-review.md#fitting-q201-use-the-upper-screw-hole)).

**After any board change:** refill the zones (B) and save in KiCad, then run `tools/check.sh`, `tools/gerbers.sh`, `tools/gerber_clearance.py` and `tools/ibom.sh` ([how](../tools/README.md)). The schematic PDF and README pictures update themselves on GitHub.

**Optional:** the unticked layout items in section 3, and "Rev 3" on the silkscreen. The board title block still has an old AISLER project ID in a comment.

**Decided, so no need to revisit:** one undivided ground plane, C208 stays at 10u, no on-board or per-valve fuses, no film capacitors beside C307 and C407, R213 stays "TBD", and the panel LED is left as it is. Reasons for Q201 and C208 are in [bom-review.md](bom-review.md#q201-history).

**The existing amp** (Jan 2022 board) is separate. None of its fixes are ticked off yet: start with the ground loop breaker, the first job in [build-alterations.md](build-alterations.md).

## Pictures

These date from before the re-route on `layout-trial`; the README has current pictures.

Done first: ground copper pulled back from the ~430 V nets.

![Changes done](images/rev3-done.png)

Planned at that point (a sketch; most of it is now done, see section 3):

![Changes planned](images/rev3-planned.png)

## 1. Must fix

- [x] **Restore HV clearances.** KiCad 7 renamed nets, so 39 of the 103 net-class rules matched nothing. The rules are now fixed, and the board has been refilled in KiCad 10. The re-exported Gerbers have been measured too (section 4).
- [x] **Default track widths.** New net classes, so a re-drawn track comes out at the width already used: VHV_Power (B+, B+A/B, B+out, HV±, rectifier output, Q201 drain) and HV_Power (LV±, LVin, Driver±) at 1.0 mm, Ground (GNDA) at 2.0 mm. Clearances are unchanged. All of B+ is now 1.0 mm, and the Q403 collector track 0.5 mm.
  - [x] Put these in `VHV` (2.5 mm): `Net-(Q201-D)`, `Net-(D201-K)`, `Net-(D209-K)`, `Net-(Q201-S)`.
  - [x] Re-assign the 30 stale `LV` and 5 stale `Safety` rules too.
  - [ ] Name these nets with labels in the schematic, so renaming can't break the rules again.
  - [x] Refill zones. Confirmed 2.5 mm from ground at D201, D202, TH201, C205, R201, R206, R208 and Q201.
- [x] **Heatsink pads to ground:** 0.25 mm in Dec 2023, 0.51 mm in Jan 2022. Now 2.5 mm round every heatsink hole in the footprint (`HSE-B20250-040H`), used on HS201. HS202 is set to 1.0 mm on the board: Q202's drain is the LV supply, in the HV class. R202 moved 0.25 mm to clear HS201.
- [x] **Keep the Dec 2023 ground loop breaker fix** (R101 in parallel with C101). Confirmed on the board, 21 December 2026.

## 2. Schematic and BoM

Details, proposed parts and the Mouser stock check: [bom-review.md](bom-review.md).

### [Issue #6](https://github.com/tristancollins/HiFi-BabyHuey/issues/6): R208 and R206

- [x] R208: 22R 2 W, flameproof, with a longer footprint. Stand it at least 5 mm off the board.
- [x] R206: 1k.
- [x] R209: 10R 1 W, flameproof, same footprint.
- [x] R207: 1k, to match R206.

### [Issue #7](https://github.com/tristancollins/HiFi-BabyHuey/issues/7): alternate MOSFET

- [x] Q201 is now FCPF11N60F, on the schematic, board and BoM. It replaces SPP17N80C3, which failed in one build after a fast restart. Reasons: [bom-review.md](bom-review.md).
- [ ] Fit a taller heatsink on Q201. 38 mm (HSE-B20380-040H) is the first choice, if it fits the chassis; a 25 mm one is ordered too. 50 mm is too tall for Tristan's. Same pins: [options](bom-review.md#parts-around-q201).
- [x] Note on the schematic that SPP17N80C3, or any other part with a metal tab, needs an insulating pad and shouldered bush: the tab is live, at about 430 V.
- [x] Correct the schematic note saying no isolation is needed. It only applies to the fully encapsulated parts.
- [x] Fix the heatsink pad clearance above before closing this issue.

### Ratings

- [x] C205, C210, C307 and C407: 500 V, same size.
- [x] R202 and R210: high-voltage types. R210 has a longer footprint.
- [x] R308, R309, R408, R409 (220k 2W): now Vishay PR02 (PR02000202203JR500, Mouser 594-5083NW220K0J): 10.0 × 3.9 mm max, 2 W, 500 V, fits the DIN0414 footprint. Yageo FMF200 (15.5 × 5.0 mm) was too long, which explains the 2022 "too big for footprint" note.

### BoM tidy-up

- [x] R302/R402 and RV301/RV401: marked as alternatives in the spreadsheet. The schematic already says "Populate only one", but one builder fitted both, so consider a note on the silkscreen.
- [x] D301, D302, D401, D402: a "+" by each anode (round pad), "Red" printed on the board, and a schematic note that they must be red. One builder fitted them reversed, and blue ones upset the current source.
- [x] C206 row: "proper part number" UPW2C100MPD looks like a 10u part, but the row is 47u. It probably belongs to C209.
- [x] 470r trimmers: 3 needed (RV201, RV302, RV402), but the Mouser sheet has 2. The listed part (3339P-1-501LF) is 500R.
- [x] 100r: 10 on the main sheet, 12 on the Mouser sheet.
- [x] R323, R423: 22k is the default. 33k and 39k are alternatives; fit one value.
- [x] J112, J113: TE 282838-6 is a 6-way block at 10.00 mm pitch, 600-750 V, which matches the footprint. Mouser had 96 in stock on 20 December 2026 (79-day factory lead time). Don't substitute the 10.16 mm Buchanan blocks (e.g. 282843-6). C302, C303, C402, C403: the size was checked and fits.
- [x] Check stock and lifecycle of every part, especially Q201, Q202 and the 2N5551s.
- [x] Bring the spreadsheet and `bom/ibom.html` up to date (21 December 2026; InteractiveHtmlBom 2.13.0). Regenerate the iBOM after any further board or part change.

### Circuit additions

- [x] 1M from wiper to negative end on RV303, RV304, RV403 and RV404 (R335, R336, R435, R436), so an open wiper biases the valve off. Checked on the schematic, not tested on an amp.
- [x] HT fuse: F101 on the schematic as an off-board part, with the fuse options in a note, and on the BoM (a wire-ended fuse; the panel holder is optional). No on-board holder: there is no room near J101 without moving parts. Per-valve fuses dropped.
- [x] Note STU7N60M2 as the alternative to Q305, Q308, Q405 and Q408 (end of life).
- [ ] Optional (DNP) small RF capacitor at each input.

## 3. Layout

**Keep the heater tracks as they are,** apart from the small shift at the EL34 sockets on the `layout-trial` branch. Heater- runs along the top with Heater+ directly below it on the bottom, for most of its length. Don't move or thin them, and lock them before running KiCad's track clean-up.

Trial and suggested rules for using vias: [via-routing.md](via-routing.md).

Scripts for the checks and models used here (DRC/ERC comparison, Gerber clearance, net plots, ground-noise and switch-on models, Mouser lookups): [tools/](../tools/README.md).

A full re-route to review: [layout-trial.md](layout-trial.md).

In order of expected benefit:

- [x] Run D205's ground end straight to C202's ground pin. Done: a 2 mm bottom-layer track, 57 mm.
- [x] Run D207's ground end straight to C204's ground pin. Done: a 2 mm bottom-layer track, 45 mm.
- [x] Move channel 2's B+out track to the bottom layer where possible. Done: all on the bottom apart from short stubs.
- [x] Move channel 1's B+A track to the bottom layer, as in channel 2. Done. Channel 1's B+out still has 39 mm on top along the top edge, away from the input stage.
- [ ] Extend the ground plane under the input and feedback tracks (now 22-63% covered), and add a stitched bottom pour around each input stage, with full HV clearance.
- [ ] Re-route PlateA away from R306/R406 and the input grids.
- [x] EL34 sockets: increase heater to screen-pin spacing from 2.0-2.2 mm to 2.5 mm. Done on `layout-trial`.

**Leave alone:** paired heater routing, heater elevation, grid-stopper positions, per-channel supply filtering and the single ground plane.

## 4. Release checks

- [x] DRC: review every remaining clearance error. Done on 21 December 2026: all 35 accepted. None involves the ground plane or two separate parts. KiCad reports each pad pair once per copper layer, so there are 16 tight pin pairs:
  - 24 errors: base to emitter on the 12 2N5551s, 0.43 mm against 0.5 mm. Package pin spacing, normally under 1 V.
  - 4 at Q201, drain to gate and source: 1.69 mm against 2.5 mm, with the middle leg already bent. Up to about 430 V, briefly, at switch-on.
  - 3 at Q201, tracks: 2.39 mm, measured where each track enters its own pad. The pads are closer than that already.
  - 4 at Q202, drain to gate and source: 0.64 mm against 1.0 mm. The standard TO-220 footprint; normally a few volts, up to about 130 V at switch-on. Pads 1.5 mm wide instead of 1.9 would clear these, but leave only 0.2 mm of copper beside the hole, so the stronger pads stay.
- [x] Q201's pins were 0.63 mm apart. `layout-trial` uses a footprint with the middle leg bent forward, which gives 1.69 mm.
- [x] Set rev 3 and the date in the title blocks (21 December 2026). Both earlier versions say rev 1. The silkscreen says "Dec 2026", with no rev number.
- [x] Re-export Gerbers, drill files and zip (20 December 2026, KiCad 10, zones refilled; same layers and inch drill files as Dec 2023). The schematic PDF is regenerated by GitHub Actions. Re-export again after any further board change.
- [x] Measure the HV clearances in the exported Gerbers, not just in KiCad. Done on 20 December 2026, on the Gerbers from commit e399e84, using the net names KiCad writes into them. Copper gap from each net to GNDA, on both layers:
  - VHV and VHV_Power (rule 2.5 mm), 26 nets: smallest 2.5 mm (B+DriverA). None below the rule.
  - HV and HV_Power (rule 1.0 mm), 15 nets: smallest 1.0 mm (PlateA). None below the rule.
  - Heatsink holes: HS201 2.52 mm to the nearest copper, HS202 1.0 mm (its own rule).
  - Gaps between two high-voltage nets that are below the rule: Q201's pins (1.69 mm) and Q202's pins (0.64 mm), both already in the DRC list, and J101's two terminals (2.40 mm, the block's 5 mm pitch; 275 V AC is about 390 V peak, and IPC-2221 asks for about 1.2 mm uncoated).
  - Control: the same measurement on the Dec 2023 board finds its fault, 0.51 mm from Q201 and the rectifier output to GNDA.
- [x] README: make the 50 mA bias suggestion conditional on the uprated R208.
- [x] Check the Q201 footprint against the FCPF11N60F datasheet drawing. Done on 21 December 2026: pin pitch, hole size and leg length suit it, with the FET on the heatsink's 19.9 mm hole.
- [ ] Check the leg bend on the real part, before soldering.
- [ ] Close issues #6 and #7 once the changes are merged.
