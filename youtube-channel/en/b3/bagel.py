"""A bagel cut along its ring by a blade with n rays (2: one straight cut, 3: a Y, 4: two cuts crossed like an X, 6: three cuts) that turns m times on its way around: gcd(n, m*n) pieces, each goes around n/gcd times.
Cut(...) makes the real pieces; pose(on, o) opens them from 0 (still a bagel) to 1 (pulled into the shape that their winding has; for m=1 every piece is a true circle)."""
import os,importlib.util as iu
from party import *
q_=iu.spec_from_file_location("s203scene",os.path.dirname(os.path.abspath(__file__))+"/../s203/scene.py"); m_=iu.module_from_spec(q_); q_.loader.exec_module(m_); pt,seeds,bagel,scr,pop_=m_.pt,m_.seeds,m_.bagel,m_.scr,m_.pop_
EL,T0,UP,CAM=m_.EL,m_.T0,m_.UP,m_.CAM
R,r=2.0,.95; A0=-math.pi/2; TAU=math.tau; EZ=np.array([0,0,1.])
er=lambda b:np.stack([np.cos(b),np.sin(b),0*b],-1); et=lambda b:np.stack([-np.sin(b),np.cos(b),0*b],-1)
#       (turns, rays): ring radius, swing, height of the crossings, thickness, turned by (, 0: no sideways swing)
SH={(1.,2):(2.05,1.22,.66,.84,math.pi/2),(1.5,2):(2.05,1.30,.62,.84,math.pi),(2.,2):(2.35,1.00,.66,.80,math.pi/4),(2.5,2):(3.05,1.42,.62,.76,math.pi),(3.5,2):(3.75,1.22,.62,.70,math.pi),(.5,2):(2.20,1.25,1.15,.84,0.),(0.,2):(2.05,0.,1.05,.95,0.),(10.5,2):(3.30,.78,.62,.40,0.,0.),
    (2/3,3):(2.35,1.22,1.25,.84,0.),
    (1.,3):(2.35,1.12,1.45,.90,math.pi/6),(1.,4):(2.55,1.22,1.75,.92,0.),(1.,6):(2.75,1.24,2.10,.90,0.)}
def strip(name,a,p0,w,mats,NP,NS=5):
    """sector of the tube (width w) along ring angles a, starting at tube angle p0(a): crust and two flat faces; returns object and vertices"""
    n=len(a); ph=p0[:,None]+np.linspace(0,w,NP+1)[None]; V1=pt(a[:,None]*np.ones_like(ph),ph); q=np.linspace(0,r,NS+1)[None]; one=np.ones((1,NS+1)); V=[V1]+[pt(a[:,None]*one,(p0+k)[:,None]*one,q) for k in(0.,w)]; F=[];UV=[];MI=[]; o1=n*(NP+1); o2=o1+n*(NS+1); K=NS+1
    for i in range(n-1):
        for j in range(NP): F.append((i*(NP+1)+j,(i+1)*(NP+1)+j,(i+1)*(NP+1)+j+1,i*(NP+1)+j+1)); UV+=[(a[x]/math.pi,ph[x,y]/TAU) for x,y in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]; MI.append(0)
        for j in range(NS):
            F.append((o1+i*K+j,o1+(i+1)*K+j,o1+(i+1)*K+j+1,o1+i*K+j+1)); UV+=[(a[x]*R*.45,q[0,y]*.45) for x,y in((i,j),(i+1,j),(i+1,j+1),(i,j+1))]; MI.append(1)
            F.append((o2+i*K+j,o2+i*K+j+1,o2+(i+1)*K+j+1,o2+(i+1)*K+j)); UV+=[(a[x]*R*.45,.5+q[0,y]*.45) for x,y in((i,j),(i,j+1),(i+1,j+1),(i+1,j))]; MI.append(1)
    V=[v.reshape(-1,3) for v in V]; return mesh(name,np.concatenate(V),F,mats,UV,MI),np.concatenate(V),np.concatenate([np.repeat(a,NP+1),np.repeat(a,K),np.repeat(a,K)])
