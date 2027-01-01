"""Countries as loose tiles of true size and true shape, for physics: every country in its own equal-area map (so nothing is stretched), its flag on top, convex pieces for Chipmunk.
T=tile(code): .P parts (rings in km, y down, the centre of mass at 0,0), .km2, .hull (convex pieces in km), .R (radius in km); T.draw(canvas,k,…) paints it, k = units per km"""
import sys,os,math,pickle; TD=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[TD,TD+"/../x09"]
import numpy as np,skia
import board as BO
CF=BO.CACHE+"tiles.pkl"; _T={}; _OWN=None; RE=6371.0088
def own():
    global _OWN
    if _OWN is None: import geo9; keys=set(open(TD+"/../x20/codes.txt").read().split()); _OWN=geo9.countries(BO.ATLAS,keys)[0]; [_OWN.update({c:BO.merge(_OWN[c])}) for c in BO.GROW]
    return _OWN
def proj(r,c):
    """longitude, latitude → km in the equal-area map around c, y down"""
    a,b=math.radians(c[0]),math.radians(c[1]); l,f=np.radians(r[:,0])-a,np.radians(r[:,1]); q=1+math.sin(b)*np.sin(f)+math.cos(b)*np.cos(f)*np.cos(l); k=np.sqrt(2/np.maximum(q,1e-6)); return np.stack([RE*k*np.cos(f)*np.sin(l),-RE*k*(math.cos(b)*np.sin(f)-math.sin(b)*np.cos(f)*np.cos(l))],1)
def sarea(p): x,y=p[:,0],p[:,1]; return float((x*np.roll(y,-1)-y*np.roll(x,-1)).sum())/2
def centroid(p):
    x,y=p[:,0],p[:,1]; x1,y1=np.roll(x,-1),np.roll(y,-1); c=x*y1-x1*y; A=c.sum()/2; return np.array([((x+x1)*c).sum(),((y+y1)*c).sum()])/(6*A)
def middle(r):
    """middle of a ring on the globe"""
    c=np.array([r[:,0].mean(),r[:,1].mean()])
    for _ in range(4):
        m=centroid(proj(r,c)); R=RE; x,y=m[0]/R,-m[1]/R; rho=math.hypot(x,y)
        if rho<1e-7: break
        z=2*math.asin(min(1,rho/2)); b=math.radians(c[1]); la=math.asin(math.cos(z)*math.sin(b)+y*math.sin(z)*math.cos(b)/rho); lo=math.radians(c[0])+math.atan2(x*math.sin(z),rho*math.cos(b)*math.cos(z)-y*math.sin(b)*math.sin(z)); c=np.array([math.degrees(lo),math.degrees(la)])
    return c
def ears(p):
    """a simple polygon (no holes) → triangles; p runs so that its area is positive"""
    n=len(p); ix=list(range(n)); o=[]; cr=lambda a,b,c: (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); guard=0
    while len(ix)>3 and guard<20000:
        best=None
        for k in range(len(ix)):
            i,j,l=ix[k-1],ix[k],ix[(k+1)%len(ix)]; a,b,c=p[i],p[j],p[l]; z=cr(a,b,c)
            if z<=1e-9: continue
            bad=False
            for m in ix:
                if m in(i,j,l): continue
                q=p[m]
                if cr(a,b,q)>=-1e-9 and cr(b,c,q)>=-1e-9 and cr(c,a,q)>=-1e-9: bad=True; break
            if bad: continue
            e=max(np.hypot(*(a-b)),np.hypot(*(b-c)),np.hypot(*(c-a)))**2/z
            if best is None or e<best[0]: best=(e,k)
        if best is None: guard+=1; k=min(range(len(ix)),key=lambda k: abs(cr(p[ix[k-1]],p[ix[k]],p[ix[(k+1)%len(ix)]]))); ix.pop(k); continue      # nearly flat corner
        k=best[1]; o.append([ix[k-1],ix[k],ix[(k+1)%len(ix)]]); ix.pop(k); guard+=1
    if len(ix)==3: o.append(ix)
    return o
