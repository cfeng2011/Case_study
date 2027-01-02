"""Two balloons on one pipe with a valve. The small one pushes its air into the big one. Then the first puffs, and soap bubbles."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from faces import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
OP=Q("open_",2.4); GO=Q("go",8.); SM=Q("smaller",10.); KN=Q("know",11.5)-.28; SQ=Q("squeeze",16.)-.25; PU=Q("pushes",18.); SO=Q("soap",21.)-.28; EA=Q("eats",23.)-.35
R1,R2,RE=1.15,1.52,.50; X1,X2=-2.02,1.80; ZN=1.62; ZP=.86
def rb(ra): return (R1**3+R2**3-ra**3)**(1/3)      # the air stays the same: what one loses, the other one gets
def build():
    global A,B,fa,fb,app,hnd,dots,fr,C,fc,bub,fm,bubf,cheek
    room(wall=7.,bg="#6FA0E8",wtex="wall",frames=False); box("wall",(0,7.2,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2600,820,size=5); board(13.,8.)
    br=mat("brass","#E0A93F",.25,metal=.9); gl=mat("pipe","#DDF3FF",.05,spec=.9,coat=1.,alpha=.30); wd=mat("walr",rough=.45,tex="walnut",rep=(.35,1.),coat=.3)
    a=[(X1,0,ZN+.05),(X1,0,ZP+.35)]+[(X1+.35-.35*math.cos(u),0,ZP+.35-.35*math.sin(u)) for u in np.linspace(.1,math.pi/2,8)]; b=[(X2-.35+.35*math.sin(u),0,ZP+.35-.35*math.cos(u)) for u in np.linspace(0,math.pi/2-.1,8)]+[(X2,0,ZP+.35),(X2,0,ZN+.05)]; P=a+[(x,0,ZP) for x in np.linspace(X1+.5,X2-.5,14)]+b
    app=[mesh("pipe",*tube(P,.16,20),gl)]+[lathe("nz",[(.13,ZN-.22),(.20,ZN-.22),(.20,ZN+.02),(.13,ZN+.02)],br,30) for _ in range(2)]; app[1].location.x=X1; app[2].location.x=X2
    for x in(X1+.55,X2-.55): app+=[box("ft",(x,0,.34),(.30,.5,.68),wd,.05),box("cl",(x,0,ZP),(.20,.44,.44),br,.05)]
    app.append(box("base",((X1+X2)/2,0,.09),(X2-X1-.2,1.3,.18),wd,.06)); xm=(X1+X2)/2; v=lathe("valve",[(0,-.34),(.34,-.34),(.38,-.28),(.38,.28),(.34,.34),(0,.34)],br,36); v.rotation_euler=(math.pi/2,0,0); v.location=(xm,0,ZP); app.append(v); rd=mat("hred","#FF3B3B",.3,coat=.6); hnd=group("hnd",[box("hb",(0,-.46,0),(.24,.12,1.15),rd,.05),lathe("hs",[(0,0),(.12,0),(.12,.2),(0,.2)],br,20)]); hnd.children[1].rotation_euler=(math.pi/2,0,0); [setattr(o.location,"y",-.34) for o in hnd.children if o.name.startswith("hs")]; hnd.location=(xm,0,ZP); app+=list(hnd.children)
    dots=[ball("dt",(0,0,-50),.055,mat("dot","#FFFFFF",.4,emit=2.2),12) for _ in range(26)]
    A=Balloon("A","#FFC928"); B=Balloon("B","#FF4F81"); fa,fb=Face(),Face(); fr=[Friend("mint",-3.0,2.8,.85,.85),Friend("purple",3.15,2.9,.85,.85,lean=.15)]
    C=Balloon("C","#37B6FF",neck=.13); fc=Friend("orange",1.05,.2,1.30,1.30,lean=.20); cheek=[ball("ch",(0,0,-50),.26,mat("cheek","#FF5A4A",.7,emit=.1),20,(1,.35,.8)) for _ in range(2)]
    sp=film_mat(); bub=[ball("bub%d"%i,(0,0,-50),1.,sp,48) for i in range(8)]; bubf=Face(); fm=[[ball("gl",(0,0,-50),.16,mat("glint","#FFFFFF",.2,emit=3.),14,(1,.3,.62)),ball("g2",(0,0,-50),.07,mat("glint"),10)] for _ in range(8)]
def ra(t):
    """radius of the small balloon"""
    if t<GO+.1: return R1
    e=lambda u: (lambda v: v*v*(3-2*v))(max(0.,min(1.,u)))**1.25
    if t<SQ-.01: return lerp(R1,RE,e((t-GO-.15)/2.1))
    return lerp(R1,RE,e((t-PU-.05)/2.0))
def valve(t): return sm(t,GO+.02,.22) if t<KN else 1. if t<SQ else sm(t,PU-.10,.25)
SMALL=[(-1.62,.25,2.1,.62),(1.55,.1,1.55,.55),(-.95,-.5,3.95,.45),(1.35,.3,3.75,.58),(-1.55,-.1,.85,.40),(.95,-.7,.72,.34),(.15,.2,4.55,.38)]
def pose(t):
    p2=KN<=t<SQ; p4=t>=SO; main=not p2 and not p4; r=ra(t); q=rb(r); v=valve(t); en=sm(t,-.35,.7)
    [show(o,main) for o in app]; hnd.rotation_euler=(0,math.pi/2*v,0)
    sh=.035*math.sin(34*t)*(1 if OP-.05<t<OP+.45 else 0); fl=(0<t-GO-.15<2.1 and t<KN) or (0<t-PU-.05<2.0 and not p4)
    w=.012 if fl else .004; A.pose((X1,0,ZN),r*(.72+.28*en),(0,-.03+.03*math.sin(1.6*t)+sh,0),main,w,t); B.pose((X2,0,ZN),q*(.72+.28*en),(0,.03*math.sin(1.4*t+1)-sh,0),main,w,t)
    ca=(X1,0,ZN+A.mid(r)); cb=(X2,0,ZN+B.mid(q)); lim=r<.9
    str_=SQ+.3<t<PU+.1
    fa.pose(ca,r,(.75,-.35) if not fl else (.6,-.7),(-.9 if lim else -.5 if fl else .7),1. if (str_ and math.sin(3*t)>-.2) or any(abs(t-b)<.07 for b in(1.5,4.4,10.8)) else 0.,main,oh=fl and not lim); fb.pose(cb,q,(-.75,-.35),1. if t>GO+.8 else .8,1. if any(abs(t-b)<.07 for b in(2.1,5.6,10.1,17.2)) else 0.,main)
    # air in the pipe
    L=[(X1,0,ZN),(X1,0,ZP+.2),(X1+.3,0,ZP),(X2-.3,0,ZP),(X2,0,ZP+.2),(X2,0,ZN)]; d=[0.]
    for a,b in zip(L,L[1:]): d.append(d[-1]+math.dist(a,b))
    ph=(t-GO)*3.6 if t<KN else (t-PU)*3.6
    for i,o in enumerate(dots):
        on=main and fl; show(o,on)
        if on: s=((i/len(dots)*d[-1]+ph)%d[-1]); j=max(k for k in range(len(L)-1) if d[k]<=s); u=(s-d[j])/(d[j+1]-d[j]); p=mix3(L[j],L[j+1],u); o.location=(p[0]+.05*math.sin(i*5.1),.05*math.sin(i*3.3),p[2]+.05*math.sin(i*7.7))
    for i,f in enumerate(fr): f.pose(t,(f.p[0],f.p[1]),f.see((X1 if t<GO+2 else X2,0,2.5)) if main else (0,-.2),.1 if GO<t<GO+1. else 1.,hop(t,SM+.1+.1*i,.42,.5)+hop(t,EA+.5+.1*i,.4,.5),[x+.5*i for x in(1.3,3.8,6.4,9.9,12.5,15.1,17.8,20.4,23.)],turn=(.15,-.15)[i],on=not p2)
    # the first puffs
    if p2:
        u=(t-KN-.35)/(SQ-KN-.55); P=[(0,.24),(.16,.27),(.20,.25),(.36,.30),(.41,.28),(.56,.36),(.60,.345),(.74,.80),(.78,.78),(.92,1.30),(1.,1.28)]; x=max(0.,min(1.,u)); rc=float(np.interp(x,[a for a,_ in P],[b for _,b in P])); hard=sm(u,0,.1)*(1-sm(u,.58,.12)); pf=any(a<u<b for a,b in((0,.16),(.20,.36),(.41,.56),(.60,.74),(.78,.92)))
        k=.035*math.sin(40*t)*hard*pf; m=(.52+k,-.99,1.55); fc.pose(t,(1.05+k,.2),(-.8,-.3),-.3,0,[KN+4.2],closed=1. if hard>.5 and pf else 0.,turn=-.42); show(fc.m,False); C.pose((m[0]-.873*.24,m[1]-.477*.24,m[2]+.02),rc,(0,-math.pi/2+.10,.50),True,.01,t)
        for i,c in enumerate(cheek): a=(-.42)+(.62,-.62)[i]; show(c,True); g=.8+.5*hard*pf; c.location=(1.05+k+1.17*math.sin(a)*1.02-.0,.2-1.17*math.cos(a)*1.02,1.30+.05); c.scale=(g,.35*g,.8*g); c.rotation_euler=(0,0,a)
    else:
        fc.pose(t,(0,0),on=False); C.pose((0,0,0),.5,on=False); [show(c,False) for c in cheek]
    # soap bubbles: the big one eats the small ones
    vol=1.55**3; eat=[]
    for i,(x,y,z,rs) in enumerate(SMALL): a=EA+.02+.27*i if t>=SO else BIG; g=1-sm(t,a,.42); eat.append(g); vol+=rs**3*(1-g)
    Rb=vol**(1/3); cz=2.55+.06*math.sin(1.7*t)
    for i,o in enumerate(bub):
        if i==0: c,rr=(0,0,cz),Rb*(1+.012*math.sin(9*t))
        else: x,y,z,rs=SMALL[i-1]; rr=rs*eat[i-1]; n=Vector((x,y,z-2.55)); n=n.normalized()*(Rb+rr*.80); c=(n.x,n.y-.2,cz+n.z+.03*math.sin(2*t+i))
        on=p4 and rr>.03; show(o,on); o.location=c; o.scale=(rr,rr*(1),rr)
        for j,g in enumerate(fm[i]): show(g,on); g.location=(c[0]+rr*(-.46,.52)[j],c[1]-rr*(.72,.66)[j],c[2]+rr*(.50,-.50)[j]); g.scale=(rr*.9,rr*.3,rr*.55) if j==0 else (rr,rr*.4,rr)
    bubf.pose((0,0,cz),Rb*.98,(.5*math.sin(2.2*t),.1),1.,1. if t>EA+2.1 and t<EA+2.25 else 0.,p4,oh=EA<t<EA+1.9 and math.sin(14*t)>0)
    if main: camera((.35*math.sin(.35*t),-17.,5.4),(0,0,2.72),lerp(8.1,7.9,sm(t,GO,1.5)))
    elif p2: camera((0,-17.,5.0),(-.30,0,1.95),lerp(6.9,6.5,sm(t,KN,4.)))
    else: camera((.3*math.sin(.5*t),-17.,5.2),(0,0,2.55),7.2)
    anchor("A",ca); anchor("B",cb); anchor("v",((X1+X2)/2,-.4,ZP)); anchor("rA",(X1+r,0,ca[2])); anchor("rB",(X2+q,0,cb[2])); anchor("ta",(X1,0,ZN+2.2*r+.2)); anchor("tb",(X2,0,ZN+2.2*q+.2)); anchor("pipe",((X1+X2)/2,-.6,.1))
if __name__=="__main__": build(); run(pose)
