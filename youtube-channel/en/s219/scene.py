"""A dry spaghetti, held by two gloves in a kitchen, is bent until it breaks: three pieces. Then once more in slow motion, coloured by how strongly it is bent. It moves as in the simulation (s219/sim.py)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
go,nope,three,never,look_,once,waves,more,again,try_=[Q(k) for k in("go","nope","three","never","look_","once","waves","more","again","try_")]
L=5.4; N=108; K0=3.2/L; h=L/N; RR=.076; ZT=-2.46; UC=.1184; SIM=np.load(os.environ["WORK"]+"/s219/sim.npz"); U_,X_=SIM["U"],SIM["X"]
T1=three-.10; RW=look_-.05; T2=once+.12; T3=again+.24; T4=try_+.45      # first snap, rewind, first and second crack in slow motion, the loose piece drops into the pot
def turn(t):
    """how far the arc turns (radians) while the hands bend it"""
    return lerp(1.75,2.75,sm(t,.1,2.0))+.30*sm(t,2.,2.6)+(.012*math.sin(31*t) if 2.5<t<T1 else 0)+(3.2-3.05)*sm(t,T1-.35,.33)
def after(t): return 2.15*(1-math.exp(-(t-T1)/.17))+.10*(t-T1)
def U(t):
    """the time of the simulation; None: not broken yet"""
    if t<T1: return None
    if t<RW: return after(t)
    if t<RW+.75: return after(RW)*(1-sm(t,RW,.75))
    if t<T2: return None
    if t<T3: return UC*((t-T2)/(T3-T2))**1.6
    v=t-T3; return UC+.0006+2.3*(1-math.exp(-(v/1.15)**1.7))
def whole(a): k=a/L; s=(np.arange(N+1)/N-.5)*L; return np.stack([np.sin(s*k)/k,np.cos(s*k)/k-np.cos(a/2)/k],1)
def pieces(t):
    """list of (first node, last node, points)"""
    u=U(t)
    if u is None: return [(0,N,whole(turn(t) if t<T1 else 3.2))]
    i=max(0,min(int(np.searchsorted(U_,u,"right"))-1,len(U_)-2)); f=min(1.,max(0.,(u-U_[i])/(U_[i+1]-U_[i]))); o=[]
    for q in range(4):
        A,B=X_[i,q],X_[i+1,q]; ok=~np.isnan(A[:,0])
        if not ok.any(): continue
        n=np.nonzero(ok)[0]; P=A[n]; P=P*(1-f)+B[n]*f if (ok==~np.isnan(B[:,0])).all() else P; o.append((int(n[0]),int(n[-1]),P))
    return o
def bent(P):
    k=np.zeros(len(P)); a=P[1:-1]-P[:-2]; b=P[2:]-P[1:-1]; k[1:-1]=np.abs(np.arctan2(a[:,1]*b[:,0]-a[:,0]*b[:,1],(a*b).sum(1)))/h/K0; k[0]=k[1]; k[-1]=k[-2]; return k
NS=14
class Rod:
    def __init__(s,n):
        F=[(i*NS+q,i*NS+(q+1)%NS,(i+1)*NS+(q+1)%NS,(i+1)*NS+q) for i in range(N+2) for q in range(NS)]; s.o=mesh("rod%d"%n,np.zeros(((N+3)*NS,3)),F,PASTA()); s.o.data.color_attributes.new("Col","FLOAT_COLOR","POINT")
    def pose(s,a,b,P,heat):
        q=np.arange(-1,N+2); i=np.clip(q,a,b)-a; r=np.where((q<a)|(q>b),0.,RR); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; M=np.stack([-T[:,1],T[:,0]],1); an=np.arange(NS)/NS*math.tau; V=np.zeros((N+3,NS,3)); V[:,:,0]=P[i,0,None]+r[:,None]*np.cos(an)*M[i,0,None]; V[:,:,2]=P[i,1,None]+r[:,None]*np.cos(an)*M[i,1,None]; V[:,:,1]=r[:,None]*np.sin(an); move(s.o,V.reshape(-1,3))
        k=bent(P); k=np.convolve(np.pad(k,1,"edge"),[.25,.5,.25],"valid"); u=np.clip(k,0,1)[:,None]**1.5; v=np.clip((k-1.04)/.34,0,1)[:,None]; c=HOT[0]*(1-u)+HOT[1]*u; c=c*(1-v)+HOT[2]*v; c=NAT*(1-heat)+c*heat; C=np.ones((N+3,NS,4)); C[:,:,:3]=c[i][:,None]; s.o.data.color_attributes["Col"].data.foreach_set("color",C.astype(np.float32).ravel())
def PASTA():
    m=mat("pasta","#F5C23E",.45,spec=.35,coat=.15); T=m.node_tree
    if not any(n.type=="VERTEX_COLOR" for n in T.nodes): n=T.nodes.new("ShaderNodeVertexColor"); n.layer_name="Col"; b=T.nodes["Principled BSDF"]; T.links.new(n.outputs[0],b.inputs["Base Color"]); T.links.new(n.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=.16
    return m
def fist(d,sleeve):
    """a glove that holds something that runs along z; d -1: its arm goes to the left, 1: to the right"""
    w=mat("glove","#FFFFFF",.75,sheen=.3,spec=.25); P_=[]; f=lambda p:(-d*p[0],p[1],p[2])
    def cap(a,b,r): P_.append(mesh("cap",*tube([f(a),f(b)],r,18),w)); P_.extend([ball("ck",f(a),r,w,22),ball("ck",f(b),r,w,22)])
    for j in range(4): z=-.31+.205*j; cap((-.26,-.10,z),(.11,-.235,z),.108); cap((.11,-.235,z),(.20,-.04,z),.102)
    P_.append(ball("palm",f((-.30,.03,0)),.44,w,36,(.62,.60,1.))); cap((-.28,-.14,.36),(.06,-.27,.47),.105)
    a=np.array([-.80,.12,-.59]); a/=np.linalg.norm(a); p=np.array([-.36,.05,-.10]); q=lambda l:f(tuple(p+a*l)); P_.append(mesh("wrist",*tube([q(0),q(.55)],.21,24),w)); P_.append(mesh("slv",*tube([q(.52),q(.60),q(9.)],[.29,.335,.36],36),mat("slv"+sleeve,sleeve,.85,sheen=.3)))
    c=ring("cuff",.25,.095,w,40,12); c.location=q(.50); c.rotation_euler=Vector(f(tuple(a))).to_track_quat("Z","Y").to_euler(); P_.append(c); return group("fist",P_)
def chef(f,lean):
    """a chef's hat for a friend"""
    w=mat("chef","#FFFFFF",.85,sheen=.3,emit=.05); o=[lathe("band",[(.78,.55),(.80,.60),(.80,1.18),(.74,1.20),(0,1.20)],w,40)]+[ball("puff",(.52*math.cos(a),.52*math.sin(a),1.42),.50,w,26) for a in np.arange(6)/6*math.tau]+[ball("puff",(0,0,1.60),.62,w,30)]; g=group("chefg",o); g.parent=f.h; g.rotation_euler=(-.30,lean,0); g.scale=(f.k,)*3
