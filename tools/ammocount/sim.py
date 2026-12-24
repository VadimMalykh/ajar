exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/bal.py").read().replace("__name__=='__main__'","False"))
# he goes the way in order; each area: takes what lies there and what its dead drop (never over 50 shells, 200 bullets), then pays f damage for a point of health.
# half of an area's own supplies are taken before its fight, half after (so that the cap bites as in play)
import itertools
def sim(sk,f,market=True,aside=False,extra={},no=(),chat=False,back=False,mk=1.0):
    mon,sup=table(sk); sh,bu,ro=0,50,0; rl=False; out=[]; short=0; msh,mbu,mro=50,200,50
    for a in ORDER:
        ms=list(mon[a]); 
        if a==('AFTER','square'): ms=[3001,3004,3001]
        hp=sum(HP[t] for t in ms); dr=Counter()
        if market and a==('NOW','street before p.h.'):
            ms+=mon['NOW','market']; hp+=mk*sum(HP[t] for t in mon['NOW','market'])
        for t in ms:
            if t in DR: dr[DR[t][0]]+=DR[t][1]
        if back and a==('NOW','front and foyer'): msh,mbu,mro=100,400,100
        if a in no: hp=0; dr=Counter()
        g=Counter(sup[a]['way'])+ (Counter(sup[a]['aside']) if aside else Counter())+Counter(extra.get(a,{}))
        if aside and a==('AFTER','corridor and wings') or extra.get(a,{}).get('rl'): rl=True
        came=(sh,bu,ro); need=hp*f; lost=0
        for part in (0,1):
            for k in ('sh','bu','ro'):
                n=(g[k]+1)//2 if part==0 else g[k]//2+dr[k]
                if k=='sh': lost+=max(0,sh+n-msh)*70; sh=min(msh,sh+n)
                if k=='bu': lost+=max(0,bu+n-mbu)*10; bu=min(mbu,bu+n)
                if k=='ro': ro=min(mro,ro+n)
            # rockets on what is heavy, shells, then bullets
            for _ in range(1):
                if rl:
                    u=min(ro,int(min(need,sum(HP[t] for t in ms if HP[t]>=300)*f)/100)); ro-=u; need-=u*100
                u=min(sh,int(need/70+.99)) if need>0 else 0; sh-=u; need-=u*70
                u=min(bu,int(need/10+.99)) if need>0 else 0; bu-=u; need-=u*10
        s=max(0,need); short+=s
        out.append((a,came,int(hp*f),(sh,bu,ro),int(s),lost))
    if chat:
        for o in out: print(f"   {o[0][0]:6}{o[0][1]:24} in {o[1]} asks {o[2]} out {o[3]} short {o[4]} ({o[4]/70:.0f} sh) lost to the cap {o[5]}")
    return short,[(' '.join(o[0]),o[4]) for o in out if o[4]>0]
if __name__=='__main__':
    for sk in (3,):
        for f in (1.0,1.25,1.6):
            for mk in (False,True):
                for asd in (False,True):
                    print(sk,f,'market out' if mk else 'market stays','aside taken' if asd else 'way only',sim(sk,f,mk,asd))
    sim(3,1.25,True,False,chat=True); print(); sim(3,1.25,True,True,chat=True)
