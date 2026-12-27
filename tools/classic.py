"""Doom II's own maps joined into one Ajar level, made at build time from the
player's own doom2.wad (PLAN.md, "The joined maps lab").

Nothing of id's is in this file or anywhere in the repository: the maps are
read from the IWAD on the machine that builds, and the joined level is
written to build/ajar-classic.pk3 only (never into build/ajar.pk3). What the
repository holds is code and small numbers: line, sector and thing indices of
id's maps, offsets, and the maps' checksums to guard those numbers.

How a map becomes a piece of the level:
  * Its lumps (THINGS, LINEDEFS, SIDEDEFS, VERTEXES, SECTORS) are found by
    scanning the IWAD's own directory, so that Ajar's maps of the same names
    (MAP01 to MAP20 in ajar.pk3) do not come into it. No nodes are read:
    GZDoom builds them for a UDMF map.
  * Lines: Doom's linedef types are translated by GZDoom's own table
    (xlat/doom.txt and what it includes, read out of gzdoom.pk3 at build
    time) into ZDoom specials, arguments, activation and flags, as GZDoom
    does when it loads a Doom-format map. Specials' numbers: SPECIALS below.
  * Sectors: the special by the same table (9 is a secret).
  * Things: type and angle as they are; Doom's flags: easy -> skill1 and 2,
    medium -> skill3, hard -> skill4 and 5, deaf -> ambush, multiplayer only ->
    not single; Boom's not-deathmatch and not-coop are carried. Player starts
    2 to 4 and deathmatch starts are dropped; player 1's start is kept only in
    the piece the level starts in.
  * Each piece is moved by its offset, and its sector tags (and the line ids
    GZDoom gives Doom-format lines from their tags) are moved into a range of
    its own (TAG_BASE * piece number + tag), except the tags it is told to
    keep (Dead Simple's 666 and 667, which MAPINFO's map07special works on).
  * Exits are made harmless (the special taken off) and listed.
  * Every sector gets UDMF user fields: user_piece (the piece's number) and
    user_music (its map's music), which classic.zs reads.

python3 tools/classic.py builds build/ajar-classic.pk3 (./build.sh calls it
when it finds the IWAD); `survey MAPxx` and `walls MAPxx x y` print what is
needed to choose indices; `check` writes a test package that holds id's maps
converted under other names, to compare them with GZDoom's own loading;
`mapcheck LEVEL [out.png]` runs tools/mapcheck.py on a joined level;
`numbers [MAPxx ...]` prints size, monsters by class on each skill, keys and
the walls that take a frame near a place (the eight doors lab's point 8).
AJAR_CLASSIC_ONLY=EIGHT,EIGHT4 builds those levels alone (a quick package).

A piece can also be entered on foot from the level's own map (Piece.seam: the
Doom piece lab, PIECE, whose own map is tools/map_piece.py on
ajarthen.Times): one of its walls and an edge of an own sector between the
same two points become one two-sided line.
"""
import hashlib
import importlib
import math
import os
import re
import struct
import sys
import time
import zipfile

sys.path.insert(0, os.path.dirname(__file__))
import ajarmap
import stairside
from udmf import Map

IWAD = os.environ.get("AJAR_IWAD", "/iwad/doom2.wad")
GZPK3 = os.environ.get("AJAR_GZDOOM_PK3", "/opt/gzdoom/gzdoom.pk3")
TAG_BASE = 10000        # piece n's tags and line ids: n * TAG_BASE + its own
NOTE_T = 20190          # AjarDoomNote (doomlab.zs): a Doom door line's own special, kept while it is made a portal

# GZDoom's checksum of a map (MD5 of THINGS, LINEDEFS, SIDEDEFS and SECTORS, as
# in its compatibility list): the indices used here are those of these maps
CHECKSUMS = {"MAP01": "3C9902E376CCA1E9C3BE8763BDC21DF5", "MAP07": "291F24417FB3DD411339AE82EF9B3597",
             "MAP21": "EBDAC00E9D25D884B2C8F4B1F0390539", "MAP22": "4AA9B3CE449FB614497756E96509F096",
             "MAP02": "AB24AE6E2CB13CBDD04600A4D37F9189", "MAP06": "17F425C45746A3550673439A199851CE",
             "MAP08": "66C46385EB1A23D60839D1532522076B", "MAP11": "73D9E03CEE7BF1A97EFD2EAD86688EF8",
             "MAP19": "B5506B1E8F2FC272AD0C77B9E0DF5491",
             "MAP27": "110F84DE041052B59307FAF0293E6BC0", "MAP24": "3EFF15C64A03B36E8E47926C6DF9EF70",
             "MAP10": "6C620F43705BEC0ABBABBF46AC3E62D2"}

# ZDoom's line specials by name, the ones GZDoom's Doom table names (its numbers are
# compiled into the engine, not in gzdoom.pk3). `check` compares the result with
# GZDoom's own loading of every map of doom2.wad.
SPECIALS = dict(
    Door_Close=10, Door_Open=11, Door_Raise=12, Door_LockedRaise=13,
    Floor_LowerByValue=20, Floor_LowerToLowest=21, Floor_LowerToNearest=22, Floor_RaiseByValue=23,
    Floor_RaiseToHighest=24, Floor_RaiseToNearest=25, Floor_RaiseAndCrush=28,
    Floor_RaiseByValueTimes8=35, Floor_LowerByValueTimes8=36, Ceiling_LowerByValue=40,
    Ceiling_RaiseByValue=41, Ceiling_CrushAndRaise=42, Ceiling_LowerAndCrush=43, Ceiling_CrushStop=44,
    Ceiling_CrushRaiseAndStay=45, Plat_PerpetualRaise=60, Plat_Stop=61, Plat_DownWaitUpStay=62,
    Plat_UpWaitDownStay=64, Plat_UpByValue=65, Teleport=70, Teleport_NoFog=71,
    Floor_RaiseAndCrushDoom=99, Scroll_Texture_Left=100, Scroll_Texture_Right=101,
    Ceiling_CrushAndRaiseSilentDist=104, Light_ChangeToValue=112, Line_SetPortal=156,
    Ceiling_CrushAndRaiseDist=168, Ceiling_LowerToHighestFloor=192, Generic_Floor=200,
    Generic_Ceiling=201, Plat_DownWaitUpStayLip=206, Plat_PerpetualRaiseLip=207,
    Transfer_Heights=209, Transfer_FloorLight=210, Transfer_CeilingLight=211, Teleport_Line=215,
    Stairs_BuildUpDoom=217, Sector_SetWind=218, Sector_SetFriction=219, Sector_SetCurrent=220,
    Scroll_Texture_Model=222, Scroll_Floor=223, Scroll_Ceiling=224, Scroll_Texture_Offsets=225,
    PointPush_SetForce=227, Plat_RaiseAndStayTx0=228, Plat_UpByValueStayTx=230, Plat_ToggleCeiling=231,
    Light_StrobeDoom=232, Light_MinNeighbor=233, Light_MaxNeighbor=234, Floor_TransferTrigger=235,
    Floor_TransferNumeric=236, Floor_RaiseToLowestCeiling=238, Floor_RaiseByValueTxTy=239,
    Floor_RaiseByTexture=240, Floor_LowerToLowestTxTy=241, Floor_LowerToHighest=242, Exit_Normal=243,
    Exit_Secret=244, Elevator_RaiseToNearest=245, Elevator_MoveToFloor=246, Elevator_LowerToNearest=247,
    Door_CloseWaitOpen=249, Floor_Donut=250, FloorAndCeiling_LowerRaise=251, Ceiling_LowerToLowest=253,
    Ceiling_LowerToFloor=254, Stairs_BuildUpDoomCrush=273,
)
EXITS = {243, 244, 74, 75}      # Exit_Normal, Exit_Secret, Teleport_NewMap, Teleport_EndGame

MUSIC = {"MAP01": "D_RUNNIN", "MAP02": "D_STALKS", "MAP03": "D_COUNTD", "MAP04": "D_BETWEE", "MAP05": "D_DOOM",
         "MAP06": "D_THE_DA", "MAP07": "D_SHAWN", "MAP08": "D_DDTBLU", "MAP09": "D_IN_CIT", "MAP10": "D_DEAD",
         "MAP11": "D_STLKS2", "MAP12": "D_THEDA2", "MAP13": "D_DOOM2", "MAP14": "D_DDTBL2", "MAP15": "D_RUNNI2",
         "MAP16": "D_DEAD2", "MAP17": "D_STLKS3", "MAP18": "D_ROMERO", "MAP19": "D_SHAWN2", "MAP20": "D_MESSAG",
         "MAP21": "D_COUNT2", "MAP22": "D_DDTBL3", "MAP23": "D_AMPIE", "MAP24": "D_THEDA3", "MAP25": "D_ADRIAN",
         "MAP26": "D_MESSG2", "MAP27": "D_ROMER2", "MAP28": "D_TENSE", "MAP29": "D_SHAWN3", "MAP30": "D_OPENIN",
         "MAP31": "D_EVIL", "MAP32": "D_ULTIMA"}    # each map's own, as GZDoom's mapinfo/doom2.txt gives it


# --- the IWAD ---------------------------------------------------------------------------------------
class Wad:
    def __init__(self, path):
        with open(path, "rb") as f:
            self.data = f.read()
        kind, n, at = struct.unpack_from("<4sii", self.data, 0)
        if kind not in (b"IWAD", b"PWAD"):
            raise ValueError(f"{path} is not a wad")
        self.dir = []
        for i in range(n):
            pos, size, name = struct.unpack_from("<ii8s", self.data, at + 16 * i)
            self.dir.append((name.rstrip(b"\0").decode("latin1").upper(), pos, size))

    def map(self, name):
        """The map's lumps by name, from the first marker `name` in this file's own directory."""
        for i, (n, _, _) in enumerate(self.dir):
            if n == name:
                out = {}
                for n2, pos, size in self.dir[i + 1:i + 12]:
                    if n2 not in ("THINGS", "LINEDEFS", "SIDEDEFS", "VERTEXES", "SEGS", "SSECTORS", "NODES",
                                  "SECTORS", "REJECT", "BLOCKMAP", "BEHAVIOR"):
                        break
                    out[n2] = self.data[pos:pos + size]
                return out
        raise KeyError(f"no map {name} in the wad")


def checksum(lumps):
    h = hashlib.md5()
    for n in ("THINGS", "LINEDEFS", "SIDEDEFS", "SECTORS"):
        h.update(lumps.get(n, b""))
    return h.hexdigest().upper()


def tex(raw):
    return raw.rstrip(b"\0").decode("latin1").upper()


def read_map(lumps):
    """Doom's binary map as plain lists."""
    verts = [struct.unpack_from("<hh", lumps["VERTEXES"], i) for i in range(0, len(lumps["VERTEXES"]), 4)]
    lines = [dict(zip(("v1", "v2", "flags", "special", "tag", "front", "back"), struct.unpack_from("<7H", lumps["LINEDEFS"], i)))
             for i in range(0, len(lumps["LINEDEFS"]), 14)]
    sides = []
    for i in range(0, len(lumps["SIDEDEFS"]), 30):
        ox, oy, up, lo, mid, sec = struct.unpack_from("<hh8s8s8sH", lumps["SIDEDEFS"], i)
        sides.append(dict(ox=ox, oy=oy, top=tex(up), bottom=tex(lo), mid=tex(mid), sector=sec))
    sectors = []
    for i in range(0, len(lumps["SECTORS"]), 26):
        fl, ce, ft, ct, light, special, tag = struct.unpack_from("<hh8s8shhh", lumps["SECTORS"], i)
        sectors.append(dict(floor=fl, ceil=ce, ftex=tex(ft), ctex=tex(ct), light=light, special=special, tag=tag))
    things = [dict(zip(("x", "y", "angle", "type", "flags"), struct.unpack_from("<hhhhH", lumps["THINGS"], i)))
              for i in range(0, len(lumps["THINGS"]), 10)]
    return verts, lines, sides, sectors, things


# --- GZDoom's translation table -----------------------------------------------------------------------
class Xlat:
    """GZDoom's xlat/doom.txt, read from gzdoom.pk3: linedef types, sector types, line flags."""

    def __init__(self, pk3=GZPK3):
        self.z = zipfile.ZipFile(pk3)
        self.names = {}
        self.lines = {}         # type -> (flags, special name, [args: int or "tag"/"lineid"])
        self.sectors = {}       # type -> (value, nobitmask)
        self.bitmasks = []      # (mask, op, amount)
        self.read("xlat/doom.txt")

    def text(self, name):
        t = self.z.read(name).decode("latin1")
        t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
        return re.sub(r"//[^\n]*", "", t)

    def value(self, expr):
        expr = expr.strip()
        if expr in ("tag", "lineid"):
            return expr
        e = re.sub(r"\b([A-Za-z_]\w*)\b", lambda m: str(self.names[m.group(1)]), expr).replace("/", "//")
        return int(eval(e, {"__builtins__": {}}))

    def read(self, name):
        t = self.text(name)
        for inc in re.findall(r'include\s+"([^"]+)"', t):
            self.read(inc)
        for body in re.findall(r"enum\s*\{(.*?)\}", t, flags=re.S):
            n = -1
            for item in body.split(","):
                item = item.strip()
                if not item:
                    continue
                if "=" in item:
                    k, v = item.split("=", 1)
                    n = self.value(v)
                else:
                    k, n = item, n + 1
                self.names[k.strip()] = n
        for k, v in re.findall(r"define\s+(\w+)\s*\(([^)]*)\)", t):
            self.names[k] = self.value(v)
        for num, flags, special, args in re.findall(r"^\s*(\d+)\s*=\s*([\w|\s]+?)\s*,\s*(\w+)\s*\(([^)]*)\)", t, flags=re.M):
            self.lines[int(num)] = (self.value(flags), special, [self.value(a) for a in args.split(",") if a.strip()])
        for num, rest in re.findall(r"^\s*sector\s+(\d+)\s*=\s*([^;]*);", t, flags=re.M):
            nob = "nobitmask" in rest
            self.sectors[int(num)] = (self.value(rest.replace("nobitmask", "")), nob)
        for mask, op, amount in re.findall(r"^\s*sector\s+bitmask\s+(0x[0-9a-fA-F]+|\d+)\s+(clear|<<=|>>=)?\s*(\d*)\s*;", t, flags=re.M):
            self.bitmasks.append((int(mask, 0), op, int(amount or 0)))

    def sector(self, special):
        """A Doom sector type as GZDoom's P_TranslateSectorSpecial makes it."""
        if not special:
            return 0
        mask = 0
        for m, op, amount in self.bitmasks:
            if op == "clear":
                special &= ~m
            elif op == "<<=":
                mask |= (special & m) << amount
                special &= ~m
            elif op == ">>=":
                mask |= (special & m) >> amount
                special &= ~m
        if special in self.sectors:
            v, nob = self.sectors[special]
            return v if nob else v | mask
        return special | mask