class Cut:
    def __init__(s,m,n,mats,S,sd,glow,name="",ph=0.):
        s.m,s.n=m,n; k=round(m*n); g=math.gcd(n,k) if k else n; s.pieces=g; s.w=TAU/n; laps=n//g; s.ce=2/3*r*math.sin(s.w/2)/(s.w/2); s.R1,s.ro,s.H,s.th,s.rot,s.side=(*SH[(m,n)],1.)[:6]; s.rot+=ph/m if m else 0.; L=TAU*laps; s.P=[]; s.ob=[]; tag=f"{name}{m}_{n}"
        for i in range(g):
            f=lambda q,i=i: m*(q-A0)+A0+ph+i*s.w; b=np.linspace(A0,A0+L,int(150*laps*(1+.15*m))+1); o,V,A=strip(f"c{tag}{i}",b,f(b),s.w,mats,max(8,44//n))
            E=[((a-A0)%TAU+A0+TAU*l,p,t) for a,p,t in S for l in range(laps) if .09<(p-f((a-A0)%TAU+A0+TAU*l))%TAU<s.w-.09]; z=seeds(f"z{tag}{i}",E,sd) if E else ball(f"z{tag}{i}",(0,0,-50),.01,sd,6); X=np.array([v.co[:] for v in z.data.vertices]); Z=np.repeat([e_[0] for e_ in E],len(X)//len(E)) if E else None; ln=mesh(f"g{tag}{i}",*tube(pt(np.linspace(0,1,260),np.zeros(260)),.05,8),glow[i%len(glow)])
            s.P.append((f,o,s.loc(V,A),A,z,s.loc(X,Z) if E else None,Z,ln,A0+L)); s.ob+=[o,z,ln]
        s.g=group(f"G{tag}",s.ob); s.g.rotation_mode="ZYX"
    def loc(s,V,A): return np.stack([(V*er(A)).sum(1)-R,V[:,2],(V*et(A)).sum(1)],-1)
    def lay(s,o,f,loc,A):
        """places for the opening o: 0 = still in the bagel, 1 = pulled into shape"""
        m=s.m; CE=s.ce; x=f(A)+s.w/2; c,z=np.cos(x),np.sin(x); k=lambda a,b:a+(b-a)*o; R1,ro,H,th,ka=k(R,s.R1),k(CE,s.ro),k(CE,s.H),k(1.,s.th),min(1,max(0,o)); kb=ka*s.side; e1,e2=er(A),et(A)
        C=(R1+ro*c)[:,None]*e1-(kb*ro*z)[:,None]*e2+(H*z)[:,None]*EZ; T=(-ro*m*z+kb*ro*z)[:,None]*e1+(R1+ro*c-kb*ro*m*c)[:,None]*e2+(H*m*c)[:,None]*EZ; T/=np.linalg.norm(T,axis=1)[:,None]
        n1=e1-(e1*T).sum(1)[:,None]*T; n1/=np.linalg.norm(n1,axis=1)[:,None]; n1=e1*(1-ka)+n1*ka; n1/=np.linalg.norm(n1,axis=1)[:,None]; t=e2*(1-ka)+T*ka; n2=np.cross(n1,t); return C+th*((loc[:,0]-CE*c)[:,None]*n1+(loc[:,1]-CE*z)[:,None]*n2)+loc[:,2][:,None]*t*th
    def line(s,i,o,v,h=.03,N=260):
        """the coloured line along the middle of the crust of piece i, as far as v (0 to 1)"""
        f,end=s.P[i][0],s.P[i][8]; q=np.linspace(A0,A0+(end-A0)*max(v,.004),N); x=f(q)+s.w/2; return s.lay(o,f,np.stack([(r+h)*np.cos(x),(r+h)*np.sin(x),0*q],-1),q)
    def far(s,i,h=0.):
        """for m=1: the direction in which piece i is pulled out, and its outermost point"""
        x=s.P[i][0](np.array(0.))+s.w/2; d=np.array([math.cos(x),-math.sin(x),0.]); return d,d*(s.R1+s.ro+h)
    def pose(s,on,o=0.,at=(0,0,0),k=1.,rot=(0,0,0),v=1.,lw=.05,pull=None,only=None):
        """pull: how far each piece is moved outwards on top of that; only: the pieces that are seen; lw: thickness of the lines (one, or one per piece)"""
        for i,p in enumerate(s.P): [show(q,on and(only is None or i in only)) for q in(p[1],p[4],p[7])]
        if not on: return
        for i,(f,a,l,A,z,zl,Z,ln,_) in enumerate(s.P):
            w=lw[i] if isinstance(lw,(list,tuple)) else lw; d=s.far(i)[0]*(pull[i] if pull else 0.)
            if s.last!=o: move(a,s.lay(o,f,l,A)); Z is not None and move(z,s.lay(o,f,zl,Z))
            a.location=z.location=ln.location=tuple(d); show(ln,(only is None or i in only) and v>0 and w>.002)
            if v>0 and w>.002: move(ln,tube(s.line(i,o,v),w,8)[0])
        s.last=o; s.g.location=tuple(at); s.g.scale=(k,)*3; s.g.rotation_euler=(rot[0],rot[1],rot[2]+s.rot*min(1,max(0,o)))
    last=None
    def size(s): return s.R1+s.ro+.42*s.th
    def tips(s,o=1.):
        """the points of the star (one piece only)"""
        k=np.arange(round(s.m*s.n)); q=A0+(TAU*k-(A0+(s.P[0][0](np.array(A0))-A0)+s.w/2))/s.m; return s.lay(o,s.P[0][0],np.stack([0*k+.5,0.*k,0.*k],-1),q)
def frame(P):
    """smooth directions around a closed curve P (k,3): tangent and two normals, no jump where it closes"""
    k=len(P); T=np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.zeros_like(P); u=np.array([0,0,1.]) if abs(T[0,2])<.9 else np.array([1.,0,0])
    for i in range(k): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); N[i]=u
    u=u-T[0]*(u@T[0]); u/=np.linalg.norm(u); th=math.atan2(np.cross(N[0],u)@T[0],u@N[0]); B=np.cross(T,N); a=-th*np.arange(k)/k; c,z=np.cos(a)[:,None],np.sin(a)[:,None]; return T,c*N+z*B,c*B-z*N
class Dough:
    """a closed rope of dough with crust and sesame that can take any closed shape"""
    def __init__(s,name,mats,sd,N=420,n=18,seeds_=150,laps=6.):
        s.N,s.n=N,n; i=np.repeat(np.arange(N),n); j=np.tile(np.arange(n),N); F=np.stack([i*n+j,i*n+(j+1)%n,(i+1)%N*n+(j+1)%n,(i+1)%N*n+j],1); U=np.stack([np.stack([i/N*laps,j/n],1),np.stack([i/N*laps,(j+1)/n],1),np.stack([(i+1)/N*laps,(j+1)/n],1),np.stack([(i+1)/N*laps,j/n],1)],1).reshape(-1,2); s.o=mesh(name,np.zeros((N*n,3)),F,mats,U)
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); s.X=np.array([v.co[:] for v in bm.verts]); T=[[v.index for v in f.verts] for f in bm.faces]; bm.free(); rg=np.random.default_rng(7); s.S=np.stack([rg.integers(0,N,seeds_),rg.random(seeds_)*TAU],1); s.z=mesh(name+"z",np.zeros((seeds_*len(s.X),3)),[[q*len(s.X)+v for v in f] for q in range(seeds_) for f in T],sd); s.g=group("G"+name,[s.o,s.z]); s.g.rotation_mode="ZYX"
    def shape(s,P,rad,zs=1.):
        """P: N points of a closed curve, rad: thickness"""
        T,A,B=frame(P); a=np.arange(s.n)/s.n*TAU; move(s.o,(P[:,None]+rad*(np.cos(a)[None,:,None]*A[:,None]+np.sin(a)[None,:,None]*B[:,None])).reshape(-1,3)); i=s.S[:,0].astype(int); w=s.S[:,1]; n_=np.cos(w)[:,None]*A[i]+np.sin(w)[:,None]*B[i]; t_=T[i]; b_=np.cross(n_,t_); c=P[i]+n_*rad; X=s.X; move(s.z,(c[:,None]+zs*(X[None,:,0:1]*t_[:,None]*.085+X[None,:,1:2]*b_[:,None]*.05+X[None,:,2:]*n_[:,None]*.03)).reshape(-1,3))
    def on(s,v): show(s.o,v); show(s.z,v)
def s3knot(p,q,s,N=420,phi=0.,e0=.50,e1=1.07):
    """a torus knot on its way from (p times around, q times through the hole) at s=0 to (q, p) at s=1, by turning the sphere in four dimensions; never cuts itself"""
    t=np.arange(N)/N*TAU; eta=e0+(e1-e0)*s; z1=math.cos(eta)*np.exp(1j*p*t); z2=math.sin(eta)*np.exp(1j*(q*t+phi)); c,d=math.cos(s*math.pi/2),math.sin(s*math.pi/2); a,b=c*z1+d*z2,-d*z1+c*z2; k=1/(1-b.imag); return np.stack([a.real*k,a.imag*k,b.real*k],1)
def even(P,N=None):
    """the same closed curve with equally spaced points, middle at 0, half width 1"""
    N=N or len(P); Q=np.concatenate([P,P[:1]]); d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); u=np.arange(N)/N*d[-1]; E=np.stack([np.interp(u,d,Q[:,i]) for i in range(3)],1); E-=E.mean(0); return E/np.linalg.norm(E,axis=1).max()
def crusts():
    """materials and the sesame: crust, crumb, seeds, places of the seeds"""
    rg=np.random.default_rng(4); return mat("bagel",rough=.38,tex="bagel",spec=.45,coat=.12),mat("crumb","#FFF0C8",rough=.9,tex="bread",rep=(1.,1.),spec=.15,emit=.10),mat("seed","#F6E6BE",.6),[(x,y,z) for x,y,z in zip(rg.random(190)*TAU,math.pi/2+(rg.random(190)-.5)*2.3,rg.random(190)*3.2)]
def pop2(x): return 0. if x<=0 else 1. if x>=1 else 1-(1-x)**3*math.cos(x*4.6)
