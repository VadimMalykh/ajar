"""MAP21's ammunition against its monsters, as MAP22's: python3 map21.py <what>. The reckoning is map22.py's own sim() (weapons count), the
geometry map29.py's, both imported; here are only MAP21's way, its places and its monsters' causes.
  extract <ajar.pk3> <textmap>   TEXTMAP out of the package's maps/MAP21.wad; the rest reads it from TM=<path>
  table      place by place in the walk's order: what lies there, its monsters, what its dead leave
  items      every pick-up of ammunition: which leg passes it, or which place off the way it lies in
  monsters   each company, whether the way meets it; the numbers by skill
  walk       the way reckoned leg by leg (ORDER=walk|model|best|worst, AIM=1.25, MORE=0|1|2, SKILL=3, CYBER=0|1, FIRST=full|shells, START=sh,bu)
  sim        short by, at 1, 1.25, 1.6, 2, with the cyberdemon fought and passed, on the way and with the places off it; the worst aim never short
  stops      each place off the way by itself: what it gives, and the shorts with it
  orders     every order of the parts (RED before the lobby, BLUE before the hall): the least and the most he is short by, and the door model's own order
  mend       the map as it is, and with the two things that lay in it from 2026-12-25 to 12-26 (BUILT: PLAN.md's option 1), for the walk's order and over every order
  places     what he holds coming into the places the fought walk loses or runs dry in
  skills     the same shorts on the other skills
             (COME=1: the bay's and optics' standing companies come out to the corridor as he first walks it)
NOW's coordinates throughout; THEN is 8192 north, the lobby 2560 east. A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, zipfile, struct, itertools
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29 as g
import map22 as w

OFF, LX = 8192, 2560
w.HP[16] = 4000; w.NM[16] = 'cyberdemon'; w.IT[2047] = 'cells 20'
HP, NM, AM, IT, DR, KINDS, worth = w.HP, w.NM, w.AM, w.IT, w.DR, w.KINDS, w.worth
ASIDE_FOR = 320

# the mend, as task map21-pistol-start laid it (out of the map again 2026-12-26 on Vadim's word): the plasma rifle before 103, the box of shells in the vestibule, both NOW
BUILT = {'the rifle': (2004, 1400, 464), 'the box': (2049, 1136, 352)}

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP21.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

def area(x, y):
    """the place of a point (map21.zs, FoughtArea; the places off the way by name)"""
    then = y > OFF / 2; y -= OFF if then else 0
    if then: return 'the lobby THEN' if x > LX else 'the lobby THEN, its cloakroom' if x > LX - 400 else 'THEN'
    if x > LX: return 'the lobby NOW'
    if x < 1032 and y < 784: return 'the hall'
    if x < 1032 and y < 1088: return 'the night room'
    if y > 2832 and 1344 <= x <= 1472: return 'optics, closet B (secret)'
    if y > 2240: return 'optics, closet C' if x > 1680 else 'optics'
    if x < 720 and 1100 < y < 1600: return "the cellar's ledge"
    if x < 1312 and y < 600: return 'the vestibule'
    if x < 1312: return "the cellar's landing" if x > 1056 else "the cellar's pit"
    if x < 1512: return 'the corridor'
    if y > 1088: return "the goods bay's gallery" if x > 2032 else 'the goods bay'
    if y > 864: return 'the bay cellar, its secret' if x > 2104 else 'the bay cellar'
    return "the goods lift's stores" if y > 728 else "the goods lift's office (secret)"

# --- his way: map21.zs MODE 1 / 50 (Walk), its own points, cut into legs ------------------------------------------------------
back = lambda p: p + p[::-1][1:]
CLIMB = [(1800, 1260), (1820, 1200), (1860, 1150), (1900, 1140), (1944, 1140), (2000, 1140), (2096, 1140), (2096, 1400), (2096, 1452)]      # (tools/heap21.py, CLIMB_WEST)
HATCH = [(1896, 1260), (1896, 1150), (1936, 1150), (2000, 1150), (2000, 1050)]
INHALL = [(1100, 384), (960, 384), (700, 232), (340, 232), (256, 300)]
START = 'the hall, the start'
LEGS = {
    START: [(512, 64), (300, 80), (700, 80), (990, 384), (700, 232), (512, 222), (340, 232), (256, 300), (340, 232), (512, 232), (512, 280), (340, 232), (256, 300)],
    "the pocket, the corridor's south end": [(1490, 480), (1400, 480), (1470, 480), (1408, 520)],
    'the corridor, to the cellar': [(1408, 520), (1408, 1472), (1340, 1472)],
    "the cellar's landing": [(1340, 1472), (1180, 1472), (1200, 1280), (1200, 1360), (1200, 1280)],
    "the cellar's pit and store (key 2)": back([(1200, 1280), (1080, 1136), (816, 1136), (800, 1540), (672, 1560), (672, 1700)]),
    'the corridor, cellar to bay': [(1215, 1472), (1408, 1472), (1408, 1312), (1480, 1312)],
    'the goods bay': [(1480, 1312), (1600, 1312), (1936, 1500), (1800, 1260)],
    'the gallery': CLIMB,
    'the goods bay, RED taken': [(2096, 1452), (2096, 1496), (2096, 1400), (1990, 1400), (1936, 1500)],
    'the lobby THEN, key 1': back([(LX + 40, OFF + 320), (LX + 330, OFF + 320), (LX + 330, OFF + 470), (LX + 346, OFF + 600)]),
    'the corridor, to optics': [(1600, 1312), (1408, 1312), (1408, 2228)],
    'optics': [(1408, 2228), (1408, 2380), (1568, 2360)],
    'optics, BLUE taken': back([(1568, 2360), (1200, 2576), (1090, 2576)]),
    'the vestibule and the hall, the bolts drawn': [(1168, 300)] + INHALL,
    'the corridor, back to the bay': [(1250, 304), (1408, 304), (1408, 1312), (1480, 1312)],
    'the bay, to the hatch': [(1480, 1312), (1600, 1312)] + HATCH,
    'the bay cellar': [(2000, 1050), (1975, 952)],
    'the bay, GREEN taken': HATCH[::-1] + [(1600, 1312)],
    'the way home': [(1408, 1312), (1408, 260), (1376, 200), (1408, 304), (1250, 304)] + INHALL,
}
CAUSE = {1: 'the lobby THEN, key 1', 11: 'the goods bay, RED taken', 12: 'optics, BLUE taken', 13: 'the bay, GREEN taken', 62: 'the vestibule and the hall, the bolts drawn',
         61: "the cellar's pit and store (key 2)", 63: None}      # (63: the water back up, the valve opened a second time: nothing on the way asks for it)
WHO = {1: "key 1's ambush", 11: "RED's ambush", 12: "BLUE's ambush", 13: "GREEN's ambush", 62: 'the hall wakes', 61: 'the drained pit', 63: 'the water back up'}
# off the way: leg name: (the place, after which leg he looks in, 1 a room open to him or 2 behind a trick or a secret)
OFFWAY = {
    'the ledge over the water': ("the cellar's ledge", "the cellar's landing", 1),
    'closet C, the hole found open': ('optics, closet C', 'optics', 1),
    'the cloakroom THEN': ('the lobby THEN, its cloakroom', None, 1),
    "the goods lift's stores": ("the goods lift's stores", "the pocket, the corridor's south end", 2),
    "the goods lift's office": ("the goods lift's office (secret)", "the pocket, the corridor's south end", 2),
    'closet B': ('optics, closet B (secret)', 'optics', 2),
    "the bay cellar's secret": ('the bay cellar, its secret', 'the bay cellar', 2),
}
TRUNK = [START, "the pocket, the corridor's south end"]
PARTS = {
    'cellar': ['the corridor, to the cellar', "the cellar's landing", "the cellar's pit and store (key 2)", 'the corridor, cellar to bay'],
    'bay': ['the corridor, cellar to bay', 'the goods bay', 'the gallery', 'the goods bay, RED taken'],
    'lobby': ['the lobby THEN, key 1'],
    'optics': ['the corridor, to optics', 'optics', 'optics, BLUE taken'],
    'hall': ['the vestibule and the hall, the bolts drawn'],
    'GREEN': ['the corridor, back to the bay', 'the bay, to the hatch', 'the bay cellar', 'the bay, GREEN taken'],
}
WALK = ('cellar', 'bay', 'lobby', 'optics', 'hall', 'GREEN')
ORDERS = [o for o in itertools.permutations(WALK) if o.index('bay') < o.index('lobby') and o.index('optics') < o.index('hall')]
def legs(o=WALK, more=0):
    out = [w.TURN] + TRUNK
    for p in o: out += [n for n in PARTS[p] if n != out[-1]]
    out += ['the way home']
    if more:                      # (1 the open rooms, 2 all, or the names of some)
        for n, (_, after, c) in OFFWAY.items():
            if n not in more if isinstance(more, tuple) else c > more: continue
            i = out.index(after) + 1 if after else out.index('the lobby THEN, key 1'); out.insert(i, n)
    return out

DOORS = set(); PTS = {}; OPENS = {}
def route():
    DOORS.update(i for i in range(len(g.SE)) if g.C[i] <= g.F[i])
    for n, ps in LEGS.items():
        o = PTS[n] = []; OPENS[n] = set(); a = 0
        for p, q in zip(ps, ps[1:]):
            d = math.dist(p, q); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d else a; k = max(1, int(d // 32))
            for s, l in g.cross(p, q): OPENS[n] |= {l[4], l[5]} & DOORS
            for i in range(k + 1):
                r = (p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k); o.append((r, a, g.F[g.sect(r)]))
def sees(p, zp, q, zq, op):
    for s, l in g.cross(p, q):
        z = zp + (zq - zp) * s; hi = l[8]
        if {l[4], l[5]} & op: hi = max(g.C[l[4]], g.C[l[5]])
        if l[6] or not l[7] < z < hi: return False
    return True
def look(n, x, y, zq, reach=1024):
    """from leg n: [seen before him (within 45 degrees), the least distance at which it is seen, when], or None"""
    e = None
    if area(x, y) == 'the bay cellar' and n not in PARTS['GREEN']: return None      # (under the hatch: over it lies the heap while he goes for RED)
    for i, (p, a, f) in enumerate(PTS[n]):
        d = math.dist(p, (x, y))
        if d > reach or not sees(p, f + 41, (x, y), zq, OPENS[n]): continue
        t = abs((math.atan2(y - p[1], x - p[0]) - a + math.pi) % (2 * math.pi) - math.pi) if d > 1 else 0
        e = e or [False, 1e9, i]; e[0] = e[0] or t < math.radians(45)
        if d < e[1]: e[1:] = [d, i]
    return e

def monsters(sk):
    out = []
    for th in g.TH:
        am = th['type'] == 20030; k = th['arg1'] if am else th['type']
        if k not in HP or not th.get('skill%d' % sk): continue
        m = w.Mon(); m.k = k; m.x, m.y = th['x'], th['y']; m.p = area(m.x, m.y); m.cause = th['arg0'] if am else 0; m.after = th.get('arg2', 0) if am else 0
        m.who = WHO[m.cause] if am else m.p; out.append(m)
    return out
COME = bool(int(os.environ.get('COME', 0)))        # the bay's and optics' standing ones come out at him in the corridor at his first shots, as the fought runs show
def meets(n, m):
    """an ambusher at its cause's leg; one that stands where it is first in sight within 1024, or in the place off the way he goes into"""
    if m.cause: return CAUSE[m.cause] == n
    if COME and m.p in ('the goods bay', "the goods bay's gallery", 'optics'): return n.startswith('the corridor')
    key = n, m.x, m.y
    if key not in w.MET: w.MET[key] = m.p == OFFWAY[n][0] if n in OFFWAY else n in PTS and bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 40))
    return w.MET[key]
