"""MAP25's ammunition against its monsters, as MAP19's: python3 map25.py <what>. The reckoning is map22.py's own sim() (weapons count), the
geometry map29.py's, both imported; the points and the ways between them are read out of the fought walk's own list (src/zscript/fought25.zs FO_POINTS,
FO_WAYS: FO=<path> for another), so each leg here is ground the walk has walked. Here are only MAP25's legs, its places and its monsters' causes.
  extract <ajar-classic.pk3> <textmap>   TEXTMAP out of the package's maps/MAP25.wad (the classic one: Entryway is in it). The rest reads it from TM=<path>
  route      his way leg by leg, its length
  table      place by place: what lies there, its monsters, what its dead leave
  items      every pick-up of ammunition: which leg passes it, or that the way does not go into its place
  monsters   each company, whether the way meets it and where; the numbers by skill
  walk       the way reckoned leg by leg (ORDER=walk|best|worst, AIM=1.25, MORE=0|1, SKILL=3, START=sh,bu, FIRST=full|shells)
  sim        short by, at 1, 1.25, 1.6, 2: the walk's order and the least and most over all orders; the worst aim never short
  orders     every order: how many are short, the least and the most
  needs      are the orders really open, and is each region Doom's when the count says so? each order played on the door model (tools/puzzle25.py)
  strict     the strict cases, a row each
  off        what lies off the way, and the shorts with it
             (COME=1, STEP=1, FAR=320, KNOWN=1: the same one by one for the other commands)
  places     what he holds coming into each leg that asks something
  skills     the same shorts on the other skills
The three times. NOW a region's tenants (tid 950) and its supplies are there only while the region is Doom's: while a chain of doors that stand open THEN joins it
to the source (leak.zs). So each leg has the doors THEN as his work has left them (DU1 and FW3 shut from the yellow card's part on, RED in 115 from the red skull's),
and W3's company is met only by an order that passes it before those are shut. THEN there is no monster and nothing to shoot with (the theatre's cloakroom, off the
way, has a backpack). AFTER nothing depends on the leak: all of it is there from the start.
What follows him. Since the pocket was taken out what is awake AFTER comes through the clocked door in the machine behind him and is fought THEN. It is counted
once, where he first meets it: as the way goes (COME=0), an AFTER monster at the leg that first has it in sight within 1024, wherever it is then killed; and
hardest (COME=1), all who stand in the spine AFTER on him at the vestibule's steps, before he goes back THEN and so before he has had anything of what
lies in the spine AFTER (NOW the same: all who stand in the spine at his first leg in it). THEN itself adds neither a monster nor a shell.
A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, re, zipfile, struct, itertools, heapq
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import map29 as g
import map22 as w

O = 6144                                          # THEN is NOW + (6144, 0), AFTER NOW - (6144, 0); the theatre THEN lies by itself at x over 9000
w.HP[71] = 400; w.NM[71] = 'pain elemental'; w.IT[2047] = 'cells 20'
from map22 import HP, NM, AM, IT, DR, KINDS, worth
NOW, THEN, AFTER = 'NOW', 'THEN', 'AFTER'

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP25.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

# --- the places: NOW's x and y, the first that holds the point (tools/map_opendoor.py) ---------------------------------------------------------
BOX = [(-160, -3488, -32, -2988, 'U1'), (-160, -2988, -32, -2496, 'U2'), (-160, -2496, -32, -2004, 'U3'), (-160, -2004, -32, -1376, 'U4'),
       (-512, -3400, -160, -2988, 'U1'), (-512, -2988, -160, -2496, 'U2'), (-512, -2496, -160, -2004, 'U3'), (-512, -2004, -160, -1500, 'U4'),
       (-1840, -7472, -552, -6664, 'the hall'), (-552, -7472, -144, -6640, 'the lodge'), (-2128, -6432, -1272, -5728, 'the dispensary'), (-1128, -6304, -384, -5728, 'the specimen room'),
       (-1040, -5296, -128, -4344, "the strongroom's wing"), (-160, -4200, 736, -3424, 'the stair wing'), (2256, -3900, 2600, -2900, 'the duct'), (1272, -4752, 2256, -3808, 'the reading rooms'),
       (1272, -3712, 2192, -3168, 'the laboratories'), (1272, -2360, 2256, -1528, 'the canteen'), (284, -840, 1036, 236, 'the stores'), (-160, -1376, 688, -984, 'the north stair'), (-16, -1792, 688, -984, 'the north stair'),
       (-1680, -6664, -784, -5496, 'A'), (-1680, -5496, -784, -4200, 'B'), (-1128, -4400, -184, -3840, 'C'), (-184, -4700, 1264, -4200, 'D'), (1128, -4200, 1640, -2520, 'E'), (1128, -2520, 1640, -840, 'F'),
       (-160, -984, 1136, -840, 'G'), (-16, -840, 256, -480, 'G'), (-512, -840, 256, 328, 'H'), (-160, 328, -32, 704, 'the vestibule'), (1700, 1600, 2000, 1900, 'the post'), (400, 1376, 2000, 2200, 'the machine hall'), (160, 1696, 640, 2304, 'the passage'), (-1300, 200, 1300, 1696, 'Entryway')]
def when(x): return 'THEATRE' if x > 9000 else THEN if x > 3500 else AFTER if x < -3500 else NOW
def area(x, y):
    t = when(x); x -= {THEN: O, AFTER: -O}.get(t, 0)
    return next((n for a, b, c, d, n in BOX if a <= x <= c and b <= y <= d), 'elsewhere') + ' ' + t if t != 'THEATRE' else 'the theatre THEN'
SPINE = 'ABCDEFGH'
# the places the way never goes into: NOW the three rooms of the spine's far side, the duct between two of them, the lodge, the hall's own company (never Doom's); AFTER every wing and
# the ruined post east of the machine hall (its doorway stands open, the way turns west)
SECRETS = tuple(f'{n} NOW' for n in ('the reading rooms', 'the laboratories', 'the canteen')) + tuple(
    f'{n} AFTER' for n in ('the dispensary', "the strongroom's wing", 'the stair wing', 'the reading rooms', 'the laboratories', 'the canteen', 'the stores', 'the north stair', 'the post'))

# --- the points and the ways of the fought walk -------------------------------------------------------------------------------------------------
P = {}; W = []
def graph():
    t = open(os.environ.get('FO', os.path.join(HERE, '../../src/zscript/fought25.zs'))).read()
    rows = lambda name: [r.split() for r in re.findall(r'"([^"]+)"', re.search(name + r'\[\] = \{(.*?)\};', t, re.S)[1])]
    for n, x, y, ts in rows('FO_POINTS'):
        for k in ts: P[f'{k}.{n}'] = (float(x) + {'t': O, 'a': -O}.get(k, 0), float(y))
    for a, b, kind, ts in rows('FO_WAYS'):
        for k in ([''] if ts == '-' else [c + '.' for c in ts]): W.append((k + a, k + b, kind))
def path(a, b, jumps):
    """the shortest way from point to point; a way through a frame only when it is in `jumps`"""
    out = {}
    for p, q, kind in W:
        if kind[0] == 'c' and (p, q) not in jumps: continue
        d = 100 if kind[0] == 'c' else math.dist(P[p], P[q]); out.setdefault(p, []).append((q, d + (3000 if q == 'n.u1' else 0)))
        if kind[0] in '.des': out.setdefault(q, []).append((p, d + (3000 if p == 'n.u1' else 0)))
    heap = [(0, a, (a,))]; done = set()
    while heap:
        d, u, way = heapq.heappop(heap)
        if u == b: return way
        if u in done: continue
        done.add(u)
        for v, l in out.get(u, ()):
            if v not in done: heapq.heappush(heap, (d + l, v, way + (v,)))
    raise SystemExit(f'no way from {a} to {b}')
F101 = [('n.f101', 't.f101'), ('t.f101', 'n.f101')]; F115 = [('n.hR', 'n.e1'), ('n.f115', 'n.hR')]; F170 = [('t.mf', 'a.mf'), ('a.mf', 't.mf')]
THEATRE = [('t.pA', 'x.bo'), ('x.f145', 'x.go'), ('x.pB', 't.gt')]

# --- his way: map25.zs MODE 1's stages, cut into legs: (its points in order, the frames that lead). Every part before the machine begins and ends in the hall NOW
H = 'n.h0'
S, T1 = 'the hall NOW: the clocked door into 101', 'the white corridor THEN, to H and back'
R1A, R1B, R1C = 'A NOW, the dispensary: the blue card', 'B and C NOW, the strongroom: RED', 'home from the strongroom'
YA, YB, YC, YD = 'THEN: DU1 and FW3 shut', "the spine NOW, W3's stair", 'U1 to U3: the yellow card', 'U4, down the north stair'
YE, YF = 'G and F NOW, home from the north stair', 'E to A NOW, home from the north stair'
R2A, R2B, R2H, R2C, R2D = 'THEN: RED into 115', 'A to E NOW, on the way to H', 'F to H NOW', 'the specimen room: the red skull', 'home from H'
TH = "the theatre THEN: the machine's second key"
KA, KC, KB = 'A to E NOW, on the way to the stores', "F and G NOW, the stores: the machine's first key", 'home from the stores'
E = 'THEN: the clocked door to the machine'
A1, A2, A3, A4 = 'the machine hall AFTER', 'the neck and Entryway AFTER', "the vestibule's steps AFTER: the horde seen", 'back to the machine, THEN: seventeen doors shut'
SOUTH = [f'{c} AFTER, southwards' for c in SPINE[::-1]]; HB, HC = 'the hall AFTER: BLUE', "home AFTER with BLUE: A to D"
N1, N2 = 'E to H AFTER with BLUE', 'the vestibule, Entryway, the night room, out'
LEGS = {
    S: ([H, 'n.clk', 'n.f101'], F101), T1: (['n.f101', 't.f101', 't.H2', 't.f101', H], F101),
    R1A: ([H, 'n.blue'], []), R1B: (['n.blue', 'n.red'], []), R1C: (['n.red', H], []),
    YA: ([H, 't.z81', 't.z73', H], F101), YB: ([H, 'n.wh'], []), YC: (['n.wh', 'n.yel'], []), YD: (['n.yel', 'n.n2'], []), YE: (['n.n2', 'n.F0'], []), YF: (['n.F0', H], []),
    R2A: ([H, 't.f115', H], F101), R2B: ([H, 'n.E1'], []), R2H: (['n.E1', 'n.hR'], []), R2C: (['n.hR', 'n.e1', 'n.skull'], F115), R2D: (['n.skull', 'n.f115', 'n.hR', H], F115),
    TH: ([H, 't.l0', 't.pA', 'x.bo', 'x.hk', 'x.ye', 'x.f145', 'x.go', 'x.pB', 't.gt', 't.l0', H], F101 + THEATRE), KA: ([H, 'n.E1'], []), KC: (['n.E1', 'n.key'], []), KB: (['n.key', H], []),
    E: ([H, 'n.f101', 't.f101', 't.desk', 't.mf'], F101), A1: (['t.mf', 'a.mf', 'a.p0'], F170), A2: (['a.p0', 'a.nk', 'a.sh'], []), A3: (['a.sh', 'a.V1'], []),
    A4: (['a.V1', 'a.mf', 't.mf', 't.z88', 't.z77', 't.z78', 't.z76', 't.z75', 't.z74', 't.z72', 't.z71', 't.z62', 't.z63', 't.z64', 't.z65', 't.z66', 't.z67', 't.z68', 't.mf', 'a.mf'], F170),
    SOUTH[0]: (['a.mf', 'a.H0'], []), **{SOUTH[i]: ([f'a.{a}', f'a.{b}'], []) for i, a, b in ((1, 'H0', 'G0'), (2, 'G0', 'F0'), (3, 'F0', 'E0'), (4, 'E0', 'D0'), (5, 'D0', 'C0'), (6, 'C0', 'B0'), (7, 'B0', 'A0'))},
    HB: (['a.A0', 'a.bl'], []), HC: (['a.bl', 'a.D2'], []), N1: (['a.D2', 'a.V0'], []), N2: (['a.V0', 'a.f177'], []) }
# the parts and what each waits for (`needs` plays every order on the door model): RED before the red skull, the red skull before the stores' closet; the yellow card and the theatre's key whenever he likes
PARTS = {'RED': [R1A, R1B, R1C], 'yellow card': [YA, YB, YC, YD, YE, YF], 'red skull': [R2A, R2B, R2H, R2C, R2D], 'theatre': [TH], 'first key': [KA, KC, KB]}
WALK = ('RED', 'yellow card', 'red skull', 'theatre', 'first key')
WAITS = (('RED', 'red skull'), ('red skull', 'first key'))
ORDERS = [o for o in itertools.permutations(WALK) if all(o.index(a) < o.index(b) for a, b in WAITS)]
def legs(o=WALK):
    """the legs of an order, each with the state of the doors THEN it is walked in (behind a '|': Y from YB on, R from R2B on, X the seventeen shut)"""
    out = [w.TURN]; st = ''
    for n in [S, T1] + [l for p in o for l in PARTS[p]] + [E, A1, A2, A3, A4] + SOUTH + [HB, HC, N1, N2]:
        if n == YB: st += 'Y'
        if n == R2B: st += 'R'
        if n == SOUTH[0]: st = 'X'
        out.append(n + '|' + ''.join(sorted(st)))
    return out
name = lambda n: n.split('|')[0]
ALL17 = {62, 63, 64, 65, 66, 67, 68, 71, 72, 73, 74, 75, 76, 77, 78, 88}
def shut(st): return {61} | ({73, 81} if 'Y' in st or 'X' in st else set()) | (ALL17 if 'X' in st else set())
JOIN = {61: ('the hall', 'A'), **{62 + i: (SPINE[i], SPINE[i + 1]) for i in range(7)}, 69: ('H', 'source'), 71: ('A', 'the dispensary'), 72: ('C', "the strongroom's wing"), 73: ('D', 'the stair wing'), 74: ('D', 'the reading rooms'),
        75: ('E', 'the laboratories'), 76: ('F', 'the canteen'), 77: ('G', 'the stores'), 78: ('G', 'the north stair'), 81: ('the stair wing', 'U1'), 82: ('U1', 'U2'), 83: ('U2', 'U3'), 84: ('U3', 'U4'), 85: ('the north stair', 'U4'),
        86: ('the reading rooms', 'the duct'), 87: ('the duct', 'the canteen')}
def doom(st):
    """the regions NOW that are Doom's with the doors so"""
    t = {'source'}; s = shut(st); e = [ab for k, ab in JOIN.items() if k not in s] + ([('H', 'the specimen room')] if 'R' in st else [])
    while True:
        n = {x for a, b in e if (a in t) != (b in t) for x in (a, b)} - t
        if not n: return t
        t |= n
