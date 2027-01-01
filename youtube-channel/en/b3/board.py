"""A map as a board of thick tiles: every country is a piece with its flag on top, and every piece can be lifted, turned over and put back.
Region maps in equal-area projection (Lambert), borders from x09/geo9.py (Natural Earth 1:10m; Crimea Ukraine, Western Sahara nobody's), flags from x20/flags20.py.
Board(region) -> .p[code] = Piece(path, box of the flag, middle, size); .rest = other land; .grid = lines of the globe"""
import sys,os,math,json,pickle; BD=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[BD,BD+"/../x09"]
import numpy as np,skia
WORK=os.environ.get("WORK",""); S_=os.environ.get("S",""); ATLAS=S_+"/dl/worldatlas/package"; FLD=WORK+"/x20/fl/"; CACHE=WORK+"/board/"
# middle of the projection, units per km, where the middle lies on the picture (1080x1920)
REG=dict(
 europe=dict(c=(13.5,52.5),k=.250,at=(548,872)),
 africa=dict(c=(17.,2.),k=.125,at=(548,872)),
 asia=dict(c=(95.,26.),k=.135,at=(540,880)),
 america=dict(c=(-83.,5.),k=.0775,at=(520,890)))
RE=6371.
def laea(lo,la,c):
    a,b=math.radians(c[0]),math.radians(c[1]); l,f=np.radians(lo)-a,np.radians(la); q=1+math.sin(b)*np.sin(f)+math.cos(b)*np.cos(f)*np.cos(l); k=np.sqrt(2/np.maximum(q,1e-6)); return RE*k*np.cos(f)*np.sin(l),RE*k*(math.cos(b)*np.sin(f)-math.sin(b)*np.cos(f)*np.cos(l)),q
def spot(region,lo,la):
    """a place on Earth → its point on the map"""
    R=REG[region]; x,y,_=laea(np.array([float(lo)]),np.array([float(la)]),R["c"]); return R["at"][0]+float(x[0])*R["k"],R["at"][1]-float(y[0])*R["k"]
