"""MAP27's fought runs (tools/fought.sh MAP27 56 <out>) read for the count: python3 map27runs.py <out>. parse() is map29runs.py's. Per run and
part of the walk (FoughtArea's names): what he held at its first fight (shells/bullets/rockets/cells), got, spent, deaths, fights with nothing left,
what died and what he paid, what a second death took out unfought; then each death with what he held. The head of map27.py says the numbers."""
import re, sys, glob
from collections import Counter, OrderedDict
import map29runs as r
r.HP.update({'Arachnotron': 500, 'PainElemental': 400, 'Cyberdemon': 4000, 'SpiderMastermind': 3000})
for p in sorted(glob.glob(sys.argv[1] + '/run*/log.txt')):
    rows, rest = r.parse(p); print('=====', p); ar = OrderedDict()
    for q in rows: ar.setdefault(q['area'], []).append(q)
    tot = Counter()
    for a, rs in ar.items():
        f = rs[0]; sp = [sum(q['sp'][i] for q in rs) for i in range(4)]; k = sum((q['k'] for q in rs), Counter()); out = Counter()
        for q in rs:
            for z in re.findall(r'OUT\(([^)]*)\)', q['flags']): out += r.kinds(z)
        d = 70 * sp[0] + 10 * sp[1] + 100 * sp[2] + 22 * sp[3]; tot += Counter(dead=r.hp(k), paid=d, out=r.hp(out))
        print(f"{a:62} {len(rs)}f d{sum('DIED' in q['flags'] for q in rs)} n{sum('NOTHING' in q['flags'] for q in rs)}  in {'/'.join(str(f['prev'][i] + f['gain'][i]) for i in range(4)):9} "
              f"got {'/'.join(str(sum(q['gain'][i] for q in rs)) for i in range(4)):9} spent {'/'.join(map(str, sp)):9} killed {r.hp(k)} ({sum(q['others'] for q in rs)} by others) {dict(k)}  out {r.hp(out)} {dict(out)}")
    print('in all', dict(tot), '; got', [sum(q['gain'][i] for q in rows) for i in range(4)], 'spent', [sum(q['sp'][i] for q in rows) for i in range(4)])
    for q in rows:
        if 'DIED' in q['flags']: print('   died:', q['area'], 'with', '/'.join(map(str, q['still'])), q['flags'][:110])
