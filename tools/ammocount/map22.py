"""MAP22's ammunition against its monsters, as MAP29's (map29.py, whose geometry this file uses): python3 map22.py <what>
  <textmap> is TEXTMAP out of the package's maps/MAP22.wad (TM=<path>; `map22.py extract <ajar.pk3> <textmap>` writes it).
  turn       what he can hold at the turn (nobody to fight before it) and what the two waves cost
  parts      each place at its time: what lies there, its monsters, what its dead leave; and the NOW parts against their rule of 1.6
  items      every pick-up of ammunition: which visit passes it, seen before him, aside, or hidden
  monsters   every place's company at skill 3, how much of it his way meets; the numbers by skill
  walk       an order visit by visit (ORDER=best|walk|worst, AIM=1.25, MORE=1 with the optional parts, SKILL=3)
  sim        short by, in shells, every order at 1.25 and 1.6, on the way and with the optional parts; the worst aim never short
  places     what he holds coming into the three places the fought walk loses
  skills     the same shorts on the other skills
             (COME=0: NOW's standing companies stay where they stand, but for what he sees of them)
  mend       the options of PLAN.md reckoned
  needs      the door model (tools/puzzle22.py, tools/ mounted at /tools): the way out with every place he need not go to taken out
NOW's coordinates throughout; THEN is 12288 north. A shell is 70 of health, a bullet 10, a rocket 100, a cell 22 (budget.py)."""
import sys, os, math, zipfile, struct
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import map29 as g

OFF, HX, SX, TY, BY = 12288, -6400, 3200, -4480, 3168
HP = dict(g.HP); HP.update({68: 500, 20005: 60})
NM = dict(g.NM); NM.update({68: 'arachnotron', 3006: 'lost soul', 20005: 'lodger'})
AM = dict(g.AM); AM.update({2004: ('ce', 40), 2047: ('ce', 20), 17: ('ce', 100)})
IT = dict(g.IT); IT.update({2004: 'PLASMA+40', 17: 'cells 100', 2015: 'helmet'})
GUN = {2001: 'sh', 82: 'sh', 2002: 'bu', 2003: 'ro', 2004: 'ce'}
DR, D = g.DR, dict(sh=70, bu=10, ro=100, ce=22)
KINDS = ('sh', 'bu', 'ro', 'ce')
worth = lambda c: sum(D[k] * c[k] for k in KINDS) / 70

def extract(pk3, out):
    d = zipfile.ZipFile(pk3).read('maps/MAP22.wad'); n, o = struct.unpack('<ii', d[4:12])
    for i in range(n):
        p, s, nm = struct.unpack('<ii8s', d[o + 16 * i:o + 16 * i + 16])
        if nm.rstrip(b'\0') == b'TEXTMAP': open(out, 'wb').write(d[p:p + s])

# --- the places (map_dayreturn.py, AREAS; map22.zs, FoughtArea) ----------------------------------------------------------
def place(x, y):
    """(the time, the place) of a point of the map"""
    then = y > OFF / 2 - 200; y -= OFF if then else 0; w = 'THEN' if then else 'NOW'
    if x < HX + 2400: return w, 'hotel' if x > HX - 1400 else 'hotel, kitchen'
    if x > SX - 224: return w, 'station'
    if y < -2400: return w, 'theatre, foyer' if x < 640 and y > TY + 840 or x < 960 and y > -3100 else 'theatre, house' if x < 1060 else 'theatre, pit' if x < 1150 else 'theatre, stage'
    if y > BY - 320: return w, 'other stop'
    if x > 1300: return w, 'dome' if y > 1392 and x > 1650 else 'library'
    if x < -640 or x < -512 and y < -128: return w, 'museum, cellar' if x < -1176 and y < -100 else 'museum, gallery' if y > -112 else 'museum, hall'
    if y > 544: return w, 'crew room' if y > 992 and x > 0 else 'depot'
    if x > 256 and y < -216: return w, 'night room'
    return w, 'square'
SECRET = [('NOW', 'crew room')]                   # PINK's room NOW is the one secret that holds ammunition

