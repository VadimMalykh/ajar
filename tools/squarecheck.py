"""The square with the bus, compared across the maps that show it: python3 tools/squarecheck.py [package] [--strict]
[--all] [--quiet] [--self-test] [--across]

Vadim, 2026-12-13: "once area around the bus is fixed check all the maps where we have it. All should be identical (for
it's corresponding time), because it's the same place." and "I mean things like available/not available frames, etc,
can differ if it's needed for the level puzzle. But area itself should be the same." (PLAN.md, "The square with the
bus, compared across MAP10, MAP22, MAP28, MAP29 and MAP30".)

Reads the built maps out of the package (maps/MAPnn.wad, UDMF TEXTMAP, read as tools/bandcheck.py reads them), puts
every map's square at every time it has into one common frame, MAP22's NOW coordinates (the bus's south-west corner at
(-400, 0), the square's south fence at y -640, the gate x 48..176), and compares the area with the reference at the same
time (REFS: MAP22's square for NOW and THEN, MAP30's for BEFORE and AFTER, where it stands alone; PLAN.md, "The square
with the bus is one place: the reference, and what each map is brought to"). Each map's offset is proved first, by its bus's footprint: a
front end (AJ?USF) and a back end (AJ?USR), each 144 long, 800 apart, at the offset's (-400, 0)..(400, 144).

What is compared (AREA below: the square's ground, the shelter's pavement, the strips before the bus's faces, the
two pockets past its ends, the lane behind it, the gate's passage and the forecourt; and everything on their edges):
- the ground, sampled every 8 (the middle of each 8 x 8 cell): floor and ceiling heights, floor and ceiling flats,
  whether the ceiling is the sky, or no sector (solid);
- the walls: every line cut in pieces of 4 along it, each piece's face as seen from each side: one- or two-sided,
  blocking, and the bands that show (upper where the far ceiling is lower and not both are sky, lower where the far
  floor is higher, middle), each with its picture, its heights, its column at the piece (offset, scale, the line's
  start) and the height its top row stands at (pegging, offset);
- the dressing things by kind, place and angle;
- the pools of lamplight, as the shape of the ground lit over its place's base (only between two times lit at night);
- the bus's footprint as a body: a free outline (no sector inside but the door rooms) or a block (a body to 144).
What is not a difference is in RULES, one line each with its reason. Differences in a run along one wall (the same
two faces piece after piece) or in one patch of ground (the same two values cell after cell) are one entry; each
entry is told in one sentence, with its place in the common frame and both values.

Output: the report, grouped by map, time and part (PARTS), with a count per group: each map at each time against
the reference at that time. --strict: exit status 1 when a group against the reference is not in OWED (the known differences, each with the map, time, part and why it is still there): a
task that brings a map's part into line strikes its entry; one that is struck and comes back fails. --all lists
the entries set aside by RULES too (door places); --quiet prints only the proofs, the summary and what is not
owed. --self-test: the reference NOW (MAP22's) against itself gives nothing, and a lane bench moved by 16 in a copy
is reported once, as a bench moved. --across: MAP22 NOW against MAP22 THEN, the one map at its two times, through the
table THEN -> NOW (tools/square22.py; task square-now): what is left is the level's own at its two times, not the table.

Not a check of the build (tools/build.py does not run it): PLAN.md, the section above, says how it would be hooked in.
"""
import collections
import copy
import hashlib
import math
import os
import re
import struct
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bandcheck import parse, textmap          # noqa: E402

NOW, THEN, BEFORE, AFTER = "NOW", "THEN", "BEFORE", "AFTER"
TIMES = (AFTER, NOW, THEN, BEFORE)

# Each map's square at each time: (map, time, offset of the common frame's (0, 0) in the map, lit at night, what the
# place is). Proved by the bus (prove()); where each comes from:
#   MAP10: its own coordinates (map_hinges10: the bus at (-400, 0)). MAP22 is built on MAP10's (map_dayreturn imports it
#   as `ten`), THEN at + (0, 12288) (map_dayreturn.OFF). MAP28: the last part's frame is MAP22 + (2176, 704)
#   (map_return_square.MX, MY) and the map's THEN is its frame + (0, 4096) (ajarthen.OFF; the part's own NOW is not
#   built): (2176, 5824) in all, PLAN.md's "MAP22's coordinates + (2176, 1728)" plus THEN's 4096. MAP29: THEN at MAP22
#   + (2176, 704) (map_secondfix.MX, MY), NOW's square 8192 north of it (NDX, NDY). MAP30: NOW at MAP22 + (2176, 704)
#   (map_asyouwere.SQ: x 1664..2400, y 64..656), THEN + 8192, BEFORE + 16384, AFTER - 8192 (Times(off=(0, 8192))).
PLACES = [
    ("MAP30", AFTER, (2176, 704 - 8192), True, "AFTER"),
    ("MAP30", NOW, (2176, 704), True, "NOW at night"),
    ("MAP30", THEN, (2176, 704 + 8192), False, "THEN by day"),
    ("MAP30", BEFORE, (2176, 704 + 16384), False, "BEFORE by day"),
    ("MAP10", NOW, (0, 0), True, "NOW at night"),
    ("MAP22", NOW, (0, 0), True, "NOW at night"),
    ("MAP22", THEN, (0, 12288), False, "THEN by day"),
    ("MAP28", THEN, (2176, 704 + 1024 + 4096), True, "THEN at night (the last bus)"),
    ("MAP29", THEN, (2176, 704), True, "THEN at night (by day the same ground: the morning is lit by script)"),
    ("MAP29", NOW, (2176, 704 + 8192), True, "NOW at night, after the turn"),
]
# The reference at each time (PLAN.md, "The square with the bus is one place: the reference, and what each map is
# brought to", 2026-12-13): MAP22's square for NOW and THEN, MAP30's for BEFORE and AFTER, where it stands alone. Every
# other map at a time is compared with the reference at that time.
REFS = {NOW: "MAP22", THEN: "MAP22", BEFORE: "MAP30", AFTER: "MAP30"}

BUS = (-400, 0, 400, 144)                       # the bus's footprint, the common frame
# The area: the square's ground (west wall x -512, the museum; south fence y -640; east x 224), the shelter's pavement,
# the strips before the bus's faces, the pockets and the lane (x -640..640, y -48..448), the gate's passage and the
# forecourt before the street (x -128..224, y -960..-640). Lines on these boxes' edges are in it.
AREA = [(-512, -640, 224, -48), (224, -208, 512, -48), (-640, -48, 640, 448), (-128, -960, 224, -640)]
# The parts of the place, the first box a place lies in names it (x1, y1, x2, y2, closed).
PARTS = [
    ("bus body", [(-404, -4, 404, 148)]),
    ("gate and forecourt", [(-128, -976, 224, -632)]),
    ("north side and depot", [(-656, 432, 656, 464), (400, 368, 528, 448)]),
    ("pockets", [(-656, -56, -400, 192), (400, -56, 656, 192)]),
    ("lane", [(-656, 192, 656, 432)]),
    ("south side", [(-528, -656, 240, -568)]),           # the fence, the kiosk under its canopy
    ("west side", [(-528, -656, -440, -48)]),            # the museum's wall and its porch
    ("east side", [(208, -656, 240, -200), (208, -224, 528, -40)]),   # the first-aid post's wall, the shelter
    ("ground and pools", [(-656, -976, 656, 464)]),
]
PART_ORDER = ["south side", "east side", "west side", "north side and depot", "gate and forecourt", "pockets", "lane",
              "bus body", "ground and pools", "dressing"]

