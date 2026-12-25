"""per run and area: ammunition as he came in, got, spent, as he left; deaths; what he killed against what he spent"""
import re,sys,glob
from collections import Counter,OrderedDict
S=__import__('os').environ.get('AMMO_RUNS') or "/tmp/doomer-scratch/ajar/map30-ammo-count/f"      # the fought runs' folder (run1.. in it)
HP={'Zombieman':20,'ShotgunGuy':30,'DoomImp':60,'Demon':150,'Spectre':150,'ChaingunGuy':70,'HellKnight':500,'BaronOfHell':1000,'Revenant':300,'LostSoul':100,'Cacodemon':400,'Fatso':600}
PK=[(r'4 shotgun shells',(4,0,0)),(r'box of shotgun shells',(20,0,0)),(r'super shotgun',(8,0,0)),(r'the shotgun',(8,0,0)),(r'chaingun',(0,20,0)),(r'box of bullets',(0,50,0)),(r'a clip',(0,10,0)),(r'box of rockets',(0,0,5)),(r'a rocket\b',(0,0,1)),(r'rocket launcher',(0,0,2)),(r'backpack',(4,10,1))]
def kinds(s): return Counter({k:int(n) for n,k in re.findall(r'(\d+) ([A-Z]\w+)',s)})
def hp(c): return sum(HP.get(k,0)*n for k,n in c.items())
def parse(p):
    rows=[];pick=[];still=(0,50,0,0)
    for l in open(p,errors='replace'):
        if re.match(r'(Picked up|You got|You pick)',l): pick.append(l.strip())
        elif l.startswith('FOUGHT|'):
            c=l.rstrip('\n').split('|')
            sp=tuple(map(int,c[8:12])); st=tuple(map(int,c[17].split()[0].split('/')))
            k=c[12]; o=re.search(r'\((\d+) by others\)',k)
            gain=tuple(st[i]+sp[i]-still[i] for i in range(4))
            rows.append(dict(n=int(c[1]),place=c[2],at=int(c[4]),hp=c[6],sp=sp,k=kinds(k.split('(')[0]),others=int(o[1]) if o else 0,left=kinds(c[13]),hurt=c[14],flags=c[15],area=c[16],still=st,arms=c[17].split()[1:],prev=still,gain=gain,pick=pick)); still=st; pick=[]
    return rows,pick
if __name__=='__main__':
    for p in sorted(glob.glob(S+'/run*/log.txt')):
        rows,rest=parse(p); print('=====',p)
        ar=OrderedDict()
        for r in rows: ar.setdefault(r['area'],[]).append(r)
        for a,rs in ar.items():
            f=rs[0]; sp=[sum(r['sp'][i] for r in rs) for i in range(3)]
            g=[sum(r['gain'][i] for r in rs) for i in range(3)]
            nom=[0,0,0]; names=Counter()
            for r in rs:
                for q in r['pick']:
                    names[q]+=1
                    for pat,v in PK:
                        if re.search(pat,q):
                            nom=[x+y for x,y in zip(nom,v)]; break
            k=Counter()
            for r in rs: k+=r['k']
            oth=sum(r['others'] for r in rs); D=sum('DIED' in r['flags'] for r in rs)
            dry=sum('DRY' in r['flags'] for r in rs); noth=sum('NOTHING' in r['flags'] for r in rs)
            out=' '.join(re.findall(r'OUT\(([^)]*)\)',' '.join(r['flags'] for r in rs)))
            come=[f['prev'][i]+f['gain'][i] for i in range(3)]
            print(f"{a}: {len(rs)}f d{D} dry{dry} no{noth}; in(before pickups) {f['prev'][:3]} first fight {come}; got {g} (named {nom}); spent {sp} = {70*sp[0]+10*sp[1]+100*sp[2]} dmg; left {rs[-1]['still'][:3]} [{' '.join(rs[-1]['arms'])}]; killed {sum(k.values())} hp {hp(k)} ({oth} by others) {dict(k)}; OUT {out}")
            print('      took',dict(names))
        k=Counter(); 
        for r in rows: k+=r['k']
        print('TOTAL killed hp',hp(k),'others',sum(r['others'] for r in rows),'after last row',Counter(rest))
        for l in open(p,errors='replace'):
            if l.startswith('FOUGHTEND'): print(l.strip()[:420])
