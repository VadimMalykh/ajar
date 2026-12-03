"""MAP25's AFTER, look 1, "Left to the weather" (tools/look25_after.py applies it; PLAN.md, "Look: MAP25's AFTER, the
board"). The walls AFTER stay today's (the Doom look NOW's taken regions wear, gfx_look25_1's), with forty years of
weather laid over them, in the IWAD's names only (nothing drawn: gfx_look25_after_1.py is the art hook's stub):

  * about a third of the floor of each room of the hall, of the spine's roofed stretches (H, G, B, A) and of each
    wing has lost its ceiling to the sky, in ragged patches (smooth noise over the level, so neighbouring cells go
    together; never a fire door's leaf, a frame's recess, a door's alcove, a tagged or thin cell);
  * under every open sky (those, C to F, the machine hall, the court and the yards) the floor is earth, grass or
    mud (FLOORS), and the walls of a room under it some of them vine-grown, cracked or mossy (WEATHER, by region,
    to go with the wall beside it); beside a hole, indoors, water has pooled on some floors (POOL; its height as it
    was, no harm in it);
  * dead trees and stumps under the sky, a big dead tree or two in the court (decor25.zs KINDS, never solid); the
    tech lamps and columns NOW's taken look leaves AFTER are gone, the lamp cells of the ceilings dark;
  * daylight under the holes (look25_after.SKY_LIGHT), the cells beside a hole lighter by SPILL, the rooms between
    as dim as AFTER is today (DIM).


HOW TO WRITE ANOTHER AFTER LOOK (tools/look25_after_2.py, _3.py: no shared file changes)
=========================================================================================
Copy this file to tools/look25_after_<n>.py; if the look draws its own art, copy tools/gfx_look25_after_1.py to
tools/gfx_look25_after_<n>.py too. Build and shoot it:
    AJAR_QUICK=1 AJAR_AFTER25=<n> AJAR_AFTER25_SKY=1 AJAR_OUT=build/a<n>.pk3 ./build.sh
    tools/board25a_shots.sh <n> build/a<n>.pk3            (the board, MODE=30; the page: tools/board25a_page.sh)
    tools/look25_after_compare.py build/before.pk3 build/a<n>.pk3    (nothing moved; what AFTER changed, by kind)
The base (the sky and its air, the machine hall roofless and dead, the plates, notices and clocks that survive, the
doors' third age) comes with every look and wins over it: a look never names a fire door's notice or a letter plate.

What a look module may hold (all optional; look25_after.Look reads them):
  REGIONS   region name -> {role: texture}; DEFAULT what a region leaves out. Region names: hall, lodge, A..H (the
            spine), src (the vestibule, the throat, the passage), night (the night room), machine (the machine hall
            and its post), W1, E1, E2, W3, E3, W4, E4, ST, NS (the wings), court, wells, yards (outside). Roles, as
            gfx_look25_1's (a role left out: today's, the Doom look 1 AFTER wears now):
              wall    the walls a room's cells own (their one-sided lines, the faces over and under openings)
              step    a step's face;  floor, ceil  the flats;  lamp  the ceiling of a lamp cell (-> ceil)
              trim, jamb, panel   the pieces NOW's look cuts (16 at corners; 64 beside doors and frames; 64 at
                      96..160 of every 256): AFTER is cut there too, only where the look names the role
              pic64, pic128, pics {picture kind: texture}   what stands where a picture hangs NOW (cut AFTER too)
              light   a number, or a function today's light -> light (roofed cells; under the sky: sky_light)
              sky_light  the light under the open sky (default look25_after.SKY_LIGHT[sky])
              air     the sector colour (default look25_after.AIR[sky]; surfaces only, never the doors' sprites)
              ajar    {Ajar's name: new name}: look 3's, by the name NOW's twin shows untaken (AJI<part>3 and the
                      like); applied before the roles, so `wall` etc. are not needed where `ajar` covers them
  AJAR      {Ajar's name: new name} for every region (a region's own `ajar` wins)
  dress(A, mine) -> str   anything else, on `mine` (the sectors AFTER of the groups set to this look), through A
            (look25_after.AfterLook):
              A.sectors(group=, region=)  A.rname[i], A.group[i], A.centre[i] (NOW's coordinates), A.mid(i), A.box(i)
              A.can_open(i), A.open(i)     a ceiling to the sky (never a leaf, a recess, an alcove, a tagged cell)
              A.flat(i, floor=, ceil=), A.wall(i, tex), A.side(i, tex), A.light(i, v), A.color(i, rgb)
              A.rename_owned(i, old, new)  a line texture on the parts sector i owns (as the map has it now)
              A.piece(p, q, tex)           cut a one-sided wall AFTER and dress the piece
              A.decor(x, y, sprite), A.remove_decor(sprites)    Doom's decorations (decor25.zs KINDS)
              A.neighbours(i), A.is_leaf(i), A.is_lamp(i), A.under_sky(i), A.noise(x, y, scale, seed), A.rnd(*key)
              A.leaf_rename[name] = new    the fire doors' leaves AFTER further aged (the base's AJ0BOLT, AJ0TRIM)
            The string it returns goes into the build's figures. Every IWAD name used through A is checked against
            doom2.wad by the build's second step and precached with MAP25.
  gfx_look25_after_<n>.make(out, S)   its own art: out["textures/NAME.png"], out["flats/NAME.png"]; names of at most
            8 letters, a prefix of the look's own (look 3: AJ1 is free), derived from Ajar's own art only (gfx.unpng
            of out[...]); never a copy of the IWAD's. S is lv.AFTERSPEC (S["A"] the AfterLook, S["sky"]).
Limits (PLAN.md): nothing moves (no floor or ceiling height, line, special, tag the game reads, solid thing, monster
or item); NOW and THEN untouched; the colour doors keep their colours; no walked floor that reads as harmful.
"""

