"""MAP29 "Second Fix", the third version, stage 1: the ground of the four new places (PLAN.md, "MAP29: the third version,
the High Street bigger" and "MAP29: the third version, stage 1: the ground"). Called once from tools/map_secondfix.py
(build(), after the fitters' trail and before the sky's passes), with that module: its Map, its helpers and its names.
Nothing is generated at import.

Stage 1 is the ground only: walkable, lit, dressed, at night and by day, in peace. No idea of the design is here yet (the
screen is blank, no BLANK V, no stray place: the cold store is a shut room, its door a shut face), no monster, no
pick-up. Coordinates are the level's own (x east, y north).

  the street's south half  x 2048..2400, y -3840..-2944 (STREET2): the carriageway and the pavements as the north half;
               the one-sided wall at y -2944 is gone. Lamps SOUTH_LAMPS (LAMP_TID). The canopy over the west pavement
               before the picture house (CANOPY: a solid 3D floor 136..168, tag CANOPY_TAG; its control sector off the
               map), the picture house's front between x 2048 y -3584..-3104, the market's front x 2400 y
               -3760..-3088, houses on the corners.
  the viaduct  y -4096..-3840 across the street (VIADUCT), its deck at 352 under the sky, its face AJ29VD; one arch
               over the carriageway x 2128..2320 shut by iron gates (GATES: a blocking masked middle texture, AJ29VG,
               nothing to use) and behind them a dark vault 128 deep (VAULT, under the arch's slab: a solid 3D floor
               256..352, tag ARCH_TAG). Past it the houses beyond the line (the deck's far walls: fronts). The signal
               lamp on its post on the deck (Map29Signal, 20581, tid SIGNAL_TID): red by night, out by day.
  the picture house  (PH: x 1120..2048, y -3584..-3104; the look MAP31's 1, Palace: see PLAN.md) the foyer (FOYER) with
               the pay box (PAY_BOX: a body to the ceiling, AJYBO1 its glazed front), the notice board and two bills on
               its walls, the stair (STAIR) up to the projection box's door; two passages (PASSAGES) to the auditorium
               (AUD: x 1136..1648, floor raked 0, 16, 32, 48 west to east, three rows of seats in two banks, the screen
               on the west wall over a curtained lip, SCREEN); the box (BOX, floor 144) with its three ports onto the
               auditorium (PORTS: 32 wide, 174..198) and the projector (PROJECTOR) at the middle one; the back exit
               (EXIT: x 1120..1136, y -3552..-3488, a door that opens by USE from either side, tag EXIT_TAG) into the
               back lane.
  the market   (MARKET: x 2400..3232, y -3760..-3088) one iron and glass hall (HALL: x 2416..3216, y -3744..-3104, the
               glass at 264, its light by day MARKET_TAG) behind the gabled front (AJ29MF) with two gateways (GATEWAYS)
               standing open, the gates' leaves folded back against the front inside (bodies); iron columns in two rows
               (COLUMNS); two aisles of stalls under their tarpaulins (STALLS); the clock on the east wall
               (Map29TownClock, 20580); the first-aid post's niche on the north wall, its shutter down (AID_NICHE); the
               cold store in the south-east corner (COLD: inside x 3040..3200, y -3728..-3600), its door on the hall
               a shut steel face (COLD_DOOR, tag COLD_DOOR_TAG: a door sector closed on its floor).
  the arcade   x 1560..2048, y -1776..-1648 (ARCADE: floor 8, the glass at 200, its light by day ARCADE_TAG): shop
               fronts either side (AJ29R1 a window with its blind down, AJ29R2 a door shut, AJ29R3 a pier), its mouth in
               the street's west front an arch (AJ29RA, a masked middle texture) under its name (AJ29RN); the same arch
               at its west end onto the back lane. (No fitters' board at its mouth: stage 2, the trail is the works
               order's.)
  the back lane  (LANE: three stretches under the sky at 512, setts) L1 x 1432..1560, y -2976..-800 from the dock's
               gate (DOCK_GATE: through the dock's south wall under an arch, ceiling 160; the gate's two leaves folded
               back as bodies) south past the arcade's west end and behind the building site; L2 x 992..1560, y
               -3104..-2976 along the picture house's north wall; L3 x 992..1120, y -3600..-3104 along its west wall to
               the back exit. Its walls are the houses' backs (AJ29LB, AJ29LC) to 512. Lamps LANE_LAMPS (LAMP_TID).

The ways: one ground with the street, a door carried everywhere both ways (64 wide and 96 high at the least, steps of
24 at the most, no squeeze, no drop): the street's south half, the picture house (the foyer, the passages, the
auditorium, the stair and the box, the back exit), the market's hall, the arcade, the lane and the dock's gate. Nothing
of it gives a way into the safe deposit, the site, the call office, the night room or the light well.

Stage 2 (PLAN.md, "MAP29: the third version, stage 2"): the cold store inside, the second stray place (cold_store());
the screen's film (FILM_TEX, a camera on NOW's square: map29town.zs), TOMORROW's bill and board; the ports one-sided
and blind (PORT_IDS, the glare GLARE); the projector, the canopy lit by night, the lane, the viaduct's piers, the
stalls' kinds; THE DAY: a company in each new place (AUDIENCE, MANCUBI, MARKET_IMPS, GATE_KNIGHTS, LANE_PINCH, CACOS:
the turn's ambushers, each with its place in args[4], Map29Town.CompanyHere) and the supplies (the first-aid post's
shutter AID_TAG, the fire point FIRE: both opened by day).

Ids taken (2960..2979): sector tags CANOPY_TAG 2960, ARCH_TAG 2961 (3D floors), MARKET_TAG 2962, ARCADE_TAG 2963 (lit
by day: map29town.zs), EXIT_TAG 2964, COLD_DOOR_TAG 2965, RAIL_TAG 2966, PARAPET_TAG 2967, LENS_TAG 2968 (3D floors),
AID_TAG 2969; thing ids SIGNAL_TID 2970, CLOCK_TID 2971; line ids PORT_IDS 2972..2974, GLARE_ID 2975, FIRE_GLASS 2976
(and the cold store's stray place, 271). DoomEdNums 20580 Map29TownClock, 20581 Map29Signal, 20582 Map29CageLamp,
20583 Map29Spool (src/zscript/map29town.zs).
"""
from udmf import rect

# --- names --------------------------------------------------------------------------------------------------------
CANOPY_TAG, ARCH_TAG, MARKET_TAG, ARCADE_TAG, EXIT_TAG, COLD_DOOR_TAG = 2960, 2961, 2962, 2963, 2964, 2965
# The ways by the hour (the fourth version, stage 2, 2026-12-14; map29.zs Map29.Hours): the Palace's doors (a door
# sector, open at night, shut at 0.00: PALACE_DOOR_TAG), the market's gateways' gates (a line across each, shut at
# night, gone at 8.00: MARKET_GATE_ID; the leaves folded back inside rise with them: MARKET_LEAF_TAG, among moreids)
PALACE_DOOR_TAG, MARKET_GATE_ID, MARKET_LEAF_TAG = 2981, 2980, 2993
PALACE_DOORS, MARKET_GATE_SHUT = "AJ29PD", "AJ29MN"     # (gfx_secondfix.palace_doors, market_gate_shut)
ENTRY_DOOR = (2036, 2040)              # the doors' leaf in the doorway (x), 4 thick, with a reveal of 4 and 8 either side
SIGNAL_TID, CLOCK_TID = 2970, 2971
TOWN_CLOCK_T, SIGNAL_T = 20580, 20581
CONTROL_X = 200                         # the 3D floors' control sectors, off the map (with the trestle's, moved there)

STREET2 = (2048, -3840, 2400, -2944)
SOUTH_LAMPS = [(2072, -3040), (2072, -3560), (2072, -3800), (2376, -3040), (2376, -3424), (2376, -3780)]
CANOPY = (2048, -3472, 2128, -3216)
CANOPY_Z = (136, 168)                   # its underside 128 over the pavement, its fascia 32
VIADUCT_Y = -3840
VIADUCT = (2048, -4096, 2400, VIADUCT_Y)
VIADUCT_TOP = 352
VAULT = (2128, -3968, 2320, VIADUCT_Y)
ARCH_Z = (256, VIADUCT_TOP)             # the slab over the arch
PARAPET = (32, 16)                      # its height over the deck, its depth (over the arch: the arch's slab, 256..384)
PARAPET_TAG = 2967
SIGNAL_AT = (2344, -3872)

