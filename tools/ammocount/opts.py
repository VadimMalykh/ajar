src=open("/tmp/doomer-scratch/ajar/map30-ammo-count/sim.py").read().split("if __name__")[0]
exec(src)
P=('NOW','street before p.h.');U=('NOW','auditorium');X=('NOW','X2');FY=('NOW','front and foyer');C=('AFTER','corridor and wings');SS=('AFTER','stage and stalls');HH=('AFTER','hotel hall')
def show(n,**k):
    for f in (1.25,1.6):
        r=[]
        for asd in (False,True):
            s,l=sim(3,f,aside=asd,**k); r.append(f"{'aside taken' if asd else 'way only'}: {s/70:.0f} sh short {[(a,round(v/70)) for a,v in l]}")
        print(n,f,' || '.join(r))
show('as is')
A={P:dict(sh=16),U:dict(sh=36),C:dict(bu=50),SS:dict(sh=20)}
show('A +16 canopy(4->20) +36 auditorium(4->20, +20 by b), AFTER bullets50 to the green room, +20 stage',extra=A)
show('A2 same, NOW only',extra={P:dict(sh=16),U:dict(sh=36)})
B={P:dict(ro=7,rl=1)}
show('B launcher+5+2 at the canopy',extra=B)
B2={P:dict(ro=12,rl=1),C:dict(ro=8,rl=1)}
show('B2 launcher +10 at canopy, AFTER launcher in green room',extra=B2)
B3={C:dict(ro=8,rl=1)}
show('B3 AFTER launcher only',extra=B3)
show('C market stays in',market=False)
show('C2 market stays + B3',market=False,extra=B3)
show('A+C',market=False,extra=A)
show('half the market out',mk=0.5)
