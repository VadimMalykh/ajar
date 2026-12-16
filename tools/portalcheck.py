"""What can be drawn through a door that has no clip plane: python3 tools/portalcheck.py build/ajar-classic.pk3 MAP26
[id ...] [--dmax 1024] [--angle 70]

GZDoom's GLES backend (Vadim's renderer: vid_preferbackend 2) draws a room seen through a line portal (an open door,
special 156) without the clip plane the other backends have (its shaders_gles main.fp leaves the ClipDistance discard
out). HWLinePortal::ClipSubsector keeps every subsector with a vertex on the visible side of the destination line's
infinite line, and draws it whole: so a sector that lies behind a far side (on the side of its recess and stub) and
reaches round past the window's ends over that line's infinite extension is drawn into the room seen through the door,
in front of it. MAP26, 2026-12-16 (PLAN.md "MAP26: the ceiling behind GREEN"): Underhalls' sector north of the closet
wrapped round behind GREEN's far side in the bay's north wall, and its ceiling, 64 lower, showed over the bay's.

For every portal line (special 156; its id is the frame's or far side's number) this lists the sectors (not the
line's own) that have a vertex on its front side and a point behind its line within dmax of the window, seen from the
window at no more than `angle` from its normal: the ones that can be drawn when a door is looked through to it. A
sector it names is not always seen (it may be hidden by the room's own walls in every view through the door); a far
side it calls clean has nothing that can be. Nothing is changed.
"""
import collections
import math
import sys
import zipfile

from bandcheck import parse, textmap


def leaks(t, dmax=1024.0, angle=70.0, ids=None):
    tanmax = math.tan(math.radians(angle))
    V = [(v['x'], v['y']) for v in t['vertex']]
    sec_lines = collections.defaultdict(list)
    for ld in t['linedef']:
        for s in ('sidefront', 'sideback'):
            if s in ld:
                sec_lines[int(t['sidedef'][int(ld[s])]['sector'])].append((V[int(ld['v1'])], V[int(ld['v2'])]))
    out = []
    for i, ld in enumerate(t['linedef']):
        if ld.get('special') != 156:
            continue
        lid = int(ld.get('id', 0))
        if ids and lid not in ids:
            continue
        a, b = V[int(ld['v1'])], V[int(ld['v2'])]
        own = {int(t['sidedef'][int(ld[s])]['sector']) for s in ('sidefront', 'sideback') if s in ld}
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        nx, ny = (b[1] - a[1]) / n, -(b[0] - a[0]) / n      # the front side's normal (right of v1 -> v2)
        ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n

        def side(p):
            return (p[0] - a[0]) * nx + (p[1] - a[1]) * ny   # > 0 in front, < 0 behind

        hits = []
        for sec, ls in sec_lines.items():
            if sec in own or not any(side(p) > 0.01 for l in ls for p in l):
                continue
            best = None
            for p, q in ls:
                k = max(1, int(math.hypot(q[0] - p[0], q[1] - p[1]) // 8))
                for j in range(k + 1):
                    r = (p[0] + (q[0] - p[0]) * j / k, p[1] + (q[1] - p[1]) * j / k)
                    h = -side(r)
                    if h <= 0.01:
                        continue
                    u = (r[0] - a[0]) * ux + (r[1] - a[1]) * uy
                    if max(0, -u, u - n) > h * tanmax:            # beyond the window's ends, too far aside
                        continue
                    d = seg_dist(r, a, b)
                    if best is None or d < best[0]:
                        best = (d, r)
            if best and best[0] <= dmax:
                hits.append((round(best[0]), sec, best[1]))
        out.append((lid, i, a, b, sorted(hits)))
    return out


def seg_dist(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]
    L = ax * ax + ay * ay
    u = max(0, min(1, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / L)) if L else 0
    return math.hypot(p[0] - a[0] - u * ax, p[1] - a[1] - u * ay)


if __name__ == "__main__":
    args = sys.argv[1:]
    dmax, angle = 1024.0, 70.0
    if "--dmax" in args:
        k = args.index("--dmax"); dmax = float(args[k + 1]); del args[k:k + 2]
    if "--angle" in args:
        k = args.index("--angle"); angle = float(args[k + 1]); del args[k:k + 2]
    pk, mp, ids = args[0], args[1], {int(x) for x in args[2:]}
    t = parse(textmap(zipfile.ZipFile(pk).read(f'maps/{mp}.wad')))
    for lid, i, a, b, hits in leaks(t, dmax, angle, ids):
        print(f"portal {lid} (line {i}, ({a[0]:.0f},{a[1]:.0f})-({b[0]:.0f},{b[1]:.0f})): "
              + (", ".join(f"sector {s} at {d} ({r[0]:.0f},{r[1]:.0f})" for d, s, r in hits) or "clean"))
