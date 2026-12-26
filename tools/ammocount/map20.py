"""MAP20's ammunition against its monsters, as MAP24's: python3 map20.py <what>. The reckoning is map22.py's own sim() (weapons count), the
geometry map29.py's, the walking on foot map27.py's, all imported; here are only MAP20's way, its water, its places and its monsters' causes.
  extract <ajar.pk3 or ajar-classic.pk3> <textmap>   TEXTMAP out of the package's maps/MAP20.wad (the classic one has the cistern's wing). The rest reads it from TM=<path>
  route      his way leg by leg, its length on foot and by water (a join that cannot be gone stops it with "no way on foot")
  table      place by place: what lies there, its monsters, what its dead leave
  items      every pick-up of ammunition: which leg passes it, or which place off the way it lies in
  monsters   each company, whether the way meets it and where; the numbers by skill
  walk       the way reckoned leg by leg (ORDER=walk|best|worst, AIM=1.25, MORE=0|1, SKILL=3, START=sh,bu, FIRST=full|shells)
  sim        short by, at 1, 1.25, 1.6, 2: the walk's order and the least and most over all orders; the worst aim never short
  orders     the orders: how many are short, the least and the most, and what the most short have in common
  strict     the strict cases, a row each
  built      the map as it is, and without the two things of 2026-12-26 (BUILT: PLAN.md's mend 1, built), over every order, and the strict case
  mend       the mends proposed, a row each, on the map without the two (BUILT)
  off        what lies off the way, and the shorts with it
             (DOCK=1, HEAR=1, DROWN=1, FAR=320, KNOWN=1, SOULS=1 the same one by one for the other commands)
  places     what he holds coming into each place that asks something
  skills     the same shorts on the other skills
A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, zipfile, struct, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29 as g
import map22 as w
import map27 as r7

w.HP[71] = 400; w.NM[71] = 'pain elemental'; w.IT[2047] = 'cells 20'
from map22 import HP, NM, AM, IT, DR, KINDS, worth
r7.GR = 16                                          # map27.py's search on a grid of 16, he 32 wide as he is: the doorways and the squeezes here are 64 and 48
tight18 = r7.tight; r7.tight = lambda p, r=16: tight18(p, r)

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP20.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

# --- the places (tools/map_highwater.py, "Places") -----------------------------------------------------------------------------------------
YARD, UPPER, HOUSE, TUNNEL, HALL = 'the lower yard', 'the upper yard', 'the filter house', 'the tunnel', 'the machine hall'
DOCK, ALCOVE, CELL, WING, CELLS = 'the coal dock', "the dock's alcove", 'the cell under the deep end', "the cistern's wing", "the cooling hall's cells"
def area(x, y):
    if y < -900: return CELL
    if x < 448 and y < 400: return 'the changing room'
    if x < 1120 and y < 540: return 'the plunge hall'
    if x < 1120: return "the changing room's upper floor"
    if y > 1000 and x < 2368 or y > 780 and x < 2000: return WING
    if x < 1760: return 'the pump corridor'
    if x < 2290: return 'the pump house'
    if x < 3584 and y > 1630: return ALCOVE
    if x < 3584 and y > 1400: return DOCK
    if x < 3560 and -16 < y < 800: return 'the cooling hall'
    if x < 3720 and y < 0: return 'the passage from E2' if y < -410 or x < 3020 or x > 3500 else CELLS
    if x < 4352 and y < 780: return 'the boiler house'
    if x > 6040: return 'the night room'
    if x > 5590: return HALL
    if x > 5184: return TUNNEL
    if y < 780: return HOUSE
    if y < 1856: return YARD
    if y > 2304: return UPPER
    return 'the wheel house' if x > 4300 else 'the lock'
SECRETS = (ALCOVE, CELL)
OFF = (DOCK, ALCOVE, CELL, WING)

# --- his way: map20.zs MODE 1 (Whole), its own points in its order, cut into legs. A leg is one or more paths, each at one state of the water: (points, {basin: its level});
# from point to point the shortest way through the map as built, on foot and by water: he swims at the surface, dives where he likes, climbs out at 24 over it (the level's REACH)
P, C, T, K, L, U, W, F_ = 21, 22, 23, 24, 25, 26, 34, 35
FOUND = {P: 0, C: 96, T: 0, K: 0, L: -96, U: 128, W: -96, F_: 0}
PDOORS = {P: (41,), C: (42, 43, 44), T: (45,), K: (46,), F_: (48,)}                   # the pressure doors each basin holds shut while it stands 16 over their sill
F101, F102, LEDGE, GRN = (768, 40), (992, 472), (1088, 224), (2168, 384)
F111, F112, F113, E2 = (2976, 728), (2400, 40), (2784, 40), (2976, 40)
BOLT, F121, GATE, HUB = (3400, 416), (4192, 728), (3648, 720), (4000, 1780)            # HUB: before the lock's door, where the yard's parts begin and end
F109, F107, F108, F135, F131, F133, SILL = (4456, 1984), (5080, 2016), (4456, 2192), (4184, 2016), (3944, 2016), (4184, 2176), (4032, 2340)
SLUICE, BOLT2, EXIT, NS, NN = (5150, 1312), (5264, 1332), (5990, 1312), (6208, 1200), (6208, 1420)
F161, SQ0, SQ1, F162, BLANK, F163, FCELL, KEY = (4736, 840), (4904, 900), (4904, 740), (4472, 720), (4830, 200), (4560, -88), (4528, 456), (4528, 600)
DRY = {C: -128}; PIPE = {C: 100, T: 228, P: 224}; YDS = dict(PIPE)
A1, A2, A3 = 'the changing room', 'the plunge hall: BLUE into 101', 'the plunge hall: BLUE into 102, up to the ledge'
B1, B2 = 'the pump corridor, the pump house', 'GREEN taken, on to the cooling hall'
C1, C2 = 'the cooling hall, full: GREEN in 111, 112', 'the cooling hall run dry: GREEN in 113, the cells'
D1, D2, D3 = "by E2 to the boiler house, the gangway's bolt", 'back for a leaf, it into 121', 'back to the walkway'
E1, E2_ = "BLUE fetched: the upper floor, 102", 'BLUE fetched and carried to 111'
G1 = 'BLUE in 111, the tank full: the boiler house again'
TK1, LF1 = 'the leaf out of 121, by the catwalk', 'the leaf out of 113, by the gangway'
Y1, YB = 'the lower yard first entered', 'over the yard to the boiler house and back'
LL, UP = 'the wheel house: BLUE in 109', 'the upper yard by the squeeze stair'
K1, K2 = 'the lock: BLUE in 131, 133', 'the leaf up through the lock, into 108'
H1, H2 = 'GREEN fetched, into 161', 'the filter house: key 3'
W1, M1 = 'the other leaf into 107: the wheel turns', 'the sluice, the tunnel, the machine hall'
N1, N2, N3 = 'the leaf out of 107, into the night room', 'the walk back for the other, to 108', 'the leaf from 108 into the night room, out'
LEGS = {
    A1: [([(224, 64), (320, 272), (416, 64)], {})],                       # (he stands facing the shotgun, 240 before him: he fetches it)
    A2: [([(416, 64), (640, 160), F101], {}), ([F101, (736, 200)], {P: 96})],
    A3: [([(736, 200), F102], {P: 96}), ([F102, LEDGE], {P: 224})],
    B1: [([LEDGE, (1328, 224), GRN], {P: 224})], B2: [([GRN, (2320, 704)], {P: 224})],
    C1: [([(2320, 704), F111, F112], {P: 224})], C2: [([F112, F113], {P: 224, C: 0}), ([F113, (2784, 300), (2944, 260)], {P: 224, **DRY})],
    D1: [([(2944, 260), E2, (3300, -448), (3680, -100), (3900, 200), BOLT], {P: 224, **DRY})],
    D2: [([BOLT, (3296, 416), F113, E2, (3300, -448), (4040, 560), F121], {P: 224, **DRY})], D3: [([F121, (4040, 560), BOLT, (3296, 416)], {P: 224, **DRY})],
    E1: [([(3296, 416), F111, (2320, 704), GRN, (1328, 224), (1184, 400), (1000, 720), (832, 680), F102], {P: 224, **DRY})],
    E2_: [([F102, (832, 680), (1000, 720), (1184, 400), (1328, 224), GRN, (2320, 704), F111], {P: 224, **DRY})],
    G1: [([F111, (3296, 416), BOLT, (3700, 416), GATE], PIPE)],
    TK1: [([GATE, (4200, 448), F121, (4200, 448), GATE], PIPE)], LF1: [([GATE, BOLT, (3296, 416), F113, (3296, 416), BOLT, GATE], PIPE)],
    Y1: [([GATE, (3648, 920), HUB], YDS)], YB: [([HUB, (3648, 920), GATE, (3648, 920), HUB], YDS)],
    LL: [([HUB, F109], YDS), ([F109, HUB], {**YDS, L: -4})],
    UP: [([HUB, (3672, 1830), (3672, 2340), (4300, 2600), (4900, 2960), (4300, 2600), (3672, 2340), (3672, 1830), HUB], YDS)],
    K1: [([HUB, F135, F131], {**YDS, L: -4}), ([F131, F133], {**YDS, L: -4, K: 96}), ([F133, SILL], {**YDS, L: -4, K: 184})],
    K2: [([SILL, F135, SILL, F108, (4544, 2340), (3776, 2320), HUB], {**YDS, L: -4, K: 184})],
    H1: [([HUB, (3648, 920), GATE, BOLT, (3296, 416), BOLT, GATE, (3648, 920), F161], YDS)],
    H2: [([F161, SQ0], YDS), ([SQ0, SQ1], YDS, 1), ([SQ1, F162, BLANK, F163], YDS), ([F163, FCELL], {**YDS, F_: -64}), ([FCELL, KEY, (4680, 592), SQ1], {**YDS, F_: -64}), ([SQ1, SQ0], YDS, 1), ([SQ0, HUB], YDS)],
    W1: [([HUB, F107, HUB], {**YDS, L: -4, U: 180})],
    M1: [([HUB, SLUICE, BOLT2, EXIT, SLUICE, HUB], {**YDS, L: -4, U: 180})],
    N1: [([HUB, F107, SLUICE, EXIT, NS], {**YDS, L: -4, U: 180})],
    N2: [([NS, EXIT, SLUICE, (3672, 1830), (3672, 2340), F108], {**YDS, L: -4, U: 180})],
    N3: [([F108, (4544, 2340), (3776, 2320), HUB, SLUICE, EXIT, NN], {**YDS, L: -4, U: 180})],
}
# the parts and what each waits for. Up to the yard gate the level is one line, but for when BLUE is fetched out of 102: as MODE 1 has it (the hall dry, the bolt drawn: `late`), or at once
# from the corridor (`early`). Behind the gate: a leaf before the lock, both leaves, L full and a leaf up before the circle, the wheel before the sluice, key 3 before the exit door
PARTS = {'tank': [TK1], 'leaf': [LF1], 'pool': [LL], 'lock': [K1, K2], 'house': [H1, H2], 'circle': [W1], 'hall': [M1], 'upper': [UP]}
WALK = ('late', 'tank', 'leaf', 'pool', 'lock', 'circle', 'house', 'hall')
def orders():
    out = []
    for own in (('tank', 'leaf', 'pool', 'lock', 'house', 'circle', 'hall'), ('tank', 'leaf', 'pool', 'upper', 'lock', 'house', 'circle', 'hall')):
        for o in itertools.permutations(own):
            i = o.index
            if i('circle') > i('hall') or any(i(a) > i('circle') for a in ('tank', 'leaf', 'pool', 'lock')) or min(i('tank'), i('leaf')) > i('lock') or 'upper' in o and i('upper') > i('lock'): continue
            out += [('late',) + o, ('early',) + o]
    return out
ORDERS = orders()
def legs(o=WALK):
    out = [w.TURN, A1, A2, A3] + ([E0, B1] if o[0] == 'early' else [B1]) + [B2, C1, C2, D1, D2, D3] + ([E1, E2_] if o[0] == 'late' else [E3]) + [G1]
    inside = False
    for p in o[1:]:
        if p in ('tank', 'leaf'): out += ([YB] if inside else []) + PARTS[p]
        else: out += ([] if inside else [Y1]) + PARTS[p]; inside = True
    return out + [N1, N2, N3]
E0, E3 = 'BLUE fetched at once: the upper floor, 102', 'BLUE from the pump house to 111'
LEGS[E0] = [([LEDGE, (1184, 400), (1000, 720), (832, 680), F102, (832, 680), (1000, 720), (1184, 400), (1184, 224)], {P: 224})]
LEGS[E3] = [([(3296, 416), F111, (2320, 704), GRN, (2320, 704), F111], {P: 224, **DRY})]

DOORS = set(); PTS = {}; OPENS = {}; LONG = {}; INTO = {}
def route():
    ids = {}
    for i, s in enumerate(g.SE):
        for t in {s.get('id')} | set(map(int, str(s.get('moreids', '0')).split())): ids.setdefault(t, []).append(i)
    r7.HINGED.clear(); r7.DOORS.clear(); r7.WALLS.clear()
    DOORS.update(i for i in range(len(g.SE)) if g.C[i] <= g.F[i]); r7.DOORS.update(DOORS)
    for i, l in enumerate(g.LN):
        lo = min(g.C[l[4]], g.C[l[5]]) - max(g.F[l[4]], g.F[l[5]]) if l[5] >= 0 else 0
        if l[6] or g.L[i].get('blocking') or (lo < 56 and not ({l[4], l[5]} & DOORS)):
            for gx in range(int(min(l[0], l[2]) // 64) - 1, int(max(l[0], l[2]) // 64) + 2):
                for gy in range(int(min(l[1], l[3]) // 64) - 1, int(max(l[1], l[3]) // 64) + 2): r7.WALLS[gx, gy].append(l)
    dry = list(g.F)
    for n, paths in LEGS.items():
        o = PTS[n] = []; OPENS[n] = set(); LONG[n] = 0
        for ps, wet, *straight in paths:
            level = {**FOUND, **wet}; a = 0; r7.HINGED.clear()
            for b, z in level.items():
                for i in ids[b]: g.F[i] = max(dry[i], z)
            for b, ds in PDOORS.items():
                for t in ds:
                    if level[b] >= {P: 0, C: -128, T: 0, K: 0, F_: -64}[b] + 16: r7.HINGED.update(ids[t])
            if not straight: ps = [q for p, q in zip(ps, ps[1:]) for q in r7.walk(p, q)]
            for p, q in zip(ps, ps[1:]):
                d = math.dist(p, q); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d else a; k = max(1, int(d // 32)); LONG[n] += d
                for s, l in g.cross(p, q): OPENS[n] |= {l[4], l[5]} & DOORS
                for i in range(k + 1):
                    r = (p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k); s = g.sect(r); o.append((r, a, max(dry[s], g.F[s] - 24)))
            g.F[:] = dry
        INTO[n] = {area(*r) for r, a, f in o}
    r7.HINGED.clear()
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

# --- the monsters: 30.. ambushers (20030: cause, kind, seconds after, near; causes 60 and 61: basin * 1024 + height + 512, over and under) -------
FLOOD = {P: A3, C: C2, T: G1, K: K1, F_: H2}        # which leg first brings each basin to its ambush's height (W and the dock's cut: none on the way)
WHO = {P: "the plunge's cacodemons", C: "the walkway's second lot", T: "the float's company", K: "the lock's", F_: "the tank's two", W: "the intake's two", 33: "the cut's"}
SOULS = bool(int(os.environ.get('SOULS', 0)))      # the pain elemental spits three lost souls before it dies
DOCKED = bool(int(os.environ.get('DOCK', 0)))      # the quay's few come out to him through the gateway as he first stands in the yard
HEAR = bool(int(os.environ.get('HEAR', 0)))        # his first shot in the pump corridor wakes the upper floor: its company comes there
DROWN = bool(int(os.environ.get('DROWN', 0)))      # the cells' company drowned (BLUE in 111), not shot
MCACHE = {}
def monsters(sk):
    key = sk, SOULS
    if key in MCACHE: return MCACHE[key]
    out = MCACHE[key] = []
    for th in g.TH:
        am = th['type'] == 20030; k = th['arg1'] if am else th['type']
        if k not in HP or not th.get('skill%d' % sk): continue
        m = w.Mon(); m.k = k; m.x, m.y = th['x'], th['y']; m.p = area(m.x, m.y); m.cause = th['arg0'] if am else 0; m.basin = th['arg4'] // 1024 if m.cause in (60, 61) else 0
        m.near = th.get('arg0', 0) if k == 20005 else 0; m.after = th.get('arg2', 0) if am else 0
        m.who = WHO[m.basin] if m.basin else m.p if not am else "GREEN's company" if m.cause == 13 and m.p != WING else WING if m.cause == 13 else 'the walk back'
        out.append(m)
        if k == 71 and SOULS:
            for _ in range(3): q = w.Mon(); q.__dict__.update(m.__dict__); q.k = 3006; out.append(q)
    return out
WHOLE = {YARD, UPPER, HOUSE, TUNNEL, HALL}          # one open room each: who stands there is on him as he first stands in it; from outside they do not see him
def meets(n, m):
    """an ambusher at its cause's leg; one that stands where it is first in sight within 1024, or in the one open room with him; a lodger as he comes within its waking distance"""
    if n.startswith('off: '): return m.p == n[5:] and (not m.basin or n[5:] == DOCK)
    if m.basin: return FLOOD.get(m.basin) == n
    if m.p == DOCK and DOCKED: return n == Y1
    if m.p in OFF: return False
    if m.cause: return n == (B2 if m.cause == 13 else N2)
    if m.p == CELLS: return n == C2 and not DROWN
    if HEAR and m.p == "the changing room's upper floor": return n in (B1, E0)
    if m.p in WHOLE and m.k != 20005: return m.p in INTO[n]
    key = n, m.x, m.y
    if key not in w.MET:
        w.MET[key] = any(math.dist(p, (m.x, m.y)) < m.near for p, a, f in PTS[n]) if m.near else bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 40))
    return w.MET[key]