PH = (1104, -3584, 2048, -3104)
AUD = (1136, -3568, 1648, -3120)
TIERS = [(1136, 0), (1280, 16), (1376, 32), (1472, 48)]       # the auditorium's floor from each x on (west to east)
AUD_CEIL = 288
ROWS = [(1344, 16), (1440, 32), (1536, 48)]                    # each row's west edge, the floor it stands on
BANKS = [(-3504, -3376), (-3312, -3184)]
SEAT, BACK = 12, 24                     # MAP31's rows: seat and back, low steps everything walks over
SCREEN = (1120, -3472, 1136, -3216)     # the screen's recess (a curtained lip 32 high, the screen over it 160..288)
BOX = (1664, -3440, 1792, -3248)
BOX_FLOOR, BOX_CEIL = 144, 272
PORTS = [(-3424, -3392), (-3360, -3328), (-3296, -3264)]
PORT_Z = (174, 198)
# the projector (stage 2): the mechanism on its pedestal, the lamp house behind it, the lens barrel to the middle port
# (a 3D floor, LENS_TAG), two spool cases on its north side (Map29Spool, 20583, wall sprites)
MECH = (1680, -3364, 1712, -3324)
LAMPHOUSE = (1712, -3356, 1736, -3332)
LENS = (1664, -3350, 1680, -3338)
LENS_Z = (30, 42)                       # over the box's floor: the middle port's 174..198 in line
LENS_TAG = 2968
SPOOL_T = 20583
SPOOLS = [(1690, -3322, 58), (1702, -3322, 4)]   # (x, y, height): the feed case over the body, the take-up on its side
# the ports (stage 2): one-sided doorways (ajarmap.oneside, blind): from the box the auditorium is seen and shot; from
# the auditorium each shows the beam's glare (a small lit chamber off the map, GLARE, its line GLARE_ID), and no
# monster there sees through one
PORT_IDS = (2972, 2973, 2974)
GLARE_ID = 2975
GLARE = (640, -3452, 704, -3356)         # the chamber (x 704: its line, y GLARE_LINE, facing west into it), a stub east of
GLARE_LINE = (-3420, -3388)              # it (the chamber larger than its line: no 32 wide slot, mapcheck)
GLARE_LIGHT = 255
GLARE_Z = (48, 288)                      # (as the auditorium's last tier: the portal is aligned by the floors of the two
                                         # rooms it joins, so the glare stands where the port is seen)
# the screen (stage 2): what a camera on NOW's square sees (map29town.zs Map29Town, the texture AJ29FM: ANIMDEFS),
# drawn grey (the sector before it desaturated)
FILM_TEX = "AJ29FM"
BILL = "AJ29BL"                         # the bill of TOMORROW on the stair's landing, facing the street door
BOX_DOOR = (1792, -3440, 1808, -3376)
PASSAGES = [(1648, -3552, 1808, -3456), (1648, -3232, 1808, -3136)]
FOYER = (1808, -3568, 2032, -3120)
FOYER_FLOOR, FOYER_CEIL = 48, 208
STAIR = (1808, -3440, 1888, -3280)      # the landing y -3440..-3376 at the box's floor, three steps north of it
STAIR_CEIL = 256
PAY_BOX = (1888, -3184, 2016, -3120)
ENTRY = (2032, -3408, 2048, -3280)      # the doorway in the front (open), and the step inside it
ENTRY_STEP = (2000, -3408, 2032, -3280)
EXIT = (1104, -3552, 1136, -3488)
EXIT_LEAF = (1116, 1120)               # the doors' leaves (x), a reveal of 12 outside and 16 inside

MARKET = (2400, -3760, 3232, -3088)
HALL = (2416, -3744, 3216, -3104)
HALL_FLOOR, HALL_CEIL = 8, 264
GATEWAYS = [(-3616, -3488), (-3360, -3232)]
LEAVES = [(-3680, -3616), (-3488, -3424), (-3424, -3360), (-3232, -3168)]   # the gates' leaves, folded back inside
# stage 2: three kinds of stall (STALL_KINDS): sheeted for the night, bare boards with empty crates under, and one
# with its scales and a stack of baskets (bodies on its boards)
STALLS = [(2624, -3648, 2728, -3584), (2728, -3648, 2832, -3584),           # south island (west of the cold store)
          (2624, -3488, 2728, -3360), (2728, -3488, 2832, -3360), (2928, -3488, 3024, -3360), (3024, -3488, 3104, -3360),
          (2624, -3264, 2728, -3200), (2728, -3264, 2832, -3200), (2928, -3264, 3024, -3200), (3024, -3264, 3104, -3200)]   # (stage 2: the east
# ones 16 shorter: the aisle by the clock 112 wide, for the mancubi)
STALL_KINDS = ["sheet", "bare", "sheet", "bare", "sheet", "scales", "bare", "sheet", "bare", "sheet"]
# the viaduct's piers (stage 2): either side of the arch, on the pavements, to the parapet's top
PIERS = [(2104, -3840, 2128, -3824), (2320, -3840, 2344, -3824)]
COLUMNS = [(x, y) for y in (-3616, -3232) for x in (2512, 2728, 2928)]
COLD_BOX = (2960, -3744, 3216, -3584)  # (stage 2: 64 wider to the west, for the place, its ground and the prize)
COLD = (2976, -3728, 3200, -3600)
COLD_DOOR = (3088, -3600, 3152, -3584)
# stage 2: the second stray place (ajarmap.stray_place 1, line 271) in its east wall, facing west to the door's side;
# the ground before it the level's fourth counted secret; the prize on a block of ice in line with it
COLD_PLACE = (-3696, -3632)            # the place's mouth on the east wall x 3200 (y)
COLD_SECRET = (3136, -3696, 3200, -3632)
COLD_PRIZE_BLOCK = (3040, -3680, 3072, -3648)   # a block of ice, 20 high, the soul sphere on it
COLD_PRIZE = 2013
COLD_ICE = [((2976, -3728, 3040, -3696), 64), ((3008, -3696, 3040, -3680), 32)]     # stacked ice by the corner
COLD_CRATES = [((2976, -3696, 3008, -3600), 32), ((3008, -3664, 3040, -3648), 32)]   # (along the west wall to the north
# wall: no 32 wide pocket left by the ice, mapcheck's SLOT)
COLD_DRAIN = (3072, -3712, 3136, -3648)  # a 64 square of the floor: the drain in its middle
COLD_RAIL = (2976, -3624, 3200, -3616)   # the rail with hooks under the ceiling: a 3D floor 18..24 down (RAIL_TAG)
COLD_CEIL = 128
RAIL_TAG = 2966
CAGE_LAMP_T = 20582                    # map29town.zs Map29CageLamp: the cold store's caged lamp
CAGE_LAMP = dict(x=3088, y=-3722, angle=90, height=100)
AID_NICHE = (2528, 2592)                # its mouth on the hall's north wall (x), sill 48, top 128
# over frame c's doorway, whole on the brick: 80 across, 131 to 211, 13 clear of the green band under it (118) and of the
# roof's brackets over it (224; the wall plate from 252). Until 2026-12-25 120 across and from 176 up, its top 24 over
# the wall's (264) and cut off by the glass roof (Vadim, MAP30: "problem with the clock")
CLOCK_AT = dict(x=3215, y=-3424, angle=180, height=119, size=220)

# (y -1600..-1472 until 2026-12-25, task arcade-one-wall: the store's arcade behind the gate north of it, OTHER_GATE, is
# 64 wider than its gate on either side, so its south wall is seen at y -1520, 48 inside the passage as it was. Now a
# block 128 deep stands between that wall and the passage's north wall, a shop each way: SHOPS)
ARCADE = (1560, -1776, 2048, -1648)
ARCADE_CEIL = 200
L1 = (1432, -2976, 1560, -800)
L2 = (976, -3104, 1560, -2976)
L3 = (976, -3600, 1104, -3104)
DOCK_GATE = (1432, -800, 1560, -784)
GATE_LEAVES = [(1432, -864, 1440, -800), (1552, -864, 1560, -800)]
LANE_LAMPS = [(1536, -1180), (1456, -2360), (1000, -3380)]     # (the lamps' pools; the second is a bracket on the wall)
LANE_BRACKET = dict(x=1438, y=-2360, angle=0, height=140)      # stage 2: a bulkhead on its bracket (map29.zs Map29Bulkhead)
# stage 2: the lane dressed. Back doors (AJ29LD) and yard gates (AJ29LY) in the backs at uneven steps (each the
# 64 from its coordinate on, along the wall); a stretch of whitewashed yard walls (AJ29LW, a gate AJ29LX) on the east
# side; dustbins, crates and a handcart as bodies against the walls (never more than 32 out: 64 clear and more)
LANE_BAYS = {"L1W": {-2752: "AJ29LD", -2432: "AJ29LY", -1984: "AJ29LD", -1408: "AJ29LY", -1152: "AJ29LD"},
             "L1E": {-2624: "AJ29LY", -1856: "AJ29LY", -2304: "AJ29LX",
                     **{u: "AJ29LW" for u in range(-2496, -2111, 64) if u != -2304}},
             "L1E2": {-1216: "AJ29LD"},
             "L2N": {1088: "AJ29LD", 1280: "AJ29LY"},
             "L2W": {-3264: "AJ29LD"}}
