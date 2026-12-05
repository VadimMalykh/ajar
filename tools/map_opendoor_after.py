"""MAP25's second half, AFTER (PLAN.md, "MAP25: the second half in after, the version as decided (2026-12-02)" and
"MAP25: the second half in after (built 2026-12-03)"): what tools/map_opendoor.py's Level does not lay by building its
plan in Times' third copy (Times(after=True): NOW less (6144, 0), x -8320..-3584).

map_opendoor builds the place AFTER as it builds NOW and THEN, every room and fire door at all three times but what
AFTER has not (Level.no_after: the floor above, W3's stair and the north stair, the duct, the porter's lodge, the
theatre); here, called from map_opendoor.build:
  build(lv)    the rubble (the foot of W3's stair and the north stair's lower flight, where the flights fell; heaps
               before the duct's buried hatches in E3 and E4), the breach in the hall's south wall where its front
               door was, its apron under the sky walled by rubble; the court, the light wells and the yards one storey
               high (one_storey: since 2026-12-05 their sky at the spine's height, CEIL, not at COURT_CEIL);
  things(lv)   AFTER, in MAP21's security post, ruined (since 2026-12-03: NOW's post is sealed, never reached), the
               supplies for the second half;
  dress(lv)    the last step, after the look (tools/look25.py): every sector AFTER in Doom's textures by name, those
               its NOW twin shows taken (its look's pairs: MAP25's Doom look 1), its light that taken less LIGHT_LESS
               (pools under what still burns); no region, no look, nothing to swap; the spine's ceiling off over C to F
               (the sky); the rubble's own; the walls' given textures by the same pairs; Doom's decor of a region taken
               NOW stands AFTER too, always.
"""
import ajarmap
import puzzle25 as P
from ajarthen import AFTER

DX = -6144                          # AFTER is NOW + (DX, 0)
AFTER_X = -3168                     # (map_opendoor.AFTER_X) a point west of this is AFTER
RUBBLE = dict(side="ROCK3", ftex="FLAT5_7")         # a heap of rubble: its faces, its top (Doom II's, by name)
SKY = "F_SKY1"                      # (MAP25's sky: MAPINFO's sky1 SKY1, Doom II's first)
LIGHT_LESS = 64                     # AFTER: the light NOW shows taken, less this
DARK = 96                           # ... where NOW shows no light taken (the court, the wells, the yards, recesses)
# where NOW shows nothing of Doom's (no region: the court, the wells, the yards; the parts of MAP11's looks no region
# names), Doom's by name
FALLBACK = {"AJ5CW3": "BRICK10", "AJ5CF3": "RROCK19", "AJICO3": "STARTAN3", "AJILA3": "STARTAN3",
            "AJILB3": "STARTAN3", "AJIAR3": "SUPPORT3", "AJIFC3": "FLOOR4_8", "AJIFA3": "FLOOR4_8",
            "AJIFL3": "FLOOR4_8", "AJIFR3": "FLAT20", "AJIKC3": "CEIL3_5", "AJIKA3": "CEIL3_5", "AJIKL3": "CEIL3_5",
            "AJIKQ3": "CEIL3_5"}
# the breach (the hall's front door AFTER): the opening in the hall's south wall (NOW's x), the apron beyond it under
# the sky, BREACH_DEEP deep, and round it rubble BREACH_HIGH high and 16 thick (a shut strip, its sky down on it: no
# one stands on it, nothing is seen beyond)
BREACH = (-1264, -1136)
BREACH_DEEP, BREACH_HIGH = 64, 128
# the heaps (NOW's coordinates): box, its top over the floor. W3's stair's foot (the flight fell: no stair AFTER), the
# north stair's lower flight (from its landing, gone, into the wing), and before the duct's hatches in E3 and E4
# (buried: no duct AFTER) two cells of E3's grid and one of E4's
HEAP_HIGH = 96
HATCH_HIGH = 64


