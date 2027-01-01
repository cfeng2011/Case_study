"""x21: the whole world. Equal-area map (Equal Earth, middle 11 degrees east, so that nothing is cut) with the flag of every country, the other land in gray; the same countries on the stretched map everybody knows (Mercator); every country as a puzzle piece that flies from the pile to its place.
W21() → dict(ee={code:[polygons]}, merc={…}, rest=[(name,polygons,polygons in Mercator)], ll={code: rings in degrees}) in units of the radius of the globe, y down; python3 world21.py draws a test picture"""
import sys,os,math,pickle; WH21=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[WH21+"/../b3",WH21+"/../x09"]
import numpy as np,skia
import board as BO,tiles as TL
FW=os.environ["WORK"]+"/x21/world.pkl"; L0=11.; _W=None; RE=6371.0088
def wrap(r): r=np.asarray(r,float).copy(); m=r[:,0].mean()-L0; r[:,0]+=360. if m<-180 else -360. if m>180 else 0.; return r
def ee(r):
    """Equal Earth: longitude, latitude → x, y (y down)"""
    A1,A2,A3,A4=1.340264,-.081106,.000893,.003796; l=np.radians(r[:,0]-L0); th=np.arcsin(math.sqrt(3)/2*np.sin(np.radians(r[:,1]))); d=3*(9*A4*th**8+7*A3*th**6+3*A2*th**2+A1); return np.stack([2*math.sqrt(3)*l*np.cos(th)/d,-(A4*th**9+A3*th**7+A2*th**3+A1*th)],1)
def merc(r): f=np.radians(np.clip(r[:,1],-82.5,83.6)); return np.stack([np.radians(r[:,0]-L0),-np.log(np.tan(math.pi/4+f/2))],1)
def spot(lo,la,f=None): return (f or ee)(np.array([[lo,la]],float))[0]
def keep(p,tol):
    """which points of a ring are needed"""
    n=len(p); k=np.zeros(n,bool)
    if n<6: return ~k
    k[[0,n-1]]=True; far=int(np.argmax(((p-p[0])**2).sum(1))); k[far]=True; st=[(0,far),(far,n-1)]
    while st:
        a,b=st.pop()
        if b-a<2: continue
        d=p[b]-p[a]; L=math.hypot(*d); q=p[a+1:b]-p[a]; h=np.abs(q[:,0]*d[1]-q[:,1]*d[0])/L if L>1e-12 else np.hypot(q[:,0],q[:,1]); i=int(np.argmax(h))
        if h[i]>tol: k[a+1+i]=True; st+=[(a,a+1+i),(a+1+i,b)]
    return k
def W21():
    global _W
    if _W is None and os.path.exists(FW): _W=pickle.load(open(FW,"rb"))
    if _W is None:
        import geo9; keys=set(open(WH21+"/../x20/codes.txt").read().split()); own,rest=geo9.countries(BO.ATLAS,keys); own.update({c:BO.merge(own[c]) for c in BO.GROW}); T=TL.load(list(own))
        def put(P,f,tol,least):
            o=[]
            for p in P:
                g=[]
                for j,r in enumerate(p):
                    w=f(BO.dense(wrap(r),2.)); q=w[keep(w,tol)]
                    if j==0 and (len(q)<4 or BO.area(q)<least): break
                    if len(q)>3 and BO.area(q)>=least: g.append(q.astype(np.float32))
                if g: o.append(g)
            return o
        def pair(c,P,least):
            """every polygon twice, with the same points: as a loose tile in km and at its place on the map"""
            o=[]
            for p in P:
                g=[]
                for j,r in enumerate(p):
                    l=BO.dense(wrap(r),2.); w=ee(l); k=keep(w,6e-4); w=w[k]
                    if j==0 and (len(w)<4 or BO.area(w)<least): break
                    if len(w)>3 and BO.area(w)>=least: g.append((np.asarray(TL.proj(l[k],T[c]["c"])-T[c]["M"],np.float32),w.astype(np.float32)))
                if g: o.append(g)
            return o
        EE,ME,PA={},{},{}
        for c,P in own.items(): a=max(BO.area(np.asarray(p[0],float)) for p in P); least=0. if a<.9 else 1.2e-5; EE[c]=put(P,ee,6e-4,least); ME[c]=put(P,merc,1.1e-3,least*2); PA[c]=pair(c,P,least)
        R=[(n,put(P,ee,6e-4,1.2e-5),put(P,merc,1.1e-3,2.4e-5)) for n,P in rest]; G=dict((n,P) for n,P in rest)["Greenland"]; big_=lambda P,m: [wrap(BO.dense(np.asarray(p[0],float),1.)) for p in P if BO.area(np.asarray(p[0],float))>m]; _W=dict(ee=EE,merc=ME,pair=PA,rest=R,ll=dict(greenland=big_(G,1.),ru=big_(own["ru"],6.))); os.makedirs(os.path.dirname(FW),exist_ok=True); pickle.dump(_W,open(FW,"wb"))
    return _W
def frame():
    """the edge of the Equal Earth map"""
    la=np.linspace(-90,90,91); return np.concatenate([ee(np.stack([np.full(91,L0+180),la],1)),ee(np.stack([np.full(91,L0-180),la[::-1]],1))])
