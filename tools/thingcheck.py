"""Solid things standing in each other or under a ceiling too low for them:
python3 tools/thingcheck.py map_hinges3 ... (in the ajar-tools image, from the project root)"""
import importlib, sys, math
sys.path.insert(0, "tools")
R = {3004: 20, 9: 20, 3001: 20, 65: 20, 3002: 30, 58: 30, 69: 24, 3003: 24, 66: 20, 3006: 16, 3005: 31, 67: 48,
     68: 64, 71: 31, 20003: 20, 20005: 20, 2035: 10, 2028: 16, 35: 16, 86: 16, 46: 16, 45: 16, 55: 16,
     1: 16, 20021: 16, 20022: 16, 20023: 16, 20024: 16, 16: 40, 64: 20,
     20661: 16}                  # MAP28's standard lamps in the theatre's foyer (map28dress.zs)
MON = {3004, 9, 3001, 65, 3002, 58, 69, 3003, 66, 3006, 3005, 67, 68, 71, 64, 16, 20003, 20005}
H = {3005: 56, 69: 64, 3003: 64, 67: 64, 68: 64, 66: 56, 71: 56, 3002: 56, 58: 56, 3006: 56, 16: 110}
def inside(poly, x, y):
    n = False
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if (a[1] > y) != (b[1] > y) and x < a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            n = not n
    return n
for name in sys.argv[1:]:
    m = importlib.import_module(name).m
    def sec(x, y):
        for i, p in enumerate(m.polys):
            if inside(p, x + .5, y + .5): return m.sectors[i]
    # an ambusher (ajarmap.ambush) is checked as what it will be, but not against
    # monsters: it waits for its place to be free. So too against an ambusher of another
    # wave (its cause, its argument or its `after` another: MAP25's yellow card, a place
    # filled again later); against one of its own wave it is checked. (late: the wave)
    wave = lambda t: (t["args"][0], tuple(t["args"][2:3]), tuple(t["args"][4:5]))
    T = [dict(t, type=t["args"][1], late=wave(t)) if t["type"] == 20030 else t for t in m.things]
    # a guard of a last hall (ajarthird.guard) is checked as what it will be, among the others
    T = [dict(t, type=t["args"][0]) if t["type"] == 20167 else t for t in T]
    # a fallen thing (ajarthird.fallen) stands where its monster will: checked as it, among the others
    T = [dict(t, type=t["args"][1]) if t["type"] == 20169 else t for t in T]
    # a comer of a common place (ajarthird.comer) is checked as the monster it will be, at its height (a flyer):
    # the groups of the parts can all be there at once
    T = [dict(t, type=t["args"][0]) if t["type"] in (20174, 20176) else t for t in T]
    T = [t for t in T if t["type"] in R]
    bad = 0
    for i, a in enumerate(T):
        sa = sec(a["x"], a["y"])
        if sa and a["type"] in MON and sa["ceil"] - sa["floor"] < H.get(a["type"], 56):
            print(name, "LOW ceiling", a["type"], a["x"], a["y"]); bad += 1
        for b in T[i + 1:]:
            if a["type"] == 20003 or (a.get("late") != b.get("late") and {a["type"], b["type"]} <= MON): continue
            d = max(abs(a["x"] - b["x"]), abs(a["y"] - b["y"]))      # Doom's boxes
            if d < R[a["type"]] + R[b["type"]]:
                sb = sec(b["x"], b["y"])
                if sa and sb and abs(sa["floor"] + a.get("height", 0) - sb["floor"] - b.get("height", 0)) < 56:
                    print(name, "STUCK", a["type"], (a["x"], a["y"]), b["type"], (b["x"], b["y"])); bad += 1
    # a leaning door is taken from in front: no lamp or column may stand in it
    import ajarmap
    for d in m.things:
        if d["type"] != ajarmap.DOOR_T or d["args"][2]: continue
        for b in m.things:
            if b["type"] in R and b["type"] not in MON and b["type"] != 1 and \
               max(abs(d["x"] - b["x"]), abs(d["y"] - b["y"])) < 20 + R[b["type"]] + 12:
                print(name, "IN A DOOR", b["type"], (b["x"], b["y"]), "door at", (d["x"], d["y"])); bad += 1
    # a room door is walked through: nothing solid may stand in its mouth, on either side
    for key, pr in m.lineprops.items():
        if pr.get("special") not in (12, 13): continue
        (ax, ay), (bx, by) = tuple(key)
        ln = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / ln, (by - ay) / ln
        for b in m.things:
            if b["type"] not in R or b["type"] in MON or b["type"] == 1: continue
            t = (b["x"] - ax) * ux + (b["y"] - ay) * uy
            off = abs((b["x"] - ax) * uy - (b["y"] - ay) * ux)
            if off < 48 + R[b["type"]] and min(t + R[b["type"]], ln) - max(t - R[b["type"]], 0) > 8:
                print(name, "IN A DOORWAY", b["type"], (b["x"], b["y"]), "door", (ax, ay), (bx, by)); bad += 1
    seen = {}
    for t in m.things:
        if 20480 <= t["type"] <= 20486 or t["type"] == 9800: continue      # MAP34's looks (map34look.zs: no bodies, several on a spot), a light
        k = (t["x"], t["y"])
        # (a door, a porter, a figure in a glass case: a self stands on a plate figure; a MapSpot is only a mark;
        # MAP21's apparatus emitter (20198) stands on then.zs's emitter and shows it in the apparatus's look)
        # (nor two ambushers of different waves: the later waits for its place, as above)
        if k in seen and t["type"] not in (20002, 20003, 20051, 9001, 20198) \
                and seen[k]["type"] not in (20002, 20003, 20051, 9001, 20198) \
                and not (t["type"] == seen[k]["type"] == 20030 and wave(t) != wave(seen[k])):
            print(name, "SAME SPOT", t["type"], seen[k]["type"], k); bad += 1
        seen[k] = t
    print(name, "things check:", bad, "problems")