def heaps(M):
    x0, x1 = M.DOOR
    return {"W3": ((x0, M.W3_FOOT, x1, M.W3_FOOT + 64), HEAP_HIGH, False),
            "NS": ((x1, M.NS_LANDING[0], x1 + 256, M.NS_LANDING[1]), HEAP_HIGH, True),
            "E3": ((2080, -4272, 2240, -3976), HATCH_HIGH, False),
            "E4": ((2080, -2024, 2240, -1864), HATCH_HIGH, False)}


def is_after(poly):
    return all(p[0] < AFTER_X for p in poly)


def is_now(poly):
    return all(AFTER_X < p[0] < 2976 for p in poly)


def box_of(poly):
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    return min(xs), min(ys), max(xs), max(ys)


def inside(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]


def one_storey(lv):
    """AFTER the floor above is gone wherever it is seen (PLAN.md, "MAP25: the yellow door NOW, the cloakroom's backpack,
    AFTER one storey and its frames old (built 2026-12-05)"; Vadim: "from this side through the window I see that the
    second floor still exists, but from the other side it's missing"): the court's, the light wells' and the yards'
    sky AFTER at the roofless spine's height (CEIL), not COURT_CEIL, so that the building's walls round them stand one
    storey high, the sky over them (a clean top); the gallery's windows onto the court are not built AFTER
    (Level.court). The yards' boundary walls (LOW_WALL) are lower still: as they were. Returns how many sectors."""
    import map_opendoor as M
    m = lv.m
    boxes = [M.COURT, *M.WELLS.values(), *(b for b, sides in M.YARDS.values())]
    n = 0
    for i, poly in enumerate(m.polys):
        if not is_after(poly):
            continue
        b = box_of(poly)
        b = (b[0] - DX, b[1], b[2] - DX, b[3])
        s = m.sectors[i]
        if s["ceil"] == M.COURT_CEIL and s["ctex"] == SKY and any(inside(b, box) for box in boxes):
            s["ceil"] = M.CEIL
            n += 1
    assert n, "MAP25: no court AFTER"
    lv.after_one_storey = n
    return n


def build(lv):
    """The rubble and the breach (after Level.build: the rooms AFTER are there); the court and the rest one storey."""
    import map_opendoor as M
    m, t = lv.m, lv.t
    one_storey(lv)
    A = t.after
    lv.after_heaps = []
    for name, (box, high, own) in heaps(M).items():
        if own:                         # (a place NOW has no room for AFTER: laid here, the wing's Doom textures)
            r = P.NS
            look = M.DOOMLOOK[r]
            lv.after_heaps.append(A.room(box, floor=high, ceil=M.CEIL, wall=look[M.LA], ftex=RUBBLE["ftex"],
                                         ctex=look[M.KA], side=RUBBLE["side"]))
            continue
        hb = (box[0] + DX, box[1], box[2] + DX, box[3])
        found = [i for i, poly in enumerate(m.polys) if is_after(poly) and inside(box_of(poly), hb)]
        if not found:                   # (W3's foot: not built AFTER by the stair's code)
            found = [A.room(box, floor=0, ceil=M.CEIL, **M.STYLE["wing"])]
        assert sum((box_of(m.polys[i])[2] - box_of(m.polys[i])[0]) * (box_of(m.polys[i])[3] - box_of(m.polys[i])[1])
                   for i in found) == (box[2] - box[0]) * (box[3] - box[1]), (name, box, found)
        for i in found:
            m.sectors[i]["floor"] = high
        lv.after_heaps += found
    # the breach: the hall's south wall open over BREACH, the apron, the rubble round it
    hy = M.HALL_BOX[1]
    x0, x1 = BREACH
    d, k = BREACH_DEEP, 16
    lv.after_apron = A.room((x0, hy - d, x1, hy), floor=0, ceil=256, wall=RUBBLE["side"], ftex="RROCK19", ctex=SKY,
                            light=144)
    lv.after_rubble = []
    for box in ((x0 - k, hy - d, x0, hy), (x1, hy - d, x1 + k, hy), (x0 - k, hy - d - k, x1 + k, hy - d)):
        lv.after_rubble.append(A.room(box, floor=BREACH_HIGH, ceil=BREACH_HIGH, wall=RUBBLE["side"],
                                      side=RUBBLE["side"], ftex=RUBBLE["ftex"], ctex=SKY, light=144))
    for a, b in (((x0, hy - d), (x0, hy)), ((x1, hy - d), (x1, hy)), ((x0, hy - d), (x1, hy - d))):
        A.line(a, b, dontpegbottom=True)                     # (the rubble's face laid from the apron's floor up)
    lv.after_breach = (x0 + DX, hy - d, x1 + DX, hy)


