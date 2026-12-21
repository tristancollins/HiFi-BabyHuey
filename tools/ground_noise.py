"""Rough model of hum coupling through the ground copper (GNDA).

  uv run --with numpy --with scipy --with matplotlib tools/ground_noise.py board.json

board.json comes from board_geometry.py (refill the zones first). The GNDA copper on both layers
is meshed on a 0.4 mm grid as 1 oz copper (0.49 mOhm per square), with the two layers tied at
pads and vias. One amp is pushed between the two ends of each current path (rectifier pulses,
supply returns, cathodes, the ground loop breaker), and the voltage it causes between the input
and feedback ground points is printed.

Results are microvolts per amp (= micro-ohms of shared ground). Multiply by the real current at
the frequency of interest, e.g. 10 mA of 100 Hz ripple current x 560 uV/A = 5.6 uV.
It is a model: no tracks other than GNDA, no inductance, nothing measured.
Paths and observation points are hard-wired to this board's reference designators.
"""
import json
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl
from matplotlib.path import Path
from scipy.sparse.csgraph import connected_components

d = json.load(open(sys.argv[1]))
h = .4                       # grid pitch, mm
x0, y0 = 44, 50              # board origin, mm
nx, ny = int(332 / h), int(148 / h)
X, Y = np.meshgrid(x0 + h * (np.arange(nx) + .5), y0 + h * (np.arange(ny) + .5))
pts = np.c_[X.ravel(), Y.ravel()]
M = {}
pads = {}
for L in ('F.Cu', 'B.Cu'):
    m = np.zeros(nx * ny, bool)
    for c in d['copper']:
        if c['layer'] != L or c['net'] != 'GNDA':
            continue
        for o, hs in c['poly']:
            k = Path(o).contains_points(pts)
            for q in hs:
                k &= ~Path(q).contains_points(pts)
            m |= k
        if c['kind'] == 'pad':
            pads[c['ref']] = c['a']
    M[L] = m.reshape(ny, nx)
m = np.stack([M['F.Cu'], M['B.Cu']])
idx = -np.ones(m.shape, int)
idx[m] = np.arange(m.sum())
n = m.sum()
g = 1 / .00049               # conductance of one square of 1 oz copper
I, J, G = [], [], []


def link(a, b, c):
    k = (a >= 0) & (b >= 0)
    I.extend(a[k]); J.extend(b[k]); G.extend([c] * k.sum())


for l in (0, 1):
    link(idx[l, :, :-1].ravel(), idx[l, :, 1:].ravel(), g)
    link(idx[l, :-1].ravel(), idx[l, 1:].ravel(), g)
node = {}
for r, (x, y) in pads.items():           # through-hole pads tie both layers together
    i, j = int((y - y0) / h), int((x - x0) / h)
    node[r] = idx[0, i, j]
    a = idx[0, i - 2:i + 3, j - 2:j + 3].ravel()
    b = idx[1, i - 2:i + 3, j - 2:j + 3].ravel()
    link(a, b, 1e5)
    link(np.full(a.size, node[r]), a, 1e5)
for c in d['copper']:                    # vias: about 0.3 mOhm each
    if c['kind'] == 'via' and c['net'] == 'GNDA' and c['layer'] == 'F.Cu':
        i, j = int((c['a'][1] - y0) / h), int((c['a'][0] - x0) / h)
        link(idx[0, i - 1:i + 2, j - 1:j + 2].ravel(), idx[1, i - 1:i + 2, j - 1:j + 2].ravel(), 1 / .0003 / 9)
I, J, G = map(np.array, (I, J, G))
A = sp.coo_matrix((np.r_[-G, -G, G, G], (np.r_[I, J, I, J], np.r_[J, I, I, J])), shape=(n, n)).tocsr()
A = A + sp.identity(n) * 1e-9
comp = np.bincount(connected_components(A)[1])
missing = [r for r in node if node[r] < 0]
print(f'{n} ground cells; largest islands {sorted(comp)[-3:]}; pads not on the grid: {missing or "none"}')
lu = sl.splu(A.tocsc())


def V(s, t):
    q = np.zeros(n)
    q[node[s]] = 1
    q[node[t]] = -1
    return lu.solve(q)


src = {'HV rectifier D203->C205': ('C205.2', 'D203.2'), 'bias rectifier C202->D205': ('C202.1', 'D205.1'),
       'driver rectifier C204->D207': ('C204.2', 'D207.2'), 'HV DC C205->C210': ('C210.2', 'C205.2'),
       'DC feed ch1 C210->C307': ('C307.2', 'C210.2'), 'DC feed ch2 C210->C407': ('C407.2', 'C210.2'),
       'ch1 EL34A R328->C307': ('R328.2', 'C307.2'), 'ch1 EL34B R329->C307': ('R329.1', 'C307.2'),
       'ch2 EL34A R428->C407': ('R428.2', 'C407.2'), 'ch2 EL34B R429->C407': ('R429.1', 'C407.2'),
       'loop breaker D103->J108 (shield)': ('D103.1', 'J108.1')}
obs = {'ch1 input J108-R304': ('J108.1', 'R304.2'), 'ch2 input J110-R404': ('J110.1', 'R404.2'),
       'J108-J110': ('J108.1', 'J110.1'), 'ch1 FB R304-J112': ('R304.2', 'J112.3'), 'ch2 FB R404-J113': ('R404.2', 'J113.3')}
print('Path'.ljust(36), 'own R (mOhm)', ' | '.join(obs))
for k, (s, t) in src.items():
    v = V(s, t)
    print(k.ljust(36), f'{1e3 * (v[node[s]] - v[node[t]]):11.2f} ',
          ' | '.join(f'{1e6 * (v[node[a]] - v[node[b]]):.0f}'.rjust(len(o)) for o, (a, b) in obs.items()))
