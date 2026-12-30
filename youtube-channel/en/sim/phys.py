"""Python side of core.cpp: builds the library when needed and steps a world of balls, walls and rings."""
import ctypes as C,numpy as np,os,subprocess,hashlib
HERE=os.path.dirname(os.path.abspath(__file__)); WORK=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")
def lib(name="core",fast=True):
    src=open(f"{HERE}/{name}.cpp","rb").read(); so=f"{WORK}/{name}_{hashlib.md5(src).hexdigest()[:8]}.so"
    if not os.path.exists(so): os.makedirs(WORK,exist_ok=True); subprocess.check_call(["g++","-O3","-march=native",*(["-ffast-math"] if fast else []),"-shared","-fPIC","-std=c++17","-o",so+".tmp",f"{HERE}/{name}.cpp"]); os.replace(so+".tmp",so)
    return C.CDLL(so)
F,I=np.float32,np.int32
SEG=np.dtype([(k,F) for k in"ax ay bx by r vx vy px py w e mu".split()]+[("id",I),("on",I)]); CIR=np.dtype([(k,F) for k in"x y R e mu vx vy w g0 gw".split()]+[("inside",I),("id",I),("on",I)]); EV=np.dtype([(k,F) for k in"t x y s".split()]+[("i",I),("j",I)])
class World:
    """Pixels, seconds, y down. x, v, r, im (1/mass, 0 = fixed) and alive are plain arrays of size N and can be changed between frames."""
    def __init__(s,N,box=(0,0,1080,1080),g=(0,900),e=.6,mu=.1,drag=0,fps=60,sub=8,iters=3,vth=40,evth=120,big=1e9,gas=0):
        s.L=lib(); s.N=N; s.n=0; s.x=np.zeros((N,2),F); s.v=np.zeros((N,2),F); s.r=np.zeros(N,F); s.im=np.zeros(N,F); s.alive=np.zeros(N,I); s.seg=np.zeros(0,SEG); s.cir=np.zeros(0,CIR); s.box=box; s.g=g; s.e,s.mu,s.drag,s.vth,s.evth,s.big=e,mu,drag,vth,evth,big; s.fps,s.sub,s.iters=fps,sub,iters; s.ev=np.zeros(200000,EV); s.t=0; s.gas=gas
    def add(s,x,y,r,vx=0,vy=0,m=None):
        i=s.n; assert i<s.N,"world is full"; s.x[i]=x,y; s.v[i]=vx,vy; s.r[i]=r; s.im[i]=1/(r*r if m is None else m); s.alive[i]=1; s.n+=1; return i
    def wall(s,ax,ay,bx,by,r=4,e=-1,mu=-1,v=(0,0),w=0,p=(0,0),id=None):
        q=np.zeros(1,SEG); q[0]=(ax,ay,bx,by,r,v[0],v[1],p[0],p[1],w,e,mu,len(s.seg) if id is None else id,1); s.seg=np.concatenate([s.seg,q]); return len(s.seg)-1
    def ring(s,x,y,R,inside=1,e=-1,mu=-1,w=0,g0=0,gw=0,id=None):
        q=np.zeros(1,CIR); q[0]=(x,y,R,e,mu,0,0,w,g0,gw,inside,1000+len(s.cir) if id is None else id,1); s.cir=np.concatenate([s.cir,q]); return len(s.cir)-1
    def step(s,dt=None):
        """one frame; returns the hits (time within the run, x, y, speed, ball, other)"""
        dt=dt or 1/s.fps; p=lambda a:a.ctypes.data_as(C.c_void_p); f=C.c_float
        k=s.L.step(s.n,p(s.x),p(s.v),p(s.r),p(s.im),p(s.alive),len(s.seg),p(s.seg),len(s.cir),p(s.cir),f(dt),s.sub,s.iters,f(s.g[0]),f(s.g[1]),f(s.e),f(s.mu),f(s.drag),f(s.vth),*[f(q) for q in s.box],f(s.evth),len(s.ev),p(s.ev),f(s.big),s.gas)
        q=s.ev[:k].copy(); q["t"]+=s.t; s.t+=dt; return q
class Rev:
    """Balls that can be run backwards exactly (rev.cpp). x, v in pixels and pixels per second."""
    Q=2.0**32
    def __init__(s,x,v,sigma,k=48000,g=0,box=(20,20,1060,1060),sub=24,fps=60):
        s.L=lib("rev",False); s.n=len(x); s.h=1/fps/sub; s.sub=sub; s.p=(sigma,k,g,*box); s.b=np.round(np.asarray(x,np.float64)*s.Q).astype(np.int64).copy(order="C"); s.a=np.round((np.asarray(x,np.float64)-np.asarray(v,np.float64)*s.h)*s.Q).astype(np.int64).copy(order="C")
    def step(s,frames=1): P=lambda a:a.ctypes.data_as(C.c_void_p); return s.L.run(s.n,P(s.a),P(s.b),*[C.c_double(q) for q in s.p],C.c_double(s.h),s.sub*frames,None)
    def flip(s): s.a,s.b=s.b.copy(),s.a.copy()
    @property
    def x(s): return (s.b/s.Q).astype(np.float32)
