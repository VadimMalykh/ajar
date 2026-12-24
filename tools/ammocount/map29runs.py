"""MAP29's fought runs (tools/fought.sh MAP29 52 <out>) read for the count, as runs.py and tab.py read MAP30's: python3 map29runs.py <out>
Per run and part of the day: what he held at its first fight, spent, what he left with, deaths, dry, what was killed and what he paid
for it; then what he picked up where (the log's own words, by the walk's last known place). parse() is runs.py's, copied."""
import re, sys, glob
from collections import Counter, OrderedDict
HP = {'Zombieman': 20, 'ShotgunGuy': 30, 'DoomImp': 60, 'Demon': 150, 'Spectre': 150, 'ChaingunGuy': 70, 'HellKnight': 500, 'BaronOfHell': 1000,
      'Revenant': 300, 'LostSoul': 100, 'Cacodemon': 400, 'Fatso': 600, 'Archvile': 700}
def kinds(s): return Counter({k: int(n) for n, k in re.findall(r'(\d+) ([A-Z]\w+)', s)})
def hp(c): return sum(HP.get(k, 0) * n for k, n in c.items())
def parse(p):
    rows = []; pick = []; still = (0, 50, 0, 0); at = '?'
    for l in open(p, errors='replace'):
        m = re.match(r'AJARTEST t=\d+ pos=\((-?\d+),(-?\d+)', l)
        if m: at = (int(m[1]), int(m[2]))
        if re.match(r'(Picked up|You got|You pick)', l): pick.append((l.strip(), at))
        elif l.startswith('FOUGHT|'):
            c = l.rstrip('\n').split('|'); sp = tuple(map(int, c[8:12])); st = tuple(map(int, c[17].split()[0].split('/')))
            o = re.search(r'\((\d+) by others\)', c[12])
            rows.append(dict(n=int(c[1]), place=c[2], at=int(c[4]), hp=c[6], sp=sp, k=kinds(c[12].split('(')[0]), others=int(o[1]) if o else 0, left=kinds(c[13]),
                             flags=c[15], area=c[16], still=st, gain=tuple(st[i] + sp[i] - still[i] for i in range(4)), prev=still, pick=pick)); still = st; pick = []
    return rows, pick
if __name__ == '__main__':
    for p in sorted(glob.glob(sys.argv[1] + '/run*/log.txt')):
        rows, rest = parse(p); print('=====', p); ar = OrderedDict()
        for r in rows: ar.setdefault(r['area'], []).append(r)
        for a, rs in ar.items():
            f = rs[0]; sp = [sum(r['sp'][i] for r in rs) for i in range(3)]; k = sum((r['k'] for r in rs), Counter())
            solo = [r for r in rs if r['k'] and not r['others']]; out = Counter()
            for r in rs:
                for z in re.findall(r'OUT\(([^)]*)\)', r['flags']): out += kinds(z)
            d = 70 * sp[0] + 10 * sp[1] + 100 * sp[2]
            print(f"{a}: {len(rs)}f d{sum('DIED' in r['flags'] for r in rs)} dry{sum('DRY' in r['flags'] for r in rs)} nothing{sum('NOTHING' in r['flags'] for r in rs)}; "
                  f"in {'/'.join(str(f['prev'][i] + f['gain'][i]) for i in range(3))}; got {[sum(r['gain'][i] for r in rs) for i in range(3)]}; spent {sp} = {d}; "
                  f"left {rs[-1]['still'][:3]}; killed {sum(k.values())} of {hp(k)} ({sum(r['others'] for r in rs)} by others) {dict(k)}; out {hp(out)} {dict(out)}")
            print('     took', dict(Counter(q for r in rs for q, _ in r['pick'])))
        s = [r for r in rows if r['k'] and not r['others'] and 'OUT' not in r['flags']]
        k = sum((r['k'] for r in rows), Counter()); ks = sum((r['k'] for r in s), Counter())
        d = sum(70 * r['sp'][0] + 10 * r['sp'][1] for r in rows); ds = sum(70 * r['sp'][0] + 10 * r['sp'][1] for r in s)
        print(f"TOTAL killed {hp(k)} for {d} = {d / max(1, hp(k)):.2f}; where nobody else killed {hp(ks)} for {ds} = {ds / max(1, hp(ks)):.2f}; dead after the last row's pick-ups {Counter(q for q, _ in rest)}")
        for r in rows:
            for q, at in r['pick']:
                if re.search('shell|bullet|clip|gun|rocket', q): print('   ', r['area'], q, at, end=';')
        print()
        for l in open(p, errors='replace'):
            if l.startswith('FOUGHTEND') or ': DIED of' in l: print(l.strip()[:600])
