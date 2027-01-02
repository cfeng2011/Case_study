"""A lock cut open: five pins of different length, a driver and a spring above each. Three keys with faces: A has the shape of the pins (wrong), B is C read from the other end (wrong), C is the opposite of the pins (right). Then a padlock, and a wooden lock of ancient Egypt: pegs fall into the bolt, a key with pegs lifts them."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.16
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["whi","la","lb","lc","cd","go","a_","loo","bac","wat","lon","dee","sho","sha","now","sam","tur","ide","fou","egy","woo","total"]
whi,la,lb,lc,cd,go,a_,loo,bac,wat,lon,dee,sho,sha,now,sam,tur,ide,fou,egy,woo,total=[Q(k,1e6) for k in E_]
TAU=math.tau; rad=math.radians; X2,X3=400.,800.; C2=tur-.30; C3=ide-.14
S_=1.90; ZK=S_-1.60; XP=[-1.15+.95*i for i in range(5)]; LV=(2,4,1,5,3); PL=[.45+.175*(l-1) for l in LV]; BODY=dict(A=list(PL),B=[1.60-x for x in PL][::-1],C=[1.60-x for x in PL]); TIP=3.28; REST=.22; DRV=1.15; TOP=S_+2.0; ROW=dict(A=-1.05,B=-2.40,C=-3.75)
def nodes(k):
    b=BODY[k]; P=[(-1.95,1.20),(-1.60,1.20)]
    for x,h in zip(XP,b): P+=[(x-.15,h),(x+.15,h)]
    return P+[(TIP,REST)]
PX={k:np.array(nodes(k)) for k in "ABC"}
def edge(k,x): return REST if x>=TIP else float(np.interp(x,PX[k][:,0],PX[k][:,1]))
def coil(z0,z1,r=.165,turns=5.5,k=72): u=np.linspace(0,1,k); w=TAU*turns*u; e=np.clip(np.minimum(u,1-u)*14,0,1); return np.stack([r*np.cos(w),r*np.sin(w),z0+(z1-z0)*np.clip((u-.05)/.9,0,1)],1)
class Key:
    """a ball with a face as the bow of the key, the blade to the right; its place: the blade is fully in the lock at off=0, z=ZK"""
    def __init__(s,k,col,X=0.,scale=1.):
        s.k=k; st=mat("steelk","#F3F6FF",.34,metal=.12,coat=.4,emit=.05); gr=mat("groove","#9AA5C2",.5); s.f=Friend(col,X,0,-60,.55,hat=None); pr=nodes(k)+[(TIP-.20,0),(-1.95,0)]; s.b=rslab("blade",pr[::-1],.30,st,.035); s.g=box("gr",(.45,-.153,.14),(4.9,.012,.06),gr,0); s.n=box("neck",(-2.02,0,.62),(.30,.34,.92),st,.06); s.G=group("key"+k,[s.b,s.g,s.n])
    def pose(s,t,off,z,look,mood,bl,y=0.,on=True,up=0.):
        s.G.location=(off,y,z+up); s.f.pose(t,(-2.55+off,y-.02,z+.60+up),look,mood,0.,bl,on=on); [show(o,on) for o in(s.b,s.g,s.n)]
def wood(n): return mat("wd"+n,rough=.55,tex=n,rep=(.5,1.),coat=.1)
def build():
    global K,pins,drv,spr,line,lineM,pad,shk,Kp,stars_,bolt,pegs,ekey,eg,wpl,wld
    reset("#8FD8D0",.72,expo=.16); wld=bpy.context.scene.world.node_tree.nodes["Background"].inputs[0]
    for X,y in((0,0),(X2,0),(X3,0)): area("k%d"%X,(X-7,-13,12),(X,0,.6),6,2500,"#FFF0DA"); area("f%d"%X,(X+10,-12,5),(X,0,0),9,950,"#D5E2FF")
    hs=mat("hs","#BECBEA",.45,metal=.15,coat=.25); hs2=mat("hs2","#27315C",.8); pg=mat("pg","#F7B928",.38,metal=.25,coat=.4); pg2=mat("pg2","#7A4A10",.8); red=mat("red","#F2404F",.30,coat=.6); blu=mat("blu","#2F6BFF",.30,coat=.6); st=mat("sprg","#EEF2FB",.30,metal=.5); wl=mat("wl1","#4FB9AE",.9)
    box("wall",(0,2.2,0),(60,.4,60),wl,0); [ball("dt",(x*1.55+(.78 if j%2 else 0),2.02,j*1.35),.055,mat("dt","#7FD6CC",.9,emit=.12),12,(1,.3,1)) for j in range(-7,8) for x in range(-6,7)]
    # the lock, cut in half: housing above, plug with the keyway below
    x0,x1=-1.85,3.45; W=[(x0,XP[0]-.30)]+[(a+.30,b-.30) for a,b in zip(XP,XP[1:])]+[(XP[-1]+.30,x1)]
    box("bh",((x0+x1)/2,.62,S_+.05),(x1-x0,.60,4.50),hs2,.05); box("bp",((x0+x1)/2,.44,S_-.94),(x1-x0-.02,.30,1.86),pg2,0)
    for a,b in W: box("hc",((a+b)/2,.02,S_+1.02),(b-a,.66,1.98),hs,.025); box("pc",((a+b)/2,.02,S_-.225),(b-a,.66,.39),pg,.025)
    box("cap",((x0+x1)/2,.02,S_+2.15),(x1-x0,.66,.34),hs,.06); box("pb",((x0+x1)/2,.02,S_-1.74),(x1-x0,.66,.26),pg,.025); box("hb",((x0+x1)/2,.02,S_-2.05),(x1-x0,.66,.32),hs,.06); box("pe",(x1-.05,.02,S_-1.0),(.10,.66,1.3),pg,.02)
    lineM=mat("line","#FFFFFF",.5,emit=.9); line=box("ln",((x0+x1)/2,-.345,S_),(x1-x0+.30,.02,.045),lineM,0)
    pins=[lathe("pin",[(0,0),(.07,.01),(.25,.17),(.25,L-.03),(.22,L),(0,L)],red,36) for L in PL]; drv=[lathe("drv",[(0,0),(.22,0),(.25,.03),(.25,DRV-.10),(.17,DRV),(0,DRV)],blu,36) for _ in PL]; spr=[mesh("spr",*tube(coil(0,1),.030,7),st) for _ in PL]; [setattr(o.location,"x",x) for L_ in(pins,drv,spr) for o,x in zip(L_,XP)]
    K={k:Key(k,c) for k,c in(("A","pink"),("B","purple"),("C","yellow"))}
    # the padlock
    box("wall2",(X2,5.0,3),(60,.4,30),mat("wl2","#6E5FD0",.9),0); box("fl2",(X2,-15,-2.35),(60,40,.5),mat("fl2","#F2E9D8",.6),0); box("sk2",(X2,4.75,-1.75),(60,.14,.7),mat("sk2","#FFFFFF",.6),0)
    gd=mat("gold2","#FFC02E",.28,metal=.35,coat=.7); P=[(1.95*math.copysign(abs(math.cos(a))**.45,math.cos(a)),1.62+1.55*math.copysign(abs(math.sin(a))**.45,math.sin(a))) for a in np.linspace(0,TAU,48,endpoint=False)]; b=rslab("pbody",P,1.35,gd,.16,4); b2=rslab("pface",[(x*.80,1.62+(z-1.62)*.76) for x,z in P],.10,mat("gold3","#FFD469",.35,metal=.2,coat=.5),.03); b2.location=(0,-.70,0); rv=[ball("rv",(sx*1.30,-.76,1.62+sz*.92),.10,mat("rvm","#D98E14",.35,metal=.4,coat=.4),20,(1,.55,1)) for sx in(-1,1) for sz in(-1,1)]; pad=group("pad",[b,b2]+rv); pad.location=(X2,0,0)
    U=[(-1.15,0,z) for z in(-.6,.2,.9)]+[(-1.15*math.cos(a),0,1.05+1.15*math.sin(a)) for a in np.linspace(0,math.pi,22)]+[(1.15,0,z) for z in(.9,.45,.02)]; shk=mesh("shk",*tube([(x+1.15,y,z) for x,y,z in U],.27,18),mat("shk","#D9E1F0",.22,metal=.7,coat=.4)); shk.location=(X2-1.15,0,3.10)
    Kp={k:Friend(c,X2,0,-60,.78 if k=="C" else .62,hat=None) for k,c in(("A","pink"),("B","purple"),("C","yellow"))}; s_=mat("steelk"); wpl={}
    for k in "AB": q=rslab("bl2",[(x,z) for x,z in(nodes(k)+[(TIP-.20,0),(-1.95,0)])[::-1]],.30,s_,.035); g=box("gr2",(.45,-.153,.14),(4.9,.012,.06),mat("groove"),0); G=group("kp"+k,[q,g]); wpl[k]=G
    nk=box("nk",(X2,0,-.10),(.92,.34,.50),s_,.06); wpl["C"]=nk; stars_=[slab("star",[((.34 if k%2 else .15)*math.sin(TAU*k/10),(.34 if k%2 else .15)*math.cos(TAU*k/10)) for k in range(10)],.10,mat("yel","#FFE14A",.5,coat=.3,emit=.2),.02) for _ in range(10)]
    # Egypt: the wooden lock, cut open
    wa,wb=wood("walnut"),wood("oak"); dk=mat("dkw","#3A2413",.9); sd=mat("sand","#F2C98A",.95,spec=.1); mesh("snd",[(X3-60,-20,-3.0),(X3+60,-20,-3.0),(X3+60,70,-3.0),(X3-60,70,-3.0)],[(0,1,2,3)],sd)
    for x,y,r,h,c in((-7.5,26,9.5,12.5,"#F4A84A"),(8.5,36,12.,15.,"#EE9838"),(2.2,48,8.,8.5,"#E58B2C")): mesh("pyr",[(X3+x-r,y-r*.6,-3),(X3+x+r*.5,y-r,-3),(X3+x+r,y+r*.6,-3),(X3+x-r*.5,y+r,-3),(X3+x,y,h-3)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],mat("py"+c,c,.95,emit=.30),smooth=False)
    for i in range(6): box("plk",(X3-3.05+1.02*i,1.15,.25),(.98,.34,6.5),wa,.05)
    box("post",(X3+3.72,.55,.25),(1.25,1.7,6.5),mat("stn","#D9B98A",.95),.08); H=[-.95,0.,.95]; w=.19; C=[(-1.75,H[0]-w)]+[(a+w,b-w) for a,b in zip(H,H[1:])]+[(H[-1]+w,1.75)]
    box("hbk",(X3,.80,1.42),(3.5,.20,2.06),dk,0); [box("hco",(X3+(a+b)/2,.33,1.42),(b-a,.78,2.06),wb,.03) for a,b in C]; box("hcap",(X3,.33,2.60),(3.5,.78,.34),wb,.06)
    L0=-2.05; L1=3.55; B=[box("bbk",((L0+L1)/2,.80,-.35),(L1-L0,.20,1.44),dk,0),box("brl",((L0+L1)/2,.33,-.98),(L1-L0,.78,.26),wa,.03),box("ben",((1.75+L1)/2,.33,-.38),(L1-1.75,.78,1.46),wa,.03)]; CC=[(L0,H[0]-w)]+[(a+w,b-w) for a,b in zip(H,H[1:])]+[(H[-1]+w,1.76)]; B+=[box("bco",((a+b)/2,.33,.13),(b-a,.78,.44),wa,.03) for a,b in CC]; bolt=group("bolt",B)
    pm=mat("peg","#F2404F",.5,coat=.3); pegs=[lathe("peg",[(0,0),(.11,0),(.14,.04),(.14,1.20),(.25,1.20),(.25,1.42),(0,1.42)],pm,28) for _ in H]; km=mat("ekey","#FFD07A",.6,coat=.2); ekey=group("ekey",[box("eb",(-.95,.33,-.62),(4.6,.34,.30),km,.06)]+[(lambda o,x:(setattr(o,"location",(x,.33,-.50)),o)[1])(lathe("ep",[(0,0),(.12,0),(.12,.46),(.08,.50),(0,.50)],km,24),x) for x in H])
    eg=Friend("orange",X3-3,0,-60,.78,hat=None); cm=[mat("nm1","#2B6FD0",.7),mat("nm2","#FFC93C",.5)]; cap=turned("nem",[(1.20*math.sin(a),-1.20*math.cos(a)) for a in np.linspace(math.pi*.60,math.pi,9)],cm,lambda i,a:int(a*16)%2,64); cap.rotation_euler=(math.pi/2,0,0); cg=group("capg",[cap]); k=eg.k; cg.scale=(k*1.03,)*3; cg.location=(0,.04*k,.06*k); cg.rotation_euler=(-.42,0,0); cg.parent=eg.h
OUTX=-5.9
def travel(t,k):
    """(offset along x, z of the blade) of a key; the lock is at z=ZK"""
    i="ABC".index(k); z=ROW[k]-.60; o=-(1.9+1.5*i)*(1-sm(t,-.35+.13*i,.95)) if t<2 else 0.; o+=.34*sum(4*u*(1-u) for T in((la,lb,lc)[i],) for u in((t-T)/.36,) if 0<u<1)
    if k=="C": o+=.42*sm(t,a_,.22)*(1-sm(t,loo-.1,.3))
    T=dict(A=(loo-.02,loo+.52,wat-.42),B=(1e6,1e6,1e6),C=(wat-.50,wat+.02,1e6))[k]; IN=dict(A=.95,C=1.25).get(k,1.)
    if t<T[0]: return o,z
    if t<T[1]: return o+OUTX*((t-T[0])/(T[1]-T[0]-.06))**2 if t<T[1]-.06 else OUTX,z
    if t<T[2]:
        u=min(1,(t-T[1])/IN); p=u*u*(3-2*u); return OUTX*(1-p)+(.05*math.sin(38*(t-T[1]-IN))*math.exp(-9*(t-T[1]-IN)) if u>=1 else 0.),ZK
    u=(t-T[2])/.40; return (OUTX*u*u,ZK) if u<1 else (OUTX,z-4.)
def pose(t):
    bl=[1.5,3.6,6.1,9.4,12.9,16.4,19.9,22.6,25.3]; pl=1 if t<C2 else 2 if t<C3 else 3; wld.default_value=lin("#8FD8D0" if pl==1 else "#8C7BE8" if pl==2 else "#8ED2FF")
    # ---- the lock
    P={k:travel(t,k) for k in "ABC"}; sink=4.3*sm(t,loo-.02,.62); inn=[k for k in "AC" if P[k][1]==ZK]; act=inn[0] if inn else None; tz=[]
    try_=.045*math.sin(46*(t-loo))*(loo+1.55<t<loo+1.95)+.045*math.sin(46*(t-loo))*(loo+2.1<t<loo+2.4)
    for i,x in enumerate(XP):
        z=edge(act,x-P[act][0]) if act else REST; z+=.62*sum(4*u*(1-u) for T in(.06+.11*i,) for u in((t-T)/.42,) if 0<u<1) if t<2 else 0.; z+=.10*max(0,math.sin(5.2*(t-cd)-.9*i))*(cd<t<go); tz.append(ZK+z+PL[i]); pins[i].location.z=ZK+z; drv[i].location.z=ZK+z+PL[i]; move(spr[i],tube(coil(ZK+z+PL[i]+DRV-.02,TOP),.030,7)[0]); anchor(f"p{i}",(x,-.36,S_)); anchor(f"m{i}",(x,-.36,ZK+z+PL[i]/2)); anchor(f"t{i}",(x,-.30,ZK+z))
    gl=sm(t,sam-.35,.3); c=np.array(lin_("#FFFFFF"))*(1-gl)+np.array(lin_("#35F08A"))*gl; n=lineM.node_tree.nodes["Principled BSDF"]; n.inputs["Base Color"].default_value=(*c,1); n.inputs["Emission Color"].default_value=(*c,1); n.inputs["Emission Strength"].default_value=.9+2.2*gl*(1+.3*math.sin(9*t))
    for k in "ABC":
        o,z=P[k]; hot=k==act; md=1. if t<a_ else (1. if k=="C" else -.45) if t<loo else (1.-1.7*sm(t,loo+1.5,.25) if k=="A" else 1.); K[k].pose(t,o+(try_ if hot and k=="A" else 0),z-(0 if hot or P[k][0]<=OUTX+.05 else sink),(.9,.75) if not hot else (.9,.1),md,[b+.5*"ABC".index(k) for b in bl],on=pl==1); anchor(k,(-3.62+o,-.3,z+.60-(0 if hot else sink)))
    # ---- the padlock: the key turns, the shackle pops up
    T=tur+.10; a=-math.pi/2*(1-sm(t,T,.42)); u=max(0.,t-T-.50); pop_=.78*(1-math.exp(-16*u)*math.cos(19*u)) if u>0 else 0.; shk.location.z=3.10+pop_; shk.rotation_euler=(0,0,rad(26)*sm(t,T+.58,.35)); pad.rotation_euler=(0,.03*math.sin(40*(t-T))*(T<t<T+.5),0); j=sum(hop(t,T+.62+x,.36,.55) for x in(0,.42,.84))
    Kp["C"].pose(t,(X2,-.02,-1.10),(0,.7),1.,0.,bl,turn=a,on=pl==2); wpl["C"].rotation_euler=(0,0,a)
    for i,k in enumerate("AB"):
        x=X2+(-3.05,3.05)[i]; Kp[k].pose(t,(x,-.3,-1.48+j*(1.,.85)[i]),((.9,.5),(-.9,.5))[i],-.2+1.2*sm(t,T+.5,.2),0.,[b+.4*i for b in bl],on=pl==2); G=wpl[k]; G.rotation_euler=(0,-math.pi/2,0); G.scale=(.86,)*3; G.location=(x+.52,-.3,-1.48+j*(1.,.85)[i]+.40+1.95*.86)
    for i,o in enumerate(stars_):
        q=t-T-.52; on=pl==2 and 0<q<.95; show(o,on)
        if on: g=TAU*i/10+.3; o.location=(X2+(.55+4.3*q)*math.cos(g),-1.3,3.7+(.40+3.1*q)*math.sin(g)+.6*q-2.4*q*q); o.rotation_euler=(0,q*5+i,0); o.scale=(max(.01,1-sm(t,T+1.0,.45)),)*3
    anchor("shk",(X2,-.3,5.2))
    # ---- Egypt: lift the pegs, pull the bolt
    lf=.44*(sm(t,egy-.05,.45)+0.); sl=-.80*sm(t,woo-.15,.75); wg=.05*math.sin(9*t)*(t<egy)
    for i,o in enumerate(pegs): zz=-.02+max(0,lf-.02)+(drop(t,C3+.02+.13*i,1.6,.26) if t<C3+1.3 else 0.); zz=min(zz,1.05); o.location=(X3+(-.95,0,.95)[i],.33,zz)
    bolt.location=(X3+sl,0,0); ekey.location=(X3+sl,0,lf+wg*.3); eg.pose(t,(X3-2.80+sl*.75,-.62,-.62+lf+wg*.3),(.9,.35),1.,hop(t,woo+.7,.36,.4),bl,on=pl==3)
    # ---- the camera
    if pl==1:
        z=sm(t,loo+.05,.8); q=sm(t,wat+.9,.9); Z=np.array([.10+.12*z,0,-.02*(1-z)+(S_-.62)*z]); wide=9.3-1.75*z-.25*q-.12*sm(t,0,1.2); el=rad(7); yw=.05*math.sin(t*.45+.3)
    elif pl==2: Z=np.array([X2,0,1.55]); wide=9.0-.3*sm(t,C2,1.6); el=rad(7); yw=.05*math.sin(t*.6)
    else: Z=np.array([X3+.05,0,.35]); wide=9.3-.35*sm(t,C3,3.); el=rad(6); yw=-.05+.05*math.sin(t*.5)
    camera(tuple(Z+26*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(Z),wide); anchor("egp",(X3,-.1,.38))
def lin_(h): return lin(h)[:3]
if __name__=="__main__": build(); run(pose)