# activation of a translated Doom line: GZDoom's 1 << ((flags >> 1) & 7)
SPAC = {0: "playercross", 1: "playeruse", 2: "monstercross", 3: "impact"}
LINEFLAGS = ["blocking", "blockmonsters", "twosided", "dontpegtop", "dontpegbottom", "secret",
             "blocksound", "dontdraw", "mapped", "passuse", "midtex3d", None, "blocklandmonsters", "blockplayers"]


# --- a piece: one of id's maps as UDMF records -------------------------------------------------------
class Piece:
    def __init__(self, wad, xl, mapname, number, dx=0, dy=0, *, keep=(), start=False, exits="off", music=None):
        lumps = wad.map(mapname)
        self.name = mapname
        self.sum = checksum(lumps)
        if mapname in CHECKSUMS and self.sum != CHECKSUMS[mapname]:
            raise ValueError(f"{mapname} in this doom2.wad is not the one the indices were taken from ({self.sum})")
        self.number, self.dx, self.dy = number, dx, dy
        self.keep = set(keep)
        verts, lines, sides, sectors, things = read_map(lumps)
        self.doom = dict(verts=verts, lines=lines, sides=sides, sectors=sectors, things=things)
        self.music = music if music is not None else MUSIC.get(mapname, "")
        self.untranslated = {}       # Doom type -> count, for types the table does not have
        self.exits = []              # (line index, its special) taken off
        self.verts = [(x + dx, y + dy) for x, y in verts]
        self.sides = []
        for s in sides:
            d = dict(sector=s["sector"])
            if s["ox"]:
                d["offsetx"] = s["ox"]
            if s["oy"]:
                d["offsety"] = s["oy"]
            for k, u in (("top", "texturetop"), ("bottom", "texturebottom"), ("mid", "texturemiddle")):
                if s[k] != "-":
                    d[u] = s[k]
            self.sides.append(d)
        self.sectors = []
        # Doom draws flats on the world's 64 grid: moved by an offset off that grid, every flat of the piece would be
        # drawn shifted (a teleporter's pad split in four, a ceiling light cut). So each sector of id's is panned back by
        # the offset (a flat is read at x + x panning, -y + y panning), and lies as at id's coordinates. On the grid:
        # no field (the map as it was). (Sectors the piece makes itself, cut()'s recesses, are not id's: not panned.)
        pan = {k: float(v) for k, v in (("xpanningfloor", -dx % 64), ("ypanningfloor", dy % 64),
                                         ("xpanningceiling", -dx % 64), ("ypanningceiling", dy % 64)) if v}
        for s in sectors:
            d = dict(heightfloor=s["floor"], heightceiling=s["ceil"], texturefloor=s["ftex"], textureceiling=s["ctex"],
                     lightlevel=s["light"], **pan)
            sp = xl.sector(s["special"])
            if sp:
                d["special"] = sp
            if s["tag"]:
                d["id"] = self.tag(s["tag"])
            d["user_doom"] = 1            # classic.zs gives it SECF_FLOORDROP, as GZDoom does to a Doom-format map's
            d["user_piece"] = number
            if self.music:
                d["user_music"] = self.music
            self.sectors.append(d)
        self.lines = []
        for i, l in enumerate(lines):
            d = dict(v1=l["v1"], v2=l["v2"], sidefront=l["front"])
            if l["back"] != 0xFFFF:
                d["sideback"] = l["back"]
            fl = l["flags"]
            if fl & 0x800:                       # xlat's "lineflag 11": garbage in the high bits
                fl &= 0x1FF
            for b, n in enumerate(LINEFLAGS):
                if n and fl & (1 << b):
                    d[n] = True
            if l["tag"]:
                d["id"] = self.tag(l["tag"])     # as GZDoom gives a Doom-format line its tag as its id
            if l["special"]:
                tr = xl.lines.get(l["special"])
                if not tr or tr[1] not in SPECIALS:
                    self.untranslated[l["special"]] = self.untranslated.get(l["special"], 0) + 1
                else:
                    flags, name, args = tr
                    sp = SPECIALS[name]
                    if sp in EXITS and exits == "off":
                        self.exits.append((i, sp))
                    else:
                        d["special"] = sp
                        for k, a in enumerate(args):
                            v = self.tag(l["tag"]) if a in ("tag", "lineid") else a
                            if v:
                                d[f"arg{k}"] = v
                        d[SPAC[(flags >> 1) & 7]] = True
                        if (flags >> 1) & 7 == 3:
                            d["missilecross"] = True     # GZDoom gives a Doom gunshot line SPAC_Impact | SPAC_PCross
                        if flags & 1:
                            d["repeatspecial"] = True
                        if flags & 16 and not (fl & 0x20 and (flags >> 1) & 7 == 1):     # (GZDoom: no monster uses a secret line)
                            d["monsteractivate"] = True
                        if flags & 32:
                            d["firstsideonly"] = True
            if l["tag"] and "special" not in d:
                d["arg0"] = self.tag(l["tag"])     # as GZDoom keeps the tag of a line without a special
            self.lines.append(d)
        self.things = []                # thing i is Doom's thing i (None: taken out), for edits by index
        self.notes = []                 # what trim() and the edits did, for the build's summary
        self.seams = []                 # lines sewn to Ajar's own map by textmap(): seam()
        for t in things:
            if t["type"] in (2, 3, 4, 11) or (t["type"] == 1 and not start):
                self.things.append(None)
                continue
            f = t["flags"]
            d = dict(x=float(t["x"] + dx), y=float(t["y"] + dy), type=t["type"], angle=t["angle"])
            for bit, names in ((1, ("skill1", "skill2")), (2, ("skill3",)), (4, ("skill4", "skill5"))):
                if f & bit:
                    for n in names:
                        d[n] = True
            if f & 8:
                d["ambush"] = True
            d["single"] = not f & 16
            d["coop"] = not f & 64
            d["dm"] = not f & 32
            d["class1"] = d["class2"] = d["class3"] = True     # as GZDoom marks a Doom-format thing
            if f & 128:
                d["friend"] = True
            self.things.append(d)

    def tag(self, t):
        return t if not t or t in self.keep else self.number * TAG_BASE + t

    def bounds(self):
        xs = [v[0] for v in self.verts if v is not None]
        ys = [v[1] for v in self.verts if v is not None]
        return min(xs), min(ys), max(xs), max(ys)

    # --- what lies where --------------------------------------------------------------------------
    def side_sector(self, line, k):
        s = self.lines[line].get("sidefront" if k == 0 else "sideback")
        return None if s is None else self.sides[s]["sector"]

    def sector_at(self, p):
        """The sector p is in (by the nearest line a ray to the east meets), or None in the void."""
        best, hit = None, None
        for i, l in enumerate(self.lines):
            if l is None:
                continue
            a, b = self.verts[l["v1"]], self.verts[l["v2"]]
            if (a[1] > p[1]) == (b[1] > p[1]):
                continue
            x = a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if x >= p[0] and (best is None or x < best):
                best, hit = x, (i, a, b)
        if hit is None:
            return None
        i, a, b = hit
        # p is on the line's right (its front) if the cross product is negative
        right = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]) < 0
        return self.side_sector(i, 0 if right else 1)

    # --- changes, made in code at build time: indices and coordinates are the map's own (as id made it) --
    # Edits come first, then trim(), then Ajar's cuts: nothing is renumbered until textmap() writes the level
    # (what trim() takes out becomes None), so an index means the same thing all along.
    def set_sector(self, i, **fields):
        """A sector's heightfloor, heightceiling, lightlevel, texturefloor, textureceiling, id (a tag: use
        self.tag(n)), special ..."""
        self.sectors[i].update(fields)
        self.notes.append(f"sector {i}: {fields}")

    def set_side(self, line, front=True, **fields):
        """A line's side: texturetop, texturemiddle, texturebottom, offsetx, offsety. (A side id's map
        shares between lines changes on all of them.)"""
        self.sides[self.lines[line]["sidefront" if front else "sideback"]].update(fields)
        self.notes.append(f"line {line} {'front' if front else 'back'}: {fields}")

    ACTIVATION = ("playercross", "playeruse", "monstercross", "impact", "missilecross", "repeatspecial",
                  "monsteractivate", "firstsideonly")

    def set_line(self, i, special=None, *args, on="playeruse", repeat=False):
        """A line's special, by name (SPECIALS), its arguments and how it is set off; None takes it away."""
        l = self.lines[i]
        for k in [k for k in l if k == "special" or k.startswith("arg") or k in self.ACTIVATION]:
            del l[k]
        if special:
            l["special"] = SPECIALS[special]
            for k, a in enumerate(args):
                if a:
                    l[f"arg{k}"] = a
            l[on] = True
            if repeat:
                l["repeatspecial"] = True
        self.notes.append(f"line {i}: {special or 'no special'}{tuple(args) if args else ''}")

    def move_thing(self, i, x, y, angle=None):
        self.things[i].update(x=float(x + self.dx), y=float(y + self.dy), **({"angle": angle} if angle is not None else {}))
        self.notes.append(f"thing {i} moved to ({x}, {y})")

    def remove_thing(self, i):
        self.notes.append(f"thing {i} (type {self.things[i]['type']}) taken out")
        self.things[i] = None

    def add_thing(self, type, x, y, angle=0, **fields):
        d = dict(x=float(x + self.dx), y=float(y + self.dy), type=type, angle=angle, skill1=True, skill2=True,
                 skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True, **fields)
        self.things.append(d)
        self.notes.append(f"thing {len(self.things) - 1} (type {type}) added at ({x}, {y})")
        return len(self.things) - 1

    DOORS = (10, 11, 12, 13, 249)        # Door_Close, _Open, _Raise, _LockedRaise, _CloseWaitOpen: with no tag
                                         # they move the line's back sector

    def trim(self, box=None, sectors=None, wall=None):
        """Only part of the map: the sectors given, or those wholly in `box` (x1, y1, x2, y2, the map's own
        coordinates). A two-sided line between a kept sector and one that goes becomes a one-sided wall
        facing the kept one (turned round if need be), with `wall` for its texture or else the kept side's
        upper or lower texture, or else that of a wall of the same sector; a door special on it that moves
        its (now gone) back sector is taken off. Lines, sides, vertices and things of what goes are taken
        out (None); a thing goes by the sector it stands in."""
        by_sector = {}
        for i, l in enumerate(self.lines):
            if l is None:
                continue
            for k in ("sidefront", "sideback"):
                if k in l:
                    by_sector.setdefault(self.sides[l[k]]["sector"], []).append(i)
        if sectors is None:
            x1, y1, x2, y2 = box[0] + self.dx, box[1] + self.dy, box[2] + self.dx, box[3] + self.dy
            keep = {sec for sec, ls in by_sector.items()
                    if all(x1 <= self.verts[self.lines[i][k]][0] <= x2 and y1 <= self.verts[self.lines[i][k]][1] <= y2
                           for i in ls for k in ("v1", "v2"))}
        else:
            keep = set(sectors)
        things = 0
        for i, t in enumerate(self.things):          # (while the map is whole)
            if t is not None and self.sector_at((t["x"], t["y"])) not in keep:
                self.things[i] = None
                things += 1

        def plain_wall(sec):
            for i in by_sector.get(sec, []):
                l = self.lines[i]
                if l is not None and "sideback" not in l and self.sides[l["sidefront"]].get("texturemiddle"):
                    return self.sides[l["sidefront"]]["texturemiddle"]
            return "STARTAN2"

        walled, gone, taken = [], 0, []
        for i, l in enumerate(self.lines):
            if l is None:
                continue
            f = self.sides[l["sidefront"]]["sector"]
            b = self.sides[l["sideback"]]["sector"] if "sideback" in l else None
            if f in keep and (b is None or b in keep):
                continue
            if f not in keep and b not in keep:
                self.lines[i] = None
                gone += 1
                continue
            if f not in keep:                          # the kept sector is behind: turn the line round
                l["v1"], l["v2"] = l["v2"], l["v1"]
                l["sidefront"] = l["sideback"]
            del l["sideback"]
            l.pop("twosided", None)
            l["blocking"] = True
            sd = dict(self.sides[l["sidefront"]])
            sd["texturemiddle"] = wall or sd.get("texturetop") or sd.get("texturebottom") or plain_wall(self.sides[l["sidefront"]]["sector"])
            sd.pop("texturetop", None)
            sd.pop("texturebottom", None)
            self.sides.append(sd)                      # a side of its own (id's maps share some)
            l["sidefront"] = len(self.sides) - 1
            if l.get("special") in self.DOORS and not l.get("arg0"):
                taken.append((i, l["special"]))
                for k in [k for k in l if k == "special" or k.startswith("arg") or k in self.ACTIVATION]:
                    del l[k]
            walled.append(i)
        for i in range(len(self.sectors)):
            if i not in keep:
                self.sectors[i] = None
        used_s, used_v = set(), set()
        for l in self.lines:
            if l is not None:
                used_v |= {l["v1"], l["v2"]}
                used_s |= {l[k] for k in ("sidefront", "sideback") if k in l}
        self.sides = [sd if i in used_s else None for i, sd in enumerate(self.sides)]
        self.verts = [v if i in used_v else None for i, v in enumerate(self.verts)]
        self.walled = walled
        self.notes.append(f"trimmed to {len(keep)} of {len(self.sectors)} sectors: {len(walled)} lines made walls, "
                          f"{gone} lines and {things} things taken out, door specials taken off lines {[i for i, _ in taken]}")
        for i in walled:
            self.lines[i]["user_cut"] = 1              # (classic.zs's test finds them so)
        return keep

    # --- Ajar's additions -------------------------------------------------------------------------
    def cut(self, line, at, line_id, target, *, far_colour=None, width=64, height=None, mouth_id=0, stub=None, **recess):
        """Cut a frame (or with `far_colour` that door's far side) into the one-sided wall `line`:
        its mouth runs from `at` units along the line (from its first vertex) for 64 (`width`),
        and ajarmap.recess's recess and stub lie behind it, in the void. Refuses a wall
        that is two-sided, not straight along x or y, too short, too low, or with
        anything but void behind it. Returns the recess's mouth (m1, m2) and `out`.
        `height`: the recess that high (ajarmap.recess; the room must be as high); `mouth_id`: the mouth line's id
        (a way out's HOME_MOUTH); `stub`: its stub that deep (ajarmap.recess); `recess`: more of ajarmap.recess's arguments (arch, trim, home, only)."""
        m1, m2, out, floor = self.cut_place(line, at, width, height, stub)
        l = self.lines[line]
        a, b = self.verts[l["v1"]], self.verts[l["v2"]]
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        # the recess as ajarmap makes it, in a map of its own, then sewn in
        m = Map()
        ajarmap.recess(m, m1, m2, out, floor, line_id, target, far_colour=far_colour, height=height, stub=stub, **recess)
        got = self._sew_recess(m, line, l, at, width, length, m1, m2, out)
        if mouth_id:
            k = next(i for i, o in enumerate(self.lines) if o is not None and {tuple(self.verts[o["v1"]]), tuple(self.verts[o["v2"]])} == {tuple(m1), tuple(m2)})
            self.lines[k]["id"] = mouth_id
        return got

    def breach(self, line, at, other, width=128, *, ceil, wall, ftex, ctex, light=None):
        """A way on foot through two walls of the map that stand back to back with void between (MAP27's breach: the
        south hall's north wall and the central hall's south wall, 64 apart): an opening `width` wide from `at` units
        along `line` (from its first vertex), straight across to the wall `other`, and a sector of its own between them
        (floor the higher of the two rooms' floors, ceiling `ceil`, `wall` on its two side walls, `ftex`, `ctex`,
        `light`: else the darker room's). Each wall is split at the opening; its middle piece becomes a two-sided line
        with the wall's texture above the opening (pegged to the ceiling, as the wall's own is). Refuses a wall that is
        two-sided or not straight along x or y, walls that are not parallel and back to back, an opening that does not
        lie within both, a sector lower than 96, and anything but void between. Returns the new sector's index."""
        l1, l2 = self.lines[line], self.lines[other]
        if l1 is None or l2 is None or "sideback" in l1 or "sideback" in l2:
            raise ValueError(f"{self.name} lines {line}, {other}: not two one-sided walls")
        a1, b1 = self.verts[l1["v1"]], self.verts[l1["v2"]]
        a2, b2 = self.verts[l2["v1"]], self.verts[l2["v2"]]
        n1, n2 = math.hypot(b1[0] - a1[0], b1[1] - a1[1]), math.hypot(b2[0] - a2[0], b2[1] - a2[1])
        d1, d2 = ((b1[0] - a1[0]) / n1, (b1[1] - a1[1]) / n1), ((b2[0] - a2[0]) / n2, (b2[1] - a2[1]) / n2)
        if (a1[0] != b1[0] and a1[1] != b1[1]) or abs(d1[0] + d2[0]) > 1e-9 or abs(d1[1] + d2[1]) > 1e-9:
            raise ValueError(f"{self.name} lines {line}, {other}: not straight along x or y, or not facing away from each other")
        back = (-d1[1], d1[0])                  # behind the line (its front, the room, is on its right: (d1[1], -d1[0]))
        gap = (a2[0] - a1[0]) * back[0] + (a2[1] - a1[1]) * back[1]
        if gap <= 0:
            raise ValueError(f"{self.name} line {other} is not behind line {line}")
        m1 = (a1[0] + d1[0] * at, a1[1] + d1[1] * at)
        m2 = (a1[0] + d1[0] * (at + width), a1[1] + d1[1] * (at + width))
        p1 = (m1[0] + back[0] * gap, m1[1] + back[1] * gap)
        p2 = (m2[0] + back[0] * gap, m2[1] + back[1] * gap)
        at2 = (p2[0] - a2[0]) * d2[0] + (p2[1] - a2[1]) * d2[1]
        at2 = int(round(at2)) if abs(at2 - round(at2)) < 1e-6 else at2      # (UDMF's offsetx is a whole number)
        if at < 0 or at + width > n1 or at2 < 0 or at2 + width > n2:
            raise ValueError(f"{self.name} lines {line}, {other}: no room for {width} at {at} ({at2} along {other})")
        xs, ys = [m1[0], m2[0], p1[0], p2[0]], [m1[1], m2[1], p1[1], p2[1]]
        box = (min(xs), min(ys), max(xs), max(ys))
        hit = []
        for i, o in enumerate(self.lines):
            if i in (line, other) or o is None:
                continue
            seg = _clip(self.verts[o["v1"]], self.verts[o["v2"]], box)
            if seg:
                hit.append(i)
        mid = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
        if hit or self.sector_at(mid) is not None:
            raise ValueError(f"{self.name} lines {line}, {other}: between them is not void (lines {hit[:5]}, sector {self.sector_at(mid)})")
        r1, r2 = self.sectors[self.side_sector(line, 0)], self.sectors[self.side_sector(other, 0)]
        floor = max(r1["heightfloor"], r2["heightfloor"])
        if ceil - floor < 96 or ceil > min(r1["heightceiling"], r2["heightceiling"]):
            raise ValueError(f"{self.name}: a breach from {floor} to {ceil} (the rooms' ceilings {r1['heightceiling']}, {r2['heightceiling']})")
        sec = len(self.sectors)
        self.sectors.append(dict(heightfloor=floor, heightceiling=ceil, texturefloor=ftex, textureceiling=ctex,
                                 lightlevel=light if light is not None else min(r1["lightlevel"], r2["lightlevel"]),
                                 user_piece=self.number, **({"user_music": self.music} if self.music else {})))
        self._open(line, at, width, m1, m2, sec)
        self._open(other, at2, width, p2, p1, sec)
        # the two side walls, their fronts toward the breach's middle
        for a, b in ((m1, p1), (p2, m2)):
            if (b[0] - a[0]) * (mid[1] - a[1]) - (b[1] - a[1]) * (mid[0] - a[0]) > 0:
                a, b = b, a
            self.sides.append(dict(sector=sec, texturemiddle=wall))
            self.lines.append(dict(v1=self.vertex(a), v2=self.vertex(b), sidefront=len(self.sides) - 1, blocking=True))
        self.notes.append(f"a breach {width} wide from line {line} (at {at}) to line {other} (at {at2:g}): sector {sec}, "
                          f"{floor} to {ceil}")
        return sec

    def _open(self, line, at, width, m1, m2, sec):
        """The one-sided wall `line` split at an opening from m1 to m2 (`at` along it, `width` wide): its middle piece
        two-sided, the wall's own side in front (its texture above, pegged to the ceiling), sector `sec` behind."""
        l = self.lines[line]
        fside = self.sides[l["sidefront"]]
        wall = fside.get("texturemiddle", "-")
        length = math.hypot(self.verts[l["v2"]][0] - self.verts[l["v1"]][0], self.verts[l["v2"]][1] - self.verts[l["v1"]][1])
        i1, i2 = self.vertex(m1), self.vertex(m2)
        # (wall left on both sides of the opening: the wall's own side stays on its first piece, so that no side goes
        # unused, which GZDoom does not take in a UDMF map)
        assert 0 < at and at + width < length - 1e-6, (self.name, line, at, width, length)
        mside = dict(fside, offsetx=fside.get("offsetx", 0) + at, texturetop=wall)
        mside.pop("texturemiddle", None)
        self.sides.append(mside)
        self.sides.append(dict(sector=sec))
        md = dict((k, v) for k, v in l.items() if k not in ("blocking", "dontpegbottom", "special", "id") and not k.startswith("arg"))
        md.update(v1=i1, v2=i2, sidefront=len(self.sides) - 2, sideback=len(self.sides) - 1, twosided=True, dontpegtop=True)
        self.sides.append(dict(fside, offsetx=fside.get("offsetx", 0) + at + width))
        rest = dict(l, v1=i2, sidefront=len(self.sides) - 1)
        self.lines[line] = dict(l, v2=i1)        # the wall's own index stays on its first piece
        self.lines += [md, rest]

    def split(self, line, *ats):
        """A one-sided wall cut into pieces at `ats` (units along it from its first vertex), each piece a line
        with a side of its own; the first keeps the index. Returns the pieces' indices, in order (so that a seam
        or a frame can take one piece of a long wall)."""
        l = self.lines[line]
        a, b = self.verts[l["v1"]], self.verts[l["v2"]]
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        d = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
        ats = sorted(ats)
        assert "sideback" not in l and all(0 < t < n for t in ats), (self.name, line, ats, n)
        vs = [l["v1"]] + [self.vertex((a[0] + d[0] * t, a[1] + d[1] * t)) for t in ats] + [l["v2"]]
        side = self.sides[l["sidefront"]]
        out = []
        for k in range(len(vs) - 1):
            off = 0 if k == 0 else ats[k - 1]
            if k == 0:
                l["v2"] = vs[1]
                out.append(line)
            else:
                self.sides.append(dict(side, offsetx=side.get("offsetx", 0) + off))
                self.lines.append(dict(l, v1=vs[k], v2=vs[k + 1], sidefront=len(self.sides) - 1))
                out.append(len(self.lines) - 1)
        self.notes.append(f"line {line} split at {ats}: {out}")
        return out

    def cut_place(self, line, at, width=64, height=None, stub=None):
        """cut()'s checks alone (nothing changed): the mouth (m1, m2), `out` and the floor, or ValueError."""
        l = self.lines[line]
        if "sideback" in l:
            raise ValueError(f"{self.name} line {line} is two-sided")
        a, b = self.verts[l["v1"]], self.verts[l["v2"]]
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        if a[0] != b[0] and a[1] != b[1]:
            raise ValueError(f"{self.name} line {line} does not run along x or y")
        if at < 0 or at + width > length:
            raise ValueError(f"{self.name} line {line} is {length:.0f} long: no room for 64 at {at}")
        d = ((b[0] - a[0]) / length, (b[1] - a[1]) / length)
        out = (-d[1], d[0])                     # the front (the room) is on the line's right
        m1 = (a[0] + d[0] * at, a[1] + d[1] * at)
        m2 = (a[0] + d[0] * (at + width), a[1] + d[1] * (at + width))
        sec = self.sectors[self.sides[l["sidefront"]]["sector"]]
        floor, ceil = sec["heightfloor"], sec["heightceiling"]
        if ceil - floor < (height or ajarmap.DOOR_H):
            raise ValueError(f"{self.name} line {line}: the room is {ceil - floor} high, a door needs {height or ajarmap.DOOR_H}")
        deep = ajarmap.DEPTH + (stub or ajarmap.STUB)
        far1 = (m1[0] + out[0] * deep, m1[1] + out[1] * deep)
        far2 = (m2[0] + out[0] * deep, m2[1] + out[1] * deep)
        xs, ys = [m1[0], m2[0], far1[0], far2[0]], [m1[1], m2[1], far1[1], far2[1]]
        box = (min(xs), min(ys), max(xs), max(ys))
        # nothing but the wall itself may touch the recess's box, edges included, except at the
        # mouth's two ends (the walls that meet this one there); and the box is in no sector
        hit = []
        for i, o in enumerate(self.lines):
            if i == line or o is None:
                continue
            seg = _clip(self.verts[o["v1"]], self.verts[o["v2"]], box)
            if seg and not (_same(seg[0], seg[1]) and (_same(seg[0], m1) or _same(seg[0], m2))):
                hit.append(i)
        mid = ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
        if hit or self.sector_at(mid) is not None:
            raise ValueError(f"{self.name} line {line}: behind it is not void (lines {hit[:5]}, sector {self.sector_at(mid)})")
        return m1, m2, out, floor

    def _sew_recess(self, m, line, l, at, width, length, m1, m2, out):
        verts, lines, sides, sectors, things = m.parts()
        secbase = len(self.sectors)
        vmap = {i: self.vertex(v) for i, v in enumerate(verts)}
        # its lines and sides but the mouth's own: the wall's middle piece stands in for that line (GZDoom
        # loses its way in a UDMF map with a sidedef no line uses)
        mouth = next(ld for ld in lines if {verts[ld["v1"]], verts[ld["v2"]]} == {m1, m2})
        dropped = {mouth.get("sidefront"), mouth.get("sideback")}
        smap = {}
        for i, sd in enumerate(sides):
            if i not in dropped:
                smap[i] = len(self.sides)
                self.sides.append(dict(sd, sector=sd["sector"] + secbase))
        for ld in lines:
            if ld is not mouth:
                nd = dict(ld, v1=vmap[ld["v1"]], v2=vmap[ld["v2"]])
                for k in ("sidefront", "sideback"):
                    if k in nd:
                        nd[k] = smap[nd[k]]
                self.lines.append(nd)
        for s in sectors:
            self.sectors.append(dict(s, user_piece=self.number, **({"user_music": self.music} if self.music else {})))
        for t in things:
            self.things.append(t)
        # the wall: split at the mouth; the middle piece is the mouth, two-sided, with the wall's
        # texture above the recess (pegged to the ceiling, as the wall's own is)
        fside = self.sides[l["sidefront"]]
        wall = fside.get("texturemiddle", "-")
        i1, i2 = self.vertex(m1), self.vertex(m2)
        first, last = dict(l), dict(l)
        pieces = []
        if at > 0:
            pieces.append(dict(first, v2=i1))
        mside = dict(fside, offsetx=fside.get("offsetx", 0) + at, texturetop=wall)
        mside.pop("texturemiddle", None)
        if at > 0:
            self.sides.append(mside)
            front = len(self.sides) - 1
        else:                                   # the wall's own side becomes the mouth's: no side left unused
            front = l["sidefront"]
            self.sides[front] = mside
        self.sides.append(dict(sector=secbase))        # the recess (ajarmap.recess's first sector)
        md = dict((k, v) for k, v in l.items() if k not in ("blocking", "dontpegbottom", "special", "id") and not k.startswith("arg"))
        md.update(v1=i1, v2=i2, sidefront=front, sideback=len(self.sides) - 1, twosided=True, dontpegtop=True)
        for k, v in mouth.items():
            if k in ("special", "playeruse", "repeatspecial") or k.startswith("arg"):
                md[k] = v
        pieces.append(md)
        if at + width < length:
            self.sides.append(dict(fside, offsetx=fside.get("offsetx", 0) + at + width))
            pieces.append(dict(last, v1=i2, sidefront=len(self.sides) - 1))
        self.lines[line] = pieces[0]            # the wall's own index stays on its first piece
        self.lines += pieces[1:]
        return m1, m2, out

    def seam(self, line, a, b):
        """A way on foot from one of the map's one-sided walls into Ajar's own map (the Doom piece lab):
        textmap() sews `line` to the edge of the own map's sector that runs between the same two points, so
        that the two are one two-sided line with id's sector in front and Ajar's behind, and the own map's
        vertices there become the piece's. `a`, `b` are the wall's ends as the own map is drawn to them (a
        guard, like the checksum): its first vertex and its second, in the level's coordinates. The wall's
        texture goes on above and below the opening (pegged to the ceiling, as the wall's own is). Refuses a
        two-sided line or one whose ends are not a, b; textmap() refuses a seam the own map has no edge for."""
        l = self.lines[line]
        if l is None or "sideback" in l:
            raise ValueError(f"{self.name} line {line} is not a one-sided wall")
        ends = (self.verts[l["v1"]], self.verts[l["v2"]])
        if not (_same(ends[0], a) and _same(ends[1], b)):
            raise ValueError(f"{self.name} line {line} runs {ends}, not {(a, b)} as the own map has it")
        sd = self.sides[l["sidefront"]]
        if sum(1 for o in self.lines if o is not None and l["sidefront"] in (o.get("sidefront"), o.get("sideback"))) > 1:
            self.sides.append(dict(sd))                # a side of its own (id's maps share some); the old one stays used
            l["sidefront"] = len(self.sides) - 1
            sd = self.sides[-1]
        wall = sd.pop("texturemiddle", None) or "-"
        sd.update(texturetop=wall, texturebottom=wall)
        l.pop("blocking", None)
        l.update(twosided=True, dontpegtop=True, user_seam=1)
        self.seams.append(line)
        self.notes.append(f"line {line} a seam on foot into Ajar's map")

    def gate(self, line, line_id, target):
        """One of the map's own Doom doors made a frame, as the Doom door lab does it while
        MAP22 loads (doomlab.zs, AjarDoomLabPost), here at build time: the door's face `line`
        gets the id `line_id` (4001..4049: a "gate", which stays a Doom door) and
        Line_SetPortal to `target`; its own special is kept in an AjarDoomNote thing
        (args: the line's index in the level, set by textmap(); its special and arguments 1
        to 3), which AjarDoomLab.WorldLoaded puts back; an AjarFrame stands 8 in front.
        (A key door's lock is its argument 3, kept with the rest: doomlab.zs's keyed gate.)"""
        l = self.lines[line]
        a, b = self.verts[l["v1"]], self.verts[l["v2"]]
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        if "sideback" not in l or not l.get("special"):
            raise ValueError(f"{self.name} line {line} is not a Doom door's face")
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        self.things.append(dict(x=float(mid[0]), y=float(mid[1]), type=NOTE_T, id=line_id, arg0=line,
                                arg1=l["special"], arg2=l.get("arg1", 0), arg3=l.get("arg2", 0), arg4=l.get("arg3", 0),
                                skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True))
        p = (mid[0] + (b[1] - a[1]) / n * 8, mid[1] - (b[0] - a[0]) / n * 8)
        self.things.append(dict(x=float(p[0]), y=float(p[1]), type=ajarmap.FRAME_T, id=line_id, arg0=line_id,
                                skill1=True, skill2=True, skill3=True, skill4=True, skill5=True, single=True, coop=True, dm=True))
        for k in ("arg0", "arg1", "arg2", "arg3", "arg4"):
            l.pop(k, None)
        l.update(id=line_id, special=156, arg0=target, arg1=line_id, arg2=1, arg3=1)
        return a, b

    def lift(self, line, a, b, tag, *, face="PLAT1", speed=32, delay=105):
        """A Doom lift: the sector behind the two-sided line `line` (its back, the higher floor) goes down by USE
        of the line's front, again and again (to the lowest floor beside it, `delay` tics there, up again: Doom's
        lift, linedef type 62, as GZDoom's table makes it, Plat_DownWaitUpStayLip with a lip of 0; ZDoom's own
        Plat_DownWaitUpStay stops 8 above the floor, and left a step of 8 here). The sector gets the piece's tag `tag` (self.tag(tag)). The front's lower part, the
        lift's face, wears `face`, pegged to the lift's top so that it rides with it. Every other line round the
        sector whose far floor is above the lowest gets a lower texture on the lift's side (its upper one, or a
        wall of the sector), pegged to the ceiling as the walls beside it are, so that nothing is bare while the
        lift is down; a seam's lower part is seam()'s (call this after seam()). The lowest floor is found among the
        piece's own sectors: a seam's other side, Ajar's, must not be lower than it. `a`, `b`: the line's ends,
        its first vertex and its second, in the level's coordinates (a guard, as in seam()). Refuses a one-sided
        line, one whose ends are not a, b, one whose back is not the higher floor, or a sector with a tag of its
        own."""
        l = self.lines[line]
        if l is None or "sideback" not in l:
            raise ValueError(f"{self.name} line {line} is not a two-sided line")
        ends = (self.verts[l["v1"]], self.verts[l["v2"]])
        if not (_same(ends[0], a) and _same(ends[1], b)):
            raise ValueError(f"{self.name} line {line} runs {ends}, not {(a, b)}")
        lo, hi = self.side_sector(line, 0), self.side_sector(line, 1)
        sec = self.sectors[hi]
        if self.sectors[lo]["heightfloor"] >= sec["heightfloor"]:
            raise ValueError(f"{self.name} line {line}: its back (sector {hi}) is not the higher floor")
        if sec.get("id"):
            raise ValueError(f"{self.name} sector {hi} has a tag already ({sec['id']})")
        sec["id"] = self.tag(tag)
        round_ = [i for i, o in enumerate(self.lines) if o is not None and hi in (self.side_sector(i, 0), self.side_sector(i, 1))]
        low = min(self.sectors[s]["heightfloor"] for i in round_ for s in (self.side_sector(i, 0), self.side_sector(i, 1))
                  if s is not None and s != hi)
        plain = next((self.sides[self.lines[i]["sidefront"]]["texturemiddle"] for i in round_
                      if "sideback" not in self.lines[i] and i not in self.seams
                      and self.sides[self.lines[i]["sidefront"]].get("texturemiddle")), "STARTAN2")

        def own_side(i, k):                     # line i's side k, a side of its own (id's maps share some)
            o = self.lines[i]
            if sum(1 for p in self.lines if p is not None and o[k] in (p.get("sidefront"), p.get("sideback"))) > 1:
                self.sides.append(dict(self.sides[o[k]]))
                o[k] = len(self.sides) - 1
            return self.sides[o[k]]

        own_side(line, "sidefront")["texturebottom"] = face
        l.pop("dontpegbottom", None)
        for k in [k for k in l if k == "special" or k.startswith("arg") or k in self.ACTIVATION]:
            del l[k]
        l.update(special=SPECIALS["Plat_DownWaitUpStayLip"], arg0=self.tag(tag), arg1=speed, arg2=delay, playeruse=True,
                 repeatspecial=True)        # (arg3, the lip, 0)
        walls = []
        for i in round_:
            o = self.lines[i]
            if i == line or ("sideback" not in o and i not in self.seams):
                continue                        # the face; a one-sided wall (its middle reaches the floor)
            k = "sidefront" if self.side_sector(i, 0) == hi else "sideback"
            far = self.side_sector(i, 1 if k == "sidefront" else 0)
            if far is not None and self.sectors[far]["heightfloor"] <= low:
                continue
            sd = own_side(i, k)
            sd.setdefault("texturebottom", sd.get("texturetop") or plain)
            o["dontpegbottom"] = True
            walls.append(i)
        self.notes.append(f"line {line} a lift's face ({face}): sector {hi} (tag {self.tag(tag)}) down to {low} by USE, "
                          f"Plat_DownWaitUpStayLip {speed} {delay} 0; lower walls on lines {walls}")

    def pad(self, sec, box, like, line, ring=4, ids=(None, None)):
        """A teleporter's pad of id's kind in the middle of sector `sec` (MAP27's lava pits in The Chasm: a fall there
        costs the walk and no more): the square `box` (x1, y1, x2, y2, the map's own coordinates) a sector like id's
        pad `like` (its floor, flats, light), its four edges line `line`'s special and activation (a teleport: the
        caller sets its arguments), their fronts outward; round it a ring `ring` wide, a sector like `sec` (its floor,
        flat, special) with no tag, so that a special that raises `sec` to its next higher floor finds what id's map
        had (the pad is no neighbour of `sec`). `ids`: the ring's and the pad's sector ids (the map's script finds them
        by these). Refuses a box that is not wholly in `sec` with no line in or about it. Returns the four edge lines'
        indices.
        The pad's floor is panned so that its flat lies whole on the box, as id's pad `like` lies on Doom's 64 grid (a
        flat is read at x + x panning, -y + y panning: the flat's corner at the box's west edge and north edge); a box
        off the grid otherwise shows id's teleporter flat cut in four (MAP27's pads until 2026-12-08). Refuses a `like`
        that is not 64 square on the grid itself."""
        x1, y1, x2, y2 = box[0] + self.dx, box[1] + self.dy, box[2] + self.dx, box[3] + self.dy
        lx = [self.verts[o[v]] for o in self.lines if o is not None
              for k in ("sidefront", "sideback") if k in o and self.sides[o[k]]["sector"] == like for v in ("v1", "v2")]
        lb = (min(v[0] for v in lx) - self.dx, min(v[1] for v in lx) - self.dy, max(v[0] for v in lx) - self.dx,
              max(v[1] for v in lx) - self.dy)
        if lb[0] % 64 or lb[1] % 64 or lb[2] - lb[0] != 64 or lb[3] - lb[1] != 64:
            raise ValueError(f"{self.name}: the model pad {like} at {lb} is not 64 square on the grid")
        if x2 - x1 != 64 or y2 - y1 != 64:
            raise ValueError(f"{self.name}: a pad at {box} is not 64 square")
        outer = (x1 - ring, y1 - ring, x2 + ring, y2 + ring)
        for i, o in enumerate(self.lines):
            if o is not None and _clip(self.verts[o["v1"]], self.verts[o["v2"]], (outer[0] - 1, outer[1] - 1, outer[2] + 1, outer[3] + 1)):
                raise ValueError(f"{self.name}: a pad at {box} meets line {i}")
        if self.sector_at(((x1 + x2) / 2, (y1 + y2) / 2)) != sec:
            raise ValueError(f"{self.name}: a pad at {box} is not in sector {sec}")
        rs = len(self.sectors)
        self.sectors.append({k: v for k, v in self.sectors[sec].items() if k not in ("id", "moreids")})
        ps = len(self.sectors)
        self.sectors.append({k: v for k, v in self.sectors[like].items() if k not in ("id", "moreids", "xpanningfloor",
                                                                                         "ypanningfloor")})
        self.sectors[ps].update({k: float(v) for k, v in (("xpanningfloor", -x1 % 64), ("ypanningfloor", y1 % 64)) if v})
        for k, i in zip((rs, ps), ids):
            if i:
                self.sectors[k]["id"] = i
        model = self.lines[line]
        fs, bs = self.sides[model["sidefront"]], self.sides[model["sideback"]]
        out = []
        for (a1, b1, a2, b2), front, back, inner in ((outer, sec, rs, False), ((x1, y1, x2, y2), rs, ps, True)):
            corners = [(a1, b1), (a2, b1), (a2, b2), (a1, b2)]       # anticlockwise: the right of each edge is outward
            for k in range(4):
                self.sides.append(dict(fs, sector=front) if inner else dict(sector=front))
                self.sides.append(dict(bs, sector=back) if inner else dict(sector=back))
                d = dict(v1=self.vertex(corners[k]), v2=self.vertex(corners[(k + 1) % 4]), sidefront=len(self.sides) - 2,
                         sideback=len(self.sides) - 1, twosided=True)
                if inner:
                    d.update({k2: v for k2, v in model.items() if k2 == "special" or k2.startswith("arg") or k2 in self.ACTIVATION})
                    out.append(len(self.lines))
                self.lines.append(d)
        pan = (self.sectors[ps].get("xpanningfloor", 0), self.sectors[ps].get("ypanningfloor", 0))
        self.notes.append(f"a pad in sector {sec} at {box} (sectors {rs}, {ps}, its floor panned {pan}; lines {out})")
        return out

    def vertex(self, v):
        for i, w in enumerate(self.verts):
            if w is not None and abs(w[0] - v[0]) < 1e-6 and abs(w[1] - v[1]) < 1e-6:
                return i
        self.verts.append(v)
        return len(self.verts) - 1


