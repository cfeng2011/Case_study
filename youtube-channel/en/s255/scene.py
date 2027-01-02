"""Three lanes of a crash-test hall, one above the other: two equal cars head-on at 50 each, one car against a wall at 50, one against a wall at 100. The crush depth grows with the speed (linear, as in Campbell's model): .55 at 50, .275 at 25, 1.10 at 100. At the end a parked car is hit at 50: both move on with 25."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.20
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["cras","each","wal","hun","cd","go","a_","mid","bot","nob","jus","ech","cru","par","jst","total"]
cras,each,wal,hun,cd,go,a_,mid,bot,nob,jus,ech,cru,par,jst,total=[Q(k,1e6) for k in E_]
TAU=math.tau; NOSE=1.70; XF=.45; Z_=NOSE-XF; D50,D25,D100=.55,.275,1.06; V50=7.2; ROW=(3.55,.55,-2.45)      # floors of the three lanes
T1=cras+.36; T2=a_+.22; C1=mid-.16; TS0=bot-.10; TS1=nob+.55; C2=ech-.10; T4=ech+1.02; T5=cru+1.28; C3=par-.16; T6=par+1.42; T7=jst+1.05
# ------------------------------------------------ one car that can crumple
NX,NC=112,28; X0_=-1.70
def prof(x):
    """height of the top and half width of the body at x"""
    top=np.interp(x,[-1.70,-1.58,-1.30,-.95,-.80,.20,.45,.80,1.35,1.60,1.70],[.74,.93,1.02,1.04,.98,.98,1.04,1.02,.93,.83,.70]); w=np.interp(x,[-1.70,-1.55,-1.2,1.2,1.55,1.70],[.62,.75,.80,.80,.75,.60]); return top,w
XS=np.r_[np.linspace(X0_,XF,42)[:-1],np.linspace(XF,NOSE,NX-41)]; TOP,WID=prof(XS); BOT=np.interp(XS,[-1.70,-1.55,1.55,1.70],[.42,.30,.30,.42]); A_=np.linspace(0,TAU,NC,endpoint=False)
se=lambda v,n: np.sign(v)*np.abs(v)**(2/n); CY=se(np.cos(A_),4.2); CZ=se(np.sin(A_),4.2)
def squeeze(x,c):
    k=c/Z_; p=1+.6*(1-k); u=np.clip((np.asarray(x,float)-XF)/Z_,0,1); return np.where(np.asarray(x)>XF,XF+Z_*(u-k*u**p),x)
def body(c):
    k=c/Z_; u=np.clip((XS-XF)/Z_,0,1); x=squeeze(XS,c); tri=2*np.abs(((u*4.5+.25)%1)-.5)*2-1; en=np.clip(u/.18,0,1)*np.clip((1-u)/.04,0,1)**.5; g=1+.34*min(k,.62)*tri*en; w=WID*(1+.25*k*en)*g; h=(TOP-BOT)/2; z=(TOP+BOT)/2; up=.62*min(k,.55)*np.sin(math.pi*u)**1.3
    V=np.zeros((len(XS),NC,3)); V[:,:,0]=x[:,None]; V[:,:,1]=w[:,None]*CY[None,:]; zz=(h*g)[:,None]*CZ[None,:]; V[:,:,2]=z[:,None]+zz+(up[:,None])*np.clip((CZ[None,:]+.6)/1.6,0,1); V[:,:,0]+=(.10*k*np.sin(3*A_)[None,:]+.05*k*np.sin(5*A_+1)[None,:])*en[:,None]*u[:,None]*(u[:,None]<.97)
    return V.reshape(-1,3)
def bodyF():
    F=[]; n=len(XS)
    for i in range(n-1):
        for j in range(NC): a,b=i*NC+j,i*NC+(j+1)%NC; F.append((a,b,b+NC,a+NC))
    F+=[tuple(range(NC-1,-1,-1)),tuple(range((n-1)*NC,n*NC))]; return F
class Car:
    def __init__(s,col,fr,sg=1):
        s.sg=sg; s.f=fr; m=mat("car"+col,col,.28,coat=.9); dk=mat("dark","#232B3E",.5); s.b=mesh("body",body(0.),bodyF(),m); lt=mat("lamp","#FFF6CF",.2,coat=.6,emit=.5); red=mat("tail","#FF3B3B",.3,coat=.6); wht=mat("whi","#FFFFFF",.6); blk=mat("blk","#1E2336",.6); ye=mat("yel","#FFD23F",.5,coat=.3); gl=mat("gls","#CFEFFF",.05,spec=.9,coat=.6,alpha=.42); hub=mat("hub","#E8EDF6",.3,metal=.5)
        s.bu=box("bump",(0,0,0),(.13,1.50,.24),mat("bumper","#E9EEF7",.3,metal=.55),.06); s.bb=box("bumpb",(-1.72,0,.46),(.12,1.46,.24),mat("bumper"),.06); s.hl=[ball("hl",(0,0,0),.15,lt,20,(.55,1,1)) for _ in(0,1)]; s.tl=[box("tl",(-1.66,y*.58,.74),(.10,.24,.15),red,.04) for y in(-1,1)]
        s.sk=box("sill",(-.60,0,.37),(2.0,1.66,.10),dk,.04); s.ws=mesh("ws",[(.40,-.68,1.00),(.40,.68,1.00),(.12,.56,1.56),(.12,-.56,1.56)],[(0,1,2,3)],gl,smooth=False); s.wf=mesh("wf",*tube([(.40,-.68,.98),(.12,-.56,1.56),(.12,.56,1.56),(.40,.68,.98)],.035,8),mat("bumper")); s.st=box("seat",(-.93,0,1.22),(.20,1.1,.62),dk,.09)
        s.w=[]
        for x in(-1.05,1.08):
            for y in(-.70,.70): r=lathe("tire",[(0,-.14),(.26,-.14),(.38,-.11),(.40,-.05),(.40,.05),(.38,.11),(.26,.14),(0,.14)],dk,40); h=lathe("hub",[(0,-.155),(.21,-.155),(.21,.155),(0,.155)],hub,24); n=[box("nut",(.12*math.cos(a),.12*math.sin(a),0),(.05,.05,.33),dk,0) for a in(0,TAU/3,2*TAU/3)]; g=group("wheel",[r,h]+n); g.rotation_mode="QUATERNION"; s.w.append((g,x,y))
        s.mk=[]
        for q in range(4): a0=q*math.pi/2; P=[(0,0)]+[(.21*math.cos(a0+a),.21*math.sin(a0+a)) for a in np.linspace(0,math.pi/2,9)]; o=slab("mk",P,.02,ye if q%2 else blk,0); o.location=(-.42,-.815,.68); s.mk.append(o)
        s.ab=ball("airbag",(.10,-.05,1.36),.36,mat("airbag","#FFFFFF",.85,sheen=.3),30); s.all=[s.b,s.bu,s.bb,s.sk,s.ws,s.wf,s.st,s.ab]+s.hl+s.tl+s.mk+[w[0] for w in s.w]; s.g=group("car",s.all); s.g.scale=(sg,1,1); s.c=-1.
    def set(s,t,x,z,c,spin,mood,look,bl,lurch=0.,bag=0.,on=True,sh=0.,lids=False):
        [show(o,on) for o in [s.b,s.bu,s.bb,s.sk,s.ws,s.wf,s.st]+s.hl+s.tl+s.mk]; [show(q,on) for w in s.w for q in w[0].children]; show(s.ab,on and bag>.02)
        if on and abs(c-s.c)>1e-5: move(s.b,body(c)); s.c=c
        n=float(squeeze(NOSE,c)); s.g.location=(x,0,z+sh); k=c/D100; s.bu.location=(n+.03,0,.46+.10*k); s.bu.rotation_euler=(.10*k,.35*k,.10*k); [(setattr(h,"location",(n+.01-.03*k,y*.50,.72+.16*k)),setattr(h,"rotation_euler",(0,-.5*k,0))) for h,y in zip(s.hl,(-1,1))]; s.ab.scale=(max(.01,bag),)*3
        for g,wx,wy in s.w:
            yaw=0.; xx=wx
            if wx>0: yaw=math.radians(50)*min(1,k*1.05)*(1 if wy<0 else -1)*(1 if c>0 else 0); xx=min(float(squeeze(wx,c)),n-.40*math.cos(yaw)-.03)
            g.location=(xx,wy,.40); g.rotation_quaternion=Matrix.Rotation(yaw,4,"Z").to_quaternion()@Matrix.Rotation(math.pi/2,4,"X").to_quaternion()@Matrix.Rotation(-spin,4,"Z").to_quaternion()
        s.f.pose(t,(x+s.sg*(-.46+lurch),-.06,z+1.37+sh),(look[0],look[1]),mood,0.,bl,on=on)
def hitx(t,T,v,d,tau=None):
    """x of the car's middle against a line at 0, and the crush"""
    q=t-T
    if q<0: return -NOSE+v*q,0.,v
    w=v/d; m=math.pi/2/w
    if q<m: c=d*math.sin(w*q); return -NOSE+c,c,v*math.cos(w*q)
    r=.10*(1-math.exp(-9*(q-m))); return -NOSE+d-r,d,0.
