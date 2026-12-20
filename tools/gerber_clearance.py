"""Measure copper clearances in exported Gerbers, using the net names KiCad writes into them.

  uv run --with gerbonara --with shapely tools/gerber_clearance.py Gerbers BabyHuey.kicad_pro

Checks the files the board house gets, not the KiCad board. For each copper layer it reports:
- each net class's smallest gap to GNDA (the ground pour), against that class's clearance rule;
- every pair of nets closer than the larger of their two class clearances (high-voltage nets only);
- the gap from each NPTH hole of 2.5 mm or more (heatsinks, mounting holes) to the nearest copper.
Net classes and clearances come from the .kicad_pro file. Needs Gerbers exported with net
attributes (KiCad 10 kicad-cli does this by default; the Dec 2023 set has none).
Exit status 1 if any high-voltage net is closer to GNDA than its rule.
"""
import collections
import fnmatch
import json
import os
import re
import sys

from gerbonara import GerberFile
from gerbonara import graphic_primitives as gp
from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import nearest_points, unary_union
from shapely.strtree import STRtree

gdir, pro_path = sys.argv[1:3]
stem = os.path.join(gdir, os.path.basename(pro_path)[:-len('.kicad_pro')])
pro = json.load(open(pro_path))['net_settings']
cl = {c['name']: c['clearance'] for c in pro['classes']}


def ncl(n):
    for p in pro['netclass_patterns']:
        if fnmatch.fnmatchcase(n, p['pattern']):
            return p['netclass'], cl[p['netclass']]
    return 'Default', cl['Default']


def nets_in_order(path):
    """The net attribute in force for each graphical object, in file order."""
    s = open(path).read()
    net, out, inreg = None, [], False
    for st in re.split(r'(%[^%]*%|[^%*]*\*)', s):
        st = st.strip()
        if not st:
            continue
        if st.startswith('%TO.N,'):
            net = st[6:].rstrip('*%').split(',')[0]
        elif st.startswith('%TD'):
            net = None
        elif st.startswith('%'):
            continue
        elif st.startswith('G36'):
            inreg = True
        elif st.startswith('G37'):
            inreg = False
            out.append(('R', net))
        elif 'D03' in st and not inreg:
            out.append(('F', net))
        elif 'D01' in st and not inreg:
            out.append(('D', net))
    return out


def shape(p):
    if isinstance(p, gp.Circle):
        return Point(p.x, p.y).buffer(p.r, 32)
    if isinstance(p, gp.Line):
        return LineString([(p.x1, p.y1), (p.x2, p.y2)]).buffer(p.width / 2, 32)
    if isinstance(p, gp.Rectangle):
        r = box(p.x - p.w / 2, p.y - p.h / 2, p.x + p.w / 2, p.y + p.h / 2)
        return affinity.rotate(r, p.rotation, origin=(p.x, p.y), use_radians=True) if p.rotation else r
    if isinstance(p, gp.ArcPoly):
        pts = list(p.outline)
        return Polygon(pts).buffer(0) if len(pts) > 2 else None
    raise TypeError(type(p))


def layer(path):
    g = GerberFile.open(path)
    seq = nets_in_order(path)
    assert len(g.objects) == len(seq), 'object count mismatch: cannot match net names to shapes'
    per = collections.defaultdict(list)
    for o, (k, n) in zip(g.objects, seq):
        assert {'Flash': 'F', 'Line': 'D', 'Arc': 'D', 'Region': 'R'}[type(o).__name__] == k
        if not o.polarity_dark:
            raise SystemExit('clear (negative) polarity objects are not handled')
        per[n or '(no net)'] += [x for x in map(shape, o.to_primitives()) if x is not None and not x.is_empty]
    return {n: unary_union(v) for n, v in per.items()}


holes, tools, cur = [], {}, None
for l in open(stem + '-NPTH.drl'):
    l = l.strip()
    if m := re.match(r'T(\d+)C([\d.]+)', l):
        tools[m[1]] = float(m[2]) * (25.4 if 'INCH' in open(stem + '-NPTH.drl').read() else 1)
    elif m := re.match(r'T(\d+)$', l):
        cur = tools.get(m[1])
    elif m := re.match(r'X(-?[\d.]+)Y(-?[\d.]+)', l):
        k = 25.4 if 'INCH' in open(stem + '-NPTH.drl').read() else 1
        holes.append((float(m[1]) * k, float(m[2]) * k, cur))

fail = False
for L in ('F_Cu', 'B_Cu'):
    nets = layer(f'{stem}-{L}.gbr')
    names = [n for n in nets if n != '(no net)']
    if 'GNDA' not in nets or len(names) < 3:
        raise SystemExit(f'{L}: no net attributes found; re-export with KiCad 10')
    print(f'== {L}: {len(names)} nets')
    by = collections.defaultdict(list)
    for a in names:
        c, r = ncl(a)
        if a != 'GNDA' and r >= 1.0:
            by[(c, r)].append((round(nets[a].distance(nets['GNDA']), 3), a))
    for (c, r), v in sorted(by.items()):
        d, a = min(v)
        bad = [x for x in v if x[0] < r - .005]
        fail |= bool(bad)
        print(f'  {c} (rule {r} mm): {len(v)} nets, smallest gap to GNDA {d} mm ({a})' + (f'  BELOW RULE: {bad}' if bad else ''))
    tree = STRtree([nets[n] for n in names])
    seen = {}
    for a in names:
        ca, ra = ncl(a)
        if ra < 1.0:
            continue
        for j in tree.query(nets[a].buffer(ra)):
            b = names[j]
            if b == a:
                continue
            req = max(ra, ncl(b)[1])
            d = nets[a].distance(nets[b])
            k = tuple(sorted((a, b)))
            if d < req - .005 and (k not in seen or d < seen[k][0]):
                p = nearest_points(nets[a], nets[b])[0]
                seen[k] = (round(d, 3), req, (round(p.x, 2), round(-p.y, 2)))
    print('  pairs below the larger class clearance:' + ('' if seen else ' none'))
    for (a, b), (d, req, at) in sorted(seen.items(), key=lambda t: t[1][0]):
        print(f'    {d} mm < {req}: {a} / {b} at {at}')
    allcu = unary_union([nets[n] for n in names])
    hv = sorted((round(Point(x, y).buffer(dia / 2).distance(allcu), 3), (round(x, 2), round(-y, 2)), round(dia, 2))
                for x, y, dia in holes if dia and dia >= 2.5)
    print('  NPTH holes >= 2.5 mm, gap to nearest copper (closest 6):', hv[:6])
sys.exit(1 if fail else 0)
