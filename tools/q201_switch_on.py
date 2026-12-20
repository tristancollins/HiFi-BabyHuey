"""Rough switch-on model of the HT ripple filter (capacitance multiplier) around Q201.

  uv run --with numpy --with scipy tools/q201_switch_on.py

Simulates the HT supply from switch-on: the 275 V winding (about 418 V peak) through the bridge and
TH201 (CL-140, cold about 50 ohm, hot about 3 ohm) into C205; Q201 as a MOSFET source follower
with R201 22k and C208 charging its gate, D209 limiting gate-source to 10 V, R208 22R in the source;
and C210 + C307 + C407 (141 uF) on the output. The valves draw nothing when cold, and about 210 mA
at 360 V when hot. Prints, for each gate network and start, Q201's peak power, total heat, time
above 25 W and peak chip temperature rise (FCPF11N60F transient thermal model), plus the B+
ripple once settled. Each case is run cold, and restarted 1.5 s and 4 s after switch-off with hot valves.

It is a model with rough values, not a measurement: use it to compare cases, not as absolute numbers.
"""
import math
from multiprocessing import Pool

import numpy as np
from scipy.optimize import nnls

# FCPF11N60F transient thermal impedance, fitted as a sum of exponentials (K/W at times tt)
tt = np.logspace(-5, 1, 7)
tau = [1e-5, 1e-4, 1e-3, 1e-2, .1, .4, 1.5]
zth = np.array([.0125, .04, .13, .4, 1.2, 2.7, 3.5])
Rz, _ = nnls((1 - np.exp(-tt[:, None] / np.array(tau))) / zth[:, None], np.ones(7))

VPK, TH_HOT, TH_COLD = 418., 3., 50.          # winding peak (V); TH201 hot and cold (ohm)
C1, COUT = 47e-6, 141e-6                      # C205; C210 + C307 + C407
K, VTH, RS, RSRC = 3., 3.5, 22, 30.           # MOSFET k (A/V^2), threshold (V); R208; winding resistance
DT = 2e-5


def phase(T, on, hot, st, Cg, Rg, settle=False):
    v1, vc, vb, rn = st                       # C205, C208 (gate), B+, thermistor resistance
    t, th, tmax, pk, E, lo, hi, over = 0, np.zeros(7), 0, 0, 0, 1e9, -1e9, 0
    dec = np.exp(-DT / np.array(tau))
    while t < T:
        s = VPK * abs(math.sin(2 * math.pi * 50 * t)) if on else 0
        i1 = max(0, (s - v1 - 1.4) / (RSRC + rn)) if on else 0
        if on:
            rn += DT * ((TH_HOT if i1 > 0 or rn < TH_COLD * .6 else TH_COLD) - rn) / .5
        iz = max(0, (vc - vb - 10) / 1000)    # D209 via R206 1k
        vgs = min(vc - vb, 10) - VTH
        i = ((-1 / math.sqrt(K) + math.sqrt(1 / K + 4 * RS * vgs)) / (2 * RS)) ** 2 if vgs > 0 else 0
        i = max(0, min(i, (v1 - vb) / (RS + 1.2)))
        if v1 < vb:                           # body diode
            i = (v1 - vb + .7) / (RS + .1) if v1 < vb - .7 else 0
        il = .21 * (max(vb, 0) / 360) ** 1.5 if hot else vb / 377e3
        p = max(0, (v1 - vb - i * RS) * i)
        v1 += DT * (i1 - i - (v1 - vc) / Rg) / C1
        vc += DT * ((v1 - vc) / Rg - iz - vc / 1e6) / Cg
        vb += DT * (i + iz - il) / COUT
        th = p * Rz + (th - p * Rz) * dec
        tmax, pk, E, over = max(tmax, th.sum()), max(pk, p), E + p * DT, over + DT * (p > 25)
        if settle and t > T - .2:
            lo, hi = min(lo, vb), max(hi, vb)
        t += DT
    return [v1, vc, vb, rn], (pk, E, tmax, over, hi - lo)


def run(case):
    name, Cg, Rg, toff = case
    s0, steady = phase(3, 1, 1, [370, 360, 350, TH_HOT], Cg, Rg, True)
    if toff is None:
        _, r = phase(2, 1, 0, [0, 0, 0, TH_COLD], Cg, Rg)
    else:
        st, _ = phase(toff, 0, 1, s0, Cg, Rg)
        _, r = phase(2, 1, 1, st, Cg, Rg)
    return name, toff, r, steady[4]


if __name__ == '__main__':
    gates = [('R201 22k, C208 10u (~0.2 s)', 10e-6, 22e3), ('R201 22k, C208 2u2 (~50 ms)', 2.2e-6, 22e3),
             ('R201 22k, C208 1u (~20 ms)', 1e-6, 22e3)]
    cases = [(n, c, r, o) for n, c, r in gates for o in (None, 1.5, 4.)]
    with Pool(3) as pool:
        for n, o, (pk, E, tm, over, _), rip in pool.imap(run, cases):
            start = 'cold' if o is None else f'restart {o} s'
            print(f'{n:28s} {start:13s} peak {pk:3.0f} W  heat {E:4.1f} J  >25 W {over * 1e3:4.0f} ms  '
                  f'chip rise {tm:3.0f} C | B+ ripple {rip * 1e3:5.0f} mV p-p')