def lur(t,T,k=1.): q=t-T; return 0. if q<0 else .20*k*(math.sin(min(1.,q/.12)*math.pi/2))*math.exp(-2.6*max(0,q-.12))*math.cos(5*max(0,q-.12))
def bag(t,T): q=t-T-.03; return 0. if q<0 else min(1.,q/.07)*(1-.35*sm(t,T+.7,1.2))
class Bits:
    def __init__(s,n,seed):
        rg=np.random.default_rng(seed); M=[mat("b%d"%i,c,.3,coat=.4,emit=.1) for i,c in enumerate(("#CFEFFF","#E9EEF7","#FFC21F","#FFF6CF"))]; s.o=[box("bit",(0,0,0),tuple(rg.uniform(.05,.14,3)),M[i%4],0) for i in range(n)]; s.v=rg.uniform(-1,1,(n,3)); s.r=rg.uniform(-9,9,(n,3)); s.pf=[ball("pf",(0,0,0),.3,mat("dust","#FFFFFF",1.,alpha=.55,emit=.45),14) for _ in range(9)]; s.w=rg.uniform(-1,1,(9,3))
    def set(s,t,T,x,z,k=1.,end=1e9,one=False):
        q=t-T; on=0<=q and t<end
        for o,v,r in zip(s.o,s.v,s.r):
            show(o,on)
            if on: vx=v[0]*2.6*k-(1.2*k if one else 0); vz=2.4*k+1.9*k*(v[2]+1); h=.9; tl=(vz+math.sqrt(vz*vz+2*11*(h-.05)))/11; u=min(q,tl); o.location=(x+vx*u,-.95-.9*abs(v[1])*min(1,u*1.5),z+max(.05,h+vz*u-5.5*u*u)); o.rotation_euler=tuple(r*u)
        for o,v in zip(s.pf,s.w):
            u=q/.55; a=on and u<1; show(o,a)
            if a: o.location=(x+v[0]*1.1*k*u**.5-(.4 if one else 0),-.5+v[1]*.5,z+.5+.55*v[2]+.9*u); o.scale=(max(.02,k*(.4+.8*math.sin(math.pi*min(1,u*.9+.1)))),)*3