# AFTER, in MAP21's security post, ruined (until 2026-12-03 NOW's, taken into AFTER), the supplies for the second half
# (PLAN.md: a backpack, two boxes of rockets, two bulk cells, a blue armour, a soul sphere); always there
POST_SUPPLIES = [(8, (1112, 352)), (2046, (1160, 320)), (2046, (1200, 320)), (17, (1160, 400)), (17, (1200, 400)),
                 (2019, (1248, 352)), (2013, (1248, 416))]


def things(lv):
    import map_opendoor_machine as MM
    for kind, p in POST_SUPPLIES:
        x, y = MM.AT.p(p)
        assert MM.CLOSET[0] + 20 <= x <= MM.CLOSET[2] - 20 and MM.CLOSET[1] + 20 <= y <= MM.CLOSET[3] - 20, (kind, p)
        lv.t.after.thing(x, y, kind)


def dress(lv):
    """Every sector AFTER in Doom's textures (see the module's doc); returns a line for the build's figures."""
    import map_opendoor as M
    m = lv.m
    secs, polys = m.sectors, m.polys
    after = [i for i, poly in enumerate(polys) if is_after(poly)]
    now = {frozenset(poly): i for i, poly in enumerate(polys) if is_now(poly)}
    pairs, twins, lit = {}, 0, 0
    alone = getattr(lv, "after_no_twin", set())     # (the neck's three AFTER: no twin, though NOW has the same three
    for i in after:                                 # since 2026-12-05; M.Level.neck_door)
        s = secs[i]
        j = None if i in alone else now.get(frozenset((x - DX, y) for x, y in polys[i]))
        raw = s.get("raw") or {}
        for k in ("user_leak", "user_look", "user_dlight", "user_doom", "user_ddamage"):
            raw.pop(k, None)
        look = {}
        if j is not None:
            twins += 1
            tw = secs[j]
            traw = tw.get("raw") or {}
            look = dict(kv.split("=", 1) for kv in traw.get("user_look", "").split())
            if i not in lv.after_heaps:
                for k in ("wall", "side", "ftex", "ctex"):
                    s[k] = tw[k]
            if "user_dlight" in traw:
                s["light"] = max(DARK, traw["user_dlight"] - LIGHT_LESS)
                lit += 1
        pairs[i] = look
        for k in ("wall", "side", "ftex", "ctex"):
            v = s[k]
            s[k] = look.get(v, FALLBACK.get(v, v))
        if j is None and "user_dlight" not in raw and s["light"] > 160:
            s["light"] = DARK
    # the sky over the spine's C..F (the stretches' own sectors; the fire doors keep their lintels)
    sky = 0
    for r in (P.C, P.D, P.E, P.F):
        x0, y0, x1, y1 = M.STRETCH_BOX[r]
        for i in after:
            if inside(box_of(polys[i]), (x0 + DX, y0, x1 + DX, y1)) and secs[i]["ceil"] > secs[i]["floor"]:
                secs[i]["ctex"] = SKY
                sky += 1
    for i in lv.after_heaps:
        secs[i].update(side=RUBBLE["side"], ftex=RUBBLE["ftex"])
    after_set = set(after)
    old = m.line_hook

    def hook(ld, sides, a, b, si, other, given):
        if old:
            old(ld, sides, a, b, si, other, given)
        for key, f, o in (("sidefront", si, other), ("sideback", other, si)):
            if key not in ld or f not in after_set:
                continue
            sd = sides[ld[key]]
            for part, owner in (("texturemiddle", f), ("texturetop", o), ("texturebottom", o)):
                v = sd.get(part)
                if v:
                    sd[part] = pairs.get(owner if owner is not None else f, {}).get(v, FALLBACK.get(v, v))
    m.line_hook = hook
    # Doom's decor of a region taken NOW (tools/look25.py), AFTER as well, always (args[1] 0), where AFTER has a room
    # (not where a thing AFTER already stands: the fight's supplies are placed before the dressing)
    import look25
    deco = crowded = 0
    there = [(t["x"], t["y"]) for t in m.things if t["x"] < AFTER_X]
    for th in list(m.things):
        if th["type"] == look25.DOOM_T and th["args"][1] == look25.TAKEN and AFTER_X < th["x"] < 2976:
            x, y = th["x"] + DX, th["y"]
            if any(look25.point_in(polys[i], x + 0.25, y + 0.25) for i in after
                   if box_of(polys[i])[0] <= x <= box_of(polys[i])[2] and box_of(polys[i])[1] <= y <= box_of(polys[i])[3]):
                if any(max(abs(x - a), abs(y - b)) < 40 for a, b in there):
                    crowded += 1
                    continue
                m.thing(x, y, look25.DOOM_T, angle=th.get("angle", 0), args=(th["args"][0], look25.ALWAYS))
                deco += 1
    left = sorted({secs[i][k] for i in after for k in ("wall", "side", "ftex", "ctex")
                   if isinstance(secs[i][k], str) and secs[i][k].startswith("AJ")})
    lv.after_dressed = dict(sectors=len(after), twins=twins, lit=lit, sky=sky, decor=deco, left=left)
    return (f"    MAP25 AFTER: {len(after)} sectors ({twins} with a twin NOW, dressed in its Doom look taken; {lit} lit as it "
            f"taken less {LIGHT_LESS}), {sky} under the sky (C to F), {len(lv.after_heaps)} of rubble, the breach "
            f"{BREACH[1] - BREACH[0]} wide; the court, the wells and the yards one storey ({lv.after_one_storey} sectors, their "
            f"sky at {M.CEIL}); {deco} of Doom's decor ({crowded} left out where a thing of the fight stands); Ajar's own names left AFTER: {', '.join(left) or 'none'}")


