"""Outlines to be filled by b3/pour.py, in km around their own middle (equal-area), y down: countries (mainland only), US states, South America, Africa, Greenland, Antarctica, the Moon and so on.
land(name) → dict(ring=…, holes=[…], km2=…); python3 en/b3/lands.py prints all areas"""
import sys,os,math,json,pickle; LDIR=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[LDIR,LDIR+"/../x09",LDIR+"/../x17"]
import numpy as np,skia
import tiles as TL,board as BO
FN=BO.CACHE+"lands.pkl"; _L=None
STATE=dict(texas="TX",alaska="AK",california="CA",florida="FL",montana="MT")
ROUND=dict(moon=37.94e6,pluto=17.79e6,mars=144.37e6)      # surface in square kilometers, rolled out flat as a disc
SEAS=dict(      # names in Natural Earth's table of seas, middle of the map
 pacific=(("North Pacific Ocean","South Pacific Ocean","Philippine Sea","Coral Sea","Tasman Sea","Bering Sea","Gulf of Alaska","Solomon Sea","Bismarck Sea","Bristol Bay","Luzon Strait","Great Barrier Reef","Bay of Plenty","Golfo de Panamá","Shelikhova Gulf","Cook Inlet"),(-160.,0.)),
 atlantic=(("North Atlantic Ocean","South Atlantic Ocean","Sargasso Sea","Caribbean Sea","Gulf of Mexico","Labrador Sea","Gulf of Guinea","Bay of Biscay","Gulf of Maine","Straits of Florida","Golfo San Jorge","Río de la Plata","Bahía de Campeche","Gulf of Honduras","Bay of Fundy"),(-32.,0.)),
 mediterranean=(("Mediterranean Sea","Adriatic Sea","Aegean Sea","Balearic Sea","Ionian Sea","Tyrrhenian Sea","Golfe du Lion"),(17.,37.)),
)
def outline(M):
    """the outer edge of the largest white area of a picture → ring of corner points"""
    M=np.pad(M,1); N={}; Y,X=np.nonzero(M)
    for y,x in zip(Y,X):      # every pixel side that borders on black, with the white on the right
        if not M[y-1,x]: N.setdefault((x,y),[]).append((x+1,y))
        if not M[y,x+1]: N.setdefault((x+1,y),[]).append((x+1,y+1))
        if not M[y+1,x]: N.setdefault((x+1,y+1),[]).append((x,y+1))
        if not M[y,x-1]: N.setdefault((x,y+1),[]).append((x,y))
    best=[]
    while N:
        a=next(iter(N)); r=[a]; p=a
        while True:
            L=N[p]; q=L.pop(); 
            if not L: N.pop(p)
            if q==a: break
            r.append(q); p=q
        if len(r)>len(best): best=r
    return np.array(best,float)-1
def union(P,c,px=2600):
    """many polygons (longitude, latitude) → one ring in km around c: painted as a picture, then the edge is followed"""
    R=[TL.proj(BO.dense(np.asarray(p,float),1.),c) for p in P]; a=np.concatenate(R); lo=a.min(0)-60; g=float((np.ptp(a,0)+120).max())/px; w,h=(int(v/g)+2 for v in np.ptp(a,0)+120); q=skia.Surface(w,h); cv=q.getCanvas(); cv.clear(skia.ColorBLACK); z=skia.Path()
    for r in R: z.addPoly([skia.Point(float(x),float(y)) for x,y in (r-lo)/g],True)
    z.setFillType(skia.PathFillType.kWinding); W=skia.Paint(Color=skia.ColorWHITE,AntiAlias=True)
    for r in R: y=skia.Path(); y.addPoly([skia.Point(float(a_),float(b_)) for a_,b_ in (r-lo)/g],True); cv.drawPath(y,W); cv.drawPath(y,skia.Paint(Color=skia.ColorWHITE,AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.2,StrokeJoin=skia.Paint.kRound_Join))
    from scipy import ndimage as nd
    M=q.makeImageSnapshot().toarray()[:,:,0]>127; L,n=nd.label(M); M=L==1+int(np.argmax(nd.sum(M,L,range(1,n+1)))); return BO.thin(outline(nd.binary_fill_holes(M))*g+lo,1.3*g)