# What is not a difference, and why (each rule is applied where its name is used below).
RULES = [
    ("light", "Light levels are the time's and the hour's (night, day, AFTER's dusk), not the place's: sector light is "
              "not compared. The pools of lamplight are, as a shape: the open ground within 128 of a lamp lit 16 or "
              "more over its part's commonest light, off the bus's footprint and the strips before its faces (lit as "
              "the bus's own), and only between two times lit at night."),
    ("sky", "The sky's picture (day or night) is the time's: only whether a ceiling is the sky, and its height, are "
            "compared."),
    ("one time", "A picture that is the same thing at another time (NOW's rusted fence, THEN's new one) is compared only "
                 "within the same time: every map is compared with the reference at its own time, never across times."),
    ("same picture", "Two names whose pictures are the same bytes (or the same composite in textures.txt) are one "
                     "picture."),
    ("door places", "The level's puzzle: the bus's door places (the openings in its faces, frames, panels and what "
                    "hangs there, the rooms inside the footprint), door things and stands (AjarFrame, AjarDoor and the "
                    "like; a look's body round an open doorway, BusDoorBody), and what lies wholly within 80 of one: such a difference is set aside (--all lists them)."),
    ("plates", "What says where the level's lines go is the level's: the plates over or beside a door of the bus (its "
               "number AJ?N<n>, MAP28's route plates AJ28BP<n>, AJ28BTP, AJ28DN<n>, MAP30's plates AJ30P and the "
               "panels beside its doors with a plate's end on them AJ30K), MAP28's blinds of the lines that "
               "do not run (AJNSHT) and the route board's lamps (AJR<n><m>). On the bus's faces such a plate matches "
               "any picture (a panel with a plate is the panel); elsewhere two pictures of one such kind match (a "
               "lamp lit or dark, another door's number), and against a plain wall they differ."),
    ("play", "Monsters, pick-ups, player starts, teleport landings, ambush spots, script and control things, sound "
             "sources: not dressing, not compared."),
    ("ids", "Line ids, sector tags, specials and their arguments, flags other than blocking: not compared."),
    ("outside", "What lies outside the area (the street beyond the forecourt, the depot's yard, the rooms behind the "
                "fronts, the museum's and the kiosk's insides) is not compared; a front's picture on the area's edge "
                "is."),
    ("bus faces", "The bus's faces and ends are compared by their pictures only: a free bus's are middle textures of "
                  "one-sided lines, a block's lower textures of two-sided ones, and that is the bus body's one entry."),
    ("things", "A thing's arguments (a clock's hour, a look's number) are not compared; MAP29's own classes of MAP22's "
               "posts (Map29Stop, Map29Clock) are matched as AjarTownStand."),
    ("3D floors", "The door rooms' heads (3D floors, control sectors off the map) are the door places'."),
    ("the level's own", "A way or a fixture of the level's puzzle in the place that no other map has (OWN below, each with "
                        "its box and why): what lies wholly within its box (a wall, the ground, a pool of lamplight, a "
                        "thing) is set aside with the door places."),
]
# RULES "the level's own": (map, time, box in the common frame, why)
OWN = [
    ("MAP10", NOW, (376, -312, 456, -200), "MAP10's night room's hole down into the shelter: the way out of the line "
                                           "(its puzzle's walk night -> main; MAP22 has it shut by Doom's stone)"),
    ("MAP22", NOW, (424, 440, 504, 456), "MAP22 NOW's depot gate's sill 56, 8 over THEN's: a big one's bones killed THEN "
                                         "in the lane are a step NOW (map_dayreturn, the depot)"),
] + [(mp, when, box, why) for when in (NOW, THEN) for mp, box, why in (     # MAP30's (task square-30), at both times
    ("MAP30", (280, -216, 520, -200), "MAP30's shelter's back wall: the brass door with LINE 6 over it, where AFTER "
                                      "starts, and the town plan, by day new, NOW forty years old (AJ30M), for the "
                                      "reference's timetable and steel"),
    ("MAP30", (504, -192, 520, -40), "MAP30's route board: its three lines' lamps and their names (AJ30N), the doors "
                                     "of the bus, for the reference's eight"),
    ("MAP30", (40, -664, 184, -648), "MAP30's gateway open at every time (the street walked): no gate THEN, no panel NOW"),
    ("MAP30", (-388, -644, -316, -636), "MAP30's kiosk's shutter handle on its front between the door and the window, "
                                        "where MAP22 has its paper (MAP22's place, east of the window, is frame a's "
                                        "pier here; task map30-secrets)"))] + [
    ("MAP30", NOW, (-64, -712, 48, -672), "MAP30 NOW: the gateway's panel torn down, lying in the forecourt")] + [
    # MAP29's (task square-29, 2026-12-13): what its wait and its secrets need where MAP22 has the plain place
    ("MAP29", THEN, (148, -700, 172, -676), "MAP29's street clock (Map29Clock, the first of the wait's three clocks, "
                                           "its hands from 23.50 to 11.45) on a steel post at MAP22's street clock's "
                                           "place, its face south to the gate's bench where he waits"),
    ("MAP29", THEN, (-132, -852, -124, -780), "MAP29's first-aid post on the forecourt's west front: its niche holds the "
                                              "level's medikits (map_secondfix AID)"),
    ("MAP30", THEN, (-132, -852, -124, -780), "MAP30 THEN: MAP29's first-aid post by day, its niche with its two "
                                              "medikits (task map30-street; map_asyouwere FIRST_AID_FRONT)"),
    ("MAP29", THEN, (-516, -404, -508, -332), "MAP29's museum door shut, no key here: MAP28's face without MAP22's "
                                              "lock plate (AJ28DMD)"),
    ("MAP29", THEN, (284, -212, 356, -204), "MAP29's shelter's brass door shut, no key here: MAP28's face without "
                                            "MAP22's lock plates (AJ28DBD)"),
    ("MAP29", NOW, (-452, -660, -380, -636), "MAP29 NOW's kiosk open: its door gone, its shutter rusted and half "
                                             "fallen, the third counted secret inside (map_secondfix KIOSK_GAP)"),
    # MAP28's (task square-28; set aside since the squares' join, 2026-12-13): the last bus's night, its doors locked
    ("MAP28", THEN, (-388, -644, -316, -636), "MAP28's kiosk's paper: the 13th's (AJ28DKP), the level's date, for "
                                              "MAP22's day's paper (AJJ1P07)"),
    ("MAP28", THEN, (284, -212, 356, -204), "MAP28's shelter's brass door, LINE 6 over it, no lock plates (AJ28DBD): "
                                            "the level's door, the way to the night room is its puzzle's"),
    ("MAP28", THEN, (-516, -404, -508, -332), "MAP28's museum door, locked for the night, without MAP22's lock plate "
                                              "(AJ28DMD)"),
    ("MAP28", THEN, (392, -215, 408, -199), "MAP28's NightClock on the stop's post: the level's clock, the hours of "
                                            "the last bus"),
]

# The known differences against the reference at the time (REFS), by (map, time, part): why each is still there. A task that brings a part into
# line strikes its entry; --strict fails on a group not listed here. (2026-12-13, task square-same: all that was found
# against MAP30; regrouped against MAP22 in task square-now. PLAN.md's sections list each.)
OWED = {
    # NOW: against MAP22 NOW, the reference's area forty years on since task square-now (the houses round it, the sky
    # at 512, the bus a block, the gateway closed by a panel, the street seen over it). MAP10 NOW brought to it in that
    # task (its four entries struck; MAP30 NOW's lane and north side came into line with it too); MAP29 NOW in
    # square-29, MAP30 NOW and THEN in task square-30, MAP28 THEN in square-28 (struck in the squares' join, as MAP29
    # NOW's bus body: MAP22 NOW's and MAP10's two plain panels beside their frames in doors 2 and 7 were carried down
    # from the strip's sky by their wall hook, 80 rows off, and MAP30 NOW had copied them; mended there): all struck,
    # what is left is the level's own (OWN). Empty but for MAP29's light (below): since the squares' join the build runs the check (tools/build.py,
    # --strict), and a difference not listed here fails it
    # MAP29 NOW, since its end is at the shelter (task map29-end-now, 2026-12-23): one light, thing 9800, at the shelter's
    # brass doorway, open here (stone in MAP22 NOW: a door place, set aside), the way up to the level's way out. The rough version's; the finished one gives it a fixture or strikes it with this.
    ("MAP29", "NOW", "dressing"): "the light at the shelter's open doorway, the way to MAP29's way out (rough version)",
}

# --- what is not dressing (RULES "play", "door places") ------------------------------------------------------------
PLAY_TYPES = {1, 2, 3, 4, 11, 14, 9001, 9044, 9070, 9071, 9024, 9025, 9026, 9027, 9028, 9029, 9030, 9031, 9032, 9033,
              9037, 9038, 9039, 9040, 9041, 9042, 9043, 9045, 9046, 9047, 9048, 9049, 9050, 9300, 9200, 9600, 14001,
              14002, 14003, 14004, 14005, 14006, 14007, 14008, 14009, 14010, 14011, 14012, 14013, 14014, 14015, 14016,
              14017, 14018, 14019, 14020, 14021, 14022, 14023, 14024, 14025, 14026, 14027, 14028, 14029, 14030, 14031,
              14032, 14033, 14034, 14035, 14036, 14037, 14038, 14039, 14040, 14041, 14042, 14043, 14044, 14045, 14046,
              14047, 14048, 14049, 14050, 14051, 14052, 14053, 14054, 14055, 14056, 14057, 14058, 14059, 14060, 14061,
              14062, 14063, 14064, 14065, 14066, 14067, 14101, 14102, 14103, 14104, 14105, 14106, 14107, 14108, 14109,
              14110, 14111, 14112, 14113, 14114, 14115, 14116, 14117, 14118, 14119, 14120, 14121, 14122, 14123, 14124,
              14125, 14126, 14127, 14128, 14129, 14130, 14131, 14132, 14133, 14134, 14135, 14136, 14137, 14138, 14139,
              14140, 14141, 14142, 14143, 14144, 14145, 14146, 14147, 14148, 14149, 14150, 14151, 14152, 14153, 14154,
              14155, 14156, 14157, 14158, 14159, 14160, 14161, 14162, 14163, 14164, 14165}