def convex(p):
    """triangles that grow together as long as the piece stays convex (Hertel-Mehlhorn)"""
    T=[list(t) for t in ears(p)]; cr=lambda a,b,c: (p[b][0]-p[a][0])*(p[c][1]-p[a][1])-(p[b][1]-p[a][1])*(p[c][0]-p[a][0]); eps=1e-6*abs(sarea(p)); ok=lambda q: len(q)<=12 and all(cr(q[i-1],q[i],q[(i+1)%len(q)])>=-eps for i in range(len(q)))
    again=True
    while again:
        again=False; E={}
        for t,q in enumerate(T):
            for i in range(len(q)): E[q[i],q[(i+1)%len(q)]]=t
        for (a,b),t in list(E.items()):
            u=E.get((b,a))
            if u is None or u<=t: continue
            q,r=T[t],T[u]; i=q.index(a); j=r.index(b); q2=q[i+1:]+q[:i+1]; r2=r[j+1:]+r[:j+1]; m=q2+r2[1:-1]      # q2 runs b … a, r2 runs a … b
            if len(set(m))==len(m) and ok(m): T[t]=m; T.pop(u); again=True; break
    return [p[np.array(q)] for q in T if abs(sarea(p[np.array(q)]))>1e-5*abs(sarea(p))]
WIDE=set("id ph jp nz gr dk bs fj sb vu my km cv mv ki fm mh pw to tv st ag kn".split())      # island countries: all larger islands belong together
def make(code,tol=.022):
    P=[p for p in own()[code] if len(p[0])>3]; A=[abs(sarea(proj(np.asarray(p[0],float),np.asarray(p[0],float).mean(0)))) for p in P]; m=int(np.argmax(A)); c=middle(np.asarray(P[m][0],float)); Q=[[proj(np.asarray(r,float),c) for r in p] for p in P]; L=math.sqrt(A[m]); near={m}; rest=[i for i in range(len(P)) if i!=m and A[i]>.012*A[m]]; grown=True
    while grown:      # islands that lie close to what is already there come along
        grown=False
        for i in rest:
            if i in near: continue
            d=min(float(np.sqrt(((Q[i][0][:,None,::max(1,1)]-Q[j][0][None])**2).sum(2).min())) if len(Q[i][0])*len(Q[j][0])<4e6 else 1e9 for j in near)
            if d<(.85 if code in WIDE else .30)*L: near.add(i); grown=True
    near=[m]+sorted(near-{m},key=lambda i:-A[i]); parts=[Q[i] for i in near]; W=np.array([abs(sarea(g[0])) for g in parts]); M=sum(w*centroid(g[0]) for w,g in zip(W,parts))/W.sum(); parts=[[r-M for r in g] for g in parts]; hull=[]
    for g in parts:
        r=g[0][:-1] if np.allclose(g[0][0],g[0][-1]) else g[0]; q=BO.thin(np.concatenate([r,r[:1]]),tol*L)[:-1]
        if len(q)<3: continue
        if sarea(q)<0: q=q[::-1]
        z=convex(q); a=sum(abs(sarea(x)) for x in z)
        if abs(a/abs(sarea(q))-1)>.02: print("!!",code,"pieces do not add up",round(a/abs(sarea(q)),3))
        hull+=z
    return dict(P=[[r.astype(np.float32) for r in g] for g in parts],km2=float(W.sum()),c=c,M=M,hull=hull,R=float(max(np.hypot(*g[0].T).max() for g in parts)))
def load(codes):
    """makes what is missing and keeps it in a file"""
    global _T
    if not _T and os.path.exists(CF): _T.update(pickle.load(open(CF,"rb")))
    miss=[c for c in codes if c not in _T]
    for c in miss: _T[c]=make(c)
    if miss: os.makedirs(BO.CACHE,exist_ok=True); pickle.dump(_T,open(CF,"wb"))
    return {c:_T[c] for c in codes}