# --- the fight AFTER (PLAN.md, "The fight": skill 3; thinned on 1 and 2 as the level's tenants and ambushers are) ------
ZOM, SGT, IMP, PINK, SPEC, CG, HK, BARON, REV, CACO, MANC, ARACH = 3004, 9, 3001, 3002, 58, 65, 69, 3003, 66, 3005, 67, 68
SOUL, PE, VILE = 3006, 71, 64
RADIUS = {PINK: 30, SPEC: 30, HK: 24, BARON: 24, CACO: 31, MANC: 48, ARACH: 64, PE: 31, VILE: 20, SOUL: 16}
# the spine and the hall: region (NOW's, for its boxes) -> its tenants AFTER, the way they face (the way the player
# comes: from H at the source's end south to the hall); B's arch-vile from skill 2 (VILE_SKILL)
SPINE = {P.H: [(CG, 4), (IMP, 4), (HK, 2), (MANC, 1)], P.G: [(IMP, 6), (SGT, 4), (REV, 2), (CACO, 2)],
         P.F: [(SOUL, 6), (CACO, 3), (PE, 2), (IMP, 4)], P.E: [(REV, 4), (CG, 4), (PINK, 4), (HK, 2)],
         P.D: [(ARACH, 2), (IMP, 6), (SGT, 4), (BARON, 2)], P.C: [(CACO, 3), (REV, 4), (PINK, 6), (MANC, 2)],
         P.B: [(IMP, 8), (CG, 4), (HK, 2), (VILE, 1)], P.A: [(SGT, 6), (PINK, 4), (BARON, 2), (REV, 2)],
         P.HALL: [(HK, 4), (CG, 4), (IMP, 6)]}