DOOM = {st: doom(st) for st in ('', 'R', 'Y', 'RY', 'X')}
def there(th, at, st): return th.get('id') != 950 or at.rsplit(' ', 1)[0] in DOOM[st] or at.startswith(('the vestibule', 'Entryway', 'the passage', 'the machine hall'))

DOORS = set(); LEAF = {}; PTS = {}; OPENS = {}; LONG = {}; INTO = {}
def route():
    graph()
    for i, s in enumerate(g.SE):
        if s.get('user_fire'): LEAF[i] = s['user_fire']
        elif g.C[i] <= g.F[i]: DOORS.add(i)
    done = {}
    for n in dict.fromkeys(l for o in ORDERS for l in legs(o)[1:]):
        k, st = n.split('|')
        if k not in done:
            pts, jumps = LEGS[k]; o = []; L = 0; op = set(); way = [pts[0]]
            for a, b in zip(pts, pts[1:]): way += path(a, b, jumps)[1:]
            for a, b in zip(way, way[1:]):
                p, q = P[a], P[b]
                if (a, b) in jumps: continue
                d = math.dist(p, q); an = math.atan2(q[1] - p[1], q[0] - p[0]); L += d; m = max(1, int(d // 32))
                for s, l in g.cross(p, q):
                    if l[6]: raise SystemExit(f'{k}: a wall between {a} and {b} at {l[:4]}')
                    op |= {l[4], l[5]} & (DOORS | set(LEAF))
                for i in range(m + 1):
                    r = (p[0] + (q[0] - p[0]) * i / m, p[1] + (q[1] - p[1]) * i / m); f = g.F[g.sect(r)]; o.append((r, an, 256 if b == 'n.wh' and i == m else f))
            done[k] = o, op, L
        o, op, L = done[k]; s = shut(st)
        PTS[n] = o; OPENS[n] = op | {i for i, t in LEAF.items() if t not in s}; LONG[n] = L; INTO[n] = {area(*p) for p, a, f in o}
def sees(p, zp, q, zq, op):
    for s, l in g.cross(p, q):
        z = zp + (zq - zp) * s; hi = l[8]
        if {l[4], l[5]} & op: hi = max(g.C[l[4]], g.C[l[5]])
        if l[6] or not l[7] < z < hi: return False
    return True
SEEN = {}
def look(n, x, y, zq, reach=1024):
    """from leg n: [seen before him (within 45 degrees), the least distance at which it is seen, when], or None"""
    key = name(n), frozenset(OPENS[n]), x, y, zq
    if key in SEEN: return SEEN[key]
    e = None
    for i, (p, a, f) in enumerate(PTS[n]):
        d = math.dist(p, (x, y))
        if d > reach or not sees(p, f + 41, (x, y), zq, OPENS[n]): continue
        t = abs((math.atan2(y - p[1], x - p[0]) - a + math.pi) % (2 * math.pi) - math.pi) if d > 1 else 0
        e = e or [False, 1e9, i]; e[0] = e[0] or t < math.radians(45)
        if d < e[1]: e[1:] = [d, i]
    SEEN[key] = e
    return e

# --- the monsters: 20030 an ambusher (cause, kind, seconds after, near; cause 67: a Doom key, arg4 which) ---------------------------------------
WHO = {12: "BLUE's company", 5: "the blue card's company", 6: "the yellow card's company", 38: "the red skull's company"}
CAUSE_LEG = {5: R1B, 6: YD, 38: R2D, 12: HC}
COME = bool(int(os.environ.get('COME', 0)))        # at his first leg in the spine NOW all who stand in it come; AFTER the same at the vestibule's steps
MCACHE = {}
def monsters(sk):
    if sk in MCACHE: return MCACHE[sk]
    out = MCACHE[sk] = []
    for th in g.TH:
        am = th['type'] == 20030; k = th['arg1'] if am else th['type']
        if k not in HP or not th.get('skill%d' % sk) or not th.get('single'): continue
        m = w.Mon(); m.k = k; m.x, m.y = th['x'], th['y']; m.p = area(m.x, m.y); c = th['arg0'] if am else 0; m.cause = th['arg4'] if c == 67 else c
        m.after = th.get('arg2', 0) if am else 0; m.who = WHO[m.cause] if am else m.p; m.th = th; out.append(m)
    return out
def meets(n, m):
    """an ambusher at its cause's leg (the one after the thing is taken); one that stands where it is first in sight within 1024, NOW while its region is Doom's"""
    if n.startswith('off: '): return m.p == n[5:] and not m.cause
    k, st = n.split('|')
    if m.cause: return CAUSE_LEG[m.cause] == k
    if not there(m.th, m.p, st): return False
    if COME and m.p[0] in SPINE and m.p[1] == ' ': return k == (R1A if m.p.endswith(NOW) else A3) or m.p.endswith(NOW) and k in (YB, YE, R2B, KA)
    key = n, m.x, m.y
    if key not in w.MET: w.MET[key] = bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 40))
    return w.MET[key]
