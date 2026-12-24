"""What can be drawn through a door that has no clip plane: python3 tools/portalcheck.py build/ajar-classic.pk3 MAP26
[id ...] [--dmax 1024] [--angle 70] [--shown [--tall]]; MAP "all": every map of the package.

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

--shown keeps only the sectors whose floor or ceiling lies strictly inside the opening's height (the portal line's own
sector, floor .. ceiling): a floor at or below the sill, or a ceiling at or above the top, is drawn outside the door's
opening and never seen. (2026-12-16, every map of both packages: 136 portals so; MAP26's GREEN, 203 before its move,
among them: Underhalls' sector 86, its ceiling 72 inside the opening 8 .. 136, at 62.)

--tall, with --shown: the opening counted as high as the highest portal of the map as wide as this one (to 8). A door joins
openings of different heights in MAP26 (96 to 136) and MAP27 (96 to 128): a higher one looks over the lower one's lintel.
There the line's own recess is named too ("recess"): it lies behind the line, and with its ceiling at the lintel's height
or below it GLES draws that ceiling over the lintel (MAP27's 321 to 323, 341 to 343, 151, 153, viewed 2026-12-24).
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
    shown = "--shown" in args
    if shown:
        args.remove("--shown")
    tall = "--tall" in args
    if tall:
        args.remove("--tall")
    pk, mp, ids = args[0], args[1], {int(x) for x in args[2:]}
    z = zipfile.ZipFile(pk)
    maps = sorted(n[5:-4] for n in z.namelist() if n.startswith("maps/") and n.lower().endswith(".wad")) \
        if mp == "all" else [mp]
    for name in maps:
        t = parse(textmap(z.read(f'maps/{name}.wad')))
        if not t.get('linedef'):
            continue
        S = t['sector']

        def hz(s):
            return float(S[s].get('heightfloor', 0)), float(S[s].get('heightceiling', 0))

        def recess(i):
            ld = t['linedef'][i]
            return int(t['sidedef'][int(ld['sideback'])]['sector']) if 'sideback' in ld and 'sidefront' in ld else None

        def opening(i, seen=False):            # seen: no higher than its recess, where that is open (a line in a high wall)
            ld = t['linedef'][i]
            lo, hi = hz(int(t['sidedef'][int(ld['sidefront' if 'sidefront' in ld else 'sideback'])]['sector']))
            if seen and recess(i) is not None and lo + 64 <= hz(recess(i))[1] < hi:
                hi = hz(recess(i))[1]
            a, b = t['vertex'][int(ld['v1'])], t['vertex'][int(ld['v2'])]
            return math.hypot(b['x'] - a['x'], b['y'] - a['y']), lo, hi
        every = [opening(i, True) for i, ld in enumerate(t['linedef']) if ld.get('special') == 156]
        for lid, i, a, b, hits in leaks(t, dmax, angle, ids):
            if shown:
                w, lo, hi = opening(i)
                top = lo + max(z - y for x, y, z in every if abs(x - w) <= 8) if tall else hi
                hits = [h for h in hits if any(lo + 0.5 < v < max(hi, top) - 0.5 for v in hz(h[1]))]
                if tall and recess(i) is not None and hz(recess(i))[1] < top - 0.5:
                    hits = [(0, recess(i), a)] + hits
                if not hits:
                    continue
            print((f"{name} " if mp == "all" else "") + f"portal {lid} (line {i}, ({a[0]:.0f},{a[1]:.0f})-({b[0]:.0f},{b[1]:.0f})): "
                  + (", ".join(f"{'recess' if tall and s == recess(i) else 'sector'} {s} {hz(s)[0]:.0f}..{hz(s)[1]:.0f} at {d} ({r[0]:.0f},{r[1]:.0f})" for d, s, r in hits)
                     or "clean"))
