"""MAP30 NOW: the store's arcade's iron gate and MAP08's arcade behind its bars (task other-one, 2026-12-20; PLAN.md, "The
other one in the town": surprise 1, the late side; the early side is MAP08's start, tools/map_hinges8.py and
src/zscript/otherone.zs).

The gate stands in the High Street's west front between the store's corner and the arcade's mouth (the town's shared
plan, tools/map_secondfix_town.py: OTHER_GATE, y -1456..-1328, 128 wide, 160 over the pavement). At every other time,
and in MAP29, it is shut by board doors (map_secondfix_town.other_gate). NOW (the night of maps 2 to 10: MAP08's) it is
MAP08's iron gate, and behind its bars MAP08's entrance arcade as MAP08 has it: there is no room for it in the town (the
houses are 208 deep before the lane L1, the arcade 1408 long), so it is a view-only line portal on the gate's inner line
onto a copy of MAP08's arcade put off the plan (COPY_D: MAP08's (x, y) is the copy's (x + COPY_D[0], y + COPY_D[1])):

  the reveal x 2016..2048, 32 deep as MAP08's gate's sector (map_secondfix_town.other_gate lays it at every time)
  the bars   x 2016 at its back (MAP08's AJ8XG, masked, both sides, blocking every walker and every shot)
  the gap    G, x 2008..2016: the bars' depth
  the portal line A at x 2008 (OTHER_A, Line_SetPortal type 0: seen through only, nothing crosses it, no sight, no sound)
             onto line B (OTHER_B) in the copy, on MAP08's gate line (x 704, y -640..-512: the copy is seen 8 further
             west than MAP08 has it, behind the gap) with the arcade on its front; behind each a stub 16 deep, nothing
             else (a GLES backend draws what lies behind a far line's ends: tools/portalcheck.py)
  the copy   MAP08's arcade (x -704..704, y -704..-448: its glass roof, the houses' side with the lit windows, the stone
             seats, the porches, the kiosk's front), the store's front door's leaf (x -32..32, y -448..-432; its sector
             tagged OTHER_DOOR_TAG, opened and shut by the scene: otherone.zs) and behind it a dark stub of the lobby
             (LOBBY_STUB), and the shop window's display behind its bars (x 256..560, y -448..-272). Its lines are never
             drawn on the automap, its sectors are hidden there; nothing of it is in reach and nothing lies about in it.

The marine before the store's door (MAP08's start, (0, -640)) and the scene are otherone.zs's (OtherOne30), from the
points below (its constants must agree: OTHER_A, the copy's offset, the door's tag).
"""
import ajarmap
import map_hinges8 as H8
from udmf import rect

GATE = (-1456, -1328)                   # (map_secondfix_town.OTHER_GATE)
TOP = 160
WF = 2048
REVEAL = 32                             # (map_secondfix_town.OTHER_REVEAL)
GAP = 8                                 # the bars' depth before the portal line
STUB = 16
OTHER_A, OTHER_B = 3460, 3461           # the portal's two lines (not 3k01.., 3k51..: time.zs shuts those at load)
OTHER_DOOR_TAG = 3450                   # the copy's front door's leaf (a sector tag)
COPY_D = (11264, 3136)                  # MAP08 + this: the copy (off the plan, NOW's band: x 10288..11984, y 2432..2864)
M8_GATE = ((704, -640), (704, -512))    # MAP08's gate line (its bars): B lies on it
KEEP = ((-704, -704, 704, -448),        # MAP08's boxes taken: the arcade
        (-32, -448, 32, -432),          # the front door's leaf
        (256, -448, 560, -272))         # the shop window's display, its bars and the bolted leaf from the lobby
DOOR_LEAF = (-32, -448, 32, -432)
LOBBY_STUB = (-128, -432, 128, -304)    # behind the front door: a dark stub of the lobby (MAP08's lobby look)
LOBBY_LIGHT = 88
KIOSK_X = -704                          # the kiosk's front: the arcade's west end (its bars and door a plain front here)
DROP_T = {1, 2, 3, 4, 11}               # player starts, deathmatch


def C(p):
    return (p[0] + COPY_D[0], p[1] + COPY_D[1])


def inside(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]