MONSTERS = {3004, 9, 3001, 3002, 58, 65, 69, 3003, 66, 3006, 3005, 67, 68, 71, 64, 16, 7, 84, 72, 88, 89, 87}
GORE = {10, 12, 15, 18, 19, 20, 21, 22, 23, 24, 79, 80, 81}         # what lies about after a fight: the level's play
PICKUPS = {2001, 2002, 2003, 2004, 2005, 2006, 82, 8, 2007, 2008, 2010, 2046, 2047, 2048, 2049, 17, 2011, 2012, 2013,
           2014, 2015, 2018, 2019, 2022, 2023, 2024, 2025, 2026, 2045, 83, 5, 6, 13, 38, 39, 40, 20270}
# Ajar's own things that are the level's puzzle or its machinery, by their class name's beginning or whole (from the
# package's DoomEdNums): doors, frames, stands, the times, voices, causes, scripts' markers.
PLAY_CLASS = re.compile(r"^Ajar(Frame|Door|Then|Stand\b|DoorStand|Voice|Cause|Lever|Target|Mark|Spot|Ambush|Comer|"
                        r"Fallen|Kept|Limbo|Tenant|Sound|Region|Leak|Blank|Key|Hold|Clocked|Note|Plate$|Lodger)|Voice|^Map29(Bench|Leaf)$|"
                        r"^NightLine$|Test|^BusDoorBody$|"              # (what stands round an open doorway of the bus)
                        r"Marker|Trigger|Spawner|Ambush|Limbo|Handler")
DOOR_TYPES = {20001, 20002}                     # AjarFrame, AjarDoor: a wall within DOOR_NEAR of one is a door place
DOOR_NEAR = 80
# Plates and lamps that say what the level's lines do (RULES "plates"): two pictures of one class are one picture.
PLATE_CLASSES = [re.compile(r) for r in (r"^AJ[A-Z]N\d+$",                 # a door's number over it on the bus
                                         r"^AJ(28BP\d+|28BTP|28DN\d+|29BN\d+)$",   # route plates over or beside a door
                                         # MAP30's plates over its bus's doors, and the panels beside a door with the
                                         # plate's ends on them (task map30-street: gfx_asyouwere AJ30P, AJ30K)
                                         r"^AJ30(P[A-Z]\d|K[A-Z]\d[A-Z])$",
                                         r"^AJR\d\d$",                     # the route board's lamps (what runs)
                                         r"^AJNSHT$")]                      # MAP28's blind of a line that does not run


def plate_class(tex):
    for i, r in enumerate(PLATE_CLASSES):
        if tex and r.match(tex):
            return i
    return None


# --- reading -------------------------------------------------------------------------------------------------------
class Pictures:
    """Each picture's size in the world and its identity (RULES "same picture"), from the package."""

    def __init__(self, z):
        self.size, self.ident = {}, {}
        for name in z.namelist():
            low = name.lower()
            if low.startswith(("textures/", "flats/", "patches/")) and low.endswith(".png"):
                data = z.read(name)
                key = name.rsplit("/", 1)[1][:-4].upper()
                w, h = struct.unpack(">II", data[16:24])
                self.size.setdefault(key, (w, h))
                self.ident.setdefault(key, hashlib.sha1(data).hexdigest())
        text = z.read("textures.txt").decode(errors="replace")
        for m in re.finditer(r'(?:WallTexture|Texture|Flat)\s+"?(\w+)"?\s*,\s*(\d+)\s*,\s*(\d+)\s*\{(.*?)\n\}', text, re.S):
            name, w, h, body = m.group(1).upper(), int(m.group(2)), int(m.group(3)), m.group(4)
            xs = re.search(r"XScale\s+([\d.]+)", body)
            ys = re.search(r"YScale\s+([\d.]+)", body)
            self.size[name] = (w / float(xs.group(1)) if xs else w, h / float(ys.group(1)) if ys else h)
            # a composite of one patch at 0, 0 the patch's size is that patch
            patches = re.findall(r'Patch\s+"?(\w+)"?\s*,\s*(-?\d+)\s*,\s*(-?\d+)', body)
            if len(patches) == 1 and patches[0][1:] == ("0", "0") and not xs and not ys \
                    and self.size.get(patches[0][0].upper()) == (w, h):
                self.ident[name] = self.ident.get(patches[0][0].upper(), "p:" + patches[0][0].upper())
            else:
                self.ident[name] = "c:" + hashlib.sha1(re.sub(r"\s+", " ", body).encode()).hexdigest()

    def same(self, a, b):
        if a == b:
            return True
        if a is None or b is None:
            return False
        if plate_class(a) is not None and plate_class(a) == plate_class(b):
            return True
        ia, ib = self.ident.get(a), self.ident.get(b)
        return ia is not None and ia == ib


def ednums(z):
    out = {}
    for block in re.findall(r"DoomEdNums\s*\{(.*?)\}", z.read("mapinfo.txt").decode(errors="replace"), re.S):
        for n, cls in re.findall(r"(\d+)\s*=\s*(\w+)", block):
            out[int(n)] = cls
    return out


DOOM_THINGS = {2028: "lamp (Doom's 2028)", 85: "tall tech lamp", 86: "short tech lamp", 34: "candle", 35: "candelabra",
               44: "tall blue torch", 45: "tall green torch", 46: "tall red torch", 48: "tech column", 2035: "barrel",
               54: "tree", 43: "burnt tree", 47: "stalagmite", 30: "tall green pillar", 32: "tall red pillar",
               70: "burning barrel", 55: "short blue torch", 56: "short green torch", 57: "short red torch"}


