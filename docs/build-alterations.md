# Alterations to my build (Jan 2022 board)

For the first-release board, marked "Jan 2022" on the silkscreen. Changes to the PCB design are in [rev3-updates.md](rev3-updates.md).

**Step-by-step instructions with pictures: [build-instructions.md](build-instructions.md).**

**Symptom:** slight hum that comes and goes, sometimes silent, not audible with music playing.

> **Before any work:** switch off, unplug, wait, and measure B+ (R334), C205 and the bias supply (R332) to ground. All should be near 0 V. C205 sits before the ripple filter, so check it separately.

## 1. Do first

- [ ] **Repair the ground loop breaker.** R101 (10R) is in series with C101 instead of in parallel, so audio ground has no resistive path to chassis and can float. This is a plausible cause of hum that varies, but it isn't proven.
  - [ ] Before: unplugged, discharged, inputs and speakers disconnected, measure audio ground (TP304) to chassis. Expect a diode-like or open reading, not 10R. If it is already about 10R or lower, stop: there is another ground-to-chassis path to find first.
  - [ ] Cut R101's right-hand lead (the end nearest C101, seen from the component side with channel 1 on the left), leaving a stub in the board.
  - [ ] Wire A: the cut lead on R101's body to the banded end of D103 (ground).
  - [ ] Wire B: the stub, which a track still joins to C101, to R101's left-hand lead (the MH109 chassis side).
  - [ ] After: TP304 to chassis should read about 10R. No tracks need cutting.
- [ ] **Uprate R208** (22R) to 2 W or more, flameproof, stood off the board ([issue #6](https://github.com/tristancollins/HiFi-BabyHuey/issues/6)). It dissipates about 0.6 W at 40 mA per valve, which is all of the fitted part's rating.
- [ ] **Leave the bias at 40 mA per valve until R208 is changed.** At 50 mA it would dissipate about 0.9 W.

## 2. Reliability

- [ ] **R206** (100R): change to 1k, per issue #6. It protects D209 if B+ is shorted.
- [ ] **Avoid quick off-and-on.** Let the valves cool for a minute or so before switching back on. One builder's Q201, D209 and R208 failed after a fast restart.
- [ ] **Q201 can stay** while it works. If it fails, fit FCPF11N60F, preferably with a taller heatsink, and replace D209 and R208 at the same time ([why](bom-review.md)). Buying one as a spare now is sensible.
- [ ] **R209 and R207:** consider the same treatment, per issue #6. R209 (10R) carries little current, so this is for robustness.
- [ ] **C205** (47u 450V): change to 500 V. Estimated at about 443 V with no valves fitted, and more on high mains.
  - Candidates with the same 18 mm / 7.5 mm footprint: Rubycon 500LXW47MEFR18X25 (25 mm tall, the same as the original) or Nichicon UCY2H470MHD6 (30.5 mm). Check stock.
- [ ] **R202** (1M): sees about 420 V against a 350 V rating. Use a high-voltage type, or two 499k in series.
- [ ] **R210** (330k): sees 350-375 V against 350 V, at about 0.4 W. Use a high-voltage type of at least 0.5 W, or two 165k in series.
- [ ] **Bias trimmers** RV303, RV304, RV403, RV404: add 1M between pin 2 (wiper) and pin 1 (the negative end), under the board. If a wiper goes open, the valve is then biased off instead of running away. Re-check bias afterwards.

## 3. Safety checks

- [ ] The mains earth goes straight from the IEC inlet to a chassis bolt, not through J107 and the PCB.
- [ ] Earth pin to every chassis panel reads well under 1 ohm.
- [ ] There is a fuse in the mains inlet, of the right rating.
- [ ] **Add an HT fuse in-line** (F101 on the schematic) in one of the 275 V wires from the transformer to J101. Nothing else protects the HT winding if a rectifier diode, C205, C210 or Q201 shorts, or an EL34 arcs. Use a wire-ended time-lag ceramic fuse rated for 500 V AC, Littelfuse 0477.500MXEP (T500mA), soldered in series and covered with heatshrink: no holder or panel hole needed. Fit it on the AC side, not after the rectifier, where it would have to break about 430 V DC. Optional, if there is room for a panel hole: a Schurter FEC holder (0031.1631 with cap 0031.1611, 500 V AC) and 0477.500MXP cartridges. Most in-line holders are only rated for 250 V AC, so avoid them.
- [ ] If Q201 is ever replaced with a part that has a metal tab, insulate it from the heatsink. The heatsink pads are only 0.51 mm from ground on this board.

## 4. If the hum is still there

Change one thing at a time and note the result.

- [ ] Fit shorting plugs to both inputs. If the hum stops, it comes from the source or cables.
- [ ] Connect one source at a time, and try sources that have no mains earth.
- [ ] Set RV201 (humdinger) for minimum hum, after the valves have warmed up.
- [ ] Swap the ECC83s between channels, to see whether the hum follows a valve.
- [ ] Re-check the bias and driver balance.
- [ ] Listen for mechanical hum from the mains transformer itself. This can come and go with DC or distortion on the mains.
- [ ] Check input and feedback wiring for distance from the transformers and heater wiring.

## Log

| Date | Change | Ground-chassis reading | Hum before / after |
|---|---|---|---|
| | | | |