def copy(m):
    """The copy of MAP08's arcade (KEEP), its lines hidden from the automap; returns the index of its first sector."""
    src = H8.m
    first = len(m.sectors)
    kept = []
    for poly, s in zip(src.polys, src.sectors):
        xs, ys = [v[0] for v in poly], [v[1] for v in poly]
        b = (min(xs), min(ys), max(xs), max(ys))
        if any(inside(b, k) for k in KEEP):
            kept.append(poly)
            raw = dict(s["raw"], hidden=True)
            ident = OTHER_DOOR_TAG if b == DOOR_LEAF else 0
            m.polys.append([C(v) for v in poly])
            m.sectors.append(dict(s, id=ident, special=0, raw=raw))
    edges = [(p[i], p[(i + 1) % len(p)]) for p in kept for i in range(len(p))]
    for key, val in src.lineprops.items():
        k1, k2 = tuple(key)
        if not any(ajarmap._on(key, a, b) or ajarmap._on(frozenset((a, b)), k1, k2) for a, b in edges):
            continue
        p = {k: v for k, v in val.items()
             if k not in ("id", "back", "special", "args", "playeruse", "monsteruse", "repeatspecial", "impact",
                          "playeruseback", "blockmonsters")}
        if "whole" in p:
            p["whole"] = tuple(C(q) for q in p["whole"])
        if "fit" in p:
            p["fit"] = (C(p["fit"][0]), p["fit"][1])
        if k1[0] == k2[0] == KIOSK_X:   # the kiosk's bars and bolted door: its front, plain (nothing behind them here)
            p = dict(p, mid="AJ8XT")
            p.pop("midboth", None)
            p.pop("blocking", None)
        m.lineprops[frozenset((C(k1), C(k2)))] = dict(m.lineprops.get(frozenset((C(k1), C(k2))), {}), **p)
        m.cuts |= {C(k1), C(k2)}
    m.cuts |= {C(c) for c in src.cuts if any(k[0] <= c[0] <= k[2] and k[1] <= c[1] <= k[3] for k in KEEP)}
    m.align |= src.align
    for poly in kept:                   # never on the automap
        for a, b in zip(poly, poly[1:] + poly[:1]):
            m.line(C(a), C(b), dontdraw=True)
    lo, hi = C((min(k[0] for k in KEEP), min(k[1] for k in KEEP))), C((max(k[2] for k in KEEP), max(k[3] for k in KEEP)))
    for key, p in m.lineprops.items():  # ... the pieces with props of their own too
        if all(lo[0] <= v[0] <= hi[0] and lo[1] <= v[1] <= hi[1] for v in key):
            p["dontdraw"] = True
    for t in src.things:
        if t["type"] in DROP_T or t["type"] not in ajarmap.SCENERY_T:
            continue
        if any(k[0] <= t["x"] <= k[2] and k[1] <= t["y"] <= k[3] for k in KEEP):
            m.things.append(dict(t, x=t["x"] + COPY_D[0], y=t["y"] + COPY_D[1]))
    # behind the front door: a dark stub of the lobby
    lob = H8.LOBBY
    m.sector(rect(*C(LOBBY_STUB[:2]), *C(LOBBY_STUB[2:])), floor=0, ceil=192, light=LOBBY_LIGHT, raw=dict(hidden=True),
             **lob)
    x1, y1, x2, y2 = LOBBY_STUB
    for a, b in (((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)), ((x2, y2), (x1, y2)), ((x1, y2), (x1, y1))):
        m.line(C(a), C(b), dontdraw=True)
    # line B on MAP08's gate line, the stub behind it
    (bx, by1), (_, by2) = M8_GATE
    stub = m.sector(rect(*C((bx, by1)), *C((bx + STUB, by2))), floor=0, ceil=TOP, light=0, wall="AJTRIM", ftex="AJTRIMF",
                    ctex="AJTRIMF", raw=dict(hidden=True))
    m.lineprops[frozenset((C((bx, by1)), C((bx, by2))))] = dict(id=OTHER_B, back=stub, dontdraw=True)
    for a, b in (((bx, by1), (bx + STUB, by1)), ((bx + STUB, by1), (bx + STUB, by2)), ((bx + STUB, by2), (bx, by2))):
        m.line(C(a), C(b), dontdraw=True)
    return first


def gate(cp, light, bars):
    """NOW in the town (cp NOW): the bars at the reveal's back, the gap, the portal line A and its stub
    (map_secondfix_town.other_gate lays the reveal and leaves the rest to this)."""
    g1, g2 = GATE
    xb = WF - REVEAL
    x = xb - GAP
    cp.room((x, g1, xb, g2), floor=8, ceil=8 + TOP, light=light, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    stub = cp.room((x - STUB, g1, x, g2), floor=8, ceil=8 + TOP, light=0, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    cp.line((xb, g1), (xb, g2), mid=bars, midboth=True, blocking=True, blockprojectiles=True, blockhitscan=True,
            exact=True)
    cp.line((x, g1), (x, g2), id=OTHER_A, special=156, args=(OTHER_B, 0, 0, 1), back=stub)