# --- his way: map22.zs MODE 58's own points, cut into visits. (time, points, None) or (time, None, places): the whole of an optional part --
RING = [(64, -24), (64, -200), (-400, -200), (-520, 0), (-520, 220), (-192, 240), (0, 240), (470, 220), (520, 0), (470, -24), (64, -24)]
HALL = [(-580, -368), (-700, -300)]
FOYER = [(-224, TY + 1072), (176, TY + 1088)]
KEY2 = FOYER + [(176, TY + 880), (816, TY + 880), (950, TY + 680)]
BLUE = [(-224, TY + 1072), (176, TY + 1312), (176, TY + 1472), (224, TY + 1504), (512, TY + 1504), (540, TY + 1450)]
STOP2 = [(-320, BY - 24), (470, BY - 24), (470, BY + 220), (64, BY + 200)]
LIB = [(1856, 1030), (1856, 1360)]
LOBBY = [(HX + 256, 60), (HX + 128, 386), (HX + 128, 300), (HX + 40, 224), (HX - 1120, 224), (HX - 1120, 108)]
STATION = [(SX + 384, 70), (SX + 392, 466), (SX + 392, 1106), (SX + 520, 1154), (SX + 1000, 1250), (SX + 1640, 1250)]
back = lambda p: p + p[::-1][1:]
VISITS = {
    'the station': ('THEN', back(STATION), None), 'the hotel, room 106': ('THEN', back(LOBBY), None),
    'the depot THEN': ('THEN', [(0, 580), (-96, 700), (-96, 900), (-192, 930), (-192, 1064), (-96, 900), (-96, 700), (464, 640), (464, 420)], None),
    'the square THEN': ('THEN', RING, None), 'the square NOW': ('NOW', RING, None),
    'the theatre THEN': ('THEN', back(KEY2), None), 'the theatre NOW': ('NOW', back(BLUE), None),
    'the pit NOW': ('NOW', [(172, TY + 874), (256, TY + 960), (420, TY + 960), (570, TY + 960)], None),
    'the other stop NOW': ('NOW', back(STOP2), None), 'the other stop THEN': ('THEN', back(STOP2), None),
    'the library NOW': ('NOW', back(LIB), None), 'the library THEN': ('THEN', back(LIB), None),
    'the dome NOW': ('NOW', [(1856, 1440), (1856, 1500), (1990, 1500), (1990, 1736), (1700, 1736), (1440, 1732), (1440, 1352), (1640, 1352)], None),
    'the dome THEN': ('THEN', [(1856, 1440), (1856, 1500), (1720, 1500), (1700, 1736), (1440, 1732), (1440, 1352), (1640, 1352)], None),
    'the night room NOW': ('NOW', [(340, -432), (416, -330), (552, -528)], None), "the gate's east THEN": ('THEN', [(552, -500), (560, -430)], None),
    'the museum THEN, its hall': ('THEN', back(HALL), None),
    'the museum THEN, round': ('THEN', HALL + [(-1120, -300), (-1120, -400), (-1220, -400), (-1300, -480), (-1528, -480), (-1528, -140), (-1528, 176), (-1440, 176),
                                      (-1440, -40), (-868, -40), (-868, -200), (-570, -368)], None),
    'the brass door and the stair': ('THEN', [(-420, -250), (100, -200), (320, -180), (320, -296), (400, -330), (460, -432), (590, -432)], None),
    # the optional ones, the whole place
    'the museum NOW': ('NOW', None, ('museum, hall', 'museum, gallery', 'museum, cellar')), 'the depot NOW': ('NOW', None, ('depot',)),
    'the hotel NOW': ('NOW', None, ('hotel', 'hotel, kitchen')), "PINK's room NOW": ('NOW', None, ('crew room',)),
    "the museum's cellar THEN": ('THEN', None, ('museum, cellar',)), "the crew's room THEN": ('THEN', None, ('crew room',)),
}
DOOR = "the museum's door NOW"                     # (the walk opens it, looks in and goes on: what lies there he leaves)
VISITS[DOOR] = ('NOW', back([(-470, -368), (-580, -368)]), None)
TURN = '-- the turn --'
SQT, SQN = 'the square THEN', 'the square NOW'
PEACE = ['the station', 'the hotel, room 106', 'the depot THEN']
PEACE_MORE = ["the museum's cellar THEN", "the crew's room THEN"]
NOW_MORE = ['the museum NOW', SQN, 'the hotel NOW', SQN, 'the depot NOW', "PINK's room NOW", SQN]
DOME = ['the other stop NOW', 'the library NOW', 'the dome NOW', 'the library NOW', 'the other stop NOW', SQN]
GATE = ['the night room NOW', "the gate's east THEN", 'the night room NOW', SQN]
END = ['the brass door and the stair']
def order(name, more):
    """the visits in order. best: NOW first, for the arms. worst: all that can be done THEN is done before he goes NOW. walk: MODE 58's"""
    if name == 'best':
        return PEACE + (PEACE_MORE if more else []) + [TURN, SQN] + (NOW_MORE if more else []) + [SQT, 'the theatre THEN', SQT, SQN, 'the theatre NOW', SQN] + DOME + GATE + [
            SQT, 'the museum THEN, its hall', SQT] + END
    if name == 'worst':
        return PEACE + (PEACE_MORE if more else []) + [TURN, SQT, 'the theatre THEN', SQT, 'the museum THEN, its hall', SQT, SQN] + (NOW_MORE if more else []) + ['the theatre NOW', SQN] + DOME + GATE + [SQT] + END
    return (['the station', 'the depot THEN'] + (PEACE_MORE if more else []) + [TURN, SQT, SQN] + (NOW_MORE if more else []) + [SQT, 'the theatre THEN', SQT, 'the other stop THEN', 'the library THEN', 'the dome THEN',
            'the library THEN', 'the other stop THEN', SQT, SQN, 'the theatre NOW', 'the pit NOW', 'the other stop NOW', SQN] + GATE + [SQT, 'the hotel, room 106', SQT, SQN, DOOR, SQN] + DOME
            + [SQT, 'the museum THEN, round', SQT] + END)
