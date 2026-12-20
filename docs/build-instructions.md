# Build instructions: Jan 2022 board

How to carry out the changes in [build-alterations.md](build-alterations.md). These only apply to boards marked **"Jan 2022"**. All pictures show the component side unless they say otherwise.

![Where each job is](images/build-overview.png)

You can do the jobs separately. If time is short, do **job 1** (ground loop breaker) and **job 2** (R208).

## Parts

| Job | Part | Fit | Notes |
|---|---|---|---|
| 1 | R101 | Keep the existing part | Two short lengths of insulated wire |
| 2 | R208 | 22R, 2 W or more, flameproof | Stand at least 5 mm off the board |
| 3 | R206 | 1k, 0.6 W | |
| 4 | R207 | 1k, 0.6 W | Optional |
| 5 | R209 | 10R, 2 W | Optional |
| 6 | C205 | 47u **500 V**, 105C, 18 mm wide, 7.5 mm pitch, such as 500LXW47MEFR18X25 | That one is 25 mm tall, like the original |
| 7 | R202 | 1M, high-voltage type (500 V or more) | Or two 499k in series |
| 8 | R210 | 330k, 0.5 W or more, high-voltage type (500 V or more) | Or two 165k in series |
| 9 | Four resistors | 1M, 0.25 W or more | Across the bias trimmers |

## Safety: every time you open it

This amp holds **over 400 V**, and can stay charged after it is unplugged.

1. Switch off, **pull the mains plug**, and wait at least 10 minutes.
2. Set the meter to its highest DC range. Clip the black lead to **TP304 (GND)**.
3. With one hand, measure **A, B, C and D** below. Carry on only when **all four are under 10 V**. If one isn't, wait longer and measure again.
4. Remove the valves and disconnect the inputs and speakers.

A and C sit before the supply filters, so check them even if B and D read zero.

![Where to put the meter](images/build-test-points.png)

If you aren't confident working on high-voltage equipment, ask someone who is to help.

## Job 1: ground loop breaker

R101 should link audio ground to the chassis. On this board it is in series with C101, so it can't.

![Ground loop breaker, before and after](images/build-ground-repair.png)

1. **Check first.** Measure resistance from TP304 to the chassis.
   - Open circuit, or a drifting or diode-like reading: this is the fault. Carry on.
   - About 10R or less: stop. Something else already joins ground to chassis, so find that first.
2. **Cut R101's right-hand lead** about halfway between its body and the board. Leave a stub in the board.
3. **Wire A:** from the cut lead on R101's body to the **banded end of D103**, which is ground.
4. **Wire B:** from the stub in the board to **R101's left-hand lead**.
5. Make sure the cut lead and the stub can't touch, and sleeve both joints.
6. **Check again.** TP304 to chassis should now read about 10R.

If there isn't enough lead to cut, desolder that end of R101 instead. Connect wire B to the empty hole.

## Jobs 2 to 8: replacing parts

![Parts to replace](images/build-parts.png)

1. Take a photo before you start.
2. Remove one part at a time and fit its replacement before moving to the next.
3. **R208:** it runs hot. Keep it clear of the board and of C205.
4. **C205:** the **+ lead goes in the square pad**, on the left. Fitted backwards, it can burst.
5. **R202 and R210:** if you use two resistors in series, sleeve the join. It is at high voltage.
6. Check every joint, and look for solder bridges.

**Never power the amp with R202 missing.** It is also part of the path that discharges C205.

## Job 9: bias trimmer safety resistors

If a trimmer's wiper fails, this keeps the valve biased off instead of letting it overheat. You need to get at the solder side of the board.

![Bias trimmers from the solder side](images/build-trimmers.png)

1. Solder 1M between **pins 1 and 2** of RV303, RV304, RV403 and RV404.
2. Keep the leads short and sleeved.
3. Check that each reads roughly 50k or less between pins 1 and 2, and changes as you turn the trimmer.
4. Turn all four trimmers fully counter-clockwise before you switch on.

## Switching back on

1. **Valves out**, speakers disconnected. Clip the meter on with the power off.
2. Switch on and check:
   - B (B+): about 430 V
   - D (bias supply): about -125 to -130 V
3. If either is well out, or anything smells or gets hot, switch off and unplug.
4. Switch off, unplug, and do the discharge check again.
5. Fit the valves, and connect an 8 ohm load to each channel.
6. Switch on and let it warm up. Set **0.40 V** at each of these, with the black lead on GND. That is 40 mA per valve.
   - Channel 1: **TP303** and **TP305**, to TP304
   - Channel 2: **TP403** and **TP405**, to TP404
7. Go round all four again, because they affect each other. Re-check after half an hour.
8. Set the driver balance between TP301 and TP302, then between TP401 and TP402, to as near 0 V as you can. **These points are at high voltage.**

Then listen for hum, and fill in the [log](build-alterations.md#log). If it's still there, follow the [hum checks](build-alterations.md#4-if-the-hum-is-still-there).