BINS = [(1436, -2680, 1460, -2656), (1436, -2652, 1460, -2628), (1436, -1080, 1460, -1056), (1160, -3004, 1184, -2980)]
LANE_CRATES = [((1532, -2700, 1556, -2652), 32), ((980, -3200, 1012, -3168), 64), ((980, -3168, 1004, -3144), 32)]
HANDCART = (1436, -1904, 1464, -1840)           # south of the arcade's west end

# textures (tools/gfx_secondfix_town.py; the picture house in MAP31's look 1, gfx_cinema)
BACKS, BACKS_PLAIN = "AJ29LB", "AJ29LC"
GATE_LEAF = "AJ29GL"
GLASS_ROOF = "AJ29GF"
ARC_WIN, ARC_DOOR, ARC_PIER, ARC_ARCH, ARC_NAME, ARC_FLOOR = "AJ29R1", "AJ29R2", "AJ29R3", "AJ29RA", "AJ29RN", "AJ29RF"
PH_FRONT, PH_NAME, PH_FASCIA, PH_EXIT, PROJ, NOTICE_BOARD = "AJ29CF", "AJ29CN", "AJ29CC", "AJ29EX", "AJ29PJ", "AJ29NB"
MKT_FRONT, MKT_WALL, MKT_LEAF, MKT_COLUMN, MKT_AID = "AJ29MF", "AJ29MW", "AJ29MG", "AJ29IC", "AJ29MA"
TARPS = [("AJ29TP", "AJ29TS"), ("AJ29TQ", "AJ29TT")]
COLD_OUT, COLD_DOOR_TEX, COLD_IN, COLD_DOOR_IN = "AJ29CB", "AJ29CD", "AJ29CI", "AJ29CE"
VIA_FACE, VIA_ARCH, VIA_GATE, VIA_VAULT = "AJ29VD", "AJ29VA", "AJ29VG", "AJ29VB"
KERB = "AJ28DKB"                        # the street's kerb (map_secondfix.KERB is the light well's by then)
LOOK = 1                                # MAP31's cinema, look 1 (Palace)
CIN = {p: f"AJY{p}{LOOK}" for p in ("G", "F", "B", "W", "SP", "SS", "SB", "SF", "HF", "HC", "FF", "FC", "FL", "BF", "PB",
                                    "BC", "RG", "R0", "BO", "PA", "PD", "TT", "CS", "SD", "SE")}
# (SD the foyer stair's side along its steps, SE the landing's end: gfx_secondfix_town.stair_joinery, 2026-12-16)

# the light: night (and by day for the two glazed places: map29town.zs raises MARKET_TAG and ARCADE_TAG with the day)
CANOPY_LIGHT = (232, 192)               # stage 2: under the canopy by night (its lamps lit) and by day (out)
LIGHT = dict(aud=120, foyer=168, box=184, passage=144, market=120, arcade=120, cold=120, vault=72, lane_gate=124)
DAY = dict(market=208, arcade=200)

# THE DAY (stage 2, last step): a company in each new place, of the turn (cause TURN, ajarmap.ambush), each when he is
# there (args[4], map29town.zs Map29Town.CompanyHere). (kind, (x, y), angle)
SEATED, KNIGHTS, LANE, VIADUCT_COMES, MARKET_COMES = 1, 2, 3, 4, 5       # (Map29Town's SEATED .. MARKET)
# the picture house: the audience, in the rows (each in the 64 before its seat), watching the screen (west): six shotgun
# guys, four imps, the revenant in the front row. Put there unseen, not woken: Doom's own rules wake them (a shot heard;
# he in front of them); the ports are blind, so they never see the box
AUDIENCE = [(3001, (1312, -3472)), (66, (1312, -3408)), (9, (1312, -3280)), (3001, (1312, -3216)),       # row 1 (the front)
            (9, (1408, -3472)), (9, (1408, -3408)), (3001, (1408, -3280)), (9, (1408, -3216)),           # row 2
            (9, (1504, -3472)), (3001, (1504, -3408)), (9, (1504, -3280))]                               # row 3
# the market: two mancubi either side of the clock, six imps among the stalls (he in the hall); two hell knights in by
# the gateways behind him when he is 300 into the hall
MANCUBI = [(67, (3160, -3536), 180), (67, (3160, -3312), 180)]
MARKET_IMPS = [(3001, (2680, -3536), 0), (3001, (2880, -3536), 0), (3001, (2680, -3312), 0), (3001, (2880, -3312), 0),
               (3001, (3060, -3312), 180), (3001, (2780, -3152), 270)]
GATE_KNIGHTS = [(69, (2464, -3552), 0), (69, (2464, -3296), 0)]
# the back lane's pinch: he in the middle of its long stretch (LANE_MIDDLE); two spectres from the north, two demons
# from the south, about 500 off each way
LANE_MIDDLE = (1432, -2276, 1560, -1876)
LANE_PINCH = [(58, (1496, -1576), 270), (58, (1496, -1496), 270), (3002, (1496, -2576), 90), (3002, (1496, -2656), 90)]   # (one
# behind the other: side by side in 128 one of them found no room)
# the viaduct: two cacodemons over the parapet from the line, he in the street south of the canopy (VIADUCT_REACH)
VIADUCT_REACH = (2048, -3840, 2400, -3472)
CACOS = [(3005, (2176, -3968), 90), (3005, (2272, -3968), 90)]
# THE WALK HOME with VIOLET (2026-12-24, on the coordinator's design; PLAN.md, "MAP29: the walk home's fights"): two
# companies of the turn's cause too, whose places ask for VIOLET in his hands (map29town.zs CompanyHere), so that neither
# comes at night or on the day's way in. The street's (he north of STREET_COMES_Y): ahead, in the forecourt, two revenants
# and four imps, and three seconds later behind him, by X2's way out, three demons and a hell knight. The guard (he through
# the fallen gate): two cacodemons and a mancubus on the square before door 4 (the mancubus 225 from its middle, beside the
# way to it). Laid after every other ambusher and padded to a multiple of four, in the order in which ajarmap.ambush's
# thinning leaves on skill 3 all ten and three, on 2 eight (a revenant and a demon fewer) and two (the mancubus, one
# cacodemon), on 1 five (the imps, a demon) and one (a cacodemon).
AHEAD, BEHIND, GUARD = 6, 7, 8          # (Map29Town's)
BEHIND_AFTER = 3
WALK_HOME = [(3001, (2140, -230), 270, AHEAD), (66, (2150, -90), 270, AHEAD),
             (3001, (2200, -230), 270, AHEAD), (66, (2280, -90), 270, AHEAD),
             (3001, (2270, -230), 270, AHEAD), (3002, (2160, -1010), 90, BEHIND),
             (3001, (2330, -230), 270, AHEAD), (3002, (2240, -1010), 90, BEHIND),
             (3002, (2160, -1090), 90, BEHIND), (69, (2250, -1100), 90, BEHIND),
             (3005, (1990, 440), 315, GUARD), (3005, (2330, 420), 225, GUARD), None, (67, (2110, 520), 300, GUARD)]
# ... and what they cost, on his way: by X2's way out on the street (X2's own: map_secondfix_v4.X2_SUPPLIES)
WALK_SUPPLIES = [(2049, (2360, -930)), (2049, (2360, -900)), (2048, (2336, -915)), (2012, (2360, -1040))]
# THE DAY's supplies, only where a town has them: the market's first-aid post (medikits behind its shutter, which goes
# up by day: AID_TAG) and the picture house's fire point in the foyer (FIRE: a red cabinet, a bucket and an axe behind
# its glass, a berserk pack in it; the glass, line FIRE_GLASS, broken by day). Nothing lies loose by night.
AID_TAG = 2969
AID_KITS = [2548, 2572]                  # x, on the niche's sill, just behind the shutter
FIRE = (1976, -3568, 2024, -3520)        # the cabinet on the foyer's south wall: its inside, 40 over the floor, 72 high
# (48 deep: mapcheck's SLOT; the berserk pack 16 behind its glass, so that he reaches it from the foyer)
FIRE_GLASS = 2976
FIRE_KIT = 2023