def _same(p, q):
    return abs(p[0] - q[0]) < 1e-6 and abs(p[1] - q[1]) < 1e-6


def _clip(a, b, box):
    """The part of the segment a-b in the closed box, or None."""
    x1, y1, x2, y2 = box
    t0, t1 = 0.0, 1.0
    dx, dy = b[0] - a[0], b[1] - a[1]
    for p, q in ((-dx, a[0] - x1), (dx, x2 - a[0]), (-dy, a[1] - y1), (dy, y2 - a[1])):
        if p == 0:
            if q < 0:
                return None
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
    if t0 > t1 + 1e-9:
        return None
    return (a[0] + dx * t0, a[1] + dy * t0), (a[0] + dx * t1, a[1] + dy * t1)


# --- the joined level -----------------------------------------------------------------------------------
def textmap(pieces, own=None):
    """The level: the pieces in order, then Ajar's own map (a udmf.Map) after them."""
    def val(v):
        if isinstance(v, bool):
            return "true" if v else "false"
        if isinstance(v, str):
            return '"%s"' % v
        if isinstance(v, float):
            return repr(v) if v != int(v) else f"{v:.1f}"
        return str(v)

    def block(kind, d):
        return kind + "{" + "".join(f"{k}={val(v)};" for k, v in d.items()) + "}\n"

    verts, lines, sides, sectors, things = records(pieces, own)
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


