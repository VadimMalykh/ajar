"""The bus's doorways (task bus-doorways, 2026-12-26; PLAN.md, "Look: MAP28", "The bus's doorways"): how the end of a fixed
doorway in a bus's side looks (ajarmap.doorway(a_bus=, b_bus=); MAP29's turn, map_secondfix), on every map with the bus at
once: MAP10, MAP22, MAP28, MAP29, MAP30. The switch AJAR_BUSDOOR:
  unset, 0   as it was: the doorway's plain pale stone. Nothing here runs and no picture is drawn
  1  "The bus's own door"   the livery round the reveals, a rubber edge, a ribbed step with a yellow nosing, a grab rail
  2  "Dark well"            the unlit inside: near-black riveted steel, a ring of it before the portal, a worn step
  3  "The line's frame"     mahogany and gilt let into the side with a shadow gap, as LINE 2's mouth in MAP28's foyer
Of each a new bus's and an old one's (the livery's letter says which: OLD), the same parts at the same places.

An end is dressed in two steps. end(), when the doorway is made: the rooms between the bus's face and the portal line get
the look's soffit, floor and light (a block bus's heads take a room's ceiling flat when bus_body makes them). late(), when
the map is written (udmf.Map.late, after bus_body and every look): the pictures on the reveals, each one picture from the
face to the portal line however many rooms the way in has, and the body (BusDoorBody, src/zscript/busdoor.zs): a model
which nothing touches, so that no way is narrower. No door, frame, line id, tag or thing of the level is moved."""
import os

T = 20405                               # BusDoorBody
OLD = "BC"                              # the liveries forty years on (gfx_bus); E and F are new (gfx_dayreturn)
DOOR_H, BUS_H = 96, 144
USED = {}                               # what the maps made so far ask for: pictures (name -> spec), bodies (key -> frame)
BODIES = {}


def setting():
    v = (os.environ.get("AJAR_BUSDOOR") or "0").strip()
    assert v in ("0", "1", "2", "3"), f"AJAR_BUSDOOR={v}: unset, 0, 1, 2 or 3"
    return int(v)


N = setting()
LIGHT = {1: None, 2: 104, 3: None}      # the light in the way in (None: as it is)


def tex(part, livery, w, side=""):
    """The name of a picture of the look, noted as used. part R a reveal (w deep, side L or R as one goes in), P the wall
    with a squeeze's hole in it, S the soffit, F the floor from the bus's step inwards (side S, N, W or E: the way its mouth
    looks), G the same without the step (the doorway's other end)."""
    kind = livery if N == 1 else "O" if livery in OLD else "N"
    name = f"AJU{N}{part}{kind}{'0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'[w // 4]}{side}"
    USED[name] = (part, livery, w, side)
    return name


def body(livery, w, head, line):
    key = (livery if N == 1 else "O" if livery in OLD else "N", w, head, line if head == "plain" and N != 2 else 0)
    if key not in BODIES:
        BODIES[key] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[len(BODIES)]
    return ord(BODIES[key]) - 65


def rooms(m, p1, p2, into, deep):
    """The sectors between the face and the portal line of the way in whose mouth in the face is p1-p2: [(sector, d1, d2,
    s1, s2)], d the depth behind the face, s along the mouth from p1."""
    along = ((p2[0] - p1[0]) / 64, (p2[1] - p1[1]) / 64)
    out = []
    for i, poly in enumerate(m.polys):
        ds = [(v[0] - p1[0]) * into[0] + (v[1] - p1[1]) * into[1] for v in poly]
        ss = [(v[0] - p1[0]) * along[0] + (v[1] - p1[1]) * along[1] for v in poly]
        if min(ds) >= 0 and max(ds) <= deep and min(ss) >= 0 and max(ss) <= 64:
            assert len(poly) == 4, (i, poly)
            out.append((i, min(ds), max(ds), min(ss), max(ss)))
    return sorted(out, key=lambda r: r[1])


def dress(m, p1, p2, into, livery, w, floor):
    """The look's soffit, floor and light in the rooms of a way in w deep from its mouth p1-p2 (the map's coordinates), and
    the names of what late() hangs in it: the pictures are drawn before the maps are written (build_gen.py)."""
    way = rooms(m, p1, p2, into, w)
    assert way and way[0][1] == 0 and way[-1][2] == w, (p1, p2, way)
    face = {(0, 1): "S", (0, -1): "N", (1, 0): "W", (-1, 0): "E"}[tuple(into)]
    for i, *_ in way:
        s = m.sectors[i]
        s.update(ctex=tex("S", livery, 16), ftex=tex(floor, livery, w, face))
        if LIGHT[N] is not None:
            s["light"] = min(s["light"], LIGHT[N])
        # the floor's picture begins at the mouth
        pan = (-min(p1[0], p2[0]) % 64, p1[1] % 128) if into[1] else (-p1[0] % 128, max(p1[1], p2[1]) % 64)
        s["raw"] = dict(s["raw"], xpanningfloor=float(pan[0]), ypanningfloor=float(pan[1]))
    for side in "LR":
        tex("R", livery, w, side)
    if any((s1, s2) != (0, 64) for *_, s1, s2 in way):
        tex("P", livery, 64)


