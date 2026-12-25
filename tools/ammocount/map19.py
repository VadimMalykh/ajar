"""MAP19's ammunition against its monsters, as MAP20's: python3 map19.py <what>. The reckoning is map22.py's own sim() (weapons count), the
geometry map29.py's, the walking on foot map27.py's, all imported; here are only MAP19's way, its places and its monsters' causes.
  extract <ajar.pk3> <textmap>   TEXTMAP out of the package's maps/MAP19.wad (the classic package has no MAP19). The rest reads it from TM=<path>
  route      his way leg by leg, its length on foot (a join that cannot be walked stops it with "no way on foot")
  table      place by place: what lies there, its monsters, what its dead leave
  items      every pick-up of ammunition: which leg passes it, or that the way does not go into its place
  monsters   each company, whether the way meets it and where; the numbers by skill
  walk       the way reckoned leg by leg (ORDER=walk|best|worst, AIM=1.25, MORE=0|1, SKILL=3, START=sh,bu, FIRST=full|shells)
  sim        short by, at 1, 1.25, 1.6, 2: the walk's order and the least and most over all orders; the worst aim never short
  built      the map as it is, and without the two things of 2026-12-26 (BUILT: PLAN.md's mend 1, built), each on the way and in the strict case
  orders     every order's kind: how many are short, the least and the most, and by the choices made
  strict     the strict cases, a row each
  mend       the mends as proposed, reckoned on the map without the two, a row each: the walk's order (the least and the most), then the most by the way he goes (SET=1: the backpack and the guns; 2: boxes by the
             garden's desk; 3: a launcher there; 4: the strict case; SET=1,2 both)
  off        what lies off the way, and the shorts with it
             (COME=1, NEARBY=1, CYBER=0, RAISE=1, FAR=320, KNOWN=1, SEEN=1: the same one by one for the other commands)
  places     what he holds coming into each place that asks something
  skills     the same shorts on the other skills
A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, zipfile, struct, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29 as g
import map22 as w
import map27 as r7

# the mend, built (task map19-pistol-mend, tools/map_paper.py): the backpack in the gallery (it lay in the first office), a plasma rifle in the east yard
BUILT = {'the backpack': (8, 1440, 3296), 'the rifle': (2004, 7552, 3168)}
OLD_RIFLE = (2004, 1408, 5248)   # the cellar's own plasma rifle, which stays
w.HP[16] = 4000; w.NM[16] = 'cyberdemon'; w.IT[2047] = 'cells 20'
from map22 import HP, NM, AM, IT, DR, KINDS, worth
r7.GR = 16                                          # map27.py's search on a grid of 16, he 32 wide as he is: the squeezes here are 48
tight18 = r7.tight; r7.tight = lambda p, r=16: tight18(p, r)

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP19.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

# --- the places (tools/map_paper.py: its rooms' boxes; no room stands over another) --------------------------------------------------------
FORE, YARD, POND, TOWER, GARDEN, LANE = 'the forecourt', 'the east yard', 'the pond court', 'the tower yard', 'the garden', 'the lane'
LOBBY, GALLERY, READ, CANTEEN, VEST, LINK = 'the lobby', 'the gallery', 'the reading corridor', 'the canteen', 'the link vestibule', 'the link hall'
STAIR, UPPER, DRAW, BASE, CELLAR = 'the stair hall', 'the upper corridor', 'the drawing office', "the basement's stair", 'the long cellar'
BOXES = [("the porter's lodge", 896, 2976, 1088, 3168), ('the night room', 64, 288, 448, 704), ('the duty room', 256, 1152, 700, 1664), ('the pass hall', 512, 256, 1280, 832),
         (FORE, 704, 832, 1280, 2112), ('the covered way', 896, 2112, 1088, 2560), ('the covered way', 1408, 1200, 1504, 2000), (LOBBY, 640, 2560, 1408, 3200),
         ("the archive's vestibule", 1408, 2560, 1744, 2816), ('the stack', 1744, 2560, 2816, 2832), (READ, 1744, 2832, 3008, 2992), (READ, 2816, 2992, 2944, 3200),
         (GALLERY, 624, 3200, 2944, 3392), (CANTEEN, 3008, 2560, 3840, 3136), ('the kitchen', 3840, 2560, 4416, 3136), (LINK, 3056, 3200, 3600, 3456),
         (VEST, 2880, 3392, 3712, 3712), (LANE, 3712, 3456, 6848, 3712), ('the east strongroom', 6464, 3136, 6912, 3392), (YARD, 6848, 2752, 7888, 3712),
         ('the first office', 1216, 3392, 1664, 4032), ('the second office', 2368, 3392, 2816, 3968), (BASE, 640, 3392, 1152, 4352), (STAIR, 1728, 3392, 2304, 4640),
         (UPPER, 1600, 4640, 4864, 4848), ('the hall with no size', 2416, 4144, 2832, 4640), (DRAW, 2944, 4080, 3712, 4640), ('the upper offices', 1664, 4848, 3904, 5568),
         ('the upper store', 3904, 5184, 4800, 5568), ('the kiosk', 5120, 5120, 5376, 5376), ('the island', 5824, 4736, 6144, 5056), ('the balcony', 4864, 4640, 5056, 4832), (POND, 4864, 3712, 6864, 5568),
         ('the big store', 4016, 2240, 5056, 2496), ('Room 13', 5696, 1856, 6100, 3200), (BASE, 768, 4352, 1088, 4608), (BASE, 832, 4608, 1024, 5120),
         ('the stores', 0, 4352, 768, 5056), ('the boilers', 1088, 4352, 1536, 5056), (CELLAR, 0, 5120, 1536, 5392), ("the tower's strongroom", 6656, 1152, 7040, 1536),
         (TOWER, 5696, 48, 7184, 1744), (GARDEN, 1536, 48, 5696, 2560)]
def area(x, y):
    for n, x1, y1, x2, y2 in BOXES:
        if x1 <= x <= x2 and y1 <= y <= y2: return n
    return '?'
SECRETS = ("the porter's lodge", 'the island', 'Room 13')
SIDE = ('the kitchen', 'the first office', 'the second office', 'the upper offices', 'the upper store', 'the hall with no size', 'the stores', 'the boilers', 'the big store')
OFF = SIDE + SECRETS

# --- his way: map19.zs MODE 1 (Whole), its own answers in its order, cut into legs. A leg is one or more paths: from one to the next he goes through a door (or the covered
# way's own portals). Where the script hands him a door, he fetches it from where it stands or hangs. From point to point the shortest way on foot through the map as built.
F101, F102, F103, F104, F105, F106 = (736, 1408), (1696, 2688), (4000, 4800), (2144, 3872), (3104, 3296), (3552, 3296)
F107, F108, F113, F190, F191 = (6368, 928), (6368, 490), (6816, 4608), (544, 512), (1248, 512)
FRED, FGREEN, FBLUE, FYELLOW, F112 = (1248, 1408), (1792, 2912), (1888, 3968), (6816, 96), (7840, 3232)
HUB = (2144, 3296)                                  # in the gallery, before the stair hall's door: where the parts begin and end
NORTH = [(992, 2000), (992, 2192), None, (1456, 1240), (1456, 1968), None, (992, 2264), (992, 2500)]      # the covered way north: the odd face, the stretch, the mouth
SOUTH = [(992, 2500), (992, 2256), None, (992, 2208), (992, 2000)]                                      # ... and south: a plain walk (32 of it over the odd face, which stops sight)
def way(points):
    """the points cut into paths: None is a door gone through"""
    out = [[]]
    for p in points:
        if p is None: out.append([])
        else: out[-1].append(p)
    return out
LOB = (1200, 3296)
UPST = [(2144, 3296), (2144, 3500), (1776, 3800), (1776, 3920), (1856, 4500), (1856, 4736)]             # up the grand stair (west of BLUE's pier)
DNST = UPST[::-1]
DRAWN = [(3328, 4736), (3304, 4424)]
TOLINK = [HUB, (2912, 3296), (2912, 3500), (3328, 3500), (3328, 3340)]
LANEW = [(6800, 3600), (3760, 3552), (2912, 3500), (2912, 3296)]                                       # the lane, east to west, and the vestibule
OUTYARD = [(6952, 3600)]                                                                               # before its turnstile
HALLWARD = [(1200, 3296), (992, 2560)] + SOUTH + [(896, 800)]                                         # from the gallery to the pass hall
A1, A2, A3 = 'the pass hall: RED', 'the forecourt: RED into 101', 'the duty room, the covered way'
B1 = 'the lobby, the gallery'
C1, C2, C3 = 'the reading corridor, to GREEN\'s far side', 'the east yard by GREEN: it taken down', 'by the lane and the vestibule to the gallery'
D1, D2 = 'the vestibule, the lane to the squeeze', 'the east yard by the squeeze: GREEN'
E1, F1 = 'GREEN into 102, the reading corridor', 'the stair hall'
U1 = 'the upper corridor, the drawing office'
R1, R2 = 'RED fetched, carried up to 103', 'the side room signed: back by the forecourt'
S1, S2, S3 = "the basement, the cellar: BLUE", 'BLUE carried up', 'BLUE into 104, up the grand stair'
G1, G2, G3 = 'GREEN from 102 to the balcony', 'over the balcony: the pond court', 'GREEN into 113, the reading corridor'
Y1, Y2, Y3 = 'by GREEN to the kiosk: YELLOW', 'YELLOW carried round the pond into 113', 'the pond court: the first ORANGE'
T1, T2, T3 = 'through YELLOW: the tower yard, 107', 'the second ORANGE', 'the tower yard, 108'
P0 = 'the garden as its door opens: its desk, the squeeze, back'
P1, P2, P3 = 'the garden: the turnstile, its desk, the squeeze', 'the tower: three laps', "the tower's strongroom: PINK"
P4, P5 = 'PINK out by the garden, to the pass hall', 'back to the gallery'
Q1, Q4 = "the tower yard's own desk", 'PINK out by YELLOW and the lane, to the pass hall'
L1, L2, L3 = 'the first TEAL to the link hall', 'the second TEAL', 'the link hall: five laps'
V1, V2, V3 = 'the lane, the squeeze: the east strongroom', 'VIOLET in hand: the east yard', 'VIOLET to the pass hall'
X = 'the night room, out'
LEGS = {
    A1: way([(896, 352), (896, 470), (1112, 330)]),
    A2: way([(1112, 330), (896, 800), (1000, 1200), (900, 1408), F101, None, FRED, (1104, 1408)]),
    A3: way([(1104, 1408), (880, 1500), (736, 1632), (560, 1600), (448, 1290), (560, 1600), (736, 1632), (900, 1632)] + NORTH),
    B1: way([(992, 2500), LOB, (2880, 3296)]),
    C1: way([(2880, 3296), (2880, 3040), FGREEN]), C2: way([F112] + OUTYARD), C3: way(OUTYARD + LANEW),
    D1: way([(2880, 3296), (2912, 3500), (3760, 3552), (6816, 3496)]), D2: way([(6816, 3496), (6960, 3496), F112] + OUTYARD),
    E1: way([(2912, 3296), LOB, (1340, 2700), F102, None, FGREEN, (2592, 2912)]),
    F1: way([(2592, 2912), (2880, 2960)] + UPST[:4]),
    U1: way(UPST[3:] + DRAWN + [(3172, 4424), (3172, 4192), (3296, 4128), (3172, 4192), (3172, 4424)] + DRAWN[::-1] + [F103] + DNST),
    R1: way([HUB, (1200, 3296), (992, 2560)] + SOUTH + [(900, 1408), F101, (900, 1408)] + NORTH + [LOB] + UPST + [F103]),
    R2: way([FRED, (1216, 1968)] + NORTH + [LOB, HUB]),
    S1: way([HUB, (896, 3296), (896, 3500), (928, 3860), (928, 4400), (928, 5180), (170, 5210)]),
    S2: way([(170, 5210), (928, 5180), (928, 4400), (928, 3860), (896, 3500), (896, 3296), HUB]),
    S3: way([HUB, (2144, 3500), F104, None, FBLUE, (1888, 4512)] + DNST[1:]),
    G1: way([HUB, LOB, (1340, 2700), F102, (1340, 2700), LOB] + UPST + [(4830, 4736), (5030, 4736)]),
    G2: way([(5030, 4736), (5100, 4736), F113]), G3: way([FGREEN, (2592, 2912), (2880, 2960), HUB]),
    Y1: way([HUB, (2880, 2960), FGREEN, None, F113, (5248, 5090), (5248, 5240)]), Y2: way([(5248, 5240), (5248, 5090), F113]),
    Y3: way([F113, (5184, 3880), F113]),
    T1: way([FYELLOW, (6176, 512), F108, F107, F108, (6176, 512), FYELLOW]), T2: way([F113, (6630, 5410), F113]), T3: way([FYELLOW, (6176, 512), F108]),
    P0: way([HUB, (2880, 2960), (3040, 2912), (3456, 2640), (3456, 2170), (3648, 2112), (5650, 1432), (3648, 2112), (3456, 2170), (3456, 2640), (3040, 2912), (2880, 2960), HUB]),
    P1: way([F108, (6176, 512), (5800, 672), (5640, 672), (3648, 2112), (5650, 1432), (5800, 1432), (6176, 512), F108]),
    P2: way([F108, F107, F108, F107, F108, F107]), P3: way([F107, F108, (6176, 512), (6600, 1312), (6820, 1344)]),
    P4: way([(6820, 1344), (6600, 1312), (5800, 672), (5640, 672), (3456, 2170), (3456, 2640), (3040, 2912), (2880, 2960), (2880, 3296)] + HALLWARD + [F191]),
    P5: way([F191, (896, 800)] + NORTH + [LOB, HUB]),
    Q1: way([F108, (6176, 512), (6080, 192), (6176, 512), F108]),
    Q4: way([(6820, 1344), (6600, 1312), FYELLOW, None, F113, (6048, 3750), (6048, 3600), (3760, 3552), (2912, 3500), (2912, 3296)] + HALLWARD + [F191]),
    L1: way(UPST + DRAWN + [(3080, 4410), (3304, 4424), (3328, 4736)] + DNST + TOLINK[1:] + [F105]),
    L2: way([F105] + TOLINK[::-1] + UPST[1:] + DRAWN + [(3570, 4410), (3304, 4424), (3328, 4736)] + DNST + TOLINK[1:] + [F106]),
    L3: way([F105, F106, F105, F106, (3328, 3340)] + TOLINK[::-1][1:]),
    V1: way([HUB, (2912, 3296), (2912, 3500), (3760, 3552), (6816, 3496), (6960, 3496), (6970, 3232), (6880, 3232), (6690, 3250)]),
    V2: way([(6690, 3250), (6880, 3232), (6970, 3232)] + OUTYARD), V3: way(OUTYARD + LANEW + HALLWARD + [F190]),
    X: way([(96, 416), (352, 416)]),
}
# the parts and what each waits for (map_paper.py's BEFORE: 1, 2, then 3 > 4 > the pond court > 7 > the tower yard > 6; 5 free once the upper floor is open; VIOLET after 5):
# where TEAL's two come among the other five; then two choices: how he first gets to GREEN (`archive`: by its far side; `lane`: by the lane's squeeze) and how he resets his pass
# and carries PINK out (`garden`: the turnstile, desk 4;
# `first`: the same, but he has gone into the garden as soon as BLUE opened it; `pond`: the tower yard's own desk, YELLOW and the pond court's turnstile, the garden never entered)
PARTS = {'RED': [R1, R2], 'BLUE': [S1, S2, S3], 'GREEN': [G1, G2, G3], 'YELLOW': [Y1, Y2, Y3, T1, T2, T3], 'PINK': [], 'TEAL': [L1, L2, L3], 'VIOLET': [V1, V2, V3]}
CHAIN = ('RED', 'BLUE', 'GREEN', 'YELLOW', 'PINK')
WALK = ('archive', 'garden', 'RED', 'BLUE', 'TEAL', 'GREEN', 'YELLOW', 'PINK', 'VIOLET')
def orders():
    out = []
    for i, j in itertools.combinations(range(7), 2):
        o = [None] * 7; o[i], o[j] = 'TEAL', 'VIOLET'; c = iter(CHAIN); o = tuple(p or next(c) for p in o)
        out += [(a, b) + o for a in ('archive', 'lane') for b in ('garden', 'first', 'pond')]
    return out
ORDERS = orders()
def legs(o=WALK):
    out = [w.TURN, A1, A2, A3, B1] + ([C1, C2, C3] if o[0] == 'archive' else [D1, D2, C3]) + [E1, F1, U1]
    for p in o[2:]:
        out += PARTS[p] if p != 'PINK' else [Q1, P2, P3, Q4] if o[1] == 'pond' else [P1, P2, P3, P4]
        if p == 'BLUE' and o[1] == 'first': out.append(P0)
        if p in ('PINK', 'VIOLET') and p != o[-1]: out.append(P5)                      # (from the pass hall back into the block)
    return out + [X]

DOORS = set(); PTS = {}; OPENS = {}; LONG = {}; INTO = {}
def route():
    r7.HINGED.clear(); r7.DOORS.clear(); r7.WALLS.clear()
    DOORS.update(i for i in range(len(g.SE)) if g.C[i] <= g.F[i] and g.SE[i].get('id')); r7.DOORS.update(DOORS)       # the registers' steel doors (a wall of no height has no tag)
    for i, l in enumerate(g.LN):
        lo = min(g.C[l[4]], g.C[l[5]]) - max(g.F[l[4]], g.F[l[5]]) if l[5] >= 0 else 0
        if l[6] or g.L[i].get('blocking') or (lo < 56 and not ({l[4], l[5]} & DOORS)):
            for gx in range(int(min(l[0], l[2]) // 64) - 1, int(max(l[0], l[2]) // 64) + 2):
                for gy in range(int(min(l[1], l[3]) // 64) - 1, int(max(l[1], l[3]) // 64) + 2): r7.WALLS[gx, gy].append(l)
    done = {}
    for n, paths in LEGS.items():
        o = PTS[n] = []; OPENS[n] = set(); LONG[n] = 0
        for ps in paths:
            a = 0; full = []
            for p, q in zip(ps, ps[1:]):
                if p == q: continue
                if (p, q) not in done:
                    try: done[p, q] = r7.walk(p, q)
                    except SystemExit as e: raise SystemExit(f'{n}: {e}')
                full += done[p, q]
            for p, q in zip(full, full[1:]):
                d = math.dist(p, q); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d else a; k = max(1, int(d // 32)); LONG[n] += d
                for s, l in g.cross(p, q): OPENS[n] |= {l[4], l[5]} & DOORS
                for i in range(k + 1):
                    r = (p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k); o.append((r, a, g.F[g.sect(r)]))
        INTO[n] = {area(*r) for r, a, f in o}
def sees(p, zp, q, zq, op):
    for s, l in g.cross(p, q):
        z = zp + (zq - zp) * s; hi = l[8]
        if {l[4], l[5]} & op: hi = max(g.C[l[4]], g.C[l[5]])
        if l[6] or not l[7] < z < hi: return False
    return True
def look(n, x, y, zq, reach=1024):
    """from leg n: [seen before him (within 45 degrees), the least distance at which it is seen, when], or None"""
    e = None
    for i, (p, a, f) in enumerate(PTS[n]):
        d = math.dist(p, (x, y))
        if d > reach or not sees(p, f + 41, (x, y), zq, OPENS[n]): continue
        t = abs((math.atan2(y - p[1], x - p[0]) - a + math.pi) % (2 * math.pi) - math.pi) if d > 1 else 0
        e = e or [False, 1e9, i]; e[0] = e[0] or t < math.radians(45)
        if d < e[1]: e[1:] = [d, i]
    return e

# --- the monsters: 30.. ambushers (20030: cause, kind, seconds after, near). 11 to 19: a door first taken; 51 to 57, 60: a register signed ----------------------------------
WHO = {11: "RED's company", 12: "BLUE's", 13: "GREEN's", 14: "YELLOW's ambush", 15: "VIOLET's ambush", 16: "PINK's", 18: "TEAL's", 19: "ORANGE's", 51: "register 1's", 52: "register 2's",
       53: "register 3's", 54: "register 4's", 55: "register 5's", 56: "register 6's", 57: "register 7's", 60: "Room 13's"}
def cause_legs(m):
    """the legs on which an ambusher comes on him: the one after its cause; one that holds back till he is near, where he comes back there"""
    c, p = m.cause, m.p
    if c == 51: return (A3,) if p == FORE else (B1,)
    if c == 54: return (P0, P1)                                            # (they wait in the garden till he is in it)
    if c == 55: return (V1,) if p == YARD else (L3,)
    if c == 16: return (P4,) if p == GARDEN else (P4, Q4)                 # (the mancubus stays in the garden)
    return {11: (A2,), 12: (S2,), 13: (E1,), 14: (Y2,), 15: (V2,), 18: (L1,), 19: (Y3,), 52: (F1,), 53: (R2,), 56: (P3,), 57: (Y1,), 60: ()}[c]
CYBER = bool(int(os.environ.get('CYBER', 1)))      # the cyberdemon in the east yard killed (0: left alive, he runs for the turnstile it cannot pass)
RAISE = bool(int(os.environ.get('RAISE', 0)))      # each arch-vile raises a hell knight and three imps before it dies
NEARBY = bool(int(os.environ.get('NEARBY', 0)))    # the garden's company met only as he first sees each within 1024, not all at once as he first stands in it
COME = bool(int(os.environ.get('COME', 0)))        # his first shot in each part of the building brings all who stand there and can walk to him (no line of MAP19 stops sound, its shut steel doors do)
MCACHE = {}
def monsters(sk):
    key = sk, CYBER, RAISE
    if key in MCACHE: return MCACHE[key]
    out = MCACHE[key] = []
    for th in g.TH:
        am = th['type'] == 20030; k = th['arg1'] if am else th['type']
        if k not in HP or not th.get('skill%d' % sk) or k == 16 and not CYBER: continue
        m = w.Mon(); m.k = k; m.x, m.y = th['x'], th['y']; m.p = area(m.x, m.y); m.cause = th['arg0'] if am else 0; m.near = 0; m.after = th.get('arg2', 0) if am else 0
        m.who = WHO[m.cause] if am else m.p
        out.append(m)
        if k == 64 and RAISE:
            for r in (69, 3001, 3001, 3001): q = w.Mon(); q.__dict__.update(m.__dict__); q.k = r; out.append(q)
    return out
WHOLE = {FORE, YARD, POND, TOWER, GARDEN}           # open courts: who stands there is on him as he first stands in it
GROUND = {LOBBY, GALLERY, "the archive's vestibule", READ, CANTEEN, 'the kitchen', LINK, VEST, LANE, 'the first office', 'the second office'}
FIRST_FLOOR = {STAIR, UPPER, DRAW, 'the upper offices', 'the upper store'}
CELLARS = {BASE, 'the stores', 'the boilers', CELLAR}
HIT = {}
def meets(n, m):
    key = n, id(m), COME, NEARBY
    if key not in HIT: HIT[key] = meets_(n, m)
    return HIT[key]
def meets_(n, m):
    """an ambusher at its cause's leg; one that stands where it is first in sight within 1024, or in the one open court with him"""
    if n.startswith('off: '): return m.p == n[5:] and not m.cause
    if m.cause: return n in cause_legs(m)
    if m.p in SECRETS: return False
    if COME:
        for ps, leg in ((GROUND, B1), (FIRST_FLOOR, F1), (CELLARS, S1)):
            if m.p in ps: return n == leg
    if m.p in WHOLE and not (NEARBY and m.p == GARDEN): return m.p in INTO[n]
    key = n, m.x, m.y
    if key not in w.MET: w.MET[key] = bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 40))
    return w.MET[key]