FAR = float(os.environ.get('FAR', 1e9))            # what no leg passes nearer than that, and in sight, is left lying
def things():
    """each pick-up: seen on a leg that goes into its own place (what he sees through the house's window or the gateway he cannot take from there)"""
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8: continue
        x, y = th['x'], th['y']; at = area(x, y); v = {}
        if at in OFF: v = {'off: ' + at: ('way', 0, 0)}
        else:
            for n in PTS:
                e = look(n, x, y, g.F[g.sect((x, y))] + 8) if at in INTO[n] else None
                if e: v[n] = ('way' if (e[0] or e[1] <= 200) else 'aside', e[2], e[1])
        out.append((ty, x, y, at, v))
    return out
def near(items, far):
    """the same with what no leg of the walk's order passes nearer than `far` left lying"""
    return [t for t in items if t[3] in OFF or min([q[2] for n, q in t[4].items() if n in legs()] or [1e9]) <= far]
w.monsters, w.meets, w.SQN = monsters, meets, None
OFFLEG = {DOCK: LL, ALCOVE: LL, CELL: E2_, WING: B2}
BUILT = {'the rifle': (2004, 2336, 680), 'the box': (2049, 2336, 728)}         # on the walkway's west end (task map20-pistol-mend)
PUMPBOX = (2049, 1904, 504)                        # in the pump house, by the way in from the corridor: off the screen on MODE 1's line (65 degrees aside, then 273 off)
KNOWN = bool(int(os.environ.get('KNOWN', 0)))      # what he once saw before him and left, being full, he fetches when he passes again (0: only when it is before him again)
def sim(o=WALK, aim=1.25, extra=(), more=(), less=None, own=None, **k):
    """`more`: the places off the way he goes into too, after the leg from which he first can"""
    own = own or legs(o); was = w.ITEMS
    for p in more: own.insert(own.index(OFFLEG[p] if OFFLEG[p] in own else E3) + 1, 'off: ' + p)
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
s4 = lambda c: '/'.join(str(c[k]) for k in KINDS)
def rank(aim=1.25, **k):
    """[(short, order)], the most short first"""
    return sorted(((sim(o, aim, **k)[0], o) for o in ORDERS), key=lambda t: -t[0])

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    g.load(os.environ.get('TM', 'textmap')); route(); ITEMS = things()
    w.ITEMS = ITEMS = near(ITEMS, FAR) if FAR < 1e8 else ITEMS
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); PLACES_OFF = [p for p in OFF if any(t[3] == p for t in ITEMS)]
    MORE = PLACES_OFF if int(os.environ.get('MORE', 0)) else ()
    ST = tuple(map(int, os.environ.get('START', '0,50').split(','))); FIRST = os.environ.get('FIRST', 'full'); MS = monsters(SK)
    print(len(ORDERS), 'orders; first:', FIRST, '; the wing of the classic package', 'in it' if WING in PLACES_OFF else 'not in it')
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
        print('in all', round(sum(LONG[n] for n in legs()[1:])))
    if what == 'table':
        T_ = Counter(); GUNS = (2001, 82, 2002, 2003, 2004, 8); order_ = list(dict.fromkeys([t[3] for t in ITEMS] + [m.p for m in MS]))
        for p in [p for p in order_ if p not in OFF] + PLACES_OFF:
            c = lie(p); ms = [m for m in MS if m.p == p and (id(m) in met or p in OFF)]; hp = sum(HP[m.k] for m in ms); d = dead(ms)
            heal = sum({2011: 10, 2012: 25, 2013: 100, 83: 200}.get(t[0], 0) for t in ITEMS if t[3] == p)
            print(f"{p:34} lies {s4(c):15} = {worth(c):3.0f} sh, dead {s4(d):10}; health {heal:3}; {len(ms):2} monsters {hp:5} = {hp / 70:3.0f} sh  {[IT[t[0]] for t in ITEMS if t[3] == p and t[0] in GUNS]} {dict(Counter(m.who for m in ms))}")
            if p not in OFF: T_ += c + d; T_['asks'] += hp; T_['n'] += len(ms); T_['heal'] += heal
        a = T_['asks']; print('on the way', s4(T_), f"= {worth(T_):.0f} sh; health {T_['heal']}; {T_['n']} monsters {a} = {a / 70:.0f} sh; with the pistol's 500 x{(worth(T_) * 70 + 500) / a:.2f}; shells and bullets alone x{(T_['sh'] * 70 + T_['bu'] * 10 + 500) / a:.2f}; shells, bullets, cells x{(T_['sh'] * 70 + T_['bu'] * 10 + T_['ce'] * 22 + 500) / a:.2f}")
        print('not met on the walk:', [(NM[m.k], m.who, m.x, m.y) for m in MS if id(m) not in met])
    if what == 'items':
        own = legs()
        for ty, x, y, at, v in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            if ty in AM or ty == 8: print(at, IT[ty], (x, y), {n: (c, round(d)) for n, (c, i, d) in v.items() if n in own or n.startswith('off')} or 'NOT SEEN FROM THE WAY')
    if what == 'monsters':
        for sk in (1, 2, 3, 4): q = monsters(sk); print('skill', sk, len(q), sum(HP[m.k] for m in q))
        for who in dict.fromkeys(m.who for m in MS):
            q = [m for m in MS if m.who == who]; h = [m for m in q if id(m) in met]
            print(f"{who:32} {len(q):2} {sum(HP[m.k] for m in q):5}; met on the walk {len(h):2} {sum(HP[m.k] for m in h):5}  {dict(Counter(NM[m.k] for m in q))}", dict(Counter(next(n for n in legs()[1:] if meets(n, m)) for m in h)))
    if what == 'walk':
        o = WALK if os.environ.get('ORDER', 'walk') == 'walk' else rank(AIM)[{'worst': 0, 'best': -1}[os.environ['ORDER']]][1]
        print(' > '.join(o)); sim(o, AIM, sk=SK, start=ST, first=FIRST, chat=True, more=MORE)
    if what == 'sim':
        for first in ('full', 'shells'):
            q = [(a, sim(aim=a, first=first, more=MORE), rank(a, first=first, more=MORE)) for a in (1.0, 1.25, 1.6, 2.0)]
            print(f"{first:6}:", ' || '.join(f"{a}: {f(s)} (all orders {k[-1][0]:.0f} to {k[0][0]:.0f})" for a, s, k in q), f'|| never short to {edge(first=first, more=MORE):.2f}, in the worst order {min(edge(o=o, first=first, more=MORE) for z, o in q[2][2][:12]):.2f}', flush=True)
    if what == 'orders':
        for a in (1.25, 1.6, 2.0):
            q = rank(a); print(a, len(q), 'orders, short in', sum(z >= .5 for z, _ in q), ', most and least:')
            for z, o in q[:4] + q[-2:]: print('  ', ' > '.join(o), f(sim(o, a)))
            print('   how many short by how much:', sorted(Counter(round(z) for z, o in q).items()))
            for n, t in (('the launcher fetched before the yard', lambda o: o[1] == 'tank' or o[1:3] == ('leaf', 'tank')), ('after the yard, before the lock', lambda o: not (o[1] == 'tank' or o[1:3] == ('leaf', 'tank')) and o.index('tank') < o.index('lock')),
                         ('after the lock', lambda o: o.index('tank') > o.index('lock'))): h = [z for z, o in q if t(o)]; print(f'   {n}: {len(h)} orders, {min(h):.0f} to {max(h):.0f}')
            for p in ('early', 'upper'): h = [z for z, o in q if p in o]; print(f'   with {p}: {min(h):.0f} to {max(h):.0f}; without: {min(z for z, o in q if p not in o):.0f} to {max(z for z, o in q if p not in o):.0f}')
            for p in ('tank', 'leaf', 'pool', 'lock', 'house'): h = [z for z, o in q if o[1] == p or o[1:3] in (('upper', p),)]; print(f'   {p} first behind the gate: {min(h):.0f} to {max(h):.0f}') if h else None
    def row(n, **k):
        rk = {a: rank(a, **k) for a in (1.25, 1.6)}
        print(f"{n:84}", ' | '.join(f"{a}: {sim(aim=a, **k)[0]:.0f} ({rk[a][-1][0]:.0f} to {rk[a][0][0]:.0f})" for a in rk), f"| never short to {edge(**k):.2f} ({min(edge(o=o, **k) for z, o in rk[1.6][:6]):.2f})", flush=True)
    if what == 'strict':
        again = row
        def without(n, gone, **k):
            w.ITEMS = [t for t in ITEMS if not gone(t)]; again(f'{n} ({len(ITEMS) - len(w.ITEMS)} left)', **k); w.ITEMS = ITEMS
        again('the way'); far = {d: near(ITEMS, d) for d in (320, 200)}
        for d, q in far.items(): w.ITEMS = q; again(f'what lies over {d} off his way left lying ({len(ITEMS) - len(q)} things)'); w.ITEMS = ITEMS
        w.ITEMS = [(*t[:4], {**t[4], B1: ('way', 0, 0)}) if t[:3] == PUMPBOX else t for t in ITEMS]; again("the pump house's third box of shells taken in its fight (273 off his line)"); w.ITEMS = ITEMS
        without('the backpack in the pump house overlooked', lambda t: t[0] == 8 and t[3] == 'the pump house')
        without('the rocket launcher not taken', lambda t: t[0] == 2003)
        without('the plasma rifle not taken', lambda t: t[0] == 2004)
        without('neither of the two', lambda t: t[0] in (2003, 2004))
        without('the chaingun not taken from the ledge', lambda t: t[0] == 2002)
        without("the upper floor's two boxes of shells left", lambda t: t[0] == 2049 and t[3] == "the changing room's upper floor")
        HEAR = True; again('the upper floor\'s company comes into the corridor at his first shot'); HEAR = False
        DOCKED = True; again("the quay's few come out at him in the lower yard, its boxes left"); DOCKED = False
        SOULS = True; again('the pain elemental spits three souls'); SOULS = False
        DROWN = True; again("the cells' company drowned, not shot"); DROWN = False
        KNOWN = True; again('what he saw before him and left, being full, he fetches as he passes again'); KNOWN = False
        again('shells fired first', first='shells')
        HEAR = DOCKED = SOULS = True; w.ITEMS = [t for t in far[320] if not (t[0] == 8 and t[3] == 'the pump house')]
        again('together: over 320 left, no backpack, the three who come'); w.ITEMS = ITEMS; HEAR = DOCKED = SOULS = False
    without_ = lambda *names: [t for t in ITEMS if t[:3] not in [BUILT[k] for k in names]]
    if what == 'built':
        assert all(any(t[:3] == b for t in ITEMS) for b in BUILT.values()), 'the two things are not in this TEXTMAP'
        for n, gone in (('as built', ()), ('without the box', ('the box',)), ('without both, as first counted', tuple(BUILT))): w.ITEMS = without_(*gone); row(n)
        HEAR = DOCKED = SOULS = True
        for n, gone in (('as built', ()), ('without both', tuple(BUILT))): w.ITEMS = near(without_(*gone), 320); row('strict (over 320 left, the three who come): ' + n)
        w.ITEMS = ITEMS; HEAR = DOCKED = SOULS = False
    if what == 'mend':
        w.ITEMS = ITEMS = without_(*BUILT)                      # (the map as it was counted first)
        launcher = lambda t: t[0] == 2003
        for n, add, gone in (
                ('as it is', (), None), ("the pump house's third box of shells moved onto his line", ((B1, 2049),), lambda t: t[:3] == PUMPBOX),
                ("a box of shells on the walkway, where he comes into the cooling hall", ((C1, 2049),), None), ('two boxes of shells there', ((C1, 2049),) * 2, None),
                ("the launcher moved from the catwalk to the boiler house's floor", ((D1, 2003),), launcher),
                ('a box of shells on the walkway, the launcher moved to the floor', ((C1, 2049), (D1, 2003)), launcher),
                ('the launcher moved to the walkway', ((C1, 2003),), launcher), ('the launcher moved to the walkway, a box of shells there', ((C1, 2003), (C1, 2049)), launcher),
                ('a plasma rifle on the walkway', ((C1, 2004),), None), ('a plasma rifle and a box of shells there', ((C1, 2004), (C1, 2049)), None),
                ('a plasma rifle there, the launcher moved to the floor', ((C1, 2004), (D1, 2003)), launcher),
                ('a plasma rifle and a cell pack there', ((C1, 2004), (C1, 17)), None),
                ("the upper yard's rifle moved there", ((C1, 2004),), lambda t: t[0] == 2004), ("the upper yard's rifle moved there, a box of shells", ((C1, 2004), (C1, 2049)), lambda t: t[0] == 2004)):
            w.ITEMS = [t for t in ITEMS if not (gone and gone(t))]; row(n, extra=add); w.ITEMS = ITEMS
        far = near(ITEMS, 320); HEAR = DOCKED = SOULS = True
        for n, add in (('as it is', ()), ('a plasma rifle on the walkway', ((C1, 2004),)), ('a plasma rifle and a box of shells there', ((C1, 2004), (C1, 2049))), ('the launcher moved there, a box of shells', ((C1, 2003), (C1, 2049))),
                       ("a box of shells there, the launcher moved to the boiler house's floor", ((C1, 2049), (D1, 2003)))):
            w.ITEMS = [t for t in far if not (t[0] == 2003 and 'launcher' in n)]; row('strict (over 320 left, the three who come): ' + n, extra=add)
        w.ITEMS = ITEMS; HEAR = DOCKED = SOULS = False
    if what == 'off':
        for p in PLACES_OFF: print(p, s4(lie(p)), [IT[t[0]] for t in ITEMS if t[3] == p]); row('and ' + p, more=(p,))
        row('and all of them', more=PLACES_OFF)
    if what == 'places':
        for nm, o in (("the walk's order", WALK), ('the order most short at 1.6', rank(1.6)[0][1])):
            for a in (1.25, 1.6):
                print(nm, a, ' > '.join(o))
                for n, came, cg, ft, G_, h, s in sim(o, a)[3]:
                    if ft: hp = sum(HP[m.k] for m in ft); print(f"   {n:52} in {s4(Counter(came)):15} {'+'.join(sorted(cg)):12} = {worth(Counter({k: q for k, q in came.items() if k in cg})):3.0f} sh he can fire; there {s4(G_):14}; asks {len(ft):2} {hp:5} = {hp * a / 70:3.0f} sh; out {s4(Counter(h)):15} short {s / 70:.0f}")
    if what == 'skills':
        for sk in (1, 2, 3, 4): print('skill', sk, {a: (round(sim(aim=a, sk=sk)[0]), round(rank(a, sk=sk)[0][0])) for a in (1.25, 1.6, 2.0)}, '(the walk\'s order, the most of all)', flush=True)
