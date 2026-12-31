"""Paper strips that bend but do not stretch (paper.cpp): build a sheet from a grid of points, cut it by switching off groups of constraints, pull it with goals, record the pictures."""
import ctypes as C,numpy as np,os,subprocess
D=os.path.dirname(os.path.abspath(__file__)); SO=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/paper.so"
if not os.path.exists(SO) or os.path.getmtime(SO)<os.path.getmtime(D+"/paper.cpp"): subprocess.check_call(["g++","-O3","-march=native","-shared","-fPIC",D+"/paper.cpp","-o",SO])
L=C.CDLL(SO); L.make.restype=C.c_void_p; L.step.restype=C.c_long; f64=lambda a:np.ascontiguousarray(a,np.float64); i32=lambda a:np.ascontiguousarray(a,np.int32); P=lambda a:a.ctypes.data_as(C.c_void_p); d_=C.c_double
class Paper:
    def __init__(s,x,strip,row,length,w=None):
        x=f64(x); s.n=len(x); s.s=C.c_void_p(L.make(s.n,P(x),P(f64(np.ones(s.n) if w is None else w)),P(i32(strip)),P(i32(row)),len(length),P(i32(length))))
    def dist(s,p,r,c=0.,g=0): p=i32(p); r=f64(np.broadcast_to(r,len(p))); L.dist(s.s,len(p),P(p),P(r),d_(c),g)
    def lin(s,p,k,c,g=0): p=i32(p); L.lin(s.s,len(p),p.shape[1],P(p),P(f64(k)),d_(c),g)
    def on(s,g,v): L.group(s.s,g,int(v))
    def goals(s,p,t,c): p=i32(p); L.goals(s.s,len(p),P(p),P(f64(t)),P(f64(np.broadcast_to(c,len(p)))))
    def opts(s,touch=0.,ex=4,floor=-1e9): L.opts(s.s,d_(touch),ex,d_(floor))
    def strips(s,strip,row,length): L.strips(s.s,P(i32(strip)),P(i32(row)),len(length),P(i32(length)))
    def push(s,f): L.push(s.s,P(f64(f)))
    def step(s,T=1/30,sub=40,damp=2.,g=0.): return L.step(s.s,d_(T),sub,d_(damp),d_(g))
    @property
    def x(s): o=np.empty((s.n,3)); L.get(s.s,P(o)); return o
    @x.setter
    def x(s,v): L.set(s.s,P(f64(v)))
def grid(s,I,hu,hv,close=True,bend=1e-4,g=0,stretch=0.):
    """constraints of a rectangular sheet: I (rows,cols) point numbers, hu along rows, hv across"""
    n,m=I.shape; N=n if close else n-1; J=np.vstack([I,I[:2]]) if close else I; k=J[:N]; k1=J[1:N+1]
    s.dist(np.stack([k.ravel(),k1.ravel()],1),hu,stretch,g); s.dist(np.stack([I[:,:-1].ravel(),I[:,1:].ravel()],1),hv,stretch,g); q=np.hypot(hu,hv); s.dist(np.stack([k[:,:-1].ravel(),k1[:,1:].ravel()],1),q,stretch,g); s.dist(np.stack([k[:,1:].ravel(),k1[:,:-1].ravel()],1),q,stretch,g)
    N2=n if close else n-2; a,b,c=J[:N2],J[1:N2+1],J[2:N2+2]; s.lin(np.stack([a.ravel(),b.ravel(),c.ravel()],1),[1,-2,1],bend,g)      # bending along
    if m>2: s.lin(np.stack([I[:,:-2].ravel(),I[:,1:-1].ravel(),I[:,2:].ravel()],1),[1,-2,1],bend*(hu/hv)**3,g); s.lin(np.stack([a[:,:-2].ravel(),a[:,2:].ravel(),c[:,:-2].ravel(),c[:,2:].ravel()],1),[1,-1,-1,1],bend*4*(hu/hv),g)
def sheet(X,cam=(0,-13,20.8),to=(0,0,0),w=300,wide=9.,cols=None):
    """quick look: strips [(rows,cols,3),…] as a shaded picture"""
    import skia; f=skia.Surface(w,int(w*1.5)); c=f.getCanvas(); c.clear(skia.Color(24,34,66)); cam=np.array(cam,float); to=np.array(to,float); F=to-cam; d0=np.linalg.norm(F); F/=d0; R=np.cross(F,[0,0,1]); R/=np.linalg.norm(R); U=np.cross(R,F); Q=[]
    for k,A in enumerate(X):
        n=len(A); q=A-cam; z=q@F; p=np.stack([w/2+q@R/z*d0/wide*w,w*.75-q@U/z*d0/wide*w],-1); B=np.roll(A,-1,0); N=np.cross(B[:,:-1]-A[:,:-1],A[:,1:]-A[:,:-1]); N/=np.linalg.norm(N,axis=-1)[...,None]+1e-12; sh=.45+.55*abs(N@np.array([-.35,-.45,.82])); pb,zb=np.roll(p,-1,0),np.roll(z,-1,0)
        for i in range(n):
            for j in range(A.shape[1]-1): h=cols(k,i,j) if cols else ((230,70,80) if i<n//2 else (70,130,240)); Q.append((z[i,j]+zb[i,j+1],[p[i,j],pb[i,j],pb[i,j+1],p[i,j+1]],[min(255,int(v*sh[i,j])) for v in h]))
    Q.sort(key=lambda q:-q[0]); a=skia.Paint(AntiAlias=True)
    for _,P_,h in Q: g=skia.Path(); g.moveTo(*map(float,P_[0])); [g.lineTo(*map(float,v)) for v in P_[1:]]; g.close(); a.setColor(skia.Color(*h)); c.drawPath(g,a)
    return f.makeImageSnapshot()
def tile(L_,out,cols=6):
    import skia; w,h=L_[0].width(),L_[0].height(); f=skia.Surface(w*cols,h*(-(-len(L_)//cols))); c=f.getCanvas(); [c.drawImage(m,i%cols*w,i//cols*h) for i,m in enumerate(L_)]; f.makeImageSnapshot().save(out,skia.kPNG)