def things():
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8: continue
        x, y = th['x'], th['y']; at = area(x, y); v = {}
        for n in LEGS:
            e = look(n, x, y, g.F[g.sect((x, y))] + 8)
            if e: v[n] = ('way' if (e[0] or e[1] <= 200) else 'aside', e[2], e[1])
        if at == 'the vestibule':                              # (bolted till BLUE lets him in there; GREEN's first leg starts in it, also in the orders where GREEN comes before the hall)
            v = {n: q for n, q in v.items() if n in PARTS['hall'] + ['the way home']}
        for n, (p, *_) in OFFWAY.items():
            if at == p: v = {n: ('way', 0, 0)}                 # (off the way, whatever is seen of it: the ledge is over the water, the closet behind its hole)
        out.append((ty, x, y, at, v))
    return out
w.monsters, w.meets, w.SQN = monsters, meets, None
CYB = lambda m: m.k == 16
def sim(o=WALK, more=0, aim=1.25, cyber=True, **k):
    return w.sim(aim=aim, own=legs(o, more), less=None if cyber else CYB, **k)
def edge(**k):
    a = 1.0
    while a < 4 and sim(aim=a, **k)[0] < .5: a += .01
    return a - .01
s4 = lambda c: '/'.join(str(c[k]) for k in KINDS)
MODEL = ('optics', 'GREEN', 'cellar', 'hall', 'bay', 'lobby')      # (tools/puzzle21.py's shortest way out, build/proofs.json: the order of its fights)
def rank(aim=1.25, cyber=True, **k):
    """[(short, order)], the most short first"""
    return sorted(((sim(o, 0, aim, cyber, **k)[0], o) for o in ORDERS), reverse=True)

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    g.load(os.environ.get('TM', 'textmap')); route(); w.ITEMS = ITEMS = things()
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); MORE = int(os.environ.get('MORE', 0)); CY = bool(int(os.environ.get('CYBER', 1)))
    ST = tuple(map(int, os.environ.get('START', '0,50').split(','))); FIRST = os.environ.get('FIRST', 'full'); MS = monsters(SK)
    def lie(p, way=None):
        c = Counter()
        for ty, x, y, a, v in ITEMS:
            on = any(q[0] == 'way' for n, q in v.items() if n in LEGS)
            if a == p and (way is None or on == way):
                if ty in AM: c[AM[ty][0]] += AM[ty][1]
                if ty == 8: c += Counter(sh=4, bu=10, ro=1, ce=20)
        return c
    def dead(ms):
        c = Counter()
        for m in ms:
            if m.k in DR: c[DR[m.k][0]] += DR[m.k][1]
        return c
    met = {id(m) for m in MS if any(meets(n, m) for n in LEGS)}
    if what == 'table':
        T = Counter(); order_ = ['the hall', 'the vestibule', 'the corridor', "the cellar's landing", "the cellar's pit", 'the goods bay', "the goods bay's gallery", 'the lobby THEN', 'optics', 'the bay cellar']
        rest = sorted({a for *_, a, v in ITEMS} | {m.p for m in MS}); GUNS = (2001, 82, 2002, 2003, 2004, 8)
        for p in order_ + [r for r in rest if r not in order_]:
            c = lie(p); ms = [m for m in MS if m.p == p and (id(m) in met or p not in order_)]; hp = sum(HP[m.k] for m in ms); d = dead(ms); heal = sum({2011: 10, 2012: 25}.get(t[0], 0) for t in ITEMS if t[3] == p)
            print(f"{p:34} lies {s4(c):14} = {worth(c):3.0f} sh, dead {s4(d):10}; health {heal:3}; {len(ms):2} monsters {hp:5} = {hp / 70:3.0f} sh  {[IT[t[0]] for t in ITEMS if t[3] == p and t[0] in GUNS]} {dict(Counter(m.who for m in ms))}")
            if p in order_: T += c + d; T['asks'] += hp; T['n'] += len(ms)
        a = T['asks']; print('on the way', s4(T), f"= {worth(T):.0f} sh; {T['n']} monsters {a} = {a / 70:.0f} sh; with the pistol's 500 x{(worth(T) * 70 + 500) / a:.2f}; shells and bullets alone x{(T['sh'] * 70 + T['bu'] * 10 + 500) / a:.2f}")
    if what == 'items':
        for ty, x, y, at, v in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            if ty in AM or ty == 8: print(at, IT[ty], (x, y - (OFF if y > OFF / 2 else 0)), {n: (c, round(d)) for n, (c, i, d) in v.items()})
    if what == 'monsters':
        for sk in (1, 2, 3, 4): q = monsters(sk); print('skill', sk, len(q), sum(HP[m.k] for m in q))
        for who in dict.fromkeys(m.who for m in MS):
            q = [m for m in MS if m.who == who]; f = [m for m in q if id(m) in met]
            print(f"{who:36} {len(q):2} {sum(HP[m.k] for m in q):5}; met on the way {len(f):2} {sum(HP[m.k] for m in f):5}  {dict(Counter(NM[m.k] for m in q))}", dict(Counter(next(n for n in legs() if meets(n, m)) for m in f)))
        for r in sim()[3]:
            if r[3]: print(' ', r[0], len(r[3]), sum(HP[m.k] for m in r[3]), dict(Counter(NM[m.k] for m in r[3])))
    if what == 'walk':
        o = {'walk': WALK}.get(os.environ.get('ORDER', 'walk')) or (MODEL if os.environ['ORDER'] == 'model' else rank()[{'worst': 0, 'best': -1}[os.environ['ORDER']]][1])
        print(' > '.join(o)); sim(o, MORE, AIM, CY, sk=SK, start=ST, first=FIRST, chat=True)
    f = lambda s: f"{s[0]:.0f} {s[1] or ''} ends {s4(s[2])}"
    if what == 'sim':
        for first in ('full', 'shells'):
            for cy in (True, False):
                for more, n in enumerate(('the way', 'and the open rooms', 'and the rest')):
                    print(f"{first:6} {'fought' if cy else 'passed'} {n:18}", ' || '.join(f"{a}: " + f(sim(WALK, more, a, cy, first=first)) for a in (1.0, 1.25, 1.6, 2.0)), f'|| never short to {edge(more=more, cyber=cy, first=first):.2f}')
    if what == 'orders':
        for cy in (True, False):
            for a in (1.25, 1.6):
                q = rank(a, cy); print('cyberdemon', 'fought' if cy else 'passed', a, len(q), 'orders, short in', sum(z >= .5 for z, o in q))
                for nm, o in (('most', q[0][1]), ('least', q[-1][1]), ("the model's", MODEL), ("the walk's", WALK)): print(f"   {nm:12} {' > '.join(o):50}", f(sim(o, 0, a, cy)))
    def row(n, own=None, extra=()):
        out = []
        for cy in (True, False):
            for a in (1.25, 1.6):
                q = [sim(o, own or 0, a, cy, extra=extra)[0] for o in ORDERS]; out.append(f"{q[ORDERS.index(WALK)]:.0f} ({min(q):.0f} to {max(q):.0f})")
        print(f"{n:72} fought {out[0]}, at 1.6 {out[1]} | passed {out[2]}, at 1.6 {out[3]}", flush=True)
    if what == 'stops':
        row('the way')
        for n, (p, after, c) in OFFWAY.items(): print(s4(lie(p)), f"= {worth(lie(p)):.0f} sh"); row(n, (n,))
        row('the three open rooms', tuple(n for n, z in OFFWAY.items() if z[2] == 1))
    if what == 'mend':
        assert not any(t[:3] == b for t in ITEMS for b in BUILT.values()), 'the mend lies in this TEXTMAP'
        row('as it is')
        g.TH += [dict(type=ty, x=x, y=y) for ty, x, y in BUILT.values()]; ALL = things()
        for n, laid in (('with the rifle', ('the rifle',)), ('with the box', ('the box',)), ('with both, as built 2026-12-25', tuple(BUILT))):
            w.ITEMS = [t for t in ALL if t[:3] not in [BUILT[k] for k in BUILT if k not in laid]]; row(n)
        w.ITEMS = ITEMS
    if what == 'places':
        for more in (0, 1):
            for a in (1.25, 1.6):
                for n, came, cg, ft, G, h, s in sim(WALK, more, a)[3]:
                    if ft and sum(HP[m.k] for m in ft) > 500: hp = sum(HP[m.k] for m in ft); print(f"{more} {a} {n:44} in {s4(Counter(came)):15} {'+'.join(sorted(cg)):12} = {worth(Counter({k: q for k, q in came.items() if k in cg})):3.0f} sh he can fire; there {s4(G):14}; asks {hp} = {hp * a / 70:.0f} sh; out {s4(Counter(h))} short {s / 70:.0f}")
    if what == 'skills':
        for sk in (1, 2, 3, 4): print('skill', sk, {(('way', 'rooms')[m], 'fought' if cy else 'passed', a): round(sim(WALK, m, a, cy, sk=sk)[0]) for m in (0, 1) for cy in (True, False) for a in (1.25, 1.6)})