def build():
    global cars,walls,bits,lineb,thin,crowd
    reset("#8FB4F5",.78,expo=.14); area("key",(-9,-15,13),(0,0,.5),8,3900,"#FFF0DA"); area("fill",(11,-13,6),(0,0,0),9,1500,"#D5E2FF"); area("low",(-1,-10,-1.5),(0,0,-5.6),6,1100,"#FFF3E2"); wl=mat("hallw","#4E74D8",.9); wh=mat("whi","#FFFFFF",.6); bk=mat("blk","#1E2336",.6); ye=mat("yel","#FFD23F",.5,coat=.3); asp=mat("asp","#5B6480",.95); con=mat("conc","#DDE3EE",.85)
    box("wall",(0,4.4,0),(70,.5,60),wl,0)
    for i in range(-9,10): box("rul",(i*1.0,4.12,0),(.035,.02,60),mat("rule","#6C8FE8",.9),0)
    for i in range(-16,17): box("rul",(0,4.12,i*1.0),(70,.02,.035),mat("rule"),0)
    for z in ROW:
        box("lane",(0,.10,z-.16),(70,3.6,.32),asp,0); box("lanef",(0,-1.72,z-.19),(70,.06,.30),ye,0)
        for i in range(-16,17): o=slab("st",[(0,0),(.34,0),(.64,.30),(.30,.30)],.03,bk,0); o.location=(i*.68,-1.765,z-.34)
        [box("dash",(-15+i*1.25,-1.05,z+.006),(.62,.09,.012),wh,0) for i in range(25)]
    box('hfl',(0,0,ZH-.3),(70,8.8,.6),mat('hallf','#8D9BE0',.8),0); box('hsk',(0,4.05,ZH+.3),(70,.2,.6),mat('hallk','#3A5BC0',.8),0); [box('leg',(x,2.3,(ROW[0]+ZH)/2),(.34,.34,ROW[0]-ZH),mat('legm','#C9D4EE',.4,metal=.4),.03) for x in(-4.45,4.45)]; crowd=[Friend(n,x,-.8-.3*i,ZH+.66,.66,hat=None) for i,(n,x) in enumerate((('yellow',-2.35),('pink',.15),('mint',2.55)))]
    walls=[]
    for z in ROW[1:]:
        g=[box("wl",(.62,.15,z+1.15),(1.24,2.5,2.30),con,.05)]+[slab("ws",[(.04,z+y),(.04,z+y+.30),(1.20,z+y+.88),(1.20,z+y+.58)],.03,mat("red","#F2404F",.5),0) for y in(.14,.76,1.36)]; [setattr(o.location,"y",-1.13) for o in g[1:]]; walls.append(g)
    thin=box("thin",(0,0,0),(.16,2.6,2.3),mat("conc2","#F4F7FF",.8),.03); lineb=box("lineb",(0,-.1,ROW[0]+.012),(.10,3.2,.02),mat("lin","#FFD23F",.4,emit=1.2),0)
    F_=[Friend("mint",0,0,0,.50,hat=None),Friend("yellow",0,0,0,.50,hat=None),Friend("mint",0,0,0,.50,hat=None),Friend("mint",0,0,0,.50,hat=None),Friend("pink",0,0,0,.50,hat=None)]; cars=[Car("#FFC21F",F_[0]),Car("#F2404F",F_[1],-1),Car("#FFC21F",F_[2]),Car("#FFC21F",F_[3]),Car("#35C2A0",F_[4],-1)]; bits=[Bits(20,3),Bits(16,5),Bits(26,8)]