ALIGNED = {BACKS, BACKS_PLAIN, ARC_WIN, ARC_DOOR, ARC_PIER, PH_FRONT, MKT_WALL, COLD_OUT, VIA_FACE, VIA_VAULT}

# The store's arcade's gate (task other-one, 2026-12-20; PLAN.md, "The other one in the town"): MAP08's iron gate at
# its arcade's east end stands in the street's west front between the store's corner and THE ARCADE's mouth, as MAP08
# has it (tools/map_hinges8.py: the bars at its x 704, the gate's sector 32 deep to the street at 736; MAP08's (x, y) is
# the town's (x + 1312, y - 816)): 128 wide, a reveal OTHER_REVEAL deep in trim, 160 high over the pavement, the front
# carrying on over it. MAP30 NOW (the night of MAP08) has MAP08's bars at the reveal's back and MAP08's arcade behind
# them (tools/other30.py: M.OTHER_ARCADE; this lays the reveal only); at every other time, and in MAP29, the opening is
# shut there by a pair of board doors (tools/gfx_otherone.py AJ30GB; AFTER aged by after30): a closed sector OTHER_LEAF
# thick at the reveal's back whose wall is the doors' picture, nothing behind it (the houses).
OTHER_GATE = (-1456, -1328)
OTHER_TOP = 160
OTHER_REVEAL, OTHER_LEAF = 32, 8
OTHER_BOARDS = "AJ30GB"
# The front between THE ARCADE's mouth and the store: three shut shops (the block's street end, y ARCADE[3]..OTHER_GATE[0],
# 192), the gate under two bays, a shop. Its pictures (64 a bay) are laid from the mouth's corner, not by the world (16
# off it), so that every bay is whole and the gate stands under the middle of its two.
SHOPS_FIT = ((2048, ARCADE[3]), 1.0)


def other_gate(M, m, pave):
    """The gate's opening in the west front (OTHER_GATE): its reveal, and the board doors unless M.OTHER_ARCADE."""
    g1, g2 = OTHER_GATE
    wf = M.WF
    x1, x2 = wf - OTHER_REVEAL, wf - OTHER_REVEAL - OTHER_LEAF
    light = getattr(M, "OTHER_LIGHT", M.LT)
    tag = getattr(M, "OUTDOOR_TAG", 0)          # MAP29: the reveal brightens with the morning, as the street
    m.cut((wf, g1), (wf, g2))
    m.sector(rect(x1, g1, wf, g2), floor=pave, ceil=pave + OTHER_TOP, light=light, wall="AJTRIM", ftex=M.SLABS,
             ctex="AJTRIMF", **(dict(id=tag) if tag else {}))
    m.line((wf, g1), (wf, g2), upper=M.HOUSES_W, dontpegtop=True, fit=SHOPS_FIT)
    if not getattr(M, "OTHER_ARCADE", False):
        m.sector(rect(x2, g1, x1, g2), floor=pave, ceil=pave, light=light, wall=OTHER_BOARDS, ftex="AJTRIMF",
                 ctex="AJTRIMF")


