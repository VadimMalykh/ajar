"""Tiny UDMF map builder.

Sectors are declared as clockwise polygons (y up). Edges shared by two
sectors become two-sided lines automatically; edges are split wherever
another sector's vertex lies on them, so rooms only need to touch.
"""
import struct

import stairside

# Doom's monsters by editor number: zombie, sergeant, imp, demon, spectre,
# chaingunner, knight, baron, revenant, lost soul, cacodemon, mancubus,
# arachnotron, pain elemental, arch-vile, cyberdemon, spider mastermind
MONSTERS = {3004, 9, 3001, 3002, 58, 65, 69, 3003, 66, 3006, 3005, 67, 68, 71, 64, 16, 7}


def rect(x1, y1, x2, y2):
    return [(x1, y1), (x1, y2), (x2, y2), (x2, y1)]


def _clockwise(poly):
    area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(poly, poly[1:] + poly[:1]))
    return poly if area < 0 else poly[::-1]


class Map:
    def __init__(self):
        self.sectors = []      # dicts
        self.polys = []
        self.lineprops = {}    # frozenset({a, b}) -> dict
        self.things = []
        self.cuts = set()      # extra vertices that split the edges they lie on
        self.align = set()     # textures laid by world position, not from each line's start
        # a look's last word on each line (MAP32's: tools/works32.py): called with the
        # line, the sides, the edge a-b of the front sector si, the back sector (or
        # None) and the textures the line was given; it may change the line and its sides
        self.line_hook = None
        # the open side of a flight of steps is laid as one wall when the map is written
        # (tools/stairside.py); what is named here is left as it is: a picture's name
        # (one made to fit its step, crates, seats) or a stretch of wall ((x, y), (x, y))
        self.own_sides = set()
        self.chunks = []       # UDMF records put in whole: see textmap()
        self.joins = []        # edges where a chunk meets this map's own sectors: see join()
        self.late = []         # what is done to the map when it is first written, everything else made (tools/look_busdoor.py)

    def sector(self, poly, floor=0, ceil=192, light=200, wall="AJWALL",
               ftex="AJFLOOR", ctex="AJCEIL", color=None, side=None, id=0, special=0, raw=None, lift=0, **notes):
        """`wall` is what the sector's own walls show; `side` (default: the
        same) is what a step up to it shows, e.g. the side of a bed. `raw` is
        a dict of further UDMF sector properties (lightfloor and the like).
        `lift` says the ceiling is that much higher than the room's (a strip
        of lights): walls hung from the ceiling are then drawn that much
        lower, so that they stay in line with the rest of the room's.
        `notes`: d_<name>=value, kept with the sector for a later pass (MAP33's
        detail, tools/detail33.py) and never written to the map."""
        assert all(k.startswith("d_") for k in notes), notes
        self.polys.append(_clockwise([tuple(p) for p in poly]))
        self.sectors.append(dict(floor=floor, ceil=ceil, light=light, wall=wall,
                                 ftex=ftex, ctex=ctex, color=color, side=side or wall,
                                 id=id, special=special, raw=raw or {}, lift=lift, **notes))
        return len(self.sectors) - 1

    def line(self, a, b, **props):
        """Attach properties (id, special, args, mid, flags...) to the edge a-b."""
        self.lineprops.setdefault(frozenset((tuple(a), tuple(b))), {}).update(props)

    def cut(self, *points):
        """Split whatever edge each point lies on, so that part of a wall can
        be given its own texture with line()."""
        self.cuts.update(tuple(p) for p in points)

    def join(self, a, b):
        """The edge a-b is a wall of one of this map's own sectors and, the
        other way round, of a sector of a chunk (tools/lefthand.py): textmap()
        makes the two one-sided lines one two-sided line, and the chunk's two
        vertices there the map's own, so that the two meet as any two sectors
        do. Each side's wall texture is then its upper and lower (MAP20's
        secret night room, joined to the passage of the left-handed bath)."""
        self.joins.append((tuple(a), tuple(b)))

    def thing(self, x, y, type, angle=0, **props):
        """`skill=N` (1 to 4): the thing is only there from that difficulty up
        (and with `upto=K` only up to K). Without it, Doom's monsters are
        thinned on the two easier ones (see _skills); everything else is there
        on all of them."""
        self.things.append(dict(x=x, y=y, type=type, angle=angle, **props))

    def _skills(self):
        """The lowest difficulty each thing is there on (mapinfo.txt: 1 "Just
        visiting", 2 "Short stay", 3 "Resident", the level as designed, 4
        "Night shift"). Of each kind of Doom monster, in the order they were
        placed, 1 keeps every second one and 2 three in four; the first of a
        kind is always kept. Ajar's own monsters are part of the puzzle and
        are never thinned. A fallen thing (20169, ajarthird.fallen) is
        thinned as the monster it stands for (args[1]), in its place in the
        order; so is a common place's comer (20174, ajarthird.comer: args[0])."""
        seen, out = {}, []
        for t in self.things:
            kind = t["args"][1] if t["type"] == 20169 else t["args"][0] if t["type"] in (20174, 20176) else t["type"]
            if "skill" in t:
                out.append(t["skill"])
            elif kind in MONSTERS:
                i = seen[kind] = seen.get(kind, -1) + 1
                out.append(1 if i % 2 == 0 else 3 if i % 4 == 3 else 2)
            else:
                out.append(1)
        return out

    # ------------------------------------------------------------------
    def _split(self):
        allv = {v for p in self.polys for v in p} | self.cuts
        # the vertices by cells of 64, so that an edge looks only at those near it
        # (MAP33's natural rooms have thousands); the result is as if all were looked at
        cells = {}
        for v in allv:
            cells.setdefault((int(v[0] // 64), int(v[1] // 64)), []).append(v)
        out = []
        for poly in self.polys:
            new = []
            for a, b in zip(poly, poly[1:] + poly[:1]):
                dx, dy = b[0] - a[0], b[1] - a[1]
                mids = []
                near = [v for ix in range(int(min(a[0], b[0]) // 64), int(max(a[0], b[0]) // 64) + 1)
                        for iy in range(int(min(a[1], b[1]) // 64), int(max(a[1], b[1]) // 64) + 1)
                        for v in cells.get((ix, iy), ())]
                for v in near:
                    if v in (a, b):
                        continue
                    px, py = v[0] - a[0], v[1] - a[1]
                    if dx * py - dy * px != 0:
                        continue
                    t = (px * dx + py * dy) / (dx * dx + dy * dy)
                    if 0 < t < 1:
                        mids.append((t, v))
                new.append(a)
                new.extend(v for _, v in sorted(mids))
            out.append(new)
        return out

    def parts(self):
        """The map as UDMF records: (vertices [(x, y)], linedefs, sidedefs,
        sectors, things), each record a dict of its fields; indices are into
        these lists. textmap() writes them; tools/lefthand.py reflects them."""
        while self.late:
            self.late.pop(0)(self)
        polys = self._split()
        # line properties given for an unsplit edge apply to all its pieces
        def props_for(a, b):
            p = self.lineprops.get(frozenset((a, b)))
            if p is not None:
                return p
            for key, val in self.lineprops.items():
                p1, p2 = tuple(key)
                dx, dy = p2[0] - p1[0], p2[1] - p1[1]
                ok = True
                for v in (a, b):
                    px, py = v[0] - p1[0], v[1] - p1[1]
                    t = (px * dx + py * dy) / (dx * dx + dy * dy)
                    if dx * py - dy * px != 0 or not 0 <= t <= 1:
                        ok = False
                if ok:
                    # a line that is one picture (exact) and has been cut by
                    # something else all the same: each piece shows its part
                    return dict(val, whole=(p1, p2)) if val.get("exact") else val
            return {}

        verts, vidx = [], {}
        def vi(v):
            if v not in vidx:
                vidx[v] = len(verts)
                verts.append(v)
            return vidx[v]

        edges = {}
        for si, poly in enumerate(polys):
            for a, b in zip(poly, poly[1:] + poly[:1]):
                if (a, b) in edges:
                    raise ValueError(f"overlapping sectors at edge {a}-{b}")
                edges[(a, b)] = si

        # A line given for part of a wall must end at corners of the map: a
        # piece of wall that runs past its end would get none of its
        # properties (a railing with a hole in it). cut() makes the corners.
        for key, val in self.lineprops.items():
            p1, p2 = tuple(key)
            dx, dy = p2[0] - p1[0], p2[1] - p1[1]
            for a, b in edges:
                ts = [((v[0] - p1[0]) * dx + (v[1] - p1[1]) * dy) / (dx * dx + dy * dy) for v in (a, b)
                      if dx * (v[1] - p1[1]) - dy * (v[0] - p1[0]) == 0]
                if len(ts) == 2 and max(ts) > 0 and min(ts) < 1 and (min(ts) < 0 or max(ts) > 1):
                    raise ValueError(f"line {p1}-{p2} ({', '.join(sorted(val))}) ends inside the wall piece {a}-{b}: cut() it")

        lines, sides = [], []
        def side(si, a=None, b=None, hung=(), drop=0, fit=None, whole=None, low=False, mid=False, **tex):
            # a wall texture in self.align starts at its place in the world,
            # so a wall cut into pieces (furniture, openings) shows no seams.
            # Such textures must be 64 wide and symmetric left to right.
            # On a slanting wall they are laid from `fit`: (a point of the
            # wall, usually its end; a stretch that makes the whole wall a
            # number of 64s long).
            d = dict(sector=si, **tex)
            if a and whole:                    # a piece of one picture: see props_for
                o = min(whole, key=lambda q: (q[0] - a[0]) * (b[0] - a[0]) + (q[1] - a[1]) * (b[1] - a[1]))
                u = ((a[0] - o[0]) ** 2 + (a[1] - o[1]) ** 2) ** 0.5
                laid = tex.get("texturetop") in self.align       # the wall over a hung sign stays in its place
                if u:                          # (a door's face is the wall over its sunk leaf)
                    d["offsetx_mid"] = float(u)
                    if not laid:
                        d["offsetx_top"] = float(u)
                    if low:                    # exact="lower": the step's face too (a pillar's face, MAP21's machine)
                        d["offsetx_bottom"] = float(u)
                if laid and (a[0] == b[0] or a[1] == b[1]):
                    w = (a[0] if b[0] > a[0] else -a[0]) if a[1] == b[1] else (a[1] if b[1] > a[1] else -a[1])
                    if w % 64:
                        d["offsetx_top"] = float(w % 64)
                if mid and tex.get("texturebottom") in self.align and (a[0] == b[0] or a[1] == b[1]):
                    w = (a[0] if b[0] > a[0] else -a[0]) if a[1] == b[1] else (a[1] if b[1] > a[1] else -a[1])
                    if w % 64:                 # exact="mid": a window's glass whole, the wall under it in its place too
                        d["offsetx_bottom"] = float(w % 64)
            elif a and fit:
                (ox, oy), scale = fit
                u = (((a[0] - ox) ** 2 + (a[1] - oy) ** 2) ** 0.5 * scale) % 64
                for part in ("top", "mid", "bottom"):
                    if tex.get("texture" + ("middle" if part == "mid" else part)) in self.align:
                        d["scalex_" + part] = scale
                        if 0.01 < u < 63.99:
                            d["offsetx_" + part] = round(u, 3)
            elif a and (a[0] == b[0] or a[1] == b[1]):
                u = (a[0] if b[0] > a[0] else -a[0]) if a[1] == b[1] else (a[1] if b[1] > a[1] else -a[1])
                for part in ("top", "mid", "bottom"):
                    if tex.get("texture" + ("middle" if part == "mid" else part)) in self.align and u % 64:
                        d["offsetx_" + part] = float(u % 64)
            for part in hung:                  # see sector(lift=)
                if self.sectors[si]["lift"]:
                    d["offsety_" + part] = float(-self.sectors[si]["lift"])
            if drop:                           # see floorpeg
                d["offsety_bottom"] = d.get("offsety_bottom", 0.0) + drop
            sides.append(d)
            return len(sides) - 1

        done = set()
        for (a, b), si in edges.items():
            if (a, b) in done:
                continue
            p = dict(props_for(a, b))
            # back=si: the line's back side is to face sector si (its front the
            # other one). Otherwise the front faces whichever of the two sectors
            # was declared first. A line portal acts for its front side only
            # (ajarmap.oneside).
            want = p.pop("back", None)
            if want is not None and edges.get((b, a)) is not None and want not in (si, edges[(b, a)]):
                raise ValueError(f"line {a}-{b}: back={want} is neither of its sectors, {si} and {edges[(b, a)]} "
                                 "(a number of another map's?)")
            if want is not None and si == want and edges.get((b, a)) is not None:
                a, b, si = b, a, edges[(b, a)]
                done.add((a, b))
            exact = p.pop("exact", None)
            low = exact == "lower"                 # one picture laid on the lower textures of the pieces as well
            glass = exact == "mid"                 # the middle alone is one picture (a window in a wall laid by the world)
            fit = p.pop("fit", None)               # see side()
            whole = p.pop("whole", None)
            midraise = p.pop("midraise", 0)        # the middle texture stands this much higher
            # headrow: the line's upper is the side of a solid 3D floor (Sector_Set3dFloor flag 16, a block bus's head:
            # ajarmap.bus_body), which GZDoom lays from the head's top, not from the line's own pegging, and moves by
            # the side's middle y offset (hw_walls.cpp BuildFFBlock). A picture meant from a lower lintel down (a door
            # place's blind, 96 high under the bus's 144) takes BUS_H minus that lintel here (task notes-square)
            midraise += p.pop("headrow", 0)
            # headcol: the same along it, the picture laid from this far into it (a picture wider than the line on a
            # 3D floor's side: square22.depot_fascia, DEPOT whole on the porch's 64 ends)
            headcol = p.pop("headcol", 0)
            mid = p.pop("mid", None)
            midboth = p.pop("midboth", False)
            midscale = p.pop("midscale", None)     # (x, y): the middle texture's scale on both sides (ajarmap.recess, fit)
            lit = p.pop("lit", None)               # the wall's own light, whatever the room's (a lit screen)
            sideuser = p.pop("sideuser", None)     # UDMF user fields for both its sides (MAP24's parts that follow a door: user_h1top..)
            lower = p.pop("lower", None)           # texture of the step, both sides
            lowery = p.pop("lowery", 0)            # the lower texture's offset down, both sides (a door picture laid
                                                   # from its foot on a step's face: square22.north_side)
            lowerx = p.pop("lowerx", 0)            # the lower texture laid from this far into it, both sides (a picture
                                                   # that runs on round a body of eight sides: MAP28's drums)
            upper = p.pop("upper", None)           # texture above the opening, both sides
            # floorpeg: on a line that is lower-unpegged for the sake of what
            # stands on it (a railing), the wall below still starts at the
            # raised floor, as it would on a line without that flag
            floorpeg = p.pop("floorpeg", False) and p.get("dontpegbottom") and not lower
            s = self.sectors[si]
            ld = dict(v1=vi(a), v2=vi(b))
            other = edges.get((b, a))
            if other is None:
                ld["sidefront"] = side(si, a, b, () if p.get("dontpegbottom") else ("mid",),
                                       fit=fit, whole=whole, texturemiddle=mid or s["wall"])
                ld["blocking"] = True
            else:
                done.add((b, a))
                o = self.sectors[other]
                front = dict(texturetop=upper or o["wall"], texturebottom=lower or o["side"])
                if mid:
                    front["texturemiddle"] = mid
                hung = [part for part, flag in (("top", "dontpegtop"), ("bottom", "dontpegbottom")) if p.get(flag)]
                def drop(view, far):
                    return float(far["floor"] - view["ceil"]) if floorpeg and far["floor"] > view["floor"] else 0
                ld["sidefront"] = side(si, a, b, hung, drop(s, o), fit=fit, whole=whole, low=low, mid=glass, **front)
                back = dict(texturetop=upper or s["wall"], texturebottom=lower or s["side"])
                if mid and midboth:
                    back["texturemiddle"] = mid
                ld["sideback"] = side(other, b, a, hung, drop(o, s), fit=fit, whole=whole, low=low, mid=glass, **back)
                if midraise:
                    for sd in (sides[ld["sidefront"]], sides[ld["sideback"]]):
                        sd["offsety_mid"] = float(midraise)
                if headcol:
                    for sd in (sides[ld["sidefront"]], sides[ld["sideback"]]):
                        sd["offsetx_mid"] = sd.get("offsetx_mid", 0.0) + headcol
                if midscale:
                    for sd in (sides[ld["sidefront"]], sides[ld["sideback"]]):
                        sd.update(scalex_mid=float(midscale[0]), scaley_mid=float(midscale[1]))
                if lowery:
                    for sd in (sides[ld["sidefront"]], sides[ld["sideback"]]):
                        sd["offsety_bottom"] = sd.get("offsety_bottom", 0.0) + lowery
                if lowerx:
                    for sd in (sides[ld["sidefront"]], sides[ld["sideback"]]):
                        sd["offsetx_bottom"] = sd.get("offsetx_bottom", 0.0) + lowerx
                ld["twosided"] = True
            if lit is not None:
                for k in ("sidefront", "sideback"):
                    if k in ld:
                        sides[ld[k]].update(light=lit, lightabsolute=True)
            if sideuser:
                for k in ("sidefront", "sideback"):
                    if k in ld:
                        sides[ld[k]].update(sideuser)
            args = p.pop("args", ())
            for i, v in enumerate(args):
                if v:
                    ld[f"arg{i}"] = v
            ld.update(p)
            if self.line_hook:
                self.line_hook(ld, sides, a, b, si, other, dict(mid=mid, upper=upper, lower=lower))
            lines.append(ld)

        sectors, things = [], []
        for s in self.sectors:
            d = dict(heightfloor=s["floor"], heightceiling=s["ceil"], texturefloor=s["ftex"],
                     textureceiling=s["ctex"], lightlevel=s["light"])
            for extra in ("id", "special"):
                if s[extra]:
                    d[extra] = s[extra]
            if s["color"] is not None:
                # Tint the room's surfaces only. "lightcolor" would tint sprites
                # too, and a door must keep its own colour wherever it stands.
                for part in ("floor", "ceiling", "walltop", "wallbottom"):
                    d["color_" + part] = s["color"]
            d.update(s["raw"])
            sectors.append(d)
        for t, least in zip(self.things, self._skills()):
            d = dict(t)
            d.pop("skill", None)
            upto = d.pop("upto", 5)             # there only up to that difficulty (MAP33: barons in a cyberdemon's place)
            d["x"], d["y"] = float(d["x"]), float(d["y"])
            args = d.pop("args", ())
            for i, v in enumerate(args):
                if v:
                    d[f"arg{i}"] = v
            for n in range(least, upto + 1):
                d[f"skill{n}"] = True
            for f in ("single", "coop", "dm"):
                d[f] = True
            things.append(d)
        return verts, lines, sides, sectors, things

    def textmap(self, name="the map"):
        def val(v):
            if isinstance(v, bool):
                return "true" if v else "false"
            if isinstance(v, str):
                return '"%s"' % v
            return str(v)

        def block(kind, d):
            return kind + "{" + "".join(f"{k}={val(v)};" for k, v in d.items()) + "}\n"

        verts, lines, sides, sectors, things = self.parts()
        own_lines = len(lines)
        # pieces made elsewhere and put in whole (tools/lefthand.py: a room built
        # reflected): their indices are moved past this map's own
        for cv, cl, cs, csec, cth in self.chunks:
            nv, ns, nsec = len(verts), len(sides), len(sectors)
            verts = verts + list(cv)
            for ld in cl:
                ld = dict(ld, v1=ld["v1"] + nv, v2=ld["v2"] + nv)
                for k in ("sidefront", "sideback"):
                    if k in ld:
                        ld[k] += ns
                lines = lines + [ld]
            sides = sides + [dict(sd, sector=sd["sector"] + nsec) for sd in cs]
            sectors = sectors + list(csec)
            things = things + list(cth)
        for a, b in self.joins:
            ones = [i for i, ld in enumerate(lines) if "sideback" not in ld and {verts[ld["v1"]], verts[ld["v2"]]} == {a, b}]
            if len(ones) != 2 or ones[0] >= own_lines or ones[1] < own_lines:
                raise SystemExit(f"{name}: the join {a}-{b} is not one wall of the map's own and one of a chunk's "
                                 f"(one-sided lines there: {len(ones)})")
            ld, other = lines[ones[0]], lines[ones[1]]
            # the chunk's line runs the other way: its v1 is the map's v2 and its v2 the map's v1
            same = {other["v1"]: ld["v2"], other["v2"]: ld["v1"]}
            assert all(verts[o] == verts[n] for o, n in same.items()), f"{name}: the join {a}-{b} runs the same way twice"
            for l2 in lines[own_lines:]:
                for k in ("v1", "v2"):
                    l2[k] = same.get(l2[k], l2[k])
            ld["sideback"] = other["sidefront"]
            for k in ("sidefront", "sideback"):
                sd = sides[ld[k]]
                mid = sd.pop("texturemiddle", None)
                if mid:
                    sd["texturetop"] = sd["texturebottom"] = mid
                for o in ("offsetx", "offsety"):
                    if o + "_mid" in sd:
                        sd[o + "_top"] = sd[o + "_bottom"] = sd.pop(o + "_mid")
            ld.pop("blocking", None)
            ld["twosided"] = True
            del lines[ones[1]]
        if self.joins:                          # the chunk's vertices that are now the map's own go
            used = sorted({ld[k] for ld in lines for k in ("v1", "v2")})
            new = {v: i for i, v in enumerate(used)}
            verts = [verts[v] for v in used]
            for ld in lines:
                ld["v1"], ld["v2"] = new[ld["v1"]], new[ld["v2"]]
        # a door opened by USE (special 12 or 13 with no tag) moves the sector at the
        # line's back and is used from its front only: a door at the front cannot be
        # opened from that side (MAP23's and MAP24's brass doors until 2026-11-28)
        for ld in lines:
            if ld.get("special") in (12, 13) and not ld.get("arg0") and "sideback" in ld:
                k = sectors[sides[ld["sideback"]]["sector"]]
                if k["heightfloor"] != k["heightceiling"]:
                    raise SystemExit(f"{name}: the USE door line {verts[ld['v1']]}-{verts[ld['v2']]} (special "
                                     f"{ld['special']}, no tag) has no shut sector at its back, so it does not "
                                     "open from its front: give its m.line() back=<the door's sector>")
        self.stairs_laid = stairside.level(verts, lines, sides, sectors, self.own_sides)
        out = ['namespace="zdoom";\n']
        for x, y in verts:
            out.append(block("vertex", dict(x=float(x), y=float(y))))
        for ld in lines:
            out.append(block("linedef", ld))
        for sd in sides:
            out.append(block("sidedef", sd))
        for d in sectors:
            out.append(block("sector", d))
        for d in things:
            out.append(block("thing", d))
        return "".join(out)

    def wad(self, name="MAP01"):
        lumps = [(name, b""), ("TEXTMAP", self.textmap(name).encode()), ("ENDMAP", b"")]
        if self.stairs_laid:
            print(f"{name}: {len(self.stairs_laid)} sides of stairs laid by height (tools/stairside.py)")
        data, direc, pos = b"", b"", 12
        for n, d in lumps:
            direc += struct.pack("<ii8s", pos, len(d), n.encode())
            data += d
            pos += len(d)
        return b"PWAD" + struct.pack("<ii", len(lumps), pos) + data + direc
