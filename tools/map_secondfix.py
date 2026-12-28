"""MAP29 "Second Fix", stage 0: the ground (PLAN.md, "MAP29"). The places, walkable, at night, with no doors and no
puzzle things yet: a later stage adds the doors, the wait on the bench, the morning and the fight.

The night of the 13th in the town THEN (forty years before NOW), at peace, nobody about. The High Street runs south
from MAP22's square, closed by the Institute's notice; the safe deposit (MAP01's building, new) stands at its far end.
One time only: no AjarThen, no copies.

Coordinates. MAP22's square is drawn where MAP28 draws it THEN: MAP22's coordinates + (2176, 704) (MX, MY, as
map_return_square.Z), so that its pieces are drawn by map_return_square's own helpers. Everything else is in this map's
own coordinates (x east, y north):

  the square   (scenery, never entered) MAP22's square at night as MAP28 ends: x 1664..2400, y 64..656, its south
               fence at y 64 (the notice x 1984..2048 on it, square side), the shelter x 2400..2688, y 496..656 with
               the timetable and the route board, the stop's post and clock at (2384, 472), bus 10 x 1776..2576, y
               704..848 (its south face y 704; door 4 x 2208..2272, its blind up: DOOR4), the pockets past its ends
               (x 1600..1776 and 2576..2752, 64 narrower than MAP22's; the west one with an outer part x 1536..1600,
               y 656..752 against the museum), the lane y 896..1152 behind a fence at y 896
               (seen, not entered). The square's walls are 144 high; over its south side (west of the street), its
               east side (the first-aid post, the shelter, the east pocket's south wall) and its west side (the
               museum, the west pocket's south wall) stand houses to 512, their fronts 8 in from the walls (the kiosk
               under a projecting storey, the shelter as an arcade, the museum's porch its entrance bay); the sky at
               512 over the open ground, at 144 only round the bus, at the pockets' outer walls and in the lane (THE
               SKY OVER THE SQUARE, Vadim's notes of 2026-12-10 and 11). Not drawn: MAP22's stair and night room (the
               shelter's brass door is a shut face on its wall), the blinds' voices, the depot's wicket (wall). From
               the street the square's east wall (MAP22's, with the first-aid post) hides the shelter's inside; the
               bus, door 4 and the stop's post at the shelter's mouth are seen through the gate.
  the fence    y 64, x 2048..2400 between the square and the street: two-sided, the fence's panels (AJJ1QF0) as a
               blocking middle texture; THE GATE x 2224..2352 in it (GATE), iron bars (AJ8XG), shut for good; the
               notice's second copy (AJJ1P00) on the fence x 2144..2208, west of the gate.
  the forecourt  x 2048..2400, y -256..64, floor 0 (slabs): the street's closed end before the gate (its bench x
               2232..2344, y -176..-144, facing north to the gate, gone 2026-12-16).
  the street   x 2048..2400 (352 between the fronts), y -2944..-256: carriageway x 2128..2320 (floor 0), pavements
               x 2048..2128 and 2320..2400 (floor 8, kerbs). Lamps lit (2028, tid LAMP_TID), the fronts dark.
               The player starts at START standing on the forecourt, facing the gate. A lamp by the gate's west end.
  east side    the night room (ajarmap.way_home for VIOLET, no grille, no only) x 2480..2800, y -256..0 (floor 0),
               entered by a hall x 2400..2752, y -368..-272 from the street (its mouth 400 from the gate) and an
               opening x 2624..2752, y -272..-256 in its south wall; VIOLET's far side (205) in its west end (its
               recess to x 2416), the brass frame (190) in its east end (to x 2864, clear of the yard at 2880).
               The telephone exchange's shut front x 2400, y -1104..-656 (MAP09's front, AJ9Y1), its porch x
               2400..2432, y -912..-784 with the shut door (x 2436..2440 in its reveals x 2432..2444), y -880..-816
               and its sign. Behind it (the second version) THE CALL OFFICE x 2444..2588, y -1088..-672 (CALL_BOX,
               MAP09's look: two call boxes on its north wall, the counter x 2492..2588, y -928..-896, the bench under
               the office clock on its south wall), its stray place (270) in the east wall y -880..-816 (to x 2622,
               clear of the yard's balcony at 2624); its floor before that the first secret (CALL_SECRET); the front
               door opens from inside only (CALL_DOOR_TAG) and shuts by itself.
               The archway to the houses' yard: covered x 2400..2528, then an alley under the sky x 2528..2848, y
               -1280..-1184, into MAP04's wash house porch.
               The houses' roof x 2416..3584, y -1744..-1472 (ROOF, 320), its parapet over the street x 2400..2416.
               In it (the second version) THE LIGHT WELL x 3408..3568, y -1616..-1472 (WELL), floor 0, under the sky,
               its kerb 16 wide at 336 round three sides (x 3392..3584, y -1632..-1472): the second secret. In its
               north wall, to the stair's foot, a bolted door x 3440..3504 (WELL_GATE_TAG) and a barred window x
               3408..3432; over the door a bulkhead lamp (BULKHEAD, map29.zs Map29Bulkhead) and its light's pool on
               the floor round the armour (POOL_AT, Map29Pool). The skylight x 3264..3456, y -1744..-1680 (until then
               y -1712..-1648). The fitters' plank walk (WALK, 2 high, 48 wide) from the stair's top south, east and
               south to the lantern's stair, the work lamp (WORK_LAMP, LAMP_TID) by its end.
               The safe deposit's front x 2480, y -2944..-2048 (the pavement wider there, x 2400..2480), its porch x
               2400..2480, y -2832..-2464 under the sign (to -2608 until 2026-12-10); north of the wicket on it the
               pier y -2600..-2520 again (2026-12-14: the porch's bench, there from 2026-12-10, went in the fourth
               version), RED's pattern's stub in it, the board VAULT OPENS 11.45 A.M. on its face and the safe
               deposit's clock on the porch's edge, a lamp before it. Before the great doors
               the fitters' board DOORS / BY THE ROOF (TRAIL), the arrow up the street; the same board south of the
               archway's mouth and in the yard by the stair's door (THE WAY IN FOR A DOOR, below).
  west side    the department store (MAP08, DX8/DY8 = (1600, -2304) from MAP08's coordinates): its front x 2048, y
               -1264..-256 (AJ8Y3, show windows with their blinds down AJ29W1, W2), the dock doorway x 1984..2048, y -688..-560 (128) into
               the dock x 1088..1984, y -784..-464 (MAP08's, under the sky), and from the dock a doorway x 1072..1088,
               y -624..-528 into the fitting shop x 560..1072, y -1168..-400 (MAP08's, its benches). RACK: three
               places on its east wall x 1048..1072, y -1080..-768 (a plinth 8 high, four posts 96), PATTERN_SHOP
               the bare wall x 984..1048 at y -400 (frame 111's place in MAP08). MAP08's lever (the grille's) is
               plain wall (its picture too, since 2026-12-16), its key cage, grille and the squeeze to the showroom are not here; its crate by the
               dock's south wall is carried to the wall (no slot behind it).
               The building site behind a hoarding x 2032..2048, y -2304..-1792 (144 high, the notice on it): the
               site x 1792..2032 (SITE). The second version: entered by a squeeze (500) through the hoarding at y
               -2240..-2192 (SITE_GAP); in it a wall's first courses x 1880..1896, y -2240..-1856 with a stone pier
               y -2160..-1936 and in the pier the site frame (SITE_FRAME 160, its mouth y -2080..-2016 facing east,
               its plate on the north jamb), the fitters' trestle x 1952..1976, y -2192..-2096 with BLANK IV
               (BLANK4_AT) and BLANK V (BLANK5_AT, the third version), the site lamp, planks and bricks behind the wall. On the street's side a scaffold board
               stood against the hoarding's north panel by the gap (SITE_PLANK x 2048..2052, y -2186..-2172, 126 high).
  the yard     MAP04's yard, its balcony, roof, loft and light well (scenery), DX4/DY4 = (2880, -1344): yard x
               2880..4416, y -1344..-192. The stair to the roofs: from the yard's south front x 3408..3504 (y -1344)
               into a stairwell x 2800..3504, y -1456..-1360, 16 steps of 20 west up to 320, out at x 2800..2896 onto
               the roof (y -1472).
  the safe deposit  MAP01's building, new, at SD = (2496, -2880) from MAP01's coordinates (MAP01's (0, 0) is the
               hall's south-west corner). In MAP01's coordinates:
               the hall x 0..768, y 0..640 (ceiling 336, HALL_LOOK). BAY_HALL south wall x 352..416 and beside it
               PATTERN_HALL x 256..320 (its tag x 208..240), the niches with candelabra either side; the runner
               from the bay north to a cross from x 352 to the well's gap (no arm west: the west wall is plain).
               The great doors in the west wall y 64..192, shut for good; the wicket (a squeeze) y 208..256 to the
               porch. The rail at x 768 with a gap y 256..384 (HALL_GAP): a drop of 192 into the well, one way.
               (Until 2026-12-10 the pattern was on the west wall, y 288..352, behind whoever walks east to the gap:
               Vadim carried the last blank down uncut. Now it is beside the bay where BLUE is hung, and faces
               whoever drops from the gallery's gap.)
               NOTICES: a fitters' board DOORS / DOWN ONLY at each of the three drops (the lantern's lip, the
               gallery's gap, the hall's gap), facing whoever comes to the lip (map29.zs Map29Notice).
               the well x 768..1024, y 0..640, floor -192; its stair (WELL_STAIR) x 960..1024 up 192 from y 160 to
               the landing y 416..512 (floor 0), through a gap in the lobby's rail at x 1024; the rest railed.
               the lobby x 1024..1280, y 0..640: BAY_LEDGE south wall x 1120..1184, the strongroom door (sector tag
               VAULT_DOOR_TAG) in its east wall y 256..384 with the clock over it, the fitters' rack on its north
               wall x 1104..1280 (RACK_POSTS: three posts 16 wide and 72 high; its stands went with the third version,
               its west post at 1024 with stage 3), the gangway raised on end at its west edge x 1024..1040, y 256..384.
               THE ROOF STAIR (stage 3, 2026-12-16): a squeeze in the lobby's north wall x 1032..1080, a landing, 20
               steps of 16 north (x 1024..1088, y 704..1104) up to 320, a head as the lantern's stair's onto the roof
               at y 1136, empty hands only, both ways; STAFF / TO THE ROOF on the wall beside the squeeze (ROOF_SIGN).
               the vault x 1312..1632, y 160..480 (AJSAFE), VIOLET_LEANS on its east wall.
               the gallery x 0..768, y 640..832, floor 160: its rail at y 640 with one gap x 320..448 (GALLERY_GAP: a
               drop of 160 into the hall), PATTERN_GALLERY north wall x 352..416, BAY_GALLERY west wall y 704..768.
               the lantern x 448..688, y 848..1024, floor 256 (glazed), open to the gallery by the lip x 480..656
               (a drop of 96, one way); a stair x 496..640 up to the roof (y 1136 = the roof's south edge); beside
               it the narrow stair x 704..768 from the gallery (a squeeze in its north wall x 712..760, a landing
               48 deep, four steps of 24, a landing y 976..1024 at 256) into the lantern's east side (empty hands).
               the service stair: a squeeze in the hall's south wall x 704..752, a landing, a narrow stair x
               752..960 at y -112..-16 down to the well's floor (x 960..1024, into the well by its south wall).

The ways: street, dock, fitting shop, yard and roofs are one ground, walked both ways with a door. Roof to gallery by
the lantern's drop; gallery to hall by the gallery's gap; hall to well by the hall's gap; well and lobby (and the vault,
later) one ground. Out of the gallery, the hall and the well/lobby only with empty hands: the lantern's stair, the
wicket, the service stair (and since stage 3 the roof stair, lobby and roofs both ways).

Night and day: every sector under the open sky has OUTDOOR_TAG (or it among its moreids); every outdoor lamp (2028:
the street's, the square's, the dock's, the yard's) has the thing id LAMP_TID. Sky AJ7SKY, music AJM_ENS4
(src/mapinfo.txt), the night's light as MAP28's square (144, the lamps' pools as MAP10's).

Ids of this map: line ids 205 (VIOLET's far side), 190, 590 (way_home), 500 (squeezes), 153 and 253 (the turn's
doorway: NOW's frame end, THEN's far end), GATE_ID 2994, the patterns 150, 151, 152 and the bays 104, 102, 105 (stage 2;
gone in the fourth version: see map_secondfix_v4 for its ids);
sector tags OUTDOOR_TAG 2990, VAULT_DOOR_TAG 2992, NOW_SKY_TAG 2988 (NOW's square: its own night), DOOR4_SHUT_TAG 2989
(door 4's shutter THEN); thing ids LAMP_TID 2991, VOICE_TID 2996, SHEET_TID 2997 (BENCH_TID 2995, SHELTER_VOICE_TID 2999, PORCH_BENCH_TID 2998
and the stands 301, 302, 303 until the fourth version). PUZZLE: stage 2. The second version (2026-12-11): line ids SITE_FRAME 160 (its
AjarFrame thing the same), 270 (the call office's stray place: ajarmap.STRAY_ID), 271 (the cold store's, the third version); sector tags TRESTLE_TAG 2982 (the
trestle's 3D floor), CALL_DOOR_TAG 2983 (the call office's front door), WELL_GATE_TAG 2984 (the light well's bolted
door). Secrets (special 1024, one sector each): the call office's CALL_SECRET, the light well's floor, NOW's kiosk,
the market's cold store (map_secondfix_town.COLD_SECRET).

NOW's square (Vadim's second play, 2026-12-10: "What's this? Draft?", of the painted night through door 4): MAP22's NOW
square with the old bus standing free in it (its two faces, its ends, the ground past them, the strip behind it and the
lane behind that, MAP22's NOW: its benches, posters and lamps, the low brick piece under the depot's gate; the bus gate's
leaf down and the gate from the lane Doom's stone, shut for good: Vadim's fourth play, 2026-12-11; the kiosk, the
shelter with the stop's post and clock, the lamps, the fence), at MAP22 + (NDX, NDY), 8192 north of THEN's
square: every way out of it shut (the other bus doors stone or a shut face, the museum's and the shelter's doors
walls), no frame in it, no pick-up but the kiosk's (the second version: the kiosk open, its shutter half fallen, a
megasphere in it, the third secret), its own night (NOW_SKY_TAG, SKY1 by a sky transfer: it stays night when the
level's sky goes to day). Door 4 of bus 10 THEN and the old bus's door 4 NOW are one fixed doorway (ajarmap's, as
MAP22's and MAP26's), shut by a shutter THEN until the turn.

Stage 1, the morning (THE MORNING below; src/zscript/map29.zs): VIOLET leans in the vault behind the time lock; three
clocks stand at 23.50; USE at the bench twice and the night goes in ten seconds (the light up to MAP22's day, its sky,
the clocks' hands, the lamps out, bus 10's blinds up); at 11.45 the strongroom door opens and the clocked door is hung
in door 4 (the turn); two seconds on the gate comes down and the first of three waves walks out of the bus. Taking
VIOLET brings MAP01's own company at MAP01's places and more on the way back.

Stage 2, the night's work (THE NIGHT'S WORK below; the fitter's lab's rules, src/zscript/fitter.zs): three blanks in the
fitting shop's rack, three patterns, three bays, the fitters' rack of three stands in the lobby, the works order over the
fitters' bench; PUZZLE. The stop's clock in the square goes with the level's clocks (map29.zs Map29Stop).

The way in for a door told by things (2026-12-11, PLAN.md "MAP29: the way in told by things; the works order; small
mends"): the fitters' trail (TRAIL: boards at the porch, the archway, the stair's door), the plank walk over the roof
with the work lamp at its end (WALK, WORK_LAMP), DOORS / DOWN ONLY at the lantern's lip as before. The works order a
job table: each door, the pattern it is cut at, the bay it is hung in, the way in (gfx_secondfix.order_sheet). Small
mends: the lamps put out show no lit glass by day (map29.zs Map29LampOut), the hoarding's scaffold board a body
(SITE_PLANK), the light well lit (BULKHEAD, POOL_AT). Nothing of the model or the puzzle changed.
"""
import ajarmap
import look_busdoor
from ajarmap import VIOLET, RED, BLUE, GREEN, PLAIN_DOOR
from udmf import Map, rect, MONSTERS
import budget
import map_return_square as SQ
import map_hinges1 as H1
import map_hinges4 as H4
import map_hinges8 as H8
import gfx_store
import gfx_exchange
import gfx_square
import pinkyard22
import square22
import ajarthen
import backrooms as XR
import map_secondfix_v4 as V4

m = Map()
MEASURE = []

OUTDOOR_TAG, LAMP_TID, VAULT_DOOR_TAG = 2990, 2991, 2992
STOP_T = 20574                          # map29.zs Map29Stop: the stop's post in the square, its clock as the level's
LAMP = 2028
NIGHT_LIGHT = 144                       # MAP28's square at night (map_return_depot.LIGHT["lane"])
SKY_TOP = 512                           # the street's sky: every outdoor place but the square is open to 512
OPEN = dict(ceil=SKY_TOP, ctex="F_SKY1")

# --- the look's names (MAP22's look 1, Working Day, as MAP28 writes it THEN) --------------------------------------
ASPHALT, SLABS = SQ.ASPHALT, SQ.SLABS
FENCE = SQ.FENCE
NOTICE = SQ.POSTERS[0][2]               # the Institute's notice on the fence (AJJ1P00)
KERB = "AJ28DKB"                        # a stone kerb (MAP28's)
GATE_BARS = "AJ8XG"                     # MAP08's iron gate, shut for the night
HOUSES_W, HOUSES_E = "AJ8XS", "AJ9XS"   # the town's fronts (MAP08's and MAP09's houses across the way), 640 from 512 down
STORE = "AJ8Y3"                         # MAP08's front (look 3)
BLIND, BLIND_SLOT = "AJ29W1", "AJ29W2"  # its show windows shut for the night: the blind down; stopped short (gfx_secondfix)
EXCH, EXCH_WIN, EXCH_PORCH = "AJ9Y1", "AJ9YB1", "AJ9YP1"    # MAP09's front (look 1)
YARD_FRONT = f"AJ4Y{H4.LOOK}W"          # MAP04's houses' front (look 1), 512
PASSAGE4 = H4.PASSAGE                   # MAP04's gate passage
FACADE = "AJ29SF"                       # the safe deposit's stone front (gfx_secondfix)
SIGN_SD, SIGN_EX = "AJ29S1", "AJ29S2"   # SAFE DEPOSIT, TELEPHONE EXCHANGE (gfx_secondfix)
GREAT_OUT, GREAT_IN = "AJ29GO", "AJ29GI"
CLOCK_FACE, GANGWAY = "AJ29CK", "AJ29GW"
SOFFIT = SQ.SOFFIT
m.align |= gfx_store.aligned(H8.LOOK) | gfx_store.ALWAYS | gfx_exchange.aligned("1") | {FACADE, "AJ29PR"}
m.align |= {BLIND, BLIND_SLOT}

PICKUPS = set(budget.AMMO) | set(budget.HEAL) | set(budget.ARM) | set(budget.WEAP) | {83, 2022, 2024, 2025, 2026, 2045,
                                                                                       5, 6, 13, 38, 39, 40}
GORE = {10, 12, 15, 18, 19, 20, 21, 22, 23, 24, 79, 80, 81}
TORCHES = {44, 45, 46, 55, 56, 57}
BARREL = 2035


def cut_line(a, b, **k):
    m.cut(a, b)
    m.line(a, b, **k)


def pools(spots, base, box):
    return SQ.pools(spots, base, box)


def plain(a, b):
    """The line a-b does nothing (an excerpt's lever, MAP28's voices): its special and id go."""
    for key, p in m.lineprops.items():
        if ajarmap._on(key, a, b) or key == frozenset((a, b)):
            for k in ("special", "args", "playeruse", "repeatspecial", "id", "impact"):
                p.pop(k, None)


def carve(first, box, feats, last=None):
    """Sectors made since `first` (rectangles) that reach into `box` are cut along it and along the rectangles of
    `feats` [((x1, y1, x2, y2), changes)], each piece inside a feature taking its changes (later ones win): furniture
    in a room drawn by someone else (an excerpt, ajarmap.room)."""
    last = len(m.sectors) if last is None else last
    x1, y1, x2, y2 = box
    out = []
    for i in range(first, last):
        p = m.polys[i]
        a1, a2 = min(v[0] for v in p), max(v[0] for v in p)
        b1, b2 = min(v[1] for v in p), max(v[1] for v in p)
        if not ({(a1, b1), (a1, b2), (a2, b1), (a2, b2)} <= set(map(tuple, p))
                and all(v[0] in (a1, a2) or v[1] in (b1, b2) for v in p)):   # a rectangle (its sides perhaps cut)
            continue
        if not (a1 < x2 and a2 > x1 and b1 < y2 and b2 > y1):
            continue
        out.append(i)
    keep_s, keep_p = [], []
    for i in out:
        s, p = m.sectors[i], m.polys[i]
        a1, a2 = min(v[0] for v in p), max(v[0] for v in p)
        b1, b2 = min(v[1] for v in p), max(v[1] for v in p)
        xs = sorted({a1, a2} | {v for r, _ in feats for v in (r[0], r[2]) if a1 < v < a2} | {v for v in (x1, x2) if a1 < v < a2})
        ys = sorted({b1, b2} | {v for r, _ in feats for v in (r[1], r[3]) if b1 < v < b2} | {v for v in (y1, y2) if b1 < v < b2})
        for c1, c2 in zip(xs, xs[1:]):
            for d1, d2 in zip(ys, ys[1:]):
                props = dict(s)
                for (f1, g1, f2, g2), ch in feats:
                    if f1 <= c1 and c2 <= f2 and g1 <= d1 and d2 <= g2:
                        props.update(ch)
                keep_p.append(rect(c1, d1, c2, d2))
                keep_s.append(props)
    for i in sorted(out, reverse=True):
        del m.polys[i]
        del m.sectors[i]
    for p, s in zip(keep_p, keep_s):
        from udmf import _clockwise
        m.polys.append(_clockwise([tuple(v) for v in p]))
        m.sectors.append(s)