def records(pieces, own=None):
    """The level's UDMF records, (vertices, linedefs, sidedefs, sectors, things): the pieces in order, then
    Ajar's own map, the seams sewn (textmap() writes them; `mapcheck` reads them)."""
    verts, lines, sides, sectors, things = [], [], [], [], []
    parts = [(p.verts, p.lines, p.sides, p.sectors, p.things) for p in pieces]
    if own is not None:
        parts.append(own.parts())
        stairside.level(*parts[-1][:4], getattr(own, "own_sides", ()))      # as udmf.Map.textmap() does
    def index(items, base):          # old index -> new, what is None (taken out by Piece.trim) left out
        out = {}
        for i, x in enumerate(items):
            if x is not None:
                out[i] = base + len(out)
        return out

    seams, own_v, own_l = [], None, None
    for k, (cv, cl, cs, csec, cth) in enumerate(parts):
        vi, si, seci, li = index(cv, len(verts)), index(cs, len(sides)), index(csec, len(sectors)), index(cl, len(lines))
        if k < len(pieces):
            seams += [(pieces[k], i, li[i]) for i in pieces[k].seams]
        else:
            own_v, own_l = len(verts), len(lines)
        verts += [v for v in cv if v is not None]
        for ld in cl:
            if ld is None:
                continue
            ld = dict(ld, v1=vi[ld["v1"]], v2=vi[ld["v2"]])
            for k in ("sidefront", "sideback"):
                if k in ld:
                    ld[k] = si[ld[k]]
            lines.append(ld)
        sides += [dict(sd, sector=seci[sd["sector"]]) for sd in cs if sd is not None]
        sectors += [d for d in csec if d is not None]
        things += [dict(t, arg0=li[t["arg0"]]) if t["type"] == NOTE_T else t for t in cth if t is not None]     # see Piece.gate
    if seams:
        if own_v is None:
            raise ValueError("a seam (Piece.seam) needs the level's own map")
        verts, lines = _sew(verts, lines, sides, seams, own_v, own_l)
    return verts, lines, sides, sectors, things