FAR = float(os.environ.get('FAR', 1e9))            # what no leg passes nearer than that, and in sight, is left lying
STEP = bool(int(os.environ.get('STEP', 0)))        # the offices beside the spine: what he sees in them through their doorways, within 350, he steps in for (0: only what is within 200, or before him)
def things():
    """each pick-up: seen on a leg that goes into its own place while it is there"""
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8 or not th.get('single'): continue
        x, y = th['x'], th['y']; at = area(x, y); v = {}
        if at in SECRETS: v = {'off: ' + at: ('way', 0, 0)}
        else:
            for n in PTS:
                e = look(n, x, y, g.F[g.sect((x, y))] + 8) if at in INTO[n] and there(th, at, n.split('|')[1]) else None
                if e: v[n] = ('way' if (e[0] or e[1] <= (350 if STEP else 200)) else 'aside', e[2], e[1])
        out.append((ty, x, y, at, v))
    return out
def near(items, far):
    """the same with what no leg of the walk's order passes nearer than `far` left lying"""
    return [t for t in items if t[3] in SECRETS or min([q[2] for n, q in t[4].items() if n in legs()] or [1e9]) <= far]
w.monsters, w.meets, w.SQN = monsters, meets, None
OFFLEG = {'the reading rooms NOW': (YB, YF, R2B, KA), 'the laboratories NOW': (YF, R2B, KA), 'the canteen NOW': (YE, R2H, KC), 'the dispensary AFTER': (SOUTH[7],), "the strongroom's wing AFTER": (SOUTH[5],), 'the stair wing AFTER': (SOUTH[4],),
          'the reading rooms AFTER': (SOUTH[4],), 'the laboratories AFTER': (SOUTH[3],), 'the canteen AFTER': (SOUTH[2],), 'the stores AFTER': (SOUTH[1],), 'the north stair AFTER': (SOUTH[1],), 'the post AFTER': (A1,)}
