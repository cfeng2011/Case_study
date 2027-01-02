"""Three ropes on the lawn, pulled at both ends by two friends each: A falls apart, B makes a knot, C falls apart. The ropes move as in a simulation (s217/sim.py)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.86
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
go,wild,cfall,and_a,afall,its,look_,only,inb,under,knot=[Q(k) for k in("go","wild","cfall","and_a","afall","its","look_","only","inb","under","knot")]
r=.115; ROW=dict(A=2.25,B=0.,C=-2.25); EL=math.radians(57); W_=os.environ["WORK"]+"/s217/rope_%s.npy"
T=dict(C=cfall-.35,A=and_a+.05,B=its-.10)       # when they start to pull
T2=knot+.35; REW=look_-.15; RD=.95                            # A and B go back to the beginning
def near(t): return sm(t,REW+.1,.9)*(1-sm(t,knot+.9,.9))      # the closer look at A and B
def row(n,t): return ROW[n]-(.55*near(t) if n=="B" else 4.6*sm(t,REW,.9) if n=="C" else 0)
class Rope:
    """three strands, twisted; only the part between the two friends is drawn"""
    def __init__(s,n,c1,c2):
        s.n=n; s.R=np.load(W_%n).astype(float); s.y=ROW[n]; X=s.R[0]; s.i0=int(np.argmin(np.abs(X[:,0]+2.36)+(np.arange(len(X))>len(X)/2)*9)); s.i1=int(np.argmin(np.abs(X[:,0]-2.36)+(np.arange(len(X))<len(X)/2)*9)); s.m=(s.i1-s.i0)*2+1; M=[mat("rope"+c,c,.62,spec=.25,sheen=.15) for c in(c1,c1,c2)]; s.o=[]; V,F=tube(np.stack([np.arange(s.m)*.1,0*np.arange(s.m),0*np.arange(s.m)],1),.05,8); s.o=[mesh("rope"+n,V,F,m) for m in M]
    def line(s,u,t):
        """the middle line at second u of the simulation"""
        u=max(0.,min(u*30,len(s.R)-1)); i=min(int(u),len(s.R)-2); X=s.R[i]*(1-u+i)+s.R[i+1]*(u-i); X=X[s.i0:s.i1+1].copy(); k=np.arange(len(X))*.062; e=np.minimum(k,k[::-1]); X[:,2]+=.20*np.clip(1-e/.45,0,1)**2; X[:,1]+=row(s.n,t); return X
    def pose(s,u,t):
        X=s.line(u,t); n=len(X); q=np.arange(s.m)/2; i=np.minimum(q.astype(int),n-2); f=(q-i)[:,None]; P0=X[np.maximum(i-1,0)]; P1=X[i]; P2=X[i+1]; P3=X[np.minimum(i+2,n-1)]; C=.5*((2*P1)+(-P0+P2)*f+(2*P0-5*P1+4*P2-P3)*f*f+(-P0+3*P1-3*P2+P3)*f**3); t=np.gradient(C,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; N=np.zeros_like(C); v=np.array([0,0,1.]); v-=t[0]*(v@t[0]); N[0]=v/np.linalg.norm(v)
        for k in range(1,len(C)): v=N[k-1]-t[k]*(N[k-1]@t[k]); N[k]=v/(np.linalg.norm(v)+1e-12)
        B=np.cross(t,N); a=np.arange(s.m)*.031/.62*math.tau; C[:,2]=np.maximum(C[:,2],r)
        for j,o in enumerate(s.o): b=a+j*math.tau/3; move(o,tube(C+r*.55*(N*np.cos(b)[:,None]+B*np.sin(b)[:,None]),r*.53,8)[0])
        s.X=X; return X
    def tau(s,t):
        u=max(0.,t-T[s.n]); return u if s.n=="C" else max(min(u,len(s.R)/30)*(1-sm(t,REW,RD)),t-T2)      # at the end both are pulled once more
def build():
    global ropes,fr,belt,bead
    reset("#CDE8FF",.95,expo=.36); mesh("lawn",[(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)],mat("lawn","#4FC26B",.95,spec=.06),smooth=False); rg=np.random.default_rng(3); V=[];F=[]
    for x,y,a,h in zip(rg.uniform(-5,5,2600),rg.uniform(-7,7.5,2600),rg.uniform(0,math.tau,2600),rg.uniform(.05,.11,2600)): k=len(V); V+=[(x-.02*math.cos(a),y-.02*math.sin(a),0),(x+.02*math.cos(a),y+.02*math.sin(a),0),(x+.05*math.sin(a),y+.03,h)]; F.append((k,k+1,k+2))
    mesh("blades",V,F,mat("blade","#3DAA58",.9,spec=.05),smooth=False); area("key",(-6,-9,15),(0,0,0),4.,2500,"#FFF1DC"); area("fill",(9,-10,9),(0,0,0),9,820,"#D6E6FF")
    ropes={"A":Rope("A","#F0343F","#FFFFFF"),"B":Rope("B","#2456E6","#FFFFFF"),"C":Rope("C","#FFC21F","#FF7A1F")}; fr={}; belt={}
    for n,(a,b) in dict(A=("pink","yellow"),B=("orange","mint"),C=("purple","red")).items(): fr[n]=[Friend(a,0,0,.42,.44,lean=.2),Friend(b,0,0,.42,.44,lean=-.2)]; belt[n]=[ring("belt",.445,.055,mat("rope"+dict(A="#F0343F",B="#2456E6",C="#FFC21F")[n]),48,10) for _ in(0,1)]
    bead=ball("bead",(0,0,0),.25,mat("bead","#FF6A1F",.2,coat=.8,emit=.5),32); wp=mat("petal","#FFFFFF",.8,emit=.10); ym=mat("daisy","#FFC21F",.7)
    for x,y in((-2.55,-3.95),(1.9,-4.35),(-.6,-4.75),(2.75,-3.75),(-2.9,3.75),(2.45,4.05),(.35,4.55),(-1.5,4.9),(-1.25,-5.65),(1.05,-6.0),(-2.5,-6.4),(2.6,-5.75),(0.,-7.2),(1.5,5.6),(-2.6,5.7)):
        ball("dy",(x,y,.10),.075,ym,20); [ball("dp",(x+.13*math.cos(a),y+.13*math.sin(a),.07),.085,wp,16,(1.,1.,.35)) for a in np.arange(6)/6*math.tau]
def pose(t):
    for n,R in ropes.items():
        u=R.tau(t); X=R.pose(u,t); out=t>T2 if t>REW else t>T[n]; run=(T[n]<t<T[n]+1.6) or (n!="C" and (REW<t<REW+RD or T2<t<T2+1.6))
        for i,(f,b) in enumerate(zip(fr[n],belt[n])):
            d=(-1,1)[i]; p=X[-i]; x=p[0]+d*.40; lean_=.07*math.sin(9*t+i*2) if .3<t<T[n] else 0.; up=.16*abs(math.sin(13*t+i)) if run else hop(t,.2+.1*i+.13*"ABC".index(n),.4,.25)+(.05*abs(math.sin(6*t+i)) if 3.9<t<go else 0); f.pose(t,(x+(d*lean_ if t<T[n] else 0),p[1]-.02,.42),(d*.9,.2) if run and out else (-d*.9,-.1),1. if t<T[n]+.4 or t>REW else .8,up,[1.2+.4*i,3.6+.3*i,6.1,9.4,12.6,15.8,18.9,21.7],turn=-.25*d); h=f.at; b.location=(h[0],h[1],h[2]-.05); b.rotation_euler=(-.25,0,0); on=abs(x)<5.; [show(o,on) for o in(b,)]
    B=ropes["B"]; X=B.X; w=max(0.,min(1.,(t-inb-.35)/max(1.,knot-inb-.55))); on=inb+.30<t<knot+.1; show(bead,on)
    if on: k=np.linalg.norm(np.diff(X,axis=0),axis=1); d=np.r_[0,np.cumsum(k)]; q=d[-1]*(.02+.96*w); bead.location=tuple(np.array([np.interp(q,d,X[:,j]) for j in range(3)])+np.array([0,0,.10]))
    if on: anchor("bead",tuple(bead.location))
    for n in "ABC": y=row(n,t); anchor("n"+n,(-1.93,y+.50,0)); anchor("m"+n,(0,y+.57,.25)); anchor("b"+n,(0,y-1.02,0))
    anchor("l",(-1,0,0)); anchor("r",(1,0,0)); z=near(t); y0,wd=lerp(-.02,.55,z),lerp(6.72,6.0,z); k=30.; camera((.10*math.sin(t*.45),y0-k*math.cos(EL),k*math.sin(EL)),(0,y0,0),wd-.18*sm(t,0,go)*(1-z))
if __name__=="__main__": build(); run(pose)