ORDERS = ('best', 'walk', 'worst')

PTS = {}
def route():
    for n, (w, ps, _) in VISITS.items():
        if not ps: continue
        dy = OFF if w == 'THEN' else 0; o = PTS[n] = []; a = 0
        for p, q in zip(ps, ps[1:]):
            d = math.dist(p, q); a = math.atan2(q[1] - p[1], q[0] - p[0]) if d else a; k = max(1, int(d // 32))
            for i in range(k):
                r = (p[0] + (q[0] - p[0]) * i / k, p[1] + (q[1] - p[1]) * i / k + dy); o.append((r, a, g.F[g.sect(r)]))
def look(n, x, y, zq, reach=1024):
    """from visit n: [seen before him (within 45 degrees), the least distance at which it is seen, when], or None"""
    e = None
    for i, (p, a, f) in enumerate(PTS[n]):
        d = math.dist(p, (x, y))
        if d > reach or not g.sees(p, f + 41, (x, y), zq): continue
        t = abs((math.atan2(y - p[1], x - p[0]) - a + math.pi) % (2 * math.pi) - math.pi) if d > 1 else 0
        e = e or [False, 1e9, i]; e[0] = e[0] or t < math.radians(45)
        if d < e[1]: e[1:] = [d, i]
    return e

# --- the monsters -----------------------------------------------------------------------------------------------------------
class Mon:
    pass
def monsters(sk):
    out = []
    for th in g.TH:
        am = th['type'] == 20030; k = th['arg1'] if am else th['type']
        if k not in HP or not th.get('skill%d' % sk): continue
        m = Mon(); m.k = k; m.x, m.y = th['x'], th['y']; m.w, m.p = place(m.x, m.y); m.cause = th['arg0'] if am else 0; m.near = th.get('arg3', 0) if am else 0
        m.after = th.get('arg2', 0) if am else 0; m.key = th.get('arg4', 0) if am and m.cause == 64 else 0
        m.who = {65: 'the last fight', 62: "the gate's company", 12: "BLUE's ambush", 3: "the dome's ambush"}.get(m.cause) or (
            'the two waves' if m.cause == 64 and (m.w, m.p) == ('THEN', 'square') else "the hotel THEN's, come in the museum NOW" if m.cause == 64 and m.w == 'NOW' else f'{m.p} {m.w}')
        out.append(m)
    return out
COME = bool(int(os.environ.get('COME', 1)))        # NOW's standing companies come out at him, as the fought runs show (zombies and demons in the square NOW, where none stand)
def comes(m):
    """the visit at which a standing monster of a place he need not enter comes to him: the hotel's, the depot's, the theatre's foyer and house (by old RED) to the square NOW,
    woken by its fight; the theatre's pit to him in the theatre; the museum's only once its door is opened (key 1)"""
    if not COME or m.cause or m.w != 'NOW': return None
    if m.p in ('hotel', 'hotel, kitchen', 'depot', 'theatre, foyer', 'theatre, house'): return SQN
    return 'the theatre NOW' if m.p == 'theatre, pit' else DOOR if m.p.startswith('museum') else None
MET = {}
def meets(n, m):
    """does visit n bring monster m on him? An ambusher with `near`: he comes that near it and in its sight; one that stands: seen within 1024, or
    (at the other stop, in the library, the dome and the square) in the one open room with him; the last fight, the gate's and the two ambushes: by their cause"""
    key = n, m.x, m.y, m.cause
    if key in MET: return MET[key]
    w, ps, whole = VISITS[n]; r = False
    if comes(m) == n: r = True
    elif m.cause == 65: r = n in END
    elif m.cause == 62: r = n == "the gate's east THEN"
    elif m.cause == 12: r = n == 'the theatre NOW'
    elif m.cause == 3: r = n == 'the dome NOW'
    elif m.who == 'the two waves': r = n == SQT
    elif m.w == w and whole: r = m.p in whole
    elif m.w == w and m.near: r = bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 8, m.near))
    elif m.w == w: r = n[4:-4] == m.p or m.p not in ('other stop', 'library', 'dome', 'square') and bool(look(n, m.x, m.y, g.F[g.sect((m.x, m.y))] + 40))
    MET[key] = r; return r

