"""Water in the 3D Shorts: many small drops in one mesh, jets that fly along their true curve, splashes."""
from party import *
def _unit(n=10,m=6):
    V=[(0,0,1.)]+[(math.sin(math.pi*i/m)*math.cos(math.tau*j/n),math.sin(math.pi*i/m)*math.sin(math.tau*j/n),math.cos(math.pi*i/m)) for i in range(1,m) for j in range(n)]+[(0,0,-1.)]; F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,m-1) for j in range(n)]+[(len(V)-1,1+(m-2)*n+(j+1)%n,1+(m-2)*n+j) for j in range(n)]; return np.array(V),F
UV_,UF_=_unit()
class Swarm:
    """up to n small balls"""
    def __init__(s,name,n,m): k=len(UV_); s.n=n; s.o=mesh(name,np.zeros((n*k,3)),[tuple(q+i*k for q in f) for i in range(n) for f in UF_],m)
    def set(s,P,R=.06,on=True):
        P=np.asarray(P,float).reshape(-1,3)[:s.n]; show(s.o,on and len(P)>0)
        if not on or not len(P): return
        R=np.broadcast_to(np.asarray(R,float),(len(P),)); X=np.zeros((s.n,3)); r=np.zeros(s.n); X[:len(P)]=P; X[len(P):,2]=-50; r[:len(P)]=R; move(s.o,(X[:,None]+r[:,None,None]*UV_[None]).reshape(-1,3))
def rnd(i,k): return float(np.sin(i*12.9898+k*78.233)*43758.5453%1)
def drop_m(): return mat("drop","#A6E2FF",.06,spec=.9,coat=.6,emit=.32)
class Jet:
    """a jet out of a hole at `at` (to +x), with the speed v, falling with g down to the height z0"""
    N=40
    def __init__(s,name,r=.085,col="#6CCBFF"):
        s.r=r; s.o=mesh(name,*tube([(i*.1,0,0) for i in range(s.N)],r,10),mat("jet"+col,col,.06,spec=.9,coat=.7,emit=.30)); s.sp=Swarm(name+"s",26,drop_m()); s.bd=Swarm(name+"b",16,mat("jbead","#FFFFFF",.3,emit=.9))
    def time(s,h,g,z0=0.): return math.sqrt(2*(h-z0)/g)
    def pose(s,t,at,v,g,t0,t1=1e9,z0=0.,beads=0.,thin=1.):
        """open from t0 to t1"""
        x,y,h=at; T=s.time(h,g,z0); a=max(0.,t-t1); b=min(T,t-t0); on=t>t0 and b-a>.02; show(s.o,on)
        if on:
            q=np.linspace(a,b,s.N); P=np.stack([x+v*q,y+0*q+.012*np.sin(26*q-31*t),h-g*q*q/2+.012*np.sin(31*q-37*t)],1); R=s.r*thin*(1-.25*q/T)*(1+.13*np.sin(40*q-44*t)); R[-1]*=.35 if b<T else 1.; move(s.o,tube(P,R,10)[0])
        hit=on and b>=T-1e-6; L=[]; rr=[]
        if t-t0>T and t-t1<T+.35:
            for i in range(26):
                p=.34+.12*rnd(i,1); k=math.floor((t-t0-T)/p+rnd(i,2)); u=((t-t0-T)/p+rnd(i,2)-k)*p; born=t-u
                if born<t0+T or born>t1+T: continue
                w=rnd(i+37*k,3)*math.tau; c=.7+1.1*rnd(i+37*k,4); vz=2.2+2.0*rnd(i+37*k,5); z=z0+vz*u-g*.8*u*u/2
                if z>z0: L.append((x+v*T+(c*math.cos(w)+.5)*u,y+c*math.sin(w)*u,z)); rr.append(.030+.030*rnd(i,6))
        s.sp.set(L,rr if L else .05)
        B=[]
        if beads>0 and on:
            d=.11; q=(t%d)
            while q<b:
                if q>a: B.append((x+v*q,y-.07,h-g*q*q/2))
                q+=d
        s.bd.set(B,.055*beads)
        return hit
class Stream:
    """water along any row of points (new places in every picture)"""
    def __init__(s,name,r=.085,n=40,col="#6CCBFF"): s.r=r; s.n=n; s.o=mesh(name,*tube([(i*.1,0,0) for i in range(n)],r,10),mat("jet"+col,col,.06,spec=.9,coat=.7,emit=.30))
    def pose(s,t,P,a0=1.,a1=1.,on=True):
        """a0, a1: how thick it is at its first and its last point"""
        P=np.asarray(P,float).reshape(-1,3); L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum() if len(P)>1 else 0; on=on and L>.08; show(s.o,on)
        if not on: return
        d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]); q=np.linspace(0,d[-1],s.n); X=np.stack([np.interp(q,d,P[:,k]) for k in range(3)],1); X[:,2]+=.012*np.sin(9*q-31*t); R=s.r*np.linspace(a0,a1,s.n)*(1+.13*np.sin(11*q-44*t)); R[0]*=.3 if a0<1 else 1; R[-1]*=.3 if a1<1 else 1; move(s.o,tube(X,R,10)[0])
def splash(t,at,n=22,seed=0,v=(1.3,1.3,2.0),dirx=0.,g=11.,life=.42,r=.034):
    """places and sizes of drops that jump off a point all the time; for Swarm.set"""
    L=[];R=[]
    for i in range(n):
        p=life*(.7+.5*rnd(i+seed,1)); k=math.floor(t/p+rnd(i+seed,2)); u=(t/p+rnd(i+seed,2)-k)*p; j=i+seed+61*k; L.append((at[0]+(dirx+v[0]*(2*rnd(j,3)-1))*u,at[1]-v[1]*rnd(j,4)*u,at[2]+v[2]*(1.4*rnd(j,5)-.4)*u-g*u*u/2)); R.append(r*(.7+.9*rnd(i+seed,6)))
    return L,R