def _sew(verts, lines, sides, seams, own_v, own_l):
    """Piece.seam's ways on foot, in the whole level's records (own_v, own_l: where the own map's vertices
    and lines begin): each seam line of a piece takes as its back side the front side of the own map's
    one-sided line between the same two points (the other way round), whose middle texture goes above and
    below instead; that line goes, and so do the own map's vertices at the two points (its lines there
    take the piece's). Returns the new vertices and lines."""
    same = {}                                   # own vertex index -> the piece's
    gone = set()
    for p, i, g in seams:
        l = lines[g]
        a, b = l["v1"], l["v2"]
        match = [j for j in range(own_l, len(lines)) if "sideback" not in lines[j]
                 and _same(verts[lines[j]["v1"]], verts[b]) and _same(verts[lines[j]["v2"]], verts[a])]
        if len(match) != 1:
            raise ValueError(f"{p.name} line {i} (a seam, {verts[a]}-{verts[b]}): the own map has {len(match)} "
                             "one-sided edges there, not one")
        o = lines[match[0]]
        sd = sides[o["sidefront"]]
        wall = sd.pop("texturemiddle", None) or "-"
        sd.setdefault("texturetop", wall)
        sd.setdefault("texturebottom", wall)
        l["sideback"] = o["sidefront"]
        gone.add(match[0])
        for v in range(own_v, len(verts)):
            for w in (a, b):
                if _same(verts[v], verts[w]):
                    same[v] = w
    keep = [v for v in range(len(verts)) if v not in same]
    new = {v: k for k, v in enumerate(keep)}
    vmap = {v: new[same.get(v, v)] for v in range(len(verts))}
    out = []
    for j, ld in enumerate(lines):
        if j not in gone:
            out.append(dict(ld, v1=vmap[ld["v1"]], v2=vmap[ld["v2"]]))
    return [verts[v] for v in keep], out


def wad(name, text):
    lumps = [(name, b""), ("TEXTMAP", text.encode()), ("ENDMAP", b"")]
    data, direc, pos = b"", b"", 12
    for n, d in lumps:
        direc += struct.pack("<ii8s", pos, len(d), n.encode())
        data += d
        pos += len(d)
    return b"PWAD" + struct.pack("<ii", len(lumps), pos) + data + direc


# --- the lab levels ---------------------------------------------------------------------------------------
# Frames 101 (Entryway, the first room), 102 (Entryway, by its exit), 103 (Dead Simple), 104 (the Ajar room);
# far sides 201 (RED: Dead Simple, by its start) and 202 (BLUE: the Ajar room); 4001 Entryway's exit door
# (line 166, door sector 37, 64 wide) made a frame that stays a Doom door. Piece n's tags are 10000 n + its own.
E_DX, E_DY = 0, 0                   # Entryway as it is
D_DX, D_DY = 6144, 0                # Dead Simple, east of it (Entryway ends at x 2072, Dead Simple begins at 4224)
ROOM = (-256, 3200, 256, 3584)      # the Ajar room, north of Entryway (which ends at y 2688)


def entryway(wadf, xl, n=1):
    p = Piece(wadf, xl, "MAP01", n, E_DX, E_DY, start=True)
    p.cut(16, 0, 101, 201)            # the first room's north wall, west of the steps: (-320, 1280)-(-256, 1280)
    p.cut(128, 384, 102, 201)         # the big room's north wall by the exit door: (832, 960)-(896, 960)
    p.gate(166, 4001, 201)            # the exit door's south face: (960, 1048)-(1024, 1048)
    return p


def dead_simple(wadf, xl, n=2):
    p = Piece(wadf, xl, "MAP07", n, D_DX, D_DY, keep=(666, 667))
    p.cut(62, 944, 201, 101, far_colour=ajarmap.RED)      # the yard's east wall, facing the start: y -176..-240
    p.cut(61, 1856, 103, 201)                             # the yard's north wall: x 128..192
    return p


def ajar_room():
    m = Map()
    x1, y1, x2, y2 = ROOM
    m.sector([(x1, y1), (x1, y2), (x2, y2), (x2, y1)], ceil=160, light=200, color=0xE8F0FF)
    ajarmap.recess(m, (-32, y2), (32, y2), (0, 1), 0, ajarmap.far_id(ajarmap.BLUE), 101, far_colour=ajarmap.BLUE)
    ajarmap.recess(m, (x1, 3360), (x1, 3424), (-1, 0), 0, 104, 201)
    # RED and BLUE lean in Entryway's first room, north of the start
    ajarmap.door(m, ajarmap.RED, -176, 1100, angle=270)
    ajarmap.door(m, ajarmap.BLUE, -16, 1100, angle=270)
    return m


# CLASSIC4: two further pieces far out, to see what large coordinates do. Nirvana (MAP21) at (16384, 0)
# with frame 105 in its start room, The Catacombs (MAP22) at (24576, 16384) with GREEN's far side (203) in
# its start room; GREEN leans in Entryway's first room beside RED and BLUE.
FAR = {"MAP21": (16384, 0), "MAP22": (24576, 16384)}
# AJAR_CLASSIC_FAR22=40960,16384 puts The Catacombs elsewhere (the lab's test of coordinates past 32767)
if os.environ.get("AJAR_CLASSIC_FAR22"):
    FAR["MAP22"] = tuple(int(v) for v in os.environ["AJAR_CLASSIC_FAR22"].split(","))


# Nirvana is also the lab's try at changing a map (Vadim, 2026-11-26: the Doom maps are raw material, "modified
# in different ways anyway"): a few edits by index, then only its south strip kept (TRIM21, in its own
# coordinates: the start room and the east half of the long rooms west of it, which are cut through), then the
# frame cut in.
TRIM21 = (3000, 3000, 4700, 3870)


def nirvana(wadf, xl, n=3):
    p = Piece(wadf, xl, "MAP21", n, *FAR["MAP21"])
    p.set_sector(17, lightlevel=208, texturefloor="FLOOR1_6")      # the start room: lighter, a red floor
    p.set_sector(20, heightfloor=40, id=p.tag(900))                 # its middle square: 24 higher, and a tag of its own
    p.set_side(29, texturemiddle="MARBFACE")                        # the start room's east wall
    p.set_line(29, "Light_ChangeToValue", p.tag(900), 64, repeat=True)   # which now darkens the square, by USE
    p.remove_thing(70)                                              # the super shotgun on the square
    p.move_thing(50, 4224, 3200)                                    # a medikit, to the frame's front
    p.add_thing(2019, 4480, 3200)                                   # a blue armour beside it
    p.trim(box=TRIM21)
    p.cut(30, 320, 105, 201)                            # the start room's south wall: x 4288..4224 of MAP21
    return p


def far_pieces(wadf, xl):
    n21 = nirvana(wadf, xl)
    n22 = Piece(wadf, xl, "MAP22", 4, *FAR["MAP22"])
    n22.cut(582, 128, 203, 101, far_colour=ajarmap.GREEN)  # the start room's south wall: x -520..-584 of MAP22
    return [n21, n22]


# PIECE, the Doom piece lab (PLAN.md, "The Doom piece lab"): Entryway's first room, trimmed, as the far end of a
# level of Ajar's built at two times (tools/map_piece.py, the level's own map). Doom II's start (thing 0, facing
# north) stands in the start ledge (sector 7, floor 56); the wall behind it is line 1, 64 long, along y, right
# behind the start: Ajar's corridor comes in through it (a seam, no frame). Kept: the ledge, the hall below it
# with its two columns (0), the stairs (2 to 6), the green corridor at their top (52, seen from the start), and
# the low passage west of the ledge (9) with the barred window (10) onto the yard under the sky (11). Gone: the
# rest, with the secret closet behind the start (8), whose wall touched the way in (its line 3 runs along
# x -64, where the corridor's east wall has to be), and its door and lift (22, 21).
PIECE_KEEP = (0, 2, 3, 4, 5, 6, 7, 9, 10, 11, 52)


def entryway_room(wadf, xl, n=1):
    import map_piece
    p = Piece(wadf, xl, "MAP01", n, E_DX, E_DY)
    # the closet's imp (thing 5, skill 3 up), whose closet is cut away, into the low passage by the ledge: the
    # one monster of the piece on the ledge's level (the hall is 48 below it, as in Doom: one way down)
    p.move_thing(5, *map_piece.IMP, angle=0)
    p.trim(sectors=PIECE_KEEP)
    p.seam(1, *map_piece.SEAM[::-1])                   # line 1 runs from x -64 to -128 (its front, the ledge, north)
    a, b, out, floor = map_piece.TWIN[101]
    got = p.cut(16, 0, 101, 121)                        # the hall's north wall west of the stairs (the joined maps lab's 101)
    sec = p.sectors[p.side_sector(16, 0)]
    if not (_same(got[0], a) and _same(got[1], b) and _same(got[2], out)) or sec["heightfloor"] != floor:
        raise ValueError(f"frame 101 in Entryway's line 16 is at {got}, floor {sec['heightfloor']}, not where map_piece "
                         f"puts its twin THEN ({a}, {b}, {out}, {floor})")
    p.cut(11, 0, 103, 101)                              # the same wall east of the stairs: no twin THEN
    return p