DEFAULT = {}
REGIONS = {}            # the walls stay today's: no roles

SHARE = 1 / 3           # of a room's floor opened to the sky (by area)
OPEN_REGIONS = {"hall", "lodge", "A", "B", "G", "H", "W1", "E1", "E2", "W3", "E3", "W4", "E4", "ST", "NS"}
WEATHER = {             # region -> the walls under the sky (with the wall beside it: gfx_look25_1's)
    "hall": "BROVINE2", "lodge": "BROVINE2", "machine": "GRAYVINE", "src": "GSTVINE1", "night": "GSTVINE2",
    **{s: "GSTVINE1" for s in "ABCDEFGH"},
    "W1": "BROVINE2", "E1": "GSTVINE2", "E2": "BROVINE2", "W3": "GSTVINE2", "E3": "BROVINE2", "W4": "GRAYVINE",
    "E4": "ZIMMER5", "ST": "BROVINE2", "NS": "BROVINE2", "court": "ZIMMER8", "wells": "ZIMMER5", "yards": "ZIMMER8",
}
FLOORS = ("RROCK16", "RROCK19", "RROCK19", "GRASS2")     # under the sky, by the noise: earth, grass on earth, grass
MUD = "MFLR8_2"
POOL = "FWATER1"        # water pooled beside a hole (no harm: Doom's own water)
DIM = 0                 # the roofed rooms between the holes: as dim as AFTER is today (24 darker was black)
SPILL = 24              # the cells beside a hole: daylight spilled in
GONE = ("TLP2", "ELEC", "COLU", "TLMP")      # the tech lamps and columns: gone
MIN_SIDE = 48           # a cell thinner than this keeps its ceiling