def trimmed(src, keep):
    """A copy of the Map `src` with only the sectors whose bounding box `keep` takes (and the things standing in
    them), for ajarmap.excerpt: a piece of a level without the rest it is joined to (MAP08's dock and fitting shop
    without the store; MAP04's yard without its gate passage and wash house). Line properties keep no `back` (a
    sector index of `src`)."""
    t = Map()
    for poly, s in zip(src.polys, src.sectors):
        xs, ys = [v[0] for v in poly], [v[1] for v in poly]
        if keep(min(xs), min(ys), max(xs), max(ys)):
            t.polys.append(poly)
            t.sectors.append(s)
    edges = [(p[i], p[(i + 1) % len(p)]) for p in t.polys for i in range(len(p))]
    for k, v in src.lineprops.items():
        k1, k2 = tuple(k)
        if not any(ajarmap._on(k, a, b) or ajarmap._on(frozenset((a, b)), k1, k2) for a, b in edges):
            continue
        v = dict(v)
        v.pop("back", None)
        t.lineprops[k] = v
        t.cuts |= {k1, k2}
    inside = lambda c: any(min(v[0] for v in p) <= c[0] <= max(v[0] for v in p)
                           and min(v[1] for v in p) <= c[1] <= max(v[1] for v in p) for p in t.polys)
    t.cuts |= {c for c in src.cuts if inside(c)}
    t.align = set(src.align)
    t.things = list(src.things)
    return t


def peaceful(first_thing, first_sector, light=None):
    """What an excerpt brought along since these indices loses its monsters, pick-ups, gore, barrels and torches:
    nothing lies about in a town at peace. Its lamps (2028) are the town's lamps (LAMP_TID). `light`: (outdoor,
    indoor) changes to its sectors' light (night)."""
    m.things[first_thing:] = [th for th in m.things[first_thing:]
                              if th["type"] not in MONSTERS | PICKUPS | GORE | TORCHES | {BARREL}]
    for th in m.things[first_thing:]:
        if th["type"] == LAMP:
            th["id"] = LAMP_TID
    if light:
        for s in m.sectors[first_sector:]:
            s["light"] = light[0] if s["ctex"] == "F_SKY1" else min(s["light"], light[1])


# =================================================================================================================
# THE SQUARE (scenery): MAP22's at night, as MAP28's last part draws it (tools/map_return_square.py), MAP22 + (MX, MY)
# =================================================================================================================
MX, MY = SQ.MX, SQ.MY
Z, ZB = SQ.Z, SQ.ZB
SKY144 = SQ.SKY
LT = NIGHT_LIGHT
FENCE_Y = Z((0, -640))[1]                     # 64
GATE_BACK = FENCE_Y - 16                     # 48: the gateway's passage, y 48..64, between its two piers (MAP22's)
GATE = ((2224, GATE_BACK), (2352, GATE_BACK))   # the iron gate at the passage's far end (MAP22's: y 64 until 2026-12-13)
GATE_PIERS = ((2208, 2224), (2352, 2400))     # MAP22's piers (x 32..48, 176..224): the east one on to the east front
GATE_STONE, PIER_TOP = "AJ22GP", 144          # the piers' stone, by day as MAP22's THEN; bodies the fence's height
DOOR4 = None                                  # door 4's mouth (set below): where a later stage shows a door
# The turn's doorway (Vadim's second play, 2026-12-10: "What's this? Draft?" of the picture behind door 4): door 4 of
# bus 10 is a fixed doorway (ajarmap.doorway's, number TURN_DOORWAY: line ids 150 + n NOW, the frame end with its
# leafless door, and 250 + n THEN) onto NOW's square at night (NOW_SQUARE below), shut until the turn.
TURN_DOORWAY = 3                              # (150..152 are the patterns: 153 and 253 are free)
DOOR4_SHUT_TAG = 2989                         # the shutter in door 4 THEN: closed on its floor until the turn
DOOR4_TRIM = ("AJTRIM", "AJTRIMF")
# The doorway's stubs 80 deep at both ends, not ajarmap.STUB's 48 (task square-29, 2026-12-13): since the bus is a
# block, the stub's walls are two-sided (the bus's body behind them, its floor at 144), and GZDoom checks a thing
# crossing a line portal at the far end, translated, against the two-sided lines its box touches there (p_map.cpp
# PIT_CheckPortal; one-sided lines are not looked at, so the outline bus's stubs never stopped anyone): a demon's or a
# cacodemon's box (radius 30, 31) reached the 48 deep stub's back wall and the body's 144 stopped it in the doorway
# (MODE 13 and 18: of the turn's company only the imps, the knights and the chaingunners came through). 80 holds a
# box of 32 past the line with room to spare, and stays in the bus (16 + 80 < 144).
DOOR4_STUB = 80


DAY_LIPS = []           # the lips before bus 10's blinds THEN (sector indices)


def then_doorway_end(a, b):
    """THEN's end of the turn's doorway in door 4's mouth a-b (the bus's south face, the doorway going north into the
    bus): the opening 8 deep, the shutter 8 deep (ceiling on its floor, tag DOOR4_SHUT_TAG, the dark bus on its face),
    the portal line behind it (ajarmap.recess's, arch "far": id 250 + n, Line_SetPortal to 150 + n) and its stub. The
    shutter is declared before the stub: the portal line's front faces it (udmf: the first declared), the side one
    comes from."""
    wall, flat = DOOR4_TRIM
    y0 = a[1]
    at = lambda p, d: (p[0], p[1] + d)
    look = dict(wall=wall, ftex=flat, ctex=flat, light=96)
    m.sector([a, b, at(b, 8), at(a, 8)], floor=0, ceil=96, **look)
    m.sector([at(a, 8), at(b, 8), at(b, 16), at(a, 16)], floor=0, ceil=0, id=DOOR4_SHUT_TAG, **look)
    m.sector([at(a, 16), at(b, 16), at(b, 16 + DOOR4_STUB), at(a, 16 + DOOR4_STUB)], floor=0, ceil=96, **look)
    m.line(at(a, 8), at(b, 8), upper="AJNSHT", dontpegtop=True,           # the bus inside, dark: as it was all night
           headrow=ajarmap.BUS_H - 96)                                    # (from the lintel: SQ.blind's note)
    m.line(at(a, 16), at(b, 16), id=250 + TURN_DOORWAY, special=156, args=(150 + TURN_DOORWAY, 0, 1, 1),
           mid="AJFRAME")
    assert y0 + 16 + DOOR4_STUB < y0 + 144, "the stub stays inside the bus"
    look_busdoor.end(m, a, b, (0, 1), "E", head="plain", line=4, front=8)     # (the look of the bus's doorways,
    # AJAR_BUSDOOR: there once the shutter is up, busdoor.zs; until then the door is as the others)


# THE SQUARE AS THE REFERENCE (task square-29, 2026-12-13; PLAN.md, "The square with the bus is one place": Vadim, "All
# should be identical (for it's corresponding time), because it's the same place", and of MAP29's square by day, the
# lane behind the bus fenced off under the sky, "Map29 - THEN it's still wrong"). The square THEN is MAP22's square
# THEN as main builds it (tools/map_dayreturn.py, HOUSES ROUND THE SQUARE THEN), wall for wall and thing for thing, at
# night: the pockets 240 wide past the bus's ends, the lane behind the bus walked (no fence across it), the bus a true
# block (ajarmap.bus(block=), bus_ends(block=True), bus_body()), the lane's north side the fence alone (task
# depot-fence: depot_side() below; until then the depot's own range), houses round the other sides, the gateway's two piers with the street open over them (street()).
# What is the level's own stays: the night's light and its pools, door 4's shutter and the turn's doorway behind it,
# the blinds, the plates beside the doors, the stop's post with the level's clock, the street clock by the gate.
POCKETS = ((-640, -48, -400, 192), (400, -48, 640, 192))    # the ground past the bus's ends, 240 wide (MAP22's)
LANE = (-640, 192, 640, 448)            # the lane behind the bus, walked from end to end (MAP22's)
LANE_PORCH = (416, 384, 512, 448)       # the low brick piece under the depot's porch, its fascia on three sides
DGATE = (128, 256)                      # the depot's bus gate in the lane's north wall: its leaf down (MAP22's DGATE THEN,
DGATE_LEAF = "AJ22GS"                   # the new shutter), shut for good: nothing behind it
WICKET = (432, 496)                     # the gate from the lane under the porch: MAP22's opening (its sill 48, its top
WICKET_FLOOR, WICKET_TOP = 48, 144      # 144), glazed 16 in: nothing behind it, the yard never entered here
WICKET_WINDOW = "AJDWK0"                # a workshop window of the depot's (gfx_depot.wicket_window, 64 by 96, the
                                        # opening's whole: 2026-12-16, Vadim: "this door doesn't make sense. It's made
                                        # as door, where nobody can enter"; 2026-12-13..16 a room door, AJHDOR, MAP30's
                                        # by day, since the lane's ways out were shut, Vadim's fourth play)
KIOSK_PAPER = "AJJ1P07"                 # the paper on the kiosk's front, MAP22's THEN (MAP28's AJ28DKP until 2026-12-13)
KIOSK_PLACARD = "AJJ1KL0"               # MAP22's shutter handle's plate on the fence east of the canopy: here a picture
MUSEUM_DOOR = ((-512, -400), (-512, -336))  # the museum's door shut in its frame (a sector 16 deep closed on its floor,
SHELTER_VOICE_TID = 2999                # what the shelter's brass door says (then.zs AjarThenLocked; by day map29.zs EndWait)
SHELTER_DOOR = ((352, -208), (288, -208))   # as MAP22's), and the shelter's brass door the same; no key here: their faces
                                            # (MAP28's AJ28DMD, without lock plate, and AJ28DBD, MAP22's own)
BENCHES_SQ = square22.BENCHES[:2]      # the square's two benches (box, back): y -400..-368, facing the bus (north)
BENCHES_LANE = square22.BENCHES[2:]    # the lane's two, y 304..336, facing the bus (south): the place's
BUS_HEAD_TAG = 2940                     # bus_body's heads' 3D floors: tags from here on (none of MAP29's own)
m.align |= {FENCE, SQ.MUSEUM, SQ.MUSEUM_WIN, SQ.KIOSK, SQ.SHELTER, SQ.LANE_BRICK, SQ.FIRST_AID, DGATE_LEAF}
                                        # laid by world position, as MAP22 lays their NOW names (gfx_square.ALIGNED,
                                        # AJ22FQ) before its look renames them


def bench(box, back):
    """A bench of the square as a body, the place's (square22.bench_parts: seat 16, armrests 24, back 32 along its
    `back` edge, "S" or "N"), in MAP22's coordinates; fitted()'s features (the look's seat; its pictures laid once
    it is made, square22.lay_bench: bench_faces())."""
    seat = dict(SQ.SEAT)
    seat.pop("floor")
    return [(r, dict(seat, floor=f)) for r, f in square22.bench_parts(box, back)]


def bench_faces(benches):
    """Each face of each bench (box, back) one picture, the place's (square22.lay_bench) THEN, wherever the ground's
    grid cuts it."""
    for box, back in benches:
        square22.lay_bench(m, ZB(box), back, now=False)