def shift(rings,c0,c1):
    """a country slides over the globe from c0 to c1 (longitude, latitude), north stays up → rings in degrees"""
    def fr(c): a,b=math.radians(c[0]),math.radians(c[1]); return np.array([[-math.sin(a),math.cos(a),0],[-math.sin(b)*math.cos(a),-math.sin(b)*math.sin(a),math.cos(b)],[math.cos(b)*math.cos(a),math.cos(b)*math.sin(a),math.sin(b)]])
    A,B=fr(c0),fr(c1); o=[]
    for r in rings: a,b=np.radians(r[:,0]),np.radians(r[:,1]); v=np.stack([np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)],1)@A.T@B; lo=np.degrees(np.unwrap(np.arctan2(v[:,1],v[:,0]))); lo+=360*round((c1[0]-lo.mean())/360); o.append(np.stack([lo,np.degrees(np.arcsin(np.clip(v[:,2],-1,1)))],1))
    return o
class Piece21:
    """a country on its way home: path(u) from the loose tile (u=0) to the place on the map (u=1), k = units per radius of the globe"""
    def __init__(s,code,k):
        s.c=code; P=W21()["pair"][code]; s.k=k; s.ka=k/RE; A=[BO.area(g[0][1]) for g in P]; m=int(np.argmax(A)) if A else 0; L=math.sqrt(A[m]) if A else 0.; near={m}; grown=True; f=.85 if code in TL.WIDE else .30; s.km2=TL.load([code])[code]["km2"]; l_=TL.load([code])[code]["c"]; s.at=spot((l_[0]-L0+180)%360+L0-180,l_[1])*k
        while grown and A:
            grown=False
            for i in range(len(P)):
                if i in near or A[i]<.012*A[m]: continue
                if min(float(np.sqrt(((P[i][0][1][:,None]-P[j][0][1][None])**2).sum(2).min())) for j in near)<f*L: near.add(i); grown=True
        s.g=[sorted((P[i] for i in near),key=lambda g:-BO.area(g[0][1]))]+[[P[i]] for i in range(len(P)) if i not in near] if A else []; s.im=BO.flag(TL.ALT.get(code,code)); s.dot=max(3.1,math.sqrt(s.km2/math.pi)*s.ka)
        s.tiny=not A or s.km2*s.ka**2<34.; s._end=None
    def shape(s,u,x=0.,y=0.,rot=0.,z=1.):
        """[(path, paint)] at u; before the end the piece lies at x,y, turned by rot and z times as large"""
        o=[]; w=u*u*(3-2*u); cs,sn=math.cos(rot)*z*s.ka,math.sin(rot)*z*s.ka
        if s.tiny: X=x+(s.at[0]-x)*w; Y=y+(s.at[1]-y)*w; r=s.dot*(z+(1-z)*w); q=skia.Path().addCircle(X,Y,r); return [(q,skia.Paint(AntiAlias=True,Shader=BO.sheet(s.im,(X-r,Y-r,X+r,Y+r),s.c,None)))]
        for g in s.g:
            R=[]
            for poly in g:
                e=[]
                for a,b in poly:
                    if u>=1: e.append(b*s.k); continue
                    p=np.stack([x+a[:,0]*cs-a[:,1]*sn,y+a[:,0]*sn+a[:,1]*cs],1); e.append(p+(b*s.k-p)*w)
                R.append(e)
            v=np.concatenate([e[0] for e in R]); box=(float(v[:,0].min()),float(v[:,1].min()),float(v[:,0].max()),float(v[:,1].max())); nm=s.c; aim=None
            if g is s.g[0] and nm in TL.AIM and u>=1: q=TL.AIM[nm]; a=spot(q[2],q[3])*s.k; aim=(q[0],q[1],float(a[0]),float(a[1]),q[4])
            o.append((BO.path(R),skia.Paint(AntiAlias=True,Shader=BO.sheet(s.im,box,nm,aim))))
        return o
    def draw(s,c,u=1.,x=0.,y=0.,rot=0.,z=1.,lw=.9,a=1.):
        L=s.shape(u,x,y,rot,z) if u<1 else s._end or s.shape(1.)
        if u>=1: s._end=L
        for p,q in L: q.setAlphaf(a); c.drawPath(p,q); c.drawPath(p,TL.pen("#0A1638",.5*a,lw*2.)); c.drawPath(p,TL.pen("#FFFFFF",.97*a,lw))
        return L
if __name__=="__main__":
    D=W21(); print(len(D["ee"]),"countries",sum(len(r) for P in D["ee"].values() for g in P for r in g),"points"); q=skia.Surface(2880,1620); c=q.getCanvas(); c.clear(0xFF0B2A66); k=330; c.scale(1.5,1.5); c.translate(960,520)
    z=skia.Path(); z.addPoly([skia.Point(float(a)*k,float(b)*k) for a,b in frame()],True); c.drawPath(z,TL.pen("#1B58B8"))
    for n,P,_ in D["rest"]: [c.drawPath(BO.path([[r*k for r in g]]),TL.pen("#8FA6C8")) for g in P]
    import time; t=time.time(); X=[Piece21(q_,k) for q_ in D["pair"]]; print("pieces",round(time.time()-t,2),"s"); t=time.time(); [p.draw(c) for p in X]; print("drawn",round(time.time()-t,2)); t=time.time(); [p.draw(c) for p in X]; print("again",round(time.time()-t,2)); X[40].draw(c,.3,-700,300,1.,1.5)
    q.makeImageSnapshot().save(os.environ["WORK"]+"/x21/world.png",skia.kPNG)