def dress(A, mine):
    mine = set(mine)
    opened = open_holes(A, mine)
    sky = [i for i in mine if A.under_sky(i)]
    hole_set = set(opened)
    # the floors under the sky; the walls under it
    walls = 0
    for i in sky:
        x, y = A.mid(i)
        if str(A.secs[i]["ftex"]).startswith("AJ0"):          # the machine's own (the dais, the ducts)
            continue
        n = A.noise(x, y, 192, 11)
        A.flat(i, floor=FLOORS[min(len(FLOORS) - 1, int(n * len(FLOORS)))])
        w = WEATHER.get(A.rname[i])
        if w and not A.is_leaf(i) and A.can_dress_wall(i) and (i in hole_set or A.noise(x, y, 160, 12) > 0.42):
            A.wall(i, w)
            walls += 1
    # beside the holes, indoors: water pooled, mud at a hole's edge; the light
    pools = 0
    near = set()
    for i in opened:
        for k in A.neighbours(i):
            if k in mine and not A.under_sky(k):
                near.add(k)
    for k in sorted(near):
        s = A.secs[k]
        if A.is_leaf(k) or s.get("lift") or s.get("special") or s.get("id") or not A.wide(k):
            continue
        r = A.rnd("pool", k)
        if r < 0.45 and not str(s["ftex"]).startswith(("AJ", "F_SKY")):
            A.flat(k, floor=POOL)
            pools += 1
        elif r < 0.6 and not str(s["ftex"]).startswith(("AJ", "F_SKY")):
            A.flat(k, floor=MUD)
    dark = 0
    for i in mine:
        s = A.secs[i]
        if A.under_sky(i) or A.is_leaf(i):
            continue
        if A.is_lamp(i):                                       # the lamps out: a plain ceiling, no brighter
            plain = [A.secs[k] for k in A.neighbours(i) if k in mine and not A.is_lamp(k) and not A.under_sky(k)]
            if plain:
                A.flat(i, ceil=plain[0]["ctex"])
                s["light"] = plain[0]["light"]
            dark += 1
        A.light(i, s["light"] + SPILL if i in near else max(80, s["light"] - DIM))
    # Doom's tech lamps and columns gone; dead trees and stumps under the sky
    gone = A.remove_decor(GONE)
    trees = 0
    for i in sorted(sky):
        if str(A.secs[i]["ftex"]).startswith("AJ0") or A.is_leaf(i):
            continue
        b = A.box(i)
        if b[2] - b[0] < 96 or b[3] - b[1] < 96:
            continue
        r = A.rnd("tree", i)
        x, y = A.mid(i)
        x += round((A.rnd("tx", i) - 0.5) * (b[2] - b[0] - 64))
        y += round((A.rnd("ty", i) - 0.5) * (b[3] - b[1] - 64))
        if A.group[i] == "outside" and r < 0.3:
            A.decor(x, y, "TRE2" if r < 0.1 else "TRE1")
            trees += 1
        elif A.group[i] != "outside" and r < 0.3:
            A.decor(x, y, "TRE1" if r < 0.12 else "SMIT")
            trees += 1
    return (f"{len(opened)} ceilings opened, {walls} cells' walls weathered, {pools} pools, {dark} lamp cells out, "
            f"{gone} of Doom's lamps and columns gone, {trees} trees and stumps")


def open_holes(A, mine):
    """About SHARE of each room's floor (by area) to the sky, the cells the noise puts lowest: ragged patches."""
    opened = []
    by_region = {}
    for i in mine:
        if A.rname[i] in OPEN_REGIONS and A.can_open(i) and A.wide(i):
            by_region.setdefault(A.rname[i], []).append(i)
    for r, cells in sorted(by_region.items()):
        total = sum(A.area(i) for i in cells)
        cells.sort(key=lambda i: A.noise(*A.mid(i), scale=224, seed=hash_name(r)))
        got = 0
        for i in cells:
            if got >= total * SHARE:
                break
            A.open(i)
            opened.append(i)
            got += A.area(i)
    return opened


def hash_name(s):
    return sum(ord(c) * (k + 1) for k, c in enumerate(s))