def far(m, m1, m2, into, livery):
    """The doorway's other end, in a room (ajarmap.doorway, where the map gives it no trim of its own): the recess there is
    seen from the bus as the second half of the same way in, so it wears the look's pictures too, and has no body: in the
    pale stone it stood as a pale ring within the bus's door."""
    if not N:
        return
    P = getattr(m, "P", tuple)
    m = getattr(m, "m", m)
    p1, p2 = P(m1), P(m2)
    dress(m, p1, p2, into, livery, 16, "G")
    m.late.append(lambda m: late(m, p1, p2, into, livery, 16))


def arch(livery, x, y, light):
    """MAP22's hotel on its side (side22.outside_src): the bus's way in beyond the lobby's doorway as the turned copies show
    it, its mouth's left corner at (x, y), a south face. None: the pale arch as before; else what its sector and its two
    reveals show (the bodies are not turned: from the lobby only the step's back is seen of them)."""
    if not N:
        return None
    return dict(ftex=tex("F", livery, 16, "S"), left=tex("R", livery, 16, "L"),
                right=tex("R", livery, 16, "R"), light=light if LIGHT[N] is None else min(light, LIGHT[N]),
                raw=dict(xpanningfloor=float(-x % 64), ypanningfloor=float(y % 128)))


def upright(name):
    """A look's picture at one pixel a unit, for tools/onside.py, which bakes the turned copies' faces from the upright
    pictures; None for any other name."""
    if name not in USED:
        return None
    import gfx_busdoor
    return gfx_busdoor.halved(gfx_busdoor.picture(N, *USED[name])[0]).png()


def end(m, m1, m2, into, livery, *, behind=0, head="plate", line=0):
    """Dress the doorway's end whose recess has its mouth at m1-m2 (as given to ajarmap.recess), `behind` the bus's face.
    `head`: "plate" where the piece of the bus over the door carries a route plate, "plain" where it carries none (then
    looks 1 and 3 put `line`'s number there)."""
    if not N:
        return
    P = getattr(m, "P", tuple)
    m = getattr(m, "m", m)
    back = lambda p: (p[0] - into[0] * behind, p[1] - into[1] * behind)
    p1, p2 = back(P(m1)), back(P(m2))
    w = behind + 16
    assert into[0] == 0, "a bus's face looks south or north"
    dress(m, p1, p2, into, livery, w, "F")
    body(livery, w, head, line)
    mid = ((p1[0] + p2[0]) / 2 - into[0] * 2, (p1[1] + p2[1]) / 2 - into[1] * 2)

    def put(m):
        late(m, p1, p2, into, livery, w)
        m.thing(*mid, T, angle=270 if into[1] > 0 else 90, args=(body(livery, w, head, line),))
    m.late.append(put)


def late(m, p1, p2, into, livery, w):
    """The pictures on the reveals of a way in, and on the wall round a squeeze's hole."""
    along = ((p2[0] - p1[0]) / 64, (p2[1] - p1[1]) / 64)
    at = lambda s, d: tuple(round(v) for v in (p1[0] + along[0] * s + into[0] * d, p1[1] + along[1] * s + into[1] * d))
    corners = {v for poly in m.polys for v in poly} | m.cuts
    way = rooms(m, p1, p2, into, w)

    def lay(a, b, name, whole, block):
        """One picture 96 high from the lintel down on the wall a-b, a part of `whole`; each piece of it by itself, since
        the body's rows cut it (a piece found by its whole wall would begin the picture again)."""
        k = 0 if a[0] != b[0] else 1
        lo, hi = sorted((a, b), key=lambda v: v[k])
        on = sorted((v for v in corners if v[1 - k] == a[1 - k] and lo[k] <= v[k] <= hi[k]), key=lambda v: v[k])
        assert on and on[0] == lo and on[-1] == hi, (a, b, on)
        was = m.lineprops.get(frozenset((a, b)), {})
        own = {k: v for k, v in was.items() if k not in ("lower", "upper", "mid", "lowery", "exact", "whole")}
        assert "special" not in own, (a, b, was)
        own.update(whole=whole)
        own.update(dict(lower=name, lowery=BUS_H - DOOR_H, upper=name, exact="lower") if block else dict(mid=name, exact=True))
        for u, v in zip(on, on[1:]):
            m.lineprops[frozenset((u, v))] = dict(own)
    right = along[0] * into[1] - along[1] * into[0] > 0          # p2 at the right of who goes in
    for i, d1, d2, s1, s2 in way:
        block = m.sectors[i].get("d_bus") == "room"
        for s in (s1, s2):
            side = "R" if (s == s2) == right else "L"
            edge = 0 if s < 32 else 64
            if (s1, s2) == (0, 64):
                lay(at(s, d1), at(s, d2), tex("R", livery, w, side), (at(edge, 0), at(edge, w)), block)
            else:                                                # a squeeze: its own sides
                lay(at(s, d1), at(s, d2), tex("R", livery, w, side), (at(s, 0), at(s, w)), block)
        if (s1, s2) != (0, 64):                                  # ... and the wall with its hole, from both sides
            name = tex("P", livery, 64)
            for d in (d1, d2):
                whole = (at(0, d), at(64, d))
                for u, v in ((0, s1), (s2, 64)):
                    lay(at(u, d), at(v, d), name, whole, block)
                key = frozenset((at(s1, d), at(s2, d)))
                m.lineprops.setdefault(key, {}).update(upper=name, whole=whole, exact="lower", headrow=BUS_H - DOOR_H)


def make(out):
    """The look's pictures and bodies (gfx.py, once every map is made)."""
    if N:
        import gfx_busdoor
        gfx_busdoor.make(out, N, USED, BODIES)
