"""Three rings, no two of them linked, and still they hold together (Borromean rings). One cut, and everything falls apart."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
from mathutils import Quaternion,Euler
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
a_,b_,r_=1.92,1.16,.165; NS=96; GO=Q("go",7.); NO=Q("noway",GO+.1)-.05; CUT=Q("cut",GO+2.5)-.02; SN=Q("one",CUT+.6)+.10; FA=Q("fall",SN+.8)-.10; WHY=Q("why",15.); FOUR=Q("four",21.)
th=np.arange(NS)/NS*math.tau
def ell(k,lam=1.):
    """points of ring k in the frame of the knot: 0 red (long x, short y), 1 gold (long y, short z), 2 blue (long z, short x). lam<1: cut open at the +y end and sprung apart"""
    if k==1 and lam<1:
        u=np.linspace(math.pi/2,math.pi/2+math.tau,NS+1); p=np.stack([a_*np.sin(u),b_*np.cos(u)],1); d=np.diff(p,axis=0); ang=np.unwrap(np.arctan2(d[:,1],d[:,0])); L=np.linalg.norm(d,axis=1); m=NS//2; an=ang[m]+(ang-ang[m])*lam; q=np.r_[[[0,0]],np.cumsum(np.stack([np.cos(an)*L,np.sin(an)*L],1),0)]; q=q-q[m]+p[m]; return np.stack([0*q[:,0],q[:,0],q[:,1]],1)
    c,s=np.cos(th),np.sin(th); z=0*c; return np.stack([(a_*c,b_*s,z),(z,a_*c,b_*s),(b_*s,z,a_*c)][k],1)
BACK=WHY-.45
def frame0(t):
    t=t if t<WHY+.25 else SN+t-WHY-.25      # after the rewinding it goes on from the moment of the cut
    t3=Q("any",1.3)+.02+DT*2; y3=math.radians(52)*sm(t,t3-.35,.5)*(1-sm(t,t3+DT-.25,.6)); return Matrix.Rotation(math.radians(20),3,"X")@Matrix.Rotation(math.radians(28)+.30*math.sin(.7*t)*(1-y3)+y3,3,"Z")@Matrix(((0,1,0),(-1,0,0),(0,0,1)))      # gold: left-right, blue: up, red: towards us
FX=(-2.72,0.,2.72); FY=2.5; FR=.92
def build():
    global R,fr,sc,R4
    room(wall=9.6,bg="#6E8FD6",wtex="wall",frames=False); box("walld",(0,9.3,8),(70,.1,40),mat("walld","#8A93C8",.95,"wall",spec=.05),0,uvs=.14); box("skirt",(0,9.15,-2.85),(60,.3,1.1),mat("white"),.05); lights(2700,860,size=5); board(13.,8.4); R=[]
    for k,c in enumerate(("#F0303F","#FFB81C","#2FA4FF")): V,F=tube(ell(k),r_,16,True); R.append(mesh("ring%d"%k,V,F,mat("rg%d"%k,c,.22,spec=.6,coat=.6,emit=.05)))
    V,F=tube(ell(1,.99),r_,16); R.append(mesh("open",V,F,mat("rg1"))); V,F=tube(ell(0)*1.,r_,16,True); R4=mesh("ring4",V,F,mat("rg4","#2CCB8E",.22,spec=.6,coat=.6,emit=.05))
    fr=[Friend(n,FX[i],FY,FR,FR,lean=(-.12,0,.12)[i]) for i,n in enumerate(("yellow","mint","pink"))]; sc=Scissors(1.0)
ZC=3.55
def bounce(u,h,T=.5):
    """height after the first touch, u seconds later"""
    for q,d in((h,T),(h*.28,T*.55),(h*.08,T*.3)):
        if u<d: return 4*q*(u/d)*(1-u/d)
        u-=d
    return 0.
DEMO=((1,2,0),(0,1,2),(2,0,1)); DT=1.14      # (who gets out of the way, who slides out along its own long side, out of whom)
def ghost(t):
    """how thick each ring is drawn, and how far it has moved: two are left, and they slide apart freely"""
    g=[1.,1.,1.]; m=[np.zeros(3) for _ in range(3)]; ax=np.eye(3)
    for i,(g0,a,b) in enumerate(DEMO):
        t0=Q("any",1.3)+.02+DT*i; k=sm(t,t0,.16)*(1-sm(t,t0+DT-.18,.16)); g[g0]=min(g[g0],1-.999*k); w=sm(t,t0+.08,.36)*(1-sm(t,t0+DT-.42,.34)); m[a]=m[a]+ax[a]*1.40*w; m[b]=m[b]-ax[a]*1.40*w
    for g0,t0,t1 in((1,Q("rb",BIG),Q("bg",BIG)),(0,Q("bg",BIG),Q("gr",BIG)),(2,Q("gr",BIG),Q("four",BIG)-.5)): k=sm(t,t0-.05,.2)*(1-sm(t,t1-.12,.2)); g[g0]=min(g[g0],1-.80*k)
    return g,m
def place(t):
    """for each ring: (rotation, place, thickness, opening)"""
    M=frame0(t); C=np.array([0,-.35,ZC+.05*math.sin(1.3*t)]); g,s=ghost(t); o=[]; ax=np.eye(3); pull=0.
    if NO<t<CUT+2: k=min(1,max(0,(t-NO)/.10)); pull=.20*k*(1-sm(t,CUT-.3,.35))*(.75+.25*abs(math.sin((t-NO)*9))); C=C+np.array([.05*math.sin(t*43),0,.05*math.cos(t*37)])*k*(1-sm(t,NO+.5,.5))
    for k in range(3):
        d=ax[k]*pull+s[k]; o.append([M,C+np.array(M@Vector(d)),g[k],1.])
    if SN<t<BACK:
        lam=1-.17*min(1,(t-SN)/.16)*(1+.10*math.sin(40*(t-SN))*math.exp(-7*(t-SN)))*(1-.80*sm(t,SN+.80,.45)); ld=np.array([0,-1.,0]); u=t-SN-.16; v=max(0,u); o[1][3]=lam; out=np.array(M@Vector(ld))*(3.6*sm(v,0,.55)); o[1][1]=o[1][1]+out
        T0=(SN+.62,SN+.16+.50,SN+.95); E_=(1,0,2)      # when each one falls on its friend
        for i,(k,tf) in enumerate(((1,T0[1]),(0,T0[0]),(2,T0[2]))):
            i_={1:0,0:1,2:2}[k]; goal=np.array([FX[i_],FY-.10,r_+.02]); D_f=.62; u=(t-tf)/D_f
            if u<=0: continue
            M0=o[k][0]; P0=o[k][1]; flat={0:Matrix(((1,0,0),(0,1,0),(0,0,1))),1:Matrix(((0,0,1),(0,1,0),(-1,0,0))),2:Matrix(((1,0,0),(0,0,-1),(0,1,0)))}[k]
            # every ring lies flat with its long side towards the back
            Z={0:Matrix.Rotation(math.pi/2,3,"Z"),1:Matrix.Identity(3),2:Matrix.Identity(3)}[k]; q0,q1=M0.to_quaternion(),(Z@flat).to_quaternion(); q0.dot(q1)<0 and q1.negate(); uu=min(1,u); m=q0.slerp(q1,sm(uu,.0,1.)); top=max(P0[2],2*FR+2.35); p=P0*(1-uu)+goal*uu; p[2]=P0[2]*(1-uu)**2+2*(top+.9)*uu*(1-uu)+goal[2]*uu**2
            if u>1: p=goal+np.array([0,0,bounce(t-tf-D_f,.34,.36)]); tl=.16*math.sin(17*(t-tf-D_f))*math.exp(-4.5*(t-tf-D_f)); m=Euler((tl,tl*.6,0)).to_quaternion()@q1
            o[k][0]=m.to_matrix(); o[k][1]=p
    return o
def now(t):
    if t<BACK or t>=WHY+.25: return place(t)
    return place(BACK-.001-(BACK-SN-.002)*sm((t-BACK)/.70,0,1))      # everything runs backward
def pose(t):
    o=now(t)
    if t<1.05:
        v=math.sin(math.pi*min(1,t/1.05))**.6 if t>0 else 0; Rk=Matrix.Rotation(.30*v*math.sin(2*math.pi*3.1*t),3,"Y")@Matrix.Rotation(.20*v*math.sin(2*math.pi*2.3*t+.6),3,"X"); c0=Vector((0,-.35,ZC)); o=[(Rk@q[0],np.array(c0+Rk@(Vector(q[1])-c0)+Vector((.16*v*math.sin(2*math.pi*3.1*t),0,.20*v*abs(math.sin(2*math.pi*3.1*t))))),q[2],q[3]) for q in o]
    for k in range(3):
        M,C,g,lam=o[k]; op=k==1 and lam<.9999; P=ell(k,lam if op else 1.); ob=R[3] if op else R[k]; V,_=tube(P,r_*max(g,.001),16,not op); ob.matrix_world=Matrix.Translation(Vector(C))@M.to_4x4(); move(ob,V); show(ob,g>.03)
        if k==1: show(R[1] if op else R[3],False)
    k4=sm(t,FOUR-.05,.6); show(R4,k4>.01); R4.matrix_world=Matrix.Translation(Vector((0,-.35+0*k4,ZC)))@Matrix.Rotation(1.1*t,4,"Z")@Matrix.Rotation(1.15,4,"X"); V,_=tube(ell(0)*1.42*max(k4,.01),r_*.95,16,True); k4>.01 and move(R4,V)
    M,C,_,_=o[1]; tip=np.array(Vector(C)+M@Vector((0,a_,0))) if t<SN+.05 else np.array(Vector(place(SN-.01)[1][1])+place(SN-.01)[1][0]@Vector((0,a_,0))); inn=1-sm(t,SN-.55,.38); out=sm(t,SN+.06,.35); q=tip+np.array([-.10,0,0])+np.array([3.2,-1.,1.0])*(inn+out); op=.62*(1-sm(t,SN-.12,.12))+.05; d=np.array([-1.,.22,-.10]); Xv=Vector(d).normalized(); Zv=Vector((0,-1,.35)).normalized(); Yv=Zv.cross(Xv).normalized(); Zv=Xv.cross(Yv); RM=Matrix((Xv,Yv,Zv)).transposed(); sc.pose(tuple(q-np.array(Xv)*.55),RM.to_euler(),op,SN-.55<t<SN+.41)
    ld=(SN+.16+.50+.62,SN+.62+.62,SN+.95+.62)
    for i,f in enumerate(fr):
        j=hop(t,.05+.09*i,.34,.38)+hop(t,.52+.09*i,.34,.32)+hop(t,ld[i]+.05,.40,.45)+hop(t,ld[i]+.55,.40,.35); sad=NO<t<CUT; f.pose(t,(FX[i],FY,FR),f.see((C[0]*.3,-.35,ZC)) if t<SN else f.see((0,-16,4)) if ld[i]<t<WHY-.5 else f.see((0,-.35,ZC)),-.45 if sad else (1. if t>SN or t<Q("canyou",5.) else .1),j,[b+.37*i for b in (1.1,3.9,6.6,9.3,12.1,15.0,17.9,20.8,23.)],turn=(.14,0,-.14)[i])
    w=lerp(lerp(lerp(6.9,6.4,sm(t,Q('any',1.)+3*DT-.2,.6)),8.5,sm(t,SN+.35,.7)),6.6,sm(t,WHY-.5,.7)); tz=lerp(lerp(3.15,2.55,sm(t,SN+.35,.7)),3.15,sm(t,WHY-.5,.7)); camera((.3*math.sin(t*.3),-17.,5.8),(0,0,tz),w)
    for k,n_ in enumerate("rgb"): M,C,_,_=o[k]; anchor("c"+n_,tuple(Vector(C)+M@Vector(((0,b_+.0,0),(0,0,b_),(b_,0,0))[k]))); anchor("e"+n_,tuple(Vector(C)+M@Vector(((a_,0,0),(0,a_,0),(0,0,a_))[k])))
    anchor("mid",(0,-.35,ZC)); [anchor("f%d"%i,(FX[i],FY-1,2.2)) for i in range(3)]
if __name__=="__main__": build(); run(pose)