AIM=dict(ch=(.5,.5,8.2,46.8,.74),cn=(.25,.25,96.5,35.,.62),vn=(.5,.5,105.2,21.6,.40),jp=(.5,.5,138.2,36.1,.155),pk=(.61,.5,72.3,31.,.80),bd=(.45,.5,90.3,24.,.80),la=(.5,.5,102.6,20.,.80),kp=(.36,.5,127.,40.1,.90),kr=(.5,.5,127.8,36.4,.72)); ALT=dict(np="np_t",cl="cl_t"); EDGE=dict(np="#003893")      # see b3/wrong.py
HOLY=set("sa iq ir af bn".split())      # flags with sacred words stay upright while the tile turns
class Art:
    """a tile ready to be painted: path and flag at k units per km, the middle of mass at 0,0"""
    def __init__(s,code,k,name=None,T=None):
        T=T or load([code])[code]; s.c=code; s.k=k; s.km2=T["km2"]; s.R=T["R"]*k; tol=min(.35,.03*math.sqrt(s.km2)*k); P=[[BO.thin(np.asarray(r,float)*k,tol) for r in g] for g in T["P"]]; P=[[r for j,r in enumerate(g) if len(r)>3 and (j==0 or abs(sarea(r))>6)] for g in P]; P=[g for g in P if g and len(g[0])>3]; dot=max(2.4,math.sqrt(s.km2/math.pi)*k)
        if not P or s.km2*k*k<30: P=[[np.stack([dot*np.cos(np.arange(25)*math.pi/12),dot*np.sin(np.arange(25)*math.pi/12)],1)]]      # a country of a few pixels is a dot
        s.path=BO.path(P); bb=lambda g: (float(g[0][:,0].min()),float(g[0][:,1].min()),float(g[0][:,0].max()),float(g[0][:,1].max())); B=[bb(g) for g in P]; u=(min(b[0] for b in B),min(b[1] for b in B),max(b[2] for b in B),max(b[3] for b in B)); s.box=u; nm=name or code; im=BO.flag(ALT.get(nm,nm) if nm==code else nm)
        one=code in BO.TOGETHER or len(P)==1 or (u[2]-u[0])*(u[3]-u[1])<1.5*(B[0][2]-B[0][0])*(B[0][3]-B[0][1]); q=AIM.get(nm) if nm==code else None
        if q: z=proj(np.array([[q[2],q[3]]]),T["c"])[0]-T["M"]; q=(q[0],q[1],float(z[0])*k,float(z[1])*k,q[4])
        s.paint=[(s.path,skia.Paint(AntiAlias=True,Shader=BO.sheet(im,u,nm,q)))] if one else [(BO.path([g]),skia.Paint(AntiAlias=True,Shader=BO.sheet(im,b,nm,q if j==0 else None))) for j,(g,b) in enumerate(zip(P,B))]; s.edge=EDGE.get(nm)
    def draw(s,c,lw=1.6,dark=.45,al=1.,turn=0.):
        if s.c in HOLY and abs(math.sin(turn/2))>.005: b=s.box; w,h=b[2]-b[0],b[3]-b[1]; x,y=(b[0]+b[2])/2,(b[1]+b[3])/2; c.save(); c.clipPath(s.path,skia.ClipOp.kIntersect,True); c.translate(x,y); c.rotate(-math.degrees(turn)); c.scale(1.12,1.12); c.translate(-x,-y); a=s.paint[0][1]; a.setAlphaf(al); c.drawRect(skia.Rect.MakeLTRB(b[0]-w-h,b[1]-w-h,b[2]+w+h,b[3]+w+h),a); c.restore()
        else:
            for p,a in s.paint: a.setAlphaf(al); c.drawPath(p,a)
        if s.edge: c.save(); c.clipPath(s.path,skia.ClipOp.kIntersect,True); c.drawPath(s.path,pen(s.edge,al,11)); c.restore()
        c.drawPath(s.path,pen("#0A1638",dark*al,lw*2.1)); c.drawPath(s.path,pen("#FFFFFF",.97*al,lw))
def pen(h,a=1.,w=0.):
    p=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(int(h[1:3],16)/255,int(h[3:5],16)/255,int(h[5:7],16)/255,a))
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
if __name__=="__main__":
    import time; C=sys.argv[1:] or open(TD+"/../x20/codes.txt").read().split(); t=time.time(); D=load(C); print(len(D),"tiles",round(time.time()-t,1),"s, convex pieces:",sum(len(d["hull"]) for d in D.values()),"| most:",sorted(((len(d["hull"]),c) for c,d in D.items()),reverse=True)[:8]); print({c:(len(D[c]["P"]),round(D[c]["km2"])) for c in C[:12]})
