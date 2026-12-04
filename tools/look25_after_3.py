"""MAP25's AFTER, look 3, "The Institute, forty years dead" (tools/look25_after.py applies it; PLAN.md, "Look: MAP25's
AFTER, the board"). The machine is dead AFTER and the leak with it: Doom's dressing has gone from the building. What
stands is the Institute itself, eighty years after anyone looked after it: a cold, grey, dry, quiet ruin of an office
laboratory. Nothing grows, no roof falls beyond the base's (that is look 1), nothing of hell (look 2).

  * every surface AFTER whose NOW twin shows one of Ajar's own names untaken (MAP11's Post Box walls, floors and
    ceilings, the steps' faces, the court's brick and paving, the night room's) wears that name aged another forty
    years (AJAR; the art: tools/gfx_look25_after_3.py, AJ1..., drawn from Ajar's own); a place with no such twin
    (Entryway, the rubble, the breach's apron) stays as it is today;
  * where a picture hangs NOW (look25's pieces), AFTER the wall is cut there too and shows what is left of it
    (PIC_KIND): a board faded blank, a dark panel with its glass cracked, or the ghost of a cabinet that stood there;
    the plates and clocks that survive are the base's (never cut here);
  * a ceiling board fallen out of about one cell in five (GAP_SHARE; the dark void and a joist), every tube dead (in
    the art);
  * an even, low, cold light: every roofed cell of a region at the region's mean light as today (the lamps' cells no
    brighter), so the rooms are as light as AFTER is today, no darker; the air a cool grey-blue, a little different
    by group (AIR3) so that the spine, the hall and the wings do not read as one room;
  * Doom's decorations AFTER (the tech lamps, columns, candelabra NOW's taken look left) all gone; nothing added.
The base wins: the fire doors' notices, the letter plates, the clocks, the doors' third age and the colour doors are
the base's and are not named here.
"""
import math

import gfx_look25_after_3 as G

AJAR = G.names()
for _p in ("LB", "CO", "LA", "AR", "PU"):           # a step's face NOW: a second name of the Post Box wall (look25)
    AJAR[f"AJ5U{_p}S0"] = G.WALLS[f"AJI{_p}3"]
DEFAULT = {}
REGIONS = {}

# where a picture hangs NOW (look25.places' kinds) -> what is left of it AFTER: B a board faded blank, D a dark panel
# cracked, G a cabinet's ghost; kinds not named (the plates, the letters, the clocks: the base's sprites or nothing)
# keep the plain wall
PIC_KIND = {**{k: "B" for k in ("newspaper", "schematic", "directory", "passboard", "noticeboard", "menu",
                                "periodicals", "cross", "notice", "calendar", "stencil")},
            **{k: "D" for k in ("console", "hatch", "fume", "serving", "strongroom", "pipes", "valve")},
            **{k: "G" for k in ("jars", "drawers", "cardindex", "bookcase", "labcab", "rack", "medicine")}}
AIR3 = {"arrival": 0xCCD2E4, "spine": 0xC4D2E6, "hall": 0xD2D8E0, "wings": 0xC6D4DA, "outside": 0xD0DCEC}
GAP_SHARE = 0.3                     # of the small roofed cells (GAP_AREA at most): a ceiling board fallen (on a big
GAP_AREA = 128 * 128                # cell the board's gap would repeat every 64 across the whole room: a grid of holes)
LIGHT_ADD = 16                      # the roofed cells a little lighter than their region's mean today: the Institute's
LIGHT_MIN = 112                     # pale walls under a low light; none darker than this (today's darkest were black)


