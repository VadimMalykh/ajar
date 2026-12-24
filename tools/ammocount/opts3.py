exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/opts.py").read().split("show('as is')")[0])
A={P:dict(sh=16),U:dict(sh=36),C:dict(bu=50),SS:dict(sh=20)}
B3={C:dict(ro=8,rl=1)}
GW={P:dict(ro=12,rl=1)}
BOTH={P:dict(ro=12,rl=1),C:dict(ro=8,rl=1)}
def merge(*ds):
    o={}
    for d in ds:
        for k,v in d.items(): o.setdefault(k,Counter()).update(v)
    return o
import functools
def show(n,less=None,**k):
    global table
    base=table
    if less:
        def t2(sk):
            mon,sup=base(sk)
            for a,ts in less.items():
                for t in ts: mon[a].remove(t)
            return mon,sup
        table=t2
    r=[]
    for f in (1.25,1.6):
        for asd in (False,True):
            s,l=sim(3,f,aside=asd,**k); r.append(f"{s/70:.0f} [{', '.join(a.split(' ',1)[1][:12]+' '+str(round(v/70)) for a,v in l)}]")
    print(n,'\n    1.25 way',r[0],'\n    1.25 +rooms',r[1],'\n    1.6 way',r[2],'\n    1.6 +rooms',r[3]); table=base
show('as is'); show('1 supplies',extra=A); show('2 market stays',market=False); show('3a AFTER launcher out',extra=B3); show('3b NOW launcher+10 at the gateway',extra=GW); show('3 both',extra=BOTH)
FEW={X:[69,66],SS:[67,66]}
show('4 fewer X2 -HK -rev, gods -manc -rev',less=FEW)
show('2+3a',market=False,extra=B3); show('1+2',market=False,extra=A); show('1+3a',extra=merge(A,B3)); show('1 NOW part + 3a',extra=merge({P:dict(sh=16),U:dict(sh=36)},B3)); show('2+3a+NOW shells at b 20',market=False,extra=merge({U:dict(sh=20)},B3))
