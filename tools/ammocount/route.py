exec(open("/tmp/doomer-scratch/ajar/map30-ammo-count/count.py").read())
TP=lambda x,y:(x-2560,y-11008); HP_=lambda x,y:(x-3136,y-9280)
def street(w): y=Y(w); return [(2176,420+y),(2176,200+y),(2288,20+y),(2150,-60+y),(2150,-230+y),(2240,-230+y)]
def square(w): y=Y(w); return [(2150,-230+y),(2150,-60+y),(2288,20+y),(2176,280+y)]
def tob(w): y=Y(w); return [(2224,-3344+y),(2100,-3344+y),(1930,-3344+y),(1930,-3504+y),(1780,-3504+y),(1640,-3504+y),(1600,-3536+y),(1216,-3528+y),(1216,-3553+y)]
def fromb(w): return [(1600,-3536+Y(w))]+tob(w)[:6][::-1]
def toc(w): y=Y(w); return [(2240,-3296+y),(2380,-3296+y),(2600,-3312+y),(3150,-3312+y),(3150,-3424+y)]
def fromc(w): return toc(w)[:4][::-1]
A,N,T,B='AFTER','NOW','THEN','BEFORE'
R=[(0,[(2496,536+AY),(2112,640+AY),(2112,690+AY)]),
 (1,[(2112,640),(1952,400),(1952,140)]),
 (2,street(N)+tob(N)),
 (3,[(2600,-880),(2688,-800),(2688,-700),(2688,-220),(2740,-128)]),
 (5,[(2528,-200),(2528,-320),(2288,-320)]+square(N)+[(2240,640)]),
 (7,[(2240,640+OFF)]+street(T)+tob(T)),
 (8,fromb(T)+toc(T)),
 (9,[(2816,-1700+OFF),(2816,-980+OFF),(2780,-880+OFF)]),
 (11,[(2560,-976+OFF),(2288,-976+OFF)]+square(T)+[(2296,668+OFF),(2368,668+OFF)]),
 (13,[(2368,668+2*OFF),(2296,668+2*OFF)]+street(B)+toc(B)),
 (14,fromc(B)+[(2240,-1616+2*OFF),(2640,-1616+2*OFF),(2720,-1520+2*OFF)]),
 (16,[(2640,-1616+2*OFF),(2240,-1616+2*OFF),(2240,-300+2*OFF)]+square(B)),
 (20,street(A)+[(2240,-2500+AY),(2440,-2500+AY),(2440,-2144+AY),(2560,-2144+AY)]),
 (22,[TP(2240,1472),TP(2352,1472),TP(2352,1100)]),
 (23,[TP(2200,1024),TP(1632,1024),TP(1632,820)]),
 (24,[TP(1632,500),TP(1250,208),TP(904,208)]),
 (25,[TP(930,448),TP(128,448),TP(128,1150)]),
 (26,[TP(176,1500),TP(176,1808),TP(-150,1808)]),
 (27,[HP_(300,224),HP_(-1500,224),HP_(-1500,470)]),
 (28,[HP_(-1664,470),HP_(-1664,830)]),
 (29,[HP_(-1664,1248),HP_(-1500,1248)])]
PT=[]
for st,ps in R:
    for p,q in zip(ps,ps[1:]):
        d=math.dist(p,q); n=max(1,int(d//32))
        for k in range(n):
            PT.append((st,(p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n),math.atan2(q[1]-p[1],q[0]-p[0])))
    PT.append((st,ps[-1],PT[-1][2]))
PT=[(a,b,c,F[sect(b)]) for a,b,c in PT]
def look(x,y,h=8,reach=1024):
    """first (step, point, dist) seen; first seen ahead (within 45 deg); least distance; first point within 512 with a free straight way"""
    zq=F[sect((x,y))]+h; seen=ahead=take=None; least=(1e9,None); dsee=None
    for st,p,g,f in PT:
        d=math.dist(p,(x,y))
        if d>reach: continue
        if d<least[0]: least=(d,st)
        if (seen and ahead and take) : continue
        if not sees(p,f+41,(x,y),zq): continue
        if not seen: seen=(st,tuple(map(round,p)),round(d))
        a=abs((math.atan2(y-p[1],x-p[0])-g+math.pi)%(2*math.pi)-math.pi)
        if not ahead and a<math.radians(45): ahead=(st,round(d))
        if not take and d<=512 and walkable(p,(x,y)): take=(st,round(d))
    return seen,ahead,take,(round(least[0]) if least[1] is not None else None,least[1])