def shut_door(a, b, into, tex, **k):
    """A door shut in its frame (MAP22's museum door and shelter's brass door THEN, closed): a sector 16 deep `into`
    the wall, closed on its floor, its face `tex` the upper of the mouth a-b; nothing behind it. `k`: the face's line's (USE at it)."""
    off = lambda p: (p[0] + into[0] * 16, p[1] + into[1] * 16)
    m.sector([Z(a), Z(b), Z(off(b)), Z(off(a))], floor=0, ceil=0, light=LT, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    m.line(Z(a), Z(b), upper=tex, exact=True, **k)


def square():
    global DOOR4
    box = (-512, -640, 224, -48)
    feats = [((-448, -640, -256, -576), dict(ceil=128, ctex=SOFFIT, wall=SQ.KIOSK)),
             ((-512, -432, -448, -304), dict(ceil=128, ctex="AJBOARD", wall=SQ.MUSEUM))]
    benches = [part for box, back in BENCHES_SQ for part in bench(box, back)]
    feats += benches
    ajarmap.fitted(m, ZB(box), [(ZB(r), ch) for r, ch in pools(SQ.LAMPS, LT, box) + feats],
                   floor=0, light=LT, ftex=ASPHALT, wall=FENCE, **SKY144)
    bench_faces(BENCHES_SQ)
    SQ.porch(m, (-448, -640, -256, -576), SQ.EDGE["kiosk"], "NEW")
    SQ.porch(m, (-512, -432, -448, -304), SQ.EDGE["museum"], "NES")
    # the museum's side of the square (MAP22's: its wall to y -128, the fence beyond), the panels with windows at
    # -576 and -256, the door shut
    for y1, y2, tex in ((-640, -576, SQ.MUSEUM), (-576, -512, SQ.MUSEUM_WIN), (-512, -432, SQ.MUSEUM),
                        (-304, -256, SQ.MUSEUM), (-256, -192, SQ.MUSEUM_WIN), (-192, -128, SQ.MUSEUM)):
        cut_line(Z((-512, y1)), Z((-512, y2)), mid=tex)
    for a, b in (((-512, -432), (-512, -400)), ((-512, -336), (-512, -304))):
        m.line(Z(a), Z(b), dontpegbottom=True)
    m.cut(*map(Z, MUSEUM_DOOR))
    shut_door(*MUSEUM_DOOR, (-1, 0), SQ.MUSEUM_DOOR)
    # the kiosk's front: its door a plain wall, the paper, the barred window with the shutter down behind it; the
    # placard on the fence east of it, the Institute's notice
    SQ.piece(m, (-448, -640), (-384, -640), mid=SQ.KIOSK, exact=False)
    SQ.piece(m, (-384, -640), (-320, -640), mid=KIOSK_PAPER)
    wa, wb = Z((-320, -640)), Z((-256, -640))
    o8 = lambda p, d: (p[0], p[1] - d)
    m.sector([wa, wb, o8(wb, 8), o8(wa, 8)], floor=32, ceil=96, light=170, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    m.line(wa, wb, mid="AJWIN", midboth=True, blocking=True, upper=SQ.KIOSK, lower=SQ.KIOSK, dontpegtop=True,
           dontpegbottom=True)
    m.sector([o8(wa, 8), o8(wb, 8), o8(wb, 16), o8(wa, 16)], floor=32, ceil=32, light=170, wall="AJ22FS",
             ftex="AJTRIMF", ctex="AJTRIMF")
    m.line(o8(wa, 8), o8(wb, 8), upper="AJ22FS", dontpegtop=True)
    SQ.piece(m, (-256, -640), (-192, -640), mid=KIOSK_PLACARD)
    for a, b, tex in SQ.POSTERS[:1]:
        SQ.piece(m, a, b, mid=tex)
    # the first-aid post on the square's east wall: its niche, the shutter down, the handle (no voice here)
    a, b = Z((224, -256)), Z((224, -320))
    sill, top = 40, 120
    nook = dict(floor=sill, light=LT - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    ox = lambda p, d: (p[0] + d, p[1])
    m.sector([a, b, ox(b, 4), ox(a, 4)], ceil=top, wall="AJTRIM", **nook)
    m.sector([ox(a, 4), ox(b, 4), ox(b, 12), ox(a, 12)], ceil=sill, wall="AJ22FS", **nook)
    m.sector([ox(a, 12), ox(b, 12), ox(b, 32), ox(a, 32)], ceil=top, wall="AJTRIM", **nook)
    for p in (a, b):
        m.line(ox(p, 4), ox(p, 12), mid="AJTRIM")
    m.line(a, b, upper=SQ.FIRST_AID, lower=FENCE, dontpegtop=True, dontpegbottom=True)
    SQ.piece(m, (224, -384), (224, -320), mid=SQ.HANDLE, exact=True)

    # the shelter: its roof, the timetable, the route board (no ids: nothing hangs on the bus here), its brass door shut
    box = (224, -208, 512, -48)
    roof = dict(ceil=128, ctex=SOFFIT, wall=SQ.SHELTER)
    ajarmap.fitted(m, ZB(box), [(ZB(r), ch) for r, ch in pools(SQ.LAMPS, LT + 10, box) + [
        ((256, -208, 512, -144), roof), ((448, -208, 512, -48), roof)]],
        floor=0, light=LT + 10, ftex=SLABS, wall=FENCE, **SKY144)
    for a, b in (((256, -144), (448, -144)), ((256, -208), (256, -144)), ((448, -144), (448, -48)),
                 ((448, -48), (512, -48))):
        m.line(Z(a), Z(b), upper=SQ.EDGE["shelter"], exact=True)
    SQ.piece(m, (448, -208), (512, -208), mid=SQ.TIMETABLE2)       # MAP28's sheet, MAP22's rows (AJ28DT4 until 2026-12-11)
    m.cut(*map(Z, SHELTER_DOOR))
    # the brass door to MAP22's stair, shut; USE at it says so, as at MAP28's (its plates 3 and 4 are MAP22's keys', none here)
    shut_door(*SHELTER_DOOR, (0, -1), SQ.BRASS_SKIN, special=130, args=(SHELTER_VOICE_TID,), playeruse=True, repeatspecial=True)
    m.thing(*Z((320, -176)), ajarthen.LOCKED_T, id=SHELTER_VOICE_TID)
    for i in range(8):
        p, q = Z((512, -56 - 16 * i)), Z((512, -72 - 16 * i))
        m.cut(p, q)
        m.line(p, q, mid=f"AJR{i + 1}0", exact=True)

    # the bus, a block, free in the middle: the pockets past its two ends and the lane behind it, walked (MAP22's)
    lamps = SQ.LAMPS
    for box in POCKETS:
        ajarmap.fitted(m, ZB(box), [(ZB(r), ch) for r, ch in pools(lamps, LT, box)], floor=0, light=LT,
                       ftex=ASPHALT, wall=FENCE, **SKY144)
    benches = [part for box, back in BENCHES_LANE for part in bench(box, back)]
    feats = [(LANE_PORCH, dict(ceil=128, ctex="AJBOARD", wall=SQ.LANE_BRICK))] + benches
    ajarmap.fitted(m, ZB(LANE), [(ZB(r), ch) for r, ch in pools(lamps, LT, LANE) + feats],
                   floor=0, light=LT, ftex=ASPHALT, wall=FENCE, **SKY144)
    bench_faces(BENCHES_LANE)
    SQ.porch(m, LANE_PORCH, SQ.EDGE["depot"], "SEW")
    for a, b, tex in SQ.POSTERS[1:]:
        SQ.piece(m, a, b, mid=tex)
    # the depot's bus gate: its leaf down, a floor at the fence's top under the open sky (MAP22's since task
    # depot-fence: square22.gate_leaf), the channels either side
    g1, g2 = DGATE
    m.cut(Z((g1, 448)), Z((g2, 448)))
    square22.gate_leaf(m, square22.Here(m, MX, MY), leaf=DGATE_LEAF, light=LT, shut=True)
    # the wicket under the porch: MAP22's opening, a sill 48 high, its top at 144; glazed 16 in (the depot's window)
    k1, k2 = WICKET
    m.cut(Z((k1, 448)), Z((k2, 448)))
    m.sector([Z((k1, 448)), Z((k2, 448)), Z((k2, 464)), Z((k1, 464))], floor=WICKET_FLOOR, ceil=WICKET_TOP,
             light=LT - 10, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.line(Z((k1, 448)), Z((k2, 448)), lower=SQ.LANE_BRICK, upper="AJTRIM", dontpegtop=True, dontpegbottom=True,
           lowery=64)      # (since task depot-fence the lane's sky at 512 is over it, not the porch's soffit: its brick
    # laid from there as MAP22's look lays it, offset 64)
    m.line(Z((k1, 464)), Z((k2, 464)), lower=WICKET_WINDOW)     # (a lower on the depot's wall since task
    # depot-fence, hung from its head at 144: the picture is the opening's whole height, its foot on the sill)
    # the bus: its faces' strips laid under the low sky as the square's ground, so that raise_square_sky() raises
    # them with it; the body and the rooms' heads once every room in its footprint is made (bus_block(), below)
    bus = dict(floor=0, free=True, livery="E", light=LT + 20, ftex=SLABS, block=SKY_TOP)
    k1 = len(m.sectors)
    south = ajarmap.bus(m, *Z((-400, 0)), face=1, first=1, **bus)
    k2 = len(m.sectors)
    north = ajarmap.bus(m, *Z((-400, 144)), face=-1, first=7, slots=(4, 1), **bus)
    for k in (k1, k2):
        m.sectors[k]["ceil"] = SKY144["ceil"]
    ajarmap.bus_ends(m, *Z((-400, 0)), livery="E", block=True)
    doors = {n + 1: mouth for n, mouth in enumerate(south)}
    doors[7], doors[8] = north
    for n, (a, b) in sorted(doors.items()):
        if n != 4:
            DAY_LIPS.append(len(m.sectors))             # (its lip brightens with the morning: outdoor())
            SQ.blind(m, a, b, (0, 1) if n <= 6 else (0, -1), LT + 10, 0, **(SQ.DEAD_BRASS if n == 6 else {}))
            plain(a, b)
    # door 4: LINE N4, its blind up: THEN's end of the fixed doorway onto NOW's square (THE TURN'S DOORWAY, below).
    # Through the night it shows what it showed before: an opening 8 deep into the dark bus, its far wall in shadow
    # (AJNSHT on the face of the shutter, 8 deep, the head of the block bus from its floor: bus_block()); the portal
    # line (id 250 + TURN_DOORWAY) stands behind the shutter. map29.zs EndWait raises the shutter in the turn's tic.
    a, b = doors[4]
    DOOR4 = (a, b)
    then_doorway_end(a, b)
    # MAP28's dressing of the same bus (map_return_square, the dressing; 2026-12-11 here): each door's route plate on
    # the bus's side beside it at the eye (41..63 over the ground), on the piece to the door's right as one faces it
    # (the south face's piece east of the door, door 6's the bus's end; the north face's west of it): the face's
    # picture there, a lower texture of the block (MAP22's route_plates); over the doors no plate
    for n, (p, q) in sorted(doors.items()):
        m.line(p, q, upper=SQ.DOOR_TOP)
        if n <= 6:
            m.line(q, (q[0] + (48 if n == 6 else 64), q[1]), lower=f"AJ28BP{n}")
        else:
            m.line((p[0] - 64, p[1]), p, lower=f"AJ28BP{n}")
    # lamps, MAP22's decor, the stop's post with its clock at a quarter to twelve
    for p in SQ.LAMPS:
        m.thing(*Z(p), LAMP, id=LAMP_TID)
    for kind, x, y in SQ.SPOTS:
        m.thing(*Z((x, y)), SQ.DECOR[kind], angle=0, args=(1,))
    m.thing(*Z(SQ.STOP_POST), STOP_T, angle=0, args=(1,))              # (MAP28's stand at 23.45; here the level's time)


def bus_block():
    """The bus a true block (ajarmap.bus_body, as MAP22's THEN and MAP30's), once every room in its footprint is made
    (the doors' lips and blinds, door 4's opening, shutter and stub): its body at 144 under the sky at SKY_TOP, each room
    under that sky with a head (a 3D floor from its ceiling to 144), door 4's stub a sky ceiling at the door's height.
    Door 4's shutter is a room too: its head runs from its floor to 144 (the shutter down), and the turn raises the
    head's bottom to the door's height (map29.zs OpenDoorway: the head's control sector carries DOOR4_SHUT_TAG). The
    shutter's slats (AJNSHT) are the upper of its south edge, the side its head shows."""
    used = {s["id"] for s in m.sectors} | {int(v) for s in m.sectors for v in str(s["raw"].get("moreids", "")).split()}
    xs = [p[0] for poly in m.polys for p in poly]
    ys = [p[1] for poly in m.polys for p in poly]
    control = (min(xs) - 512, max(ys) - 2048)
    x0, y0 = Z((-400, 0))
    box = (x0, y0, x0 + 800, y0 + ajarmap.BUS_H)
    rooms = {i: s["ceil"] for i, (p, s) in enumerate(zip(m.polys, m.sectors)) if inside(bbox(p), box)}
    first_ctl = len(m.sectors)
    nxt = ajarmap.bus_body(m, x0, y0, sky=SKY_TOP, tag=BUS_HEAD_TAG, control=control, livery="E")
    assert not used & set(range(BUS_HEAD_TAG, nxt)), ("MAP29: the bus's head tags are taken", used & set(range(BUS_HEAD_TAG, nxt)))
    for i, c in rooms.items():
        if m.sectors[i].get("d_bus") == "room":
            m.sectors[i]["d_head"] = (c, ajarmap.BUS_H)
    # door 4's shutter: its head's control sector takes the shutter's tag
    sh = [i for i, s in enumerate(m.sectors) if s["id"] == DOOR4_SHUT_TAG]
    assert len(sh) == 1 and m.sectors[sh[0]].get("d_bus") == "room", "MAP29: door 4's shutter is not one room of the bus"
    tag = int(str(m.sectors[sh[0]]["raw"]["moreids"]).split()[-1])
    assert sum(1 for s in m.sectors if str(tag) in str(s["raw"].get("moreids", "")).split()) == 1, \
        "MAP29: door 4's shutter shares its head with another room"
    ctl = [k for k, v in m.lineprops.items() if v.get("special") == 160 and v["args"][0] == tag]
    (cx, cy) = min(ctl[0])
    ci = [i for i in range(first_ctl, len(m.sectors)) if bbox(m.polys[i]) == (cx, cy, cx + 64, cy + 64)]
    assert len(ci) == 1 and m.sectors[ci[0]]["floor"] == 0, "MAP29: door 4's shutter's head has no control sector"
    m.sectors[ci[0]]["id"] = DOOR4_SHUT_TAG
    m.sectors[sh[0]]["id"] = 0
    a, b = DOOR4
    m.line((a[0], a[1] + 8), (b[0], b[1] + 8), upper="AJNSHT", lower="AJTRIM", dontpegtop=True,
           headrow=ajarmap.BUS_H - 96)
    return nxt

square()

# =================================================================================================================
# NOW'S SQUARE (the turn's doorway): the same stop forty years on, at night, as MAP22 has it NOW (MAP10's own:
# tools/map_dayreturn.py's square NOW, tools/map_hinges10.py), a piece far off the map: MAP22's coordinates +
# (NDX, NDY), 8192 north of THEN's square. Only the square: the old bus free-standing (its two faces, its front and
# back, the pockets past its ends, the strip behind it and the lane behind that, as MAP22 has them NOW: NOW_LANE,
# since Vadim's fourth play, 2026-12-11; what led out of the lane shut for good), the kiosk (its door a
# plain wall, its window's shutter down), the museum's side (its door shut), the fence with its posters, the shelter
# (its brass door open, behind it the stair up to the way out; the route board), the stop's post with its clock stopped at a quarter to twelve
# (MAP10's), the lamps.
# The old bus's doors: 1, 2, 5, 7, 8 Doom's stone, 6 the brass frame's stone, 3 GREEN's shut face (no portal), 4 the
# turn's doorway (its frame end: a leafless door fixed in it, so nothing hangs there). No frame, no pick-up. Its own
# night: the light MAP10's, no OUTDOOR_TAG (the morning does not reach it), its lamps without LAMP_TID (they stay
# lit), its sky SKY1 (MAP10's and MAP22's NOW) by a sky transfer on NOW_SKY_TAG, which the level's ChangeSky at the
# turn does not touch. The turn's company stands in it (THE MORNING, WAVE_SPOTS) and comes through door 4.
# =================================================================================================================
NDX, NDY = MX, MY + 8192
NOW_SKY_TAG = 2988
NOW_LIGHT = 150                                     # MAP10's square at night (map_hinges10.NIGHT)
NOW_STONE = "TANROCK2"                              # Doom's stone (map_dayreturn.STONE)
BRASS = ("AJXA", "AJXAF")
m.align |= gfx_square.ALIGNED


def N(p):
    return (p[0] + NDX, p[1] + NDY)


class _Now:
    """The map as NOW's piece sees it: points in MAP22's coordinates (map_dayreturn.At)."""

    def sector(self, poly, **k):
        return m.sector([N(p) for p in poly], **k)

    def line(self, a, b, **k):
        m.line(N(a), N(b), **k)

    def cut(self, *pts):
        m.cut(*(N(p) for p in pts))

    def thing(self, x, y, type, **k):
        m.thing(*N((x, y)), type, **k)

    def __getattr__(self, k):
        return getattr(m, k)


KIOSK_IN = (-464, -848, -240, -656)     # NOW's kiosk inside (MAP22's coordinates, as its kiosk)
KIOSK_GAP = (-448, -384)                # its doorway in the front at y -640 (16 deep), where MAP22's bolted door is
KIOSK_MEGA = (-352, -768)               # the megasphere
NOW_WICKET = (432, 496)                 # the depot's gate from the lane (MAP28's wicket) under the porch: Doom's stone
NOW_HEAD_TAG = 2950                     # the old bus's heads' 3D floors: tags from here on (none of MAP29's own)
NOW_FRAME = 128                         # the way out's brass frame in the night room (MAP28's id for its own; 190 is RED's)
NOW_SHELTER_DOOR = (288, -216, 352, -208)       # the shelter's brass door, open: its trim, no door, no frame
NOW_LINE = 64                           # the night room's floor over the shelter (MAP10's, MAP22's, MAP28's LINE)
NOW_NIGHT_ROOM = (304, -560)            # ... its south-west corner (theirs)
CAGE_LAMP_T = 20582                     # map29town.zs Map29CageLamp (args[0] 1: of brass): the lamps of the way up
STAIR_TREADS = ("AJ29ZF", "AJ29ZG")     # the stair's steps: the runner's, the dark stone's (gfx_secondfix.night_stair)
STAIR_RISERS = ("AJ29ZR", "AJ29ZM")
NOW_CTL_Y = NDY                         # their control sectors west of everything, at NOW's y


# the depot's side of the square (task depot-fence, 2026-12-13; square22, "THE DEPOT'S SIDE OF THE SQUARE"): the fence
# alone, MAP22's: the depot's wall under it to the fence's top, the gate's leaf and the wicket open to the sky over it,
# behind it MAP22's yard as scenery (never entered: the fence's whole line holds monsters and flyers), the garage and
# its wings round it; the depot's porch a roof under the open sky (a 3D floor). Tags from DEPOT_TAG, their control
# sectors west of everything
DEPOT_TAG = 2930                        # (THEN's three; NOW's from DEPOT_TAG + 4)


def depot_side(cp, *, t, light, fence, brick, flat, porch_edge, porch_brick, tag, control):
    used = {s["id"] for s in m.sectors} | {int(v) for s in m.sectors for v in str(s["raw"].get("moreids", "")).split()}
    square22.standin_yard(m, cp, t=t, light=light, floor_flat=flat)
    assert LANE_PORCH == square22.DEPOT_PORCH
    pinkyard22.seen_over_the_fence(m, cp, pinkyard22.THEN if t else pinkyard22.NOW)
    square22.depot_fascia(cp, porch_edge)
    square22.porch_posts(m, cp, t)                         # (task notes-porch-30: its posts under its outer corners)
    square22.roof_over(m, cp, LANE_PORCH, 128, square22.FENCE_TOP, tag=tag, control=control, light=light,
                       sides=porch_edge)
    band, end = square22.band(m, cp, fence=fence, brick=brick, top=flat, west="AJ29QW", east=HOUSES_E, t=t, light=light,
                              leaf=((DGATE[0], 448, DGATE[1], 464),), porch=(LANE_PORCH[0], LANE_PORCH[2]),
                              porch_brick=porch_brick, entered=False, tags=(tag + 1, tag + 3),
                              control=(control[0], control[1] + 96))
    assert not used & set(range(tag, end)), ("MAP29: the depot's roofs' tags are taken", used & set(range(tag, end)))
    return band


def now_square():
    """NOW's square as the same place forty years on (task square-29, part 2, 2026-12-13; PLAN.md, "The square NOW: the
    same place forty years on"): by the place's own code (tools/square22.py, as MAP22's NOW and MAP10's), the ground,
    the gateway with the street seen over it, MAP22's fixtures as NOW finds them, the lamps, the benches as bodies,
    then (finish) the old bus a block, the open ground under NOW's sky at SKY_TOP with the houses round it, the lamps'
    pools, the sky rule (the lane's north side the fence alone since task depot-fence: depot_side()). What is the level's own is laid over it: the kiosk open (its door gone, the
    secret), its window's shutter down behind the bars, the museum's door shut, the shelter's brass door open,
    the route board with line 4 lit, the old bus's doors (1, 2, 5, 7, 8 Doom's stone, 6 the brass frame's stone, 3
    GREEN's shut face, 4 the turn's doorway's frame end, its plate lost), the wicket Doom's stone, the stop's post, the
    sky transfer. (Until 2026-12-13 its own code: the sky at the bus's height, the bus free-standing as two faces, no
    gateway, the fence closed along the south side, no first-aid post, five lamps in the square and two in the lane.)"""
    S = _Now()
    cp = square22.Here(m, NDX, NDY)
    first = len(m.sectors)
    L = NOW_LIGHT

    def piece(a, b, tex, **k):
        S.cut(a, b)
        S.line(a, b, mid=tex, **k)

    def stone(a, b, out, trim=("AJTRIM", "AJTRIMF")):
        p = lambda q: (q[0] + out[0] * 16, q[1] + out[1] * 16)
        S.sector([a, b, p(b), p(a)], floor=0, ceil=96, light=150, wall=trim[0], ftex=trim[1], ctex=trim[1])
        S.line(p(a), p(b), mid=NOW_STONE, dontpegbottom=True)

    mouths = square22.ground(m, cp, now=True, light=L, livery="B")
    south, north = mouths[:6], mouths[6:]
    square22.gateway(m, cp, now=True, light=L)
    square22.street(m, cp, now=True, light=L)
    square22.fixtures_now(m, cp, light=L)       # the kiosk's handle dead, the first-aid post's niche open and empty,
                                                # the depot's bus gate's leaf down
    a, b = (-512, -400), (-512, -336)                                           # the museum's door shut in its
    S.cut(a, b)                                                                 # frame (MAP22's NOW, as THEN)
    S.sector([a, b, (-528, -336), (-528, -400)], floor=0, ceil=0, light=L, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    S.line(a, b, upper="AJQMD1", exact=True)
    # the kiosk's window: its bars, the shutter down behind them (rusted, MAP22's NOW)
    wa, wb = (-320, -640), (-256, -640)
    wc, wd = (-320, -648), (-256, -648)
    S.sector([wa, wb, wd, wc], floor=32, ceil=96, light=170, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    S.line(wa, wb, mid="AJWIN", midboth=True, blocking=True, upper="AJQK", lower="AJQK", dontpegtop=True,
           dontpegbottom=True)
    S.line(wc, wd, mid="AJ22FSN")
    # the kiosk open (the second version, 2026-12-11: the level's third counted secret): its door gone, the roller
    # shutter over the doorway rusted and half fallen (AJ29KS: a masked picture hanging from the lintel, its lowest
    # edge 60 over the ground; nothing blocks), the gap 64 wide; inside MAP22's kiosk NOW (its steel walls), one
    # sector, the secret; the megasphere about where MAP22 has its soul sphere. THEN's kiosk is shut.
    S.sector(rect(*KIOSK_IN), floor=0, ceil=112, light=150, wall="AJSAFE", special=1024)
    k1, k2 = KIOSK_GAP
    S.sector(rect(k1, -656, k2, -640), floor=0, ceil=96, light=150, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    S.line((k1, -640), (k2, -640), mid="AJ29KS", upper="AJQK", dontpegtop=True)
    S.line((k1, -656), (k2, -656), upper="AJSAFE", dontpegtop=True)
    S.thing(*KIOSK_MEGA, 83)
    # the shelter's brass door open; the route board: line 4 lit (it runs: the turn's doorway)
    # (since 2026-12-23 no stone: the door stands open, an empty doorway in its brass trim, and behind it the stair up
    # to the level's way out, now_night_room() below)
    S.sector(rect(*NOW_SHELTER_DOOR), floor=0, ceil=96, light=170, wall=BRASS[0], ftex=BRASS[1], ctex=BRASS[1])
    S.thing(320, -180, 9800, height=84, args=(255, 196, 112, 120))      # lit: a warm light at it, under the canopy
    S.thing(320, -202, CAGE_LAMP_T, angle=90, height=105)               # ... from the caged lamp over it, on the lintel
    #                                       (a body: map29town.zs Map29CageLamp, 20 by 14, 6 deep; 105..119 of 96..128)
    for i in range(8):
        p, q = (512, -56 - 16 * i), (512, -72 - 16 * i)
        piece(p, q, f"AJR{i + 1}{7 if i + 1 == 4 else 0}", exact=True)
    # the gate from the lane under the porch (MAP28's wicket): Doom's stone; what led out of the lane is shut for good
    # (Vadim's fourth play, 2026-12-11). MAP22's opening, as THEN's and as MAP30's NOW (2026-12-17: the sill 48 high, its
    # top at 144, 16 deep; until then a doorway from the ground to 96 here alone, the same place another shape)
    w1, w2 = NOW_WICKET
    S.cut((w1, 448), (w2, 448))
    S.sector([(w1, 448), (w2, 448), (w2, 464), (w1, 464)], floor=WICKET_FLOOR, ceil=WICKET_TOP, light=L - 10,
             wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    S.line((w1, 448), (w2, 448), lower="AJQB", upper="AJTRIM", dontpegtop=True, dontpegbottom=True)
    S.line((w1, 464), (w2, 464), lower=NOW_STONE, lowery=128 - (WICKET_TOP - WICKET_FLOOR))   # (a lower on the depot's
    # wall, its foot on the sill: TANROCK2 is 128 high)
    # the old bus's doors
    for mouth in north:                                 # 7 and 8: Doom's stone (their plates as MAP22's NOW)
        stone(*mouth, (0, -1))
    for k in (0, 1, 4):
        stone(*south[k], (0, 1))
    stone(*south[5], (0, 1), trim=BRASS)
    a, b = south[2]                                     # 3: GREEN's far side, shut (no GREEN, no portal)
    S.sector([a, b, (b[0], 16), (a[0], 16)], floor=0, ceil=96, light=150, wall=f"AJTR{GREEN}",
             ftex=f"AJTF{GREEN}", ctex=f"AJTF{GREEN}")
    # (the bus a block: the far side's picture is the lower of the line before the body, laid from the body's floor at
    # 144 down; 96 high, it stood its lower panel over its upper one, the top rail in the middle of the doorway: Vadim,
    # 2026-12-16, "And green exit too". lowery lays it from the lintel at 96)
    S.line((a[0], 16), (b[0], 16), mid=f"AJDR{GREEN}", lowery=ajarmap.BUS_H - 96)
    # 4: the turn's doorway, its frame end (the leafless door fixed in it: ajarmap.doorway)
    a, b = south[3]
    ajarmap.recess(S, a, b, (0, 1), 0, 150 + TURN_DOORWAY, 250 + TURN_DOORWAY, arch="frame", trim=DOOR4_TRIM,
                   stub=DOOR4_STUB)
    look_busdoor.end(m, N(a), N(b), (0, 1), "B")
    S.thing((a[0] + b[0]) / 2, -24, ajarmap.DOOR_T, args=(250 + TURN_DOORWAY, 0, 150 + TURN_DOORWAY, 1))
    S.line(a, b, upper="AJBN0")                         # the plate lost (MAP22's NOW)
    # the lamps (square22.LAMPS: lit, no LAMP_TID, MAP22's nine), the stop's post with its clock stopped at a quarter
    # to twelve (MAP10's), the sky transfer
    square22.lamps(cp)
    S.thing(208, -232, 20222, angle=0, args=(4,))
    S.cut((-368, -288), (-368, -224))
    S.line((-368, -288), (-368, -224), special=190, args=(NOW_SKY_TAG, 255), upper="SKY1")
    # the benches as bodies; the depot's side; the old bus a block, the sky, the houses, the pools, the sky rule
    square22.bench_bodies(m, cp, now=True)
    depot_side(cp, t="", light=L, fence="AJQF", brick="AJQB", flat="AJQOC", porch_edge="AJQDF", porch_brick="AJQB",
               tag=DEPOT_TAG + 4, control=(min(p[0] for poly in m.polys for p in poly) - 1024, NOW_CTL_Y))
    used = {s["id"] for s in m.sectors} | {int(v) for s in m.sectors for v in str(s["raw"].get("moreids", "")).split()}
    counts, nxt = square22.finish(m, cp, now=True, livery="B", tag=NOW_HEAD_TAG, light=L,
                                  control=(min(p[0] for poly in m.polys for p in poly) - 512, NOW_CTL_Y))
    assert not used & set(range(NOW_HEAD_TAG, nxt)), ("MAP29: the old bus's head tags are taken", used & set(range(NOW_HEAD_TAG, nxt)))
    # its own night: every sector of it under the sky takes NOW_SKY_TAG (to its other tags)
    for s in m.sectors[first:]:
        if s["ctex"] == "F_SKY1":
            if not s["id"]:
                s["id"] = NOW_SKY_TAG
            elif s["id"] != NOW_SKY_TAG:
                ids = str(s["raw"].get("moreids", "")).split()
                s["raw"] = dict(s["raw"], moreids=" ".join(ids + [str(NOW_SKY_TAG)]))
    now_night_room(S)
    return first, len(m.sectors), counts, nxt


def now_night_room(S):
    """The way out NOW (2026-12-23), over the shelter where MAP10, MAP22 and MAP28 have theirs: ajarmap.way_home for
    VIOLET, clean, on the floor NOW_LINE, and MAP22 THEN's way up to it: behind the shelter's open doorway four steps of 16,
    160 wide, a landing, the night room's north side open over 144. He walks up with VIOLET in his hands, hangs it in the
    brass frame NOW_FRAME in the room's east end, and the room opens onto itself (AjarHandler.ComeHome)."""
    x, y = NOW_NIGHT_ROOM
    ajarmap.way_home(S, x, y, VIOLET, floor=NOW_LINE, frame=NOW_FRAME)
    passage = dict(light=170, wall="AJXW2", ftex="AJXG2", ctex="AJXC2")
    # (the runner comes down the stair to the doorway, and two warm lights, each from a brass lamp on the passage's wall
    # beside it: from the square it is to read as a lit way in. Since 2026-12-24 the steps are built: a riser and a tread
    # of their own to each, gfx_secondfix.night_stair; until then the runner's one flat picture on all of it)
    up = dict(steps=4, depth=16, ceil=NOW_LINE + 96)
    # (a foot of 16 before the first step: with the steps at the doorway, 96 high, a body 48 wide met its lintel)
    for x1, x2, look in ((288, 352, dict(passage, ftex="AJXR2", light=200)), (352, 448, dict(passage, light=200))):
        S.sector(rect(x1, -232, x2, -216), floor=0, ceil=NOW_LINE + 96, **look)
        ajarmap.stairs(S, (x1, -232), (x2, -232), (0, -1), 0, NOW_LINE, **up, **look)
    treads = {288: STAIR_TREADS[0], 352: STAIR_TREADS[1]}
    for j in range(len(m.sectors) - 2 * 5, len(m.sectors)):          # (the two feet and their four steps each)
        x0 = min(p[0] for p in m.polys[j]) - NDX
        if m.sectors[j]["floor"] > 0:
            m.sectors[j]["ftex"] = treads[x0]
    for i in range(4):
        for x1, x2, tex in ((288, 352, STAIR_RISERS[0]), (352, 448, STAIR_RISERS[1])):
            S.line((x1, -232 - 16 * i), (x2, -232 - 16 * i), lower=tex, exact=True)
    S.line((288, -216), (352, -216), upper="AJXW2", dontpegtop=True)        # over the doorway, from the stair
    S.thing(306, -256, 9800, height=68, args=(255, 196, 112, 112))
    S.thing(294, -256, CAGE_LAMP_T, angle=0, height=68, args=(1,))           # the west wall, over the second step
    S.thing(430, -300, 9800, height=68, args=(255, 196, 112, 144))
    S.thing(442, -300, CAGE_LAMP_T, angle=180, height=68, args=(1,))         # the east wall, at the landing
    S.sector(rect(288, y + 256, 448, -296), floor=NOW_LINE, ceil=NOW_LINE + 96, **passage)
    S.line((x, y + 256), (448, y + 256), upper="AJXW2", dontpegtop=True)
    for xx in (x, x + 320):                              # over the far side and the frame, the room's wall
        S.line((xx, y + 96), (xx, y + 160), upper="AJXW2", dontpegtop=True)


_now = now_square()
NOW_SECTORS, NOW_COUNTS, NOW_HEADS = _now[:2], _now[2], _now[3]
NOW_DOOR4 = N(((64 - 32), 0)), N((64 + 32, 0))      # its mouth, x 32..96 in MAP22's coordinates
NOW_BOX = (N((-640, -648))[0], N((-640, -648))[1], N((640, 448))[0], N((640, 448))[1])   # (the tests: NOW's square)

# =================================================================================================================
# THE STREET: the forecourt before the gate, the carriageway and the pavements, the fronts
# =================================================================================================================
WF, EF = 2048, 2400                     # the west and east fronts
CW = (2128, 2320)                       # the carriageway
FORE_S, STREET_S = -256, -2944          # the forecourt's south edge, the street's south end
PAVE = 8
# The gate's bench (x 2232..2344, y -176..-144, facing north to the gate: the place's bench, square22's GATE_BENCH) is
# gone, 2026-12-16 (Vadim: "I think we now don't need this bench?"): from 2026-12-10 to 13 the night was waited out on
# it and on the porch's (Vadim's second play: "We need more clues"), the player seated on it at the start; the fourth
# version (2026-12-14) took the waits off both and left it furniture, the morning coming by itself. Gone from the
# forecourt at every time and in every map's view of it (MAP10, MAP22, MAP28, MAP29 NOW, MAP30: square22.street,
# map_return_houses.gate, map_asyouwere.street).
START = dict(x=2288, y=-120, angle=90)               # the fourth version (2026-12-14): standing on the forecourt, facing
                                                      # north to the gate (stage 1 faced south; 2026-12-10..13: seated on
                                                      # the gate's bench, map29.zs; until then the east pavement at
                                                      # (2360, -320), south)
# the gate's lamp (2204, -152) by the gate's west end, where the bench's west end was (the forecourt's east lamp, which
# stood at (2376, -200), is gone)
STREET_LAMPS = [(2072, -200), (2204, -152),
                (2072, -420), (2072, -880), (2072, -1360), (2072, -1840), (2072, -2320), (2072, -2800),
                (2376, -640), (2376, -1120), (2376, -1760), (2376, -2080), (2376, -2462),
                (2072, -2920), (2456, -2920)]                   # (the last two light the building across the end)
# (2376, -1760: at -1600 until 2026-12-14, under X3's way out, the fourth version: one dropping out of it stood on it;
# at -1696 its pool's rings still lit the front under the opening in a strip, y -1648..-1584: now they end at its edge)
SD = (2496, -2880)                      # MAP01's (0, 0) here
SD_FRONT = 2480                         # the safe deposit's stone front (its hall's west wall is at SD[0])
SD_N = SD[1] + 832                      # the north end of its frontage (the gallery's north wall)
PORCH = (2400, SD[1] + 48, SD_FRONT, SD[1] + 416)   # (to SD + 272 until 2026-12-10: over the porch's bench too)
# The porch's bench (2026-12-10) went in the fourth version (2026-12-14: no bench, the morning comes by itself; RED's
# pattern 201 is in the hall's west wall behind it, its stub in the pier that stands there again: PIERS). Its board
# VAULT OPENS 11.45 A.M. (map29.zs Map29Board, 20577) on the pier's street face, as high as it hung over the bench (66..122
# over the pavement, under the soffit at 128); the safe deposit's clock on the porch's edge where it was (CLOCKS).
PORCH_CLOCK_Y = SD[1] + 336
BOARD = dict(x=2440 - 1, y=SD[1] + 320, angle=180, height=58)
CLOCK_POST = (2328, 8, 2344, 24)        # the street clock's post (stage 1: THE MORNING), where MAP22 has its street
                                        # clock (160, -688); by the gate's east end at (2360, 40) until 2026-12-13, where
                                        # the east pier stands now
# The scaffold board on the hoarding's north panel (2026-12-11; until then painted on the panel, AJ29HB): a body, a
# board 14 wide and 4 thick stood on the pavement against the panel by the gap, its top 126 over the pavement (the
# hoarding 144). Its face AJ29SB, its edges AJ29SE (gfx_secondfix.scaffold_board). It stands 6 north of the gap's edge
# (the squeeze's mouth stays 48), clear of the notice; drawn with the street (a feature of its pavement).
SITE_PLANK = (2048, -2186, 2052, -2172)
SITE_PLANK_TOP = 126
# Two piers on the safe deposit's front, 40 deep: behind the gallery's bay (SD y 704..768) the wall is only 16 thick, and
# a portal's stub needs 32 or more (ajarmap.pattern, bay: stub=). A pier is a body to the sky (PIER_STONE, the front
# without its windows), hollow where the stub is: (y1, y2) its north and south ends. The first stood behind the hall's
# pattern on the west wall (SD y 288..352) until the pattern went to the south wall (2026-12-10): a plain pier now,
# kept so that the front's look does not change; its hollow holds nothing (outside the level, as the wall behind it;
# a body filled to the sky there would be a top 40 wide that mapcheck takes for a slot).
PIERS = [(SD[1] + 280, SD[1] + 360), (SD[1] + 696, SD[1] + 776)]     # (the first went on 2026-12-10 for the porch's
                                        # bench, and stands again since 2026-12-14: RED's pattern's stub, the fourth version)
PIER_X = 2440                           # its street face; the stub behind it from 2448 to the hall's wall at SD[0]
PIER_STONE = "AJ29PR"
CLOCK_POST_H = 112


def sdp(x, y):
    return (x + SD[0], y + SD[1])


def street():
    # the forecourt: floor 0, slabs (to the gateway's passage; its last 16 the gateway, below); the street clock's post
    box = (WF, FORE_S, EF, GATE_BACK)
    ajarmap.shaped(m, box, pools(STREET_LAMPS, LT, box) + [
        (CLOCK_POST, dict(floor=CLOCK_POST_H, ftex="AJTRIMF", side="AJSTEEL"))],
        floor=0, light=LT, ftex=SLABS, wall=HOUSES_W, **OPEN)
    # the street: pavements (floor 8, kerbs) and the carriageway
    box = (WF, STREET_S, EF, FORE_S)
    ajarmap.shaped(m, box, pools(STREET_LAMPS, LT, box) + [
        ((CW[0], STREET_S, CW[1], FORE_S), dict(floor=0, ftex=ASPHALT)),
        (SITE_PLANK, dict(floor=PAVE + SITE_PLANK_TOP, ftex="AJBOARD", side="AJ29SE"))],
        floor=PAVE, light=LT, ftex=SLABS, side=KERB, wall=HOUSES_W, **OPEN)
    px1, py1, px2, py2 = SITE_PLANK
    m.line((px2, py1), (px2, py2), lower="AJ29SB")                      # the scaffold board's face (its edges: side)
    # the safe deposit's pavement, wider, and its porch
    box = (EF, STREET_S, SD_FRONT, SD_N)
    body = dict(floor=SKY_TOP, ftex="AJTRIMF", side=PIER_STONE)
    piers = []
    for y1, y2 in PIERS:
        # (under the porch, the first since 2026-12-10: a body to the porch's soffit, 128, not to the sky)
        b = dict(body, floor=128) if PORCH[1] <= y1 and y2 <= PORCH[3] else body
        piers += [((PIER_X, y1, PIER_X + 8, y2), b), ((PIER_X + 8, y1, SD_FRONT, y1 + 8), b),
                  ((PIER_X + 8, y2 - 8, SD_FRONT, y2), b), ((PIER_X + 8, y1 + 8, SD_FRONT, y2 - 8), dict(d_hole=1))]
    first = len(m.sectors)
    ajarmap.shaped(m, box, pools(STREET_LAMPS, LT, box) + [(PORCH, dict(ceil=128, ctex=SOFFIT, light=LT + 30))]
                   + pools(STREET_LAMPS, LT + 30, PORCH) + piers,
                   floor=PAVE, light=LT, ftex=SLABS, wall=FACADE, **OPEN)
    for i in range(len(m.sectors) - 1, first - 1, -1):                 # the piers' hollows: the stubs' places
        if m.sectors[i].get("d_hole"):
            del m.sectors[i], m.polys[i]
    for p in STREET_LAMPS:
        m.thing(*p, LAMP, id=LAMP_TID)
    m.thing(START["x"], START["y"], 1, angle=START["angle"])

    # the gateway, MAP22's THEN (map_dayreturn, THE GATE AND THE HIGH STREET; task square-29, 2026-12-13): the street
    # open to the sky over it, no lintel; west of the piers the forecourt runs on to the square's side (y 64) under the
    # street's sky, and along that line the fence from the west front to the west pier;
    # the two piers stone bodies the fence's height under the sky, the east one on to the east front, their faces on
    # the square's side blocking; the passage between them open to the sky; the iron gate at its far end (y 48), shut
    # until the turn (GATE_ID: map29.zs GateFalls takes its bars away). (Until 2026-12-13 the bars stood in the fence's
    # line at y 64 and the Institute's notice had a second copy on the fence's street side, x 2144..2208.)
    (p1, p2), (q1, q2) = GATE_PIERS
    open_ = dict(ceil=SKY_TOP, ctex="F_SKY1", light=LT)
    m.cut((WF, FENCE_Y), (p1, FENCE_Y), (GATE[0][0], FENCE_Y), (GATE[1][0], FENCE_Y), (q2, FENCE_Y))
    # (a body since 2026-12-16, the piers' depth and height: until then a middle texture across the line at FENCE_Y, which
    # stopped him and the monsters and let sight, shots and fireballs through: Vadim, "monsters can shoot me through the
    # fence")
    m.sector(rect(WF, GATE_BACK, p1, FENCE_Y), floor=PIER_TOP, ftex="AJTRIMF", wall=HOUSES_W, side=FENCE, **open_)
    pier = dict(open_, floor=PIER_TOP, ftex="AJTRIMF", wall=GATE_STONE, side=GATE_STONE)
    m.sector(rect(p1, GATE_BACK, p2, FENCE_Y), **pier)
    m.sector(rect(q1, GATE_BACK, q2, FENCE_Y), **pier)
    m.sector(rect(GATE[0][0], GATE_BACK, GATE[1][0], FENCE_Y), floor=0, ftex=SLABS, wall=HOUSES_W, **open_)
    # the piers' faces on the square's side; the east one's first 16, and the rest of it, each one picture from its west
    # end wherever the square's grid cuts it (the bench's end at x 2392: MAP22's bench is a slab there, its face whole)
    m.line((GATE_PIERS[0][0], FENCE_Y), (GATE_PIERS[0][1], FENCE_Y), lower=GATE_STONE, blocking=True)
    q1, q2 = GATE_PIERS[1]
    m.cut((q1 + 16, FENCE_Y))               # (the bench's end was there until 2026-12-23)
    m.line((q1, FENCE_Y), (q1 + 16, FENCE_Y), lower=GATE_STONE, blocking=True, exact="lower")
    m.line((q1 + 16, FENCE_Y), (q2, FENCE_Y), lower=GATE_STONE, blocking=True, exact="lower")
    for x in (GATE[0][0], GATE[1][0]):          # their returns to the passage, pegged as the faces
        m.line((x, GATE_BACK), (x, FENCE_Y), lower=GATE_STONE)
    m.line((WF, FENCE_Y), (p1, FENCE_Y), lower=FENCE, blocking=True, exact="lower")
    cut_line(*GATE, mid=GATE_BARS, midboth=True, blocking=True, dontpegbottom=True, exact=True)


street()


def front(x, y1, y2, tex, windows=(), win=None):
    """A run of a front (x fixed) in `tex`, with `win` on the 64-long pieces starting at `windows` (each a y, or
    (y, texture): a window that names its own picture). A window piece of an aligned front starts on a multiple of 64,
    where the front's bay is: a piece laid 16 or 32 off it shows half a window, a pier in its middle.
    The run is drawn as the stretches between its windows, not under them: a window piece that something else cuts
    (a lamp's pool in the pavement) would otherwise take the run's texture in its parts (Map.textmap: an edge that is
    no line of its own takes the first line it lies on), as the exchange's did."""
    cur = y1
    for w in sorted(((w if isinstance(w, tuple) else (w, win)) for w in windows), key=lambda w: w[0]):
        y, t = w
        if (t in m.align or tex in m.align) and y % 64:
            raise ValueError(f"front at x {x}: the window piece {t} at y {y}: a window piece of an aligned front must "
                             "start on a multiple of 64: the bay's arch is cut otherwise")
        assert cur <= y and y + 64 <= y2, (x, y1, y2, y)
        if cur < y:
            cut_line((x, cur), (x, y), mid=tex)
        cut_line((x, y), (x, y + 64), mid=t)
        cur = y + 64
    if cur < y2:
        cut_line((x, cur), (x, y2), mid=tex)


def over(a, b, tex, both=False):
    """The wall over an opening a-b carries on as `tex` (a front laid from the sky's edge: top-pegged)."""
    m.line(a, b, upper=tex, dontpegtop=True, **(dict(lower=tex, dontpegbottom=True) if both else {}))


# =================================================================================================================
# THE WEST SIDE: the department store (MAP08: the dock and the fitting shop by excerpt), the building site
# =================================================================================================================
DX8, DY8 = 1600, -2304
DOCK_DOOR = (-688, -560)                # its y, in the street's west front (x 1984..2048)
SHOP_DOOR = ((1072, -624), (1088, -528))
RACK = [dict(x=1040, y=y, angle=180) for y in (-1024, -928, -832)]       # three door places on its east wall
PATTERN_SHOP = ((984, -400), (1048, -400))
SHOP_WALL = f"AJ8SH{H8.LOOK}"
# the fitters' bench (stage 2): a short bench against the east wall between the rack and the doorway from the dock,
# the works order pinned on the wall over it (map29.zs Map29Sheet, gfx_secondfix AJ2VA0), what it says on USE
FITTERS_BENCH = (1040, -752, 1072, -640)
SHEET = dict(x=1071, y=-696, angle=180, height=10)      # (over the bench's top at 32: 42..85 over the floor)


DOCK_REVEAL, GATE_THICK = 4, 8          # the dock's gate: behind the front's line, a leaf's thickness


def store():
    ft, fs = len(m.things), len(m.sectors)
    dock = (-512, 1520, 384, 1840)
    shop = H8.SHOP
    inside = lambda b, box: box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]
    src = trimmed(H8.m, lambda *b: inside(b, dock) or inside(b, shop))
    ajarmap.excerpt(m, src, (-100, 1680), DX8, DY8, nailed=False)
    ajarmap.excerpt(m, src, (-580, 1300), DX8, DY8, nailed=False)
    peaceful(ft, fs)
    # MAP08's lever on the shop's east wall (the grille's) is a plain piece of wall here: no grille, no cage. Its
    # picture goes too (2026-12-16, Vadim: "do we need this false switch?"; until then the line did nothing but still
    # wore the lever, AJ8LV3): the shop's wall as either side of it
    lever = ((-528 + DX8, 1824 + DY8), (-528 + DX8, 1888 + DY8))
    plain(*lever)
    for k in ("mid", "exact"):
        m.lineprops[frozenset(lever)].pop(k, None)
    # MAP08's crate by the dock's south wall stands 32 from it: carried to the wall, so that nobody goes into the slot
    crate = next(dict(m.sectors[i]) for i in range(fs, len(m.sectors))
                 if m.polys[i][0] in ((1792, -752), (1856, -752), (1792, -688), (1856, -688))
                 and m.sectors[i]["floor"] == 48)
    carve(fs, (1792, -784, 1856, -752), [((1792, -784, 1856, -752),
                                          dict(floor=48, ftex=crate["ftex"], side=crate["side"]))])
    # the rack: a plinth along the east wall (8 high, 24 deep) and four posts (96), three places between them
    carve(fs, (1048, -1080, 1072, -768),
          [((1048, -1080, 1072, -768), dict(floor=8, ftex="AJ8WD3", side="AJ8WD3"))] +
          [((1048, y, 1072, y + 8), dict(floor=96, ftex="AJ8WD3", side="AJ8WD3")) for y in (-1080, -984, -888, -776)])
    # the trade entrance: the dock doorway from the street (128 wide), and from the dock into the shop
    y1, y2 = DOCK_DOOR
    # its gate (task same-town, 2026-12-28; gfx_sametown AJ30GK*): two leaves of boards folded back into the passage, each
    # a body GATE_THICK thick along its jamb, 112 clear between them, the way open at every hour of this level; MAP30
    # THEN, at 15.30, has them shut. Their hours beside it: V4.HOURS_BOARDS. The doorway takes the morning's light
    k = dict(floor=0, ceil=192, light=LT, wall="AJTRIM", ftex="AJ8FK3", ctex="AJTRIMF", id=OUTDOOR_TAG)
    gx, d = WF - DOCK_REVEAL, GATE_THICK
    m.sector(rect(gx, y1, WF, y2), **k)
    m.sector(rect(1984, y1 + d, gx, y2 - d), **k)
    for a, b, face in ((y1, y1 + d, "AJ30GKL"), (y2 - d, y2, "AJ30GKR")):
        m.sector(rect(1984, a, gx, b), **dict(k, floor=192, side="AJ30GKE"))
        y = b if a == y1 else a
        m.line((1984, y), (gx, y), lower=face)
        m.cut((1984, y), (1984, a + b - y))
    over((WF, y1), (WF, y2), STORE)
    over((1984, y1), (1984, y2), "AJ8K3")
    (a1, b1), (a2, b2) = SHOP_DOOR
    m.sector(rect(a1, b1, a2, b2), floor=0, ceil=128, light=130, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    over((a2, b1), (a2, b2), "AJ8K3")
    over((a1, b1), (a1, b2), "AJ8SH3", both=True)
    # the fitters' bench: 32 high (as MAP08's benches), against the east wall
    carve(fs, FITTERS_BENCH, [(FITTERS_BENCH, dict(floor=32, ftex="AJ8WD3", side="AJ8WD3"))])
    # the front: show windows either side of the trade entrance, shut for the night (the 14th is a closed day): the
    # blinds down, one here and there stopped short of the sill
    front(WF, -1264, y1, STORE, windows=((-1216, BLIND), (-1088, BLIND_SLOT), (-960, BLIND), (-832, BLIND)))
    front(WF, y2, FORE_S, STORE, windows=((-448, BLIND_SLOT), (-320, BLIND)))


store()

SITE = (1792, -2304, 2032, -1792)
# The building site (the second version, 2026-12-11; the fitter's lab's site, tools/map_fitter.py, src/zscript/site.zs):
# entered from the street by a squeeze through the hoarding (SITE_GAP: a panel gone, its neighbours broken: gfx_secondfix
# AJ29HA, AJ29HB; a scaffold board stood against the north one, a body: SITE_PLANK), empty hands only. Across the site, north to south, the first courses
# of a brick wall (32 high) with a stone pier in it and in the pier SITE_FRAME (ajarmap.site, frame kind 19): a door frame
# facing east to the gap, with no room behind it, its plate ROOM 14 / NOT BUILT on the north jamb. He walks round the
# wall at both ends. BLANK IV leans on a fitters' trestle (a board on four legs, a 3D floor, TRESTLE_TAG) east of the
# wall; the site lamp by the pier's north end (LAMP_TID: out by day). The pier stands 144 high under the sky by closing
# strips (CLOSE deep, at SKY_LOW: the sky rule's, as the square's) along its faces and ends, so that it does not go up
# to the street's sky at 512 (a wall to the sky) and nothing over 144 is drawn behind it.
SITE_FRAME = 160                        # line id: the site frame (ajarmap.site; the lab's number)
SITE_GAP = (-2240, -2192)               # the squeeze in the hoarding (y; line id 500, ajarmap.squeeze), its mouth at x WF
SITE_FRONT, SITE_BACK = 1896, 1880      # the wall's east and west faces
SITE_MOUTH = (-2080, -2016)             # the frame's mouth on the east face (y)
SITE_PIER = (-2160, -1936)              # the stone pier the frame is set in: a jamb of 80 either side of the mouth
SITE_COURSES = ((-2240, -2160), (-1936, -1856))     # the first courses either side, 32 high; 64 of ground round each end
TRESTLE = (1952, -2192, 1976, -2096)    # the fitters' trestle: a board 24 by 96, 36 to 44 up (a 3D floor), four legs
TRESTLE_TAG = 2982
TRESTLE_CONTROL = (200, -3300, 264, -3236)          # its control sector, off the map (west of the back lane)
TRESTLE_LEGS = [(x, y, x + 8, y + 8) for x in (1956, 1964) for y in (-2188, -2108)]
BLANK4_AT = dict(x=1984, y=-2144, angle=0)          # BLANK IV, leaning on the trestle's east side, facing the gap
BLANK5_AT = dict(x=1964, y=-2086, angle=90)         # BLANK V (the third version), leaning on its north end, by the frame
SITE_LAMP = (1928, -1912)               # the site lamp, by the pier's north end
SITE_STONE, SITE_BRICK = "AJ29PT", "AJ4XR"          # the pier (ashlar in the lab's stone), the courses
SITE_PLATE = "AJ29PL"                   # the plate ROOM 14 / NOT BUILT (the lab's AJSITEP's) on the pier's stone
CLOSE = 8                               # a closing strip's depth (the sky rule: THE SKY OVER THE SQUARE, RING)


def site():
    x1, y1, x2, y2 = SITE
    ground = dict(floor=0, light=LT + 40, ftex="AJPIT", wall=HOUSES_W, **OPEN)   # (lit: seen from afar it is a wall, not a hole)
    low = dict(ceil=SKY_LOW_SITE, d_closing=1)
    p1, p2 = SITE_PIER
    m1, m2 = SITE_MOUTH
    course = dict(floor=32, ftex="AJ4XF", side=SITE_BRICK)
    first = len(m.sectors)
    ajarmap.shaped(m, SITE, [
        ((x1, -2232, x1 + 32, -2136), dict(floor=40, ftex="AJBOARD", side="AJWOOD")),     # stacked planks, behind the wall
        ((x1, -1952, x1 + 32, -1904), dict(floor=32, ftex="AJ4XF", side="AJ4XR")),         # a heap of bricks
        ((TRESTLE[0], TRESTLE[1], TRESTLE[2], TRESTLE[3]), dict(id=TRESTLE_TAG)),
        *[(leg, dict(id=TRESTLE_TAG, floor=36, side="AJWOOD", ftex="AJBOARD")) for leg in TRESTLE_LEGS],
        *[((SITE_BACK, a, SITE_FRONT, b), course) for a, b in SITE_COURSES],
        # the closing strips: before the pier's two faces, and on the courses at its two ends
        ((SITE_FRONT, p1, SITE_FRONT + CLOSE, p2), low),
        ((SITE_BACK - CLOSE, p1, SITE_BACK, p2), low),
        ((SITE_BACK, p1 - CLOSE, SITE_FRONT, p1), dict(course, **low)),
        ((SITE_BACK, p2, SITE_FRONT, p2 + CLOSE), dict(course, **low)),
        # the pier (solid) and the frame's recess and the ground behind its line (ajarmap.site makes those)
        ((SITE_BACK, p1, SITE_FRONT, p2), dict(d_hole=1)),
        ((SITE_BACK - ajarmap.STUB, m1, SITE_BACK, m2), dict(d_hole=1)),
    ], **ground)
    for i in range(len(m.sectors) - 1, first - 1, -1):
        if m.sectors[i].get("d_hole"):
            del m.sectors[i], m.polys[i]
    rec = len(m.sectors)
    ajarmap.site(m, (SITE_FRONT, m1), (SITE_FRONT, m2), (-1, 0), 0, SITE_FRAME, wall=SITE_STONE,
                 plate_tex=SITE_PLATE, ground=dict(ground))
    # the ground behind the frame's line (ajarmap.site's, STUB deep): its first CLOSE a closing strip, as the pier's back
    stub = rec + 1
    assert m.polys[stub] and min(v[0] for v in m.polys[stub]) == SITE_BACK - ajarmap.STUB
    m.polys[stub] = _cw(rect(SITE_BACK - ajarmap.STUB, m1, SITE_BACK - CLOSE, m2))
    m.sector(rect(SITE_BACK - CLOSE, m1, SITE_BACK, m2), **dict(ground, **low))
    for a, b in ((p1, m1), (m2, p2)):                                  # the pier's faces: stone, to the strips' 144
        for x in (SITE_FRONT, SITE_BACK):                               # (laid from the ground, as the plate)
            m.line((x, a), (x, b), mid=SITE_STONE, dontpegbottom=True)
    for y in (p1, p2):
        m.line((SITE_BACK, y), (SITE_FRONT, y), mid=SITE_STONE, dontpegbottom=True)    # its ends, over the courses
    # its north wall: the flank of the house beside it, bare brick (the houses' backs' picture), THE ARCADE 16 behind it
    # (task arcade-one-wall, 2026-12-25: until then the street's front, shut shops looking onto the site)
    cut_line((x1, y2), (x2, y2), mid="AJ29LC")
    m.thing(*SITE_LAMP, LAMP, id=LAMP_TID)
    m.thing(BLANK4_AT["x"], BLANK4_AT["y"], ajarmap.DOOR_T, angle=BLANK4_AT["angle"], args=(0, ajarmap.BLANK4, 0, 0))
    m.thing(BLANK5_AT["x"], BLANK5_AT["y"], ajarmap.DOOR_T, angle=BLANK5_AT["angle"], args=(0, ajarmap.BLANK5, 0, 0))
    ajarmap.places_only(m, x1 + 32, y1 + 32)                           # the level's Stray pool: its stray places alone
    # the trestle's board: a solid 3D floor 36..44 over the trestle's sectors; its control sector off the map
    c = TRESTLE_CONTROL
    m.sector(rect(*c), floor=36, ceil=44, light=LT + 40, wall="AJWOOD", ftex="AJBOARD", ctex="AJBOARD")
    m.line((c[0], c[1]), (c[0], c[3]), special=160, args=(TRESTLE_TAG, 1, 1, 255), dontdraw=True)
    for p, q in (((c[0], c[3]), (c[2], c[3])), ((c[2], c[3]), (c[2], c[1])), ((c[2], c[1]), (c[0], c[1]))):
        m.line(p, q, dontdraw=True)
    # the hoarding: a body 16 deep and 144 high along the front, the fence's panels and the notice on it; the squeeze
    # through it (a panel gone: its neighbours broken, AJ29HA south of it and AJ29HB north; the scaffold board stood
    # against that is SITE_PLANK, drawn with the street); over its two ends the houses' front (as MAP30's: same-town)
    g1, g2 = SITE_GAP
    m.sector(rect(x2, y1, WF, g1), floor=144, light=LT, ftex="AJTRIMF", wall=HOUSES_W, side=FENCE, **OPEN)
    m.sector(rect(x2, g2, WF, y2), floor=144, light=LT, ftex="AJTRIMF", wall=HOUSES_W, side=FENCE, **OPEN)
    gap = len(m.sectors)
    ajarmap.squeeze(m, (WF, g1), (WF, g2), (-1, 0), PAVE)
    m.sectors[gap].update(ceil=SKY_TOP, ctex="F_SKY1", light=LT - 30, wall=FENCE, side=FENCE)    # a slot open to the sky
    # (the pieces first: an edge cut by the pavement's lamp pools takes the first line it lies on, Map.textmap)
    cut_line((WF, g1 - 64), (WF, g1), lower="AJ29HA", blocking=True, exact="lower")
    cut_line((WF, g2), (WF, g2 + 64), lower="AJ29HB", blocking=True, exact="lower")
    cut_line((WF, -2080), (WF, -2016), lower=NOTICE)
    cut_line((WF, y1), (WF, y2), lower=FENCE)
    cut_line((x2, y1), (x2, y2), lower=FENCE)
    m.line((WF, y1), (WF, y2), blocking=True)          # (but the squeeze's own piece, ajarmap.squeeze's: not blocking)


def _cw(poly):
    from udmf import _clockwise
    return _clockwise([tuple(v) for v in poly])


SKY_LOW_SITE = SQ.SKY["ceil"]           # = SKY_LOW (below), the closing strips' sky
site()
front(WF, -1792, -1264, HOUSES_W)
front(WF, STREET_S, -2304, HOUSES_W)

# =================================================================================================================
# THE EAST SIDE: the night room, the telephone exchange's front, the archway, the yard (MAP04), the roofs
# =================================================================================================================
# The night room went to the Palace in the fourth version (2026-12-14: map_secondfix_v4.night_room); on its ground X1,
# MAP30's (map_secondfix_v4.x1), its way out into the hall from the street (backrooms.HALL: y -368..-272, as NR_HALL)
NR_HALL = XR.HALL

EXCH_PORCH_BOX = (EF, -912, 2432, -784)
EXCH_DOOR = ((2432, -880), (2432, -816))
# The call office (the second version, 2026-12-11): a real room behind the exchange's shut front door, in MAP09's look
# (its call office's walls, floor and ceiling; call boxes with their doors, a counter, a bench, the office clock at a
# quarter to twelve), shut for the night, nobody in it. 144 deep (x), 416 long (y). Its one way in is a Stray door:
# STRAY place 0 (ajarmap.stray_place, line STRAY_ID) in its east wall, facing the front door; the ground before that is
# the level's first counted secret (CALL_SECRET, special 1024: the only sector of it, crossed by every way from the
# place). The prizes stand before the counter, in line with the place: the first thing seen through the open Stray
# door. The way out is the front door (CALL_DOOR_TAG): USE from inside opens it, every time (Door_Raise, repeatable,
# playeruse only: no monster opens it), it shuts by itself after CALL_DOOR_WAIT tics; from the street it is the shut
# door it always was, with nothing to use. (Until 2026-12-11 the line worked once: Vadim opened it, stepped out and
# back in while it stood open, it shut, and he was shut in.) Its stub (behind the place's line) is CALL_STUB deep,
# not STUB: the yard's balcony (MAP04's) begins at x 2624, and the stub must stop short of it (sharing an edge would
# join the two).
CALL_BOX = (2444, -1088, 2588, -672)    # the room (x 2436..2444: the front door and its reveals in the front's wall)
CALL_LOOK = dict(wall="AJ9L1", ftex="AJ9F1", ctex="AJ9CL1")       # map_hinges9's CALL, look 1
CALL_FLOOR, CALL_CEIL = PAVE, PAVE + 192
CALL_SECRET = (2524, -880, 2588, -816)  # the ground before the Stray place
CALL_DOOR_TAG = 2983
CALL_DOOR_WAIT = 105                    # 3 seconds, then it shuts
CALL_STUB = 18                          # (> a player's radius, 16: he can step back through the Stray door)
CALL_PRIZES = [(2003, 2556, -864), (2013, 2516, -856), (2046, 2524, -912), (2046, 2556, -912)]
# a rocket launcher and a soul sphere on the floor before the counter; two boxes of rockets on it


def exchange():
    x1, y1, x2, y2 = EXCH_PORCH_BOX
    m.sector(rect(*EXCH_PORCH_BOX), floor=PAVE, ceil=128, light=LT - 10, wall=EXCH_PORCH, ftex=SLABS, ctex=SOFFIT)
    over((EF, y1), (EF, y2), EXCH)
    (a, b) = EXCH_DOOR
    trim = dict(floor=PAVE, ceil=PAVE + 96, light=LT - 30, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.sector(rect(2432, a[1], 2436, b[1]), **trim)                         # the door's reveal on the porch
    door = len(m.sectors)
    m.sector(rect(2436, a[1], 2440, b[1]), floor=PAVE, ceil=PAVE, light=LT - 30, wall="AJHDOR", ftex="AJTRIMF",
             ctex="AJTRIMF", id=CALL_DOOR_TAG)                             # the shut door (a leaf 4 thick)
    m.sector(rect(2440, a[1], CALL_BOX[0], b[1]), **dict(trim, light=150))  # ... and its reveal inside
    m.line(a, b, upper=EXCH_PORCH, dontpegtop=True)
    m.line((2440, a[1]), (2440, b[1]), special=12, args=(CALL_DOOR_TAG, 16, CALL_DOOR_WAIT), playeruse=True,
           repeatspecial=True, back=door)                                   # USE from inside only, every time
    for y in (a[1], b[1]):
        m.line((2436, y), (2440, y), mid="AJTRIM", dontpegbottom=True)     # the door's track
    m.line((CALL_BOX[0], a[1]), (CALL_BOX[0], b[1]), upper=CALL_LOOK["wall"], dontpegtop=True)
    m.cut((EF, -880), (EF, -816))
    m.line((EF, -880), (EF, -816), mid=SIGN_EX, upper=EXCH, dontpegtop=True)      # its sign, hung under the porch's edge
    x2a, x2b = XR.X2_OUT[1], XR.X2_OUT[3]                            # X2's way out (map_secondfix_v4): MAP30's front
    front(EF, -1104, x2a, EXCH, windows=(-1088,), win=EXCH_WIN)         # THEN there, its window at -1024 gone
    front(EF, x2b, y1, EXCH)
    front(EF, y2, -656, EXCH, windows=(-768,), win=EXCH_WIN)
    call_office()


def call_office():
    cx1, cy1, cx2, cy2 = CALL_BOX
    booth = dict(ftex="AJ9WD1", side="AJ9BS1", floor=CALL_FLOOR + 128)
    case = dict(ftex="AJ9VT1", side="AJ9V1", floor=CALL_FLOOR + 40)
    seat = dict(ftex="AJ9BN1", side="AJ9BN1", floor=CALL_FLOOR + 16)
    ajarmap.shaped(m, CALL_BOX, [
        ((2460, -736, 2524, -672), booth), ((2524, -736, 2588, -672), booth),       # two call boxes
        ((2492, -928, 2588, -896), case),                                          # the counter
        ((2444, -1088, 2540, -1060), seat),                                        # the bench, under the clock
        ((2444, -960, 2588, -736), dict(light=164)),                               # the night lamps' pool
        (CALL_SECRET, dict(light=172, special=1024)),
    ], floor=CALL_FLOOR, ceil=CALL_CEIL, light=144, **CALL_LOOK)
    for x in (2460, 2524):
        cut_line((x, -736), (x + 64, -736), lower="AJ9B1")                       # the call boxes' doors
    clock = ((2464, cy1), (2528, cy1))      # the office clock, as MAP09's: painted for a piece at 32 along the wall
    m.cut(*clock)
    m.line(*clock, mid="AJ9OC1", exact=True)
    ajarmap.stray_place(m, 0, (cx2, CALL_SECRET[1]), (cx2, CALL_SECRET[3]), (1, 0), CALL_FLOOR, target=ajarmap.HOME,
                        stub=CALL_STUB)
    m.line((cx2, CALL_SECRET[1]), (cx2, CALL_SECRET[3]), upper=CALL_LOOK["wall"], dontpegtop=True)
    for t, x, y in CALL_PRIZES:
        m.thing(x, y, t, angle=0)


exchange()

DX4, DY4 = 2880, -1344                  # MAP04 -> this map
ARCH = (EF, DY4 + 64, 2848, DY4 + 160)  # the archway: covered to x 2528, then an alley under the sky
ARCH_COVER = 2528


def yard():
    ft, fs = len(m.things), len(m.sectors)
    washdoor = (-48, 80, -32, 144)
    src = trimmed(H4.m, lambda x1, y1, x2, y2: (-256 <= x1 and x2 <= 1920 and 0 <= y1 and y2 <= 1536
                                                and (x1, y1, x2, y2) != washdoor))
    ajarmap.excerpt(m, src, (768, 600), DX4, DY4, nailed=False)
    peaceful(ft, fs, light=(LT, 170))
    # MAP04's path from its gate (H4.PATH under the sky) led from the gate passage, which is not here: the yard's own
    # setts instead, so that no pale strip runs into the south front. (Its porches, covered, keep their flags.)
    for s in m.sectors[fs:]:
        if s["ftex"] == H4.PATH and s["ctex"] == "F_SKY1":
            s["ftex"] = H4.YARD["ftex"]
    # the archway from the street, into the wash house's porch (the wash house is not here)
    x1, y1, x2, y2 = ARCH
    for a, b in ((x1, V4.ARCH_GATE_X), (V4.ARCH_GATE_X, ARCH_COVER)):    # (split where its gate shuts by day: stage 2
        m.sector(rect(a, y1, b, y2), ceil=160, light=LT - 20, **PASSAGE4)  # of the fourth version, V4.hours)
    m.sector(rect(ARCH_COVER, y1, x2, y2), light=LT, wall=YARD_FRONT, ftex=PASSAGE4["ftex"], **OPEN)
    over((EF, y1), (EF, y2), YARD_FRONT)
    over((ARCH_COVER, y1), (ARCH_COVER, y2), YARD_FRONT)
    over((x2, y1), (x2, y2), YARD_FRONT)
    plain((x2, DY4 + 80), (x2, DY4 + 144))                               # (the wash house's door was here)
    front(EF, y2, -1104, YARD_FRONT)
    front(EF, -1472, y1, YARD_FRONT)


yard()

ROOF = 320
STAIR_IN = (3408, 3504)                 # the stairwell's door in the yard's south front (MAP04 x 528..624)
STAIR_Y = (-1456, -1360)
STAIR_TOP = (2800, 2896)
ROOF_BOX = (EF, SD[1] + 1136, 3584, -1472)
X3_WAY_HOLE = (EF, XR.X3_OUT[1], V4.X3_JOINT_X + V4.X3_STUB, XR.X3_OUT[3])     # x 2400..2448, y -1648..-1584


def roofs():
    yb = DY4                            # the yard's south front
    lo, hi = STAIR_Y
    a, b = STAIR_IN
    well = dict(light=150, wall=PASSAGE4["wall"], ftex="AJBOARD", ctex=PASSAGE4["ctex"])
    m.sector(rect(a, hi, b, yb), ceil=128, **well)                       # the door from the yard
    over((a, yb), (b, yb), YARD_FRONT)
    m.sector(rect(a, lo, b, hi), ceil=ROOF + 128, **well)                # the stair's foot
    for i in range(16):
        m.sector(rect(a - 32 * (i + 1), lo, a - 32 * i, hi), floor=20 * (i + 1), ceil=ROOF + 128, side="AJWOOD", **well)
    t1, t2 = STAIR_TOP
    m.sector(rect(t1, lo, t2, hi), floor=ROOF, ceil=ROOF + 128, **well)
    m.sector(rect(t1, lo - 16, t2, lo), floor=ROOF, ceil=ROOF + 112, **well)
    # the roof: a flat roof between the houses, chimney stacks and a skylight, the parapet over the street
    x1, y1, x2, y2 = ROOF_BOX
    first = len(m.sectors)
    slates = dict(ftex=f"AJ4M{H4.LOOK}", wall=f"AJ4G{H4.LOOK}", side=f"AJ4L{H4.LOOK}")
    ajarmap.shaped(m, ROOF_BOX, pools([WORK_LAMP], LT + 6, ROOF_BOX) + [
        *[(r, dict(floor=ROOF + WALK_H, ftex=tex, side="AJWOOD")) for r, tex in WALK],           # the plank walk
        ((EF, y1, EF + 16, y2), dict(floor=ROOF + 24, ftex="AJTRIMF", side=YARD_FRONT)),        # the parapet
        ((2640, -1640, 2704, -1576), dict(floor=ROOF + 128, ftex="AJTRIMF", side="AJBRICK")),   # chimney stacks
        ((3328, -1600, 3392, -1536), dict(floor=ROOF + 128, ftex="AJTRIMF", side="AJBRICK")),
        ((3264, -1744, 3456, -1680), dict(floor=ROOF + 16, ftex="AJ8FL3", side="AJTRIM")),     # a skylight
        *[(k, KERB) for k in WELL_KERBS],                                                       # the light well's kerb
        (WELL, dict(d_hole=1)),
        (X3_WAY_HOLE, dict(d_hole=1)),      # X3's way out under the parapet and its stub (map_secondfix_v4.x3_out_real)
    ], floor=ROOF, light=LT + 6, **slates, **OPEN)
    xa, xb = XR.X3_OUT[1], XR.X3_OUT[3]
    for a, b in ((y1, xa), (xb, y2)):                                   # nobody steps onto the parapet (over X3's way
        m.line((EF + 16, a), (EF + 16, b), blocking=True)               # out its coping, 32 over the roof: the joint's
    # (under X3's way out the front's lower is laid from the way's sky at V4.COPING_SKY, as the rest is from the street's
    # at SKY_TOP: the houses' plinth and courses run on under the opening; drawn first, so that the edge keeps it)
    cut_line((EF, xa), (EF, xb), lower=YARD_FRONT, dontpegbottom=True, lowery=SKY_TOP - V4.COPING_SKY)
    cut_line((EF, y1), (EF, y2), lower=YARD_FRONT, dontpegbottom=True)  # line, a portal, takes no blocking)
    for i in range(len(m.sectors) - 1, first - 1, -1):
        if m.sectors[i].get("d_hole"):
            del m.sectors[i], m.polys[i]
    m.thing(*WORK_LAMP, LAMP, id=LAMP_TID)
    light_well()


# The plank walk (2026-12-11: the way in for a door told by things): the fitters' duckboards laid on the roof from the
# stair's top to the lantern's stair, a pair of scaffold boards wide (48), 2 high (a step nobody notices; the walks'
# checks take the roof within 4), the boards a flat of their own for each way they run (gfx_secondfix.duckboards, drawn
# for these places on the grid), their sides AJWOOD. South from the stair's top, east along the roof, south to the
# lantern's stair (x 2992..3136 at the roof's south edge). Beside its end the fitters' work lamp (the building site's
# kind: LAMP_TID, out by day) with its pool of light: from the stair's top the lantern's end is the lit place on the
# roof. (Neither the lamp nor the lantern shows from the street: the fronts stand to the sky at 512, and the roof's
# parapet at 344 hides the roof from the pavement.)
WALK = [((2824, -1640, 2872, -1472), "AJ29WN"),         # from the stair's top (x 2800..2896) south
        ((2824, -1688, 3064, -1640), "AJ29WE"),         # east along the roof (y -1688..-1640: the flat's rows either way)
        ((3016, -1744, 3064, -1688), "AJ29WN")]         # south to the lantern's stair
WALK_H = 2
WORK_LAMP = (3112, -1720)               # by the walk's end, east of it, clear of the way up from the lantern (x 3064)


# The light well (the second version, 2026-12-11: the level's second counted secret; it replaces the loft of the
# first plan, to which there is no way): a well lined with brick in the roof south of the stair's foot, open to the
# sky, its floor the yard's (0), 320 under the roof. A kerb 16 wide and 16 high round its three open sides (no rail):
# he steps over it and drops, one way (no falling damage in this level). Its floor is one sector, the secret
# (special 1024): the bodies in it (a dustbin in the south-west corner, the downpipe from the roof's gutter in the
# south-east and the drain at its foot) stand at its walls, so that the floor round them stays one piece. The way
# out: in the wall between it and the stair's foot (y -1472..-1456) a steel door bolted on the well's side
# (ajarmap.bolted, WELL_GATE_TAG: from the stair's foot nothing opens it; USE from the well opens it for good) in a
# reveal of 4 either side (so that it opens to 124, not to the foot's ceiling), and beside it a barred window
# (sill 16, top 96, the yard's kennel bars AJ4XB) through which the blue armour is seen from the stair's foot.
# (The game has no gate whose bars are seen through that is also bolted: a barred window beside a plain bolted door.)
WELL = (3408, -1616, 3568, -1472)
WELL_KERBS = [(3392, -1632, 3408, -1472), (3392, -1632, 3584, -1616), (3568, -1632, 3584, -1472)]
KERB = dict(floor=ROOF + 16, ftex="AJTRIMF", side="AJ4G1")
# Lit (2026-12-11; until then LT - 16, and from the kerb the prizes 336 below were specks): a bulkhead lamp on the north
# wall over the gate (map29.zs Map29Bulkhead, 20578: its front, top and ends as sprites) and its light's pool on the
# floor round the armour (Map29Pool, 20579: a flat sprite added to the floor); the well's sector as lit as the lamp
# makes it. Both go out with the street's lamps in the morning (the well is under the sky: by day the day's light).
WELL_LOOK = dict(floor=0, light=LT + 32, wall="AJ4G1", ftex=H4.YARD["ftex"], raw=dict(lightfloor=24), **OPEN)
BULKHEAD_T, POOL_T = 20578, 20579
BULKHEAD = dict(x=3460, y=-1478, angle=270, height=140)    # its front 6 off the wall (y -1472), 140..154 over the floor
POOL_AT = (3432, -1516)                 # the pool's middle, by the armour (3420, -1512), 28 west of the lamp
WELL_GATE_TAG = 2984
WELL_GATE = (3440, 3504)                # the bolted door's x
WELL_WINDOW = (3408, 3432)              # the barred window's x (sill 16, top 96; a pier of 8 to the door's reveal)
WELL_BIN = [(3408, -1616), (3440, -1616), (3440, -1592), (3432, -1584), (3408, -1584)]     # a dustbin, in the corner
WELL_PIPE = (3556, -1616, 3568, -1604)  # the downpipe, from the gutter down the corner
WELL_DRAIN = (3540, -1616, 3556, -1600) # the drain at its foot (a grating)
WELL_PRIZES = [(2019, 3420, -1512), (2049, 3480, -1512), (2049, 3512, -1512)]      # blue armour, two boxes of shells
# (in the well's north half: seen from the south kerb over its edge; the armour in line with the window)


def light_well():
    x1, y1, x2, y2 = WELL
    bx = WELL_BIN
    # the floor: the well less its three bodies (all at its walls): one sector, the secret
    m.sector([(x1, y2), (x2, y2), (x2, WELL_PIPE[3]), (WELL_PIPE[0], WELL_PIPE[3]), (WELL_PIPE[0], WELL_DRAIN[3]),
              (WELL_DRAIN[0], WELL_DRAIN[3]), (WELL_DRAIN[0], y1), bx[1], bx[2], bx[3], bx[4]],
             **dict(WELL_LOOK, special=1024))
    m.sector(bx, **dict(WELL_LOOK, floor=58, ftex="AJ28DBL", side="AJ28DBN"))
    m.sector(rect(*WELL_PIPE), **dict(WELL_LOOK, floor=ROOF + 16, ftex="AJTRIMF", side="AJ29DP"))
    m.sector(rect(*WELL_DRAIN), **dict(WELL_LOOK, ftex="AJ29DG"))
    for t, x, y in WELL_PRIZES:
        m.thing(x, y, t)
    m.thing(BULKHEAD["x"], BULKHEAD["y"], BULKHEAD_T, angle=BULKHEAD["angle"], height=BULKHEAD["height"])
    m.thing(*POOL_AT, POOL_T)
    # the wall to the stair's foot: the bolted door in its reveals, the barred window
    g1, g2 = WELL_GATE
    lo = STAIR_Y[0]                                                       # -1456: the stair's foot's south wall
    rv = dict(floor=0, ceil=128, light=150, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.sector(rect(g1, lo - 4, g2, lo), **rv)
    m.sector(rect(g1, y2, g2, y2 + 4), **rv)
    ajarmap.bolted(m, (g1, lo - 4), (g2, lo - 4), (0, -1), 0, WELL_GATE_TAG, thick=8)
    m.line((g1, y2), (g2, y2), upper="AJ4G1", dontpegtop=True)
    m.line((g1, lo), (g2, lo), upper=PASSAGE4["wall"], dontpegtop=True)
    w1, w2 = WELL_WINDOW
    m.sector(rect(w1, y2, w2, lo), floor=16, ceil=96, light=150, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.line((w1, lo), (w2, lo), mid="AJ4XB", midboth=True, wrapmidtex=True, blocking=True, upper=PASSAGE4["wall"],
           lower=PASSAGE4["wall"], dontpegtop=True)
    m.line((w1, y2), (w2, y2), upper="AJ4G1", lower="AJ4G1", dontpegtop=True)


roofs()
front(EF, SD_N, ROOF_BOX[1], HOUSES_E)
front(EF, -656, NR_HALL[1], HOUSES_E)
front(EF, NR_HALL[3], FENCE_Y, HOUSES_E)

# =================================================================================================================
# THE SAFE DEPOSIT: MAP01's building, new, at SD; MAP01's calls and looks
# =================================================================================================================
LOOK1 = H1.HALL_LOOK
TALL = H1.TALL
PATTERN_HALL = (sdp(256, 0), sdp(320, 0))   # (until 2026-12-14: pattern 151 in the south wall, 32 west of BLUE's bay)
PATTERN_RED = (sdp(0, 288), sdp(0, 352))     # the fourth version: RED's pattern 201 in the west wall, MAP01's RED far side
BAY_HALL = (sdp(352, 0), sdp(416, 0))
BAY_LEDGE = (sdp(1120, 0), sdp(1184, 0))
BAY_GALLERY = (sdp(0, 704), sdp(0, 768))
PATTERN_GALLERY = (sdp(352, 832), sdp(416, 832))
GREAT_DOORS = (sdp(0, 64), sdp(0, 192))
WICKET = (sdp(-16, 208), sdp(-16, 256))
HALL_GAP = (sdp(768, 256), sdp(768, 384))
GALLERY_GAP = (sdp(320, 640), sdp(448, 640))
LANDING_GAP = (sdp(1024, 416), sdp(1024, 512))
WELL_STAIR = dict(x=(960, 1024), y=(160, 416), landing=(416, 512))     # MAP01's coordinates
# its sides and risers: steel plate jointed every 24, the steps' rise (gfx_secondfix.well_stair_side), so that the joints
# run level through all the steps, one at each step's top (2026-12-16, Vadim: "this alignment doesn't look good":
# AJSTEEL's joints every 32, hung from each step's top, stood at another height on every step); laid by place
WELL_STAIR_SIDE = "AJ29WJ"
m.align |= {WELL_STAIR_SIDE}
m.own_sides.add(WELL_STAIR_SIDE)       # as high as a step: level already
VAULT_DOOR = (sdp(1296, 256), sdp(1296, 384))
VAULT = (1312, 160, 1632, 480)
VIOLET_LEANS = dict(x=sdp(1618, 0)[0], y=sdp(0, 320)[1], angle=180)
RACK_POSTS = (1104, 1184, 1264)         # MAP01's x of the fitters' rack's posts (16 wide, 40 deep, 72 high; its west
                                        # post at 1024 went with stage 3's roof stair, 2026-12-16: one bay shorter)
LANTERN = (448, 848, 688, 1024)
LIP = (480, 832, 656, 848)
SERVICE_SQUEEZE = (sdp(704, 0), sdp(752, 0))   # (until 2026-12-14: the service stair's squeeze)
SERVICE_GRILLE = (sdp(688, -16), sdp(752, -16))  # the iron grille across the stair's head, 16 into the hall's wall
GRILLE_ID = 2977                         # its line (stage 2 opens it)
LANTERN_SQUEEZE = (sdp(712, 832), sdp(760, 832))
# The roof stair (stage 3, 2026-12-16): an empty-handed way from the lobby up to the roofs, both ways at both hours, so
# that the light well can be had by day too (the archway is shut by day). A squeeze in the lobby's north wall at its
# west end, a landing, 20 steps of 16 north up to the roof's height, a landing and a head as the lantern's stair's out
# onto the roof at its south edge (y 1136), 112 south of the light well's kerb and 64 east of the skylight; a ceiling
# all the way, in the narrow stair's look. The plate STAFF / TO THE ROOF (gfx_secondfix.roof_sign) on the lobby's
# north wall beside the squeeze, over the rack's west post, its board 86..118 over the floor (the posts are 72).
ROOF_STAIR = (1024, 1088)               # its x (the roof ends at 1088: world x 3584)
ROOF_SQUEEZE = (sdp(1032, 640), sdp(1080, 640))
ROOF_STEPS, ROOF_STEP, ROOF_RISE = 20, 20, 16   # y 704..1104
ROOF_SIGN, ROOF_SIGN_AT = "AJ29NR", (sdp(1088, 640), sdp(1248, 640))
RAIL = dict(mid="AJRAIL", midboth=True, blocking=True, dontpegbottom=True, floorpeg=True)


def P(x, y):
    return sdp(x, y)


def R(x1, y1, x2, y2):
    return rect(*sdp(x1, y1), *sdp(x2, y2))


def rails(*runs):
    for a, b in runs:
        cut_line(P(*a), P(*b), **RAIL)


def safe_deposit():
    X, Y = SD
    xs = lambda v: [X + i for i in v]
    ys = lambda v: [Y + i for i in v]
    # --- the hall (ceiling 336 as MAP01's: TALL - 16), its niches, the great doors and the wicket
    # the runner: from BLUE's bay north to the cross, the cross east to the well's gap (no arm west to a bare wall)
    ajarmap.room(m, xs([0, 352, 416, 768]), ys([0, 288, 352, 640]), lambda i, j: (j == 1 and i >= 1) or (i == 1 and j == 0),
                 ceil=TALL - 16, light=200, **LOOK1)
    for x in (128, 576):
        m.sector(R(x, -32, x + 64, 0), floor=32, ceil=112, light=255, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
        m.thing(*P(x + 32, -16), 35)
        m.line(P(x, 0), P(x + 64, 0), upper=LOOK1["wall"], lower=LOOK1["wall"], dontpegtop=True, dontpegbottom=True)
    cut_line(*GREAT_DOORS, mid=GREAT_IN, exact=True)
    ajarmap.squeeze(m, P(-16, 208), P(-16, 256), (1, 0), PAVE)            # the wicket: empty hands only
    m.line(P(0, 208), P(0, 256), upper=LOOK1["wall"], dontpegtop=True)
    # (the front's stone under the porch laid from the sky's edge as the rest of the front, as MAP30's since its porch was
    # made: top-pegged it starts at the porch's soffit, 384 higher in the picture; task same-town, 2026-12-28)
    m.line(*WICKET, upper=FACADE, dontpegtop=True, sideuser={"offsety_top": float(SKY_TOP - 128)})
    for a, b in ((48, 64), (192, 208), (256, 280), (360, 416)):
        cut_line(P(-16, a), P(-16, b), mid=FACADE, sideuser={"offsety_mid": float(SKY_TOP - 128)})
    # the front: the doors under the porch, the sign hung under its edge, the stone front either side
    cut_line(P(-16, 64), P(-16, 192), mid=GREAT_OUT, exact=True)
    # (the sign's line before the porch's edge, which it lies on: the lamps' pools cut it, and each piece takes the first
    # line laid that it lies on. Laid after it until task same-town, 2026-12-28, the sign was in no build since the pools)
    cut_line(P(-96, 64), P(-96, 192), mid=SIGN_SD, upper=FACADE, dontpegtop=True, exact=True)
    m.line((PORCH[0], PORCH[1]), (PORCH[0], PORCH[3]), upper=FACADE, dontpegtop=True)
    for yy in (PORCH[1], PORCH[3]):
        m.line((PORCH[0], yy), (PORCH[2], yy), upper=FACADE, dontpegtop=True)
    cut_line((EF, SD_N), (SD_FRONT, SD_N), mid=HOUSES_E)
    cut_line((EF, STREET_S), (SD_FRONT, STREET_S), mid=HOUSES_W)
    cut_line((WF, STREET_S), (EF, STREET_S), mid=HOUSES_W)

    # --- the well: floor -192 as MAP01's pit, its stair up the east side to the lobby
    pit = dict(light=190, ftex=f"AJPG{H1.PIT}", wall=f"AJPE{H1.PIT}", side=H1.PIT_SIDE, color=H1.WARM,
               raw=dict(lightfloor=H1.PIT_LOOK[0], lightfloorabsolute=True))
    sx1, sx2 = WELL_STAIR["x"]
    sy1, sy2 = WELL_STAIR["y"]
    ly1, ly2 = WELL_STAIR["landing"]
    m.sector(R(768, 0, sx1, 640), floor=-192, ceil=TALL, **pit)
    m.sector(R(sx1, 0, sx2, sy1), floor=-192, ceil=TALL, **pit)
    steel = dict(pit, ftex="AJSTEEL", side=WELL_STAIR_SIDE, raw={})   # (lit as the rooms: the pit's floor light is its own)
    for i in range(8):
        m.sector(R(sx1, sy1 + 32 * i, sx2, sy1 + 32 * (i + 1)), floor=-192 + 24 * (i + 1), ceil=TALL, **steel)
    m.sector(R(sx1, ly1, sx2, ly2), floor=0, ceil=TALL, **steel)
    m.sector(R(sx1, ly2, sx2, 640), floor=-192, ceil=TALL, **pit)
    # the hall's edge: railed, but for the gap where the gangway would land (a drop of 192, one way)
    rails(((768, 0), (768, 256)), ((768, 384), (768, 640)))
    # --- the lobby (MAP01's ledge), its runner to the strongroom door
    first = len(m.sectors)
    ajarmap.room(m, xs([1024, 1280]), ys([0, 256, 384, 640]), lambda i, j: j == 1, ceil=TALL - 16, light=200, **LOOK1)
    last = len(m.sectors)
    # the lobby's edge over the well: railed but for the stair's landing; the gangway raised on end at y 256..384
    rails(((1024, 0), (1024, 256)), ((1024, 384), (1024, 416)), ((1024, 512), (1024, 640)))
    gang = dict(floor=256, ftex="AJSTEEL", side=GANGWAY, light=190)
    # the fitters' rack on the north wall: four posts, three stands between them (THE NIGHT'S WORK: ajarmap.stand)
    wood = dict(ftex="AJWOOD", side="AJWOOD")
    carve(first, (1024 + X, 256 + Y, 1280 + X, 640 + Y),
          [((1024 + X, 256 + Y, 1040 + X, 384 + Y), gang)] +
          [((x + X, 600 + Y, x + 16 + X, 640 + Y), dict(wood, floor=72)) for x in RACK_POSTS], last)
    m.line(P(1024, 256), P(1024, 384), lower=GANGWAY)
    m.line(P(1040, 256), P(1040, 384), lower=GANGWAY)
    # --- the strongroom door: a reveal 16 deep under the clock, the steel door (VAULT_DOOR_TAG), the vault
    m.sector(R(1280, 256, 1296, 384), floor=0, ceil=128, light=180, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.line(P(1280, 256), P(1280, 384), upper=CLOCK_FACE, exact=True)
    ajarmap.steel(m, P(1296, 256), P(1296, 384), (1, 0), 0, VAULT_DOOR_TAG)
    vx1, vy1, vx2, vy2 = VAULT
    ajarmap.room(m, xs([vx1, vx2]), ys([vy1, 288, 352, vy2]), lambda i, j: j == 1,
                 ceil=160, light=210, color=H1.LEAF, wall="AJSAFE", rug=LOOK1.get("rug", "AJRUG"))
    # --- the gallery: MAP01's, its rail with one gap over the hall
    ajarmap.room(m, xs([0, 352, 416, 768]), ys([640, 704, 768, 832]), lambda i, j: i == 1 or (i == 0 and j == 1),
                 floor=160, ceil=TALL - 16, light=200, **dict(LOOK1, wall=f"AJHS{H1.HALL}", side=f"AJHF{H1.HALL}"))
    rails(((0, 640), (320, 640)), ((448, 640), (768, 640)))
    # --- the lantern: floor 256, glazed, open to the gallery by its lip (a drop of 96); its stair up to the roof
    lx1, ly1_, lx2, ly2_ = LANTERN
    m.sector(R(*LANTERN), floor=256, ceil=ROOF + 128, ctex="AJ8XI", light=170, wall=f"AJHS{H1.HALL}",
             ftex=LOOK1["ftex"])                                     # (glazed: MAP08's glass roof)
    m.sector(R(*LIP), floor=256, ceil=TALL, light=180, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF",
             side=f"AJHF{H1.HALL}")
    m.line(P(LIP[0], 832), P(LIP[2], 832), upper=f"AJHS{H1.HALL}", dontpegtop=True)
    for i in range(4):
        m.sector(R(496, 1024 + 24 * i, 640, 1024 + 24 * (i + 1)), floor=256 + 16 * (i + 1), ceil=ROOF + 128,
                 light=165, wall=f"AJHS{H1.HALL}", ftex="AJBOARD", ctex="AJ8XI", side="AJWOOD")
    m.sector(R(496, 1120, 640, 1136), floor=ROOF, ceil=ROOF + 112, light=165, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    # ... and the narrow stair beside it, from the gallery (a squeeze) up into the lantern: empty hands only
    ajarmap.squeeze(m, LANTERN_SQUEEZE[0], LANTERN_SQUEEZE[1], (0, 1), 160)
    m.line(*LANTERN_SQUEEZE, upper=f"AJHS{H1.HALL}", dontpegtop=True)
    narrow = dict(light=160, wall="AJTRIM", ftex="AJBOARD", ctex="AJTRIMF", side="AJWOOD")
    m.sector(R(704, 848, 768, 896), floor=160, ceil=256 + 96, **narrow)
    for i in range(4):
        m.sector(R(704, 896 + 20 * i, 768, 916 + 20 * i), floor=160 + 24 * (i + 1), ceil=256 + 96, **narrow)
    m.sector(R(704, 976, 768, 1024), floor=256, ceil=256 + 96, **narrow)
    m.sector(R(688, 976, 704, 1024), floor=256, ceil=256 + 96, **narrow)
    # --- the roof stair (stage 3): the squeeze, a landing, the steps, a landing at the top and the head
    s1, s2 = ROOF_STAIR
    ajarmap.squeeze(m, ROOF_SQUEEZE[0], ROOF_SQUEEZE[1], (0, 1), 0)
    m.line(*ROOF_SQUEEZE, upper=LOOK1["wall"], dontpegtop=True)
    y0 = 704
    m.sector(R(s1, 656, s2, y0), floor=0, ceil=128, **narrow)
    for i in range(ROOF_STEPS):
        f = ROOF_RISE * (i + 1)
        m.sector(R(s1, y0 + ROOF_STEP * i, s2, y0 + ROOF_STEP * (i + 1)), floor=f, ceil=f + 128, **narrow)
    top = y0 + ROOF_STEP * ROOF_STEPS
    assert ROOF_RISE * ROOF_STEPS == ROOF and top == 1104
    m.sector(R(s1, top, s2, 1120), floor=ROOF, ceil=ROOF + 128, **narrow)
    m.sector(R(s1, 1120, s2, 1136), floor=ROOF, ceil=ROOF + 112, light=165, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    cut_line(*ROOF_SIGN_AT, mid=ROOF_SIGN, exact=True)
    # --- the service stair, down to the well's floor: its head in the hall's south wall (the fourth version, 2026-12-14:
    # until then a squeeze, empty hands only) the stair's own width (64), an iron grille across it (GRILLE_ID), shut:
    # blocking, seen through; a door goes down it once it is open (stage 2: by day)
    serv = dict(light=150, wall="AJTRIM", ftex="AJBOARD", ctex="AJTRIMF", side="AJWOOD")
    m.sector(R(688, -16, 752, 0), floor=0, ceil=112, **serv)
    m.cut(P(688, 0), P(752, 0))
    m.line(P(688, 0), P(752, 0), upper=LOOK1["wall"], dontpegtop=True)
    cut_line(*SERVICE_GRILLE, id=GRILLE_ID, mid=GATE_BARS, midboth=True, blocking=True, dontpegbottom=True)
    m.sector(R(688, -112, 752, -16), floor=0, ceil=112, **serv)
    for i in range(8):
        m.sector(R(752 + 26 * i, -112, 752 + 26 * (i + 1), -16), floor=-24 * (i + 1), ceil=112, **serv)
    m.sector(R(960, -112, 1024, -16), floor=-192, ceil=112, **serv)
    m.sector(R(960, -16, 1024, 0), floor=-192, ceil=-192 + 128, **serv)
    m.line(P(960, 0), P(1024, 0), upper=f"AJPE{H1.PIT}", dontpegtop=True)

    # --- light: the vault's lamps in its corners (the rest is lit by the sectors, as MAP01)
    for x, y in ((1336, 184), (1608, 184), (1336, 456), (1608, 456)):
        m.thing(*P(x, y), 86)


safe_deposit()


# =================================================================================================================
# THE MORNING (stage 1; src/zscript/map29.zs, the level's handler Map29): VIOLET in the vault behind the time lock, the
# three clocks at 23.50, the bench where the player waits for the morning, the plate and the strongroom door's words,
# door 4 where the clocked door is hung at the turn, the gate that comes down, the company, and what lies about in the
# peace. Nothing of it moves before the wait; no monster is in the level before the turn (only ambushers).
# =================================================================================================================
CLOCK_T, VOICE_T, LEAF_T = 20570, 20572, 20573       # map29.zs: Map29Clock, Map29Voice, Map29Leaf (20571, Map29Bench,
                                                    # went with the benches' waits in the fourth version)
BOARD_T = 20577                         # map29.zs Map29Board: VAULT OPENS 11.45 A.M. over the porch's bench
VOICE_TID = 2996                        # the strongroom door's thing (Thing_Activate from its line)
HOURS_TID = 2995                        # the ways by the hour's voices (Map29Voice args[0] 2..7, the fourth version's
                                        # stage 2: the one nearest the USE speaks; map_secondfix_v4.hours)
GATE_ID = 2994                          # line id: the gate (2993, door 4's back wall, went with the turn's doorway)
TURN = 69                               # the ambushers' cause: the turn (ajar.zs AmbushTick: Map29.CompanyDue)
TIME_LOCK, AID_TEX = "AJ29TL", "AJ29FA"
CRATE_FACE, CRATE_TOP = "AJ29SP", "AJ29CO"
AID = ((WF, -144), (WF, -80))           # the first-aid post: a niche in the forecourt's west wall, its mouth 40..120 high
CRATE = (1792, -784, 1856, -688)        # MAP08's crate by the dock's south wall: the consignment, opened
USE = dict(special=130, playeruse=True, playeruseback=True, repeatspecial=True)   # used from either side
# the clocks: (x, y, angle, height over the floor, args (0 lit, 1 the lobby's), size in per cent)
CLOCKS = [((CLOCK_POST[0] + CLOCK_POST[2]) // 2, CLOCK_POST[1] - 1, 270, CLOCK_POST_H, 0, 125),   # the street clock
                                                                        # on its post by the gate
          (*P(1279, 320), 180, 192, 1, 240),                            # over the strongroom door, on AJ29CK's dial
          (PORCH[0] - 1, PORCH_CLOCK_Y, 180, 126, 0, 80)]               # the safe deposit's, on the porch's edge (over the
                                                                        # bench 2026-12-10..13; until then beside the sign)
# the turn's company: three waves out of door 4 (after: seconds, AjarAmbush args[2]). They stand NOW, in NOW's square
# before the old bus's door 4, two by two along the doorway's line (64 apart), so that the first wave is seen through
# door 4 from the forecourt and the gate; map29.zs Map29.LeadOut walks them through the doorway (AjarSense.Follow).
# (Until 2026-12-10 they stood THEN in front of door 4.) Each wave has spots of its own, so that a wave does not wait
# for an earlier one's slowest to clear its spot (it did, by up to 30 seconds, while they shared them): the first two by
# two on the doorway's line; the second 96 west of it and 96 east further out (clear of the lamp at (192, -80) and the
# stop's post); the third west and south of those. 64 apart at the least.
WAVE_SPOTS = [[N((64 + dx, -56 - 64 * k)) for k in range(5) for dx in (-32, 32)][:9],
              [N(p) for p in ((-32, -56), (-32, -120), (-32, -184), (160, -184), (160, -248), (160, -312))],
              [N(p) for p in ((-32, -248), (-32, -312), (128, -376), (192, -376))]]
# (NOW's kiosk, open since the second version: no wave's spot in it, none within 128 of its megasphere)
for _spot in sum(WAVE_SPOTS, []):
    _k = N(KIOSK_IN[:2]), N(KIOSK_IN[2:])
    assert not (_k[0][0] <= _spot[0] <= _k[1][0] and _k[0][1] <= _spot[1] <= _k[1][1]), _spot
    assert ((_spot[0] - N(KIOSK_MEGA)[0]) ** 2 + (_spot[1] - N(KIOSK_MEGA)[1]) ** 2) ** 0.5 > 128, _spot
WAVES = [(0, [(3001, 4), (9, 3), (3004, 2)]),          # imps, shotgun zombies, zombiemen: 2 s after the turn
         (18, [(3002, 3), (3001, 2), (69, 1)]),        # demons, imps, a hell knight: 20 s
         (43, [(3005, 2), (65, 2)])]                   # cacodemons, chaingunners: 45 s
# The turn's company's walk to the market (stage 3, 2026-12-16; map29.zs Map29.Patrol): Doom's own patrol points
# (9024: args[0] the next point's tid), two chains from before door 4 THEN through the gate (fallen by then) and down
# the High Street's carriageway, one to each of the market's west gateways and just inside it. Each monster of the
# company, once it is out of door 4 THEN and does not see the player, is given the first point of a chain (by turns) as
# its goal; one that sees him on the way fights (chasegoal off); at the chain's end it is left to Doom's chase and to
# AjarSense. The points keep clear of the square's benches (between them), the forecourt's lamp and bench (west of
# them) and the street's lamps (on the pavements). Chain k's points are PATROL_TID + 20 k + i, its common part
# PATROL_APART k west of PATROL_WAY (two things on one spot are a fault to tools/thingcheck.py).
PATROL_TID, PATROL_APART = 2900, 24
PATROL_WAY = [(2200, 560), (2200, 200), (2288, 110), (2288, -20), (2140, -100), (2180, -500), (2224, -1300),
              (2224, -2050), (2224, -2800)]
PATROL_ENDS = [[(2300, -3296), (2470, -3296)], [(2300, -3552), (2470, -3552)]]     # the north and the south gateway
# VIOLET's company (cause 10 + VIOLET, near): MAP01's own at MAP01's places, forty years early (BACK, the way back, below)
CAST = [(3004, P(540, 470), 180, 640), (3004, P(600, 170), 180, 640),   # the hall's two zombies
        (3002, P(896, 180), 90, 448),                                   # the demon in the well
        (3001, P(1160, 150), 180, 512),                                 # the imp on the lobby (MAP01's ledge)
        (3001, P(610, 740), 270, 800)]                                  # the imp on the gallery
# ... and since Vadim's fourth play (2026-12-11, of the hall with VIOLET in hand: "Obviously ambush on take violet door
# should be much bigger") thirty more on the same cause, in three beats, MAP01's five standing where they stood (MAP01's
# coordinates; laid after BACK, so that no ambusher laid before them is thinned otherwise: ajarmap.ambush):
# 1 TAKEN, at the taking (he stands in the vault): two hell knights by the fitters' rack and four imps in the lobby;
#   four demons and two spectres in the well (they come up its stair)
# 2 OUT, as he comes out toward the hall (near: each when he is within OUT_NEAR more than its way to the strongroom
#   door, and in its sight: in the lobby, at the landing, at the vault's door, never at VIOLET's place): on the gallery
#   three chaingunners and two revenants over the hall; on the hall's floor a mancubus toward the great doors, four
#   shotgun guys and four imps
# 3 LATER, about twelve seconds after the second (the same near, then LATER_AFTER): three cacodemons in the hall's
#   north, under the lantern's side, and an arch-vile at the hall's west end by the great doors (not on the easiest
#   skill, as MAP10's)
# No spot within 64 of a bay's or a pattern's mouth, the rack's stands, VIOLET's lean, the drops, the squeezes, the well's
# stair (tests: map29test.zs Company14, Run15; their spots there as Beat1, Beat2, Beat3)
TAKEN = [(69, (1104, 536), 315), (69, (1232, 536), 270),                    # the lobby: by the fitters' rack
         (3001, (1064, 120), 45), (3001, (1240, 120), 90), (3001, (1240, 470), 270), (3001, (1080, 330), 0),
         (3002, (816, 64), 45), (3002, (912, 64), 90), (3002, (816, 560), 0), (3002, (904, 576), 315),   # the well
         (58, (816, 470), 0), (58, (900, 300), 90)]
OUT = [(65, (120, 664), 315), (65, (230, 664), 315), (65, (560, 664), 315),  # the gallery, behind its rail over the hall
       (66, (680, 664), 315), (66, (340, 664), 315),                        # (further back none sees the lobby)
       (67, (140, 460), 0),                                                 # the hall's floor
       (9, (260, 560), 0), (9, (440, 520), 0), (9, (680, 520), 0), (9, (380, 400), 0),
       (3001, (200, 300), 0), (3001, (470, 190), 0), (3001, (660, 290), 0), (3001, (300, 144), 0)]
# (the last at (300, 160) until stage 3, 2026-12-16: 23 from the line from the service stair's head to RED's stub, the way
# back to RED with VIOLET: 16 south, off it by its width)
LATER = [(3005, (520, 596), 315), (3005, (620, 596), 315), (3005, (720, 590), 315),   # the hall's north, the lantern's side
         (64, (100, 128), 0)]                                               # the hall's west end, by the great doors
OUT_NEAR, LATER_AFTER, VILE_SKILL = 48, 12, 2


def out_near(p):
    """A beat's near: its way to the strongroom door (MAP01's (1296, 320)) and OUT_NEAR more."""
    return int(((p[0] - 1296) ** 2 + (p[1] - 320) ** 2) ** 0.5) + OUT_NEAR


# BACK: the third version's way back to the bench (on VIOLET's cause, near). Stage 3 (2026-12-16): the roofs' two
# cacodemons (laid as 3006, lost souls, until 2026-12-24) and the yard's three imps stand on ground he can reach by day (the roof stair), so they stay, on the turn's
# cause (there by day whether he has VIOLET or not), near as before; the other eight (the fitting shop's three, the
# dock's two, the street's three) went (False). A gone one keeps its turn in the ambushers' count (ajarmap.ambush), so
# that every ambusher after it is thinned on the easier skills as before.
BACK = [(9, (1008, -1000), 90, 512, False), (9, (1008, -460), 270, 512, False), (3001, (1008, -820), 90, 512, False),
        # the fitting shop: its east aisle by the rack, seen from the dock's doorway
        (65, (1500, -640), 0, 640, False), (3001, (1300, -720), 0, 640, False),               # the dock
        (3005, (2900, -1560), 270, 640, True), (3005, (3200, -1660), 270, 640, True),         # the roofs
        (3001, (3100, -700), 180, 640, True), (3001, (3500, -1000), 180, 640, True), (3001, (3900, -600), 180, 640, True),
        # the yard
        (66, (2224, -480), 270, 640, False), (3002, (2160, -560), 270, 640, False), (3002, (2288, -560), 270, 640, False)]
        # the street
# what lies about in the peace: (kind, x, y)
SUPPLIES = [(2001, 1776, -656), (2002, 1840, -652), (2049, 1896, -656), (2049, 1904, -612),   # the consignment
            (2048, 1768, -612), (2048, 1832, -608),
            (2012, 1920, -736),                                         # the dock's medikit
            (2012, WF - 16, -124), (2012, WF - 16, -100),               # the first-aid post by the bench
            (2011, *P(48, 96)), (2011, *P(48, 160)),                    # the hall, by the great doors
            (2012, *P(1582, 250)), (2008, *P(1582, 390)),               # the vault: MAP01's (2270, 90), (2270, 230)
            (2049, 3170, -1712),                                        # the roofs, by the lantern's stair
            (2018, *P(1152, 496)),                                      # the lobby, by the fitters' rack
            # VIOLET's bigger company (2026-12-11): what it costs, laid where he meets it (budget.py): the vault,
            # the lobby, the hall; no new weapon
            (2049, *P(1500, 200)), (2049, *P(1500, 440)), (2048, *P(1420, 200)), (2012, *P(1420, 440)),     # the vault
            (2049, *P(1260, 200)), (2048, *P(1180, 380)), (2011, *P(1100, 440)),                            # the lobby
            (2049, *P(200, 60)), (2049, *P(560, 60)), (2048, *P(640, 60)), (2012, *P(480, 60)),             # the hall
            (2046, *P(140, 600)), (2012, *P(60, 600))]


def morning():
    ajarmap.door(m, VIOLET, VIOLET_LEANS["x"], VIOLET_LEANS["y"], angle=VIOLET_LEANS["angle"])
    # (the benches' waits went in the fourth version, 2026-12-14: the gate's bench is furniture, the porch's is gone)
    # the board VAULT OPENS 11.45 A.M. on the porch's pier
    m.thing(BOARD["x"], BOARD["y"], BOARD_T, angle=BOARD["angle"], height=BOARD["height"])
    # the clocks
    for x, y, a, z, kind, size in CLOCKS:
        m.thing(x, y, CLOCK_T, angle=a, height=z, args=(kind, size))
    # the strongroom door: its plate, its words while shut
    cut_line(P(1280, 384), P(1280, 512), mid=TIME_LOCK, exact=True)
    m.line(*VAULT_DOOR, args=(VOICE_TID,), **USE)
    m.thing(*P(1288, 320), VOICE_T, id=VOICE_TID)
    # door 4: the clocked door's leaf (shown at the turn), open 120 degrees; behind it the turn's doorway
    a, b = DOOR4
    hinge = min(a, b)
    m.thing(hinge[0] - 16, hinge[1] - 28, LEAF_T, angle=330)
    m.line(*GATE, id=GATE_ID)
    # the first-aid post: a niche 32 deep, its shutter up, the FIRST AID plate on the pier over it (AJ29FA)
    (x, y1), (_, y2) = AID
    m.sector(rect(x - 32, y1, x, y2), floor=40, ceil=120, light=LT - 16, wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.cut(*AID)
    m.line(*AID, upper=AID_TEX, lower=AID_TEX, dontpegtop=True, dontpegbottom=True, exact="lower")
    # the consignment: MAP08's crate by the dock's south wall, opened, stencilled
    x1, y1, x2, y2 = CRATE
    for i, poly in enumerate(m.polys):
        if m.sectors[i]["floor"] == 48 and all(x1 <= v[0] <= x2 and y1 <= v[1] <= y2 for v in poly):
            m.sectors[i]["ftex"] = CRATE_TOP
    m.line((x1, y2), (x2, y2), lower=CRATE_FACE)
    # the company
    for w, (after, kinds) in enumerate(WAVES):
        k = 0
        for kind, n in kinds:
            ajarmap.ambush(m, TURN, kind, *WAVE_SPOTS[w][k:k + n], angle=270, after=after)
            k += n
    for kind, p, ang, near in CAST:
        ajarmap.ambush(m, 10 + VIOLET, kind, p, angle=ang, near=near)
    for kind, p, ang, near, keep in BACK:
        if keep:
            ajarmap.ambush(m, TURN, kind, p, angle=ang, near=near)
        else:
            m.ambushers += 1                    # (gone: its turn in the count kept)
    for kind, p, ang in TAKEN:
        ajarmap.ambush(m, 10 + VIOLET, kind, P(*p), angle=ang)
    for kind, p, ang in OUT:
        ajarmap.ambush(m, 10 + VIOLET, kind, P(*p), angle=ang, near=out_near(p))
    for kind, p, ang in LATER:
        ajarmap.ambush(m, 10 + VIOLET, kind, P(*p), angle=ang, near=out_near(p), after=LATER_AFTER,
                       skill=VILE_SKILL if kind == 64 else None)
    for kind, x, y in SUPPLIES:
        m.thing(x, y, kind)
    for k, end in enumerate(PATROL_ENDS):
        way = [(x - PATROL_APART * k, y) for x, y in PATROL_WAY] + end
        for i, (x, y) in enumerate(way):
            tid = PATROL_TID + 20 * k + i
            m.thing(x, y, 9024, id=tid, args=(tid + 1 if i + 1 < len(way) else 0,))


morning()


# =================================================================================================================
# THE NIGHT'S WORK (stage 2): the door puzzle, the fitter's lab's (tools/map_fitter.py, src/zscript/fitter.zs) in this
# level's own places. Three blanks lean in the fitting shop's rack; a blank is cut at a pattern (where nothing hangs) and
# hung in a bay (which takes only its plate's door, and VIOLET); the fitters' rack in the lobby has three door stands.
#   patterns  150 the fitting shop's north wall (plain), 152 the gallery's north wall (BLUE), 151 the hall's south wall (RED)
#             beside BLUE's bay
#   bays      104 the gallery's west wall (plain), 102 the hall's south wall (BLUE), 105 the lobby's south wall (RED)
#   stands    301, 302, 303 the fitters' rack on the lobby's north wall, between its four posts
# The three lines: GALLERY TO SHOP (BLANK cut at 150, hung in 104), HALL TO GALLERY (cut at 152, hung in 102), LOBBY TO
# HALL (cut at 151, hung in 105): out of the safe deposit with a door (VIOLET) only by them. The fitters' works order
# says so, pinned over the fitters' bench by the shop's rack (Map29Sheet; USE: its Map29Voice, args[0] 1).
# =================================================================================================================
BLANK1, BLANK2, BLANK3 = ajarmap.BLANKS
SHEET_T, SHEET_TID = 20575, 2997        # map29.zs Map29Sheet; the sheet's voice (Map29Voice, tid SHEET_TID, args[0] 1)
HALL_WALL, GALLERY_WALL = LOOK1["wall"], f"AJHS{H1.HALL}"
RACK_LOOK = dict(light=190, wall="AJWOOD", ftex="AJWOOD", ctex="AJWOOD")    # a stand's notch: the rack's boarded back
# The fitters' notice, DOORS / DOWN ONLY (map29.zs Map29Notice, a wall sprite 80 by 40). Every way for a door in the safe
# deposit goes down and none comes up (Vadim, 2026-12-10, carried the last blank down uncut and fetched the others after
# it). args[0] 0 the board, 1 its plain back: a second sprite 2 behind it facing the other way, so that from the far
# side nothing reads mirrored; 2 and 3 the same on two posts 40 high, standing on the floor before a rail (a board over
# a rail with nothing under it hung in the air). Both stand on the near side of the lip, in the sector one comes from:
# a sprite standing over the well (floor -192) was drawn black.
# In MAP01's coordinates: (x, y, angle it faces, height of its foot over the floor, on posts).
NOTICE_T = 20576
NOTICES = [
    (568, 852, 90, 56, False),  # the lantern's lip: hung from its lintel (the lip's ceiling 96 over the lantern's
                                # floor), its foot at 56: one passes under it
    (496, 644, 90, 0, True),    # the gallery's gap: before the rail east of it, on its posts, facing the gallery
    (764, 440, 180, 0, True),   # the hall's gap: before the rail north of it, on its posts, facing the hall
]


def night_work():
    for spot, kind in zip(RACK, ajarmap.BLANKS[:2]):                   # BLANK I and II in the shop's rack (the fourth
        m.thing(spot["x"], spot["y"], ajarmap.DOOR_T, angle=spot["angle"], args=(0, kind, 0, 0))     # version: two)
    # RED's pattern (201, RED's far side: a blank cut there is RED) in the hall's west wall where MAP01 has RED's far
    # side, its stub in the porch's pier behind it (PIERS); its tag north of it. (Until 2026-12-14 the night's work had
    # three patterns, 150, 151, 152, three bays, 104, 102, 105, and the lobby's three stands, 301..303: the third
    # version's puzzle.) YELLOW's pattern, 204, is in X2's west end (map_secondfix_v4.body).
    a, b = PATTERN_RED
    ajarmap.pattern(m, a, b, (-1, 0), 0, ajarmap.far_id(RED), RED, wall=HALL_WALL, plate=1, plate_tex="AJ29P1H", stub=32)
    m.line(a, b, dontpegtop=True)
    # the fitters' rack in the lobby: its four posts stand (safe_deposit), its stands went with the third puzzle
    # the fitters' notices at the three drops: the board facing whoever comes to the lip, its plain back behind it
    for x, y, ang, h, posts in NOTICES:
        dx, dy = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}[ang]
        m.thing(*P(x, y), NOTICE_T, angle=ang, height=h, args=(2 if posts else 0,))
        m.thing(*P(x - 2 * dx, y - 2 * dy), NOTICE_T, angle=(ang + 180) % 360, height=h, args=(3 if posts else 1,))
    # the works order over the fitters' bench, and its words on USE (at the bench's front or at the wall)
    m.thing(SHEET["x"], SHEET["y"], SHEET_T, angle=SHEET["angle"], height=SHEET["height"])
    x1, y1, x2, y2 = FITTERS_BENCH
    m.line((x1, y1), (x1, y2), args=(SHEET_TID,), **USE)
    cut_line((x2, y1), (x2, y2), args=(SHEET_TID,), **USE)
    m.thing(x2 - 8, (y1 + y2) // 2, VOICE_T, id=SHEET_TID, args=(1,))


night_work()

# The way in for a door told by things (2026-12-11; Vadim of words on the screen: "nobody read that. We need more
# clues"): the fitters' trail, their own boards, from where a cut blank is turned back to the roof lantern. The same
# board as the notices at the drops (Map29Notice, args[0] 4: DOORS / BY THE ROOF and an arrow, on two posts 40 high;
# 5 its plain back, 2 behind it), each facing whoever comes to it, the arrow on his left where the way goes on:
#   the safe deposit's porch: on the pavement before the great doors (shut for good), facing the street: the wicket
#     beside it turns a door back; the arrow points north, up the street (70 of the porch stays clear before it)
#   the archway to the houses' yard: on the pavement south of its mouth (x 2400, y -1280..-1184), facing the street;
#     the arrow into the archway
#   the yard: against its south front west of the stair's door (x 3408..3504), facing the yard; the arrow to the door,
#     the stair up to the roofs behind it
# Then the plank walk over the roof to the lantern (WALK, WORK_LAMP) and at the lantern's lip DOORS / DOWN ONLY.
TRAIL = [(2474, SD[1] + 128, 180),      # the porch (the great doors' middle; their face x 2480)
         (2394, -1336, 180),            # the archway (its mouth's south edge 56 north of the board's middle)
         (3352, -1340, 90)]             # the yard (the stair's door's west edge 56 east of the board's middle)


def trail():
    for x, y, ang in TRAIL:
        dx, dy = {0: (1, 0), 90: (0, 1), 180: (-1, 0), 270: (0, -1)}[ang]
        m.thing(x, y, NOTICE_T, angle=ang, args=(4,))
        m.thing(x - 2 * dx, y - 2 * dy, NOTICE_T, angle=(ang + 180) % 360, args=(5,))


trail()
import sys, map_secondfix_town                                       # the third version's ground (stage 1)
MEASURE += map_secondfix_town.build(sys.modules[__name__])

TOWN = map_secondfix_town
MEASURE += V4.build(sys.modules[__name__])                           # the fourth version's ground (stage 1)

# The model (tools/build.py proves it: tools/solve.py): the fourth version's, tools/puzzle29v4.py PUZZLE, the one source
# (stage 0, 2026-12-13; PLAN.md "Stage 0 as built"), with frame b a bay as built (map_secondfix_v4.frame_b: YELLOW
# alone; until 2026-12-23 the way-out door VIOLET too). The building site's frame, BLANK IV and V and
# the two stray places (the call office, the cold store: secrets) stand in the level but are out of the PUZZLE:
# solve.py refuses `daybreak` together with `sites`/`pool` (stage 0), and they lead nowhere the puzzle needs. Since
# stage 3 they are a second puzzle of their own (SITE_PUZZLE, below).
import puzzle29v4                                                    # noqa: E402
PUZZLE = puzzle29v4.puzzle()      # (frame b YELLOW's alone since 2026-12-23: 190 names no way-out door any more, fitter.zs WayOutDoor)
# The building site, proved by itself (stage 3, 2026-12-16; tools/build.py's PUZZLES, as MAP12's test bay): its frame
# (160, a site frame), BLANK IV and V on the trestle and the two stray places a blank hung there opens onto, the call
# office (its front door opens from inside onto the street) and the market's cold store (its door from inside onto the
# market, and the market is one with the street here: by its gateways by day, by PINK's old door and X3's way out at
# night). The hoarding's gap is a squeeze. None of it changes with the hour, so it is one hour here, with no daybreak
# (which solve.py does not take with sites and a pool). Its goal, "on", is only the street again: what it proves is that
# the site never keeps him (no state from which the street cannot be had again) and that nothing but the two stray
# places, a draw (`optional`, as in the third version), can be lost.
SITE_PUZZLE = dict(
    start="street", goal="on", complete=True,
    names={**ajarmap.NAMES, ajarmap.BLANK4: "BLANK IV", ajarmap.BLANK5: "BLANK V"},
    walk=[("street", "site", "", "squeeze"), ("site", "street", "", "squeeze"),     # the hoarding's gap
          ("call office", "street"),                                                # its front door, from inside
          ("cold store", "street"),                         # its door onto the market, and the market to the street
          ("street", "on")],
    frames={},
    doors={ajarmap.BLANK4: dict(blank=True, lean="site"), ajarmap.BLANK5: dict(blank=True, lean="site")},
    sites={SITE_FRAME: "site"}, pool=["call office", "cold store"], pool_only=True,
    optional=("call office", "cold store"),
)
PUZZLES = {"site": SITE_PUZZLE}


# =================================================================================================================
# THE SKY OVER THE SQUARE (Vadim's second play, 2026-12-10, from the square by day: "Also here sky overlaps
# buildings"; his note of 2026-12-11, from the square by day looking south-east over the fence: "still not fixed - sky
# overlaps the buildings"). GZDoom draws a sky ceiling over whatever lies behind it, so a lower sky in front hides a
# taller wall behind. THEN's square had its sky at the bus's height (144, MAP28's: map_return_square.SKY), and from it
# the street's fronts (to 512) were cut by sky over the fence. The first mend (2026-12-10, as MAP28's hill) raised
# the square's open ground to SKY_TOP (512) and laid closing strips, RING (8) deep with their sky at SKY_LOW (144),
# along every edge of it that is not open ground at 512 on its other side, so that the square's walls still ended at
# 144 with the sky over them. But then the strips along the fence west of the street and along the square's east wall
# put sky where the street's corner houses would stand: over the fence's window (x 2048..2400) the forecourt's east
# front stood as a slab with a vertical edge of sky on each side, a card. A front that is seen must have its building.
# The rule now (task square-29, 2026-12-13, MAP22's sky_rule22: PLAN.md, "The square with the bus is one place"; Vadim:
# "not sky over fence, definetely. It looks super ubly"):
# - no sky in the square's box (SQUARE_BOX: the square, the pockets, the lane, the street's mouth before the square's
#   side) lower than SKY_TOP, but the stub behind door 4 (the portal's back, its sky at the door's height inside the
#   bus: ajarmap.bus_body).
# - HOUSES: every closing strip in the box is a house's foot: the square's south side west of the street, the museum's
#   side with the west pocket's south wall, the west pocket's and the lane's west end, the east side with the
#   first-aid post, the shelter, the east pocket and the lane's east end (the lane's north side was the bus depot's
#   own street range until task depot-fence: the fence alone since, depot_side()). The feet are no sky: their ceiling stays at 144 under a plain soffit, and every
#   edge of them that borders open ground at 512 carries a front from 144 up to 512 (an upper, laid top-pegged from the
#   sky's edge as over() lays the fronts over the street's porches): the kiosk stands under a projecting storey, the
#   shelter under the house as an arcade, the museum's porch is its entrance bay, the lane's porch under the depot's
#   bay. Each house's outer corner is closed (an open piece no more than RING across with a foot on two sides becomes a
#   foot, never inside the bus), and the 8-wide returns at the street's mouth (x 2048, and over the east pier) carry the
#   front, so that the forecourt's flank, the return and the house over the square read as one corner. The feet keep
#   the night and the day (OUTDOOR_TAG, given here: outdoor() tags only what is under the sky).
# - the bus is a block (bus_block): its body at 144 under the sky at SKY_TOP, its door rooms under that sky with heads
#   (3D floors) to 144; nothing lower to cut what stands behind it.
# - the gateway: no foot, no soffit over the street's mouth; the fence's panels from the west front to the west pier,
#   the piers bodies the fence's height, the bars in the gate (street()).
# (From 2026-12-11 to 2026-12-13 sky strips stayed round the bus, at the pockets' outer walls and in the lane, the
# pockets were narrowed to 176 (POCKET) with an outer part against the museum (POCKET_OUT) and the lane was fenced off
# at its south edge (LANE_FENCE), so that no house's top showed over the bus cut by those strips: the bus a block, all
# of that is gone.)
# - every other open-air sector of THEN is at SKY_TOP. NOW's square (its own night) and MAP28's and MAP22's squares
#   are not changed. sky_rule() asserts it.
# =================================================================================================================
SKY_LOW = SQ.SKY["ceil"]
RING = 8


def is_now(i):
    return min(v[1] for v in m.polys[i]) > NDY - 3000     # (NOW's street seen over its gateway runs to NOW's y -2048)


def bbox(poly):
    xs, ys = [v[0] for v in poly], [v[1] for v in poly]
    return min(xs), min(ys), max(xs), max(ys)


def is_rect(poly):
    x1, y1, x2, y2 = bbox(poly)
    return {(x1, y1), (x1, y2), (x2, y1), (x2, y2)} <= set(map(tuple, poly)) and \
        all(v[0] in (x1, x2) or v[1] in (y1, y2) for v in poly)


def raise_square_sky():
    from udmf import _clockwise
    low = [i for i, s in enumerate(m.sectors) if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW and not is_now(i)
           and not s.get("d_closing")]      # (closing strips laid already: the building site's, the light well's)
    for i in low:
        x1, y1, x2, y2 = bbox(m.polys[i])
        assert 1536 <= x1 and x2 <= 2816 and FENCE_Y <= y1 and y2 <= 1152, f"a low sky outside THEN's square: {bbox(m.polys[i])}"
        assert is_rect(m.polys[i]), f"THEN's square: a sector that is not a rectangle {m.polys[i]}"
        m.sectors[i]["ceil"] = SKY_TOP
    # open ground at SKY_TOP: the edges it lies on, by line
    on = {}
    for j, (poly, s) in enumerate(zip(m.polys, m.sectors)):
        if s["ctex"] != "F_SKY1" or s["ceil"] != SKY_TOP or is_now(j):
            continue
        for a, b in zip(poly, poly[1:] + poly[:1]):
            if a[0] == b[0]:
                on.setdefault(("v", a[0]), []).append((min(a[1], b[1]), max(a[1], b[1]), j))
            elif a[1] == b[1]:
                on.setdefault(("h", a[1]), []).append((min(a[0], b[0]), max(a[0], b[0]), j))

    def gaps(key, s, e, own):
        cov = sorted((max(s, u), min(e, v)) for u, v, j in on.get(key, ()) if j != own and u < e and v > s)
        out, at = [], s
        for u, v in cov:
            if u > at:
                out.append((at, u))
            at = max(at, v)
        if at < e:
            out.append((at, e))
        return out

    new_p, new_s, n = [], [], 0
    for i in low:
        x1, y1, x2, y2 = bbox(m.polys[i])
        rings = []
        for u, v in gaps(("v", x1), y1, y2, i):
            rings.append((x1, u, min(x1 + RING, x2), v))
        for u, v in gaps(("v", x2), y1, y2, i):
            rings.append((max(x2 - RING, x1), u, x2, v))
        for u, v in gaps(("h", y1), x1, x2, i):
            rings.append((u, y1, v, min(y1 + RING, y2)))
        for u, v in gaps(("h", y2), x1, x2, i):
            rings.append((u, max(y2 - RING, y1), v, y2))
        if not rings:
            continue
        xs = sorted({x1, x2} | {c for r in rings for c in (r[0], r[2])})
        ys = sorted({y1, y2} | {c for r in rings for c in (r[1], r[3])})
        base = dict(m.sectors[i])
        first = True                    # the first piece takes the sector's own place (no index moves: lines'
        for c1, c2 in zip(xs, xs[1:]):  # `back` name sectors by index), the others go at the end
            for d1, d2 in zip(ys, ys[1:]):
                props = dict(base)
                if any(r[0] <= c1 and c2 <= r[2] and r[1] <= d1 and d2 <= r[3] for r in rings):
                    props["ceil"] = SKY_LOW
                    n += 1
                poly = _clockwise([tuple(v) for v in rect(c1, d1, c2, d2)])
                if first:
                    m.polys[i], m.sectors[i] = poly, props
                    first = False
                else:
                    new_p.append(poly)
                    new_s.append(props)
    m.polys.extend(new_p)
    m.sectors.extend(new_s)
    return len(low), n


HOUSE_S, HOUSE_M = "AJ29QW", "AJ29QM"   # gfx_secondfix: the south side's houses (AJ8XS's storeys), the museum's storeys
m.align |= {HOUSE_S, HOUSE_M}
SQUARE_BOX = (1536, GATE_BACK, 2816, 1152)  # THEN's square with its pockets, the strips round the bus, its lane and the
                                            # street's mouth before the square's side (MAP22's SQUARE_BOX + (MX, MY))
# the houses (task square-29, 2026-12-13: MAP22's HOUSES22 + (MX, MY)): their name, the box in which every closing strip
# is a house's foot (the first box that holds a foot names it), the front over it. The kiosk's side west of the street
# (the south houses), the museum's side and the west pocket's south wall (the museum's storeys), (until task
# depot-fence the lane's north side, the bus depot's own range), the west pocket's and the lane's west end, the east side with the first-aid
# post, the shelter, the east pocket and the lane's east end (the street's east front, MAP09's houses). Until
# 2026-12-13 the south, west and east only, with sky strips round the bus, at the pockets' outer walls and in the lane.
HOUSES = [("south", (1672, FENCE_Y, WF, 136), HOUSE_S),
          ("museum", (1536, FENCE_Y, 1736, 664), HOUSE_M),
          # (no house on the north since task depot-fence: the fence alone, square22.band; until then the depot's range)
          ("west", (1536, 664, 1576, 1152), HOUSE_S),
          ("east", (EF - RING, FENCE_Y, 2816, 1152), HOUSES_E)]
BUS_BOX = (*Z((-400, 0)), *Z((400, ajarmap.BUS_H)))     # the bus's footprint


def inside(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]


def square_rects():
    """THEN's square's sectors (rectangles, by raise_square_sky), with their boxes."""
    return {i: bbox(p) for i, p in enumerate(m.polys) if not is_now(i) and inside(bbox(p), SQUARE_BOX)}


def beside(rects, i):
    """What lies across each side of rectangle i: [(side's a, side's b, j, the shared part's ends)]."""
    x1, y1, x2, y2 = rects[i]
    out = []
    for j, (u1, v1, u2, v2) in rects.items():
        if j == i:
            continue
        for at, mine, lo, hi in ((u2 == x1, "W", max(y1, v1), min(y2, v2)), (u1 == x2, "E", max(y1, v1), min(y2, v2)),
                                 (v2 == y1, "S", max(x1, u1), min(x2, u2)), (v1 == y2, "N", max(x1, u1), min(x2, u2))):
            if at and lo < hi:
                x = {"W": x1, "E": x2}.get(mine)
                y = {"S": y1, "N": y2}.get(mine)
                ends = ((x, lo), (x, hi)) if x is not None else ((lo, y), (hi, y))
                out.append((mine, j, ends))
    return out


def open_top(j):
    s = m.sectors[j]
    return s["ctex"] == "F_SKY1" and s["ceil"] == SKY_TOP


def props_at(a, b):
    """The properties the line a-b is written with (udmf Map.parts' props_for): its own, else the first line it lies on."""
    p = m.lineprops.get(frozenset((a, b)))
    if p is not None:
        return p
    for key, val in m.lineprops.items():
        if ajarmap._on(key, a, b):
            return dict(val, whole=tuple(key)) if val.get("exact") else val
    return {}


def front_over(a, b, tex):
    """The front `tex` from a house's foot (144) up to the sky's edge (512) on the line a-b, top-pegged (as over()). A
    line laid already over a-b keeps what it has (the fence's panels at the window's east end). Lit at the night's light
    whatever pool lies before it, as MAP28's (2026-12-28); the morning raises it with the ground's (map29.zs, fronts)."""
    for key in m.lineprops:
        if key != frozenset((a, b)) and len(key) == 2 and all(ajarmap._on(frozenset((a, b)), v, v) for v in key):
            raise ValueError(f"a house's front {a}-{b}: the line {tuple(key)} lies inside it")
    m.lineprops[frozenset((a, b))] = dict(props_at(a, b), upper=tex, dontpegtop=True, lit=LT)


def houses():
    """THE SKY OVER THE SQUARE, HOUSES: the closing strips in the houses' boxes become their feet, their outer corners
    are closed (never into the bus's footprint), and every edge of a foot that borders open ground at SKY_TOP gets the
    house's front (map_dayreturn.houses22's). Returns the feet and the fronts [(a, b, texture)]."""
    rects = square_rects()
    foot = {}
    for i, b in rects.items():
        s = m.sectors[i]
        if s["ctex"] == "F_SKY1" and s["ceil"] == SKY_LOW and not s.get("d_closing"):
            for name, box, tex in HOUSES:
                if inside(b, box):
                    foot[i] = (name, tex)
                    break
    # the outer corners: a square RING across that carries a foot on past its end, open ground at SKY_TOP, with
    # another foot along one of its other sides, is a foot too (the open sector it lies in is cut round it)
    from udmf import _clockwise
    feet = [rects[i] for i in foot]
    def covered(x1, y1, x2, y2):            # a foot along the whole of this side
        return any(g[0] <= x1 and x2 <= g[2] and g[1] <= y1 and y2 <= g[3] for g in feet)
    def along_x(i):                         # a foot's piece runs along x (a pool's edge may cut it 8 long: then its
        x1, y1, x2, y2 = rects[i]           # neighbours in the run say so)
        if x2 - x1 > RING or y2 - y1 > RING:
            return x2 - x1 > RING
        return any(rects[j][1] == y1 and rects[j][3] == y2 and (rects[j][2] == x1 or rects[j][0] == x2) for j in foot)
    corners = []
    for i, (name, tex) in list(foot.items()):
        x1, y1, x2, y2 = rects[i]
        if not along_x(i):
            ends = [((x1, y2, x2, y2 + RING), "EW"), ((x1, y1 - RING, x2, y1), "EW")]
        else:
            ends = [((x2, y1, x2 + RING, y2), "NS"), ((x1 - RING, y1, x1, y2), "NS")]
        for q, across in ends:
            sides = [(q[2], q[1], q[2], q[3]), (q[0], q[1], q[0], q[3])] if across == "EW" else \
                [(q[0], q[3], q[2], q[3]), (q[0], q[1], q[2], q[1])]
            if q[2] - q[0] == RING and q[3] - q[1] == RING and any(covered(*s) for s in sides) and q not in [c for c, h in corners]:
                corners.append((q, (name, tex)))
    for q, house in corners:
        hits = [j for j, b in rects.items() if open_top(j) and j not in foot and inside(q, b) and not inside(b, BUS_BOX)]
        if not hits:
            continue
        j = hits[0]
        x1, y1, x2, y2 = rects[j]
        xs, ys = sorted({x1, x2, q[0], q[2]}), sorted({y1, y2, q[1], q[3]})
        base, first = dict(m.sectors[j]), True
        for c1, c2 in zip(xs, xs[1:]):
            for d1, d2 in zip(ys, ys[1:]):
                poly = _clockwise([tuple(v) for v in rect(c1, d1, c2, d2)])
                if first:
                    m.polys[j], m.sectors[j], k, first = poly, dict(base), j, False
                else:
                    m.polys.append(poly)
                    m.sectors.append(dict(base))
                    k = len(m.sectors) - 1
                rects[k] = (c1, d1, c2, d2)
                if (c1, d1, c2, d2) == q:
                    foot[k] = house
    for i, (name, tex) in foot.items():
        s = m.sectors[i]
        s.update(ceil=SKY_LOW, ctex=SOFFIT, d_house=name)
        if not s["id"]:
            s["id"] = OUTDOOR_TAG
        elif s["id"] != OUTDOOR_TAG:
            s["raw"] = dict(s["raw"], moreids=str(OUTDOOR_TAG))
    fronts = []
    for i, (name, tex) in sorted(foot.items()):
        for side, j, (a, b) in beside(rects, i):
            if open_top(j):
                front_over(a, b, tex)
                fronts.append((a, b, tex))
    return foot, fronts


def sky_rule():
    """THEN's open air (MAP22's sky_rule22 in this square; outside it as before). In the square's box: no sky lower than
    SKY_TOP, but the stub behind door 4 (its portal as high as the door, its ceiling the sky at the door's height,
    inside the bus); every closing strip a house's foot (SKY_LOW under the soffit, at most RING across, inside its
    house's box, OUTDOOR_TAG), every edge of a foot on open ground at SKY_TOP with its house's front, top-pegged; each
    house there; the bus a block: its footprint the body (its floor BUS_H
    under the sky at SKY_TOP) and the door rooms (the sky at SKY_TOP, a 3D floor's tag for their heads); nothing
    blocking across the lane (y 896) or across the pockets, the pockets whole at the ground's height; between the
    street's fronts no house over the street's mouth, the returns carrying their fronts, the fence from the west front to
    the west pier, the bars in the gate. Elsewhere in THEN every sky at SKY_TOP but closing strips (SKY_LOW, at most
    RING across: the building site's, the light well's; X3's way out under the coping, d_under_coping). NOW's piece is its own. Returns the closing strips outside the
    square, the bus's sectors, the feet and the fronts."""
    lows, bus_n, feet = 0, 0, []
    for i, (poly, s) in enumerate(zip(m.polys, m.sectors)):
        if is_now(i):
            continue
        b = bbox(poly)
        x1, y1, x2, y2 = b
        if inside(b, SQUARE_BOX):
            if s.get("d_house"):
                box = {name: box for name, box, tex in HOUSES}[s["d_house"]]
                ids = {s["id"]} | {int(v) for v in str(s["raw"].get("moreids", "")).split() if v}
                assert s["ceil"] == SKY_LOW and s["ctex"] == SOFFIT and min(x2 - x1, y2 - y1) <= RING and \
                    inside(b, box) and OUTDOOR_TAG in ids, \
                    f"the sky rule: a house's foot that is not one: {b} {s['ceil']} {s['ctex']} {ids}"
                feet.append(i)
                continue
            if inside(b, BUS_BOX):
                if s.get("d_bus_stub"):
                    ok = s["ctex"] == "F_SKY1" and s["ceil"] == s["floor"] + ajarmap.DOOR_H
                elif s.get("d_bus") == "body":
                    ok = open_top(i) and s["floor"] == ajarmap.BUS_H
                else:
                    ok = s.get("d_bus") == "room" and open_top(i) and str(s["raw"].get("moreids", "")).split()
                assert ok, f"the sky rule: the bus is no block at {b}: {s.get('d_bus')} {s['floor']} {s['ceil']} {s['ctex']}"
                bus_n += 1
                continue
            assert s["ctex"] != "F_SKY1" or s["ceil"] == SKY_TOP, \
                f"the sky rule: an open-air sector of the square under a sky at {s['ceil']} where a house should stand: {b}"
            continue
        if s["ctex"] != "F_SKY1" or s["ceil"] == SKY_TOP:
            continue
        if s.get("d_under_coping"):     # X3's way out under the parapet (map_secondfix_v4.x3_out_real): its sky just over
            continue                    # the coping's top, out of sight, so that the joint's portal is no higher
        assert s["ceil"] == SKY_LOW and min(x2 - x1, y2 - y1) <= RING, \
            f"the sky rule: an open-air sector of THEN under a sky at {s['ceil']} that is no closing strip: {b}"
        lows += 1
    for name, box, tex in HOUSES:
        assert any(m.sectors[i]["d_house"] == name for i in feet), f"the sky rule: no house on the {name} side"
    rects = square_rects()
    n = 0
    for i in feet:
        tex = {name: tex for name, box, tex in HOUSES}[m.sectors[i]["d_house"]]
        for side, j, (a, b) in beside(rects, i):
            if open_top(j):
                p = props_at(a, b)
                assert p.get("upper") == tex and p.get("dontpegtop"), \
                    f"the sky rule: a house's foot {rects[i]} borders open ground at {a}-{b} with no front ({p})"
                n += 1
    lane_y, (px1, px2) = Z((0, 192))[1], (Z((-640, 0))[0], Z((640, 0))[0])
    across = [k for k, v in m.lineprops.items() if v.get("blocking") and len(k) == 2
              and all(q[1] == lane_y and px1 <= q[0] <= px2 for q in k)]
    assert not across, f"the sky rule: something blocking across the lane: {across}"
    for box in POCKETS:                     # the pockets past the bus's ends, whole
        bx = ZB(box)
        part = [r for r in rects.values() if inside(r, bx)]
        assert sum((r[2] - r[0]) * (r[3] - r[1]) for r in part) == (bx[2] - bx[0]) * (bx[3] - bx[1]) and \
            all(m.sectors[i]["floor"] == 0 for i, r in rects.items() if inside(r, bx)), f"the sky rule: a pocket not whole {box}"
    # the street open over the gate: between the street's fronts no foot, no soffit, no low sky from the gateway's
    # passage to the houses' depth over the square (but the east house's foot along its first RING); the returns at the
    # west front and over the east pier carry their fronts; the fence from the west front to the west pier; the bars
    box = (WF, GATE_BACK, EF - RING, FENCE_Y + 32)
    for i, p in enumerate(m.polys):
        b = bbox(p)
        if not is_now(i) and inside(b, box):
            s = m.sectors[i]
            assert open_top(i) and not s.get("d_house"), \
                f"the sky rule: over the street's mouth a house's foot, a soffit or a low sky {b} {s['ceil']} {s['ctex']}"
    for (a, b), tex in ((((WF, FENCE_Y), (WF, FENCE_Y + RING)), HOUSE_S), (((EF - RING, FENCE_Y), (EF, FENCE_Y)), HOUSES_E)):
        p = props_at(a, b)
        assert p.get("upper") == tex and p.get("dontpegtop"), f"the sky rule: no return at {a}-{b} ({p})"
    for (a, b), tex, part in ((((WF, FENCE_Y), (GATE_PIERS[0][0], FENCE_Y)), FENCE, "lower"), (GATE, GATE_BARS, "mid")):
        p = m.lineprops.get(frozenset((a, b)), {})
        assert p.get(part) == tex and p.get("blocking"), f"the sky rule: no fence or bars at {a}-{b} ({p})"
    return lows, bus_n, len(feet), n


DEPOT_BAND = depot_side(square22.Here(m, MX, MY), t="0", light=LT, fence=FENCE, brick="AJJ1DB0", flat="AJJ1OC",
                        porch_edge=SQ.EDGE["depot"], porch_brick=SQ.LANE_BRICK, tag=DEPOT_TAG,
                        control=(min(p[0] for poly in m.polys for p in poly) - 1024, MY))
BUS_HEADS = bus_block()
SQUARE_SKIES, SQUARE_RINGS = raise_square_sky()
HOUSE_FEET, HOUSE_FRONTS = houses()
CLOSING_STRIPS, BUS_SECTORS, FEET, FRONTS = sky_rule()
SQ.open_ground_only(m, SQUARE_BOX, skip=is_now)


# =================================================================================================================
# NIGHT AND DAY: every sector under the open sky has OUTDOOR_TAG (NOW's piece: its own night, NOW_SKY_TAG)
# =================================================================================================================
def outdoor():
    """(The bus's body, its door rooms and the stub under the sky since the bus is a block, task square-29: not the
    square's ground, their light their own as before, by night and by day. Since task same-town, 2026-12-28, the day
    reaches what stands open to it as well, as in MAP22 THEN and MAP30 THEN: the square's roofed pieces (the shelter, the
    kiosk's canopy, the museum's and the depot's porches) and the lips before the bus's folding doors.)"""
    n = 0
    x1, y1 = Z((-640, -640))
    x2, y2 = Z((640, 448))
    for i, s in enumerate(m.sectors):
        roofed = (s["ctex"] in ("AJJ1SC", "AJBOARD") and s["ceil"] == 128
                  and all(x1 <= p[0] <= x2 and y1 <= p[1] <= y2 for p in m.polys[i]))
        if (s["ctex"] == "F_SKY1" and not is_now(i) and not s.get("d_bus") and not s.get("d_bus_stub")
                or roofed or i in DAY_LIPS):
            if not s["id"]:
                s["id"] = OUTDOOR_TAG
            elif s["id"] != OUTDOOR_TAG:
                s["raw"] = dict(s["raw"], moreids=str(OUTDOOR_TAG))
            n += 1
    return n


OUTDOORS = outdoor()

MEASURE.append(f"MAP29 stage 0 (the ground): {len(m.sectors)} sectors, {OUTDOORS} under the sky (tag {OUTDOOR_TAG}), "
               f"{sum(1 for t in m.things if t.get('id') == LAMP_TID)} lamps (tid {LAMP_TID}); the safe deposit at "
               f"MAP01 + {SD}, the yard at MAP04 + {(DX4, DY4)}, the store at MAP08 + {(DX8, DY8)}, the square at "
               f"MAP22 + {(MX, MY)}")
MEASURE.append(f"MAP29 the sky: THEN's square's {SQUARE_SKIES} open-air sectors raised from {SKY_LOW} to {SKY_TOP}, "
               f"{FEET} houses' feet at {SKY_LOW} round it (the lane's north side the fence alone, the depot's wall "
               f"under it {len(DEPOT_BAND)} sectors) with {FRONTS} fronts to {SKY_TOP} over them, the bus a block ({BUS_SECTORS} "
               f"sectors, head tags {BUS_HEAD_TAG}..{BUS_HEADS - 1}); {CLOSING_STRIPS} sky strips at {SKY_LOW} "
               f"elsewhere in THEN; NOW's square {NOW_SECTORS[1] - NOW_SECTORS[0]} sectors at MAP22 + {(NDX, NDY)} "
               f"(square22.finish: {NOW_COUNTS[0]} raised, {NOW_COUNTS[1]} strips, the old bus {NOW_COUNTS[2]} sectors, "
               f"{NOW_COUNTS[3]} feet, {NOW_COUNTS[4]} fronts, {NOW_COUNTS[5]} pools; head tags {NOW_HEAD_TAG}..{NOW_HEADS - 1})")

if __name__ == "__main__":
    import sys
    sys.stdout.write(m.textmap("MAP29"))