# MAP25 "Open Door Policy" (tools/map_opendoor.py): the same piece of Entryway, the source of the leak, at the north
# end of the institute's corridor: the corridor's throat comes in through line 1 behind the start, as in PIECE. No
# frame in it; Doom's own start is left out (the level starts in the institute's hall). Entryway's green corridor (52)
# ends in its north wall, line 302 (x 320..384, TEKGREN2), sewn to the neck of map_opendoor's passage, open NOW for
# good since 2026-12-05: the corridor runs on into the stub of the passage, Doom's yellow door at its end in full view
# (PLAN.md, "MAP25: the yellow door NOW, the cloakroom's backpack, AFTER one storey and its frames old"). Before: until
# 2026-11-30 sewn to the open passage; 11-30 to 12-02 not sewn (Entryway's own wall); 12-02 to 12-03 sewn to a leaf
# raised while the machine ran; 12-03 to 12-05 sewn to a leaf shut for good (line 302 showed its wall).
SEAM25 = ((320, 1664), (384, 1664))         # line 302 as it runs; map_opendoor.NECK begins there
# The ledge behind the start (sector 7, floor 56) is a lift in MAP25 (2026-11-29): its face, line 8, 256 long, is 48
# over the hall (sector 0, floor 8), and the ways up to it are trimmed off, so a player who dropped into the hall
# without the yellow card was shut in. USE at the face from the hall: down to 8, three seconds, up again. Tag 7 is
# the first MAP01 does not use (10007 in the level).
LEDGE25 = dict(line=8, a=(64, 832), b=(-192, 832), tag=7)
# More of Entryway in MAP25, NOW and AFTER (PLAN.md, "MAP25: more of Entryway NOW and AFTER (built 2026-12-11)"; Vadim,
# 2026-12-11: "Let's go with A, we don't need all of Entryway, just the part that fits"): PIECE_KEEP and the rooms that
# stand on ground free at both times (measured in "MAP25: more of Entryway, the check"): the corridor from the green one
# down to the hall (1); the rock hall, its two pillars, the window platform, the east alcoves (18, 19, 20, 33, 40, 23,
# 25, 27, 28, 29, 38, 39); the terrace under the window and its alcove (24, 26, 30, 31); the secret closet behind the
# start, its door and lift (8, 22, 21: its west wall, line 3, the switch that opens 31, stands back to back with the
# throat's east wall at x -64). Left out: the water yard and its rim (14 to 17: on the stores), the north door and the
# pillar room (41 to 51, 53, 54, 55: on the passage and the night room), the bonus room (56, 57, 58: on the machine
# hall), the west yard's rim (12, 13: as before), and since 2026-12-11 the exit corridor, its door and the exit room (32,
# 34, 35 the EXIT sign's sector, 36, 37 the door; with them the three medikits, the clip and the imp of skills 4 and 5
# there). Vadim, having played it: "we probably don't need this "exit"": its switch did nothing, the room was a dead end
# that said EXIT (PLAN.md, "MAP25: id's exit room taken out"). PIECE keeps its own PIECE_KEEP.
ENTRY25_KEEP = PIECE_KEEP + (1, 18, 19, 20, 33, 40, 23, 25, 27, 28, 29, 38, 39, 24, 26, 30, 31, 8, 22, 21)
ENTRY25_MOUTH = (132, 128, 136)         # the exit corridor's mouth in the rock hall's north wall (18 to 32), and the hall's
                                        # walls on either side of it (ASHWALL3): a wall of the hall's now, laid on from 128
ENTRY25_YARD_EDGE = (231, 232, 233)     # the terrace (24) against the water yard (17): walls now, the terrace's own
ENTRY25_SECRETS = (8, 28)               # id's secret sectors kept: counted NOW; AFTER's copy not (one room, one count)
ENTRY25_DEAD = (242,)                   # W1 Door_Open tag 6 (19 to 20, the pillar): its door, 58, is left out


def entryway25(p):
    """MAP25's trim of Entryway (NOW and AFTER alike): ENTRY25_KEEP, the yard's edge the terrace's wall, the exit's mouth
    the hall's, no dead special."""
    p.trim(sectors=ENTRY25_KEEP)
    # the yard's edge (trim() walls it with the first wall it finds of the terrace's): the texture of the terrace's own
    # outer walls, laid on from where the wall it runs on from ends, so that the court is walled round alike
    outer = [i for i, l in enumerate(p.lines) if l is not None and "sideback" not in l and i not in ENTRY25_YARD_EDGE
             and p.side_sector(i, 0) == 24]
    tex = {p.sides[p.lines[i]["sidefront"]].get("texturemiddle") for i in outer}
    assert len(tex) == 1, f"Entryway's terrace: its outer walls wear {tex}"
    wall = tex.pop()
    todo, done = list(ENTRY25_YARD_EDGE), list(outer)
    for i in todo:
        l = p.lines[i]
        assert l is not None and "sideback" not in l and p.side_sector(i, 0) == 24, f"line {i} is not the terrace's wall"
    while todo:                                         # along the wall, each from the end of the one before it
        i = next((i for i in todo if any(_same(p.verts[p.lines[j]["v2"]], p.verts[p.lines[i]["v1"]]) for j in done)),
                 None)
        assert i is not None, f"lines {todo}: not on from the terrace's walls"
        j = next(j for j in done if _same(p.verts[p.lines[j]["v2"]], p.verts[p.lines[i]["v1"]]))
        q = p.lines[j]
        u, v = p.verts[q["v1"]], p.verts[q["v2"]]
        sd = p.sides[p.lines[i]["sidefront"]]
        sd["texturemiddle"] = wall
        sd["offsetx"] = int(round(p.sides[q["sidefront"]].get("offsetx", 0) + math.hypot(v[0] - u[0], v[1] - u[1]))) % 256
        sd.pop("offsety", None)
        p.lines[i].pop("dontpegbottom", None)
        todo.remove(i)
        done.append(i)
    p.notes.append(f"lines {list(ENTRY25_YARD_EDGE)} (the terrace's edge to the yard, left out): walls of {wall}")
    # the exit corridor's mouth (trim() walls it with the upper texture over it, unpegged, so hung from the ceiling as
    # a middle texture is): the hall's wall, as the walls beside it are, its offset run on from the wall before it
    m, before, after = ENTRY25_MOUTH
    lm, lb, la = p.lines[m], p.lines[before], p.lines[after]
    for i, l in ((m, lm), (before, lb), (after, la)):
        assert l is not None and "sideback" not in l and p.side_sector(i, 0) == 18, f"line {i} is not the rock hall's wall"
    assert _same(p.verts[lb["v2"]], p.verts[lm["v1"]]) and _same(p.verts[lm["v2"]], p.verts[la["v1"]]), "the mouth's walls"
    sb, sa, sd = (p.sides[l["sidefront"]] for l in (lb, la, lm))
    assert sb.get("texturemiddle") == sa.get("texturemiddle") and sb.get("offsety", 0) == sa.get("offsety", 0), (sb, sa)
    assert not any(l.get(k) for l in (lb, la) for k in ("dontpegtop", "dontpegbottom")), "the hall's walls are pegged"
    u, v = p.verts[lb["v1"]], p.verts[lb["v2"]]
    sd["texturemiddle"] = sb["texturemiddle"]
    sd["offsetx"] = int(round(sb.get("offsetx", 0) + math.hypot(v[0] - u[0], v[1] - u[1]))) % 256
    if not sd["offsetx"]:
        del sd["offsetx"]
    sd.pop("offsety", None)
    if sb.get("offsety"):
        sd["offsety"] = sb["offsety"]
    lm.pop("dontpegtop", None)
    lm.pop("dontpegbottom", None)
    p.notes.append(f"line {m} (the exit corridor's mouth, left out): a wall of {sd['texturemiddle']}")
    for i in ENTRY25_DEAD:
        p.set_line(i, None)
    return p


def entryway_open(wadf, xl, n=1):
    import map_piece
    p = Piece(wadf, xl, "MAP01", n, E_DX, E_DY)
    p.move_thing(5, *map_piece.IMP, angle=0)            # the closet's imp into the low passage, as in PIECE
    entryway25(p)
    p.seam(1, *map_piece.SEAM[::-1])
    p.seam(302, *SEAM25)
    p.lift(**LEDGE25)                                   # (after the seams: line 1 is one of the ledge's lines)
    return p


# MAP25's second half (PLAN.md, "MAP25: the second half in after (built 2026-12-03)"): Entryway a second time, AFTER,
# where the time AFTER has it (NOW + (AFTER_DX, 0): ajarthen, the after lab), the same piece sewn the same way to the
# AFTER copies of the throat and the neck (open AFTER: no leaf), its ledge the same lift. Piece number 2: its tags and
# line ids 20000 + id's (1's would be NOW's), its sectors user_piece 2 (classic.zs: the music of its map, MAP01's).
AFTER_DX = -6144


def entryway_after(wadf, xl, n=2):
    import map_piece
    sh = lambda p: (p[0] + AFTER_DX, p[1])
    p = Piece(wadf, xl, "MAP01", n, E_DX + AFTER_DX, E_DY)
    p.move_thing(5, *map_piece.IMP, angle=0)
    entryway25(p)
    for s in ENTRY25_SECRETS:                           # id's secrets count NOW, not again AFTER
        assert p.sectors[s].get("special") == 1024, (s, p.sectors[s].get("special"))
        del p.sectors[s]["special"]
    p.notes.append(f"sectors {list(ENTRY25_SECRETS)}: not secret AFTER (counted NOW)")
    import entry26                                      # MAP26's hall at MAP26's time: its hatch, shut, and its niche
    entry26.hall25(p)
    p.seam(1, *(sh(q) for q in map_piece.SEAM[::-1]))
    p.seam(302, *(sh(q) for q in SEAM25))
    p.lift(**dict(LEDGE25, a=sh(LEDGE25["a"]), b=sh(LEDGE25["b"])))
    return p


# EIGHT, the eight doors lab (PLAN.md, "The eight doors lab"), for MAP26: Tricks and Traps' room of eight doors (MAP08,
# its start room) with its doors, each of them a gate; The Crusher's crusher (MAP06); Underhalls' red key trap (MAP02),
# one closet of imps behind it; and a room of Ajar's (the start, four colour doors leaning). Src: src/zscript/eight.zs.
#
# The hub (MAP08 as it is, piece 1): the octagon (sector 30, floor 0, ceiling 192) with the sky square in its middle
# (35). Each of its eight sides is a door: an alcove 16 deep on the hub's side (floor 8, ceiling 136), the door sector
# (8 deep, floor 8, shut), and beyond it what Tricks and Traps had there. The face toward the hub is the gate:
#   name: (the face's line, the gate's id, the door sector, the alcove, its width)
# N, E, S and W are 128 wide, NE, SE, SW and NW 124.45 (88 by 88, on the slant). W is the red key door (Doom's type
# 33: D1, open stay, red), NW the yellow (34). N is D1 open stay (31), NE an S1 door worked by its own tag (103), E, SE,
# S and SW DR doors (1).
HUB = {"N": (61, 4001, 78, 74, 128), "NE": (76, 4002, 76, 75, 124.45), "E": (65, 4003, 37, 36, 128),
       "SE": (97, 4004, 34, 33, 124.45), "S": (63, 4005, 32, 31, 128), "SW": (99, 4006, 46, 45, 124.45),
       "W": (60, 4007, 43, 42, 128), "NW": (111, 4008, 84, 82, 124.45)}
# Kept: the octagon, its middle, the eight alcoves and door sectors; behind N the little room the door opened on
# (77; its far walls are walls now), behind S the step (28) whose far edge, line 67, becomes the seam into Ajar's
# room; behind E id's room (18, 304 x 320, its other ways out walls now); behind NE, SW and NW the corridors' own
# alcoves (66, 44, 83: 16 deep), behind W its 8 deep sill (39). Behind SE the door's far face is a wall (trim()), 8
# behind the door's face. A hung gate is walked through only when the room behind its face is deeper than the
# walker's radius (GZDoom stops the walker at the wall behind before its middle crosses the portal line: eight.zs,
# MODE=1), so the depths behind the eight faces differ on purpose: 8 (SE), 16 (W), 24 (NE, SW, NW), more (N, E, S).
HUB_KEEP = (30, 35, 74, 78, 77, 75, 76, 36, 37, 33, 34, 31, 32, 28, 45, 46, 42, 43, 82, 84, 18, 66, 44, 83, 39)
SEAM8 = ((2080, 2344), (1952, 2344))       # line 67 as trim() leaves it (turned to face the step, 28): Ajar's room is south
# The Crusher (MAP06, piece 2), moved by CRUSH_D. Its crusher is sector 115, the raised box west of the big hall (103;
# x -320..0, y 896..1216 of MAP06, floor -384, ceiling -128, tag 13): the switch, line 587 in the niche 117 on the
# hall's east wall (type 49, S1 Ceiling_CrushAndRaise, slow), starts it; line 303, the box's east edge over the stairs
# (108 to 114, the way up), stops it (type 74, WR Ceiling_CrushStop). RED's far side is cut 128 wide into the box's
# north wall (line 299) so that whoever comes through crosses the crusher's floor. id's monsters in the box (four
# hell knights, skills 1 to 3; a spider mastermind, 4 and 5) are taken out: the lab's are put there by its tests.
CRUSH_D = (4096, 0)
CRUSH_KEEP = (103, 108, 109, 110, 111, 112, 113, 114, 115, 117, 118, 123)
CRUSH_RED = (299, 96)                     # line, at: the mouth runs x -224..-96 at y 1216 (MAP06's own)
# Underhalls (MAP02, piece 3), moved by CLOSET_D: the red key trap. The key (thing 31) lies in the niche 84; crossing
# line 241 into it (type 109, W1 Door_Open fast, tag 1) opens the two closets on the hall 53: 68 (six imps, facing
# south, all deaf; skill 3 has three of them: things 25, 26, 27) behind the L-shaped door 69, and 90 (two sergeants)
# behind 91. BLUE's far side is cut 128 wide into closet 68's north wall (line 284, x 1480..1608), behind the imps.
# The closet is 64 high (floor 8, ceiling 72): a frame needs 96, so its ceiling is raised to 136 (its door then opens
# to 92, under the hall's ceiling of 96, as before to 68). Kept: the hall, both closets and their doors, the key's niche
# and the step before it (71), the yard (73, under the sky) and the stairs from it up into the hall (83, 86 to 89).
# id's other monsters there (sergeants and zombies in the hall and the yard, the closet 90's two) are taken out.
CLOSET_D = (-2048, 0)
CLOSET_KEEP = (53, 68, 69, 90, 91, 84, 71, 73, 83, 86, 87, 88, 89)
CLOSET_BLUE = (284, 120)                  # line, at: x 1480..1608 at y 984
CLOSET_IMPS = (25, 26, 27, 28, 29, 30)
EIGHT_ROOM = (1856, 2024, 2176, 2344)     # Ajar's room, south of the step behind S (floor 8, ceiling 136)


def remove_monsters(p, keep=()):
    for i, t in enumerate(p.things):
        if t is not None and t["type"] in MONSTER_TYPES and i not in keep:
            p.remove_thing(i)


def eight_hub(wadf, xl, n=1):
    p = Piece(wadf, xl, "MAP08", n)
    # the step behind S: its own far face (line 64, no special in Doom: the door opened from the hub only) gets the
    # face's DR special, so that the door opens from Ajar's room too (the one way in from the start)
    l63, l64 = p.lines[63], p.lines[64]
    for k in [k for k in l63 if k == "special" or k.startswith("arg") or k in Piece.ACTIVATION]:
        l64[k] = l63[k]
    p.notes.append("line 64 (the S door's far face): line 63's DR special")
    p.trim(sectors=HUB_KEEP)
    p.seam(67, *SEAM8)
    for name, (line, gid, *_rest) in HUB.items():
        p.gate(line, gid, far_id(ajarmap.RED))
    return p


