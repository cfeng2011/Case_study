"""x17: the 50 states as shapes (us-atlas: US Census Bureau, public domain), their neighbors, four colors, places for the letters, and the map projection (d3's geoAlbersUsa) for rivers, roads and lakes. python3 geo17.py DL OUT writes geo17.json"""
import json,math,sys,os
import numpy as np
NAMES="Alabama Alaska Arizona Arkansas California Colorado Connecticut Delaware Florida Georgia Hawaii Idaho Illinois Indiana Iowa Kansas Kentucky Louisiana Maine Maryland Massachusetts Michigan Minnesota Mississippi Missouri Montana Nebraska Nevada New_Hampshire New_Jersey New_Mexico New_York North_Carolina North_Dakota Ohio Oklahoma Oregon Pennsylvania Rhode_Island South_Carolina South_Dakota Tennessee Texas Utah Vermont Virginia Washington West_Virginia Wisconsin Wyoming".split()
CODES="AL AK AZ AR CA CO CT DE FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split()
NAME={c:n.replace("_"," ") for c,n in zip(CODES,NAMES)}
def conic(p1,p2,lam0,phi0,lam,phi):
    """Albers equal-area, unit sphere; lam0/phi0 = middle (after the turn)"""
    r=math.pi/180; s1,s2=math.sin(p1*r),math.sin(p2*r); n=(s1+s2)/2; c=1+s1*(2*n-s1); r0=math.sqrt(c)/n; rho=lambda p: np.sqrt(c-2*n*np.sin(np.asarray(p)*r))/n; th=n*np.asarray(lam)*r; return rho(phi)*np.sin(th),r0-rho(phi)*np.cos(th)
def albers(lon,lat,k=1300.,t=(487.5,305.)):
    """the lower 48 states in the same units as states-albers-10m.json"""
    x,y=conic(29.5,45.5,0,0,np.asarray(lon)+96,lat); cx,cy=conic(29.5,45.5,0,0,-.6,38.7); return t[0]+k*(x-cx),t[1]-k*(y-cy)
def arcs(T):
    if "transform" in T: s,o=T["transform"]["scale"],T["transform"]["translate"]; return [np.cumsum(np.array(a,float),0)*s+o for a in T["arcs"]]
    return [np.array(a,float) for a in T["arcs"]]
def ring(A,ix):
    o=[]
    for i in ix: a=A[i] if i>=0 else A[~i][::-1]; o.append(a if not o else a[1:])
    return np.concatenate(o)
def area(p): x,y=p[:,0],p[:,1]; return .5*float(np.sum(x*np.roll(y,-1)-np.roll(x,-1)*y))
def inside(px,py,P):
    c=False
    for p in P:
        x,y=p[:,0],p[:,1]; x2,y2=np.roll(x,-1),np.roll(y,-1); k=(y>py)!=(y2>py); c^=bool(np.sum(px<(x2[k]-x[k])*(py-y[k])/(y2[k]-y[k])+x[k])%2)
    return c
def dist(px,py,P):
    d=1e9
    for p in P: a=p; b=np.roll(p,-1,0); v=b-a; l=(v**2).sum(1)+1e-12; u=np.clip(((px-a[:,0])*v[:,0]+(py-a[:,1])*v[:,1])/l,0,1); d=min(d,float(np.sqrt(((a+v*u[:,None]-(px,py))**2).sum(1)).min()))
    return d
def pole(P):
    """the place inside a state that is farthest from its border: x, y, distance"""
    big=max(P,key=lambda p:abs(area(p))); (x0,y0),(x1,y1)=big.min(0),big.max(0); best=(-1,0,0); g=max(x1-x0,y1-y0)/24
    for x in np.arange(x0,x1,g):
        for y in np.arange(y0,y1,g):
            if inside(x,y,P): best=max(best,(dist(x,y,P),x,y))
    for _ in range(5):
        g/=2.5; d,X,Y=best
        for x in X+np.arange(-3,4)*g:
            for y in Y+np.arange(-3,4)*g:
                if inside(x,y,P): best=max(best,(dist(x,y,P),x,y))
    return best
if __name__=="__main__":
    DL,OUT=sys.argv[1:3]; T=json.load(open(DL+"/states-albers-10m.json")); A=arcs(T); IX={n.replace("_"," "):c for n,c in zip(NAMES,CODES)}; G={}; use={}
    for g in T["objects"]["states"]["geometries"]:
        c=IX.get(g["properties"]["name"])
        if not c: continue
        M=g["arcs"] if g["type"]=="MultiPolygon" else [g["arcs"]]; P=[ring(A,r) for poly in M for r in poly]; G[c]=P
        for poly in M:
            for r in poly:
                for i in r: use.setdefault(i if i>=0 else ~i,set()).add(c)
    assert len(G)==50; NB={c:set() for c in G}
    for s in use.values():
        for a in s:
            for b in s:
                if a!=b: NB[a].add(b)
    print("neighbors:",{c:len(v) for c,v in NB.items()}); print("no neighbor:",[c for c,v in NB.items() if not v],"one:",[c for c,v in NB.items() if len(v)==1],"most:",max(NB,key=lambda c:len(NB[c])))
    # four colors, as evenly used as possible (the Four Corners touch only in a point: not neighbors, but different colors look better)
    X={c:set(v) for c,v in NB.items()}
    for a,b in(("AZ","CO"),("UT","NM")): X[a].add(b); X[b].add(a)
    import random; best=None
    for seed in range(4000):
        rg=random.Random(seed); col={}; todo=set(G)
        while todo:
            c=max(todo,key=lambda c:(len({col[n] for n in X[c] if n in col}),len(X[c]),rg.random())); free=[k for k in range(4) if all(col.get(n)!=k for n in X[c])]
            if not free: break
            cnt=[sum(1 for v in col.values() if v==k) for k in range(4)]; col[c]=min(free,key=lambda k:(cnt[k],rg.random())); todo.discard(c)
        if todo: continue
        cnt=[sum(1 for v in col.values() if v==k) for k in range(4)]; q=max(cnt)-min(cnt)
        if best is None or q<best[0]: best=(q,cnt,col,seed)
        if q<=1: break
    print("four colors:",best[1],"seed",best[3]); col=best[2]; assert all(col[a]!=col[b] for a in X for b in X[a])
    PO={c:pole(P) for c,P in G.items()}; out={c:dict(rings=[[[round(float(x),2),round(float(y),2)] for x,y in p] for p in P],nb=sorted(NB[c]),col=col[c],pole=[round(float(v),2) for v in PO[c]]) for c,P in G.items()}; json.dump(out,open(OUT,"w"),separators=(",",":")); print(os.path.getsize(OUT)//1024,"KB")
    # is the projection the same as in the file? compare with the unprojected file
    U=json.load(open(DL+"/states-10m.json")); B=arcs(U)
    for g in U["objects"]["states"]["geometries"]:
        c=IX.get(g["properties"]["name"])
        if c in("CO","ME","TX"): M=g["arcs"] if g["type"]=="MultiPolygon" else [g["arcs"]]; p=max((ring(B,r) for poly in M for r in poly),key=lambda p:abs(area(p))); x,y=albers(p[:,0],p[:,1]); q=max(G[c],key=lambda p:abs(area(p))); print(c,"box by projection",np.round([x.min(),y.min(),x.max(),y.max()],1),"in the file",np.round([*q.min(0),*q.max(0)],1))