def build():
    global HOT,NAT,rods,hands,fr,crumbs,CR
    reset("#DCEBFF",.85,expo=.36); HOT=[np.array(lin(c)[:3]) for c in("#FFF0A0","#FF8A12","#E60012")]; NAT=np.array(lin("#F5B010")[:3]); area("key",(-6,-11,9),(0,0,-.3),4.5,2500,"#FFF1DC"); area("fill",(9,-13,4),(0,0,-.5),10,1100,"#D6E6FF")
    ti=mat("tile","#2C62D2",.28,spec=.45,coat=.45); box("grout",(0,2.02,0),(40,.1,30),mat("grout","#BFD2F2",.9),0); [box("tile",(i*1.06+(.53 if j%2 else 0),1.92,j*1.06),(1.0,.14,1.0),ti,.05,3) for i in range(*((-10,11) if os.environ.get('WIDE') else (-5,6))) for j in range(-5,8)]
    box("top",(0,.2,ZT-.16),(30,3.5,.32),mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2),.07,uvs=.16); cb=mat("cab","#173A86",.5,spec=.3); box("cabi",(0,.35,ZT-4.3),(30,3.2,8),cb,0); [(box("door",(x,-1.28,ZT-2.3),(2.5,.12,3.5),mat("door","#2450A8",.45,coat=.2),.06),ball("knob",(x+(.95 if x<0 else -.95),-1.42,ZT-1.25),.10,mat("brass","#E3AE45",.25,metal=.85),20)) for x in(-9.45,-6.75,-4.05,-1.35,1.35,4.05,6.75,9.45)]
    en=mat("enamel","#E8352E",.22,spec=.5,coat=.6); pot=lathe("pot",[(0,0),(.66,0),(.74,.07),(.77,.96),(.84,1.0),(.84,1.05),(.77,1.07),(.72,1.0),(.70,.12),(0,.10)],en,64); pot.location=(.12,-.25,ZT); [move(o,o_) for o,o_ in()]; lathe("soup",[(0,.80),(.715,.80)],mat("soup","#CFEFFF",.08,spec=.7,coat=.8),48).location=(.12,-.25,ZT)
    for d in(-1,1): V,F=tube([(.12+d*(.78+.20*math.sin(a)),-.25+.22*math.cos(a),ZT+.78) for a in np.linspace(0,math.pi,12)],.05,10); mesh("ear",V,F,mat("bake","#20242E",.35,coat=.4))
    rods=[Rod(i) for i in range(3)]; hands=[fist(-1,"#16A05A"),fist(1,"#E8352E")]; fr=[Friend(n,x,-.62,ZT+.40,.40,hat=None) for n,x in zip(("pink","mint","orange","yellow"),(-2.40,-1.44,1.56,2.50))]; [chef(f,l) for f,l in zip(fr,(-.10,.08,-.08,.12))]
    rg=np.random.default_rng(5); CR=[(c,rg.uniform(-1.3,1.3),rg.uniform(-.2,1.9),rg.uniform(-.6,.2),rg.uniform(.016,.034)) for c in(0,1) for _ in range(9)]; cm=mat("crumb","#F5B010",.5,emit=.1); crumbs=[ball("crumb",(0,0,0),c[4],cm,12) for c in CR]