def make():
    D={}; own=TL.own(); import geo9,geo17; own0,rest=geo9.countries(BO.ATLAS,set(own)); rest=dict(rest); R=json.load(open(LDIR+"/../x04/regions.json"))
    for c in own:
        t=TL.load([c])[c]; D[c]=dict(ring=np.asarray(t["P"][0][0],float),km2=abs(TL.sarea(np.asarray(t["P"][0][0],float))))
    T=json.load(open(BO.ATLAS+"/../../usatlas/package/states-10m.json")); A=geo17.arcs(T)
    for g in T["objects"]["states"]["geometries"]:
        for n,cd in STATE.items():
            if g["properties"]["name"]==geo17.NAME[cd]:
                P=[geo17.ring(A,p[0]) for p in ([g["arcs"]] if g["type"]=="Polygon" else g["arcs"])]
                if cd=="AK": P=[np.stack([np.where(p[:,0]>0,p[:,0]-360,p[:,0]),p[:,1]],1) for p in P]
                m=max(P,key=lambda p:abs(TL.sarea(TL.proj(p,p.mean(0))))); c=TL.middle(m); r=TL.proj(m,c); r=r-TL.centroid(r); D[n]=dict(ring=r,km2=abs(TL.sarea(r)),all=sum(abs(TL.sarea(TL.proj(p,c))) for p in P))
    def cont(n,codes,c,extra=()):
        P=[p[0] for q in codes for p in own[q]]+list(extra); r=union(P,c); r=r-TL.centroid(r); D[n]=dict(ring=r,km2=abs(TL.sarea(r)))
    gf=[p[0] for p in own0["fr"] if -56<np.mean(np.asarray(p[0])[:,0])<-50 and np.mean(np.asarray(p[0])[:,1])<8]
    cont("southamerica",R["South America"],(-60.,-15.),gf); cont("africa",R["Africa"],(18.,2.),[p[0] for p in rest["W. Sahara"]])
    g=max(rest["Greenland"],key=lambda p:abs(TL.sarea(TL.proj(np.asarray(p[0],float),(-42.,72.))))); c=TL.middle(np.asarray(g[0],float)); r=TL.proj(np.asarray(g[0],float),c); r-=TL.centroid(r); D["greenland"]=dict(ring=r,km2=abs(TL.sarea(r)))
    g=max(rest["Antarctica"],key=lambda p:len(p[0])); a=np.asarray(g[0],float); a=a[a[:,1]>-89.5]; r=TL.proj(a,(0.,-89.999)); r-=TL.centroid(r); D["antarctica"]=dict(ring=r,km2=abs(TL.sarea(r)))
    import shp; Q=shp.shapes(BO.S_+"/dl/marine/x/ne_50m_geography_marine_polys")
    for n,(names,c) in SEAS.items():
        P=[r for d,R_ in Q if d["name"] in names for r in R_]; miss=set(names)-{d["name"] for d,_ in Q}; assert not miss,miss; r=union(P,c); r-=TL.centroid(r); D[n]=dict(ring=r,km2=abs(TL.sarea(r)))
    for n,a in ROUND.items(): u=np.arange(180)*math.pi/90; q=math.sqrt(a/math.pi); D[n]=dict(ring=np.stack([q*np.cos(u),q*np.sin(u)],1),km2=a)
    return D
def land(n):
    global _L
    if _L is None:
        if os.path.exists(FN): _L=pickle.load(open(FN,"rb"))
        else: _L=make(); pickle.dump(_L,open(FN,"wb"))
    return _L[n]
if __name__=="__main__":
    land("fr"); print({n:round(d["km2"]/1e6,3) for n,d in _L.items() if len(n)>2}); print("lower 48",round(_L["us"]["km2"]/1e6,3)); q=skia.Surface(1500,520); c=q.getCanvas(); c.clear(0xFF0D2B66)
    for i,n in enumerate(["texas","alaska","california","pacific","southamerica","africa","greenland","antarctica","atlantic","mediterranean"]): r=_L[n]["ring"]; k=230/max(np.ptp(r[:,0]),np.ptp(r[:,1])); c.save(); c.translate(150+300*(i%5)-k*(r[:,0].max()+r[:,0].min())/2,130+260*(i//5)-k*(r[:,1].max()+r[:,1].min())/2); z=skia.Path(); z.addPoly([skia.Point(float(x*k),float(y*k)) for x,y in r],True); c.drawPath(z,TL.pen("#FFD23F")); c.drawPath(z,TL.pen("#FFFFFF",1,2)); c.restore()
    q.makeImageSnapshot().save(BO.WORK+"/pour/lands.png",skia.kPNG)
