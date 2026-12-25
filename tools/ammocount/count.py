import re,sys,math,json
from collections import Counter,OrderedDict,defaultdict
S=__import__('os').environ.get('AMMO_S') or ('/tmp/doomer-scratch/ajar/map30-ammo-count' if len(sys.argv)<2 else sys.argv[1])      # S/w/textmap: the map's TEXTMAP lump
t=open(S+'/w/textmap').read()
V=[];L=[];SD=[];SE=[];TH=[]
def props(b):
    d={}
    for p in b.split(';'):
        if '=' in p:
            k,v=p.split('=',1); v=v.strip()
            d[k.strip()]= v[1:-1] if v[:1]=='"' else True if v=='true' else False if v=='false' else float(v) if '.' in v else int(v)
    return d
for m in re.finditer(r'(vertex|linedef|sidedef|sector|thing)\s*\{([^}]*)\}',t):
    {'vertex':V,'linedef':L,'sidedef':SD,'sector':SE,'thing':TH}[m[1]].append(props(m[2]))

LN=[]   # (x1,y1,x2,y2,front,back,one,oplow,ophigh,blocks)
grid=defaultdict(list); G=256
def sec(l,k):
    s=l.get(k,-1); return SD[s]['sector'] if s>=0 else -1
F=[s.get('heightfloor',0) for s in SE]; C=[s.get('heightceiling',0) for s in SE]
for i,l in enumerate(L):
    a,b=V[l['v1']],V[l['v2']]; f,k=sec(l,'sidefront'),sec(l,'sideback')
    one=not l.get('twosided') or k<0 or bool(l.get('blocksight'))
    lo,hi=(max(F[f],F[k]),min(C[f],C[k])) if k>=0 else (0,0)
    bl=bool(l.get('blocking') or l.get('blockeverything') or l.get('blockplayers'))
    LN.append((a['x'],a['y'],b['x'],b['y'],f,k,one,lo,hi,bl))
    for gx in range(int(min(a['x'],b['x'])//G),int(max(a['x'],b['x'])//G)+1):
        for gy in range(int(min(a['y'],b['y'])//G),int(max(a['y'],b['y'])//G)+1): grid[gx,gy].append(i)
def cross(p,q):
    dx,dy=q[0]-p[0],q[1]-p[1]; out=[]; seen=set()
    for gx in range(int(min(p[0],q[0])//G),int(max(p[0],q[0])//G)+1):
        for gy in range(int(min(p[1],q[1])//G),int(max(p[1],q[1])//G)+1):
            for i in grid.get((gx,gy),()):
                if i in seen: continue
                seen.add(i); l=LN[i]; ex,ey=l[2]-l[0],l[3]-l[1]; den=dx*ey-dy*ex
                if not den: continue
                wx,wy=l[0]-p[0],l[1]-p[1]; s=(wx*ey-wy*ex)/den
                if s<=1e-6 or s>=1-1e-6: continue
                u=(wx*dy-wy*dx)/den
                if 0<=u<=1: out.append((s,l))
    return out
def sect(p):
    q=(p[0]+0.013,p[1]+0.017); c=cross(q,(q[0]+900,q[1]+0.011))
    if not c: return -1
    s,l=min(c,key=lambda t:t[0]); return l[5] if l[3]>l[1] else l[4]
def sees(p,zp,q,zq):
    for s,l in cross(p,q):
        z=zp+(zq-zp)*s
        if l[6] or not l[7]<z<l[8]: return False
    return True
def walkable(p,q):
    c=sorted(cross(p,q),key=lambda t:t[0]); cur=F[sect(p)]
    for s,l in c:
        if l[6] or l[9]: return False
        if abs(F[l[4]]-F[l[5]])>24 or l[8]-l[7]<56: return False
    return True
OFF=8192; AY=-8192
TM=[('AFTER',AY),('NOW',0),('THEN',OFF),('BEFORE',2*OFF)]
def timeof(y):
    return 'AFTER' if y<-5200 else 'NOW' if y<2500 else 'THEN' if y<10700 else 'BEFORE'
def Y(w): return dict(TM)[w]
def area(x,y):
    w=timeof(y); tx,ty=x+2560,y+11008; hx,hy=x+3136,y+9280; yy=y-Y(w)
    I=lambda a,b,x1,y1,x2,y2: x1<a<x2 and y1<b<y2
    if w=='AFTER':
        if I(tx,ty,1424,640,3000,1600): return w,'corridor and wings'
        if I(tx,ty,0,-300,1792,960) : return w,'stage and stalls'
        if I(tx,ty,-1000,960,1424,1900) or I(hx,hy,0,-200,2300,1400): return w,'foyer, tunnel 2, lobby'
        if I(hx,hy,-1408,-200,0,1400): return w,'hotel hall'
        if I(hx,hy,-2100,-200,-1408,1400): return w,'dining, kitchen'
        if tx<0 and I(tx,ty,-400,-300,1,960): return w,'stage and stalls'
    if x<1400 and yy>-1300 and w!='AFTER' or x>3400 or x<-200: return w,'elsewhere'
    if 2490<x<3000:
        for n,(a,b) in {'X1':(-256,0),'X2':(-1056,-704),'X3':(-1776,-1400)}.items():
            if a<=yy<=b: return w,n
    if yy>-230: return w,'square'
    if x>2380 and yy<-3000: return w,'market'
    if 1100<x<1660 and yy<-3000: return w,'auditorium'
    if 1660<=x<2060 and yy<-3000: return w,'front and foyer'
    if x<2040: return w,'lane, arcade'
    return w,'High Street N' if yy>-2000 else 'street before p.h.'