FACING = {P.H: 90, P.G: 180, P.F: 90, P.E: 90, P.D: 0, P.C: 0, P.B: 90, P.A: 90, P.HALL: 90}
VILE_SKILL = 2
# the eight wings: 6 each of their stretch's kinds (48 in all), facing their stretch
WINGS = {P.W1: (P.A, [(SGT, 3), (PINK, 2), (REV, 1)]), P.E2: (P.C, [(PINK, 3), (REV, 2), (CACO, 1)]),
         P.W3: (P.D, [(IMP, 3), (SGT, 2), (BARON, 1)]), P.E3: (P.D, [(IMP, 3), (SGT, 2), (ARACH, 1)]),
         P.W4: (P.E, [(CG, 2), (REV, 2), (PINK, 2)]), P.E4: (P.F, [(IMP, 3), (CACO, 2), (PE, 1)]),
         P.ST: (P.G, [(IMP, 3), (SGT, 2), (REV, 1)]), P.NS: (P.G, [(IMP, 2), (SGT, 2), (CACO, 2)])}
STANDIN = [(IMP, 6)]                # the source's spot in ajar.pk3 alone (classic: Entryway's own)
# the ambushes AFTER, cause 12 (BLUE first in hand, ajar.zs AmbushTick: 10 + its colour): at BLUE through the breach,
# 16 in two waves (seconds after); the way back, 8 at each of the heaps of W3, E3 and E4 at once, each the share of the
# stretch its wing opens onto (D, D, F)
BLUE_CAUSE = 10 + 2
BREACH_WAVES = [(IMP, 8, 0), (PINK, 4, 0), (BARON, 2, 5), (REV, 2, 5)]
WAY_BACK = {P.W3: (P.D, [(IMP, 4), (PINK, 2), (HK, 2)]), P.E3: (P.D, [(IMP, 4), (CG, 2), (REV, 2)]),
            P.E4: (P.F, [(IMP, 3), (PINK, 2), (CACO, 2), (BARON, 1)])}
WING_MORE = 1.5                     # a wing holds half as much again as its own tenants need