KNOWN = bool(int(os.environ.get('KNOWN', 0)))      # what he once saw before him and left, being full, he fetches when he passes again (0: only when it is before him again)
def sim(o=WALK, aim=1.25, extra=(), more=(), less=None, **k):
    """`more`: the places off the way he goes into too, after the first leg from which he can"""
    own = legs(o); was = w.ITEMS
    for p in more: own.insert(next(i for i, n in enumerate(own) if name(n) in OFFLEG[p]) + 1, 'off: ' + p)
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
    """the worst aim at which nothing is short"""
    while hi - lo > .01:
        a = (lo + hi) / 2
        if sim(aim=a, **k)[0] < .5: lo = a
        else: hi = a
    return lo
s4 = lambda c: '/'.join(str(c[k]) for k in KINDS)
def rank(aim=1.25, **k):
    """[(short, order)], the most short first"""
    return sorted(((sim(o, aim, **k)[0], o) for o in ORDERS), key=lambda t: -t[0])

def needs():
    """each order played on tools/puzzle25.py's State: every step must be open there, and the regions that are Doom's must be this file's"""
    sys.path.insert(0, '/tools'); sys.path.insert(0, os.path.join(HERE, '..')); import puzzle25 as pz
    short = lambda t: {('source' if r == 25 else pz.REGIONS[r].split(' ', 1)[1] if pz.REGIONS[r][:2] in ('W1', 'W3', 'W4', 'E1', 'E2', 'E3', 'E4') else pz.REGIONS[r]).replace("the strongroom wing", "the strongroom's wing") for r in pz.PLACES.values() if t >> r & 1}
    def same(s, st):
        a, b = short(s.taken()) - {'the night room'}, doom(st) - {'the night room'}
        if a != b: raise SystemExit(f'the regions differ with {st!r}: {sorted(a ^ b)}')
    def red(s, st): pz.go(s, 'W1'); pz.key(s, 'blue card'); pz.go(s, 'E2_ST'); pz.take(s, pz.RED); pz.go(s, 'HALL')
    def yellow(s, st):
        for a, b in (('T_W3', None), ('T_W3_HEAD', 'DU1'), ('T_W3', 'FW3')):
            pz.go(s, a)
            if b: pz.setfire(s, b, 0)
        pz.go(s, 'HALL'); same(s, st + 'Y'); pz.go(s, 'W3_HEAD'); pz.go(s, 'U3'); pz.key(s, 'yellow card'); pz.go(s, 'NS'); pz.go(s, 'HALL')
    def skull(s, st): pz.go(s, 'T_E1'); pz.hang(s, pz.RED, 115, 'then'); same(s, st + 'R'); pz.go(s, 'HALL'); pz.go(s, 'E1'); pz.key(s, 'red skull'); pz.go(s, 'H'); pz.go(s, 'HALL')
    def theatre(s, st):
        held = s.doors[pz.RED] == ('carried',)
        if held: pz.go(s, 'T_HALL'); pz.hang(s, pz.RED, 102, 'then')          # (RED in hand waits in the hall's own frame THEN: the turnstile takes no door)
        pz.theatre_trip(s)
        if held: pz.go(s, 'T_HALL'); pz.take(s, pz.RED)
        pz.go(s, 'HALL')
    def first(s, st): pz.go(s, pz.FIRST_KEY[1]); pz.first_key(s); pz.go(s, 'HALL')
    DO = dict(zip(WALK, (red, yellow, skull, theatre, first))); open_ = []
    for o in itertools.permutations(WALK):
        s = pz.State(); pz.take(s, pz.CLOCKED); pz.hang(s, pz.CLOCKED, 101, 'now'); st = ''
        try:
            for p in o:
                same(s, st); DO[p](s, st); st += {'yellow card': 'Y', 'red skull': 'R'}.get(p, '')
            pz.step_e(s, lambda l: None); open_.append(o)
        except (pz.Stuck, AssertionError): pass
    print(len(open_), 'orders open in the model of', math.factorial(len(WALK)), ';', len(ORDERS), 'counted; the same:', set(open_) == set(ORDERS), "; Doom's regions the same at every part")
    for o in sorted(set(open_) ^ set(ORDERS)): print('  ', 'only the model' if o in open_ else 'only the count', o)

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    if what == 'needs': needs(); sys.exit()
    g.load(os.environ.get('TM', 'textmap')); route(); ITEMS = things()
    w.ITEMS = ITEMS = near(ITEMS, FAR) if FAR < 1e8 else ITEMS
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); MORE = SECRETS if int(os.environ.get('MORE', 0)) else ()
    ST = tuple(map(int, os.environ.get('START', '0,50').split(','))); FIRST = os.environ.get('FIRST', 'full'); MS = monsters(SK)
    print('all in the spine come:', COME, '; first:', FIRST, ';', len(ORDERS), 'orders')
    def lie(p):
        c = Counter()
        for ty, x, y, a, v in ITEMS:
            if a == p and (p in SECRETS or any(v.get(n, 'x')[0] == 'way' for n in legs())):
                if ty in AM: c[AM[ty][0]] += AM[ty][1]
                if ty == 8: c += Counter(sh=4, bu=10, ro=1, ce=20)
        return c
    def dead(ms):
        c = Counter()
        for m in ms:
            if m.k in DR: c[DR[m.k][0]] += DR[m.k][1]
        return c
    met = {id(m) for m in MS if any(meets(n, m) for n in legs()[1:])}
    f = lambda s: f"{s[0]:.0f} {[(name(n), z) for n, z in s[1]] or ''} ends {s4(s[2])}"
    if what == 'route':
        for n in legs()[1:]: print(f'{n:62} {LONG[n]:6.0f}')
        print('in all', round(sum(LONG[n] for n in legs()[1:])))
    if what == 'table':
        T_ = Counter(); GUNS = (2001, 82, 2002, 2003, 2004, 8); order_ = list(dict.fromkeys([m.p for m in MS] + [t[3] for t in ITEMS]))
        for t in (NOW, THEN, AFTER):
            sub = Counter()
            for p in [p for p in order_ if p not in SECRETS and p.endswith(t)] + [p for p in SECRETS if p.endswith(t)]:
                c = lie(p); ms = [m for m in MS if m.p == p and (id(m) in met or p in SECRETS)]; hp = sum(HP[m.k] for m in ms); d = dead(ms); off = p in SECRETS
                heal = sum({2011: 10, 2012: 25, 2013: 100, 83: 200}.get(t_['type'], 0) for t_ in g.TH if area(t_['x'], t_['y']) == p and t_.get('single'))
                print(f"{'off: ' * off + p:34} lies {s4(c):15} = {worth(c):3.0f} sh, dead {s4(d):10}; health {heal:3}; {len(ms):2} monsters {hp:5} = {hp / 70:3.0f} sh  {[IT.get(t_[0], 'BACKPACK') for t_ in ITEMS if t_[3] == p and t_[0] in GUNS]} {dict(Counter(m.who for m in ms if m.who != p))}")
                if not off: sub += c + d; sub['asks'] += hp; sub['n'] += len(ms)
            if sub['n']: print(f"--- on the way {t}: {s4(sub)} = {worth(sub):.0f} sh; {sub['n']} monsters {sub['asks']} = {sub['asks'] / 70:.0f} sh")
            T_ += sub
        a = T_['asks']; print('on the way', s4(T_), f"= {worth(T_):.0f} sh; {T_['n']} monsters {a} = {a / 70:.0f} sh; with the pistol's 500 x{(worth(T_) * 70 + 500) / a:.2f}; shells and bullets alone x{(T_['sh'] * 70 + T_['bu'] * 10 + 500) / a:.2f}")
        q = Counter(m.who for m in MS if id(m) not in met and m.p not in SECRETS); print('not met on the walk, off the way\'s rooms apart:', dict(q))
    if what == 'items':
        own = legs()
        for ty, x, y, at, v in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            if ty in AM or ty == 8: print(at, IT.get(ty, 'BACKPACK'), (x, y), {n: (c, round(d)) for n, (c, i, d) in v.items() if n in own or n.startswith('off')} or 'NOT ON THE WAY')
    if what == 'monsters':
        for sk in (1, 2, 3, 4): q = monsters(sk); print('skill', sk, len(q), sum(HP[m.k] for m in q))
        for who in dict.fromkeys(m.who for m in MS):
            q = [m for m in MS if m.who == who]; h = [m for m in q if id(m) in met]
            print(f"{who:28} {len(q):2} {sum(HP[m.k] for m in q):5}; met on the walk {len(h):2} {sum(HP[m.k] for m in h):5}  {dict(Counter(NM[m.k] for m in q))}", dict(Counter(next(n for n in legs()[1:] if meets(n, m)) for m in h)))
    if what == 'walk':
        o = WALK if os.environ.get('ORDER', 'walk') == 'walk' else rank(AIM)[{'worst': 0, 'best': -1}[os.environ['ORDER']]][1]
        print(' > '.join(o)); sim(o, AIM, sk=SK, start=ST, first=FIRST, chat=True, more=MORE)
    if what == 'sim':
        for COME in (False, True):
            for first in ('full', 'shells'):
                q = [(a, sim(aim=a, first=first), rank(a, first=first)) for a in (1.0, 1.25, 1.6, 2.0)]
                print(f"{'all come' if COME else 'as seen'}, {first}:", ' || '.join(f"{a}: {f(s)} (all orders {k[-1][0]:.0f} to {k[0][0]:.0f})" for a, s, k in q), f'|| never short to {edge(first=first):.2f}, in the worst order {min(edge(o=o, first=first) for o in ORDERS):.2f}', flush=True)
    if what == 'orders':
        for a in (1.25, 1.6, 2.0):
            q = rank(a); print(a, len(q), 'orders, short in', sum(z >= .5 for z, _ in q))
            for z, o in q: print('  ', ' > '.join(o), f(sim(o, a)))
    def row(n, **k): print(f"{n:86}", ' | '.join(f"{a}: {sim(aim=a, **k)[0]:.0f} ({min(z):.0f} to {max(z):.0f})" for a in (1.25, 1.6, 2.0) for z in ([q[0] for q in rank(a, **k)],)), f"| never short to {edge(**k):.2f} ({min(edge(o=o, **k) for o in ORDERS):.2f})", flush=True)
    if what == 'strict':
        def again(n, **k): row(n, **k)
        def without(n, gone, **k):
            w.ITEMS = [t for t in ITEMS if not gone(t)]; again(f'{n} ({len(ITEMS) - len(w.ITEMS)} left)', **k); w.ITEMS = ITEMS
        far = {d: near(ITEMS, d) for d in (320, 200)}
        for COME in (False, True):
            print('--', 'all who stand in the spine come' if COME else 'met as seen'); again('the way')
            for d, q in far.items(): w.ITEMS = q; again(f'what lies over {d} off his way left lying ({len(ITEMS) - len(q)} things)'); w.ITEMS = ITEMS
            without("the hall's shotgun not taken", lambda t: t[0] == 2001)
            without("the dispensary's chaingun not taken", lambda t: t[0] == 2002)
            without('no rockets and no cells', lambda t: t[0] in (2003, 2010, 2046, 2004, 17, 2047))
            STEP = True; w.ITEMS = things(); again('what lies in the offices beside the spine he steps in for')
            again('these, and the post AFTER gone into', more=('the post AFTER',)); again('these, and every room off the way gone into', more=SECRETS); STEP = False; w.ITEMS = ITEMS
            again("BLUE's twenty-four in the wings AFTER stay behind their shut doors", less=lambda m: m.cause == 12 and m.p != 'the hall AFTER')
            KNOWN = True; again('what he saw before him and left, being full, he fetches as he passes again'); KNOWN = False
            again('shells fired first', first='shells')
        COME = False
    if what == 'off':
        for p in SECRETS: print(p, s4(lie(p)), [IT[t[0]] for t in ITEMS if t[3] == p and t[0] in (2001, 82, 2002, 2003, 2004)]); row('and ' + p, more=(p,))
        row('and all of them', more=SECRETS)
    if what == 'places':
        for nm, o in (("the walk's order", WALK), ('the order most short at 1.6', rank(1.6)[0][1])):
            for a in (1.25, 1.6):
                print(nm, a, ' > '.join(o))
                for n, came, cg, ft, G_, h, s in sim(o, a)[3]:
                    if ft: hp = sum(HP[m.k] for m in ft); print(f"   {name(n):50} in {s4(Counter(came)):15} {'+'.join(sorted(cg)):12} = {worth(Counter({k: q for k, q in came.items() if k in cg})):3.0f} sh he can fire; there {s4(G_):14}; asks {len(ft):2} {hp:5} = {hp * a / 70:3.0f} sh; short {s / 70:.0f}")
    if what == 'skills':
        for COME in (False, True):
            for sk in (1, 2, 3, 4): print('all come' if COME else 'as seen', 'skill', sk, {a: (round(sim(aim=a, sk=sk)[0]), round(rank(a, sk=sk)[0][0])) for a in (1.25, 1.6, 2.0)}, '(the walk\'s order, the most of all)')