def pose(t):
    P=pieces(t); u=U(t); heat=sm(t,RW+.35,.5)*(1-sm(t,T3+.9,.7)); Pm=[p[2].mean(0) for p in P]
    if t>T4 and len(P)>2:      # the loose piece drops into the pot
        v=t-T4; a,b,Y=P[1]; c=Y.mean(0); d=Y[-1]-Y[0]; w0=math.atan2(d[1],d[0]); e=sm(t,T4,.55); w1=-math.pi/2+.22; w=(w1-w0)*e; z=max(c[1]-.5*17*v*v,ZT+.98+(.05*math.exp(-6*max(0,v-.66))*math.sin(30*v) if v>.66 else 0)); R=np.array([[math.cos(w),-math.sin(w)],[math.sin(w),math.cos(w)]]); Y=(Y-c)@R.T+np.array([lerp(c[0],.26,e),z]); P[1]=(a,b,Y)
    for i,r in enumerate(rods):
        show(r.o,i<len(P))
        if i<len(P): r.pose(*P[i],heat); r.o.location.y=(-.25*sm(t,T4,.4) if i==1 and t>T4 else 0)
    a=turn(t) if t<T1 else 3.2; be=math.pi/2-a/2; W=whole(a); jolt=.05*math.exp(-9*max(0,t-T1))*math.sin(60*(t-T1)) if T1<t<T1+.6 else 0.
    for d,g,p in((-1,hands[0],W[0]),(1,hands[1],W[-1])): dr=np.array([-d*math.sin(be),math.cos(be)]); q=p+dr*.20; g.location=(q[0]+d*abs(jolt),0,q[1]); g.rotation_euler=(0,-d*be,0)
    C=whole(3.2); hit=[C[52],X_[int(np.searchsorted(U_,UC))-1,1,79]]
    for o,(c,vx,vz,vy,r) in zip(crumbs,CR):
        du=(u or 0.)-(UC if c else 0.); on=u is not None and 0<du<2.4; show(o,on)
        if on: o.location=(hit[c][0]+vx*du,vy*du*.8,hit[c][1]+vz*du-.55*du*du)
    look=np.array([0.,0.,1.6]) if len(P)==1 else np.array([.4,0.,1.5]); bl=[.9,3.0,5.4,8.9,11.9,14.6,17.4,20.3,23.,25.6]
    for i,f in enumerate(fr):
        hp=hop(t,T1+.02+.05*i,.45,.5)+hop(t,T3+.10+.06*i,.45,.45)+(hop(t,T4+.55+.08*i,.42,.35)+hop(t,T4+1.1+.08*i,.42,.25)); tense=(t<T1 and t>.5) or (RW+.8<t<T3); f.pose(t,None,f.see(look if not(t>T4) else np.array([.2,-.3,ZT+.9])),-.15 if tense else 1.,hp,[b+.21*i for b in bl],turn=-.10*np.sign(f.p[0])); 
    anchor("c1",(hit[0][0],0,hit[0][1])); anchor("c2",(hit[1][0],0,hit[1][1])); anchor("l",(-1,0,0)); anchor("r",(1,0,0))
    for i,(s_,o) in enumerate((((.34,0)),((.42,.0)),((-.36,.0)))):
        if len(P)>2: m=P[i][2][len(P[i][2])*(2 if i==0 else 1)//(3 if i==0 else 2)]; anchor(f"p{i+1}",(m[0]+s_,0,m[1]))
        else: anchor(f"p{i+1}",(0,0,1))
    if t>T4+.6 and len(P)>2: m=max(P[1][2],key=lambda q:q[1]); anchor("p2",(m[0]+.40,-.25,m[1]-.16))
    if u is not None and len(P)>1: Y=P[1][2]; k=bent(Y)[3:-3]; j=int(np.argmax(k))+3; anchor("hot",(Y[j,0],0,Y[j,1])); anchor("hotn",(Y[j,0]+.55,0,Y[j,1]+.50)); anchor("kk",(float(k.max()),0,0))
    else: anchor("hot",(0,0,1.7)); anchor("hotn",(0,0,2)); anchor("kk",(1,0,0))
    z=sm(t,RW+.1,.9)*(1-sm(t,T3+.35,.9)); wd=6.35-1.65*z-.14*sm(t,0,go)*(1-z); zc=-.17; camera((.14*math.sin(t*.45),-30,zc+5.0),(0,0,zc),wd)
if __name__=="__main__": build(); run(pose)
