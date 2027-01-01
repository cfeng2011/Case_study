"""Slides without friction. The ways are those of the riders' centers, from (0, H) down to (W, 0) and along a level run-out. The speed only depends on the height lost: v*v = 2 g (drop)."""
import math,numpy as np
H=2.9; W=H*math.pi/2; RUN=1.30      # half an arch of the cycloid: it ends level
def _fillet(P,R):
    """corner P[1] of the way P[0]-P[1]-P[2], rounded with the radius R"""
    a,b,c=(np.array(p,float) for p in P); u=(b-a)/np.linalg.norm(b-a); v=(c-b)/np.linalg.norm(c-b); t=math.acos(float(u@v)); d=R*math.tan(t/2); s=1 if u[0]*v[1]-u[1]*v[0]>0 else -1; n=np.array([-u[1],u[0]])*s; o=b-u*d+n*R; w=np.linspace(0,t,120)*s; r=b-u*d-o
    return [o+np.array([r[0]*math.cos(q)-r[1]*math.sin(q),r[0]*math.sin(q)+r[1]*math.cos(q)]) for q in w]
def shape(kind):
    if kind=="curve": r=H/2; q=np.linspace(0,math.pi,1600); P=np.stack([r*(q-np.sin(q)),H-r*(1-np.cos(q))],1); return np.concatenate([P,[(W+RUN,0)]])
    if kind=="straight": return np.array([(0,H)]+_fillet([(0,H),(W,0),(W+RUN,0)],.9)+[(W+RUN,0)],float)
    x1=(H-.10)/math.tan(math.radians(79)); return np.array([(0,H)]+_fillet([(0,H),(x1,.10),(W,0)],.95)+_fillet([(x1,.10),(W,0),(W+RUN,0)],.9)+[(W+RUN,0)],float)
class Way:
    def __init__(s,kind,start=0.):
        """start: height lost before the start (the rider begins further down the slide)"""
        P=shape(kind); d=np.linalg.norm(np.diff(P,axis=0),axis=1); P=P[np.concatenate([[True],d>1e-9])]; q=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); s.q=np.concatenate([np.linspace(0,.05,200)[:-1],np.linspace(.05,q[-1],6000)]); s.x=np.interp(s.q,q,P[:,0]); s.z=np.interp(s.q,q,P[:,1]); s.a=np.arctan2(-np.gradient(s.z,s.q),np.gradient(s.x,s.q)); k=9; pad=np.pad(s.a,k//2,mode="edge"); s.a=np.convolve(pad,np.ones(k)/k,"valid")
        s.q0=float(np.interp(start,H-s.z,s.q)) if start else 0.; s.qf=float(np.interp(W,s.x,s.q)); s.qe=float(s.q[-1]); Q=np.concatenate([[s.q0],s.q[s.q>s.q0+1e-9]]); z=np.interp(Q,s.q,s.z); v=np.sqrt(np.maximum(0,2*(z[0]-z))); dt=2*np.diff(Q)/np.maximum(1e-12,v[1:]+v[:-1]); s.Q,s.V,s.T=Q,v,np.concatenate([[0],np.cumsum(dt)])      # times for g = 1
        s.tf=float(np.interp(s.qf,Q,s.T))
    def at(s,q): return tuple(float(np.interp(q,s.q,v)) for v in(s.x,s.z,s.a))      # place, height, slope
class Ride:
    """the run for the pull g; the rider (radius r) ends in a cushion"""
    def __init__(s,w,g,r): s.w=w; k=1/math.sqrt(g); s.T=w.T*k; s.tf=w.tf*k; s.v=w.V*math.sqrt(g); s.e=w.qe-r; s.te=float(np.interp(s.e,w.Q,s.T)); s.vm=float(s.v.max())
    def __call__(s,t):
        """way along the slide and speed"""
        if t<=0: return s.w.q0,0.
        if t>=s.te: u=t-s.te; return s.e-.38*math.exp(-3.4*u)*abs(math.sin(6.2*u)),0.
        q=float(np.interp(t,s.T,s.w.Q)); return q,float(np.interp(t,s.T,s.v))
class Film:
    """film time to run time through knots [(film, run), ...]: constant speeds, softly joined"""
    def __init__(s,K):
        h=1/600; F=[k[0] for k in K]; t=np.arange(F[0],F[-1]+6,h); sp=np.zeros(len(t))
        for (a,u),(b,w) in zip(K,K[1:]): sp[(t>=a)&(t<b)]=(w-u)/(b-a)
        sp[t>=F[-1]]=.8; n=int(.30/h)|1; sp=np.convolve(np.pad(sp,n//2,mode="edge"),np.ones(n)/n,"valid"); s.t=t; s.u=K[0][1]+np.concatenate([[0],np.cumsum(sp)[:-1]])*h
    def __call__(s,t): return float(np.interp(t,s.t,s.u))
    def when(s,u): return float(np.interp(u,s.u,s.t))
if __name__=="__main__":
    R={k:Way(k) for k in("straight","curve","steep")}; c=R["curve"]; print("exact time of the cycloid",round(math.pi*math.sqrt(H/2),4))
    for k,w in R.items(): print(f"{k:9s} way {w.qf:.3f}  time {w.tf:.4f}  {100*(w.tf/c.tf-1):+.1f}%  speed at the finish {float(np.interp(w.qf,w.Q,w.V)):.3f}; when the curve is done: {100*float(np.interp(c.tf,w.T,w.Q))/w.qf:.0f}% of the way, x {float(np.interp(float(np.interp(c.tf,w.T,w.Q)),w.q,w.x)):.2f} of {W:.2f}")
    for d in(0,.7,1.5,2.3): print("curve, started",d,"lower: time",round(Way("curve",d).tf,4))