FAR = float(os.environ.get('FAR', 1e9))            # what no leg passes nearer than that, and in sight, is left lying
SEEN = bool(int(os.environ.get('SEEN', 0)))        # what he sees before him through a side room's open doorway he fetches too (0: only where the way goes in)
def things():
    """each pick-up: seen on a leg that goes into its own place (what he sees through glass or a side room's doorway is not on the way)"""
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8: continue
        x, y = th['x'], th['y']; at = area(x, y); v = {}
        if at in OFF: v = {'off: ' + at: ('way', 0, 0)}
        if at not in SECRETS:
            for n in PTS:
                e = look(n, x, y, g.F[g.sect((x, y))] + 8) if at in INTO[n] or SEEN and at in SIDE else None
                if e: v[n] = ('way' if (e[0] or e[1] <= 200) else 'aside', e[2], e[1])
        out.append((ty, x, y, at, v))
    return out
def near(items, far):
    """the same with what no leg of the walk's order passes nearer than `far` left lying"""
    return [t for t in items if t[3] in OFF or min([q[2] for n, q in t[4].items() if n in legs()] or [1e9]) <= far]
w.monsters, w.meets, w.SQN = monsters, meets, None
OFFLEG = {'the kitchen': E1, 'the first office': B1, 'the second office': B1, 'the upper offices': U1, 'the upper store': U1, 'the hall with no size': S3, 'the stores': S1, 'the boilers': S1,
          'the big store': Y3, "the porter's lodge": B1, 'the island': Y3, 'Room 13': L3}
