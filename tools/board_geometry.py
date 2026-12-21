"""Export the board's copper and part outlines to JSON, for plot_nets.py and ground_noise.py.

Runs inside the KiCad 10 container (it needs pcbnew):
  podman run --rm --userns=keep-id -e HOME=/tmp -v "$PWD":/o -w /o docker.io/kicad/kicad:10.0 \
    python3 tools/board_geometry.py BabyHuey.kicad_pcb board.json

Coordinates are in mm, as in KiCad (y increases downwards). Zones are exported as filled,
so refill the zones first if the board has changed.
"""
import json
import sys

import pcbnew

src, out = sys.argv[1:]
b = pcbnew.LoadBoard(src)
mm = pcbnew.ToMM
O = {'copper': [], 'parts': []}


def polys(ps):
    ring = lambda c: [(mm(c.CPoint(j).x), mm(c.CPoint(j).y)) for j in range(c.PointCount())]
    return [[ring(ps.Outline(i)), [ring(ps.Hole(i, h)) for h in range(ps.HoleCount(i))]]
            for i in range(ps.OutlineCount())]


for ln, l in {'F.Cu': pcbnew.F_Cu, 'B.Cu': pcbnew.B_Cu}.items():
    for t in b.GetTracks():
        if not t.IsOnLayer(l):
            continue
        s = pcbnew.SHAPE_POLY_SET()
        t.TransformShapeToPolygon(s, l, 0, 5000, pcbnew.ERROR_INSIDE)
        via = t.Type() == pcbnew.PCB_VIA_T
        O['copper'].append(dict(net=t.GetNetname(), layer=ln, kind='via' if via else 'track', ref='',
                                w=mm(t.GetWidth(l)) if via else mm(t.GetWidth()),
                                a=[mm(t.GetStart().x), mm(t.GetStart().y)], b=[mm(t.GetEnd().x), mm(t.GetEnd().y)],
                                poly=polys(s)))
    for f in b.GetFootprints():
        for p in f.Pads():
            if p.IsOnLayer(l):
                s = pcbnew.SHAPE_POLY_SET()
                p.TransformShapeToPolygon(s, l, 0, 5000, pcbnew.ERROR_INSIDE)
                O['copper'].append(dict(net=p.GetNetname(), layer=ln, kind='pad', ref=f.GetReference() + '.' + p.GetNumber(),
                                        a=[mm(p.GetPosition().x), mm(p.GetPosition().y)], poly=polys(s)))
    for z in b.Zones():
        if not z.GetIsRuleArea() and z.IsOnLayer(l):
            O['copper'].append(dict(net=z.GetNetname(), layer=ln, kind='zone', ref='', poly=polys(z.GetFilledPolysList(l))))
for f in b.GetFootprints():
    q = f.GetBoundingBox(False)
    O['parts'].append([f.GetReference(), mm(f.GetPosition().x), mm(f.GetPosition().y),
                       mm(q.GetX()), mm(q.GetY()), mm(q.GetWidth()), mm(q.GetHeight())])
json.dump(O, open(out, 'w'))
print(f"{len(O['copper'])} copper items, {len(O['parts'])} parts -> {out}")
