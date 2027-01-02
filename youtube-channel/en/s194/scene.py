"""A car hangs on a rope that goes around a pole. With every turn, about five times less is needed to hold it: two turns, one person; four, a cat; seven, a mouse. Then a ship at a bollard."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from places import *
import pets
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
HOW=Q("how",1.9); GO=Q("go",8.); EV=Q("every",10.); TW=Q("two",13.); FO=Q("four",15.5); SE=Q("seven2",17.); SH=Q("ship",19.)-.32; EN=Q("enough",23.); MO=Q("more",1e9)-.28      # film: back to the mouse, three more turns
XL,XR=-1.92,2.05; ZB=6.35; RB=.50; RR=.085; CZ=2.25; SZ=1.55; RI=1.95      # car's rope, swing's rope, beam, rope, height of the wheels, of the seat, from the seat to the ring
SLIP=.22; RES=HOW-.28; TH="THUMB" in os.environ      # TH: picture for the film's thumbnail, car and mouse bigger
NS=260
def turns(t):
    """how many full turns are around the beam"""
    if t<RES: return 1.
    if t<GO: return 1.
    if t<EV-.05: return 1+6*min(1.,(t-GO-.04)/.72)
    if t<TW-.15: k=(t-EV+.05); return 7-7*sm(t,EV-.05,.30)+sm(t,Q("stronger",EV+1.)-.30,.3)+0.
    if t<FO-.15: return 1+sm(t,TW-.15,.35)
    if t<SE-.15: return 2+2*sm(t,FO-.15,.35)
    return 4+3*sm(t,SE-.15,.45)+(sum(sm(t,MO+.60+.55*i,.3) for i in range(3)) if t>MO else 0.)
def build():
    global rope,cr,swing,fr,cats,mice,hand,A_,B_s,shp,rope2,sailor,bol,fist2,strs,waves,stO
    desert(); a0=set(bpy.data.objects); wd=mat("walr",rough=.5,tex="walnut",rep=(.35,1.),coat=.25)
    bm=lathe("beam",[(0,-5.2),(RB,-5.2),(RB,5.2),(0,5.2)],mat("beam",rough=.55,tex="oak",rep=(.35,1.),coat=.15),48); bm.rotation_euler=(0,math.pi/2,0); bm.location=(0,0,ZB); cuv(bm.data,.16)
    for x in(-4.05,4.05): box("post",(x,0,ZB/2-.1),(.46,.50,ZB+.2),wd,.05); [box("st",(x,d*.55,.35),(.36,1.4,.34),wd,.04) for d in(-1,1)]
    rm=mat("rope","#FFF3D6",.8); rope=mesh("rope",*tube([(i*.02,0,0) for i in range(NS)],RR,8),rm)
    cr=car("#F2404F"); swing=group("sw",[box("seat",(0,0,0),(1.72,.66,.13),wd,.04)]); strs=[mesh("str",*tube([(0,0,0),(0,0,.5),(0,0,1)],.04,8),rm) for _ in range(2)]; r=hoop("sr",.13,.045,mat("bkm"),28,10); r.parent=swing; r.location.z=RI
    fr=Friend("mint",0,0,0,.66); cats=[put(bpy.data.objects.new("cat",pets.cat(pets.FUR[0],h))) for h in(False,True)]; mice=[put(bpy.data.objects.new("mouse",pets.mouse("#B4BED0",h))) for h in(False,True)]; hand=Fist("#2F7BFF")
    A_=[o for o in bpy.data.objects if o.type=="MESH"]
    # the harbor, far to the side
    b0=set(bpy.data.objects); X=200.; sea=mesh("sea",[(X-60,2.3,-1.0),(X+60,2.3,-1.0),(X+60,90,-1.0),(X-60,90,-1.0)],[(0,1,2,3)],mat("sea","#2E8FD8",.18,spec=.6,coat=.5)); waves=[mesh("wv",*tube([(0,0,0),(.35,0,.05),(.7,0,0)],[.02,.05,.02],8),mat("foam","#DDF4FF",.6,emit=.2)) for _ in range(26)]
    q=mat("quay","#CFC6B8",.9); q2=mat("quay2","#B9AF9F",.9); [box("qs",(X-9+1.5*i,.0+1.15*(j-1.5)+.0,-.25),(1.46,1.11,.5),(q,q2)[(i+j)%2],.03,2) for i in range(13) for j in range(-1,4)]; box("qw",(X,2.2,-1.1),(40,.3,1.6),q2,.05)
    bol=lathe("bol",[(0,0),(.62,0),(.62,.10),(.42,.20),(.38,.95),(.44,1.10),(.66,1.20),(.70,1.34),(.60,1.50),(.30,1.58),(0,1.60)],mat("iron","#3D4A63",.35,metal=.55,coat=.4),48); bol.location=(X-.55,-.2,0)
    shp=ship(9.); rope2=mesh("rope2",*tube([(i*.02,0,0) for i in range(NS)],.095,8),rm); sailor=Friend("yellow",X-2.55,.55,.80,.86,hat=""); w=mat("white"); nv=mat("navy","#1F3E8C",.6); cap=[lathe("sc",[(0,0),(.66,0),(.72,.10),(.70,.34),(.62,.36),(.58,.14),(0,.14)],w,40),lathe("sb",[(.725,.06),(.74,.10),(.735,.20),(.715,.22)],nv,40),ball("sp",(0,0,.14),.56,w,26,(1,1,.42))]; g=group("cap",cap); g.parent=sailor.h; g.location=(0,-.02,.62); g.rotation_euler=(-.42,.16,0)
    fist2=Fist("#2F7BFF"); [ball("cl",(X-16+5.2*i,70,13+3*(i%3)),2.2,mat("cloud"),22,(1.9,.6,.75)) for i in range(7)]
    stO=[o for o in bpy.data.objects if o.type=="MESH" and o not in b0]; shp.location=(X+1.0,13.,-1.0)
def coil(t,n,zl,zr):
    """the whole rope: up from the car behind the pole, n turns around it, down to the ring of the swing"""
    R=RB+RR*.9; Th=math.pi*(2*n+1); k=NS-44; s=np.linspace(0,1,k); th=s*Th; x=XL+(XR-XL)*s; y=R*np.cos(th); z=ZB+R*np.sin(th)
    L=np.stack([np.full(22,XL),np.full(22,R),np.linspace(zl,ZB,23)[:-1]],1); e=np.array([x[-1],y[-1],z[-1]]); q=np.linspace(0,1,23)[1:,None]; D=e+(np.array([XR,-R,zr])-e)*q; return np.vstack([L,np.stack([x,y,z],1),D])
def who(t):
    """who sits on the swing, and since when"""
    if t<TW-.20: return "mouse",-9.
    if t<FO-.20: return "friend",TW-.20
    if t<SE-.20: return "cat",FO-.20
    return "mouse",SE-.20
def pose(t):
    h=SH<=t<MO; [show(o,not h) for o in A_]; [show(o,h) for o in stO]; [show(o,not h) for o in cr.children]; X=200.
    # the slip at the start: the car falls, the mouse flies up
    u=t-SLIP; d=0.
    if u>0: d=min(CZ,8.5*u*u) if t<RES else CZ*(1-sm(t,RES,.42))
    hit=math.sqrt(CZ/8.5); bc=0.
    if t<RES and u>hit: w=u-hit; bc=.20*4*(w/.30)*(1-w/.30) if w<.30 else 0.
    sg=.03*math.sin(1.7*t); wob=0.
    for a in(GO+.78,TW+.15,FO+.15,SE+.25): wob+=.10*math.exp(-3.5*(t-a))*math.sin(11*(t-a)) if t>a else 0.
    z=CZ-d+bc; cr.location=(XL+.10,RB+.05 if d<CZ-.01 else RB,z+wob*.5); cr.rotation_euler=(0,(.10*math.sin(22*u)*math.exp(-3*(u-hit)) if t<RES and u>hit else .02*math.sin(1.3*t)),.05*math.sin(.9*t))
    zs=SZ+d+.02*math.sin(1.9*t)-wob*.5; sx=XR+.05*math.sin(1.5*t); swing.location=(sx,-RB-.08,zs); [show(o,not h) for o in swing.children]
    n=turns(t)
    if TH: z+=.95; zs+=1.05; swing.location.z=zs
    if not h:
        P=coil(t,n,z+1.86,zs+RI+.10); move(rope,tube(P,RR,8)[0])
        for i,s_ in enumerate(strs): e=(-1,1)[i]; move(s_,tube([(sx+e*.80,-RB-.08,zs),(sx+e*.44,-RB-.08,zs+RI*.5),(sx,-RB-.08,zs+RI-.10)],.04,8)[0])
    # who holds it
    w,t0=who(t); g=min(1.,pop_(t,t0)) if t0>0 else 1.; rest=zs+.065; up=SLIP+.05<t<RES+.2
    fr.pose(t,(sx,-RB-.14,rest+.62),(-.6,.6),1.,hop(t,TW+.45,.4,.25),[TW+1.3],on=w=="friend" and not h)
    if w=="friend" and not h: pass
    hp=t>GO+.9 if t<EV else True
    for i,c in enumerate(cats): show(c,w=="cat" and not h and (i==1)==(t>FO+.35)); k=1.38*g; c.location=(sx,-RB-.10,rest+hop(t,t0+.05,.3,.2)); c.scale=(k,k,k); c.rotation_euler=(0,0,-.35)
    for i,m in enumerate(mice): show(m,w=="mouse" and not h and (i==1)==((GO+.95<t<EV+.1) or t>SE+.55)); k=2.5*g; fl=.5*max(0,min(1,(t-SLIP-.38)/.15))*(1-sm(t,RES,.3)) if t<RES+.4 else 0.; m.location=(sx+.02*math.sin(40*t)*up,-RB-.12,rest+fl+hop(t,GO+1.0,.34,.25)+hop(t,SE+.6,.34,.25)); m.scale=(k,k,k); m.rotation_euler=(-.25*fl,0,-.75+.25*math.sin(1.1*t)+(2*math.pi*sm(t,SLIP+.38,.55)))
    # a hand holds the rope while people guess
    hn=max(sm(t,RES+.05,.30)*(1-sm(t,GO+.78,.30)),sm(t,EV+.02,.30)*(1-sm(t,TW-.35,.25))); hand.pose((sx+.05+(1-hn)*4.2,-RB-.10,zs+RI+.95),0.,hn>.01 and not h,flip=-1)
    if not h: camera((.45*math.sin(.33*t),-17.,4.7),(.05,0,3.62),lerp(8.15,7.9,sm(t,GO,1.5)))
    else: harbor(t,X)
    if TH:
        cr.scale=(1.35,)*3; cr.location.z=z+1.86*(1-1.35); cr.location.x=XL+.135; swing.children[0].scale=(1.55,1.4,1.3)
        for m in mice: m.scale=(5.0,)*3; m.location.z-=.02
        for i,s_ in enumerate(strs): e=(-1,1)[i]; move(s_,tube([(sx+e*1.24,-RB-.08,zs),(sx+e*.66,-RB-.08,zs+RI*.5),(sx,-RB-.08,zs+RI-.10)],.05,8)[0])
        camera((.9,-17.,4.9),(.02,0,4.80),6.05)
    anchor("car",(XL+.10,-.2,z-.05)); anchor("sw",(sx,-.6,zs-.10)); anchor("beam",(0,-RB,ZB+RB)); [anchor("c%d"%i,(XL+(XR-XL)*(i+.75)/7.5,-RB,ZB+RB)) for i in range(7)]; anchor("bol",(X-.55,-.6,1.6))
def pop_(t,t0):
    u=(t-t0)/.34; return 0.01 if u<=0 else 1. if u>=1 else max(.01,1+2.2*(u-1)**3+1.2*(u-1)**2)
def harbor(t,X):
    u=t-SH; dr=1.15*(1-math.exp(-1.1*max(0,u-.1))); sx=X+.15+dr*1.4; shp.location=(sx,13.,-1.0+.05*math.sin(1.4*t)); shp.rotation_euler=(.012*math.sin(1.1*t),0,.0)
    for i,w in enumerate(waves): x=X-9+((i*2.37+.35*t)%19); y=3.2+((i*1.93)%9); w.location=(x,y,-.98+.03*math.sin(2*t+i)); w.scale=(1+.4*math.sin(1.5*t+i),1,1)
    R=.40+.09; n=3; k=NS-70; s=np.linspace(0,1,k); hw=np.array([sx+.62,13.-1.66,2.05+shp.location.z]); c=np.array([X-.55,-.2]); f=np.array([X-2.05+.03*math.sin(9*t)*(u<1.4),-.75,.72])
    a0=math.atan2(hw[1]-c[1],hw[0]-c[0])+math.pi/2*.92; Th=2*math.pi*n+ (math.atan2(f[1]-c[1],f[0]-c[0])-a0)%math.tau+.55; th=a0+Th*s; P=np.stack([c[0]+R*np.cos(th),c[1]+R*np.sin(th),.34+.58*(1-s)],1); q=np.linspace(0,1,36)[:-1,None]; sag=.9*math.exp(-2.2*max(0,u-.15))+.10; A=hw+(P[0]-hw)*q; A[:,2]-=sag*4*q[:,0]*(1-q[:,0]); q=np.linspace(0,1,36)[1:,None]; B=P[-1]+(f-P[-1])*q; move(rope2,tube(np.vstack([A,P,B]),.095,8)[0]); fist2.pose((f[0]-.02,f[1],f[2]),0.,True)
    lean=.10*math.exp(-1.5*max(0,u-.5)); sailor.pose(t,(X-2.15-lean,.95,.80),(.8,.1),1. if u>1.3 else .2,hop(t,EN,.42,.5)+hop(t,EN+.5,.34,.3),[SH+1.1,SH+3.6,SH+5.9],turn=.15)
    camera((X+.05+.5*math.sin(.3*u),-17.,6.2),(X+.12,0,1.9),lerp(7.7,8.0,sm(u,0,5.)))
if __name__=="__main__": build(); run(pose)