KNOWN = bool(int(os.environ.get('KNOWN', 0)))      # what he once saw before him and left, being full, he fetches when he passes again (0: only when it is before him again)
def sim(o=WALK, aim=1.25, extra=(), more=(), less=None, **k):
    """`more`: the places off the way he goes into too, after the leg from which he first can"""
    own = legs(o); was = w.ITEMS
    for p in more: own.insert(own.index(OFFLEG[p]) + 1, 'off: ' + p)
    if KNOWN:
        w.ITEMS = []
        for *t, v in was:
            v = dict(v); seen = False
            for n in own:
                if n in v and seen: v[n] = ('way',) + v[n][1:]
                seen = seen or n in v and v[n][0] == 'way'
            w.ITEMS.append((*t, v))
    try: return w.sim(aim=aim, own=own, extra=extra, less=less, **k)
    finally: w.ITEMS = was
def edge(lo=.3, hi=4, **k):
    """the worst aim with which he is never short"""
    while hi - lo > .005:
        a = (lo + hi) / 2
        if sim(aim=a, **k)[0] < .5: lo = a
        else: hi = a
    return lo
def worst(**k):
    """the same over the orders: asked of the eight most short at 1, at 1.25 and at 1.6"""
    return min(edge(o=o, **k) for o in {o for a in (1.0, 1.25, 1.6) for z, o in rank(a, **k)[:8]})
