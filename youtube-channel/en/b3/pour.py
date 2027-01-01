"""Shorts: how many countries fit inside one country, real shapes, true size, nothing is cut. The smallest first; every tile is dropped into the country, real 2D physics (Chipmunk), and when nothing fits any more we shake it.
python3 en/b3/pour.py NAME sim | say | cut | look T1,T2,… [COLS] [TILE] | video | audio | meta        episodes: pours.py"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tall import *
import tiles as TL,board as BO
from pours import PO
from seesaw import hx,lin_
sys.path.append(MH+"/../x06"); import cast
LN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); FLY=.42; GR=2100.
def nice(c): return LD[c]["l"].replace("|"," ")
class MP:
    """is a point inside this ring? (all points at once)"""
    def __init__(s,r): s.a=np.asarray(r,float); s.b=np.roll(s.a,-1,0)
    def contains_points(s,q):
        q=np.atleast_2d(np.asarray(q,float)); o=np.zeros(len(q),bool)
        for i in range(0,len(q),4000):
            x,y=q[i:i+4000,0][:,None],q[i:i+4000,1][:,None]; up=(s.a[:,1]>y)!=(s.b[:,1]>y); d=s.b[:,1]-s.a[:,1]; d=np.where(d==0,1e-12,d); o[i:i+4000]=((up&(x<(s.b[:,0]-s.a[:,0])*(y-s.a[:,1])/d+s.a[:,0])).sum(1)%2)==1
        return o
    def contains_point(s,p): return bool(s.contains_points([p])[0])
def simulate(name,force=False):
    """drops the tiles until the next one finds no place; → file with the way of every tile, 60 pictures a second"""
    import pymunk as pm
    e=PO[name]; f=os.environ["WORK"]+f"/pour/{name}.npz"; os.makedirs(os.path.dirname(f),exist_ok=True); D=TL.load(list(json.load(open(MH+"/../x19/people.json")))); key=json.dumps([e["of"],e["k"],e["at"],e.get("t0",2.4),e.get("rate",1.),e.get("seed",1),e.get("limit",16.),GR,11])
    if os.path.exists(f) and not force:
        z=np.load(f,allow_pickle=True)
        if str(z["key"])==key: return z
    k=e["k"]; X0,Y0=e["at"]; box=D[e["of"]]; ring=np.asarray(box["P"][0][0],float)*k+np.array([X0,Y0]); ring=BO.thin(ring,.8); inside=MP(ring); order=sorted([c for c in D if c!=e["of"]],key=lambda c:D[c]["km2"]); sp=pm.Space(); sp.gravity=(0,GR); sp.iterations=24; sp.collision_slop=.25; rg=np.random.default_rng(e.get("seed",1))
    for a,b in zip(ring,np.roll(ring,-1,0)):
        if np.hypot(*(a-b))>.01: z=pm.Segment(sp.static_body,tuple(a),tuple(b),2.5); z.friction=.12; z.elasticity=.05; sp.add(z)
    x0,y0,x1,y1=ring[:,0].min(),ring[:,1].min(),ring[:,0].max(),ring[:,1].max(); pts=rg.uniform((x0,y0),(x1,y1),(60000,2)); pts=pts[inside.contains_points(pts)]; land=box["km2"] if len(box["P"])==1 else abs(TL.sarea(np.asarray(box["P"][0][0],float)))
    B=[]; drop=[]; SUB=6; dt=1/60/SUB; F=[]; t=0.; nxt=e.get("t0",2.4); i=0; shakes=[]; full=None; until=-1.; fails=0; used=0.
    def hull(c,small=1.): return [np.asarray(h,float)*k*small for h in D[c]["hull"]]
    G=2.; gx0,gy0=x0-40,y0-40; nx,ny=int((x1-x0+80)/G)+1,int((y1-y0+80)/G)+1; paths={}; wall=skia.Path(); wall.addPoly([skia.Point(float(a),float(b)) for a,b in ring],True)
    def mask(w,h,f): q=skia.Surface(w,h); cv=q.getCanvas(); f(cv); return q.makeImageSnapshot().toarray()[:,:,0]>90
    def poly(c):
        if c not in paths:
            z=skia.Path(); [z.addPoly([skia.Point(float(a),float(b)) for a,b in h],True) for h in hull(c)]; paths[c]=z
        return paths[c]
    WH=skia.Paint(Color=skia.ColorWHITE); BL=skia.Paint(Color=skia.ColorBLACK,AntiAlias=True)
    def taken():
        """1 where there is no room: outside the country, or a tile lies there"""
        def f(cv):
            cv.clear(skia.ColorWHITE); cv.scale(1/G,1/G); cv.translate(-gx0,-gy0); cv.drawPath(wall,BL); cv.drawPath(wall,skia.Paint(Color=skia.ColorWHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
            for b,c in zip(B,order): cv.save(); cv.translate(b.position.x,b.position.y); cv.rotate(math.degrees(b.angle)); cv.drawPath(poly(c),WH); cv.restore()
        return mask(nx,ny,f)
    def place(c,angles,FT):
        """every free place for the tile in these directions (the overlap of two pictures, by Fourier): one from the upper part of them"""
        H=np.concatenate(hull(c)); r=float(np.hypot(*H.T).max()); m=int(2*r/G)+5; best=[]
        for an in angles:
            def f(cv): cv.clear(skia.ColorBLACK); cv.translate(m/2,m/2); cv.scale(1/G,1/G); cv.rotate(math.degrees(an)); cv.drawPath(poly(c),WH); cv.drawPath(poly(c),skia.Paint(Color=skia.ColorWHITE,Style=skia.Paint.kStroke_Style,StrokeWidth=2.2))
            t_=np.zeros((ny,nx),np.float32); k_=mask(m,m,f); t_[:m,:m]=k_[:ny,:nx]; o=np.fft.irfft2(FT*np.conj(np.fft.rfft2(t_)),s=(ny,nx)); Y,X=np.nonzero(o[:ny-m,:nx-m]<.5)
            if len(Y): best.append(np.stack([X,Y,np.full(len(Y),an)],1))
        if not best: return None
        q=np.concatenate(best); q=q[np.argsort(q[:,1],kind="stable")]; v=q[rg.integers(max(1,int(len(q)*e.get("top",.22))))]; return gx0+(v[0]+m/2)*G,gy0+(v[1]+m/2)*G,float(v[2])
    TMAX=e.get("limit",16.)
    while t<TMAX+6:
        F.append([(b.position.x,b.position.y,b.angle) for b in B])
        for s_ in range(SUB):
            tt=t+s_*dt
            if full is None and tt>=nxt and tt>until and i<len(order):
                c=order[i]; r=math.sqrt(D[c]["km2"])*k; FT=np.fft.rfft2(taken().astype(np.float32)); q=place(c,rg.normal(0,.3,2),FT) or place(c,np.arange(-4,5)*.13,FT) or place(c,np.arange(24)*math.pi/12,FT)
                if q:
                    m=max(.05,r*r/400); b=pm.Body(m,1); H=hull(c); I=0; b.position=(q[0],q[1]); b.angle=q[2]; P=[pm.Poly(b,[tuple(v) for v in h],radius=.5) for h in H]
                    for z in P: z.friction=.13; z.elasticity=.06; z.mass=m*z.area/max(1e-9,sum(w.area for w in P))
                    b.velocity=(0,260); sp.add(b,*P); B.append(b); drop.append(tt); used+=D[c]["km2"]; i+=1; gap=.045 if r<7 else .075 if r<30 else .10+.0011*r; nxt=tt+gap*e.get("rate",1.)
                elif fails<e.get("shakes",2): fails+=1; shakes.append(tt); until=tt+1.30
                else: full=tt
            if tt<until: u=tt-shakes[-1]; w=max(0,min(1,u/.1,(1.0-u)/.2)); sp.gravity=(w*7000*math.sin(2*math.pi*4.6*u),GR*(1+.6*w)-w*6200*max(0.,math.sin(2*math.pi*9.2*u)))
            else: sp.gravity=(0,GR)
            for b in B:
                if b.velocity.length>1500: b.velocity=b.velocity*(1500/b.velocity.length)
            sp.step(dt)
        t+=1/60
        if full is not None and t>full+e.get("tail",4.0): break
    n=len(B); A=np.full((len(F),n,3),np.nan,np.float32)
    for q,a in enumerate(F):
        if a: A[q,:len(a)]=a
    out=sum(1 for b in B if not inside.contains_point((b.position.x,b.position.y))); print(name,"countries:",n,"| full at",round(full or -1,2),"| shaken at",[round(x,2) for x in shakes],"| filled",round(used/land*100,1),"% | next:",nice(order[n]) if n<len(order) else None,"| last:",", ".join(nice(c) for c in order[max(0,n-5):n]),"| outside:",out); np.savez_compressed(f,key=key,A=A,code=np.array(order[:n]),drop=np.array(drop),full=full or t,shakes=np.array(shakes),land=land,km2=np.array([D[c]["km2"] for c in order[:n]])); return np.load(f,allow_pickle=True)
if __name__=="__main__" and sys.argv[2]=="sim": simulate(sys.argv[1],len(sys.argv)>3); sys.exit()