def dress(A, mine):
    mine = set(mine)
    # the walls laid by world position, as NOW's Post Box walls are (64 wide: no seam where a wall is cut)
    walls = set(G.WALLS.values()) | {w + v for w in G.WALLS.values() for v in G.PICS}
    A.m.align |= walls
    pics = pictures(A, mine)
    # the heaps of rubble (map_opendoor_after: where the flights fell, before the buried hatches): their faces and
    # tops rubble again (AJAR gave them the twin's names); the walls round them the room's, aged
    import map_opendoor_after as MA
    heaps = [i for i in getattr(A.lv, "after_heaps", ()) if i in mine]
    for i in heaps:
        A.side(i, MA.RUBBLE["side"])
        A.flat(i, floor=MA.RUBBLE["ftex"])
    # ceiling boards fallen
    gaps = 0
    ceils = set(G.CEILS.values())
    for i in sorted(mine):
        s = A.secs[i]
        if s["ctex"] in ceils and not A.is_leaf(i) and A.wide(i, 32) and A.area(i) <= GAP_AREA \
                and A.rnd("gap3", i) < GAP_SHARE:
            A.flat(i, ceil=s["ctex"] + "G")
            gaps += 1
    # the light even through each region (its roofed cells' mean, by area), the air by group
    by_region = {}
    for i in mine:
        if not A.under_sky(i) and not A.is_leaf(i):
            by_region.setdefault((A.group[i], A.rname[i]), []).append(i)
    for cells in by_region.values():
        area = sum(max(1, A.area(i)) for i in cells)
        mean = sum(A.secs[i]["light"] * max(1, A.area(i)) for i in cells) / area
        for i in cells:
            A.light(i, max(LIGHT_MIN, round(mean / 8) * 8 + LIGHT_ADD))
    for i in mine:
        A.color(i, AIR3[A.group[i]])
    # Doom's decorations: all gone
    import gfx_look25
    gone = A.remove_decor(gfx_look25.doom_kinds())
    named = sum(1 for i in mine if any(isinstance(A.secs[i][k], str) and A.secs[i][k].startswith("AJ1")
                                       for k in ("wall", "side", "ftex", "ctex")))
    return (f"{named} sectors in the Institute's own, aged ({len(heaps)} heaps kept rubble); {pics} pictures' places "
            f"cut; {gaps} ceiling boards fallen; "
            f"{len(by_region)} regions lit evenly; {gone} of Doom's decorations gone")


def pictures(A, mine):
    """Where look25 hangs a picture NOW, AFTER: the piece of wall cut and dressed as what is left of it (PIC_KIND), in
    the aged wall of the sector it is on."""
    import look25_after as LA
    L = getattr(A.lv, "LOOKSPEC", None)
    if L is None:
        return 0
    n = 0
    for fc in L.faces:
        if fc["kind"] != "pic":
            continue
        spec = L.pics[fc["name"]]
        v = PIC_KIND.get(spec["pic"])
        if spec["time"] != "N" or not v:
            continue
        P0, P1 = fc["P0"], fc["P1"]
        if not all(LA.AFTER_X < p[0] < 2976 for p in (P0, P1)):
            continue
        p, q = (P0[0] + LA.DX, P0[1]), (P1[0] + LA.DX, P1[1])
        if p[0] != q[0] and p[1] != q[1]:
            continue
        d = (q[0] - p[0], q[1] - p[1])
        ln = math.hypot(*d)
        ux, uy = d[0] / ln, d[1] / ln
        rx, ry = uy, -ux                                    # the room: on the right of p -> q
        # the wall there may be the walls of several cells of the room: a piece for each (cut where their corners
        # are), each on a one-sided wall of a sector of this look, in an aged wall
        ts = {0.0, ln}
        for c in corners(A):
            t = (c[0] - p[0]) * ux + (c[1] - p[1]) * uy
            if 0 < t < ln and abs((c[0] - p[0]) * rx + (c[1] - p[1]) * ry) < 1e-6:
                ts.add(t)
        ts = sorted(ts)
        parts = []
        for t0, t1 in zip(ts, ts[1:]):
            a = (round(p[0] + ux * t0), round(p[1] + uy * t0))
            b = (round(p[0] + ux * t1), round(p[1] + uy * t1))
            m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
            i = A.sector_at(m[0] + rx * 2, m[1] + ry * 2)
            if i is None or i not in mine or A.sector_at(m[0] - rx * 2, m[1] - ry * 2) is not None \
                    or A.secs[i]["wall"] not in G.WALLS.values():
                parts = None
                break
            parts.append((a, b, A.secs[i]["wall"]))
        if not parts:
            continue
        for a, b, wall in parts:
            A.piece(a, b, wall + v)
        n += 1
    return n


def corners(A):
    """Every vertex of a sector AFTER (where a wall's line is cut)."""
    if not hasattr(A, "_corners3"):
        A._corners3 = {c for i in A.after for c in A.polys[i]}
    return A._corners3
