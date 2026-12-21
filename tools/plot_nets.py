"""Plot an area of the board with chosen nets highlighted, both copper layers in one picture.

  uv run --with matplotlib tools/plot_nets.py board.json out.png X0 X1 Y0 Y1 NET [NET ...]

board.json comes from board_geometry.py. X/Y are board coordinates in mm (as shown in KiCad).
Highlighted nets: solid outline-free fill = top layer, hatched = bottom layer.
Other copper is grey. Zones (the ground pour) are always tinted, green (top) and lilac (bottom),
so highlighting GNDA shows its tracks and pads only.
Example, the rectifier ground returns:
  uv run --with matplotlib tools/plot_nets.py board.json gnd.png 198 262 55 135 GNDA /PowerSupply/LV- /PowerSupply/Driver-
"""
import json
import sys

import matplotlib

matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch
from matplotlib.path import Path

src, out = sys.argv[1:3]
x0, x1, y0, y1 = map(float, sys.argv[3:7])
want = sys.argv[7:]
d = json.load(open(src))
colours = ['#d62728', '#1f77b4', '#2ca02c', '#ff7f0e', '#9467bd', '#17becf', '#8c564b', '#e377c2', '#bcbd22']
hl = {n: colours[i % len(colours)] for i, n in enumerate(want)}


def patch(poly, **kw):
    paths = []
    for outline, holes in poly:
        for ring in [outline] + holes:
            if len(ring) > 2:
                paths.append(Path(list(ring) + [ring[0]], closed=True))
    return PathPatch(Path.make_compound_path(*paths), **kw) if paths else None


fig, ax = plt.subplots(figsize=(11, 11 * (y1 - y0) / (x1 - x0) + 0.6))
for c in d['copper']:
    if c['kind'] == 'zone':
        p = patch(c['poly'], fc='#e6efe9' if c['layer'] == 'F.Cu' else '#e9e6f2', ec='none', alpha=.8, zorder=0)
        if p:
            ax.add_patch(p)
for c in d['copper']:
    if c['kind'] == 'zone':
        continue
    col = hl.get(c['net'])
    top = c['layer'] == 'F.Cu'
    if col:
        kw = dict(fc=col, ec='none', alpha=.9, zorder=4) if top else dict(fc='none', ec=col, hatch='////', lw=.8, zorder=3)
    else:
        kw = dict(fc='#c8c8c8', ec='none', zorder=1)
    p = patch(c['poly'], **kw)
    if p:
        ax.add_patch(p)
for ref, x, y, bx, by, bw, bh in d['parts']:
    if x0 - 5 < x < x1 + 5 and y0 - 5 < y < y1 + 5:
        ax.add_patch(plt.Rectangle((bx, by), bw, bh, fill=False, ec='#888', lw=.5, zorder=2))
        ax.text(bx + bw / 2, by + bh / 2, ref, fontsize=7, color='#335', ha='center', va='center', zorder=6, clip_on=True)
for n, col in hl.items():
    ax.plot([], [], color=col, lw=6, label=n.split('/')[-1])
ax.add_patch(plt.Rectangle((0, 0), 0, 0, fc='k', label='solid = top layer'))
ax.add_patch(plt.Rectangle((0, 0), 0, 0, fc='none', ec='k', hatch='////', label='hatched = bottom layer'))
ax.legend(loc='upper left', bbox_to_anchor=(1.01, 1), fontsize=8, frameon=False)
ax.set_xlim(x0, x1)
ax.set_ylim(y1, y0)
ax.set_aspect('equal')
ax.tick_params(labelsize=7)
fig.tight_layout()
fig.savefig(out, dpi=110)
print('wrote', out)