def dense(r,d=1.5):
    """long straight edges get points in between, they are curves in the new map"""
    o=[r[:1]]
    for a,b in zip(r,r[1:]): n=int(max(1,np.abs(b-a).max()//d+1)); o.append(a+(b-a)*np.arange(1,n+1)[:,None]/n)
    return np.concatenate(o)
def thin(p,tol):
    """Douglas-Peucker without recursion"""
    n=len(p)
    if n<6: return p
    keep=np.zeros(n,bool); keep[[0,n-1]]=True; far=int(np.argmax(((p-p[0])**2).sum(1))); keep[far]=True; st=[(0,far),(far,n-1)]
    while st:
        a,b=st.pop()
        if b-a<2: continue
        d=p[b]-p[a]; L=math.hypot(*d); q=p[a+1:b]-p[a]; h=np.abs(q[:,0]*d[1]-q[:,1]*d[0])/L if L>1e-9 else np.hypot(q[:,0],q[:,1]); i=int(np.argmax(h))
        if h[i]>tol: keep[a+1+i]=True; st+=[(a,a+1+i),(a+1+i,b)]
    return p[keep]
def area(p): x,y=p[:,0],p[:,1]; return abs((x*np.roll(y,-1)-y*np.roll(x,-1)).sum())/2
def merge(P):
    """parts of one country that the map file lists on their own (Somaliland, Crimea, Baikonur …) grow together: edges that two parts share disappear"""
    E={}; key=lambda q: (round(float(q[0]),9),round(float(q[1]),9))
    for g in P:
        for r in g:
            K=[key(q) for q in r]
            for a,b in zip(K,K[1:]):
                if a==b: continue
                if E.get((b,a),0)>0: E[b,a]-=1
                else: E[a,b]=E.get((a,b),0)+1
    N={}
    for (a,b),n in E.items():
        if n>0: N.setdefault(a,[]).extend([b]*n)
    o=[]
    while N:
        a=next(iter(N)); r=[a]
        while r[-1] in N:
            b=N[r[-1]].pop(); N[r[-1]] or N.pop(r[-1]); r.append(b)
            if b==a: break
        if len(r)>3: o.append([np.array(r)])
    return o
GROW="so cy kz cn ua".split()
def raw(region):
    """projected rings of all countries and of the other land, kept in a file"""
    f=f"{CACHE}{region}.pkl"
    if os.path.exists(f): return pickle.load(open(f,"rb"))
    import geo9; keys=set(open(BD+"/../x20/codes.txt").read().split()); own,rest=geo9.countries(ATLAS,keys); own.update({c:merge(own[c]) for c in GROW}); R=REG[region]; X0,Y0=R["at"]; k=R["k"]; lim=(-260,-200,1340,2120)
    def put(P,small=.9):
        o=[]
        for poly in P:
            g=[]
            for j,r in enumerate(poly):
                r=dense(np.asarray(r,float)); x,y,q=laea(r[:,0],r[:,1],R["c"])
                if q.min()<.35: g=[]; break      # the other side of the globe
                p=thin(np.stack([X0+x*k,Y0-y*k],1),.16)
                if j==0 and (p[:,0].max()<lim[0] or p[:,0].min()>lim[2] or p[:,1].max()<lim[1] or p[:,1].min()>lim[3] or area(p)<small): g=[]; break
                if len(p)>3 and (j==0 or area(p)>small): g.append(p.astype(np.float32))
            if g: o.append(g)
        return o
    D=dict(own={c:put(P,.05 if sum(area(np.asarray(q[0],float)) for q in P)<.6 else .9) for c,P in own.items()},rest=[put(P) for _,P in rest]); D["own"]={c:v for c,v in D["own"].items() if v}
    G=[]
    for lo in range(-180,180,10): a=np.array([(lo,la) for la in range(-80,81,2)],float); x,y,q=laea(a[:,0],a[:,1],R["c"]); G.append((np.stack([X0+x*k,Y0-y*k],1),q>.45))
    for la in range(-80,81,10): a=np.array([(lo,la) for lo in range(-180,181,2)],float); x,y,q=laea(a[:,0],a[:,1],R["c"]); G.append((np.stack([X0+x*k,Y0-y*k],1),q>.45))
    D["grid"]=G; os.makedirs(CACHE,exist_ok=True); pickle.dump(D,open(f,"wb")); return D
def path(P):
    z=skia.Path()
    for g in P:
        for r in g: z.addPoly([skia.Point(float(x),float(y)) for x,y in r],True)
    z.setFillType(skia.PathFillType.kEvenOdd); return z
TOGETHER=set("id my jp nz gr dk bs fj sb vu hr".split())      # one flag over all the islands
class Piece:
    """one country; box: the rectangle that the flag covers (the biggest part and everything near it), far parts get a flag of their own"""
    def __init__(s,code,P,view=(0,0,1080,1920)):
        s.c=code; s.P=P; s.path=path(P); A=[area(g[0]) for g in P]; m=int(np.argmax(A)); bb=lambda g: (g[0][:,0].min(),g[0][:,1].min(),g[0][:,0].max(),g[0][:,1].max()); b=list(bb(P[m])); near=[m]; far=[]
        for i in np.argsort(A)[::-1]:
            if i==m: continue
            q=bb(P[i]); gx=max(0,q[0]-b[2],b[0]-q[2]); gy=max(0,q[1]-b[3],b[1]-q[3]); lim=.34*max(b[2]-b[0],b[3]-b[1],8)
            u=[min(b[0],q[0]),min(b[1],q[1]),max(b[2],q[2]),max(b[3],q[3])]; more=(u[2]-u[0])*(u[3]-u[1])/max(1e-6,(b[2]-b[0])*(b[3]-b[1]))
            if gx<lim and gy<lim and not(more>1.35 and A[i]>.03*A[m] and code not in TOGETHER):
                near.append(i)
                if A[i]>.02*A[m] or code in TOGETHER: b=u
            else: far.append(i)
        s.parts=[(path([P[i] for i in near]),s.clip(b,view))]+[(path([P[i]]),s.clip(bb(P[i]),view)) for i in far]; x0,y0,x1,y1=s.parts[0][1]; s.x,s.y=(x0+x1)/2,(y0+y1)/2; s.w,s.h=x1-x0,y1-y0; s.area=sum(A)
    def clip(s,b,v):
        """a country that leaves the picture shows its flag in the part that can be seen"""
        o=[max(b[0],v[0]),max(b[1],v[1]),min(b[2],v[2]),min(b[3],v[3])]; return tuple(map(float,o)) if o[2]-o[0]>12 and o[3]-o[1]>12 else tuple(map(float,b))
_F={}
def flag(name,w=900):
    """picture of a flag (x20/flags20.py or one of our fakes), w wide at most"""
    if name not in _F:
        p=f"{CACHE}fl/{name}.png"; p=p if os.path.exists(p) else FLD+name+".png"; im=skia.Image.open(p); f=min(1,w/im.width()); q=skia.Surface(max(2,round(im.width()*f)),max(2,round(im.height()*f))); q.getCanvas().drawImageRect(im,skia.Rect.MakeWH(q.width(),q.height()),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); _F[name]=q.makeImageSnapshot().withDefaultMipmaps()
    return _F[name]
BANDS=set("fr it ie be ro nl lu de at hu bg ee lv lt pl ua ru td ml gn ci ng sl ga mu ye am id mc pe co bo ar hn sv ni gt cr th om ae kw jo sd ps iq sy eg ly mg bj mw ke gm gw cm sn cd cg tz na bw ss za mz zw hu_v ly_v om_f".split()); CROSS=set("dk no se fi is by gr us my lr uy gb cu cz bs pa do to mm la_f".split())      # flags that stay themselves when they are squeezed: how much they may be
def sheet(im,b,name="",aim=None):
    """paint that lays the flag over the box b: it covers the box, and a plain flag is squeezed a little so that all of it can be seen. aim=(u,v,x,y,size): the point u,v of the flag goes to the point x,y of the map, size 1 = just covers the box"""
    w,h=b[2]-b[0],b[3]-b[1]; iw,ih=im.width(),im.height(); k=max(w/iw,h/ih)*1.005; q=2.6 if name in BANDS else 1.9 if name in CROSS else 1.14 if name=="br" else 1.0; kx=max(w/iw*1.005,k/q); ky=max(h/ih*1.005,k/q); u,v,x,y,z=aim or (.5,.5,.5,.5,1.)
    if aim: kx=ky=k*z
    x,y=(x,y) if aim else (b[0]+x*w,b[1]+y*h); m=skia.Matrix(); m.setScale(kx,ky); m.postTranslate(x-u*iw*kx,y-v*ih*ky); return im.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear),m)
class Board:
    def __init__(s,region,view=(0,0,1080,1920),only=None):
        D=raw(region); s.p={c:Piece(c,P,view) for c,P in D["own"].items() if only is None or c in only}; s.rest=path([g for P in D["rest"] for g in P]+[g for c,P in D["own"].items() if only is not None and c not in only for g in P]); s.land=path([g for q in s.p.values() for g in q.P]); s.every=skia.Path(s.land); s.every.addPath(s.rest); s.every.setFillType(skia.PathFillType.kWinding); s.grid=skia.Path()
        for p,ok in D["grid"]:
            on=False
            for (x,y),o in zip(p,ok):
                if o and -700<x<1780 and -700<y<2620: (s.grid.lineTo if on else s.grid.moveTo)(float(x),float(y)); on=True
                else: on=False
if __name__=="__main__":
    import time
    for r in (sys.argv[1:] or REG): z=time.time(); b=Board(r); print(r,len(b.p),"countries",sum(len(g) for q in b.p.values() for P in q.P for g in P),"points",round(time.time()-z,1),"s","; smallest:",", ".join(f"{q.c} {q.area:.0f}" for q in sorted(b.p.values(),key=lambda q:q.area)[:12]))
