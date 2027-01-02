"""The two locks of a seat belt reel: a lever on the spool that is thrown outward when the belt is pulled out fast (webbing-sensitive lock, a centrifugal clutch), and a pendulum that swings forward when the car stops suddenly and pushes a pawl into the teeth (vehicle-sensitive lock)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.52
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["slo","lets","fas","lck","how","cd","go","a_","fly","spo","mov","spr","but","thr","tee","loc","cra","wei","lkk","noc","total"]
slo,lets,fas,lck,how,cd,go,a_,fly,spo,mov,spr,but,thr,tee,loc,cra,wei,lkk,noc,total=[Q(k,1e6) for k in E_]
TAU=math.tau; rad=math.radians; X2,X3=400.,800.; PSI=rad(-36); NAVY="#232B45"; RS=1.15; CZ=2.17
Rz=lambda p,a=PSI: np.array([p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a),p[2]])
CUTA=a_-.06; CUTX=cra-.35; HIT=cra+.42; CUTP=wei-.12; CUTE=noc-.14
# ------------------------------------------------ the strap around the friend
A0=np.array([1.95,1.00,4.45]); B0=np.array([-1.55,.45,1.12])
def strap(C,d=.27,w=.50,th=.05,M=70):
    u=B0-A0; L=np.linalg.norm(u); u=u/L; v=C-A0; v=v-v.dot(u)*u; h=np.linalg.norm(v); e1=v/h; e2=np.cross(u,e1); ph=math.acos(min(1,d/h)); n=max((math.cos(ph)*e1+s*math.sin(ph)*e2 for s in(-1,1)),key=lambda n:n[2]); q=np.cross(n,u); q=q if q[1]<0 else -q
    c=C-d*n-A0; cx,cy=c.dot(u),c.dot(q); r=math.sqrt((RS+.035)**2-d*d); a=np.linspace(0,TAU,240,endpoint=False); P=[(0.,0.),(L,0.)]+[(cx+r*math.cos(x),cy+r*math.sin(x)) for x in a]; P=sorted(p for p in P if 0<=p[0]<=L); H=[]
    for p in P:
        while len(H)>1 and (H[-1][0]-H[-2][0])*(p[1]-H[-2][1])-(H[-1][1]-H[-2][1])*(p[0]-H[-2][0])>=0: H.pop()
        H.append(p)
    H=np.array(H); S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(H,axis=0),axis=1))]; s=np.linspace(0,S[-1],M); X=np.interp(s,S,H[:,0]); Y=np.interp(s,S,H[:,1]); T=np.stack([np.gradient(X),np.gradient(Y)],1); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([-T[:,1],T[:,0]],1)
    return np.concatenate([A0+(X+N[:,0]*o)[:,None]*u+(Y+N[:,1]*o)[:,None]*q+n*b for o,b in((0,-w/2),(0,w/2),(th,w/2),(th,-w/2))])
def strapF(M=70): return [(j*M+i,j*M+i+1,((j+1)%4)*M+i+1,((j+1)%4)*M+i) for j in range(4) for i in range(M-1)]
# ------------------------------------------------ teeth
def toothring(name,n,root,tip,out,y0,y1,m,off):
    p=TAU/n; I=[]
    for k in range(n): a=off+k*p; I+=[(a,root),(a+.012,tip),(a+.26*p,tip),(a+.50*p,tip+(root-tip)*.33),(a+.75*p,tip+(root-tip)*.70)]
    N=len(I); V=[(r*math.cos(a),y,r*math.sin(a)) for y in(y0,y1) for a,r in I]+[(out*math.cos(a),y,out*math.sin(a)) for y in(y0,y1) for a,_ in I]; F=[]
    for i in range(N): j=(i+1)%N; F+=[(i,j,2*N+j,2*N+i),(N+i,3*N+i,3*N+j,N+j),(i,N+i,N+j,j),(2*N+i,2*N+j,3*N+j,3*N+i)]
    return crisp(mesh(name,V,F,m),32)
def wheel(name,n,root,tip,y0,y1,m):
    p=TAU/n; P=[]
    for k in range(n): a=k*p; P+=[(root*math.cos(a),root*math.sin(a)),((root+.5*(tip-root))*math.cos(a+.42*p),(root+.5*(tip-root))*math.sin(a+.42*p)),(tip*math.cos(a+.86*p),tip*math.sin(a+.86*p)),(tip*math.cos(a+.97*p),tip*math.sin(a+.97*p))]
    return slab(name,P,y1-y0,m,.02)
NT=14; PT=TAU/NT; ROOT,TIP,ROUT=2.90,2.52,3.25; RL=1.62; PV=np.array([1.45,0.]); OPEN=rad(27)
ARM=[(1.24,-.16),(1.52,-.25),(1.70,-.05),(1.80,.45),(1.72,1.02),(1.38,1.60),(1.02,2.02),(.70,2.20),(.62,2.04),(.80,1.70),(1.06,1.28),(1.24,.80),(1.27,.35)]; TP=np.array([.72,2.18])
def tipw(th,de):
    """where the tip of the lever is when the disk has turned by th and the lever is open by de"""
    v=TP-PV; c,s=math.cos(-de),math.sin(-de); p=PV+np.array([v[0]*c-v[1]*s,v[0]*s+v[1]*c]); c,s=math.cos(th),math.sin(th); return np.array([p[0]*c-p[1]*s,p[0]*s+p[1]*c])
ang=lambda p: math.atan2(p[1],p[0])
TL1=fly+.42; TL2=tee+.42
def om(t):
    if t<spo-.30: return 1.0*sm(t,a_-.6,.5)+5.2*sm(t,fly-.20,.30) if t<TL1 else 0.
    return .95*sm(t,mov-.45,.35)+4.6*sm(t,but+.05,.55) if t<TL2 else 0.
TG=np.arange(a_-.7 if a_<1e5 else 0,(tee+2 if tee<1e5 else 1),1/480); TH=np.r_[0,np.cumsum([om(t)/480 for t in TG])][:-1]; thr_=lambda t: float(np.interp(t,TG,TH)); th1,th2=thr_(TL1),thr_(TL2); SNAP=round((th2-th1)/PT)*PT-(th2-th1); OFF=(ang(tipw(th1,OPEN))+.035)%PT
def theta(t):
    r=.10*math.exp(-9*(t-TL1))*math.sin(30*(t-TL1)) if TL1<t<spo-.3 else .10*math.exp(-9*(t-TL2))*math.sin(30*(t-TL2)) if t>TL2 else 0.
    return thr_(t)+SNAP*sm(t,mov,max(.1,TL2-mov))-r*.5
def opening(t):
    f=lambda a,T: .50*sm(t,a,max(.05,T-a-.07))+.50*sm(t,T-.09,.09)
    return OPEN*(f(fly-.05,TL1) if t<spo-.45 else (1-sm(t,spo-.45,.30)) if t<spo else f(thr-.10,TL2))
def coil(a,b,turns=7,r=.11,k=90): a,b=np.array(a),np.array(b); d=b-a; L=np.linalg.norm(d); d/=L; n=np.array([-d[1],d[0]]); u=np.linspace(0,1,k); w=TAU*turns*u; e=np.clip(np.minimum(u,1-u)*9,0,1); return np.stack([a[0]+d[0]*L*u+n[0]*r*e*np.sin(w),-.40+r*e*np.cos(w),a[1]+d[1]*L*u+n[1]*r*e*np.sin(w)],1)
def spool(name,belt):
    mat("sew","#7687C4",.8)
    """the wound-up belt: rings of cloth on both ends, stripes on the outside"""
    g=[]; dk=mat("belt2","#38425F",.8,sheen=.3); b=lathe("roll",[(0,.45),(RL,.45),(RL,2.75),(0,2.75)],belt,72); b.rotation_euler=(-math.pi/2,0,0); b.data.transform(Matrix.Identity(4)); g.append(b)
    for r in(.9,1.1,1.3,1.5): h=hoop("lay",r,.022,dk,72,6); h.location=(0,.45,0); g.append(h)
    for k in range(9): a=TAU*k/9; x=box("sew",(0,0,0),(.03,.34,.62),mat("sew2","#C9D4FF",.7),0); x.location=(RL*math.cos(a)*1.003,1.6,RL*math.sin(a)*1.003); x.rotation_euler=(0,-a,0); g.append(x)
    return group(name,g)
def build():
    global fr,G1,stm,stc,sled,block,rails,buds,disk,arm,cl,clm,sp2,sp3,dash2,dash3,wh3,pend,strk,stars_
    reset("#7C8CF0",.74,expo=.16); area("key",(-9,-13,16),(0,0,1.5),7,3000,"#FFF0DA"); area("fill",(11,-13,9),(0,0,1.5),9,1050,"#D5E2FF"); sh=[]
    for X in(X2,X3): area("k%d"%X,(X-8,-13,11),(X,0,0),6,2600,"#FFF0DA"); area("f%d"%X,(X+10,-12,6),(X,0,0),9,1000,"#D5E2FF")
    fl=mat("labf","#93A2F2",.75); wl=mat("labw","#5A68DB",.9); wh=mat("whi","#FFFFFF",.6); bk=mat("blk","#1E2336",.6); ye=mat("yel","#FFD23F",.5,coat=.3); belt=mat("belt",NAVY,.75,sheen=.35); steel=mat("steel","#D5DDEC",.28,metal=.75); dark=mat("dsteel","#5C6886",.4,metal=.6); red=mat("red","#F2404F",.32,coat=.6)
    box("floor",(0,0,-.3),(90,60,.6),fl,0); box("wall",(0,9,10),(90,.5,26),wl,0); box("skirt",(0,8.7,.35),(90,.2,.7),mat("skirt","#414DB8",.8),0)
    for x in(-3.9,5.3):      # crash test marks on the wall
        for q in range(4): a0=q*math.pi/2; P=[(0,0)]+[(.95*math.cos(a0+a),.95*math.sin(a0+a)) for a in np.linspace(0,math.pi/2,16)]; o=slab("mk",P,.06,wh if q%2 else bk,.0); o.location=(x,8.70,3.5)
    # the sled with the seat, in its own frame: forward is -y
    se=mat("seat","#FF8A2B",.55,sheen=.3,coat=.1); s2=mat("seat2","#FFB15E",.55,sheen=.3); P=[]; P+=[box("sl",(.25,-.15,.42),(5.6,6.3,.34),mat("sled","#F4F7FF",.35,coat=.4),.12)]
    P+=[box("bs",(0,-.25,1.02),(2.95,3.0,.92),se,.34),box("bsi",(0,-.35,1.30),(1.75,2.6,.50),s2,.22)]; [P.append(box("bl",(s*1.22,-.30,1.36),(.56,2.8,.62),se,.24)) for s in(-1,1)]
    b=[box("bk",(0,0,1.85),(2.95,.85,3.9),se,.36),box("bki",(0,-.28,1.95),(1.75,.55,3.2),s2,.24),box("hr",(0,-.05,4.45),(1.65,.62,1.10),se,.28)]+[box("bw",(s*1.24,-.28,1.75),(.52,.75,3.1),se,.24) for s in(-1,1)]; bg=group("back",b); bg.location=(0,1.30,1.10); bg.rotation_euler=(rad(-9),0,0); P.append(bg)
    P+=[box("pil",(2.42,1.15,2.95),(.42,.95,5.0),mat("pil","#E9EEFC",.45,coat=.3),.16),box("ret",(2.36,1.00,1.35),(.80,1.30,1.50),red,.16),box("bst",(1.96,1.00,3.10),(.06,.52,2.9),belt,0),box("drg",(2.02,1.00,4.50),(.30,.75,.34),steel,.10)]
    P+=[box("bu",(-1.60,.42,1.20),(.36,.46,.62),bk,.08),box("bur",(-1.60,.17,1.36),(.22,.06,.24),red,.03)]; [P.append(lathe("whl",[(0,-.16),(.27,-.16),(.27,.16),(0,.16)],bk,32)) for _ in range(4)]; [(setattr(o,"location",(x,y,.20)),setattr(o,"rotation_euler",(0,math.pi/2,0))) for o,(x,y) in zip(P[-4:],((-2.3,-2.3),(2.8,-2.3),(-2.3,2.1),(2.8,2.1)))]
    stm=mesh("strap",strap(np.array([0,-.05,CZ])),strapF(),belt); P.append(stm); G1=group("sled",P); G1.rotation_euler=(0,0,PSI)
    rails=[box("rail",(0,0,.04),(.20,60,.08),steel,0) for _ in range(2)]; [(setattr(o,"rotation_euler",(0,0,PSI)),setattr(o,"location",tuple(Rz((x,0,.04))))) for o,x in zip(rails,(-2.3,2.8))]
    bl=[box("blk",(0,0,.95),(6.6,1.0,1.9),ye,.10)]+[slab("st",[(x,.14),(x+.55,.14),(x+1.15,1.76),(x+.60,1.76)],.04,bk,0) for x in np.arange(-3.1,2.3,1.15)]; bl+=[slab("st",[(x,.14),(x+.55,.14),(x+1.15,1.76),(x+.60,1.76)],.04,bk,0) for x in np.arange(-3.1,2.3,1.15)]; [setattr(o.location,"y",.52 if i<5 else -.52) for i,o in enumerate(bl[1:])]; block=group("block",bl); block.rotation_euler=(0,0,PSI)
    fr=[Friend("mint",0,0,0,RS,hat=None),Friend("yellow",-3.2,2.6,.72,.72,hat=None),Friend("pink",3.9,3.9,.72,.72,hat=None)]; stars_=[slab("star",[((.34 if k%2 else .15)*math.sin(TAU*k/10),(.34 if k%2 else .15)*math.cos(TAU*k/10)) for k in range(10)],.10,ye,.02) for _ in range(9)]
    # the spool with the lever
    box("pl2",(X2,4.2,0),(190,.4,90),wl,0); rg=toothring("teeth",NT,ROOT,TIP,ROUT,-.28,.22,mat("ringt","#EDF2FF",.30,metal=.15,coat=.5),OFF); rg.location=(X2,0,0); box("foot",(X2,1.2,-3.55),(6.4,3.6,.55),dark,.14); [box("leg",(X2+s*2.2,0,-3.0),(.9,.46,1.1),mat("ringt"),.06) for s in(-1,1)]
    d=lathe("disk",[(0,-.02),(2.24,-.02),(2.24,.24),(0,.24)],mat("disk","#FFD23F",.35,coat=.5),90); d.rotation_euler=(-math.pi/2,0,0); hub=lathe("hub",[(0,-.34),(.42,-.34),(.42,.1),(0,.1)],steel,40); hub.rotation_euler=(-math.pi/2,0,0); pn=lathe("pin",[(0,-.44),(.15,-.44),(.15,.1),(0,.1)],steel,28); pn.rotation_euler=(-math.pi/2,0,0); pn.location=(PV[0],0,PV[1]); p2=lathe("pin2",[(0,-.46),(.10,-.46),(.10,.1),(0,.1)],steel,24); p2.rotation_euler=(-math.pi/2,0,0); p2.location=(-.25,0,1.02)
    dots=[]; 
    for k in range(3): a=rad(150+50*k); q=lathe("dot",[(0,-.045),(.20,-.045),(.20,.05),(0,.05)],mat("dot","#E0A11E",.5),28); q.rotation_euler=(-math.pi/2,0,0); q.location=(1.55*math.cos(a),0,1.55*math.sin(a)); dots.append(q)
    disk=group("diskg",[d,hub,pn,p2]+dots); disk.location=(X2,0,0); a=slab("arm",[(x-PV[0],z-PV[1]) for x,z in ARM],.24,red,.05); a.location=(0,-.22,0); arm=group("armg",[a]); arm.parent=disk; arm.location=(PV[0],0,PV[1]); cv,cf=tube(coil((-.25,1.02),(1.1,1.1)),.030,8); cl=mesh("coil",cv,cf,steel); cl.parent=disk; cl.location=(0,0,0)
    sp2=spool("sp2",belt); sp2.location=(X2,0,0); box("bs2",(X2+RL+.04,1.60,6.),(.08,2.24,12.),belt,0); dash2=[box("ds",(X2+RL+.085,1.60,0),(.012,.34,.62),mat("sew2","#C9D4FF",.7),0) for _ in range(10)]; [box("ed",(X2+RL+.085,1.60+e_,6.),(.010,.07,12.),mat("sew"),0) for e_ in(-.95,.95)]
    # the wheel with the pendulum
    box("pl3",(X3,4.2,0),(190,.4,90),wl,0); w=wheel("wh3",16,1.86,2.24,-.28,.22,mat("disk")); h=lathe("hub",[(0,-.40),(.42,-.40),(.42,.1),(0,.1)],steel,40); h.rotation_euler=(-math.pi/2,0,0); wh3=group("wh3g",[w,h]+[o for o in ()]); wh3.location=(X3+.55,0,.75); sp3=spool("sp3",belt); sp3.location=(X3+.55,0,.75); box("bs3",(X3+.55+RL+.04,1.60,6.75),(.08,2.24,12.),belt,0); dash3=[box("ds",(X3+.55+RL+.085,1.60,0),(.012,.34,.62),mat("sew2"),0) for _ in range(10)]; [box("ed",(X3+.55+RL+.085,1.60+e_,6.75),(.010,.07,12.),mat("sew"),0) for e_ in(-.95,.95)]
    box("foot3",(X3+.1,1.2,-3.55),(7.4,3.6,.55),dark,.14); box("post3",(X3-2.35,.55,-1.9),(.62,.40,3.4),dark,.10); box("leg3",(X3+.55,3.0,-1.5),(1.2,.3,4.4),dark,.06)
    f=slab("fing",[(-.24,-.10),(.10,-.24),(.30,.02),(1.02,.80),(.98,.98),(.72,.94)],.26,red,.05); f.location=(0,-.05,0); r_=box("rod",(0,-.05,-1.05),(.16,.16,2.0),steel,.03); wt=ball("wgt",(0,-.05,-2.15),.66,mat("wgt","#C4CDDF",.16,metal=.95),48); pv=lathe("pv",[(0,-.34),(.17,-.34),(.17,.45),(0,.45)],steel,30); pv.rotation_euler=(-math.pi/2,0,0); pend=group("pend",[f,r_,wt,pv]); pend.location=(X3-2.35,0,-.30)
    strk=[box("sk",(0,3.6,0),(3.2,.02,.10),mat("sk","#AEB9FF",.9,emit=.5),0) for _ in range(12)]
def jerk(t,T,a=.46): q=t-T; return 0. if q<0 else a*min(1.,q/.07)*math.exp(-max(0.,q-.07)*5.5)*(1+.25*math.sin(q*40)*math.exp(-q*9))
def lean(t):
    if t<CUTA: return 1.42*sm(t,.22,1.25)-1.42*sm(t,1.62,.42)+sum(jerk(t,T) for T in(fas+.20,lck+.10,lck+.50,cd+1.15))
    if t<CUTE: return -.10+.95*min(1.,max(0.,(t-HIT)/.08))*math.exp(-max(0.,t-HIT-.08)*3.2)
    return 0.
def pose(t):
    b=[1.3,3.4,6.0,9.5,13.,17.,20.,23.6,25.5]; pl=1 if t<CUTA or CUTX<=t<CUTP or t>=CUTE else 2 if t<CUTX else 3
    # ---- the seat
    run_=CUTX<=t<CUTP; of=0.
    if run_: of=-19.*max(0.,HIT-t)+(0. if t<HIT else .35*math.exp(-7*(t-HIT))*abs(math.sin(11*(t-HIT))))*-1
    f=Rz((0,-1,0)); base=np.array([.15,.35,0])+f*of; G1.location=tuple(base); le=lean(t); C=np.array([.0,.02-le,CZ-.10*min(1,abs(le))]); move(stm,strap(C,.27+.24*max(0.,min(1.,le/1.42)))); joy=sum(hop(t,noc+x,.34,.40) for x in(.10,.55)) if t>CUTE else 0.
    sad=(sm(t,lck+.05,.2) if t<CUTA else 0.); look=(-.1,-.9) if t<fas else (.9,-.35) if how<t<CUTA else (-.2,-.9); scare=1. if run_ else 0.
    fr[0].pose(t,tuple(base+Rz(C)+np.array([0,0,joy])),look,1.-1.25*sad-1.6*scare*sm(t,HIT-.5,.3),0.,b,on=True); [fr[i].pose(t,fr[i].p,((.7,-.8),(-.6,-.8))[i-1],1.-1.1*sad-1.7*scare,sum(hop(t,T+.08*i,.34,.5) for T in(noc+.2,noc+.65)) if t>CUTE else 0.,[x+.4*i for x in b]) for i in(1,2)]
    show(block.children[0],run_); [show(o,run_) for o in block.children]; block.location=tuple(np.array([.15,.35,0])+f*(3.30+.52+(.25*math.exp(-6*(t-HIT))*abs(math.sin(14*(t-HIT))) if t>HIT else 0.)))
    for i,o in enumerate(stars_):
        q=t-HIT; on=run_ and 0<q<.9; show(o,on)
        if on: a=TAU*i/9+.3; o.location=tuple(np.array([.15,.35,1.9])+f*3.4+np.array([2.6*q*1.6*math.cos(a),-.6,2.2*q*1.6*math.sin(a)+.8*q-2.6*q*q])); o.rotation_euler=(0,q*5+i,0); k=1-sm(t,HIT+.45,.4); o.scale=(max(.01,k),)*3
    # ---- the lever
    th=theta(t); de=opening(t); disk.rotation_euler=(0,-th,0); arm.rotation_euler=(0,de,0); sp2.rotation_euler=(0,-th,0); v=np.array([1.16,1.06])-PV; c,s=math.cos(-de),math.sin(-de); e=PV+np.array([v[0]*c-v[1]*s,v[0]*s+v[1]*c]); move(cl,tube(coil((-.25,1.02),e),.030,8)[0])
    for k,o in enumerate(dash2): o.location=(X2+RL+.085,1.60,((k*1.2+th*RL)%12.)+.3)
    tp=tipw(th,de); anchor("tip",(X2+tp[0],-.3,tp[1])); m=tipw(th,de*.5)*.72; anchor("lev",(X2+m[0]*1.,-.4,m[1])); cc=(np.array([-.25,1.02])+e)/2; c,s=math.cos(th),math.sin(th); anchor("spr",(X2+cc[0]*c-cc[1]*s,-.4,cc[0]*s+cc[1]*c)); anchor("st0",(X2+RL+.1,.5,3.55)); anchor("st1",(X2+RL+.1,.5,5.0)); anchor("roll",(X2-RL*.75,1.6,RL*.75)); anchor("c2",(X2,0,0))
    # ---- the pendulum
    TL3=lkk+.10; sw=sm(t,wei+.72,max(.15,TL3-wei-.72)); wob=.07*math.exp(-5*(t-TL3))*math.sin(24*(t-TL3)) if t>TL3 else 0.; pend.rotation_euler=(0,rad(22.5)*(sw*sw)-abs(wob)*.5,0); w0=rad(199.5); w3=(1.6*(t-TL3)*(1 if t<TL3 else 0)); wh3.rotation_euler=(0,-(w0+w3-.97*TAU/16+.02),0); sp3.rotation_euler=(0,-w3,0)
    for k,o in enumerate(dash3): o.location=(X3+.55+RL+.085,1.60,((k*1.2+w3*RL)%12.)+1.0)
    rr=np.random.default_rng(4); STP=wei+.72
    for i,o in enumerate(strk): x=(rr.uniform(0,18)+26*min(t,STP))%18-9; o.location=(X3+x,3.6,rr.uniform(-5,6)); show(o,pl==3 and t<STP+.02)
    a=rad(22.5)*sw*sw; anchor("wg",(X3-2.35-2.15*math.sin(a),-.7,-.30-2.15*math.cos(a))); anchor("fg",(X3-1.55,-.3,.55))
    # ---- the camera
    sh=(.10*math.exp(-7*(t-HIT))*math.sin(55*(t-HIT)) if run_ and t>HIT else 0.)+(.06*math.exp(-9*(t-STP))*math.sin(60*(t-STP)) if pl==3 and t>STP else 0.)+sum(.05*math.exp(-9*(t-T))*math.sin(60*(t-T)) for T in(TL1,TL2) if pl==2 and t>T)
    if pl==1: el=rad(21); z=sm(t,how,1.2) if t<CUTA else 0.; Z=np.array([.25,0,2.35]); wide=8.7-.45*sm(t,0,1.)-.5*z if t<CUTA else 9.6 if run_ else 8.6; yw=.03*math.sin(t*.5); cam=Z+26*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)]); camera(tuple(cam+np.array([sh,0,sh])),tuple(Z+np.array([sh,0,sh])),wide)
    elif pl==2:
        k=sm(t,spo-.35,.55); c_=sm(t,but-.25,.6); yw=rad(15)+rad(49)*k*(1-sm(t,mov-.45,1.0)); el=rad(12); Z=np.array([X2+.1,.3,.55+.35*k-.5*c_]); wide=8.6+.55*k-1.15*c_; camera(tuple(Z+26*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])+np.array([sh,0,sh])),tuple(Z+np.array([sh,0,sh])),wide)
    else: yw=rad(12); el=rad(10); Z=np.array([X3-.45,.3,.20]); camera(tuple(Z+26*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])+np.array([sh,0,sh])),tuple(Z+np.array([sh,0,sh])),8.3)
    anchor("me",tuple(base+Rz(C)+np.array([0,0,RS]))); anchor("ret",tuple(base+Rz((2.36,.30,1.35))))
if __name__=="__main__": build(); run(pose)
