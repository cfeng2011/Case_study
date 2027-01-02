"""A zip tie around two friends, pulled too tight. Inside the head (cut open): a strap with teeth like a saw and a tongue that lets it pass in one direction only; pulling back presses the tongue deeper. A pin lifts the tongue. At the end the wires of an airplane, for which zip ties were invented (1958)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.22
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["way","can","wit","cd","go","a_","loo","ton","fwd","clk","bak","dig","har","tig","don","lif","sli","inv","fif","air","total"]
way,can,wit,cd,go,a_,loo,ton,fwd,clk,bak,dig,har,tig,don,lif,sli,inv,fif,air,total=[Q(k,1e6) for k in E_]
TAU=math.tau; rad=math.radians; X2,X4=400.,800.; C2=loo-.14; C3=sli+.72; C4=inv-.14
# ------------------------------------------------ the tie around two friends, seen from above: two circles with a belt, through the head at the right end, then the tail
R=1.05; ZB=.37; RHO=.80; LT=12.6; HX=.24
def path(d,m,M=150,free=0.):
    """points along the strap (x,y) from the head backwards around both friends, through the head, to the free end; m: how loose"""
    r=RHO+m; P=[(d+r+.02,.12)]+[(d+r*math.cos(a),r*math.sin(a)) for a in np.linspace(rad(14),math.pi/2,14)]+[(-d+r*math.cos(a),r*math.sin(a)) for a in np.linspace(math.pi/2,1.5*math.pi,34)]+[(d+r*math.cos(a),r*math.sin(a)) for a in np.linspace(-math.pi/2,-rad(52),9)]
    if free>0:
        P=P[:-9]+[(-d+2*d*u,-r) for u in np.linspace(0,1,12)]; L0=float(np.linalg.norm(np.diff(np.array(P),axis=0),axis=1).sum()); k=max(.3,LT-L0); P+=[(d+k*u,-r-.30*k*u*u) for u in np.linspace(0,1,16)[1:]]; P=np.array(P); S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=np.linspace(0,S[-1],M); return np.interp(s,S,P[:,0]),np.interp(s,S,P[:,1]),s,k
    a=-rad(52); p0=np.array(P[-1]); t0=np.array([-math.sin(a),math.cos(a)]); p1=np.array([d+r+.10,0.]); t1=np.array([1.,0.]); h=.36
    for u in np.linspace(0,1,14)[1:]: P.append(tuple((1-u)**3*p0+3*(1-u)**2*u*(p0+t0*h)+3*(1-u)*u*u*(p1-t1*h)+u**3*p1))
    P=np.array(P); S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; tail=max(.55,LT-S[-1]); P=np.vstack([P,[[p1[0]+tail,0.]]]); S=np.r_[S,S[-1]+tail]; s=np.linspace(0,S[-1],M); return np.interp(s,S,P[:,0]),np.interp(s,S,P[:,1]),s,tail
def band(d,m,w=.17,th=.045,M=150,free=0.):
    X,Y,s,tail=path(d,m,M,free); T=np.stack([np.gradient(X),np.gradient(Y)],1); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([T[:,1],-T[:,0]],1); wd=np.full(M,w); k=s[-1]-s; wd=np.where(k<.45,w*(.35+.65*np.clip(k/.45,0,1)),wd); return np.concatenate([np.stack([X+N[:,0]*o,Y+N[:,1]*o,ZB+b*wd],1) for o,b in((0,-1),(0,1),(th,1),(th,-1))]),tail
def bandF(M=150): return [(j*M+i,j*M+i+1,((j+1)%4)*M+i+1,((j+1)%4)*M+i) for j in range(4) for i in range(M-1)]+[(0,M,2*M,3*M),(M-1,4*M-1,3*M-1,2*M-1)]
# ------------------------------------------------ inside the head
P_,H_=.90,.36; HG=np.array([-1.42,1.66]); NT=26
def teeth():
    """the outline of the strap: steep faces look to the left (-x), ramps go down to the right; a pointed free end at the right"""
    x0=-14*P_+.10; V=[(x0,-.58)]
    for k in range(NT): a=x0+k*P_; V+=[(a,H_),(a+P_-.004,.0)]
    e=x0+NT*P_; V+=[(e+.9,.0),(e+1.5,-.16),(e+1.5,-.42),(e+.9,-.58)]; return V[:1]+V[1:]
PAWL=[(-1.66,1.28),(-1.30,1.22),(-.72,H_+.06),(.085,.03),(.085,H_+.04),(.985,.03),(.985,H_+.05),(1.62,.66),(1.62,.96),(.62,1.05),(-.86,2.02),(-1.66,2.02)]
def feed(t):
    """how far the strap has gone to the right"""
    if t<fwd-.1: return 0.
    n=4; g=(bak-.10-fwd)/n; q=max(0.,min(n,(t-fwd)/g)); k=int(q); u=q-k; s=(k+sm(u,.06,.86))*P_ if k<n else n*P_
    return s-.03*sm(t,bak-.02,.12)-(sm(t,sli-.05,.95)**1.3*16. if t>sli-.05 else 0.)
def lift(t):
    """angle of the tongue: rides up every ramp and snaps back; the pin lifts it at the end"""
    s=feed(t); u=(s/P_)%1. if fwd<t<bak-.10 else 0.; u=0. if u>.985 else u; a=H_*u/1.50; d=sm(t,dig-.05,.15)*(1-sm(t,lif,.2)); a-=.020*d+.012*d*math.sin(31*t)*(har<t<don); return a+.285*sm(t,lif+.62,.42)
def build():
    global fr,tie,hd,fist,strap,pawl,mac,pin,arr,plane,cl,ties,wld,rider
    reset("#FFE0B0",.74,expo=.12); wld=bpy.context.scene.world.node_tree.nodes["Background"].inputs[0]
    for X in(0,X2,X4): area("k%d"%X,(X-8,-13,13),(X,0,1),6,2600,"#FFF0DA"); area("f%d"%X,(X+10,-12,6),(X,0,1),9,1000,"#D5E2FF")
    bl=mat("tie","#27315A",.42,coat=.35,spec=.4); bl2=mat("tie2","#1B2344",.45,coat=.3); bl3=mat("tie3","#46538A",.45,coat=.3); red=mat("red","#F2404F",.32,coat=.6); dk=mat("dk","#1B2547",.85); st=mat("steel","#E3E9F4",.24,metal=.6,coat=.3); ye=mat("yel","#FFC93C",.35,coat=.6)
    wl=mat("wl1","#FFB868",.9); box("wall",(0,7,9),(60,.4,30),wl,0); mesh("fl",[(-24,-20,0),(24,-20,0),(24,7,0),(-24,7,0)],[(0,1,2,3)],mat("fl1","#8FD3FF",.45,"tiles",(1,1),spec=.35),[(-24/5,-20/5),(24/5,-20/5),(24/5,7/5),(-24/5,7/5)]); box("sk",(0,6.75,.45),(60,.14,.9),mat("sk1","#FFFFFF",.6),0); [ball("dt",(x*2.0+(1. if j%2 else 0),6.78,1.9+j*1.7),.09,mat("dt","#FFD095",.9,emit=.1),12,(1,.3,1)) for j in range(8) for x in range(-4,5)]
    V,_=band(1.3,.2); tie=mesh("tie",V,bandF(),[bl,bl3],mi=[(i%2) for j in range(4) for i in range(149)]+[0,0],smooth=False); hd=box("head",(0,0,ZB),(.46,.44,.54),bl2,.09)
    fr=[Friend("mint",-1.3,0,R,R,hat=None),Friend("pink",1.3,0,R,R,hat=None),Friend("yellow",X2,0,-60,.86,hat=None)]; fist=Fist("#7A4BD6")
    # the head, cut open
    box("wall2",(X2,6,2),(70,.4,40),mat("wl2","#FFB868",.9),0); [ball("dt",(X2+x*2.0+(1. if j%2 else 0),5.78,-9+j*1.7),.09,mat("dt"),12,(1,.3,1)) for j in range(13) for x in range(-5,6)]
    hc=mat("hc","#5C86F2",.45,coat=.3); z0,z1=-.62,2.55; G=[box("hbk",(X2,.95,1.0),(4.9,.30,4.1),mat("hbk","#DCE7FF",.8),.10),box("hb",(X2,.05,-.87),(4.9,1.5,.44),hc,.08),box("ht",(X2,.05,2.38),(4.9,1.5,.66),hc,.08),box("hl",(X2-2.08,.05,1.36),(.74,1.5,1.62),hc,.08),box("hr",(X2+2.16,.05,1.72),(.58,1.5,.92),hc,.08)]
    strap=slab("strap",teeth(),.86,bl,0); pawl=rslab("pawl",[(x-HG[0],z-HG[1]) for x,z in PAWL],.80,red,.035); pawl.location=(X2+HG[0],-.02,HG[1]); pn=lathe("pinr",[(0,0),(.10,.55),(.10,1.95),(0,1.95)],st,26); ph=ball("pinh",(0,0,2.14),.32,ye,32); pin=group("pin",[pn,ph])
    # the airplane
    wh=mat("pw","#FFFFFF",.35,coat=.5); rd=mat("pr","#F2404F",.35,coat=.5); gy=mat("pg","#AEBBD3",.4,metal=.2); gl=mat("pgl","#20305C",.2,coat=.6)
    f=lathe("fus",[(0,-4.3),(.20,-4.25),(.62,-3.3),(1.12,-2.0),(1.25,-1.0),(1.25,2.2),(1.12,3.0),(.80,3.65),(.38,4.05),(0,4.18)],wh,64); f.rotation_euler=(0,math.pi/2,0); o=[f,rslab("fin",[(-4.25,.35),(-3.0,.75),(-3.55,2.45),(-4.45,2.45)],.16,rd,.05),rslab("win",[(-.9,-.55),(1.35,-.55),(1.35,-.42),(-.9,-.42)],.10,gy,.02)]
    w1=prism("wingf",[(-.55,-.9),(1.35,-.9),(.15,-4.6),(-.75,-4.6)],-.66,-.50,gy); w2=prism("wingb",[(-.55,.9),(1.35,.9),(.15,4.9),(-.75,4.9)],-.66,-.50,gy); s1=prism("stf",[(-4.2,-.2),(-3.3,-.2),(-3.95,-1.7),(-4.4,-1.7)],.42,.52,rd); s2=prism("stb",[(-4.2,.2),(-3.3,.2),(-3.95,1.7),(-4.4,1.7)],.42,.52,rd); o+=[w1,w2,s1,s2]
    e=lathe("eng",[(0,-.62),(.30,-.62),(.40,-.2),(.42,.42),(.34,.56),(.30,.50),(0,.40)],rd,36); e.rotation_euler=(0,math.pi/2,0); e.location=(.75,-2.5,-.98); o.append(e)
    a=[2.62,3.05,3.42]; o+=[box("ck",(3.05,-.02,.62),(.62,1.72,.30),gl,.12)]
    for x in np.arange(-2.6,2.3,.62): rr_=float(np.interp(x,[-3.3,-2.,-1.,2.2,3.],[.62,1.12,1.25,1.25,1.12])); y=-math.sqrt(rr_*rr_-.42**2)-.005; q=lathe("wd",[(0,-.03),(.13,-.03),(.13,.03),(0,.03)],gl,24); q.rotation_euler=(math.pi/2,0,0); q.location=(x,y,.42); o.append(q)
    o.append(box("cut",(.10,-1.10,-.22),(4.5,.34,.62),dk,.05)); o+=[box("rim",(.10,-1.285,z),(4.72,.06,.07),ye,.02) for z in(-.565,.125)]+[box("rim",(.10+s_*2.33,-1.285,-.22),(.07,.06,.74),ye,.02) for s_ in(-1,1)]
    cc=("#F2404F","#FFC93C","#3DDC84","#FF8A2B","#8FD0FF","#C58BFF"); xs=np.linspace(-2.28,2.28,60)
    for i,c in enumerate(cc):
        a0=TAU*i/6; P=[(.10+x,-1.34+.115*math.sin(a0)*1.0,-.22+.125*math.cos(a0)*(1+.55*math.cos(x*TAU/1.5+math.pi)*1.0)) for x in xs]; o.append(mesh("wi",*tube(P,.058,9),mat("wi%d"%i,c,.4,coat=.5)))
    ties=[]
    for x in(-1.5,0.,1.5): q=hoop("zt",.205,.042,bl,36,8); q.rotation_euler=(0,0,math.pi/2); q.scale=(1,1,1); h=box("zh",(0,-.20,.17),(.15,.15,.15),bl2,.03); tl=box("zl",(0,-.22,.36),(.07,.03,.36),bl,.01); g=group("ztg",[q,h,tl]); g.location=(.10+x,-1.34,-.22); g.parent=None; ties.append(g)
    plane=group("plane",o+ties); rider=[Friend("mint",X4,0,-60,.56,hat=None),Friend("pink",X4,0,-60,.56,hat=None)]; cm=mat("cloud","#FFFFFF",1.,emit=.45); cl=[]
    for i in range(7): cl.append(group("cl",[ball("c",(dx,0,dz),r,cm,20,(1.25,.7,.8)) for dx,dz,r in((0,0,1.),(1.05,-.1,.75),(-1.05,-.15,.7),(.4,.45,.7))]))
    for o_ in cl: o_.location=(X4,30,-60)
def squeeze(t):
    """(half distance of the friends, how loose the tie is) in the first and the third scene"""
    if t<C2: u=1-(1-min(1.,max(0.,t/.95)))**1.8; k=sum(.5*(1+math.sin(21*(t-T)))*(T<t<T+.55)*.035 for T in(can+.1,cd+.35,cd+1.25)); return 1.36-.37*u+k,.30*(1-u)+k*.1
    u=sm(t,C3+.05,.35); return .99+.50*u,.0+.62*u
def pose(t):
    bl=[2.1,4.0,6.6,9.3,12.8,16.1,19.4,22.,24.7]; pl=1 if t<C2 or C3<=t<C4 else 2 if t<C3 else 3; wld.default_value=lin("#FFE0B0" if pl<3 else "#7EC8FF")
    # ---- the friends
    d,m=squeeze(t); third=t>=C3 and t<C4; V,tail=band(d,m,free=1. if third else 0.); up=sm(t,C3+.30,.55)**1.5*9. if third else 0.; V=V+np.array([0,0,up]); move(tie,V); show(tie,pl==1); show(hd,pl==1); hx=d+RHO+m+.10+HX; hd.location=(hx,0,ZB+up); tie.rotation_euler=(0,0,0)
    sq=sm(t,.35,.5) if t<C2 else 0.; j=[sum(hop(t,C3+.30+x+.06*i,.36,.75) for x in(0,.42,.84)) if third else 0. for i in(0,1)]; wr=.035*math.sin(24*t)*(cd+.3<t<go) if t<C2 else 0.
    md=1-1.55*sq*(1-sm(t,a_,.2)) if t<C2 else 1.
    for i,f in enumerate(fr[:2]): s_=(-1,1)[i]; on=pl==1; f.pose(t,(s_*d+wr*s_*.5,0,R+j[i]),(.55*-s_*(1-.0),-.75) if t<can or third else (.2*-s_,.1),md,0.,[b+.27*i for b in bl],on=on)
    fx=hx+tail-.25; fist.pose((fx+1.6*sm(t,1.05,.5),-.02,ZB),0.,pl==1 and t<1.55,flip=-1); anchor("hd",(hx,-.3,ZB)); anchor("tl",(hx+1.1,-.1,ZB))
    # ---- inside the head
    s=feed(t); sh=.020*math.sin(47*t)*(har-.05<t<don) if pl==2 else 0.; strap.location=(X2+s+sh,0,0); pawl.rotation_euler=(0,-lift(t),0)
    u=sm(t,lif-.05,.62); v=sm(t,lif+.60,.44); ang=rad(-90)+rad(4)-rad(9.5)*v; tp=np.array([X2+7.4-6.05*u-.28*v,-.02,.50+.30*v]); pin.location=tuple(tp); pin.rotation_euler=(0,-ang,0); [show(o,pl==2 and t>lif-.1) for o in pin.children]
    fr[2].pose(t,(X2-.15,.05,2.71+.84+hop(t,sli+.1,.34,.45)),(.35,-.95),1. if t<dig else -.35 if t<don else 1.,0.,bl,on=pl==2); anchor("pa",(X2+.55+0,-.5,.80)); anchor("st",(X2+.1,-.6,-1.56)); anchor("sr",(X2+.1,-.6,-1.56)); anchor("tip",(X2+.6,-.5,.3)); anchor("box",(X2,-.5,1.0))
    # ---- the airplane
    bob=.10*math.sin(1.7*t); plane.location=(X4-.15,0,.55+bob); plane.rotation_euler=(rad(0),rad(-3)+.012*math.sin(1.3*t),rad(-9))
    for i,g in enumerate(ties): T=fif-.25+.30*i; k=pop_(t,T); g.scale=(max(.01,k),)*3; [show(o,pl==3 and t>T) for o in g.children]
    for i,f in enumerate(rider): f.pose(t,(X4+(-.55,.95)[i],-.10,2.28+bob+hop(t,air+.1+.1*i,.36,.35)),((.6,-.5),(.3,-.6))[i],1.,0.,[b+.3*i for b in bl],on=pl==3)
    for i,o in enumerate(cl): y=(16,24,20,28,18,26,22)[i]; w=26.; x=((i*3.9+7-(t-min(t,C4))*(3.2+.12*(30-y)))%w)-w/2; o.location=(X4+x,y,(-6.5,7.5,-2.5,4.2,-8.5,10.5,1.2)[i]); o.scale=((1.5,1.9,1.2,1.5,1.9,1.6,1.1)[i],)*3
    anchor("zip",(X4-.15,-1.5,.25))
    # ---- the camera
    if pl==1: z=sm(t,can-.1,1.1) if t<C2 else 0.; Z=np.array([.50+.18*(1-sm(t,.35,1.))-.12*z,0,1.12-.10*z] if t<C2 else [.2,0,1.5]); wide=(6.75-.35*z) if t<C2 else 7.4; el=rad(15); yw=.05*math.sin(t*.5)
    elif pl==2: q=sm(t,har-.2,.6)*(1-sm(t,don-.05,.5)); Z=np.array([X2+.10,0,.95]); wide=7.75-.25*sm(t,C2,1.2)-.45*q; el=rad(9); yw=.06*math.sin(t*.5+.4)
    else: q=sm(t,inv+.35,1.1); Z=np.array([X4+.05,0,.55]); wide=9.6-2.75*q; el=rad(8); yw=.04*math.sin(t*.5)
    camera(tuple(Z+26*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(Z),wide)
def pop_(t,T,d=.24): u=max(0.,min(1.,(t-T)/d)); return 1+1.1*(1-u)**2 if u>0 else .01
if __name__=="__main__": build(); run(pose)