s4 = lambda c: '/'.join(str(c[k]) for k in KINDS)
def rank(aim=1.25, **k):
    """[(short, order)], the most short first"""
    return sorted(((sim(o, aim, **k)[0], o) for o in ORDERS), key=lambda t: -t[0])

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    g.load(os.environ.get('TM', 'textmap')); route(); ITEMS = things()
    w.ITEMS = ITEMS = near(ITEMS, FAR) if FAR < 1e8 else ITEMS
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); MORE = OFF if int(os.environ.get('MORE', 0)) else ()
    ST = tuple(map(int, os.environ.get('START', '0,50').split(','))); FIRST = os.environ.get('FIRST', 'full'); MS = monsters(SK)
    print(len(ORDERS), 'orders; first:', FIRST)
    def lie(p):
        c = Counter()
        for ty, x, y, a, v in ITEMS:
            if a == p and (p in OFF or any(v.get(n, 'x')[0] == 'way' for n in legs())):
                if ty in AM: c[AM[ty][0]] += AM[ty][1]
                if ty == 8: c += Counter(sh=4, bu=10, ro=1, ce=20)
        return c
    def dead(ms):
        c = Counter()
        for m in ms:
            if m.k in DR: c[DR[m.k][0]] += DR[m.k][1]
        return c
    met = {id(m) for m in MS if any(meets(n, m) for n in legs()[1:])}
    f = lambda s: f"{s[0]:.0f} {s[1] or ''} ends {s4(s[2])}"
    if what == 'route':
        for n in PTS: print(f'{n:56} {LONG[n]:6.0f} {sorted(INTO[n])}')
        for o in (WALK, ('archive', 'pond') + WALK[2:]): print('in all', o[1], round(sum(LONG[n] for n in legs(o)[1:])))
        print('things in no place:', [(t['type'], t['x'], t['y']) for t in g.TH if area(t['x'], t['y']) == '?'])
    if what == 'table':
        T_ = Counter(); GUNS = (2001, 82, 2002, 2003, 2004, 8); order_ = list(dict.fromkeys(b[0] for b in BOXES))
        for p in [p for p in order_ if p not in OFF] + list(OFF):
            c = lie(p); ms = [m for m in MS if m.p == p and (id(m) in met or p in OFF)]; hp = sum(HP[m.k] for m in ms); d = dead(ms)
            heal = sum({2011: 10, 2012: 25, 2013: 100, 83: 200}.get(t[0], 0) for t in ITEMS if t[3] == p)
            if not (ms or heal or worth(c)): continue
            side = [m for m in ms if id(m) in met] if p in OFF else ms
            print(f"{p:26} lies {s4(c):15} = {worth(c):3.0f} sh, dead {s4(d):10}; health {heal:3}; {len(ms):2} monsters {hp:5} = {hp / 70:3.0f} sh  {[IT[t[0]] for t in ITEMS if t[3] == p and t[0] in GUNS]} {dict(Counter(m.who for m in ms))}"
                  + (f' -- of them met on the way {len(side)}, {sum(HP[m.k] for m in side)}' if p in OFF else ''))
            if p in OFF: ms = side; hp = sum(HP[m.k] for m in ms); d = dead(ms); c = Counter(); heal = 0
            T_ += c + d; T_['asks'] += hp; T_['n'] += len(ms); T_['heal'] += heal
        a = T_['asks']; print('on the way', s4(T_), f"= {worth(T_):.0f} sh; health {T_['heal']}; {T_['n']} monsters {a} = {a / 70:.0f} sh; with the pistol's 500 x{(worth(T_) * 70 + 500) / a:.2f}; shells and bullets alone x{(T_['sh'] * 70 + T_['bu'] * 10 + 500) / a:.2f}; shells, bullets, cells x{(T_['sh'] * 70 + T_['bu'] * 10 + T_['ce'] * 22 + 500) / a:.2f}")
        print('not met on the walk:', dict(Counter(f'{m.who}: {NM[m.k]}' for m in MS if id(m) not in met)))
    if what == 'items':
        own = legs()
        for ty, x, y, at, v in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            if ty in AM or ty == 8: print(at, IT[ty], (x, y), {n: (c, round(d)) for n, (c, i, d) in v.items() if n in own or n.startswith('off')} or 'NOT SEEN FROM THE WAY')
    if what == 'monsters':
        for sk in (1, 2, 3, 4): q = monsters(sk); print('skill', sk, len(q), sum(HP[m.k] for m in q))
        for who in dict.fromkeys(m.who for m in MS):
            q = [m for m in MS if m.who == who]; h = [m for m in q if id(m) in met]
            print(f"{who:26} {len(q):2} {sum(HP[m.k] for m in q):5}; met on the walk {len(h):2} {sum(HP[m.k] for m in h):5}  {dict(Counter(NM[m.k] for m in q))}", dict(Counter(next(n for n in legs()[1:] if meets(n, m)) for m in h)))
    if what == 'walk':
        o = WALK if os.environ.get('ORDER', 'walk') == 'walk' else rank(AIM)[{'worst': 0, 'best': -1}[os.environ['ORDER']]][1]
        print(' > '.join(o)); sim(o, AIM, sk=SK, start=ST, first=FIRST, chat=True, more=MORE)
    if what == 'sim':
        for first in ('full', 'shells'):
            q = [(a, sim(aim=a, first=first, more=MORE), rank(a, first=first, more=MORE)) for a in (1.0, 1.25, 1.6, 2.0)]
            print(f"{first:6}:", ' || '.join(f"{a}: {f(s)} (all orders {k[-1][0]:.0f} to {k[0][0]:.0f})" for a, s, k in q), f'|| never short to {edge(first=first, more=MORE):.2f}, in the worst order {worst(first=first, more=MORE):.2f}', flush=True)
    if what == 'orders':
        for a in (1.25, 1.6, 2.0):
            q = rank(a); print(a, len(q), 'orders, short in', sum(z >= .5 for z, _ in q), ', most and least:')
            for z, o in q[:4] + q[-2:]: print('  ', ' > '.join(o), f(sim(o, a)))
            print('   how many short by how much:', sorted(Counter(round(z) for z, o in q).items()))
            for n, t in [(p, lambda o, p=p: p in o) for p in ('archive', 'lane', 'garden', 'first', 'pond')] + [('VIOLET before ' + p, lambda o, p=p: o.index('VIOLET') < o.index(p)) for p in CHAIN]:
                h = [z for z, o in q if t(o)]; print(f'   {n}: {len(h)} orders, {min(h):.0f} to {max(h):.0f}')
    def row(n, **k):
        rk = {a: rank(a, **k) for a in (1.25, 1.6)}
        print(f"{n:84}", ' | '.join(f"{a}: {sim(aim=a, **k)[0]:.0f} ({rk[a][-1][0]:.0f} to {rk[a][0][0]:.0f})" for a in rk), f"| never short to {edge(**k):.2f} ({worst(**k):.2f})", flush=True)
    if what == 'strict':
        def again(n, **k): w.MET.clear(); row(n, **k)
        def without(n, gone, **k):
            w.ITEMS = [t for t in ITEMS if not gone(t)]; again(f'{n} ({len(ITEMS) - len(w.ITEMS)} left)', **k); w.ITEMS = ITEMS
        again('the way'); far = {d: near(ITEMS, d) for d in (320, 200)}
        for d, q in far.items(): w.ITEMS = q; again(f'what lies over {d} off his way left lying ({len(ITEMS) - len(q)} things)'); w.ITEMS = ITEMS
        COME = True; again('at his first shot in each part of the building all who stand there come'); COME = False
        NEARBY = True; again('the garden\'s company met one by one, as he sees them within 1024'); NEARBY = False
        without('the duty room not gone into (the chaingun, a box of bullets)', lambda t: t[3] == 'the duty room')
        without('the plasma rifle in the cellar not taken', lambda t: t[:3] == OLD_RIFLE)
        without("the strongroom's launcher not taken", lambda t: t[0] == 2003)
        without('neither of the two', lambda t: t[0] == 2003 or t[:3] == OLD_RIFLE)
        without('no cells found but the rifle and the strongroom\'s and the kiosk\'s packs', lambda t: t[0] in (17, 2047) and t[3] not in ('the east strongroom', 'the kiosk'))
        CYBER = False; again('the cyberdemon left alive'); CYBER = True
        RAISE = True; again('each arch-vile raises a hell knight and three imps'); RAISE = False
        KNOWN = True; again('what he saw before him and left, being full, he fetches as he passes again'); KNOWN = False
        SEEN = True; w.ITEMS = things(); again('what he sees through the side rooms\' doorways he fetches'); w.ITEMS = ITEMS; SEEN = False
        again('shells fired first', first='shells')
        COME = RAISE = True; w.ITEMS = far[320]; again('together: over 320 left, all come, the arch-viles raise')
        w.ITEMS = [t for t in far[320] if t[3] != 'the duty room']; again('these, and the duty room not gone into'); w.ITEMS = ITEMS; COME = RAISE = False
    def before(items, names=tuple(BUILT)):
        """the pick-ups as they lay before 2026-12-26: the rifle not there, the backpack in the first office, off the way"""
        gone = [BUILT[n] for n in names]; out = [t for t in items if t[:3] not in gone]
        if len(items) - len(out) != len(gone): raise SystemExit(f'{names}: not where BUILT has them')
        return out + ([(8, 1408, 3600, 'the first office', {'off: the first office': ('way', 0, 0)})] if 'the backpack' in names else [])
    if what == 'built':
        for strict in (False, True):
            COME = RAISE = strict; w.MET.clear(); print('strict: over 320 off his way left, all come, the arch-viles raise' if strict else 'the way')
            for n, names in (('as built', ()), ('without the rifle', ('the rifle',)), ('the backpack still in the office', ('the backpack',)), ('without both, as first counted', tuple(BUILT))):
                q = before(ITEMS, names); w.ITEMS = near(q, 320) if strict else q; row(n); w.ITEMS = ITEMS
        COME = RAISE = False
    if what == 'mend':
        w.ITEMS = ITEMS = before(ITEMS)
        def mend(n, *add, gone=None):
            """add: (leg or legs, kind) laid there; gone: true for what is taken away (or moved)"""
            w.ITEMS = [t for t in ITEMS if not (gone and gone(t))] + [(ty, 0, 0, '', {l: ('way', -1, 0) for l in (ls if isinstance(ls, tuple) else (ls,))}) for ls, ty in add]; o_ = []
            for a in (1.25, 1.6):
                q = rank(a); o_.append(f"{a}: {sim(aim=a)[0]:.0f} ({q[-1][0]:.0f} to {q[0][0]:.0f}; short in {sum(z >= .5 for z, o in q)}; " + ', '.join(f'{b} {max(z for z, o in q if o[1] == b):.0f}' for b in ('garden', 'first', 'pond')) + ')')
            print(f'{n:100}', ' | '.join(o_), f'| never short to {edge():.2f} ({worst():.2f})', flush=True); w.ITEMS = ITEMS
        RIFLE, BOX, PACK, LAUNCHER, BAG = 2004, 2049, 17, 2003, 8; YARDS, GARD = (C2, D2), (P0, P1)      # (the garden's things by its desk, on both ways through it)
        bag = lambda t: t[0] == BAG; rifle = lambda t: t[0] == RIFLE
        for a in os.environ.get('SET', '1').split(','):
            if a == '1':
                mend('as it is'); mend('the backpack moved from the first office to the gallery', (B1, BAG), gone=bag)
                mend('a plasma rifle in the east yard', (YARDS, RIFLE)); mend("the cellar's rifle moved there", (YARDS, RIFLE), gone=rifle)
                mend('a plasma rifle in the east yard, the backpack moved to the gallery', (YARDS, RIFLE), (B1, BAG), gone=bag)
                mend('a launcher in the drawing office, the backpack moved', (U1, LAUNCHER), (B1, BAG), gone=bag)
                mend('a plasma rifle in the east yard, a launcher in the drawing office, the backpack moved', (YARDS, RIFLE), (U1, LAUNCHER), (B1, BAG), gone=bag)
            if a == '2':
                for k, c in ((0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (1, 2), (2, 0), (4, 0)): mend(f"a plasma rifle in the east yard; by the garden's desk {k} boxes of shells, {c} cell packs", (YARDS, RIFLE), *[(GARD, BOX)] * k, *[(GARD, PACK)] * c)
                mend('the same without the rifle, 2 boxes of shells, 1 cell pack', *[(GARD, BOX)] * 2, (GARD, PACK))
            if a == '4':
                for n, more_ in (('over 320 off his way left, all come, the arch-viles raise', None), ('these, and the duty room not gone into', 'the duty room')):
                    COME = RAISE = True; far = near(ITEMS, 320); keep = ITEMS; ITEMS = [t for t in far if t[3] != more_]; print('strict:', n)
                    mend('as it is'); mend('the backpack moved from the first office to the gallery', (B1, BAG), gone=bag); mend('a plasma rifle in the east yard, the backpack moved to the gallery', (YARDS, RIFLE), (B1, BAG), gone=bag)
                    mend("a plasma rifle in the east yard; by the garden's desk 2 boxes of shells, 1 cell packs", (YARDS, RIFLE), *[(GARD, BOX)] * 2, (GARD, PACK))
                    ITEMS = keep; COME = RAISE = False
            if a == '3':
                mend('a plasma rifle in the east yard; a launcher by the garden\'s desk', (YARDS, RIFLE), (GARD, LAUNCHER))
                for k in (1, 2, 3): mend(f"a plasma rifle in the east yard; a launcher and {k} boxes of shells by the garden's desk", (YARDS, RIFLE), (GARD, LAUNCHER), *[(GARD, BOX)] * k)
                mend("a launcher by the garden's desk and nothing else", (GARD, LAUNCHER))
    if what == 'off':
        for p in OFF: print(p, s4(lie(p)), [IT[t[0]] for t in ITEMS if t[3] == p]); row('and ' + p, more=(p,))
        row('and all of them', more=OFF)
    if what == 'places':
        for nm, o in (("the walk's order", WALK), ('the order most short at 1.6', rank(1.6)[0][1])):
            for a in (1.25, 1.6):
                print(nm, a, ' > '.join(o))
                for n, came, cg, ft, G_, h, s in sim(o, a)[3]:
                    if ft: hp = sum(HP[m.k] for m in ft); print(f"   {n:48} in {s4(Counter(came)):15} {'+'.join(sorted(cg)):12} = {worth(Counter({k: q for k, q in came.items() if k in cg})):3.0f} sh he can fire; there {s4(G_):14}; asks {len(ft):2} {hp:5} = {hp * a / 70:3.0f} sh; out {s4(Counter(h)):15} short {s / 70:.0f}")
    if what == 'skills':
        for COME in (False, True):
            for sk in (1, 2, 3, 4): print('all come' if COME else 'the way ', 'skill', sk, {a: (round(sim(aim=a, sk=sk)[0]), round(rank(a, sk=sk)[0][0])) for a in (1.25, 1.6, 2.0)}, '(the walk\'s order, the most of all)', flush=True)
