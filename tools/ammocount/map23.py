"""MAP23's ammunition against its monsters, as MAP21's: python3 map23.py <what>. The reckoning is map22.py's own sim() (weapons count), the
geometry map29.py's, both imported; here are only MAP23's way, its places and its monsters' causes.
  extract <ajar.pk3> <textmap>   TEXTMAP out of the package's maps/MAP23.wad; the rest reads it from TM=<path>
  table      place by place in the walk's order: what lies there, its monsters, what its dead leave
  items      every pick-up of ammunition: which leg passes it, or which place off the way it lies in
  monsters   each company: how many the way meets, how many hear his first shot; the specimens; the numbers by skill
  walk       the way reckoned leg by leg (ORDER=walk|best|worst, AIM=1.25, MORE=0|1|2, SKILL=3, FIRST=full|shells, START=sh,bu)
  sim        short by, at 1, 1.25, 1.6, 2: who he fights (WHO), on the way and with the places off it; the worst aim never short
  orders     every order of the parts: the least and the most he is short by
  stops      each place off the way by itself: what it gives, and the shorts with it
  ways       the choices the level leaves him: the demons shot or left to the mancubus, the big run's fight fled, the guards fought, ...
  places     what he holds coming into the greater fights
  skills     the same shorts on the other skills
  mend       PLAN.md's options reckoned, on the map without the two things of 2026-12-25 (BUILT)
  built      the map as it is, and without the cell pack, and without both: over every order, by first part, drawn to the gateway, by sight, by skill
  needs      each order of the parts asked of the door model (tools/puzzle23.py, tools/ mounted at /tools): is there a way out in it?
WHO=come (the default), as the level gives it and as the first test run of the fought walk met them, all 93: his first shot in the hall is heard in all the house NOW and all of it
comes to him, the kennels', the gallery's and the stalls' into the hall, the north rooms' once he is in the first part (WAVES; LATE=0: into the hall as well). FLYERS=1: he
steps into the big run's gateway at the start for the box of shells there, as that run did, and its lost souls and cacodemons come at him in the yard. WHO=seen: who comes in
his sight within 1024 on his way, and the ambushes, as the other counts. WHO=forced: the ambushes and those of the places he walks through.
NOW's coordinates throughout; THEN is 8192 south. A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, zipfile, struct, itertools
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29 as g
import map22 as w

OFF = -8192
w.HP[16] = 4000; w.NM[16] = 'cyberdemon'; w.AM[2006] = ('ce', 40); w.IT.update({2006: 'BFG+40', 2047: 'cells 20', 83: 'megasphere'}); w.GUN[2006] = 'ce'
HP, NM, AM, IT, DR, KINDS, worth = w.HP, w.NM, w.AM, w.IT, w.DR, w.KINDS, w.worth
SPECIMENS = {2311: "the kennels' three", 2312: "the stalls' two", 2313: 'the big one', 2314: 'the guards', 2315: "pen 2's tenant", 2316: "pen 3's tenant"}
BONE_REVS = 2319

# the mend, built (task map23-pistol-start, tools/map_sleepingdogs.py): both in the hall NOW, inside the front door
BUILT = {'the rifle': (2004, 320, 656), 'the cell pack': (17, 272, 656)}

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP23.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

def area(x, y):
    """the place of a point (map_sleepingdogs.py's boxes)"""
    if y < OFF / 2:
        y -= OFF
        if x < 0 and y > 100 and y < 300: return 'the shelter THEN (secret)'
        if -608 <= x <= -368 and 688 <= y <= 944: return 'pen 2 THEN'
        if -336 <= x <= -96 and 688 <= y <= 944: return 'pen 3 THEN (secret)'
        return 'THEN'
    if 640 < x < 1100 and y < 592: return 'the big run'
    if y < 520: return 'the yard' if 0 <= x <= 640 else 'the closet' if x < 0 else 'the stalls'
    if x >= 1152: return 'the stalls'
    if x < 0 and y > 1488: return 'the bone room, its secret' if y > 1960 else 'the bone room'
    if x < -16 and y > 1224: return 'the gallery'
    if x < -16: return "the kennels' run" if y > 952 and x > -928 else "the kennels' passage"
    if x < 512 and y > 1496: return 'the drug cupboard (secret)' if y > 1888 else 'the surgery'
    if y > 1504: return 'the lecture room'
    if x > 1032 and y > 1216: return 'the north passage'
    if y > 1216: return "the guards' wing"
    return "the hall's east half" if x > 780 else 'the hall'

# --- his way: map23.zs MODE 1 (Walk), its own points, cut into legs ---------------------------------------------------------
back = lambda p: p + p[::-1][1:]
T = lambda *p: [(x, y + OFF) for x, y in p]
YARD = 'the yard, the start'
LEGS = {
    YARD: [(320, 32), (448, -64), (176, 224), (320, 470)],
    'the hall': [(320, 470), (320, 660)],
    "the guards' antechamber": [(320, 660), (128, 1150), (128, 1320), (40, 1376)],
    'the guards led THEN': T((60, 1376), (208, 1440), (208, 1540), (904, 1540), (904, 1515), (984, 1530), (904, 1540), (208, 1540), (208, 1440), (60, 1376)),
    'back to the hall from the guards': [(40, 1376), (128, 1320), (128, 1150)],
    'the hall, to the stalls': [(320, 660), (700, 1088), (1120, 1088)],
    'the stalls NOW, to 103': [(1120, 1088), (1300, 1376), (1480, 1376), (1480, 192), (1184, 200)],
    'the knights led THEN': T((1184, 200), (1480, 224), (1480, 1376), (1360, 1376), (1480, 1376), (1480, 240), (1280, 250), (1360, 250), (1184, 200)),
    'the stalls NOW, to the stall': [(1184, 200), (1480, 192), (1480, 1376), (1300, 1376), (1280, 700), (1280, 560)],
    'the stall, key 2': [(1280, 560), (1280, 400), (1208, 400), (1208, 272), (1280, 272), (1280, 420), (1280, 600), (1280, 1088), (1120, 1088)],
    'the hall, from the stalls': [(1120, 1088), (700, 1088), (320, 660)],
    "the kennels' passage, to 102": [(320, 660), (40, 632), (-368, 620), (-368, 584)],
    'the three led THEN': T((-368, 610), (-984, 610), (-960, 1088), (-984, 1088), (-984, 610), (-760, 640), (-680, 640), (-368, 600)),
    'the closet, key 1': [(-368, 584), (-760, 600), (-760, 476), (-790, 488), (-840, 488), (-790, 488), (-760, 520), (-760, 600), (-368, 584)],
    'the three shot in the pen THEN': T((-368, 610), (-760, 640), (-760, 660), (-760, 640), (-368, 600)),
    'the hall, from the kennels': [(-368, 600), (40, 632), (320, 660)],
    'the guard room, RED taken': [(320, 660), (128, 1150), (128, 1320), (200, 1376), (600, 1376), (920, 1376), (600, 1376), (200, 1376), (128, 1320), (128, 1150), (320, 660)],
    "RED to 102, the big run's passage": [(320, 660), (40, 632), (-368, 620), (-368, 584)],
    'the big one led and pressed THEN': T((600, -1408), (880, -1400), (1032, -1400), (600, -1408)),
    'BLUE from its room': [(-368, 600), (-760, 600), (-760, 488), (-840, 488), (-790, 488), (-760, 520), (-760, 600), (-368, 620), (40, 632), (320, 640)],
    'the yard again': [(320, 640), (320, 420), (600, 440), (720, 440)],
    'the big run': [(720, 440), (784, 400), (784, -800), (784, -1000)],
    'the crush, the brass door': [(784, -1000), (784, -1170), (880, -1170), (880, -1104), (1000, -1104)],
    'the night room': [(1000, -1104), (1168, -1104), (1168, -1000), (1296, -928)],
}
CAUSE = {1: 'the closet, key 1', 2: 'the stall, key 2', 11: 'the guard room, RED taken', 62: 'the crush, the brass door'}
WHO_IS = {1: "key 1's ambush", 2: "key 2's ambush", 11: "RED's ambush", 62: 'the last fight'}
SHOOT = 'the three shot in the pen THEN'
# WHO=come's: he stands in the hall, all its boxes round him, and the house comes, the nearest first
WAVES = {'the hall, the house comes: the kennels and the passage north': ("the kennels' run", "the kennels' passage", 'the north passage', 'the gallery'),
         "the hall, the house comes: the stalls": ('the stalls',),
         'the house comes: the north rooms': ('the lecture room', 'the surgery', 'the bone room')}
FIRST_LEGS = [YARD, 'the hall']
PARTS = {
    'guards': ["the guards' antechamber", 'the guards led THEN', 'back to the hall from the guards'],
    'stalls': ['the hall, to the stalls', 'the stalls NOW, to 103', 'the knights led THEN', 'the stalls NOW, to the stall', 'the stall, key 2', 'the hall, from the stalls'],
    'kennels': ["the kennels' passage, to 102", 'the three led THEN', 'the closet, key 1', SHOOT, 'the hall, from the kennels'],
    'RED': ['the guard room, RED taken'],
    'press': ["RED to 102, the big run's passage", 'the big one led and pressed THEN'],
}
END = ['BLUE from its room', 'the yard again', 'the big run', 'the crush, the brass door', 'the night room']
WALK = ('guards', 'stalls', 'kennels', 'RED', 'press')
ORDERS = [o for o in itertools.permutations(WALK) if o.index('guards') < o.index('RED') < o.index('press')]      # (the rest: `needs`)
# off the way: leg name: (its places, before which leg he looks in, 1 a room open to him or 2 a trick, a secret or a price)
OFFWAY = {
    'the lecture room': (('the lecture room',), 'after the hall', 1),
    'the surgery': (('the surgery',), 'after the hall', 1),
    'the gallery': (('the gallery',), 'after the hall', 1),
    "the kennels' run": (("the kennels' run",), 'after the hall', 1),
    'the bone room': (('the bone room',), 'after the hall', 1),
    'the drug cupboard': (('the drug cupboard (secret)',), 'after the hall', 2),
    "the bone room's secret": (('the bone room, its secret',), 'after the hall', 2),
    'the shelter THEN': (('the shelter THEN (secret)',), 'after the hall', 2),
    'pen 2 THEN': (('pen 2 THEN',), SHOOT, 2),
    'pen 3 THEN': (('pen 3 THEN (secret)',), SHOOT, 2),
}
PLACE_OFF = {p: n for n, (ps, *_) in OFFWAY.items() for p in ps}

def legs(o=WALK, more=0):
    out = [w.TURN] + FIRST_LEGS + (list(WAVES)[:2 if LATE else 3] if WHO == 'come' else [])
    for n, (_, at, c) in OFFWAY.items():
        if (n in more if isinstance(more, tuple) else c <= more) and at == 'after the hall': out.append(n)
    for p in o:
        out += PARTS[p]
        if WHO == 'come' and LATE and p == o[0]: out.insert(len(out) - len(PARTS[p]) + 1, list(WAVES)[2])
    out += END
    for n, (_, at, c) in OFFWAY.items():
        if (n in more if isinstance(more, tuple) else c <= more) and at in out: out.insert(out.index(at) + 1, n)
    return out

DOORS = set(); PTS = {}; OPENS = {}; HEAR = set()
def route():
    DOORS.update(i for i in range(len(g.SE)) if g.C[i] <= g.F[i])
    for n, ps in LEGS.items():
        o = PTS[n] = []; OPENS[n] = set(); a = 0
        for p, q in zip(ps, ps[1:]):
            d = math.dist(p, q); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d else a; k = max(1, int(d // 32))
            for s, l in g.cross(p, q): OPENS[n] |= {l[4], l[5]} & DOORS
            for i in range(k + 1):
                r = (p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k); o.append((r, a, g.F[g.sect(r)]))
    HEAR.update(sound((320, 660), {g.sect((320, 550))}))
def sound(p, opened=()):
    """the sectors that hear a shot at p (Doom's own spread: through every opening, over at most one line that blocks sound); `opened`: doors he has opened"""
    nb = defaultdict(list)
    for l, t in zip(g.L, g.LN):
        f, k = t[4], t[5]
        if k < 0 or f < 0 or not l.get('twosided'): continue
        lo = max(g.F[f], g.F[k]); hi = min(g.C[f] if f not in opened else 1e6, g.C[k] if k not in opened else 1e6)
        if hi > lo: b = int(bool(l.get('blocksound'))); nb[f].append((k, b)); nb[k].append((f, b))
    best = {g.sect(p): 0}; todo = [g.sect(p)]
    while todo:
        s = todo.pop()
        for k, b in nb[s]:
            c = best[s] + b
            if c < 2 and c < best.get(k, 9): best[k] = c; todo.append(k)
    return best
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

WHO = os.environ.get('WHO', 'come')
LATE = bool(int(os.environ.get('LATE', 1))); FLYERS = bool(int(os.environ.get('FLYERS', 0)))
SPEC_FOUGHT = {2311}                       # the specimens he must pay for: the three demons, shot in the pen (the solver's key X)
ALL = {}
def monsters(sk):
    if sk in ALL: return ALL[sk]
    out = ALL[sk] = []
    for i, th in enumerate(g.TH):
        am = th['type'] == 20030; k = th['arg1'] if am else th['type']
        if k not in HP or not th.get('skill%d' % sk): continue
        m = w.Mon(); m.k = k; m.x, m.y = th['x'], th['y']; m.p = area(m.x, m.y); m.cause = th['arg0'] if am else 0; m.after = th.get('arg2', 0) if am else 0
        m.tid = th.get('id', 0); m.deaf = bool(th.get('ambush')); m.spec = SPECIMENS.get(m.tid); m.hears = not am and m.tid != BONE_REVS and g.sect((m.x, m.y)) in HEAR and not m.deaf
        m.who = WHO_IS[m.cause] if am else m.spec or ('the bone room, its exhibits' if m.tid == BONE_REVS else m.p); out.append(m)
    return out
STANDS_ON_WAY = {'the yard': YARD, 'the hall': 'the hall', "the hall's east half": 'the hall, to the stalls', 'the stalls': 'the stalls NOW, to 103', "the kennels' passage": "the kennels' passage, to 102", 'the big run': 'the big run'}
def meets(n, m, who=None):
    """an ambusher at its cause's leg; a specimen where it must die; one that stands: WHO's rule, or in the place off the way he goes into"""
    who = who or WHO
    if m.cause: return CAUSE[m.cause] == n
    if m.spec: return m.tid in SPEC_FOUGHT and n == {2311: SHOOT, 2314: "the guards' antechamber", 2315: 'pen 2 THEN', 2316: 'pen 3 THEN'}.get(m.tid)
    if m.tid == BONE_REVS: return n == 'the bone room'
    if n in OFFWAY: return m.p in OFFWAY[n][0]
    if who == 'come':
        if m.k in (3005, 3006) and m.p == 'the big run' and FLYERS: return n == YARD
        if m.hears: return m.p in WAVES[n] if n in WAVES else m.p in (("the hall", "the hall's east half") if n == 'the hall' else ('the yard',) if n == YARD else ())
    if who == 'forced': return STANDS_ON_WAY.get(m.p) == n
    key = n, m.x, m.y
    if key not in w.MET: w.MET[key] = n in PTS and bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 40))
    return w.MET[key]
def things():
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8: continue
        x, y = th['x'], th['y']; at = area(x, y); v = {}
        if at in PLACE_OFF: v = {PLACE_OFF[at]: ('way', 0, 0)}         # (off the way, whatever is seen of it)
        else:
            for n in LEGS:
                e = look(n, x, y, g.F[g.sect((x, y))] + 8)
                if e: v[n] = ('way' if (e[0] or e[1] <= 200) else 'aside', e[2], e[1])
            if at == 'the hall': v.update({n: ('way', 0, 0) for n in WAVES})
            if at == 'the yard' and YARD in v: v[YARD] = ('way', *v[YARD][1:])                 # (he turns about there, among five zombies: the box of shells is 234 off)
        out.append((ty, x, y, at, v))
    return out
w.monsters, w.meets, w.SQN = monsters, meets, None
GATE_BOX = (700, 464)
def sim(o=WALK, more=0, aim=1.25, **k):
    if FLYERS: k['extra'] = (*k.get('extra', ()), (YARD, 2049)); k['gone'] = GATE_BOX
    if 'gone' in k:
        was = w.ITEMS; gone = k.pop('gone'); w.ITEMS = [t for t in was if t[1:3] != gone]
        try: return w.sim(aim=aim, **{'own': legs(o, more), **k})
        finally: w.ITEMS = was
    k.setdefault('own', legs(o, more)); return w.sim(aim=aim, **k)
def edge(**k):
    a = 1.0
    while a < 4 and sim(aim=a, **k)[0] < .5: a += .01
    return a - .01
s4 = lambda c: '/'.join(str(c[k]) for k in KINDS)
def rank(aim=1.25, **k): return sorted(((sim(o, 0, aim, **k)[0], o) for o in ORDERS), reverse=True)

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    if what == 'needs':
        sys.path.insert(0, '/tools'); import copy, solve, puzzle23 as pz
        DONE = {'guards': 'g', 'stalls': '2', 'kennels': '1X', 'RED': 'r', 'press': 'P'}      # (what he has once a part is behind him; r: he has been where RED leans)
        AT = {'guards': ('isoT', 'g'), 'stalls': ('stallT', 'k'), 'kennels': ('kenT', 'dDX'), 'press': ('bpassT', 'cP')}
        print('as it is', solve.solve(pz.PUZZLE23)[0], 'door actions', flush=True)
        for o in ORDERS:
            p = copy.deepcopy(pz.PUZZLE23); before = ''; p['keys']['r'] = 'guardN'
            for part in o:                          # each part's prize only once the part before it is done
                if part == 'RED': p['walk'] = [('anteN', 'guardN', ''.join(sorted(set('g' + before)))) if q[:2] == ('anteN', 'guardN') else q for q in p['walk']]
                elif before:
                    at, ks = AT[part]; p['walk'] += [(at, at + '+', before), (at + '+', at)]
                    for k in ks: p['keys'][k] = at + '+'
                before = DONE[part]
            a, steps, seen, stuck = solve.solve(p); print(' > '.join(o), ':', a, 'door actions,', seen, 'states', flush=True)
            if os.environ.get('STEPS'): print('\n'.join('    ' + z for z in steps))
        sys.exit()
    g.load(os.environ.get('TM', 'textmap')); route(); w.ITEMS = ITEMS = things()
    without = lambda *names: [t for t in ITEMS if t[:3] not in [BUILT[k] for k in names]]
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); MORE = int(os.environ.get('MORE', 0))
    ST = tuple(map(int, os.environ.get('START', '0,50').split(','))); FIRST = os.environ.get('FIRST', 'full'); MS = monsters(SK)
    def lie(p):
        c = Counter()
        for ty, x, y, a, v in ITEMS:
            if a == p:
                if ty in AM: c[AM[ty][0]] += AM[ty][1]
                if ty == 8: c += Counter(sh=4, bu=10, ro=1, ce=20)
        return c
    def dead(ms):
        c = Counter()
        for m in ms:
            if m.k in DR: c[DR[m.k][0]] += DR[m.k][1]
        return c
    if what == 'items':
        for ty, x, y, at, v in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            if ty in AM or ty == 8: print(at, IT[ty], (x, y), {n: (c, round(d)) for n, (c, i, d) in v.items()})
    if what == 'monsters':
        for sk in (1, 2, 3, 4): q = [m for m in monsters(sk) if not m.spec]; print('skill', sk, len(q), sum(HP[m.k] for m in q))
        for who in dict.fromkeys(m.who for m in MS):
            q = [m for m in MS if m.who == who]; f = [m for m in q if any(meets(n, m, 'seen') for n in LEGS)]; h = [m for m in q if m.hears]
            print(f"{who:30} {len(q):2} {sum(HP[m.k] for m in q):5}; seen on the way {len(f):2} {sum(HP[m.k] for m in f):5}; hear the hall's first shot {len(h):2} {dict(Counter(NM[m.k] for m in q))}",
                  dict(Counter(next(n for n in legs() if meets(n, m, 'seen')) for m in f)))
    if what == 'walk':
        o = WALK if os.environ.get('ORDER', 'walk') == 'walk' else rank()[{'worst': 0, 'best': -1}[os.environ['ORDER']]][1]
        print(' > '.join(o)); sim(o, MORE, AIM, sk=SK, start=ST, first=FIRST, chat=True)
    f = lambda z: f"{z[0]:.0f} {z[1] or ''} ends {s4(z[2])} = {worth(z[2]):.0f}"
    met = {id(m) for m in MS if any(meets(n, m, 'seen') for n in LEGS)}
    if what == 'table':
        TOT = Counter(); order_ = ['the yard', 'the hall', "the hall's east half", 'the north passage', "the guards' wing", 'the stalls', "the kennels' passage", 'the closet', 'the big run', 'the lecture room', 'the gallery', "the kennels' run", 'THEN']
        rest = sorted({a for *_, a, v in ITEMS} | {m.p for m in MS})
        for p in order_ + [q for q in rest if q not in order_]:
            c = lie(p); ms = [m for m in MS if (m.p == p and m.cause != 11 or m.cause == 11 and p == "the guards' wing") and (id(m) in met or p not in order_)]; on = p in order_ and p not in PLACE_OFF
            c0 = Counter()
            for ty, x, y, a, v in ITEMS:
                if a == p and ty in AM and any(q[0] == 'way' for n, q in v.items() if n in LEGS): c0[AM[ty][0]] += AM[ty][1]
            hp = sum(HP[m.k] for m in ms); d = dead(ms); heal = sum({2011: 10, 2012: 25, 2013: 100, 83: 200}.get(t[0], 0) for t in ITEMS if t[3] == p)
            print(f"{p:30} lies {s4(c):14} (on the way {s4(c0):13} = {worth(c0):3.0f} sh), dead {s4(d):9}; health {heal:3}; {len(ms):2} monsters {hp:5} = {hp / 70:3.0f} sh {[IT[t[0]] for t in ITEMS if t[3] == p and (t[0] in w.GUN or t[0] == 8)]} {dict(Counter(m.who for m in ms))}")
            if p in order_: TOT += c0 + d; TOT['asks'] += hp; TOT['n'] += len(ms); TOT['heal'] += heal if on else 0
        a = TOT['asks']; print('on the way', s4(TOT), f"= {worth(TOT):.0f} sh; health {TOT['heal']}; {TOT['n']} monsters {a} = {a / 70:.0f} sh; with the pistol's 500 x{(worth(TOT) * 70 + 500) / a:.2f}; shells and bullets alone x{(TOT['sh'] * 70 + TOT['bu'] * 10 + 500) / a:.2f}")
    if what == 'sim':
        for WHO in ('come', 'seen', 'forced'):
            ms = [m for r in sim()[3] for m in r[3]]; print(WHO, len(ms), 'fought on the way,', sum(HP[m.k] for m in ms))
            for first in ('full', 'shells'):
                for more, n in enumerate(('the way', 'and the open rooms', 'and the rest')):
                    print(f"  {first:6} {n:18}", ' || '.join(f"{a}: " + f(sim(WALK, more, a, first=first)) for a in (1.0, 1.25, 1.6, 2.0)), f'|| never short to {edge(more=more, first=first):.2f}', flush=True)
    if what == 'orders':
        for WHO in ('come', 'seen', 'forced'):
            for a in (1.25, 1.6, 2.0):
                q = rank(a); print(WHO, a, len(q), 'orders, short in', sum(z >= .5 for z, o in q))
                for nm, o in (('most', q[0][1]), ('least', q[-1][1]), ("the walk's", WALK)): print(f"   {nm:12} {' > '.join(o):50}", f(sim(o, 0, a)), flush=True)
            print('   never short in any order to', round(min(edge(o=o) for o in ORDERS), 2), flush=True)
    EDGE = bool(int(os.environ.get('EDGE', 0)))
    def row(n, more=0, **k):
        out = []
        for a in (1.25, 1.6):
            q = [sim(o, more, a, **k)[0] for o in ORDERS]; out.append(f"{q[ORDERS.index(WALK)]:.0f} ({min(q):.0f} to {max(q):.0f})")
        print(f"{n:70} {out[0]}, at 1.6 {out[1]}; ends at 1.25 {s4(sim(WALK, more, 1.25, **k)[2])}{"; never short in any order to %.2f" % min(edge(o=o, more=more, **k) for o in ORDERS) if EDGE else ''}", flush=True)
    if what == 'stops':
        row('the way')
        for n, (ps, *_) in OFFWAY.items():
            c = sum((lie(p) for p in ps), Counter()); q = [m for m in MS if meets(n, m)]; print(s4(c), f"= {worth(c):.0f} sh; {len(q)} monsters {sum(HP[m.k] for m in q)}"); row(n, (n,))
    if what == 'ways':
        row('the way')
        FLYERS = True; row("the big run's flyers come at him in the yard at the start"); FLYERS = False
        LATE = False; row('the north rooms come into the hall as well, before he goes on'); LATE = True
        row('the three demons left to the mancubus', less=lambda m: m.tid == 2311)
        row('the last fight fled, into the night room', less=lambda m: m.cause == 62)
        def w1(o, more=0): v = legs(o, more); i = v.index('the hall'); return v[:i] + ['the yard again', 'the big run'] + v[i:]
        for a in (1.25, 1.6): print('the big run walked first, from the yard', a, 'over the orders', [round(sim(aim=a, own=w1(o))[0]) for o in ORDERS], sim(aim=a, own=w1(WALK))[1])
        for gone, n in (((2004, 17, 2047), 'without a cell or the plasma rifle'), ((2004, 17, 2047, 2003, 2010, 2046), 'shells and bullets alone'), ((2002,), 'the chaingun not seen')):
            w.ITEMS = [t for t in ITEMS if t[0] not in gone]; row(n)
        w.ITEMS = ITEMS
        SPEC_FOUGHT.add(2314); row('the guards fought where they stand (2,700), not led'); SPEC_FOUGHT.discard(2314)
    if what == 'places':
        for WHO in ('come', 'seen'):
            for a in (1.25, 1.6):
                for n, came, cg, ft, G, h, s in sim(WALK, MORE, a)[3]:
                    if ft and sum(HP[m.k] for m in ft) > 700: hp = sum(HP[m.k] for m in ft); print(f"{WHO} {a} {n:38} in {s4(Counter(came)):15} {'+'.join(k for k in KINDS if k in cg):12} = {worth(Counter({k: q for k, q in came.items() if k in cg})):3.0f} sh he can fire; there {s4(G):14}; asks {hp} = {hp * a / 70:.0f} sh; out {s4(Counter(h))} short {s / 70:.0f}")
    if what == 'skills':
        for sk in (1, 2, 3, 4):
            for WHO in ('come', 'seen'): print('skill', sk, WHO, {a: (round(sim(WALK, 0, a, sk=sk)[0]), round(max(sim(o, 0, a, sk=sk)[0] for o in ORDERS))) for a in (1.25, 1.6)}, '(the walk, the worst order)')
    if what == 'built':
        assert all(any(t[:3] == b for t in ITEMS) for b in BUILT.values()), 'the two things are not in this TEXTMAP'
        FULL = ITEMS
        for n, gone in (('as built', ()), ('without the cell pack', ('the cell pack',)), ('without both, as first counted', tuple(BUILT))):
            w.ITEMS = ITEMS = without(*gone) if gone else FULL; print('==', n); row('the house comes')
            FLYERS = True; row("drawn to the big run's gateway at the start"); FLYERS = False
            LATE = False; row('the north rooms come into the hall as well'); LATE = True
            WHO = 'seen'; row('only those he sees'); WHO = 'come'
            for part, o in (('the stalls first', ('stalls',)), ('the kennels first', ('kennels',)), ('the guards first', ('guards',)), ('RED straight after the guards', ('guards', 'RED'))):
                q = [v for v in ORDERS if v[:len(o)] == o and (o != ('guards',) or v[1] != 'RED')]
                print(f"   {part:32} {len(q)} orders", {a: sorted({round(sim(v, 0, a)[0]) for v in q}) for a in (1.25, 1.6)})
            print('   by skill (the walk, the worst order)', {sk: {a: (round(sim(WALK, 0, a, sk=sk)[0]), round(max(sim(v, 0, a, sk=sk)[0] for v in ORDERS))) for a in (1.25, 1.6)} for sk in (1, 2, 3, 4)}, flush=True)
            ITEMS = FULL
    if what == 'mend':
        w.ITEMS = ITEMS = without(*BUILT)                       # (the map as it was counted first)
        AT = {'yard': next(t for t in ITEMS if t[0] == 2001 and t[3] == 'the yard'), 'hall': next(t for t in ITEMS if t[0] == 2002 and t[3] == 'the hall'),
              'antechamber': next(t for t in ITEMS if t[0] == 2049 and t[3] == "the guards' wing")}      # beside the shotgun; the chaingun, inside the front door; the box there
        north = lambda m: m.p in WAVES[list(WAVES)[2]]
        def show(n, new=(), less=None, base=None):
            global FLYERS
            w.ITEMS = (base or ITEMS) + [(ty, *AT[at][1:]) for at, ty in new]; row(n, less=less); FLYERS = True; row('      ... and the big run\'s flyers at the start', less=less); FLYERS = False; w.ITEMS = ITEMS
        S1, H1 = ('yard', 2049), ('hall', 2049)
        show('as it is')
        A1 = ('antechamber', 2049); PR = ('hall', 2004)
        show('1a: a plasma rifle by the chaingun', (PR,)); show('1b: and a cell pack there', (PR, ('hall', 17)))
        show('the plasma rifle in the antechamber, by its cell pack', (('antechamber', 2004),))
        show("BLUE's room's rifle moved to the chaingun", (PR,), base=[t for t in ITEMS if t[0] != 2004])
        show('2: the north rooms asleep', less=north)
        show('3: a box of shells by the chaingun in the hall', (H1,)); show('   three there', (H1,) * 3); show('   a box by the shotgun in the yard, two in the hall', (S1, H1, H1))
        show('   a box in the antechamber', (A1,)); show('   two in the antechamber', (A1,) * 2); show('   three in the antechamber', (A1,) * 3)
        show('the launcher by the chaingun', (('hall', 2003),))