# --- the pick-ups -----------------------------------------------------------------------------------------------------------
ASIDE_FOR = 320
def things():
    """(kind, x, y, (time, place), {visit: (class, when)}) of each: `way` seen before him within 1024 or passed within 200 in sight, `aside` seen only by turning his head"""
    out = []
    for th in g.TH:
        ty = th['type']
        if ty not in IT and ty != 8: continue
        x, y = th['x'], th['y']; at = place(x, y); v = {}
        for n, (w, ps, whole) in VISITS.items():
            if w != at[0] or n == DOOR: continue
            if whole:
                if at[1] in whole: v[n] = ('way', 0, 0)
                continue
            e = look(n, x, y, g.F[g.sect((x, y))] + 8)
            if e: v[n] = ('way' if e[0] or e[1] <= 200 else 'aside', e[2], e[1])
        out.append((ty, x, y, at, v))
    return out

# --- the way reckoned --------------------------------------------------------------------------------------------------------
def sim(name='best', more=False, aim=1.25, sk=3, start=(0, 50), extra=(), less=None, chat=False, factor=None, first='full', own=None):
    """map29.py's sim(), by an order of visits, with weapons: shells want a shotgun, rockets the launcher (at what has 300 of health or more), cells
    the plasma rifle, his own, picked up or dropped by a dead sergeant or chaingunner. He fires what he has most of for his limit (first='shells':
    shells, then bullets, then the rest). In each visit half of what he takes before the fight, the rest and the dead's after half of it. `extra`: (visit, kind) laid there.
    `less`: true for a monster left out. Before the turn nobody. Short: the health left unpaid, in shells."""
    factor = factor or {1: 1.5, 2: 1.25}.get(sk, 1)
    vs = own or order(name, more); ms = [m for m in monsters(sk) if not (less and less(m))]; items = [(ty, v) for ty, x, y, at, v in ITEMS if ty in AM or ty == 8]
    items += [(ty, {n: ('way', -1, 0)}) for n, ty in extra]
    left = list(range(len(items))); have = Counter(sh=start[0], bu=start[1], ro=0, ce=0); caps = dict(sh=50, bu=200, ro=50, ce=300); guns = {'bu'}
    turned = False; out = []; got = Counter(); waste = Counter()
    def take(i, G):
        ty = items[i][0]
        if ty == 8:
            for k in KINDS: caps[k] = dict(sh=100, bu=400, ro=100, ce=600)[k]
            q = dict(sh=4, bu=10, ro=1, ce=20)
        else: q = {AM[ty][0]: AM[ty][1]}
        if ty in GUN: guns.add(GUN[ty])
        elif ty != 8 and all(have[k] >= caps[k] for k in q): return False
        for k, n in q.items():
            n = int(n * factor); u = min(n, caps[k] - have[k]); have[k] += u; G[k] += u; waste[k] += n - u
        return True
    def spend(need, heavy):
        while need > .01:
            use = [k for k in KINDS if k in guns and have[k] > 0 and (k != 'ro' or heavy > 0)]
            if not use: break
            k = min(use, key=('sh', 'bu', 'ce', 'ro').index) if first == 'shells' else max(use, key=lambda k: have[k] / caps[k])
            n = dict(sh=1, bu=7, ro=1, ce=3)[k]; n = min(n, have[k]); have[k] -= n; need -= n * D[k]
            if k == 'ro': heavy -= 100
        return max(0, need), heavy
    for n in vs:
        if n == TURN: turned = True; out.append((n, dict(have), set(guns), [], Counter(), dict(have), 0)); continue
        fight = [m for m in ms if turned and meets(n, m)]; ms = [m for m in ms if m not in fight]
        here = sorted((i for i in left if n in items[i][1] and items[i][1][n][0] == 'way'), key=lambda i: items[i][1][n][1])
        # what lies far off this line and is passed nearer later he leaves for then
        here = [i for i in here if items[i][1][n][2] <= ASIDE_FOR or not any(z in items[i][1] and items[i][1][z][2] <= ASIDE_FOR for z in vs)]
        came = dict(have); cg = set(guns); G = Counter(); hp = sum(HP[m.k] for m in fight); need = hp * aim; heavy = sum(HP[m.k] for m in fight if HP[m.k] >= 300) * aim
        for part in (0, 1):
            for i in here[:(len(here) + 1) // 2] if part == 0 else list(here):
                if take(i, G): left.remove(i); here.remove(i)
            if part:
                for m in fight:
                    if m.k in DR:
                        k, q = DR[m.k]; u = min(int(q * factor), caps[k] - have[k]); have[k] += u; G[k] += u; waste[k] += int(q * factor) - u
                        if m.k == 9: guns.add('sh')
            if part == 0: rest, heavy = spend(need / 2, heavy / 2); need = need / 2 + rest; heavy = heavy + sum(HP[m.k] for m in fight if HP[m.k] >= 300) * aim / 2
            else: need, heavy = spend(need, heavy)
        for i in list(here):
            if take(i, G): left.remove(i)
        got += G; out.append((n, came, cg, fight, G, dict(have), need))
    if chat:
        f = lambda h: '/'.join(str(h.get(k, 0)) for k in KINDS)
        for n, came, cg, ft, G, h, s in out:
            hp = sum(HP[m.k] for m in ft)
            print(f"  {n:32} in {f(came):15} {'+'.join(k for k in KINDS if k in cg):12} got {f(G):14} asks {len(ft):2}: {hp:5} = {hp * aim / 70:4.0f} sh  out {f(h):15} short {s / 70:.0f}")
        lie = Counter(); sq = Counter()
        for i in left:
            if items[i][0] in AM: lie[AM[items[i][0]][0]] += AM[items[i][0]][1]
            if items[i][0] in AM and SQN in items[i][1]: sq[AM[items[i][0]][0]] += AM[items[i][0]][1]
        print('  got', f(got), 'spilt', f(waste), 'left lying', f(lie), 'of it seen from the square NOW', f(sq), 'asked', sum(HP[m.k] for r in out for m in r[3]), 'short', round(sum(r[6] for r in out) / 70), 'ends', f(have), '=', round(worth(have)), 'sh')
    return sum(r[6] for r in out) / 70, [(r[0], round(r[6] / 70)) for r in out if r[6] / 70 >= .5], have, out
def edge(**k):
    a = 1.0
    while a < 4 and sim(aim=a, **k)[0] < .5: a += .01
    return a - .01

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'sim'
    if what == 'extract': extract(sys.argv[2], sys.argv[3]); sys.exit()
    if what == 'needs':
        sys.path.insert(0, '/tools'); import copy, solve, puzzle22 as pz
        gone = {'hotelN', 'lobbyT', 'galleryT', 'pinkT', 'pinkN', 'museumN', 'depotN', 'stop2T', 'pitT', 'obsT', 'domeT'}
        p = copy.deepcopy(pz.PUZZLE22); p['walk'] = [w for w in p['walk'] if not gone & set(w[:2])]; p['complete'] = False
        a, steps, seen, stuck = solve.solve(p); print('without', sorted(gone), ': door actions', a, 'states', seen); print('\n'.join(steps)); sys.exit()
    g.load(os.environ.get('TM', 'textmap')); route(); ITEMS = things()
    SK = int(os.environ.get('SKILL', 3)); AIM = float(os.environ.get('AIM', 1.25)); MORE = bool(int(os.environ.get('MORE', 0)))
    MS = monsters(SK)
    def lie(at, n=None):
        c = Counter()
        for ty, x, y, a, v in ITEMS:
            if a in at:
                if ty in AM: c[AM[ty][0]] += AM[ty][1]
                if ty == 8: c += Counter(sh=4, bu=10, ro=1, ce=20)
        return c
    def dead(ms):
        c = Counter()
        for m in ms:
            if m.k in DR: c[DR[m.k][0]] += DR[m.k][1]
        return c
    s4 = lambda c: '/'.join(str(c[k]) for k in KINDS)
    if what == 'turn':
        for t in ('the two waves', 'square NOW'):
            ms = [m for m in MS if m.who == t]; hp = sum(HP[m.k] for m in ms); d = dead(ms)
            for a in sorted({m.after for m in ms}):
                q = [m for m in ms if m.after == a]; print(t, 'after', a, 's:', dict(Counter(NM[m.k] for m in q)), sum(HP[m.k] for m in q), 'its dead leave', s4(dead(q)))
            print(t, len(ms), hp, {a: round(hp * a / 70) for a in (1, 1.25, 1.6)}, 'shells; its dead leave', s4(d), round(worth(d)))
        for more in (False, True):
            r = [r for r in sim('best', more)[3] if r[0] == TURN][0]; print('at the turn,', 'with what lies off the way' if more else 'on the way', s4(Counter(r[1])), sorted(r[2]), 'worth', round(worth(Counter(r[1]))))
        p = (64, -24)                             # where he comes out of door 4 NOW: how far the arms lie, and whether he sees them from there
        for ty, x, y, at, v in ITEMS:
            if at == ('NOW', 'square') and (ty in GUN or ty in (17, 2046, 2049)): print('  from door 4 NOW:', IT[ty], (x, y), round(math.dist(p, (x, y))), 'seen' if g.sees(p, 41, (x, y), 8) else 'not seen')
        for ty, x, y, at, v in ITEMS:
            if at[0] == 'THEN': print('  ', IT[ty], at, (x, y - OFF), {n: (c, round(d)) for n, (c, i, d) in v.items()})
    if what == 'parts':
        for w in ('THEN', 'NOW'):
            for p in sorted({m.p for m in MS if m.w == w} | {a[1] for *_, a, v in ITEMS if a[0] == w}):
                ms = [m for m in MS if (m.w, m.p) == (w, p)]; c = lie([(w, p)]); hp = sum(HP[m.k] for m in ms); d = dead(ms)
                print(f"{w:4} {p:18} lies {s4(c):14} = {worth(c):3.0f} sh; {len(ms):2} monsters {hp:5} = {hp / 70:3.0f} sh, leave {s4(d)}", dict(Counter(m.who for m in ms)))
        RULE = {'the square': ('square',), 'the other stop': ('other stop',), 'the library and the dome': ('library', 'dome'), 'the museum': ('museum, hall', 'museum, gallery', 'museum, cellar'),
                'the depot': ('depot',), 'the hotel': ('hotel', 'hotel, kitchen'), 'the theatre': ('theatre, foyer', 'theatre, house', 'theatre, pit', 'theatre, stage')}
        for n, ps in RULE.items():
            ms = [m for m in MS if m.w == 'NOW' and m.p in ps]; c = lie([('NOW', p) for p in ps])
            for t, q in (('', [m for m in ms if m.cause != 64]), (" with the hotel THEN's five", ms)):
                if t and len(q) == len([m for m in ms if m.cause != 64]): continue
                hp = sum(HP[m.k] for m in q); c2 = c + dead(q); print(f"RULE {n + t:40} {len(q):2} {hp:5}  {s4(c2):16} {worth(c2) * 70:6.0f}  x{worth(c2) * 70 / hp:.2f}; without rockets and cells x{(70 * c2['sh'] + 10 * c2['bu']) / hp:.2f}")
    if what == 'items':
        for ty, x, y, at, v in sorted(ITEMS, key=lambda t: (t[3], t[0])):
            print(*at, IT[ty], (x, y - (OFF if at[0] == 'THEN' else 0)), {n: (c, round(d)) for n, (c, i, d) in v.items()})
    if what == 'monsters':
        for sk in (1, 2, 3, 4): q = monsters(sk); print('skill', sk, len(q), sum(HP[m.k] for m in q))
        for name in ORDERS:
            met = [m for r in sim(name)[3] for m in r[3]]; print(name, len(met), sum(HP[m.k] for m in met))
        best = {(m.x, m.y, m.cause) for r in sim('best')[3] for m in r[3]}; walk = {(m.x, m.y, m.cause) for r in sim('walk')[3] for m in r[3]}
        for who in dict.fromkeys(m.who for m in MS):
            q = [m for m in MS if m.who == who]; f = lambda s: [m for m in q if (m.x, m.y, m.cause) in s]
            print(f"{who:42} {len(q):2} {sum(HP[m.k] for m in q):5} on the best way {len(f(best)):2} {sum(HP[m.k] for m in f(best)):5}, the walk's {len(f(walk)):2} {sum(HP[m.k] for m in f(walk)):5}", dict(Counter(NM[m.k] for m in q)))
    if what == 'walk': sim(os.environ.get('ORDER', 'best'), MORE, AIM, SK, chat=True, first=os.environ.get('FIRST', 'full'))
    if what == 'sim':
        for first in ('full', 'shells'):
            for name in ORDERS:
                for more in (False, True):
                    print(f"{first:6} {name:5} {'more' if more else 'way '}", ' || '.join(f"{a}: {s[0]:.0f} {s[1]} ends {s4(s[2])}" for a in (1.25, 1.6) for s in (sim(name, more, a, first=first),)), f'|| never short to {edge(name=name, more=more, first=first):.2f}')
    if what == 'places':
        for name in ORDERS:
            for more in (False, True):
                for a in (1.25, 1.6):
                    seen = set()
                    for n, came, cg, ft, G, h, s in sim(name, more, a)[3]:
                        for who, t in (('the two waves', 'the square THEN at the turn'), ('square NOW', 'the square NOW'), ("BLUE's ambush", "BLUE's ambush")):
                            if who not in seen and any(m.who == who for m in ft):
                                seen.add(who); hp = sum(HP[m.k] for m in ft); print(f"{name:5} {'more' if more else 'way '} {a} {t:28} in {s4(Counter(came)):15} {'+'.join(sorted(cg)):12} = {worth(Counter({k: q for k, q in came.items() if k in cg})):3.0f} sh he can fire; there {s4(G):14}; asks {hp} = {hp * a / 70:.0f} sh; out {s4(Counter(h))} short {s / 70:.0f}")
    if what == 'mend':
        ST = 'the station'; w = order('walk', False); i = w.index(TURN)
        show = lambda n, **k: print(f'{n:66}', {(o, 'more' if m else 'way'): '/'.join(f'{sim(o, m, a, **k)[0]:.0f}' for a in (1.25, 1.6)) for o in ORDERS for m in (False, True)})
        show('as it is')
        show('1: a shotgun, 20 shells by YELLOW on the platform', extra=((ST, 2001), (ST, 2049)))
        show('1: and 50 bullets', extra=((ST, 2001), (ST, 2049), (ST, 2048)))
        show('1: a shotgun and two boxes of shells', extra=((ST, 2001), (ST, 2049), (ST, 2049)))
        wave = lambda *ks: lambda m: m.who == 'the two waves' and m.after == 30 and m.k in ks
        show('2: the second wave without its two cacodemons', less=wave(3005))
        show('2: without its cacodemons and knights', less=wave(3005, 69))
        for n, o in (("the walk's order", w), ("the walk's, NOW first after the turn", w[:i + 1] + [SQN] + w[i + 1:]), ("the walk's, key 1 and its cellar's stock before the turn", ['the station', 'the hotel, room 106', "the museum's cellar THEN"] + w[1:]),
                     ("the walk's, that and the crew's room", ['the station', 'the hotel, room 106'] + PEACE_MORE + w[1:])):
            print(f'{n:66}', [(a, round(sim(own=o, aim=a)[0]), sim(own=o, aim=a)[1]) for a in (1.25, 1.6)], f'never short to {edge(own=o):.2f}')
    if what == 'skills':
        for sk in (1, 2, 3, 4): print('skill', sk, {(n, 'more' if m else 'way', a): round(sim(n, m, a, sk)[0]) for n in ORDERS for m in (False, True) for a in (1.25, 1.6)})
