"""x09: borders of the 195 countries (Natural Earth 1:10m through the npm package world-atlas, public domain) as rings on the sphere.
Parts that belong to a country count (Hawaii, Alaska, French Guiana, the Canary Islands ...); territories with a government of their own (Greenland, Puerto Rico ...) do not.
Crimea counts as Ukraine and Western Sahara is nobody's (both as the United Nations see it); outlines of Morocco and Western Sahara come from world-countries (ODbL).
python3 geo9.py ATLAS   writes geo.npz (rings as unit vectors, country of each ring) and hull.txt for the simulation"""
import sys,os,json; import numpy as np
D9=os.path.dirname(os.path.abspath(__file__)); WD=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work"); S_=os.environ.get("S","/tmp/claude-0/s/791909806012/scratchpad"); WC=S_+"/dl/world-countries/package/"
ADD={"Somaliland":"so","N. Cyprus":"cy","Cyprus U.N. Buffer Zone":"cy","Baikonur":"kz","Hong Kong":"cn","Macao":"cn","USNB Guantanamo Bay":"cu","Åland":"fi"}      # parts of a country that the map file lists on their own
def around(r):
    """longitudes without a jump at the date line"""
    d=np.diff(r[:,0]); s=np.concatenate([[0],np.cumsum(np.where(d>180,-360.,np.where(d<-180,360.,0.)))]); return np.stack([r[:,0]+s,r[:,1]],1)
def rings(atlas,which="countries-10m.json"):
    """(number, name, polygons); a polygon is a list of rings (longitude, latitude), the first one is the outline"""
    d=json.load(open(atlas+"/"+which)); sc,tr=np.array(d["transform"]["scale"]),np.array(d["transform"]["translate"]); A=[np.cumsum(np.array(a,float),0)*sc+tr for a in d["arcs"]]
    def ring(ix):
        P=[]
        for i in ix: a=A[i] if i>=0 else A[~i][::-1]; P.append(a[1:] if P else a)
        return around(np.concatenate(P))
    for g in d["objects"]["countries"]["geometries"]:
        if g.get("type") is None or "arcs" not in g: continue
        M=g["arcs"] if g["type"]=="MultiPolygon" else [g["arcs"]]
        yield g.get("id"),g["properties"]["name"],[[ring(r) for r in p] for p in M]
def other(k3):
    """outlines from the second source"""
    o=[]
    for f in json.load(open(f"{WC}data/{k3}.geo.json"))["features"]: G=f["geometry"]; o+=[[around(np.array(r,float)[:,:2]) for r in p] for p in (G["coordinates"] if G["type"]=="MultiPolygon" else [G["coordinates"]])]
    return o
def num(): return {c["ccn3"]:c["cca2"].lower() for c in json.load(open(WC+"countries.json"))}      # ISO number -> our two-letter code
def countries(atlas,keys):
    """{code: polygons} for the countries of the game, and [(name, polygons)] for all other land"""
    N=num(); own={}; rest=[]
    for i,n,P in rings(atlas):
        c=ADD.get(n) or N.get(i)
        if c in keys: own.setdefault(c,[]).extend(P)
        elif n!="W. Sahara": rest.append((n,P))
    k=[p for p in own["ru"] if 32<p[0][:,0].mean()<37 and 44<p[0][:,1].mean()<46.3]; own["ua"]+=k; own["ru"]=[p for p in own["ru"] if not any(p is q for q in k)]; assert len(k)>=1
    own["ma"]=other("mar"); rest.append(("W. Sahara",other("esh")))
    # the two smallest ones are too coarse in the map file: outlines by hand between their extreme points (Vatican City: border 3.2 km; Monaco: 2.08 km2, land border 5.5 km)
    own["va"]=[[np.array([(12.4457,41.9013),(12.4456,41.9031),(12.4491,41.9057),(12.4535,41.9074),(12.4560,41.9068),(12.4583,41.9035),(12.4584,41.9016),(12.4540,41.9003),(12.4500,41.9001),(12.4457,41.9013)])]]
    own["mc"]=[[np.array([(7.4091,43.7275),(7.4091,43.7300),(7.4150,43.7365),(7.4215,43.7420),(7.4290,43.7475),(7.4380,43.7519),(7.4398,43.7497),(7.4360,43.7440),(7.4275,43.7302),(7.4200,43.7265),(7.4130,43.7247),(7.4091,43.7275)])]]
    return own,rest
def vec(a): lo,la=np.radians(a[:,0]),np.radians(a[:,1]); return np.stack([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)],1)
def band(v):
    """the rubber band around a ring: convex hull in the view from above its middle, where straight lines stay straight"""
    from scipy.spatial import ConvexHull
    m=v.mean(0); m/=np.linalg.norm(m); e=np.cross(m,[0,0,1.] if abs(m[2])<.9 else [1.,0,0]); e/=np.linalg.norm(e); f=np.cross(m,e); z=v@m; assert z.min()>.05
    q=np.stack([v@e/z,v@f/z],1); u=np.unique(q,axis=0)
    try: h=q[ConvexHull(q).vertices] if len(u)>2 else u
    except Exception: h=u
    h=h[:,:1]*e+h[:,1:]*f+m; return h/np.linalg.norm(h,axis=1)[:,None]
length=lambda h: float(np.arccos(np.clip((h*np.roll(h,-1,0)).sum(1),-1,1)).sum()*6371.0088)
if __name__=="__main__":
    F=json.load(open(D9+"/../x07/facts.json")); nm={f["c"]:f["n"] for f in F}; own,rest=countries(sys.argv[1],set(nm)); print(len(own),"of",len(F),"missing:",sorted(set(nm)-set(own))); print("not in the game:",[n for n,_ in rest]); order=[f["c"] for f in F]; R=[]; who=[]; hull=[]
    for k,c in enumerate(order):
        for p in own[c]: v=vec(p[0]); R.append(v); who.append(k); hull.append(band(v))
    np.savez_compressed(D9+"/geo.npz",order=np.array(order),who=np.array(who),n=np.array([len(r) for r in R]),pts=np.concatenate(R).astype(np.float32),hn=np.array([len(h) for h in hull]),hull=np.concatenate(hull))
    with open(os.environ.get("OUT",WD+"/x09")+"/hull.txt","w") as f: f.write(f"{len(order)} {len(hull)}\n"); [f.write(f"{k} {len(h)} "+" ".join(f"{x:.12f}" for x in h.ravel())+"\n") for k,h in zip(who,hull)]
    big={}
    for k,h in zip(who,hull): big.setdefault(order[k],[]).append(length(h))
    T=sorted(((max(v),sum(v),len(v),nm[c]) for c,v in big.items())); [print("%-28s longest band %9.1f km, all %9.1f km, %d pieces"%(a[3],a[0],a[1],a[2])) for a in T[:6]+[x for x in T if x[3] in("Morocco","Ukraine","Chile","Türkiye")]+T[-3:]]