def fight(lv):
    """The fight AFTER (laid after NOW's tenants, ambushes and the machine hall's fight, so that their thinning is as
    it was): tenants asleep (no tid: no region's), the two ambushes, the supplies by chamber (a stretch, a wing, the
    hall, the stand-in): ammunition RATIO times the hit points on skill 3 (a wing WING_MORE times its own), a medikit
    every 500, a stimpack every 400; the build stops under 1.6 on any skill. Returns the lines for the build."""
    import math
    import budget
    import map_opendoor as M
    m = lv.m
    avoid = [M.START, M.CLOCKED_AT, M.GREEN_AT, M.RED_AT, *getattr(lv, "mouths", []), lv_far_mouths(lv)]
    avoid = [p for p in avoid if p]
    heapboxes = [b for b, h, own in heaps(M).values()]
    apron = (BREACH[0], M.HALL_BOX[1] - BREACH_DEEP, BREACH[1], M.HALL_BOX[1])
    chambers = {}                   # name -> [thing indices]

    def put(ch, x, y, kind, **k):
        chambers.setdefault(ch, []).append(len(m.things))
        m.thing(x + DX, y, kind, **k)

    def clear_of_heaps(p, r=32):
        return all(not (b[0] - r < p[0] < b[2] + r and b[1] - r < p[1] < b[3] + r) for b in heapboxes)

    def lay(ch, boxes, mix, face, taken=(), skill=None):
        """Tenants as Level.tenants lays them (the first box most, the big ones first), facing `face` (an angle, or a
        point); returns (their spots, the spare spots left for supplies)."""
        kinds = [k for k, n in mix for _ in range(n)]
        area = sum((b[2] - b[0]) * (b[3] - b[1]) for b in boxes)
        share = [round(len(kinds) * (b[2] - b[0]) * (b[3] - b[1]) / area) for b in boxes]
        share[0] += len(kinds) - sum(share)
        mons, rest = [], []
        for k, (b, n) in enumerate(zip(boxes, share)):
            sp = [p for p in M.spread(b, 2 * n + (8 if k == 0 else 1) + 8, avoid=avoid) if clear_of_heaps(p)]
            mons += sp[0:2 * n:2]
            rest += sp[1:2 * n:2] + sp[2 * n:]
        placed = list(taken)
        for kind in sorted(kinds, key=lambda k: -RADIUS.get(k, 20)):
            r = RADIUS.get(kind, 20)
            spot = next(p for p in mons + rest if all(max(abs(p[0] - a), abs(p[1] - b)) > r + rb + 8
                                                    for a, b, rb in placed))
            (mons if spot in mons else rest).remove(spot)
            placed.append((*spot, r))
            ang = face if isinstance(face, int) else \
                round(math.degrees(math.atan2(face[1] - spot[1], face[0] - spot[0])) / 45) * 45 % 360
            put(ch, *spot, kind, angle=ang, **({"skill": VILE_SKILL} if kind == VILE else {}))
        rest = [p for p in mons + rest if all(max(abs(p[0] - a), abs(p[1] - b)) >= rb + 28 for a, b, rb in placed)]
        return placed, rest

    def box_mid(b):
        return ((b[0] + b[2]) // 2, (b[1] + b[3]) // 2)

    # the ambushes first (their spots kept clear by the tenants after them)
    amb = {}
    by, bx0, bx1 = M.HALL_BOX[1], BREACH[0], BREACH[1]
    cand = [(x, y) for y in range(apron[1] + 16, by + 160, 16) for x in range(bx0 - 160, bx1 + 161, 16)
            if (bx0 + 16 <= x <= bx1 - 16 and y < by) or (y >= by + 32 and M.HALL_BOX[0] + 48 <= x <= M.HALL_BOX[2] - 48)]
    taken = []
    for kind, n, after in BREACH_WAVES:
        r = RADIUS.get(kind, 20)
        for _ in range(n):
            ok = [p for p in cand if all(max(abs(p[0] - a), abs(p[1] - b)) >= r + rb + 8 for a, b, rb in taken)
                  and (p[1] >= by or (bx0 + r <= p[0] <= bx1 - r and p[1] - r >= apron[1]))
                  and all(math.hypot(p[0] - a, p[1] - b) > 96 for a, b in [M.CLOCKED_AT] + list(getattr(lv, "mouths", [])))]
            x, y = min(ok, key=lambda p: (math.hypot(p[0] - (bx0 + bx1) / 2, p[1] - (apron[1] + by) / 2), p))
            taken.append((x, y, r))
            amb.setdefault(P.HALL, []).append(len(m.things))
            ajarmap.ambush(m, BLUE_CAUSE, kind, (x + DX, y), angle=90, after=after)
    hall_taken = list(taken)
    back_taken = {}
    for wing, (stretch, mix) in WAY_BACK.items():
        hb = heaps(M)[{P.W3: "W3", P.E3: "E3", P.E4: "E4"}[wing]][0]
        hc = box_mid(hb)
        box = {P.W3: M.W3_BOXES[0], P.E3: M.E3_BOX, P.E4: M.E4_BOX}[wing]
        grid = [(x, y) for y in range(box[1] + 48, box[3] - 47, 16) for x in range(box[0] + 48, box[2] - 47, 16)]
        grid += [(x, y) for y in range(hb[1] + 32, hb[3] - 31, 16) for x in range(hb[0] + 32, hb[2] - 31, 16)]
        tk = []
        for kind, n in mix:
            r = RADIUS.get(kind, 20)
            for _ in range(n):
                ok = [p for p in grid if all(max(abs(p[0] - a), abs(p[1] - b)) >= r + rb + 8 for a, b, rb in tk)
                      and all(abs(p[0] - a) > 72 or abs(p[1] - b) > 72 for a, b in avoid)
                      and (not (hb[0] <= p[0] <= hb[2] and hb[1] <= p[1] <= hb[3])
                           or (hb[0] + r <= p[0] <= hb[2] - r and hb[1] + r <= p[1] <= hb[3] - r))]
                x, y = min(ok, key=lambda p: (math.hypot(p[0] - hc[0], p[1] - hc[1]), p))
                tk.append((x, y, r))
                amb.setdefault(stretch, []).append(len(m.things))
                ang = round(math.degrees(math.atan2(box_mid(M.STRETCH_BOX[stretch])[1] - y,
                                                    box_mid(M.STRETCH_BOX[stretch])[0] - x)) / 45) * 45 % 360
                ajarmap.ambush(m, BLUE_CAUSE, kind, (x + DX, y), angle=ang)
        back_taken[wing] = tk
    # the tenants and their supplies
    spare = {}
    for r, mix in SPINE.items():
        boxes = [M.HALL_BOX] if r == P.HALL else M._O(r) + [M._S(r)]
        placed, rest = lay(r, boxes, mix, FACING[r], hall_taken if r == P.HALL else ())
        if r == P.HALL:                # (the hall's supplies not on the apron's way in nor at BLUE)
            rest = [p for p in rest if p[1] > by + 160 or not (bx0 - 96 < p[0] < bx1 + 96)]
        spare[r] = (rest, boxes, placed)
    for w, (stretch, mix) in WINGS.items():
        boxes = {P.W1: [M.W1_BOX], P.E2: [M.E2_BOX, M.STRONG_BOX], P.W3: [M.W3_BOXES[0]], P.E3: [M.E3_BOX],
                 P.W4: [M.W4_BOX], P.E4: [M.E4_BOX], P.ST: [M.ST_BOX], P.NS: [M.NS_BOXES[0]]}[w]
        placed, rest = lay(w, boxes, mix, box_mid(M.STRETCH_BOX[stretch]), back_taken.get(w, ()))
        spare[w] = (rest, boxes, placed)
    if not lv.classic:
        sb = (-192, 704, 448, 1664)
        placed, rest = lay("standin", [(-128, 768, 384, 1600)], STANDIN, 90)
        spare["standin"] = (rest, [sb], placed)
    skills = m._skills()
    lines, worst = [], {}
    for ch, (rest, boxes, placed) in spare.items():
        idx = chambers.get(ch, [])
        hp = sum(budget.HP[m.things[i]["type"]] for i in idx if m.things[i]["type"] in budget.HP)
        hp_all = hp + sum(budget.HP[m.things[i]["args"][1]] for i in amb.get(ch, []))
        more = WING_MORE if ch in WINGS else 1
        have, items, k = 0, [], 0
        have = sum(budget.DMG[budget.DROP[m.things[i]["type"]][0]] * budget.DROP[m.things[i]["type"]][1]
                   for i in idx if m.things[i]["type"] in budget.DROP)
        while have < M.RATIO * more * hp_all:
            kind = M.SUPPLY[2][k % 3]
            items.append(kind)
            a, v = budget.AMMO[kind]
            have += budget.DMG[a] * v
            k += 1
        heal = int(hp_all * more)
        items += [2012] * max(1, heal // 500) + [2011] * (heal // 400)
        if len(items) > len(rest):          # (a chamber short of spots: more, as E1's, clear of its tenants)
            ok = [b for b in boxes if b[2] - b[0] > 96 and b[3] - b[1] > 96]
            more_avoid = avoid + ([(x, y) for b in heapboxes for x in range(b[0], b[2] + 1, 32)
                                   for y in range(b[1], b[3] + 1, 32)])
            rest += more_spots(ok, len(items) - len(rest), more_avoid, placed, rest)
        assert len(items) <= len(rest), (ch, len(items), len(rest))
        for kind, (x, y) in zip(items, rest):
            put(ch, x, y, kind)
        allidx = chambers[ch] + amb.get(ch, [])
        for level in (1, 2, 3, 4):
            r = budget.reckon([m.things[i] for i in allidx], [skills[i] if i < len(skills) else 1 for i in allidx], level)
            ratio = r["dmg"] / max(r["hp"], 1)
            assert ratio >= 1.6, (ch, level, r)
            worst[level] = min(worst.get(level, 99), ratio)
        lines.append((ch, hp_all, len(items)))
    skills = m._skills()
    after = [i for i, th in enumerate(m.things) if th["x"] < AFTER_X]
    counts = {lv_: budget.reckon([m.things[i] for i in after], [skills[i] for i in after], lv_) for lv_ in (1, 2, 3, 4)}
    tenants = sum(n for mix in SPINE.values() for k, n in mix) + sum(n for s, mix in WINGS.values() for k, n in mix)
    names = {**{r: P.REGIONS[r][4:] if P.REGIONS[r].startswith("the ") else P.REGIONS[r].split(" ")[0]
                for r in list(SPINE) + list(WINGS)}, "standin": "the stand-in"}
    lv.after_fight = dict(counts={k: sum(v["monsters"].values()) for k, v in counts.items()}, worst=worst)
    return [f"    MAP25 the fight AFTER (skill 3): {tenants} tenants (spine and hall "
            f"{sum(n for mix in SPINE.values() for k, n in mix)}, wings {sum(n for s, mix in WINGS.values() for k, n in mix)})"
            + (f", the stand-in {sum(n for k, n in STANDIN)}" if not lv.classic else ", Entryway's own")
            + f"; at BLUE through the breach {sum(n for k, n, a in BREACH_WAVES)} (cause {BLUE_CAUSE}, at 0 and 5 s), "
            f"the way back {sum(n for s, mix in WAY_BACK.values() for k, n in mix)} at the heaps of W3, E3, E4",
            "    MAP25 monsters AFTER (the ambushes with them): " + ", ".join(f"skill {k} {v}" for k, v in lv.after_fight["counts"].items()),
            "    MAP25 budget AFTER by chamber (a wing x" + f"{WING_MORE}" + "; the ambushes in the hall's, D's and F's): the least "
            "ammunition to hit points, " + ", ".join(f"skill {k} x{w:.2f}" for k, w in worst.items())
            + "; hit points and supplies: " + ", ".join(f"{names[c]} {h} {n}" for c, h, n in lines)]


def lv_far_mouths(lv):
    """(Level keeps its frames' mouths; far sides are in walls with nothing in front but their recess.)"""
    return None


def more_spots(boxes, n, avoid, things, have):
    """map_opendoor.more_spots, closer packed (AFTER's chambers hold far more than NOW's): on the 16s, 40 in from the
    walls, clear (72) of `avoid`, 8 more than each of `things`' radius (an item lies under nobody), 24 off each of
    `have` and of each other; each the one furthest from all of these."""
    cand = [(x, y) for b in boxes for y in range(b[1] + 40, b[3] - 39, 8) for x in range(b[0] + 40, b[2] - 39, 8)
            if all(abs(x - a) > 72 or abs(y - c) > 72 for a, c in avoid)
            and all(max(abs(x - a), abs(y - c)) >= r + 8 for a, c, r in things)]
    near = [(a, c) for a, c, r in things] + list(have)
    out = []
    for _ in range(n):
        ok = [p for p in cand if all(max(abs(p[0] - a), abs(p[1] - c)) >= 24 for a, c in list(have) + out)]
        assert ok, (boxes, n, len(out))
        out.append(max(ok, key=lambda p: (min(max(abs(p[0] - a), abs(p[1] - c)) for a, c in near + out), p)))
    return out