def far_id(colour):
    return ajarmap.far_id(colour)


def eight_crusher(wadf, xl, n=2):
    p = Piece(wadf, xl, "MAP06", n, *CRUSH_D)
    p.trim(sectors=CRUSH_KEEP)
    remove_monsters(p)
    line, at = CRUSH_RED
    p.cut(line, at, far_id(ajarmap.RED), HUB["E"][1], far_colour=ajarmap.RED, width=128)
    return p


def eight_closet(wadf, xl, n=3):
    p = Piece(wadf, xl, "MAP02", n, *CLOSET_D)
    p.set_sector(68, heightceiling=136)
    p.trim(sectors=CLOSET_KEEP)
    remove_monsters(p, keep=CLOSET_IMPS)
    line, at = CLOSET_BLUE
    p.cut(line, at, far_id(ajarmap.BLUE), HUB["E"][1], far_colour=ajarmap.BLUE, width=128)
    return p


def eight_room():
    """Ajar's room: the start, four colour doors leaning, GREEN's far side (128 wide, as the hub's doors) in its
    west wall and YELLOW's (64, as Ajar's own doors) in its east wall; its north edge's middle is the seam into the
    step behind the hub's S door. Its sectors play the level's own music (AJM_ENGN): classic.zs, music by place."""
    m = Map()
    x1, y1, x2, y2 = EIGHT_ROOM
    a, b = SEAM8[1], SEAM8[0]
    m.cut(a, b)
    m.sector([(x1, y1), (x1, y2), (x2, y2), (x2, y1)], floor=8, ceil=136, light=200, color=0xE8F0FF)
    ajarmap.recess(m, (x1, 2120), (x1, 2248), (-1, 0), 8, far_id(ajarmap.GREEN), HUB["E"][1], far_colour=ajarmap.GREEN)
    ajarmap.recess(m, (x2, 2216), (x2, 2152), (1, 0), 8, far_id(ajarmap.YELLOW), HUB["E"][1], far_colour=ajarmap.YELLOW)
    m.thing(2016, 2120, 1, angle=90)                    # the start, facing the seam
    for k, c in enumerate((ajarmap.RED, ajarmap.BLUE, ajarmap.GREEN, ajarmap.YELLOW)):
        ajarmap.door(m, c, 1920 + 64 * k, 2064, angle=90)
    return m


def music_by_place(pieces, own):
    """A level whose music goes by place with a wait (classic.zs, AjarClassic: user_musicwait): every sector says
    so; the own map's sectors have no user_music, and so play the level's own (MAPINFO's)."""
    for p in pieces:
        for s in p.sectors:
            if s is not None:
                s["user_musicwait"] = 1
    if own is not None:
        for s in own.sectors:
            s["raw"]["user_musicwait"] = 1


def eight(wadf, xl):
    pieces = [eight_hub(wadf, xl), eight_crusher(wadf, xl), eight_closet(wadf, xl)]
    own = eight_room()
    music_by_place(pieces, own)
    return pieces, own


# EIGHT4 (point 8 of the lab: the load time and size of a level with all four maps whole): MAP08, MAP06, MAP02 and
# MAP07 as they are, side by side, nothing cut, the player at Tricks and Traps' start. Not a level to play.
WHOLE = (("MAP08", 0, 0), ("MAP06", 6000, 0), ("MAP02", 9000, 0), ("MAP07", 13500, 0))


def eight_whole(wadf, xl):
    out = []
    for k, (name, dx, dy) in enumerate(WHOLE):
        out.append(Piece(wadf, xl, name, k + 1, dx, dy, keep=(666, 667) if name == "MAP07" else (), start=k == 0))
    return out, None


def levels(wadf, xl, only=None):
    """name -> (pieces, Ajar's own map); `only`: those levels alone (AJAR_CLASSIC_ONLY=EIGHT,EIGHT4 ./build.sh, a quick
    package while working on one: MAP25's own map takes minutes to make)"""
    def want(name):
        return not only or name in only
    out = {}
    if want("CLASSIC"):
        out["CLASSIC"] = ([entryway(wadf, xl), dead_simple(wadf, xl)], ajar_room())
    if want("CLASSIC4"):
        room = ajar_room()
        ajarmap.door(room, ajarmap.GREEN, -96, 1150, angle=270)
        out["CLASSIC4"] = ([entryway(wadf, xl), dead_simple(wadf, xl)] + far_pieces(wadf, xl), room)
    if want("PIECE"):
        import map_piece
        out["PIECE"] = ([entryway_room(wadf, xl)], map_piece.m)
    if want("MAP25"):
        import map_opendoor
        assert map_opendoor.OFF == (-AFTER_DX, 0), "Entryway AFTER: NOW less the shift THEN (map_opendoor.OFF)"
        pieces = [entryway_open(wadf, xl), entryway_after(wadf, xl)]
        lv = map_opendoor.build(classic=True)
        for hook in getattr(lv, "piece_hooks", ()):     # AFTER's look (tools/look25_after.py): Entryway AFTER's sky
            hook(pieces)
        import entry26
        entry26.niche25(pieces[1], lv.m)                # (after the hooks: the niche takes the hall's air)
        out["MAP25"] = (pieces, lv.m)
    if want("EIGHT"):
        out["EIGHT"] = eight(wadf, xl)
    if want("EIGHT4"):
        out["EIGHT4"] = eight_whole(wadf, xl)
    if want("MAP26"):
        import map_anydoor                       # MAP26 "Any Door Will Do" (tools/map_anydoor.py)
        out["MAP26"] = map_anydoor.level(wadf, xl)
    if want("HINGE"):
        import map_hinge                         # the hinge lab, for MAP27 (tools/map_hinge.py)
        out["HINGE"] = map_hinge.level(wadf, xl)
    if want("MAP27"):
        import map_vacant                        # MAP27 "Vacant Possession" (tools/map_vacant.py)
        out["MAP27"] = map_vacant.level(wadf, xl)
    if want("PARTS"):
        import map_parts                         # the parts lab: five parts of MAP27's eve off a corridor (tools/map_parts.py)
        out["PARTS"] = map_parts.level(wadf, xl)
    if want("MAP13"):
        import map_parts                         # MAP13 with the trials hall, east of the optics hall (map_parts.level13;
        out["MAP13"] = map_parts.level13(wadf, xl)     # the plain package's MAP13 is tools/map_institute3.py as ever)
    if want("MAP11"):
        import map_parts                         # MAP11 with the waiting hall and the museum's way, east of the lobby,
        out["MAP11"] = map_parts.level11(wadf, xl)     # begun in the hall (map_parts.level11; the plain package's MAP11
                                                       # is tools/map_institute1.py as ever)
    if want("MAP17"):
        import map_parts                         # MAP17 with the gallery and the canteen, north of the dispatch wing
        out["MAP17"] = map_parts.level17(wadf, xl)     # (map_parts.level17; the plain package's MAP17 is
                                                       # tools/map_dispatch.py as ever)
    if want("MAP14"):
        import map_parts                         # MAP14 with the fitters' store and the Flip, south of the canteen
        out["MAP14"] = map_parts.level14(wadf, xl)     # (map_parts.level14; the plain package's MAP14 is
                                                       # tools/map_institute4.py as ever)
    if want("MAP20"):
        import map_parts                         # MAP20 with the cistern, north of the pump house (map_parts.level20;
        out["MAP20"] = map_parts.level20(wadf, xl)     # the plain package's MAP20 is tools/map_highwater.py as ever)
    if want("MAP23"):
        import map_parts                         # MAP23 with MAP27's study as the keepers' specimen room THEN
        out["MAP23"] = map_parts.level23(wadf, xl)     # (map_parts.level23; the plain package's MAP23, with a stand-in
                                                       # at the same door, is tools/map_sleepingdogs.py as ever)
    if os.environ.get("AJAR_LOOKTRY") == "1":
        import looktry                           # a try-out, not levels of the game (tools/looktry.py): other Doom II
        out.update(looktry.levels(wadf, xl, want))    # maps in the Institute's look; unset, nothing of it is built
    return out


def build(out=os.environ.get("AJAR_CLASSIC_OUT") or "build/ajar-classic.pk3"):
    """build/ajar-classic.pk3: the joined levels, and nothing else (their MAPINFO and ZScript are in ajar.pk3)."""
    t0 = time.time()
    wadf, xl = Wad(IWAD), Xlat()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        only = [n for n in os.environ.get("AJAR_CLASSIC_ONLY", "").split(",") if n]
        t = time.time()
        made = levels(wadf, xl, only)
        print(f"time: classic levels made: {time.time() - t:.1f} s", flush=True)
        caps = set()
        for name, (pieces, own) in made.items():
            t = time.time()
            text = textmap(pieces, own)
            caps |= stairside.cap_names(text.encode())
            z.writestr(f"maps/{name}.wad", wad(name, text))
            print(f"{name}: {len(text) // 1024} KB of TEXTMAP; " + "; ".join(
                f"{p.name} at ({p.dx}, {p.dy}) spans {p.bounds()}, tags {p.number * TAG_BASE}+"
                + (f" (kept {sorted(p.keep)})" if p.keep else "")
                + (f", exits off: lines {[i for i, _ in p.exits]}" if p.exits else "")
                + (f", UNTRANSLATED {p.untranslated}" if p.untranslated else "")
                + (f", changed: {'; '.join(p.notes)}" if p.notes else "") for p in pieces))
            if name == "MAP26":
                import map_anydoor
                print("\n".join(map_anydoor.counts(pieces, own)))
                import look26                    # MAP26's look (AJAR_LOOK26): what was dressed, if anything
                if look26.NOTES:
                    print("\n".join("    " + n for n in look26.NOTES))
            if name == "MAP27":
                import map_vacant
                print("\n".join(map_vacant.counts(pieces, own)))
                import look27                    # MAP27's eve in the Institute's look (AJAR_LOOK27): what was done
                if look27.NOTES:
                    print("\n".join("    " + n for n in look27.NOTES))
                import eve27                      # MAP27's eve, its own things (AJAR_THINGS27): what was placed
                if eve27.NOTES:
                    print("\n".join("    " + n for n in eve27.NOTES))
            print(f"time: classic {name}: {time.time() - t:.1f} s", flush=True)
        t = time.time()
        import onside_slope                      # the turned copies' faces (MAP26's start), baked from the IWAD's
        if onside_slope.JOBS:                    # own pictures: into this package only
            for name, data in sorted(onside_slope.bake(onside_slope.IwadPics(wadf.data)).items()):
                z.writestr(name, data)
        print(f"time: classic onside bake: {time.time() - t:.1f} s", flush=True)
        # the sides of stairs whose picture has a cap (tools/stairside.py): the pictures these maps name and ajar.pk3,
        # loaded before this package, does not hold
        import gfx
        plain = os.environ.get("AJAR_OUT") or "build/ajar.pk3"
        if caps:
            with zipfile.ZipFile(plain) as a:
                def there(name):
                    try:
                        return a.getinfo(f"textures/{name}.png")
                    except KeyError:
                        return None
                caps = {n for n in caps if not there(n)}
                for name, im in stairside.cap_pictures(caps, lambda tex: gfx.unpng(a.read(f"textures/{tex}.png"))).items():
                    z.writestr(f"textures/{name}.png", im.png())
            print(f"stairs' caps (tools/stairside.py): {len(caps)} pictures more than {plain} has", flush=True)
    print(f"built {out} from {IWAD} in {time.time() - t0:.1f} s")


# --- tools to choose indices ---------------------------------------------------------------------------
def survey(wadf, xl, name):
    p = Piece(wadf, xl, name, 0, start=True, exits="keep")
    print(name, "checksum", p.sum, "bounds", p.bounds(), "lines", len(p.lines), "sides", len(p.sides),
          "sectors", len(p.sectors), "things", len(p.things))
    print("untranslated types", p.untranslated)
    sp = {}
    for l in p.doom["lines"]:
        sp[l["special"]] = sp.get(l["special"], 0) + 1
    print("linedef types", dict(sorted(sp.items())))
    print("sector types", sorted({s["special"] for s in p.doom["sectors"]}), "tags", sorted({s["tag"] for s in p.doom["sectors"]}))
    for t in p.doom["things"]:
        if t["type"] in (1,):
            print("start", t)


def frame_walls(p, x, y, r=512, width=64):
    """The one-sided walls of piece p near (x, y) (their middle within r) that take a cut of `width`: each with
    the places along it where cut() would take it (every 16), as [(line, a, b, length, sector, [at...])]."""
    out = []
    for i, l in enumerate(p.lines):
        if l is None or "sideback" in l:
            continue
        a, b = p.verts[l["v1"]], p.verts[l["v2"]]
        if math.hypot((a[0] + b[0]) / 2 - x, (a[1] + b[1]) / 2 - y) > r:
            continue
        length = math.hypot(b[0] - a[0], b[1] - a[1])
        ok = []
        for at in range(0, int(length) - width + 1, 16):
            try:
                p.cut_place(i, at, width)
                ok.append(at)
            except ValueError:
                pass
        if ok:
            out.append((i, a, b, length, p.sides[l["sidefront"]]["sector"], ok))
    return out


def walls(wadf, xl, name, x, y, r=512):
    """One-sided walls near (x, y) along x or y, long enough, with void behind and a tall enough room."""
    p = Piece(wadf, xl, name, 0, start=True, exits="keep")
    for i, a, b, length, sec, ok in frame_walls(p, x, y, r):
        s = p.sectors[sec]
        print(f"line {i} {a}->{b} len {length:.0f} sector {sec} floor {s['heightfloor']} ceil {s['heightceiling']} "
              f"tex {p.sides[p.lines[i]['sidefront']].get('texturemiddle')} cut at {ok[:3]}{'...' if len(ok) > 3 else ''}{ok[-1:] if len(ok) > 3 else ''}")


