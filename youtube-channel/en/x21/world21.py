"""x21: the whole world. Equal-area map (Equal Earth, middle 11 degrees east, so that nothing is cut) with the flag of every country, the other land in gray; and the same countries on the stretched map everybody knows (Mercator).
W21() → dict(ee={code:[polygons]}, rest=[(name,polygons)], merc={…}) in units of the radius of the globe, y down; python3 world21.py draws a test picture"""
import sys,os,math,pickle; WH21=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[WH21+"/../b3",WH21+"/../x09"]
import numpy as np,skia
import board as BO
FW=os.environ["WORK"]+"/x21/world.pkl"; L0=11.; _W=None
def wrap(r): r=np.asarray(r,float).copy(); m=r[:,0].mean()-L0; r[:,0]+=360. if m<-180 else -360. if m>180 else 0.; return r
def ee(r):
    """Equal Earth: longitude, latitude → x, y (y down)"""
    A1,A2,A3,A4=1.340264,-.081106,.000893,.003796; l=np.radians(r[:,0]-L0); th=np.arcsin(math.sqrt(3)/2*np.sin(np.radians(r[:,1]))); t2=th*th; d=3*(9*A4*t2**4+7*A3*t2**3+3*A2*t2+A1); return np.stack([2*math.sqrt(3)*l*np.cos(th)/d,-(A4*th**9+A3*th**7+A2*th**3+A1*th)],1)
def merc(r): f=np.radians(np.clip(r[:,1],-82.5,83.6)); return np.stack([np.radians(r[:,0]-L0),-np.log(np.tan(math.pi/4+f/2))],1)
def spot(lo,la,f=None): return (f or ee)(np.array([[lo,la]],float))[0]
def W21():
    global _W
    if _W is None and os.path.exists(FW): _W=pickle.load(open(FW,"rb"))
    if _W is None:
        import geo9; keys=set(open(WH21+"/../x20/codes.txt").read().split()); own,rest=geo9.countries(BO.ATLAS,keys); own.update({c:BO.merge(own[c]) for c in BO.GROW}); own["ru"]=BO.merge([[wrap(np.where(np.abs(np.asarray(r)+[[180.,0.]])<1e-6,np.asarray(r),np.asarray(r))) for r in p] for p in own["ru"]])
        def put(P,f,tol,least):
            o=[]
            for p in P:
                g=[]
                for j,r in enumerate(p):
                    q=BO.thin(f(BO.dense(wrap(r),2.)),tol)
                    if j==0 and (len(q)<4 or BO.area(q)<least): break
                    if len(q)>3 and BO.area(q)>=least: g.append(q.astype(np.float32))
                if g: o.append(g)
            return o
        def both(P): a=max(BO.area(np.asarray(p[0],float)) for p in P); least=0. if a<.9 else 1.2e-5; return put(P,ee,6e-4,least),put(P,merc,1.1e-3,least*2)
        E={c:both(P) for c,P in own.items()}; R=[(n,*both(P)) for n,P in rest]; _W=dict(ee={c:v[0] for c,v in E.items()},merc={c:v[1] for c,v in E.items()},rest=[(n,a,b) for n,a,b in R]); os.makedirs(os.path.dirname(FW),exist_ok=True); pickle.dump(_W,open(FW,"wb"))
    return _W
def frame():
    """the edge of the Equal Earth map"""
    la=np.linspace(-90,90,91); return np.concatenate([ee(np.stack([np.full(91,L0+180),la],1)),ee(np.stack([np.full(91,L0-180),la[::-1]],1))])
if __name__=="__main__":
    import tiles as TL
    D=W21(); print(len(D["ee"]),"countries",sum(len(r) for P in D["ee"].values() for g in P for r in g),"points | other land:",[(n,len(a)) for n,a,_ in D["rest"]][:40]); q=skia.Surface(1920,1080); c=q.getCanvas(); c.clear(0xFF0B2A66); k=330; c.translate(960,520); c.scale(k,k)
    z=skia.Path(); z.addPoly([skia.Point(float(a),float(b)) for a,b in frame()],True); c.drawPath(z,TL.pen("#1B58B8"))
    for n,P,_ in D["rest"]: [c.drawPath(BO.path([g]),TL.pen("#8FA6C8")) for g in P]
    for i,(n,P) in enumerate(D["ee"].items()): [c.drawPath(BO.path([g]),TL.pen("#%02X%02X%02X"%tuple(90+(i*v)%150 for v in(37,71,113)))) for g in P]; [c.drawPath(BO.path([g]),TL.pen("#FFFFFF",1,.0022)) for g in P]
    q.makeImageSnapshot().save(os.environ["WORK"]+"/x21/world.png",skia.kPNG)