def build(M):
    """Lays the four places into M.m (M: tools/map_secondfix as a module). Returns lines for MEASURE."""
    import ajarmap
    import gfx_cinema
    m = M.m
    # MAP30 (tools/map_asyouwere.py) lays this ground at four times through a stand-in for MAP29's module: with
    # GROUND_ONLY the ground alone, no cold store inside (a shut room), no company of THE DAY
    ground = getattr(M, "GROUND_ONLY", False)
    m.align |= ALIGNED | gfx_cinema.ALIGNED
    LT, PAVE, OPEN, LAMP = M.LT, M.PAVE, M.OPEN, M.LAMP
    first = len(m.sectors)

    def wall(a, b, tex, **k):
        M.cut_line(a, b, mid=tex, **k)

    def picture(whole, openings, tex, **opening):
        """One picture laid along the line `whole`: its runs as walls, its `openings` ((from, to) along it) with the
        props `opening`. Each piece names the whole line (whole=) instead of being `exact`: a piece cut again by
        something else (a lamp's pool in the pavement) then keeps its own props and its place in the picture
        (Map.textmap: an edge that is no line of its own takes the first line it lies on)."""
        (x1, y1), (x2, y2) = whole
        at = (lambda u: (u, y1)) if y1 == y2 else (lambda u: (x1, u))
        lo, hi = (x1, x2) if y1 == y2 else (y1, y2)
        cuts = [lo] + [v for o in openings for v in o] + [hi]
        for k, (u, v) in enumerate(zip(cuts, cuts[1:])):
            if u == v:
                continue
            m.cut(at(u), at(v))
            if k % 2:
                m.line(at(u), at(v), whole=whole, **opening)
            else:
                m.line(at(u), at(v), whole=whole, mid=tex)

    def run(a, b, tex, bays=(), win=None):
        """A wall a-b (axis-aligned) in the aligned `tex`, with `win` (or the texture each names) on the 64-long
        pieces starting at `bays` (each a coordinate along it, or (coordinate, texture))."""
        horiz = a[1] == b[1]
        lo, hi = (min(a[0], b[0]), max(a[0], b[0])) if horiz else (min(a[1], b[1]), max(a[1], b[1]))
        at = (lambda u: (u, a[1])) if horiz else (lambda u: (a[0], u))
        cur = lo
        for w in sorted(((w if isinstance(w, tuple) else (w, win)) for w in bays), key=lambda w: w[0]):
            u, t = w
            assert u % 64 == 0 and lo <= cur <= u and u + 64 <= hi, (a, b, u)
            if cur < u:
                wall(at(cur), at(u), tex)
            # a bay's own picture (a back door, a yard gate) is one 64 picture on its 64: laid as one (whole=), so that
            # a piece of it cut by something else (a lamp's pool in the lane) shows its own part of it. Until
            # 2026-12-18 each piece began the picture again: MAP30 THEN by day, L1's yard gate AJ29LX (x 1560, NOW y
            # -2304..-2240, cut by the bulkhead's pools at -2248 and -2280) showed its blue leaf's left edge twice
            # (Vadim: "what's this? I mean that blue stripes"). (The aligned pictures are laid by their place already.)
            wall(at(u), at(u + 64), t, **({} if t in m.align else dict(whole=(at(u), at(u + 64)))))
            cur = u + 64
        if cur < hi:
            wall(at(cur), at(hi), tex)

    def body(box, top, side, ftex="AJTRIMF", **k):
        return (box, dict(floor=top, side=side, ftex=ftex, **k))

    def drop_holes(since):
        for i in range(len(m.sectors) - 1, since - 1, -1):
            if m.sectors[i].get("d_hole"):
                del m.sectors[i], m.polys[i]

    def control(k, tag, floor, ceil, ftex, ctex, side, light=None):
        """A 3D floor's control sector, off the map (as the trestle's): its line carries the slab's sides. With
        `light`, what is under the slab has the control sector's light (the vault's dark, by night and by day);
        without, the sector's own (the pavement under the canopy, its pools)."""
        c = (CONTROL_X + 96 * k, -3300, CONTROL_X + 96 * k + 64, -3236)
        m.sector(rect(*c), floor=floor, ceil=ceil, light=light or LT, wall=side, ftex=ftex, ctex=ctex)
        m.line((c[0], c[1]), (c[0], c[3]), special=160, args=(tag, 1, 0 if light else 1, 255), dontdraw=True, mid=side)
        for p, q in (((c[0], c[3]), (c[2], c[3])), ((c[2], c[3]), (c[2], c[1])), ((c[2], c[1]), (c[0], c[1]))):
            m.line(p, q, dontdraw=True)

    # =============================================================================================================
    # THE STREET'S SOUTH HALF, to the viaduct
    # =============================================================================================================
    m.lineprops.pop(frozenset(((M.WF, M.STREET_S), (M.EF, M.STREET_S))), None)     # the old south wall goes
    key = frozenset(((M.EF, M.STREET_S), (M.SD_FRONT, M.STREET_S)))
    m.lineprops[key] = dict(m.lineprops[key], mid=M.HOUSES_E)        # the corner house's north return (the east side's)
    lamps = M.STREET_LAMPS + SOUTH_LAMPS
    x1, y1, x2, y2 = STREET2
    ajarmap.shaped(m, STREET2, M.pools(lamps, LT, STREET2) + [
        ((M.CW[0], y1, M.CW[1], y2), dict(floor=0, ftex=M.ASPHALT)),
        (CANOPY, dict(id=CANOPY_TAG))]
        + [body(p, VIADUCT_TOP + PARAPET[0], "AJ29VP", ftex="AJTRIMF") for p in PIERS],
        floor=PAVE, light=LT, ftex=M.SLABS, side=KERB, wall=M.HOUSES_W, **OPEN)
    for p in SOUTH_LAMPS:
        m.thing(*p, LAMP, id=M.LAMP_TID)
    control(1, CANOPY_TAG, CANOPY_Z[0], CANOPY_Z[1], "AJ29SL", "AJTRIMF", PH_FASCIA, light=CANOPY_LIGHT[0])   # (its light
    # under it: the pavement lit by its lamps; map29town.zs Map29Town puts them out by day)
    # the west front: houses, the picture house (its façade, the name over the canopy, the doorway), houses
    M.front(M.WF, PH[3], M.STREET_S, M.HOUSES_W)
    M.front(M.WF, VIADUCT_Y, PH[1], M.HOUSES_W)
    whole = ((M.WF, CANOPY[1]), (M.WF, CANOPY[3]))
    M.front(M.WF, PH[1], CANOPY[1], PH_FRONT)
    M.front(M.WF, CANOPY[3], PH[3], PH_FRONT)
    picture(whole, [(ENTRY[1], ENTRY[3])], PH_NAME, upper=PH_NAME, dontpegtop=True)
    # the east front: the corner house, the market's front (one picture, its two gateways), the corner house
    M.front(M.EF, MARKET[3], M.STREET_S, M.HOUSES_E)
    M.front(M.EF, VIADUCT_Y, MARKET[1], M.HOUSES_E)
    mwhole = ((M.EF, MARKET[1]), (M.EF, MARKET[3]))
    picture(mwhole, GATEWAYS, MKT_FRONT, upper=MKT_FRONT, dontpegtop=True)

    # --- the viaduct: its deck under the sky, its face; the arch, its gates, the vault behind them; the houses beyond
    vx1, vy1, vx2, vy2 = VIADUCT
    deck = dict(floor=VIADUCT_TOP, light=LT, ftex="AJ4F1", side=VIA_FACE, wall=M.HOUSES_W, **OPEN)
    py = vy2 - PARAPET[1]
    for box in ((vx1, vy1, VAULT[0], py), (VAULT[2], vy1, vx2, py), (VAULT[0], vy1, VAULT[2], VAULT[1])):
        m.sector(rect(*box), **deck)
    for box in ((vx1, py, VAULT[0], vy2), (VAULT[2], py, vx2, vy2)):     # the parapet, either side of the arch
        m.sector(rect(*box), **dict(deck, floor=VIADUCT_TOP + PARAPET[0], ftex="AJTRIMF"))
    wall((vx1, vy1), (vx1, vy2), M.HOUSES_W)                           # the houses beyond the line, both sides and across
    wall((vx2, vy1), (vx2, vy2), M.HOUSES_E)
    wall((vx1, vy1), (vx2, vy1), M.HOUSES_W)
    ax1, ay1, ax2, ay2 = VAULT
    vault = dict(floor=0, light=LIGHT["vault"], wall=VIA_VAULT, side=VIA_VAULT, ftex=M.ASPHALT, **OPEN)
    m.sector(rect(ax1, ay1, ax2, py), id=ARCH_TAG, **vault)
    m.sector(rect(ax1, py, ax2, ay2), id=PARAPET_TAG, **vault)         # the arch's face: its slab carries the parapet
    for a, b in (((ax1, ay1), (ax1, ay2)), ((ax2, ay1), (ax2, ay2)), ((ax1, ay1), (ax2, ay1))):
        M.cut_line(a, b, lower=VIA_VAULT)                                # the vault's walls (the deck's sides, inside)
    m.line((ax1, ay2), (ax2, ay2), mid=VIA_GATE, midboth=True, blocking=True, dontpegbottom=True,     # the gates, shut
           whole=((ax1, ay2), (ax2, ay2)))
    control(2, ARCH_TAG, ARCH_Z[0], ARCH_Z[1], "AJTRIMF", "AJ4F1", VIA_VAULT, light=LIGHT["vault"])
    control(3, PARAPET_TAG, ARCH_Z[0], VIADUCT_TOP + PARAPET[0], "AJTRIMF", "AJTRIMF", VIA_ARCH, light=LIGHT["vault"])
    m.thing(*SIGNAL_AT, SIGNAL_T, angle=90, id=SIGNAL_TID)

    # =============================================================================================================
    # THE PICTURE HOUSE
    # =============================================================================================================
    # --- the auditorium: raked in four tiers, the rows of seats in two banks, the screen over its lip
    feats = []
    xs = [t[0] for t in TIERS] + [AUD[2]]
    for (tx, fl), nx in zip(TIERS, xs[1:]):
        feats.append(((tx, AUD[1], nx, AUD[3]), dict(floor=fl)))
    for rx, fl in ROWS:
        for b1, b2 in BANKS:
            feats.append(((rx, b1, rx + 20, b2), dict(floor=fl + SEAT, ftex=CIN["SF"], side=CIN["SS"], raw=dict(rotationfloor=90.0))))
            feats.append(((rx + 20, b1, rx + 32, b2), dict(floor=fl + BACK, ftex=CIN["SF"], side=CIN["SB"], raw=dict(rotationfloor=90.0))))
    # the light the screen throws on the floor before it
    feats.append(((AUD[0], -3488, 1232, -3200), dict(light=LIGHT["aud"] + 24, raw=dict(desaturation=1.0))))   # (the film grey)
    ajarmap.shaped(m, AUD, feats, ceil=AUD_CEIL, light=LIGHT["aud"], wall=CIN["G"], side=CIN["SP"], ftex=CIN["HF"],
                   ctex=CIN["HC"])
    s1, s2 = SCREEN[1], SCREEN[3]
    m.sector(rect(*SCREEN), floor=32, ceil=160, light=LIGHT["aud"] + 24, wall=CIN["W"], side=CIN["SP"], ftex=CIN["TT"],
             ctex=CIN["TT"])
    m.line((AUD[0], s1), (AUD[0], s2), upper=FILM_TEX, lit=208, exact=True)          # the screen: the film (stage 2)
    for a, b in (((AUD[0], AUD[1]), (AUD[0], EXIT[1])), ((AUD[0], EXIT[3]), (AUD[0], s1)), ((AUD[0], s2), (AUD[0], AUD[3])),
                 ((AUD[0], AUD[3]), (AUD[2], AUD[3])), ((AUD[0], AUD[1]), (AUD[2], AUD[1]))):
        wall(a, b, CIN["G"], dontpegbottom=True)
    # the back wall over the passages and round the ports: its picture in line with the wall's (laid from the back
    # zone's floor, 48: the row at height h is 288 - (h - 48))
    back = dict(upper=CIN["G"], dontpegtop=True, sideuser=dict(offsety_top=48.0))
    port = dict(upper=CIN["G"], lower=CIN["G"], dontpegtop=True,
                sideuser=dict(offsety_top=48.0, offsety_bottom=float(AUD_CEIL + 48 - PORT_Z[0])))
    bx = AUD[2]
    pieces = [AUD[1], PASSAGES[0][1], PASSAGES[0][3]] + [v for p in PORTS for v in p] + [PASSAGES[1][1], PASSAGES[1][3], AUD[3]]
    for u, v in zip(pieces, pieces[1:]):
        if (u, v) in (tuple(PASSAGES[0][1::2]), tuple(PASSAGES[1][1::2])):
            m.line((bx, u), (bx, v), **back)
        elif (u, v) in PORTS:
            m.line((bx, u), (bx, v), **port)
        else:
            wall((bx, u), (bx, v), CIN["G"], dontpegbottom=True)
    # --- the back exit: a pair of doors in the west wall's south end, opened by USE from either side, shut by itself
    ex1, ey1, ex2, ey2 = EXIT
    lx1_, lx2_ = EXIT_LEAF
    rv = dict(floor=0, ceil=112, light=LIGHT["aud"], wall="AJTRIM", ftex="AJTRIMF", ctex="AJTRIMF")
    m.sector(rect(ex1, ey1, lx1_, ey2), **rv)
    m.sector(rect(lx1_, ey1, lx2_, ey2), floor=0, ceil=0, light=LIGHT["aud"], wall=PH_EXIT, ftex="AJTRIMF",
             ctex="AJTRIMF", id=EXIT_TAG)
    m.sector(rect(lx2_, ey1, ex2, ey2), **rv)
    for x in EXIT_LEAF:
        m.line((x, ey1), (x, ey2), special=12, args=(EXIT_TAG, 16, 105), playeruse=True, playeruseback=True,
               repeatspecial=True)
    for y in (ey1, ey2):
        m.line((lx1_, y), (lx2_, y), mid="AJTRIM", dontpegbottom=True)          # the doors' track
    m.line((ex2, ey1), (ex2, ey2), upper=CIN["G"], dontpegtop=True)
    m.line((ex1, ey1), (ex1, ey2), upper=BACKS_PLAIN, dontpegtop=True)

    # --- the box: its ports onto the auditorium, the projector at the middle one, its door to the stair's landing
    ajarmap.shaped(m, BOX, [body(MECH, BOX_FLOOR + 56, PROJ, ftex="AJTRIMF", light=LIGHT["box"] + 30),
                            body(LAMPHOUSE, BOX_FLOOR + 80, "AJ29PK", ftex="AJTRIMF", light=LIGHT["box"] + 30),
                            (LENS, dict(id=LENS_TAG, light=LIGHT["box"] + 30))],
                   floor=BOX_FLOOR, ceil=BOX_CEIL, light=LIGHT["box"], wall=CIN["B"], ftex=CIN["BF"], ctex=CIN["BC"])
    m.line((MECH[0], MECH[1]), (MECH[2], MECH[1]), lower="AJ29PN")                # its far side plain, with its door
    control(5, LENS_TAG, BOX_FLOOR + LENS_Z[0], BOX_FLOOR + LENS_Z[1], "CEIL5_1", "CEIL5_1", "AJ29PQ")
    for x, y, h in SPOOLS:
        m.thing(x, y, SPOOL_T, angle=90, height=h)
    for k, (p1, p2) in enumerate(PORTS):
        ajarmap.oneside(m, (BOX[0], p1), (BOX[0], p2), (-1, 0), PORT_Z[0], PORT_IDS[k], GLARE_ID, blind=True,
                        height=PORT_Z[1] - PORT_Z[0])
        m.line((BOX[0], p1), (BOX[0], p2), upper=CIN["B"], lower=CIN["B"], dontpegtop=True, dontpegbottom=True)
    # the glare: a chamber off the map, lit, its walls the beam's glare; what a port shows from the auditorium
    gx1, _, gx2, _ = GLARE
    gy1, gy2 = GLARE_LINE
    m.sector(rect(*GLARE), floor=GLARE_Z[0], ceil=GLARE_Z[1], light=GLARE_LIGHT, wall="AJ29GZ", ftex="AJ29GY", ctex="AJ29GY")
    stub = len(m.sectors)
    m.sector(rect(gx2, GLARE[1], gx2 + 48, GLARE[3]), floor=GLARE_Z[0], ceil=GLARE_Z[1], light=96, wall="AJTRIM", ftex="AJTRIMF",
             ctex="AJTRIMF")
    m.cut((gx2, gy1), (gx2, gy2))
    m.line((gx2, gy1), (gx2, gy2), id=GLARE_ID, back=stub, special=156, args=(PORT_IDS[1], 0, 1, 1))   # (a gate: its
    # portal names the middle port back, as the one-sided doorway lab's gates do)
    d1, d2 = BOX_DOOR[1], BOX_DOOR[3]
    m.sector(rect(*BOX_DOOR), floor=BOX_FLOOR, ceil=STAIR_CEIL, light=LIGHT["box"], wall="AJTRIM", ftex=CIN["BF"],
             ctex="AJTRIMF")
    m.line((BOX[2], d1), (BOX[2], d2), upper=CIN["B"], dontpegtop=True)
    # --- the passages from the foyer to the auditorium's back (the ways in)
    for p in PASSAGES:
        m.sector(rect(*p), floor=FOYER_FLOOR, ceil=FOYER_FLOOR + 128, light=LIGHT["passage"], wall=CIN["W"],
                 ftex=CIN["RG"], ctex=CIN["FC"])
        m.line((FOYER[0], p[1]), (FOYER[0], p[3]), upper=CIN["F"], dontpegtop=True)
    # --- the foyer: the stair to the box (its landing at the box's floor, railed), the pay box, the step in from the
    # street, the lamps in the ceiling
    sx1, sy1, sx2, sy2 = STAIR
    steps = [((sx1, sy1, sx2, sy1 + 64), BOX_FLOOR)] + [((sx1, sy1 + 64 + 32 * k, sx2, sy1 + 96 + 32 * k), BOX_FLOOR - 24 * (k + 1))
                                                       for k in range(3)]
    lamps_in = [(1872, -3504), (1968, -3344), (1872, -3184)]
    feats = [((x - 16, y - 16, x + 16, y + 16), dict(ctex=CIN["FL"], light=LIGHT["foyer"] + 16)) for x, y in lamps_in]
    feats += [((x - 48, y - 48, x + 48, y + 48), dict(light=LIGHT["foyer"] + 8)) for x, y in lamps_in]
    feats += [(box, dict(floor=f, ceil=STAIR_CEIL, side=CIN["CS"], ftex=CIN["RG"])) for box, f in steps]
    feats.append((FIRE, dict(floor=FOYER_FLOOR + 40, ceil=FOYER_FLOOR + 112, side="AJ29FT", ftex="AJ29FU", ctex="AJ29FU",
                             light=LIGHT["foyer"] + 8)))         # the fire point (stage 2)
    feats += [(PAY_BOX, dict(floor=FOYER_CEIL, side=CIN["F"], ftex="AJTRIMF")),
              (ENTRY_STEP, dict(floor=28, side=CIN["SP"]))]
    ajarmap.shaped(m, FOYER, feats, floor=FOYER_FLOOR, ceil=FOYER_CEIL, light=LIGHT["foyer"], wall=CIN["F"],
                   ftex=CIN["FF"], ctex=CIN["FC"])
    m.line((PAY_BOX[0], PAY_BOX[1]), (PAY_BOX[2], PAY_BOX[1]), lower=CIN["BO"], exact="lower")    # the pay box's glazed
    # front, one picture (stage 2: it was laid by the world and read BO|BOX OFFI)
    # the stair's side and the landing's end, one piece of joinery (2026-12-16, Vadim: "this side of stairs doesn't
    # look good"): each face one picture laid exactly, hung from the foyer's ceiling (a lower given: no floorpeg), so
    # that its rails run level through all the steps and each step's nosing is at its own top (until then the steps'
    # sides wore the counter's side CS hung from each step's top); the bill on the landing's side (stage 2)
    rail = dict(mid="AJRAIL", midboth=True, blocking=True, dontpegbottom=True, floorpeg=True)
    M.cut_line((sx2, sy1), (sx2, sy1 + 64), lower=BILL, exact="lower", **rail)
    M.cut_line((sx2, sy1 + 64), (sx2, sy2), lower=CIN["SD"], exact="lower", **rail)
    M.cut_line((sx1, sy1), (sx2, sy1), lower=CIN["SE"], exact="lower", **rail)
    # the fire point: its glass front (by day broken: Map29Town), its red sides, its back with the bucket and the axe
    f1, f2, f3, f4 = FIRE
    m.line((f1, f4), (f3, f4), mid="AJ29FG", blocking=True, id=FIRE_GLASS, exact=True)
    for x in (f1, f3):
        m.line((x, f2), (x, f4), mid="AJ29FS", blocking=True, exact=True)
    m.line((f1, f2), (f3, f2), mid="AJ29FB", exact=True)
    m.thing((f1 + f3) // 2, f4 - 16, FIRE_KIT)
    # the foyer's walls: two bills and the notice board
    fx1, fy1, fx2, fy2 = FOYER
    run((fx1, fy1), (fx2, fy1), CIN["F"], bays=((1856, CIN["PB"]), (1920, CIN["PD"])))
    wall((fx1, fy2), (PAY_BOX[0], fy2), NOTICE_BOARD, exact=True)               # (stage 2: 80 wide, the film's bill)
    # --- the doorway from the street: open, 128 by 128, under the canopy
    # (stage 2 of the fourth version: its doors in it, a leaf 4 thick, open at night and shut from 0.00, Map29.Hours; the
    # two faces USE: by day the Palace's words, Map29Voice 2)
    # (MAP29 only, the level whose M has HOURS_TID: MAP30's town is as it was)
    hours = getattr(M, "HOURS_TID", None)
    entry = dict(floor=PAVE, ceil=CANOPY_Z[0], light=LIGHT["foyer"], wall="AJTRIM", ftex=M.SLABS, ctex=CIN["FC"])
    if hours is None:
        m.sector(rect(*ENTRY), **entry)
    else:
        d1, d2 = ENTRY_DOOR
        m.sector(rect(ENTRY[0], ENTRY[1], d1, ENTRY[3]), **entry)
        m.sector(rect(d1, ENTRY[1], d2, ENTRY[3]), **dict(entry, wall=PALACE_DOORS, id=PALACE_DOOR_TAG))
        m.sector(rect(d2, ENTRY[1], ENTRY[2], ENTRY[3]), **entry)
        for x in ENTRY_DOOR:
            m.line((x, ENTRY[1]), (x, ENTRY[3]), upper=PALACE_DOORS, special=130, args=(hours,), playeruse=True,
                   playeruseback=True, repeatspecial=True)
        for y in (ENTRY[1], ENTRY[3]):
            m.line((d1, y), (d2, y), lower="AJTRIM", upper="AJTRIM")          # the doors' track
    m.line((fx2, ENTRY[1]), (fx2, ENTRY[3]), upper=CIN["F"], dontpegtop=True)

    # =============================================================================================================
    # THE BACK LANE, the dock's gate
    # =============================================================================================================
    setts = M.H4.YARD["ftex"]
    lane = dict(floor=0, light=LT, ftex=setts, wall=BACKS_PLAIN, **OPEN)
    leaves = [body(b, 144, GATE_LEAF, ftex="AJTRIMF") for b in GATE_LEAVES]
    leaves += [body(b, 48, "AJ28DBN", ftex="AJ28DBL") for b in BINS]                   # (stage 2: the lane's dress)
    leaves += [body(b, h, "AJ29KC", ftex="AJBOARD") for b, h in LANE_CRATES]
    leaves.append(body(HANDCART, 28, "AJ29HC", ftex="AJ29HD"))
    for box in (L1, L2, L3):
        ajarmap.shaped(m, box, M.pools(LANE_LAMPS, LT, box) + [f for f in leaves if inside(f[0], box)], **lane)
    for p in LANE_LAMPS[:1] + LANE_LAMPS[2:]:
        m.thing(*p, LAMP, id=M.LAMP_TID)
    br = LANE_BRACKET
    m.thing(br["x"], br["y"], M.BULKHEAD_T, angle=br["angle"], height=br["height"])
    g = DOCK_GATE
    m.sector(rect(*g), floor=0, ceil=160, light=LIGHT["lane_gate"], wall="AJ8K3", ftex=setts, ctex="AJBOARD")
    m.line((g[0], g[3]), (g[2], g[3]), upper="AJ8K3", dontpegtop=True)
    m.line((g[0], g[1]), (g[2], g[1]), upper=BACKS, dontpegtop=True)
    # the lane's walls: the houses' backs, a window bay every third 64
    def backs(a, b, dress):
        horiz = a[1] == b[1]
        lo, hi = (min(a[0], b[0]), max(a[0], b[0])) if horiz else (min(a[1], b[1]), max(a[1], b[1]))
        start = -(-lo // 64) * 64
        bays = [(u, LANE_BAYS[dress].get(u, BACKS)) for u in range(start, hi - 63, 64) if (u // 64) % 3 == 0 or u in LANE_BAYS[dress]]
        assert all(lo <= u and u + 64 <= hi for u in LANE_BAYS[dress]), dress
        run(a, b, BACKS_PLAIN, bays=bays)
    lx1, ly1, lx2, ly2 = L1
    backs((lx1, L2[3]), (lx1, ly2), "L1W")
    backs((lx2, ly1), (lx2, ARCADE[1]), "L1E")
    backs((lx2, ARCADE[3]), (lx2, GATE_LEAVES[1][1]), "L1E2")
    backs((L2[0], L2[3]), (lx1, L2[3]), "L2N")
    backs((L2[0], L3[1]), (L2[0], L2[3]), "L2W")
    wall((L3[0], L3[1]), (L3[2], L3[1]), BACKS_PLAIN)
    wall((L2[2], L2[1]), (L2[2], L2[3]), BACKS_PLAIN)
    wall((PH[0], L2[1]), (L2[2], L2[1]), BACKS_PLAIN)                    # the picture house's north wall
    wall((PH[0], L3[1]), (PH[0], EXIT[1]), BACKS_PLAIN)                  # ... and its west wall, the exit in it
    wall((PH[0], EXIT[3]), (PH[0], L3[3]), BACKS_PLAIN)

    # =============================================================================================================
    # THE ARCADE
    # =============================================================================================================
    ax1, ay1, ax2, ay2 = ARCADE
    m.sector(rect(*ARCADE), floor=PAVE, ceil=PAVE + ARCADE_CEIL - 8, light=LIGHT["arcade"], wall=ARC_PIER, ftex=ARC_FLOOR,
             ctex=GLASS_ROOF, id=ARCADE_TAG)
    north = [(1600, ARC_WIN), (1664, ARC_DOOR), (1728, ARC_WIN), (1856, ARC_WIN), (1920, ARC_DOOR), (1984, ARC_WIN)]
    # (from x 1792 on MAP29's building site is 16 behind the south wall: show windows let into it there, no shop's door)
    south = [(1600, ARC_WIN), (1664, ARC_WIN), (1728, ARC_DOOR), (1856, ARC_WIN), (1920, ARC_WIN), (1984, ARC_WIN)]
    run((ax1, ay2), (ax2, ay2), ARC_PIER, bays=north)
    run((ax1, ay1), (ax2, ay1), ARC_PIER, bays=south)
    # its mouth in the street's west front: the front (MAP08's houses) carries on round it, its name over the arch
    key = frozenset(((M.WF, -1792), (M.WF, -1264)))
    assert key in m.lineprops, "the west front's run past the building site (front(WF, -1792, -1264))"
    del m.lineprops[key]
    M.front(M.WF, -1792, ay1, M.HOUSES_W)
    wall((M.WF, ay2), (M.WF, OTHER_GATE[0]), M.HOUSES_W, fit=SHOPS_FIT)     # (the store's arcade's gate between: other_gate())
    other_gate(M, m, PAVE)
    wall((M.WF, OTHER_GATE[1]), (M.WF, -1264), M.HOUSES_W, fit=SHOPS_FIT)
    m.line((M.WF, ay1), (M.WF, ay2), upper=ARC_NAME, dontpegtop=True, mid=ARC_ARCH, midboth=True,
           whole=((M.WF, ay1), (M.WF, ay2)))
    m.line((ax1, ay1), (ax1, ay2), upper=BACKS_PLAIN, lower="AJTRIM", dontpegtop=True, mid=ARC_ARCH, midboth=True,
           whole=((ax1, ay1), (ax1, ay2)))

    # =============================================================================================================
    # THE MARKET
    # =============================================================================================================
    hx1, hy1, hx2, hy2 = HALL
    feats = []
    for k, s in enumerate(STALLS):
        top, side = TARPS[k % 2]
        if STALL_KINDS[k] == "sheet":
            feats.append(body(s, HALL_FLOOR + 40, side, ftex=top))
        else:
            feats.append(body(s, HALL_FLOOR + 40, "AJ29TB", ftex="AJBOARD"))
        if STALL_KINDS[k] == "scales":                                              # its scales, its baskets stacked
            feats.append(body((s[0] + 16, s[1] + 24, s[0] + 40, s[1] + 40), HALL_FLOOR + 60, "AJ29WS", ftex="AJ29WT"))
            feats.append(body((s[2] - 40, s[3] - 40, s[2] - 16, s[3] - 16), HALL_FLOOR + 72, "AJ29BK", ftex="AJ29BJ"))
    hours = getattr(M, "HOURS_TID", None)
    for g1, g2 in LEAVES:                   # (MAP29, stage 2: folded back only by day; at night they shut the gateways,
        if hours is None:                   # and here is the floor: they rise at 8.00, Map29.Hours)
            feats.append(body((hx1, g1, hx1 + 8, g2), HALL_FLOOR + 192, MKT_LEAF))
        else:
            feats.append(body((hx1, g1, hx1 + 8, g2), HALL_FLOOR, MKT_LEAF, ftex=M.SLABS,
                              raw=dict(moreids=str(MARKET_LEAF_TAG))))
    for cx, cy in COLUMNS:
        feats.append(body((cx - 8, cy - 8, cx + 8, cy + 8), HALL_CEIL, MKT_COLUMN))
    feats.append((COLD_BOX, dict(d_hole=1)))
    since = len(m.sectors)
    ajarmap.shaped(m, HALL, feats, floor=HALL_FLOOR, ceil=HALL_CEIL, light=LIGHT["market"], wall=MKT_WALL,
                   ftex=M.SLABS, ctex=GLASS_ROOF, id=MARKET_TAG)
    drop_holes(since)
    for g1, g2 in GATEWAYS:
        for a, b in (((M.EF, hx1),) if hours is None else ((M.EF, M.EF + 8), (M.EF + 8, hx1))):  # (MAP29: split
            m.sector(rect(a, g1, b, g2), floor=HALL_FLOOR, ceil=HALL_FLOOR + 192, light=LIGHT["market"], wall="AJTRIM",
                     ftex=M.SLABS, ctex="AJTRIMF",       # (MAP29: by day the hall's light, as MAP30 THEN's: same-town)
                     **({} if hours is None else dict(id=MARKET_TAG)))
        m.line((hx1, g1), (hx1, g2), upper=MKT_WALL, dontpegtop=True)
        # the gates shut across it at night (stage 2): blocking him, a carried door and every monster, seen through;
        # gone from 8.00 (Map29.Hours); USE at night, the market's words (Map29Voice 6)
        if hours is None:                                                   # (where the gates shut: stage 2)
            continue
        m.line((M.EF + 8, g1), (M.EF + 8, g2), id=MARKET_GATE_ID, mid=MARKET_GATE_SHUT, midboth=True, blocking=True,
               blockmonsters=True, special=130, args=(hours,), playeruse=True, playeruseback=True,
               repeatspecial=True)
    # the hall's walls: the front's inside, the sides; the cold store's outside
    cx1, cy1, cx2, cy2 = COLD_BOX
    wall((cx1, cy1), (cx1, cy2), COLD_OUT)
    wall((cx1, cy2), (hx2, cy2), COLD_OUT)
    if not ground:
        cold_store(M, m, body, control)
    c1, c2 = COLD_DOOR[0], COLD_DOOR[2]
    m.sector(rect(*COLD_DOOR), floor=HALL_FLOOR, ceil=HALL_FLOOR, light=LIGHT["cold"], wall=COLD_DOOR_TEX, ftex="AJTRIMF",
             ctex="AJTRIMF", id=COLD_DOOR_TAG)
    m.line((c1, cy2), (c2, cy2), upper=COLD_DOOR_TEX, dontpegtop=True)
    # USE from inside opens it, once, and it stays open (Door_Open); from the hall it is the shut face it was
    if not ground:
        m.line((c1, COLD[3]), (c2, COLD[3]), upper=COLD_DOOR_IN, special=11, args=(COLD_DOOR_TAG, 16), playeruse=True)
    for x in (c1, c2):
        m.line((x, COLD[3]), (x, cy2), mid="AJTRIM")
    # the first-aid post's niche on the north wall: a reveal 4, the shutter down 8 (MAP22's), a box 20 deep behind
    n1, n2 = AID_NICHE
    nook = dict(floor=HALL_FLOOR + 40, light=LIGHT["market"] - 16, ftex="AJTRIMF", ctex="AJTRIMF")
    m.sector(rect(n1, hy2, n2, hy2 + 4), ceil=HALL_FLOOR + 120, wall="AJTRIM", **nook)
    m.sector(rect(n1, hy2 + 4, n2, hy2 + 12), ceil=HALL_FLOOR + 40, wall="AJ22FS", id=AID_TAG, **nook)    # (up by day)
    m.sector(rect(n1, hy2 + 12, n2, hy2 + 32), ceil=HALL_FLOOR + 120, wall="AJTRIM", **nook)
    for x in (n1, n2):
        m.line((x, hy2 + 4), (x, hy2 + 12), mid="AJTRIM")
    m.line((n1, hy2), (n2, hy2), upper=MKT_AID, lower=MKT_WALL, dontpegtop=True, dontpegbottom=True)
    m.line((n1, hy2 + 4), (n2, hy2 + 4), upper="AJ22FS", dontpegtop=True)
    for x in AID_KITS:
        m.thing(x, hy2 + 14, 2012)
    # the clock on the east wall
    m.thing(CLOCK_AT["x"], CLOCK_AT["y"], TOWN_CLOCK_T, angle=CLOCK_AT["angle"], height=CLOCK_AT["height"],
            id=CLOCK_TID, args=(1, CLOCK_AT["size"]))

    # THE DAY: the companies (after every other ambusher of the level: none laid before is thinned otherwise)
    if ground:
        return []
    turn = M.TURN
    for kind, p in AUDIENCE:
        ajarmap.ambush(m, turn, kind, p, angle=180, arg=SEATED)
    for kind, p, a in MANCUBI + MARKET_IMPS:
        ajarmap.ambush(m, turn, kind, p, angle=a, arg=MARKET_COMES)
    for kind, p, a in GATE_KNIGHTS:
        ajarmap.ambush(m, turn, kind, p, angle=a, arg=KNIGHTS)
    for kind, p, a in LANE_PINCH:
        ajarmap.ambush(m, turn, kind, p, angle=a, arg=LANE)
    for kind, p, a in CACOS:
        ajarmap.ambush(m, turn, kind, p, angle=a, arg=VIADUCT_COMES)
    while (m.ambushers + 1) % 4:
        m.ambushers += 1
    for w in WALK_HOME:
        if w is None:                           # (a turn in the count: the mancubus is there on skill 2)
            m.ambushers += 1
            continue
        kind, p, a, place = w
        ajarmap.ambush(m, turn, kind, p, angle=a, after=BEHIND_AFTER if place == BEHIND else 0, arg=place)
    for kind, p in WALK_SUPPLIES:
        m.thing(*p, kind)

    return [f"MAP29 the third version, stage 1 (the ground): {len(m.sectors) - first} sectors more (the street's south "
            f"half to the viaduct, the picture house, the market, the arcade, the back lane), "
            f"{len(SOUTH_LAMPS) + len(LANE_LAMPS)} lamps more"]


def cold_store(M, m, body, control):
    """The cold store inside (stage 2): white tiles to the ceiling, the rail with its hooks under it, ice and crates as
    bodies, the drain, one caged lamp; the second stray place in its east wall, its ground the fourth secret, the prize
    on a block of ice in line with it (the first thing seen through the open Stray door, as the call office's)."""
    import ajarmap
    x1, y1, x2, y2 = COLD
    floor, ceil = HALL_FLOOR, HALL_FLOOR + COLD_CEIL
    feats = [(COLD_DRAIN, dict(ftex="AJ29K2"))]
    feats += [body(b, floor + h, "AJ29KI", ftex="AJ29KJ") for b, h in COLD_ICE]
    feats += [body(b, floor + h, "AJ29KC", ftex="AJBOARD") for b, h in COLD_CRATES]
    feats.append(body(COLD_PRIZE_BLOCK, floor + 20, "AJ29KI", ftex="AJ29KJ", light=LIGHT["cold"] + 24))
    feats.append((COLD_SECRET, dict(special=1024, light=LIGHT["cold"] + 16)))
    r1, r2, r3, r4 = COLD_RAIL
    rm = (r2 + r4) // 2
    feats += [((r1, r2, r3, rm), dict(id=RAIL_TAG)), ((r1, rm, r3, r4), dict(id=RAIL_TAG))]
    ajarmap.shaped(m, COLD, feats, floor=floor, ceil=ceil, light=LIGHT["cold"], wall=COLD_IN, ftex="AJ29K1",
                   ctex="AJTRIMF")
    m.line((r1, rm), (r3, rm), mid="AJ29KH", whole=((r1, rm), (r3, rm)))          # the hooks, hung from the ceiling
    control(4, RAIL_TAG, ceil - 24, ceil - 18, "AJTRIMF", "AJTRIMF", "AJTRIM")
    p1, p2 = COLD_PLACE
    ajarmap.stray_place(m, 1, (x2, p1), (x2, p2), (1, 0), floor, target=ajarmap.HOME)
    m.line((x2, p1), (x2, p2), upper=COLD_IN, dontpegtop=True)
    bx1, by1, bx2, by2 = COLD_PRIZE_BLOCK
    m.thing((bx1 + bx2) // 2, (by1 + by2) // 2, COLD_PRIZE, angle=0)
    m.thing(CAGE_LAMP["x"], CAGE_LAMP["y"], CAGE_LAMP_T, angle=CAGE_LAMP["angle"], height=CAGE_LAMP["height"])


def inside(b, box):
    return box[0] <= b[0] and b[2] <= box[2] and box[1] <= b[1] and b[3] <= box[3]