# The eight doors lab's point 8: numbers for MAP26's design, for each of its four maps (`classic.py numbers`).
# The places MAP26 wants frames near (its concept, PLAN.md): Tricks and Traps' room of eight doors, The Crusher's
# crusher hall, Underhalls' opening (its start), Dead Simple's arena (its middle).
PLACES = {"MAP08": ("the room of eight doors", 2016, 2592, 768), "MAP06": ("the crusher hall", -32, 768, 768),
          "MAP02": ("the opening", 1104, 1856, 640), "MAP07": ("the arena", -736, -224, 1024),
          "MAP27": ("the start hall", -640, -1900, 768)}
NAMES = {3004: "zombieman", 9: "shotgun guy", 65: "chaingunner", 84: "SS", 3001: "imp", 3002: "demon", 58: "spectre",
         3006: "lost soul", 3005: "cacodemon", 69: "hell knight", 3003: "baron", 66: "revenant", 67: "mancubus",
         68: "arachnotron", 71: "pain elemental", 64: "arch-vile", 16: "cyberdemon", 7: "spider mastermind",
         72: "commander keen"}
KEYS = {5: "blue card", 6: "yellow card", 13: "red card", 38: "red skull", 39: "yellow skull", 40: "blue skull"}
MONSTER_TYPES = set(NAMES)


def numbers(wadf, xl, names):
    for name in names:
        p = Piece(wadf, xl, name, 0, start=True, exits="keep")
        x1, y1, x2, y2 = p.bounds()
        d = p.doom
        print(f"{name} (checksum {p.sum}): {x2 - x1} by {y2 - y1} ({x1}..{x2}, {y1}..{y2}); {len(d['lines'])} lines, "
              f"{len(d['sectors'])} sectors, {len(d['things'])} things; music {MUSIC.get(name)}")
        for skill, bit in ((1, 1), (2, 1), (3, 2), (4, 4), (5, 4)):
            got = {}
            for t in d["things"]:
                if t["type"] in NAMES and t["flags"] & bit and not t["flags"] & 16:
                    got[NAMES[t["type"]]] = got.get(NAMES[t["type"]], 0) + 1
            total = sum(got.values())
            mc = got.get("mancubus", 0)
            ar = got.get("arachnotron", 0)
            print(f"  skill {skill}: {total} monsters (mancubi {mc}, arachnotrons {ar}): "
                  + ", ".join(f"{k} {v}" for k, v in sorted(got.items(), key=lambda kv: -kv[1])))
        keys = [f"{KEYS[t['type']]} at ({t['x']}, {t['y']})" + ("" if t["flags"] & 7 == 7 and not t["flags"] & 16 else
                f" (flags {t['flags']:#x}: {'multiplayer only' if t['flags'] & 16 else 'not every skill'})")
                for t in d["things"] if t["type"] in KEYS]
        locks = {}
        for l in d["lines"]:
            if l["special"] in (26, 27, 28, 32, 33, 34, 99, 133, 134, 135, 136, 137):
                locks[l["special"]] = locks.get(l["special"], 0) + 1
        print(f"  keys: {', '.join(keys) or 'none'}; key-locked lines by Doom type: {locks or 'none'}")
        what, x, y, r = PLACES.get(name, ("the start", None, None, 768))
        if x is None:                        # a map with no place of its own: around its player 1 start
            st = [t for t in d["things"] if t["type"] == 1]
            x, y = (st[0]["x"], st[0]["y"]) if st else ((x1 + x2) // 2, (y1 + y2) // 2)
        for width in (64, 128):
            fw = frame_walls(p, x, y, r, width)
            print(f"  walls near {what} ({x}, {y}; within {r}) that take a frame {width} wide (void behind, room 96 high): {len(fw)}")
            for i, a, b, length, sec, ok in fw:
                s = p.sectors[sec]
                print(f"    line {i} {a}->{b}, {length:.0f} long, sector {sec} (floor {s['heightfloor']}, ceiling "
                      f"{s['heightceiling']}), at {ok[0]}..{ok[-1]} ({len(ok)} places, every 16)")
        if name == "MAP27":
            import map_hinge                     # the hinge lab's point 8: the rest of Monster Condo's numbers
            map_hinge.more_numbers(p)


def mapcheck(wadf, xl, name, png=None, tool="mapcheck"):
    """tools/mapcheck.py on a joined level (`classic.py mapcheck PIECE [out.png]`; `classic.py thingcheck PIECE` and
    `classic.py itemcheck PIECE` the same with tools/thingcheck.py and tools/itemcheck.py, for MAP26): its checks read a udmf.Map's
    polygons, sectors, things and line properties, so these are made from the level's records. A sector is its
    boundary loops (traced from the lines) as one polygon: each further loop is reached from the first one's
    start and left the same way, so every edge but the loops' own is gone over twice, both ways, and counts for
    nothing (a hall with two columns). Line properties: the special, the id, blocking, and a middle texture on a
    two-sided line (bars). Writes nothing but the picture, if asked for."""
    import types
    pieces, own = levels(wadf, xl, [name])[name]
    verts, lines, sides, sectors, things = records(pieces, own)
    verts = [tuple(int(c) if c == int(c) else c for c in v) for v in verts]     # whole numbers, for the picture
    edges = {}                                  # sector -> [(a, b)], the sector on the right
    props = {}
    for ld in lines:
        a, b = tuple(verts[ld["v1"]]), tuple(verts[ld["v2"]])
        f = sides[ld["sidefront"]]
        edges.setdefault(f["sector"], []).append((a, b))
        if "sideback" in ld:
            edges.setdefault(sides[ld["sideback"]]["sector"], []).append((b, a))
        p = {k: ld[k] for k in ("special", "id", "blocking") if ld.get(k)}
        mid = "sideback" in ld and (f.get("texturemiddle") or sides[ld["sideback"]].get("texturemiddle"))
        if mid:
            p["mid"] = mid
        if p:
            props[frozenset((a, b))] = p
    polys = []
    for i in range(len(sectors)):
        todo = list(edges.get(i, []))
        loops = []
        while todo:
            a, b = todo.pop(0)
            loop = [a]
            while b != loop[0]:
                k = next((k for k, e in enumerate(todo) if e[0] == b), None)
                if k is None:
                    break                       # (an open chain: taken as it is)
                loop.append(b)
                b = todo.pop(k)[1]
            loops.append(loop)
        poly = list(loops[0]) if loops else []
        for loop in loops[1:]:
            poly += [loops[0][0], loop[0]] + loop[1:] + [loop[0]]
        polys.append(poly)
    secs = [dict(floor=s["heightfloor"], ceil=s["heightceiling"], id=s.get("id", 0), special=s.get("special", 0)) for s in sectors]
    ths = [dict(t, args=tuple(t.get(f"arg{k}", 0) for k in range(5))) for t in things]
    # (_split: a udmf.Map's polygons cut at every other polygon's corners; a joined level's sectors share their lines,
    # so they are cut already)
    m = types.SimpleNamespace(polys=polys, sectors=secs, things=ths, lineprops=props, _split=lambda: polys)
    sys.modules["joined_level"] = types.SimpleNamespace(m=m)
    sys.argv = [tool + ".py", "joined_level"] + ([png] if png else [])
    importlib.import_module(tool)               # (it runs its checks as it is imported)


# --- the check: id's maps converted, beside GZDoom's own loading of them ----------------------------------
# build/classic-check.pk3 holds every map of doom2.wad converted as a piece (number 0: tags as they are,
# exits kept) under the name CVxx, and a handler that prints what the engine loaded, line by line, for
# whichever map is loaded; build/classic-check.cfg loads MAPxx and CVxx in turn. `compare LOG` reads the
# printout and lists every difference. (In build/ only: it holds id's maps.)
DUMPER = """
class ClassicDump : EventHandler
{
	override void WorldLoaded(WorldEvent e)
	{
		string m = level.mapname;
		// what classic.zs does at load (AjarClassic.WorldLoaded)
		for (int i = 0; i < level.sectors.Size(); i++) if (level.sectors[i].GetUDMFInt('user_doom')) level.sectors[i].Flags |= Sector.SECF_FLOORDROP;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			string ids = "";
			for (int k = 0; k < l.CountIDs(); k++) ids = ids .. " " .. l.GetID(k);
			Console.Printf("CDUMP %s L %d %d %d %d %d %d %d act %d flags %x ids%s", m, i, l.special, l.args[0], l.args[1], l.args[2], l.args[3], l.args[4],
				l.activation, l.flags, ids);
			for (int k = 0; k < 2; k++)
			{
				Side s = l.sidedef[k];
				if (!s) continue;
				Console.Printf("CDUMP %s D %d %d %s %s %s %.1f %.1f %.1f %.1f sec %d", m, i, k, TexMan.GetName(s.GetTexture(Side.top)),
					TexMan.GetName(s.GetTexture(Side.mid)), TexMan.GetName(s.GetTexture(Side.bottom)),
					s.GetTextureXOffset(Side.mid), s.GetTextureYOffset(Side.mid), s.GetTextureXOffset(Side.top), s.GetTextureYOffset(Side.bottom), s.sector.Index());
			}
		}
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			string tags = "";
			for (int k = 0; k < s.CountTags(); k++) tags = tags .. " " .. s.GetTag(k);
			Console.Printf("CDUMP %s S %d %.1f %.1f %s %s light %d special %d damage %d flags %x tags%s", m, i, s.CenterFloor(), s.CenterCeiling(),
				TexMan.GetName(s.GetTexture(Sector.floor)), TexMan.GetName(s.GetTexture(Sector.ceiling)), s.lightlevel, s.special,
				s.damageamount, s.Flags, tags);
		}
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			Console.Printf("CDUMP %s T %s %.0f %.0f %d sf %x amb %d", m, a.GetClassName(), a.SpawnPoint.x, a.SpawnPoint.y, a.SpawnAngle,
				a.SpawnFlags, a.bAmbush);
		Console.Printf("CDUMP %s END secrets %d monsters %d items %d", m, level.total_secrets, level.total_monsters, level.total_items);
	}
}
"""


def check(wadf, xl, out):
    names = [f"MAP{i:02d}" for i in range(1, 33)]
    cfg = []
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("zscript.zs", 'version "4.12"\n' + DUMPER)
        z.writestr("mapinfo.txt", 'gameinfo { AddEventHandlers = "ClassicDump" }\n')
        for n in names:
            p = Piece(wadf, xl, n, 0, start=True, exits="keep")
            z.writestr(f"maps/CV{n[3:]}.wad", wad(f"CV{n[3:]}", textmap([p])))
            cfg.append(f"map {n}; wait 3; map CV{n[3:]}; wait 3")
    with open(os.path.splitext(out)[0] + ".cfg", "w") as f:
        f.write("wait 5; " + "; ".join(cfg) + "; quit\n")


def compare(log):
    maps = {}
    for line in open(log, encoding="latin1"):
        if not line.startswith("CDUMP "):
            continue
        _, m, rest = line.rstrip("\n").split(" ", 2)
        maps.setdefault(m, []).append(rest)
    total = 0
    for i in range(1, 33):
        a, b = maps.get(f"MAP{i:02d}", []), maps.get(f"CV{i:02d}", [])
        if not a or not b:
            print(f"MAP{i:02d}: not loaded ({len(a)}, {len(b)} lines)")
            continue
        ta = sorted(re.sub(r"sf 7e(.)", r"sf 70\1", x) for x in a if x.startswith("T ") and not x.startswith(("T DoomPlayer", "T Player")))
        tb = sorted(re.sub(r"sf 7e(.)", r"sf 70\1", x) for x in b if x.startswith("T ") and not x.startswith(("T DoomPlayer", "T Player")))
        # GZDoom keeps bit 0x800 of a Doom-format line's flags where it was set (MAP14); it means nothing once loaded
        ra = [re.sub(r" ids 0$", " ids", re.sub(r"flags (\w*)", lambda m: "flags %x" % (int(m.group(1), 16) & ~0x800), x) if x.startswith("L ") else x)
              for x in a if not x.startswith("T ")]
        rb = [x for x in b if not x.startswith("T ")]
        diffs = [(x, y) for x, y in zip(ra, rb) if x != y]
        if len(ra) != len(rb):
            diffs.append((f"{len(ra)} records", f"{len(rb)} records"))
        sa, sb = set(ta), set(tb)
        tdiff = sorted(sa - sb)[:6] + ["/"] + sorted(sb - sa)[:6] if sa != sb or len(ta) != len(tb) else []
        total += len(diffs) + (1 if tdiff else 0)
        print(f"MAP{i:02d}: {len(ra)} records, {len(ta)} things: {len(diffs)} differences{', things differ' if tdiff else ''}")
        for x, y in diffs[:12]:
            print(f"    id's: {x}\n    ours: {y}")
        if tdiff:
            print("    things (id's only / ours only):", tdiff)
    print("differences in all:", total)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] == "build":
        if not os.path.exists(IWAD) or not os.path.exists(GZPK3):
            print(f"no {'doom2.wad' if not os.path.exists(IWAD) else 'gzdoom.pk3'} found: build/ajar-classic.pk3 (the joined Doom II maps) not built")
            sys.exit(0)
        build()
    elif args[0] == "survey":
        w, x = Wad(IWAD), Xlat()
        for n in args[1:]:
            survey(w, x, n)
    elif args[0] == "numbers":
        numbers(Wad(IWAD), Xlat(), args[1:] or ["MAP08", "MAP06", "MAP02", "MAP07"])
    elif args and args[0] == "walls":
        walls(Wad(IWAD), Xlat(), args[1], float(args[2]), float(args[3]), float(args[4]) if len(args) > 4 else 512)
    elif args and args[0] in ("mapcheck", "thingcheck", "itemcheck"):
        mapcheck(Wad(IWAD), Xlat(), args[1], args[2] if len(args) > 2 else None, tool=args[0])
    elif args and args[0] == "check":
        check(Wad(IWAD), Xlat(), "build/classic-check.pk3")
    elif args and args[0] == "compare":
        compare(args[1])