class Level:
    """One map's square at one time, in the common frame: lines, sectors, things inside the area's reach."""

    def __init__(self, z, mapname, when, off, night, what, t=None):
        self.map, self.when, self.off, self.night, self.what = mapname, when, off, night, what
        self.name = f"{mapname} {when}"
        t = t if t is not None else parse(textmap(z.read(f"maps/{mapname}.wad")))
        self.t = t
        ox, oy = off
        self.V = [(v["x"] - ox, v["y"] - oy) for v in t["vertex"]]
        self.S = t["sector"]
        self.SD = t["sidedef"]
        reach = (-700, -1000, 700, 520)
        self.lines = []
        for li, ld in enumerate(t["linedef"]):
            a, b = self.V[int(ld["v1"])], self.V[int(ld["v2"])]
            if not (reach[0] <= min(a[0], b[0]) and max(a[0], b[0]) <= reach[2] and reach[1] <= min(a[1], b[1])
                    and max(a[1], b[1]) <= reach[3]):
                continue
            self.lines.append((li, ld, a, b))
        # sectors' edges, for the point-in-sector test (by crossings: a sector's edges are its lines' sides in it)
        edges = collections.defaultdict(list)
        for li, ld in enumerate(t["linedef"]):
            a, b = self.V[int(ld["v1"])], self.V[int(ld["v2"])]
            for s in ("sidefront", "sideback"):
                if s in ld:
                    edges[int(self.SD[int(ld[s])]["sector"])].append((a, b))
        self.edges = {}
        self.boxes = {}
        for si, es in edges.items():
            xs = [p[0] for e in es for p in e]
            ys = [p[1] for e in es for p in e]
            box = (min(xs), min(ys), max(xs), max(ys))
            if box[2] < reach[0] or box[0] > reach[2] or box[3] < reach[1] or box[1] > reach[3]:
                continue
            self.edges[si] = es
            self.boxes[si] = box
        self.grid = collections.defaultdict(list)
        for si, box in self.boxes.items():
            for gx in range(int(box[0] // 64), int(box[2] // 64) + 1):
                for gy in range(int(box[1] // 64), int(box[3] // 64) + 1):
                    self.grid[(gx, gy)].append(si)
        self.things = []
        for th in t.get("thing", []):
            x, y = th["x"] - ox, th["y"] - oy
            if reach[0] <= x <= reach[2] and reach[1] <= y <= reach[3]:
                self.things.append(dict(th, x=x, y=y))

    def sector_at(self, x, y):
        best = []
        for si in self.grid.get((int(x // 64), int(y // 64)), ()):
            b = self.boxes[si]
            if not (b[0] <= x <= b[2] and b[1] <= y <= b[3]):
                continue
            n = False
            for a, c in self.edges[si]:
                if (a[1] > y) != (c[1] > y) and x < a[0] + (y - a[1]) * (c[0] - a[0]) / (c[1] - a[1]):
                    n = not n
            if n:
                best.append(si)
        if not best:
            return None
        # nested sectors (a hole's sector is also inside its surround's outline with even crossings: fine); if two
        # claim the point, the smaller box wins
        return min(best, key=lambda s: (self.boxes[s][2] - self.boxes[s][0]) * (self.boxes[s][3] - self.boxes[s][1]))


def in_box(p, b, pad=0):
    return b[0] - pad <= p[0] <= b[2] + pad and b[1] - pad <= p[1] <= b[3] + pad


def in_area(p, pad=0):
    return any(in_box(p, b, pad) for b in AREA)


def part_of(p):
    for name, boxes in PARTS:
        if any(in_box(p, b) for b in boxes):
            return name
    return "ground and pools"


# --- the bus's footprint proves the offset ---------------------------------------------------------------------------
def prove(lv):
    """The bus's two ends at the footprint's x -400 and 400, each the full 144 at y 0..144, in this level's frame."""
    found = {}
    for li, ld, a, b in lv.lines:
        if a[0] != b[0] or a[0] not in (BUS[0], BUS[2]):
            continue
        for s in ("sidefront", "sideback"):
            if s not in ld:
                continue
            sd = lv.SD[int(ld[s])]
            for part in ("texturemiddle", "texturebottom"):
                tex = sd.get(part, "")
                if re.match(r"^AJ.US[FR]$", tex):
                    found.setdefault((a[0], tex[-1]), []).append((min(a[1], b[1]), max(a[1], b[1]), tex))
    ok = []
    for x, end in ((BUS[0], "F"), (BUS[2], "R")):
        segs = sorted(found.get((x, end), []))
        lo = min((s[0] for s in segs), default=None)
        hi = max((s[1] for s in segs), default=None)
        covered = sum(s[1] - s[0] for s in {(s[0], s[1]) for s in segs})
        ok.append(lo == BUS[1] and hi == BUS[3] and covered == BUS[3] - BUS[1])
    livery = {s[2][2] for segs in found.values() for s in segs}
    return all(ok), "".join(sorted(livery))


# --- the ground --------------------------------------------------------------------------------------------------
CELL = 8


def cells():
    seen = set()
    for x1, y1, x2, y2 in AREA:
        for x in range(x1, x2, CELL):
            for y in range(y1, y2, CELL):
                c = (x + CELL / 2, y + CELL / 2)
                if c not in seen:
                    seen.add(c)
                    yield c


def ground(lv):
    """{cell: (floor, ceiling, floor flat, ceiling flat or SKY, light, sector)} or None where no sector is."""
    out = {}
    for c in cells():
        si = lv.sector_at(*c)
        if si is None:
            out[c] = None
            continue
        s = lv.S[si]
        sky = s.get("textureceiling") == "F_SKY1"
        out[c] = (s.get("heightfloor", 0.0), s.get("heightceiling", 0.0), s.get("texturefloor", "-"),
                  "SKY" if sky else s.get("textureceiling", "-"), s.get("lightlevel", 160), si)
    return out


def ground_text(v, pics=None):
    if v is None:
        return "solid (no sector)"
    f, c, ft, ct = v[:4]
    if ct == "SKY":
        return f"floor {f:g} {ft}, open to the sky at {c:g}"
    return f"floor {f:g} {ft}, ceiling {c:g} {ct}"


def ground_same(pics, a, b):
    if a is None or b is None:
        return a is None and b is None
    return a[0] == b[0] and a[1] == b[1] and pics.same(a[2], b[2]) and (a[3] == b[3] == "SKY" or (
        a[3] != "SKY" and b[3] != "SKY" and pics.same(a[3], b[3])))


def pools(lv, g, lamps):
    """The cells lit over their place's base near a lamp (RULES "light": the shape only): the base is the commonest
    light of the open ground in each part; a cell counts within 128 of a lamp, off the bus's footprint."""
    by = collections.defaultdict(collections.Counter)
    for c, v in g.items():
        if v is not None and v[3] == "SKY" and not in_box(c, BUS):
            by[part_of(c)][v[4]] += 1
    base = {p: cnt.most_common(1)[0][0] for p, cnt in by.items()}
    strips = [(BUS[0], BUS[1] - 48, BUS[2], BUS[1]), (BUS[0], BUS[3], BUS[2], BUS[3] + 48)]   # lit as the bus's own
    return {c for c, v in g.items() if v is not None and v[3] == "SKY" and part_of(c) in base and not in_box(c, BUS)
            and not any(in_box(c, b) for b in strips)
            and v[4] >= base[part_of(c)] + 16 and any(abs(c[0] - x) <= 128 and abs(c[1] - y) <= 128 for x, y in lamps)}


# --- the walls ---------------------------------------------------------------------------------------------------
PIECE = 4


def flags_block(ld):
    return bool(ld.get("blocking") or ld.get("blockplayers") or ld.get("blockeverything"))


def side_view(lv, pics, ld, mine, other, start, p, d):
    """The face of side `mine` at the point p (d: its distance from the side's start), seen from its own sector:
    (one-sided, blocking, bands) with bands (part, picture, lo, hi, column, top row's height)."""
    sd = lv.SD[int(ld[mine])]
    s = lv.S[int(sd["sector"])]
    f, c = s.get("heightfloor", 0.0), s.get("heightceiling", 0.0)

    def col(part, tex):
        w = pics.size.get(tex, (None, None))[0]
        ox = sd.get("offsetx", 0.0) + sd.get("offsetx_" + part, 0.0)
        sx = sd.get("scalex_" + part, 1.0)
        if not w:
            return None
        return round((ox + d * sx) % (w / 1.0), 1) % round(w, 1)

    def row(part, tex, ref):
        h = pics.size.get(tex, (None, None))[1]
        sy = sd.get("scaley_" + part, 1.0)
        oy = sd.get("offsety", 0.0) + sd.get("offsety_" + part, 0.0)
        if not h:
            return None
        return round((ref + oy / sy) % (h / sy), 1)

    bands = []
    if other not in ld:
        tex = sd.get("texturemiddle", "-")
        h = pics.size.get(tex, (0, 0))[1] / sd.get("scaley_mid", 1.0)
        ref = f + h if ld.get("dontpegbottom") else c
        bands.append(("wall", tex, f, c, col("mid", tex), row("mid", tex, ref)))
        return (True, True, tuple(bands))
    o = lv.S[int(lv.SD[int(ld[other])]["sector"])]
    of, oc = o.get("heightfloor", 0.0), o.get("heightceiling", 0.0)
    sky = s.get("textureceiling") == "F_SKY1" and o.get("textureceiling") == "F_SKY1"
    tex = sd.get("texturetop", "-")
    if c > oc and not sky and tex != "-":
        h = pics.size.get(tex, (0, 0))[1]
        ref = c if ld.get("dontpegtop") else oc + h
        bands.append(("upper", tex, max(oc, f), c, col("top", tex), row("top", tex, ref)))
    tex = sd.get("texturebottom", "-")
    if of > f and tex != "-":
        ref = c if ld.get("dontpegbottom") else of
        bands.append(("lower", tex, f, min(of, c), col("bottom", tex), row("bottom", tex, ref)))
    tex = sd.get("texturemiddle", "-")
    if tex != "-":
        h = pics.size.get(tex, (0, 0))[1] / sd.get("scaley_mid", 1.0)
        top = (max(f, of) + h if ld.get("dontpegbottom") else min(c, oc)) + sd.get("offsety", 0.0) + \
            sd.get("offsety_mid", 0.0)
        bands.append(("middle", tex, round(max(max(f, of), top - h), 1), round(min(min(c, oc), top), 1),
                      col("mid", tex), None))
    if not bands and not flags_block(ld):
        return None
    return (False, flags_block(ld), tuple(bands))


def faces(lv, pics):
    """{(axis, fixed, along, facing): view} for every piece of PIECE along each line in the area, each side;
    and {key: line index} to find door places."""
    out, which = {}, {}
    for li, ld, a, b in lv.lines:
        if a[0] == b[0]:
            axis, fixed, lo, hi = "v", a[0], min(a[1], b[1]), max(a[1], b[1])
        elif a[1] == b[1]:
            axis, fixed, lo, hi = "h", a[1], min(a[0], b[0]), max(a[0], b[0])
        else:
            axis = None
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        if axis is None:                                  # a slanting line: one piece, keyed by its ends
            if not in_area(mid, 8):
                continue
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            for mine, other, st in (("sidefront", "sideback", a), ("sideback", "sidefront", b)):
                if mine in ld:
                    key = ("d", tuple(sorted([a, b])), 0, mine == "sidefront")
                    out[key] = side_view(lv, pics, ld, mine, other, st, mid, L / 2)
                    which[key] = li
            continue
        # front side: on the right of v1 -> v2; facing = where its own sector lies
        dx, dy = b[0] - a[0], b[1] - a[1]
        right = (dy, -dx)                                  # the normal to the right
        n = int(round((hi - lo) / PIECE))
        for k in range(n):
            u = lo + PIECE * k
            p = (fixed, u + PIECE / 2) if axis == "v" else (u + PIECE / 2, fixed)
            if not in_area(p, 0.5):
                continue
            for mine, other, st in (("sidefront", "sideback", a), ("sideback", "sidefront", b)):
                if mine not in ld:
                    continue
                nx, ny = right if mine == "sidefront" else (-right[0], -right[1])
                facing = ("E" if nx > 0 else "W") if axis == "v" else ("N" if ny > 0 else "S")
                d = math.hypot(p[0] - st[0], p[1] - st[1])
                key = (axis, fixed, u, facing)
                v = side_view(lv, pics, ld, mine, other, st, p, d)
                if v is not None or key not in out:
                    out[key] = v
                which[key] = li
    return {k: v for k, v in out.items() if v is not None}, which


def piece_point(key):
    axis, fixed, u, _ = key
    if axis == "v":
        return (fixed, u + PIECE / 2)
    if axis == "h":
        return (u + PIECE / 2, fixed)
    (a, b) = fixed
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def band_text(bd, show_place=False):
    part, tex, lo, hi, colm, rowh = bd
    s = f"{tex} {lo:g}..{hi:g}"
    if part != "wall":
        s = f"{part} " + s
    if show_place:
        s += f" (column {colm if colm is not None else '?'}, its top row at {rowh if rowh is not None else '?'})"
    return s


def view_text(v, show_place=False, bus=False):
    if v is None:
        return "no wall"
    one, block, bands = v
    if not bands:
        return "an open line" + (", blocking" if block else "")
    s = ", ".join(band_text(b, show_place) for b in bands)
    if bus:
        return s
    if one:
        return "a wall " + s
    return s + (", blocking" if block and not any(b[0] == "middle" for b in bands) else "") + \
        (" (blocking)" if block and any(b[0] == "middle" for b in bands) else "")


def view_same(pics, a, b, place=True, bus=False):
    if a is None or b is None:
        return a is None and b is None
    if not bus and (a[0] != b[0] or a[1] != b[1]):
        return False
    ba, bb = a[2], b[2]
    if bus:                                              # RULES "bus faces": the pictures only
        ba = tuple(x for x in ba if x[1] != "-")
        bb = tuple(x for x in bb if x[1] != "-")
    if len(ba) != len(bb):
        return False
    for x, y in zip(ba, bb):
        if not bus and x[0] != y[0]:
            return False
        plate = bus and (plate_class(x[1]) is not None or plate_class(y[1]) is not None)
        if not (plate or pics.same(x[1], y[1])) or abs(x[2] - y[2]) > 0.5 or abs(x[3] - y[3]) > 0.5:
            return False
        if place and plate_class(x[1]) is None:
            for i in (4, 5):
                if x[i] is not None and y[i] is not None and abs(x[i] - y[i]) > 0.6:
                    return False
    return True


# --- the dressing ------------------------------------------------------------------------------------------------
def dressing(lv, names):
    out = []
    for th in lv.things:
        ty = int(th["type"])
        cls = names.get(ty) or DOOM_THINGS.get(ty) or f"thing {ty}"
        if ty in PLAY_TYPES or ty in MONSTERS or ty in PICKUPS or ty in GORE or ty in DOOR_TYPES or PLAY_CLASS.search(cls):
            continue
        if ty >= 32000:
            continue
        if not in_area((th["x"], th["y"]), 16):
            continue
        out.append((KIND_ALIAS.get(cls, cls), th["x"], th["y"], int(th.get("angle", 0)) % 360, ()))
    return out


# One kind of thing by two classes in two maps (MAP29's own of MAP22's): matched as one kind. A thing's arguments (a
# clock's hour, a look's number) are not compared (RULES "things").
KIND_ALIAS = {"Map29Stop": "AjarTownStand (a post at the stop)", "AjarTownStand": "AjarTownStand (a post at the stop)",
              "Map29Clock": "AjarTownStand (a post at the stop)"}


def door_spots(lv):
    return [(th["x"], th["y"]) for th in lv.things if int(th["type"]) in DOOR_TYPES]


# --- comparing ---------------------------------------------------------------------------------------------------
class Entry:
    def __init__(self, part, box, text, kind, door=False, pics_differ=True):
        self.part, self.box, self.text, self.kind, self.door = part, box, text, kind, door
        self.pics_differ = pics_differ


def fmt_span(lo, hi):
    return f"{lo:g}..{hi:g}" if lo != hi else f"{lo:g}"


def where(axis, fixed, lo, hi):
    if axis == "v":
        return f"x {fixed:g}, y {fmt_span(lo, hi)}"
    return f"y {fixed:g}, x {fmt_span(lo, hi)}"


FACING = dict(N="its north face (seen from the north)", S="its south face (seen from the south)",
              E="its east face (seen from the east)", W="its west face (seen from the west)")


def compare(ref, oth, pics, names, data):
    """The entries of `oth` against `ref` (both Level), each a sentence."""
    gr, go = data[ref.name]["ground"], data[oth.name]["ground"]
    fr, fo = data[ref.name]["faces"], data[oth.name]["faces"]
    doors = door_spots(ref) + door_spots(oth)
    own = [b for mp, when, b, why in OWN if (mp, when) in ((ref.map, ref.when), (oth.map, oth.when))]
    out = []
    R = ref.name

    def in_own(box):                                    # the whole entry within a box of the level's own
        return any(b[0] <= box[0] and box[2] <= b[2] and b[1] <= box[1] and box[3] <= b[3] for b in own)

    def near_door(box):                                 # the whole entry within DOOR_NEAR of a door's or frame's thing,
        return any(dx - DOOR_NEAR <= box[0] and box[2] <= dx + DOOR_NEAR and dy - DOOR_NEAR <= box[1]   # or within
                   and box[3] <= dy + DOOR_NEAR for dx, dy in doors) or in_own(box)                    # the level's own

    # the bus body (RULES "bus faces"): what fills the footprint, door rooms aside
    def body(g):
        n = collections.Counter()
        for c, v in g.items():
            if in_box(c, BUS):
                n["void" if v is None else "body" if v[0] >= 144 else "room"] += 1
        return "a block: a body to 144 under the sky" if n["body"] > n["void"] else \
            "a free outline: no body, the footprint solid but for the door rooms"
    if body(gr) != body(go):
        sky = lambda g: collections.Counter(v[1] for c, v in g.items() if v and v[3] == "SKY").most_common(1)[0][0]
        out.append(Entry("bus body", BUS, f"the bus is {body(go)} (the sky over the place mostly at {sky(go):g}); {R}: "
                         f"{body(gr)} (the sky at {sky(gr):g})", "body", pics_differ=True))

    # the ground, in two layers: the floor (height and flat, or solid) and over it (the sky's height, or a ceiling)
    def floor_text(v):
        return "solid (no sector)" if v is None else f"floor {v[0]:g} {v[2]}"

    def over_text(v):
        return f"open to the sky at {v[1]:g}" if v[3] == "SKY" else f"a ceiling at {v[1]:g} {v[3]}"
    for layer in ("floor", "over"):
        diff = {}
        for c in gr:
            if in_box(c, BUS):
                continue
            a, b = gr[c], go[c]
            if layer == "floor":
                if (a is None) != (b is None) or (a and (a[0] != b[0] or not pics.same(a[2], b[2]))):
                    diff[c] = (floor_text(b), floor_text(a), part_of(c))
            elif a is not None and b is not None:
                if not (a[1] == b[1] and (a[3] == b[3] == "SKY" or (a[3] != "SKY" and b[3] != "SKY"
                                                                     and pics.same(a[3], b[3])))):
                    diff[c] = (over_text(b), over_text(a), part_of(c))
        for comp in patches(diff):
            xs = [c[0] for c in comp]
            ys = [c[1] for c in comp]
            box = (min(xs) - CELL / 2, min(ys) - CELL / 2, max(xs) + CELL / 2, max(ys) + CELL / 2)
            vo, vr, part = diff[comp[0]]
            size = len(comp) * CELL * CELL
            small = layer == "floor" and size <= 8192 and any(
                re.match(r"floor (\d+)", v) and 0 < int(re.match(r"floor (\d+)", v).group(1)) <= 64 for v in (vo, vr))
            if small and part in ("ground and pools", "lane", "pockets", "gate and forecourt"):
                part = "dressing"
            text = f"{layer_word(layer)} x {box[0]:g}..{box[2]:g}, y {box[1]:g}..{box[3]:g} ({size:g} square): {vo}; {R}: {vr}"
            out.append(Entry(part, box, text, "ground", near_door(box), pics_differ=True))

    # the pools (RULES "light"): only between two times lit at night
    if ref.night and oth.night:
        pr, po = data[ref.name]["pools"], data[oth.name]["pools"]
        d = {c: ("lit", "not", "ground and pools") for c in po - pr}
        d.update({c: ("not", "lit", "ground and pools") for c in pr - po})
        for comp in patches(d):
            if len(comp) < 4:
                continue
            xs = [c[0] for c in comp]
            ys = [c[1] for c in comp]
            box = (min(xs) - CELL / 2, min(ys) - CELL / 2, max(xs) + CELL / 2, max(ys) + CELL / 2)
            mine = d[comp[0]][0] == "lit"
            text = (f"x {box[0]:g}..{box[2]:g}, y {box[1]:g}..{box[3]:g}: "
                    + (f"a pool of lamplight here ({len(comp) * 64} square); {R}: none" if mine else
                       f"no pool of lamplight; {R}: a pool here ({len(comp) * 64} square)"))
            out.append(Entry("ground and pools", box, text, "pool", in_own(box), pics_differ=True))

    # the walls: runs of pieces along one line, one face, in one part, with the same two views
    keys = set(fr) | set(fo)
    bad, k_any = {}, {}
    for k in keys:
        a, b = fr.get(k), fo.get(k)
        p = piece_point(k)
        bus = in_box(p, BUS, 0.5)
        if bus:
            if k[0] == "h" and p[1] in (BUS[1], BUS[3]) and k[3] == ("S" if p[1] == BUS[1] else "N"):
                if not (p[0] <= BUS[0] + 48 or p[0] >= BUS[2] - 48 or ((p[0] - BUS[0] - 48) // 64) % 2 == 1):
                    continue                              # RULES "door places": a door's place in a face
            elif not (k[0] == "v" and p[0] in (BUS[0], BUS[2]) and k[3] == ("W" if p[0] == BUS[0] else "E")):
                continue                                  # inside the footprint: the door rooms
        if view_same(pics, a, b, bus=bus):
            continue
        part = "bus body" if bus else part_of(p)
        if view_same(pics, a, b, place=False, bus=bus):
            bad[k] = (part, "shift", shift_text(pics, a, b, R), "")
        else:
            bad[k] = (part, "pics", view_text(b, bus=bus), view_text(a, bus=bus))
        k_any[(k[0], k[1], k[3], bad[k])] = (a, b)
    runs = collections.defaultdict(list)
    for k, v in bad.items():
        runs[(k[0], k[1], k[3], v)].append(k[2])
    for (axis, fixed, facing, (part, how, vo, vr)), us in runs.items():
        us.sort()
        spans = []
        if axis == "d":
            spans = [(0, 0)]
        else:
            start = prev = us[0]
            for u in us[1:]:
                if u != prev + PIECE:
                    spans.append((start, prev + PIECE))
                    start = u
                prev = u
            spans.append((start, prev + PIECE))
        for lo, hi in spans:
            if axis == "d":
                (a, b) = fixed
                box = (min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
                place = f"the slanting line ({a[0]:g}, {a[1]:g})-({b[0]:g}, {b[1]:g}), {'one' if facing else 'the other'} face"
            else:
                box = (fixed, lo, fixed, hi) if axis == "v" else (lo, fixed, hi, fixed)
                place = where(axis, fixed, lo, hi) + ", " + FACING[facing]
            p = part
            edge = any(box[0] == box[2] == b[0] or box[0] == box[2] == b[2] or box[1] == box[3] == b[1]
                       or box[1] == box[3] == b[3] for b in AREA)
            if p in ("ground and pools", "lane", "pockets", "gate and forecourt") and not edge and low_view(k_any[(axis, fixed, facing, (part, how, vo, vr))]):
                p = "dressing"
            what = vo if how == "shift" else f"{vo}; {R}: {vr}"
            e = Entry(p, box, f"{place}: {what}", "wall", near_door(box) and p != "bus body", pics_differ=how == "pics")
            e.place, e.what, e.facing, e.one_none = place, what, facing, "no wall" in (vo, vr)
            out.append(e)

    # the dressing things
    dr, do = list(data[ref.name]["dressing"]), list(data[oth.name]["dressing"])
    for th in list(do):
        if th in dr:
            dr.remove(th)
            do.remove(th)
    moved = []
    for th in list(do):
        cands = [r for r in dr if r[0] == th[0] and math.hypot(r[1] - th[1], r[2] - th[2]) <= 128]
        if cands:
            r = min(cands, key=lambda r: math.hypot(r[1] - th[1], r[2] - th[2]))
            dr.remove(r)
            do.remove(th)
            moved.append((th, r))
    for th, r in moved:
        what = []
        if (th[1], th[2]) != (r[1], r[2]):
            what.append(f"at ({th[1]:g}, {th[2]:g}); {R}: at ({r[1]:g}, {r[2]:g})")
        if th[3] != r[3]:
            what.append(f"facing {th[3]}; {R}: {r[3]}")
        if th[4] != r[4]:
            what.append(f"args {list(th[4])}; {R}: {list(r[4])}")
        out.append(Entry("dressing", (th[1], th[2], th[1], th[2]), f"{th[0]} " + ", ".join(what), "thing",
                         in_own((th[1], th[2], th[1], th[2])) and in_own((r[1], r[2], r[1], r[2])),
                         pics_differ=True))      # (a moved thing: both its places within one)
    for th in do:
        out.append(Entry("dressing", (th[1], th[2], th[1], th[2]),
                         f"{th[0]} at ({th[1]:g}, {th[2]:g}) facing {th[3]}; {R}: none there", "thing",
                         in_own((th[1], th[2], th[1], th[2])), pics_differ=True))
    for r in dr:
        out.append(Entry("dressing", (r[1], r[2], r[1], r[2]),
                         f"no {r[0]}; {R}: one at ({r[1]:g}, {r[2]:g}) facing {r[3]}", "thing",
                         in_own((r[1], r[2], r[1], r[2])), pics_differ=True))
    merged = merge(out)
    for e in merged:                                     # an object moved whole: say so first
        if e.kind == "object":
            mv = moved_by(gr, go, e.box)
            if mv:
                e.text = f"a raised object (a bench, a planter) moved by ({mv[0]:+g}, {mv[1]:+g}) on {R}'s place, " + e.text
    return merged


def moved_by(gr, go, box, reach=64):
    """(dx, dy) when the raised ground (floors 1..64) in and near box is the reference's moved by it, else None."""
    def raised(g):
        out = set()
        for c, v in g.items():
            if v is not None and 0 < v[0] <= 64 and box[0] - reach <= c[0] <= box[2] + reach \
                    and box[1] - reach <= c[1] <= box[3] + reach:
                out.add((c[0], c[1], v[0], v[2]))
        return out
    r, o = raised(gr), raised(go)
    if not r or not o or len(r) != len(o):
        return None
    rx = min((c[0], c[1]) for c in r)
    ox = min((c[0], c[1]) for c in o)
    dx, dy = ox[0] - rx[0], ox[1] - rx[1]
    if (dx, dy) != (0, 0) and {(c[0] + dx, c[1] + dy, c[2], c[3]) for c in r} == o:
        return (dx, dy)
    return None


def layer_word(layer):
    return "the ground," if layer == "floor" else "over the ground,"


def low_view(views):
    """Both faces' bands (where there are any) stand under 64: a bench's, a planter's, a kerb's side."""
    hs = [bd[3] for v in views if v for bd in v[2]]
    return bool(hs) and max(hs) <= 64


def shift_text(pics, a, b, R):
    """The same pictures, laid otherwise: how far, band by band."""
    out = []
    for x, y in zip(a[2], b[2]):
        w, h = pics.size.get(x[1], (None, None))
        bits = []
        if x[4] is not None and y[4] is not None and abs(x[4] - y[4]) > 0.6:
            dc = (y[4] - x[4]) % w
            dc = dc - w if dc > w / 2 else dc
            bits.append(f"its columns {dc:+g} on {R}'s")
        if x[5] is not None and y[5] is not None and abs(x[5] - y[5]) > 0.6:
            dr = (y[5] - x[5]) % h
            dr = dr - h if dr > h / 2 else dr
            bits.append(f"its rows {dr:+g} on {R}'s")
        if bits:
            out.append(f"{band_text(y)} laid otherwise, " + " and ".join(bits))
    return "; ".join(out) or "the same pictures laid otherwise"


def merge(entries):
    """The bus's faces each one entry (its panels listed); the dressing's ground and low walls in one place one entry
    (the walls kept only where their pictures differ: their heights follow from the ground)."""
    out = [e for e in entries if not (e.part == "bus body" and e.kind == "wall") and e.part != "dressing"]
    faces = collections.defaultdict(list)
    for e in entries:
        if e.part == "bus body" and e.kind == "wall":
            faces[e.facing].append(e)
    names = dict(S="the south face (the stop's side)", N="the north face (the lane's side)", W="the front end (west)",
                 E="the back end (east)")
    for face, es in faces.items():
        es.sort(key=lambda e: (e.box[0], e.box[1]))
        box = (min(e.box[0] for e in es), min(e.box[1] for e in es), max(e.box[2] for e in es), max(e.box[3] for e in es))
        bits = [(f"x {fmt_span(e.box[0], e.box[2])}" if face in "SN" else f"y {fmt_span(e.box[1], e.box[3])}") + ": " +
                e.what for e in es]
        out.append(Entry("bus body", box, f"{names[face]}, {len(es)} pieces: " + " | ".join(bits), "wall",
                         pics_differ=any(e.pics_differ for e in es)))
    shifts = collections.defaultdict(list)
    for e in list(out):
        if e.kind == "wall" and not e.pics_differ and hasattr(e, "place"):
            out.remove(e)
            shifts[e.part].append(e)
    for part, es in shifts.items():
        es.sort(key=lambda e: (e.box[1], e.box[0]))
        box = (min(e.box[0] for e in es), min(e.box[1] for e in es), max(e.box[2] for e in es), max(e.box[3] for e in es))
        out.append(Entry(part, box, f"the same pictures laid at other columns or rows, {len(es)} runs: " +
                         " | ".join(f"{e.place}: {e.what.split(' laid otherwise, ', 1)[-1]}" for e in es), "shift",
                         any(e.door for e in es), pics_differ=False))
    dress = [e for e in entries if e.part == "dressing" and e.kind != "thing"]
    things = [e for e in entries if e.part == "dressing" and e.kind == "thing"]
    left = list(range(len(dress)))
    near = lambda a, b: a.box[0] - 40 <= b.box[2] and b.box[0] - 40 <= a.box[2] and a.box[1] - 40 <= b.box[3] \
        and b.box[1] - 40 <= a.box[3]                   # (a bench's two faces are 32 apart)
    while left:
        i = left.pop(0)
        comp, stack = [dress[i]], [dress[i]]
        while stack:
            e = stack.pop()
            for j in list(left):
                if near(e, dress[j]):
                    left.remove(j)
                    comp.append(dress[j])
                    stack.append(dress[j])
        box = (min(e.box[0] for e in comp), min(e.box[1] for e in comp), max(e.box[2] for e in comp),
               max(e.box[3] for e in comp))
        ground_ = [e for e in comp if e.kind == "ground"]
        keep = ground_ + [e for e in comp if e.kind == "wall" and (not ground_ or e.pics_differ and
                                                                    not e.one_none and not low_heights_only(e))]
        out.append(Entry("dressing", box, f"at x {box[0]:g}..{box[2]:g}, y {box[1]:g}..{box[3]:g}: " +
                         " | ".join(e.text for e in keep), "object", any(e.door for e in comp),
                         pics_differ=any(e.pics_differ for e in comp)))
    return out + things


def low_heights_only(e):
    """A dressing wall whose two sides name the same pictures (its heights differ only)."""
    if ": " not in e.text:
        return False
    rest = e.text.split(": ", 1)[1]
    parts = rest.split(f"; ")
    pics_ = [re.findall(r"\b(AJ\w+|[A-Z][A-Z0-9_]{3,7})\b", p) for p in parts]
    return len(pics_) == 2 and set(pics_[0]) == set(pics_[1])


def dress_part(th):
    return "dressing"


def patches(diff):
    """Connected patches (4-neighbours) of cells with the same two values."""
    left = set(diff)
    out = []
    while left:
        c = left.pop()
        comp, stack = [c], [c]
        while stack:
            x, y = stack.pop()
            for n in ((x + CELL, y), (x - CELL, y), (x, y + CELL), (x, y - CELL)):
                if n in left and diff[n] == diff[c]:
                    left.remove(n)
                    comp.append(n)
                    stack.append(n)
        comp.sort()
        out.append(comp)
    out.sort(key=lambda comp: comp[0])
    return out


# --- the report --------------------------------------------------------------------------------------------------
def analyse(lv, pics, names):
    g = ground(lv)
    f, _ = faces(lv, pics)
    dr = dressing(lv, names)
    lamps = [(d[1], d[2]) for d in dr if "lamp" in d[0].lower()]
    return dict(ground=g, faces=f, pools=pools(lv, g, lamps) if lv.night else set(), dressing=dr)


def load(pk3):
    z = zipfile.ZipFile(pk3)
    pics, names = Pictures(z), ednums(z)
    parsed = {}
    levels = []
    for mapname, when, off, night, what in PLACES:
        if mapname not in parsed:
            parsed[mapname] = parse(textmap(z.read(f"maps/{mapname}.wad")))
        levels.append(Level(z, mapname, when, off, night, what, t=parsed[mapname]))
    return z, pics, names, levels


def group(entries):
    g = collections.OrderedDict()
    for p in PART_ORDER:
        g[p] = [e for e in entries if e.part == p and not e.door]
    return g


def report(pairs, show_all=False, out=sys.stdout, owed_check=True):
    """pairs: [(ref Level, other Level, entries)]. Returns the groups against the reference not in OWED."""
    unowed = []
    for ref, oth, entries in pairs:
        is_ref = (lambda lv: False) if not owed_check else globals()["is_ref"]
        g = group(entries)
        n = sum(len(v) for v in g.values())
        doors = [e for e in entries if e.door]
        print(f"\n=== {oth.name} ({oth.what}) against {ref.name}: {n} differences"
              + (f", {len(doors)} more at door places or the level's own (set aside)" if doors else ""), file=out)
        print("    " + ", ".join(f"{p} {len(v)}" for p, v in g.items() if v), file=out)
        for p, es in g.items():
            if not es:
                continue
            owed = OWED.get((oth.map, oth.when, p)) if is_ref(ref) else None
            if is_ref(ref) and owed is None:
                unowed.append((oth.map, oth.when, p))
            print(f"  -- {p}: {len(es)}" + (f"   [owed: {owed}]" if owed else
                                            "   [NOT IN OWED]" if is_ref(ref) else ""), file=out)
            for e in sorted(es, key=lambda e: (e.kind != "body", e.box[1], e.box[0], e.kind)):
                print(f"     {oth.name}, {p}, {e.text}", file=out)
        if show_all and doors:
            print("  -- set aside (door places, the level's own):", file=out)
            for e in doors:
                print(f"     {oth.name}, {e.part}, {e.text}", file=out)
    return unowed


def is_ref(lv):
    return lv.map == REFS[lv.when]


def run(pk3, strict=False, show_all=False, quiet=False):
    z, pics, names, levels = load(pk3)
    print(f"squarecheck: {pk3}; the common frame is MAP22's NOW coordinates")
    by = {lv.name: lv for lv in levels}
    for lv in levels:
        ok, livery = prove(lv)
        print(f"  {lv.name:10} offset ({lv.off[0]}, {lv.off[1]}): the bus's ends at x -400 and 400, y 0..144 "
              + (f"found (livery {livery})" if ok else "NOT FOUND"))
        if not ok:
            print(f"squarecheck: {lv.name}'s offset is not proved by its bus")
            return 2
    data = {lv.name: analyse(lv, pics, names) for lv in levels}
    pairs = []
    for when in TIMES:
        ref = by.get(f"{REFS[when]} {when}")
        for lv in levels:
            if lv.when == when and lv is not ref and ref:
                pairs.append((ref, lv, compare(ref, lv, pics, names, data)))
    if not quiet:
        print("\nWhat is not a difference:")
        for name, why in RULES:
            print(f"  {name}: {why}")
    unowed = report(pairs, show_all, out=open(os.devnull, "w") if quiet else sys.stdout)
    if quiet:
        unowed = [(o.map, o.when, p) for r, o, es in pairs if is_ref(r) for p, v in group(es).items()
                  if v and (o.map, o.when, p) not in OWED]
    owed_seen = {(o.map, o.when, p) for r, o, es in pairs if is_ref(r) for p, v in group(es).items() if v}
    struck = sorted(set(OWED) - owed_seen)
    print(f"\nsummary: " + "; ".join(f"{o.name} against {r.name} {sum(len(v) for v in group(es).values())}"
                                     for r, o, es in pairs))
    if struck:
        print("OWED entries with nothing left to differ (strike them): " + ", ".join(f"{m} {w} {p}" for m, w, p in struck))
    if unowed:
        print("not in OWED: " + ", ".join(f"{m} {w} {p}" for m, w, p in unowed))
    return 1 if strict and unowed else 0


class AcrossTime:
    """The pictures across two times (--across): a picture THEN and the picture the table (tools/square22.py, TABLE,
    now_of) gives NOW in its place are one picture; otherwise as Pictures."""

    def __init__(self, pics):
        import square22
        self.pics, self.now_of = pics, square22.now_of
        self.size, self.ident = pics.size, pics.ident

    def same(self, a, b):
        if self.pics.same(a, b):
            return True
        n = self.now_of(a) if a else None
        if not n or b is None:
            return False
        if "AJBN*" in n and re.match(r"^AJBN\d$", b):
            return True
        return b in n or any(self.pics.same(x, b) for x in n)


# --across: what MAP22 is at its two times that is not the table (each box in the common frame, and why); and RULES
# "same picture" across the table: the same pictures laid at other columns or rows (a NOW picture of another size, or
# laid by world position where THEN's is laid from its line's start) are the table's, and set aside
ACROSS_OWN = [
    ((-448, -640, -384, -640), "the kiosk's door: NOW MAP10's bolted door (its secret), THEN shut, a plain wall"),
    ((288, -208, 352, -208), "the shelter's brass door: THEN the way up to the night room (keys 3 and 4), NOW MAP10's "
                             "brass frame with Doom's stone in it"),
    ((48, -656, 176, -656), "the gate's closing: THEN MAP29's iron bars (160 high), NOW the fence's panel as high as the "
                            "fence (the table)"),
]


def across(pk3, show_all=False):
    """--across: MAP22 NOW against MAP22 THEN through the table THEN -> NOW (task square-now; PLAN.md, "The square NOW:
    the same place forty years on"): what is left is not the table's. RULES as for one time, but "one time": the
    pictures are matched by the table, the dressing things the table has gone (square22.THINGS) are taken out of THEN's,
    and the pools are not compared (THEN by day)."""
    import square22
    z, pics, names, levels = load(pk3)
    then = next(lv for lv in levels if lv.map == "MAP22" and lv.when == THEN)
    now = next(lv for lv in levels if lv.map == "MAP22" and lv.when == NOW)
    for lv in (then, now):
        if not prove(lv)[0]:
            print(f"squarecheck: {lv.name}'s offset is not proved by its bus")
            return 2
    data = {lv.name: analyse(lv, pics, names) for lv in (then, now)}
    gone = {KIND_ALIAS.get(names.get(k, ""), names.get(k)) for k, v in square22.THINGS.items() if v is None}
    taken = [d for d in data[then.name]["dressing"] if d[0] in gone]
    data[then.name]["dressing"] = [d for d in data[then.name]["dressing"] if d[0] not in gone]
    es = compare(then, now, AcrossTime(pics), names, data)
    for e in es:
        if not e.pics_differ or any(b[0] <= e.box[0] and e.box[2] <= b[2] and b[1] <= e.box[1] and e.box[3] <= b[3]
                                    for b, why in ACROSS_OWN):
            e.door = True
    print(f"squarecheck --across: {pk3}; MAP22 NOW against MAP22 THEN through the table (tools/square22.py); "
          f"gone NOW and taken out of THEN's dressing: {len(taken)} things ({', '.join(sorted(gone))})")
    print("Set aside: the same pictures laid at other columns or rows (the table's), and the level's own at its two "
          "times:\n" + "\n".join(f"  x {b[0]}..{b[2]}, y {b[1]}..{b[3]}: {why}" for b, why in ACROSS_OWN))
    report([(then, now, es)], show_all, owed_check=False)
    n = sum(len(v) for v in group(es).values())
    print(f"\nsummary: MAP22 NOW against MAP22 THEN through the table {n}")
    return 0


def self_test(pk3):
    """The reference NOW (MAP22's) against itself gives nothing; a lane bench moved by 16 in a copy is reported once."""
    z, pics, names, levels = load(pk3)
    ref = next(lv for lv in levels if lv.map == REFS[NOW] and lv.when == NOW)
    d = {ref.name: analyse(ref, pics, names)}
    same = compare(ref, ref, pics, names, d)
    assert not same, f"{ref.name} against itself: {len(same)} differences: {[e.text for e in same[:3]]}"
    t = copy.deepcopy(ref.t)
    # a bench: the sectors over the lane's ground with floors 1..64 (seat, ends, back) that touch the first one found
    # (y 304..336); every vertex of its outline moves 16 east
    ox, oy = ref.off
    V = [(v["x"] - ox, v["y"] - oy) for v in t["vertex"]]
    sec_v = collections.defaultdict(set)
    for ld in t["linedef"]:
        for k in ("sidefront", "sideback"):
            if k in ld:
                sec_v[int(t["sidedef"][int(ld[k])]["sector"])] |= {int(ld["v1"]), int(ld["v2"])}
    low = {si: vs for si, vs in sec_v.items() if 0 < t["sector"][si].get("heightfloor", 0) <= 64
           and all(in_area(V[v]) and 192 < V[v][1] < 432 for v in vs)}
    assert low, f"no bench found in {ref.name}'s lane"
    first = min(low, key=lambda si: min(V[v] for v in low[si]))
    vs, grown = set(low[first]), True
    while grown:
        grown = False
        for si, w in low.items():
            if w & vs and not w <= vs:
                vs |= w
                grown = True
    pts = [V[v] for v in vs]
    for v in vs:
        t["vertex"][v]["x"] += 16
    moved = Level(z, ref.map, NOW, ref.off, ref.night, "a bench moved by 16 east", t=t)
    moved.name = f"{ref.name} (a bench moved)"
    d[moved.name] = analyse(moved, pics, names)
    es = [e for e in compare(ref, moved, pics, names, d) if not e.door]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    # (since task square-now the reference's lane lies in pools of lamplight, and the bench's pieces in a pool are lit:
    # moved with it, their light is a pool's patch moved too)
    es = [e for e in es if not (e.kind == "pool" and min(xs) - 8 <= e.box[0] and e.box[2] <= max(xs) + 24
                                and min(ys) - 8 <= e.box[1] and e.box[3] <= max(ys) + 8)]
    print(f"the bench x {min(xs):g}..{max(xs):g}, y {min(ys):g}..{max(ys):g} moved 16 east: {len(es)} entries")
    for e in es:
        print(f"  {e.part}: {e.text}")
    parts = {e.part for e in es}
    assert parts == {"dressing"}, f"the bench's move is reported under {parts}"
    assert all(min(xs) - 8 <= e.box[0] and e.box[2] <= max(xs) + 24 for e in es), "an entry away from the bench"
    assert "moved by (+16, +0)" in es[0].text, "the entry does not say the bench moved"
    print("self-test: passed")
    return 0


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pk3 = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "ajar.pk3")
    if "--self-test" in sys.argv:
        return self_test(pk3)
    if "--across" in sys.argv:
        return across(pk3, show_all="--all" in sys.argv)
    return run(pk3, strict="--strict" in sys.argv, show_all="--all" in sys.argv, quiet="--quiet" in sys.argv)


if __name__ == "__main__":
    sys.exit(main())
