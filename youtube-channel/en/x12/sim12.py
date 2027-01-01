"""x12: what falls when: builds the list of balls of a scene, lets scale.cpp compute it and keeps the result ($WORK/x12/sim_NAME.npz)"""
import os,sys,hashlib,subprocess,numpy as np; D12=os.path.dirname(os.path.abspath(__file__)); W12=os.environ.get("WORK","/tmp/claude-0/s/791909806012/scratchpad/work")+"/x12/"; os.makedirs(W12,exist_ok=True); FPSS=60
PX,PY,LB,BB,HH,DROP,TMAX=960.,274.,520.,262.,165.,335.,11*np.pi/180
def jars(th): return [(PX+z*LB*np.cos(th),PY+z*LB*np.sin(th)+DROP) for z in (-1,1)]
class Sim:
    """balls: (country, side 0 left 1 right, second, x from the middle of the jar, r, weight[, y0, v0, t1]); y0=None: falls from above; y0="in": lies in the jar from the start.
    events: (from, to, "open"|"extra"|"tilt", side, value). Seconds count from t0."""
    def __init__(s,name,balls,T,events=(),th0=0.,t0=0.,sub=16):
        s.t0=t0; s.c=[b[0] for b in balls]; s.r=np.array([b[4] for b in balls]); s.side=np.array([b[1] for b in balls]); s.w=np.array([float(b[5]) for b in balls]); s.T=T; K={"open":1,"extra":2,"tilt":3}
        L=[f"{len(balls)} {len(events)} {T:.4f} {FPSS} {BB} {HH} {LB} {PX} {PY} {DROP} {th0:.6f} {TMAX:.6f} {sub}"]+[f"{a-t0:.4f} {b-t0:.4f} {K[k]} {sd} {v:.8g}" for a,b,k,sd,v in events]
        for b in balls:
            c,sd,t,x,r,w=b[:6]; y0=b[6] if len(b)>6 else None; v0=b[7] if len(b)>7 else 260.; t1=b[8] if len(b)>8 else 1e9; L.append(f"{r:.4f} {w:.8g} {sd} {t-t0:.4f} {x:.3f} {-60-r if y0 is None else 1e9 if y0=='in' else y0:.3f} {v0:.2f} {min(t1-t0,1e9):.4f}")
        txt="\n".join(L)+"\n"; exe=W12+"scale"; src=D12+"/scale.cpp"
        if not os.path.exists(exe) or os.path.getmtime(exe)<os.path.getmtime(src): subprocess.check_call(["g++","-O3","-march=native","-w","-o",exe+".n",src]); os.rename(exe+".n",exe)
        h=hashlib.md5((txt+open(src).read()).encode()).hexdigest()[:12]; f=f"{W12}sim_{name}_{h}"
        if not os.path.exists(f+".npy"):
            p=f"{W12}{name}.{os.getpid()}"; open(p+".in","w").write(txt); subprocess.check_call([exe,p+".in",p+".bin",p+".hit"]); n=len(balls); a=np.fromfile(p+".bin",np.float32).reshape(-1,5+3*n); np.save(p+".npy",a); os.rename(p+".hit",f+".hit"); os.rename(p+".npy",f+".npy"); os.remove(p+".bin"); os.remove(p+".in")
        a=np.load(f+".npy",mmap_mode="r"); s.a=a; s.n=len(a); s.hitf=f+".hit"
    def at(s,t):
        """beam angle, weight left, weight right, open left, open right, positions (n,3) at second t"""
        q=min(s.n-1.,max(0.,(t-s.t0)*FPSS)); i=int(q); j=min(s.n-1,i+1); k=q-i; A=s.a[i]; B=s.a[j]; h=A[:5]*(1-k)+B[:5]*k; P=A[5:].reshape(-1,3)*(1-k)+B[5:].reshape(-1,3)*k; return float(h[0]),float(h[1]),float(h[2]),A[3]>0,A[4]>0,P
    def hits(s):
        o=[]
        for l in open(s.hitf):
            q=l.split(); o.append((float(q[0])+s.t0,int(q[1]),float(q[2]),float(q[3]),len(q)>4))
        return o