def rolls(x): return x/.40
ZH=-5.85
def pose(t):
    bl=[1.7,3.9,5.4,7.6,9.5,12.3,14.9,17.4,19.6,22.3,24.4,26.6]; Q_=.03*math.sin(t*47)
    # ---------------- lane 1
    if t<C1: x,c,v=hitx(t,T1,V50,D50); p1=(x,c,T1); end=C1
    elif t<C2:      # slow motion
        u=sm(t,TS0,TS1-TS0) if t>TS0 else 0.; x=-NOSE-1.65*(1-sm(t,C1-.2,TS0-C1+.2)) if t<TS0 else -NOSE+D50*(1-(1-min(1,(t-TS0)/(TS1-TS0)))**1.7); c=max(0.,x+NOSE); x-=.07*sm(t,TS1,.5); p1=(x,c,1e9 if t<TS0 else TS0+.10); v=1.
    elif t<C3: x,c,v=hitx(t,T4,V50,D50); p1=(x,c,T4); end=C3
    else: p1=None; v=0
    l1,l2=cars[0],cars[1]
    if p1:
        x,c,T=p1; h=t>=T; slow=C1<=t<C2; md=-1. if (h or t>T-.28) else .9; lk=(.75,-.05) if not h or t<T+.9 else (.1,-.7); lu=lur(t,T) if not slow else .16*sm(t,TS0,TS1-TS0); bg=bag(t,T) if not slow else sm(t,TS0+.35,.5); s_=.05*math.exp(-7*(t-T))*abs(math.sin(38*(t-T))) if h and not slow else 0.
        l1.set(t,x,ROW[0],c,rolls(x),md,lk,bl,lu,bg,True,s_); l2.set(t,-x,ROW[0],c,rolls(x),md,(-lk[0],lk[1]),[b+.6 for b in bl],lu,bg,True,s_); bits[0].set(t,T if not slow else 1e9,0,ROW[0],1.,C1 if t<C1 else C3)
        cars[4].set(t,90,ROW[0],0,0,1,(0,0),bl,on=False)
    else:          # the parked car: after the contact both go on together, half as fast
        q=t-T6; l2.set(t,90,ROW[0],0,0,1,(0,0),bl,on=False)
        if q<0: x=-NOSE+V50*q; c=0.; X=0.
        else:
            w=V50/2/D25; m=math.pi/2/w; c=D25*math.sin(w*min(q,m)); vm=V50/2; tb=.62; X=vm*min(q,tb)-.5*vm/tb*min(q,tb)**2; x=X-NOSE+c-(.06*(1-math.exp(-9*(q-m))) if q>m else 0.)
        h=q>=0; l1.set(t,x,ROW[0],c,rolls(x),-1. if t>T6-.28 else .9,(.75,-.05) if not h or q<.9 else (.1,-.7),bl,lur(t,T6,.7),bag(t,T6),True); cars[4].set(t,X+NOSE-c+(.06*(1-math.exp(-9*max(0,q))) if h else 0),ROW[0],c,X/.4,1. if not h else -1.,(-.7,-.1) if h else (0,-.9),[T6-6+.11*i for i in range(54)] if not h else bl,lur(t,T6,.7),bag(t,T6),True); bits[0].set(t,T6,X,ROW[0],.7)
    # ---------------- lane 2
    if t<a_-.05 or C1<=t<C2: x=-NOSE-1.20+.03*math.sin(t*3); c=0.; T=1e9; x=-3.05
    elif t<C1: x,c,v=hitx(t,T2,V50,D50); T=T2
    elif t<C3: x,c,v=hitx(t,T4,V50,D50); T=T4
    else: x,c,v=hitx(t,T7,V50/2,D25); T=T7
    x=max(x,-3.05) if t<C1 and t<T2 else x; h=t>=T; cars[2].set(t,x,ROW[1],c,rolls(x),-1. if h or t>T-.28 else .9,(.75,.05) if not h or t<T+.9 else (.1,-.7),[b+.25 for b in bl],lur(t,T),bag(t,T),True,(.012*abs(math.sin(t*40)) if x<=-3.04 else 0.)+(.05*math.exp(-7*(t-T))*abs(math.sin(38*(t-T))) if h else 0.)); bits[1].set(t,T if T<1e8 else 1e9,-.15,ROW[1],.9 if T<T7-.1 else .55,1e9,True)
    # ---------------- lane 3
    T=T5; h=t>=T; x,c,v=hitx(t,T,V50*2,D100) if t>T-.2 or h else (-3.05,0.,0.); x=max(x,-3.05) if not h else x; cars[3].set(t,x,ROW[2],c,rolls(x),-1. if h or t>T-.5 else .9,(.75,.15) if not h or t<T+.9 else (.1,-.7),[b+.4 for b in bl],lur(t,T,1.1),bag(t,T),True,(.016*abs(math.sin(t*44)) if x<=-3.04 else 0.)+(.09*math.exp(-6*(t-T))*abs(math.sin(38*(t-T))) if h else 0.)); bits[2].set(t,T,-.15,ROW[2],1.45,1e9,True)
    for i,f in enumerate(crowd):
        T=max([x for x in(T1,T2,T4,T5,T6,T7) if x<=t+.35],default=-9); q=t-T; f.pose(t,f.p,(0,.75),-.6 if -.35<q<1.0 else 1.,hop(t,T+.04+.06*i,.36,.45),[b+.37*i for b in bl])
    # ---------------- line and thin wall in the middle
    on=C1<=t<C2; show(lineb,on and t>mid+.25); k=pop_(t,jus+.05) if on else 0.; show(thin,on and k>.02); thin.location=(0,0,ROW[0]+1.15*max(.02,k)); thin.scale=(1,1,max(.02,k))
    # ---------------- camera
    sk=sum(a*math.exp(-7*(t-T))*math.sin(50*(t-T)) for T,a in((T1,.10),(T2,.09),(T4,.11),(T5,.17),(T6,.08),(T7,.06)) if T<t<T+1.2); el=math.radians(11); wide=9.5; cz=1.74
    if C1<=t<C2: u=sm(t,C1-.3,1.2); wide=6.6-.9*u; cz=ROW[0]+.95
    Z=np.array([sk*.6,0,cz+sk]); camera(tuple(Z+36*np.array([.012*math.sin(t*.6),-math.cos(el),math.sin(el)])),tuple(Z),wide)
    for i,n in((0,"a"),(1,"b"),(2,"c"),(3,"d"),(4,"e")): p=cars[i].g.location; sg=cars[i].sg; anchor(n,(p[0]-sg*.46,-.5,p[2]+2.05)); anchor(n+"r",(p[0]-sg*1.76,-.8,p[2]+.05)); anchor(n+"m",(p[0]-sg*.9,-.85,p[2]+.62)); anchor(n+"n",(p[0]+sg*.5,-.85,p[2]+.62))
    for i in range(3): anchor("z%d"%i,(0,-1.1,ROW[i])); anchor("t%d"%i,(0,-1.1,ROW[i]+2.3)); anchor("w%d"%i,(.62,-1.15,ROW[i]+2.55))
def pop_(t,T): u=max(0.,min(1.,(t-T)/.28)); return u*(1+.35*math.sin(math.pi*u))
if __name__=="__main__": build(); run(pose)
