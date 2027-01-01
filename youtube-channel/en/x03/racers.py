"""The racers of x03: everything that gets one second. Front of every racer at +x, feet on z=0, about one unit high. pose(t,x,y): x = where the nose is."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../x02")
from ants import *
from ants import _M
PI=math.pi
def along(o,x=0,y=0,z=0): o.rotation_euler=(0,PI/2,0); o.location=(x,y,z); return o      # a turned body (lathe) that lies along x
def side(name,poly,w,m,bev=.05,at=(0,0,0)): o=prism(name,poly,-w/2,w/2,m,bev=bev); o.rotation_euler=(PI/2,0,0); o.location=at; return crisp(o,40)      # outline (x,z), width w along y
def flat(name,poly,z,h,m,bev=.02): return crisp(prism(name,poly,z-h/2,z+h/2,m,bev=bev),40)
def cyl(name,r,l,m,n=36,bev=.03): return lathe(name,[(0,-l/2),(r-bev,-l/2),(r,-l/2+bev),(r,l/2-bev),(r-bev,l/2),(0,l/2)],m,n)
def limb(name,P,r,m,n=10): return mesh(name,*tube(P,r,n),m)
def eyes(at,k=.16,mouth=True): f=Face(); f.at,f.k,f.mo=at,k,mouth; return f
class Racer:
    """k size, nose: how far the front is ahead of the middle, fly: height of the middle above the ground"""
    k=1.; nose=.6; fly=0.
    def __init__(s): s.f=None; O=s.make(); s.g=group("racer",[o for o in O if o is not None]+([s.f.g] if s.f else [])); s.all=party_all(s.g)
    def move(s,t,run): pass
    def lift(s,t,run): return .03*math.sin(t*2.1+s.nose*9) if s.fly else 0.
    def tip(s,t,run): return 0.
    look=(1.,.05); mood=1.; yaw=0.
    def pose(s,t,x,y,z=0.,run=0.,on=True,sq=1.,k=1.,look=None,mood=None,rot=0.,turn=None):
        [show(o,on) for o in s.all]
        if not on: return
        q=s.k*k; s.g.location=(x-s.nose*q,y,z+(s.fly+s.lift(t,run))*q); s.g.scale=(q/math.sqrt(sq),q/math.sqrt(sq),q*sq); s.g.rotation_euler=(0,s.tip(t,run)+rot,s.yaw if turn is None else turn); s.move(t,run)
        if s.f: s.f.pose(t+s.nose*5,s.f.at,s.f.k,look or s.look,s.mood if mood is None else mood); s.f.mo or show(s.f.m,False)
class Snail(Racer):
    nose=.70
    def make(s):
        b=mat("snb","#E8C48A",.5,coat=.3); sh=mat("sns","#B5622B",.4,coat=.4); d=mat("snd","#7A3B17",.5); a=np.linspace(.3,math.tau*2.4,70); r=.36*(a/a[-1])**.8
        sp=[(-.10+q*math.cos(w),-.255*math.sqrt(max(0,1-(q/.41)**2))-.012,.50+q*math.sin(w)) for q,w in zip(r,a)]; s.f=eyes((.64,-.10,.84),.085)
        return [limb("sn1",[(-.72,0,.035),(-.45,0,.10),(0,0,.13),(.35,0,.15),(.56,0,.28),(.62,0,.50)],[.03,.11,.15,.15,.13,.115],b,16),ball("sn2",(.62,0,.55),.135,b,24),ball("sn3",(-.10,0,.50),.41,sh,40,(1,.64,1)),limb("sn4",sp,.030,d,8)]+[limb("sn5",[(.62+q*.05,-.02,.62),(.62+q*.10,-.06,.80)],.026,b,8) for q in(-1,1)]+[along(cyl("sn6",.115,.03,mat("medal","#FFC42E",.25,metal=.7)),.40,-.20,.20)]
    def lift(s,t,run): return 0.
class Tortoise(Racer):
    nose=.88
    def make(s):
        sh=mat("tos","#6F8F3A",.5,coat=.3); pl=mat("top","#A8BF57",.5,coat=.3); sk=mat("tob","#C5D08A",.6); rg=mat("tor","#8A6B34",.6); O=[ball("to1",(0,0,.30),.56,sh,44,(1.05,.80,.86)),ball("to2",(0,0,.28),.55,rg,40,(1.10,.86,.24))]
        for e,n,o_ in((1.28,1,0),(.72,6,.3),(.20,9,0)):
            for i in range(n):
                a=i/n*math.tau+o_; v=np.array([math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)]); p=ball("to3",tuple(np.array([0,0,.30])+v*np.array([.588,.448,.482])),.125 if n>1 else .16,pl,18,(1,1,.22)); p.rotation_euler=Vector((v[0]/1.05,v[1]/.80,v[2]/.86)).to_track_quat("Z","Y").to_euler(); O.append(p)
        s.lg=[lathe("to4",[(0,0),(.115,0),(.125,.05),(.10,.30),(0,.30)],sk,18) for _ in range(4)]; s.hp=[(.36,-.30),(.36,.30),(-.36,-.30),(-.36,.30)]; s.f=eyes((.74,-.155,.60),.085)
        return O+s.lg+[limb("to5",[(.45,0,.32),(.62,0,.42),(.72,0,.54)],[.13,.105,.12],sk,14),ball("to6",(.74,0,.57),.165,sk,28,(1.08,.95,.92)),limb("to7",[(-.55,0,.25),(-.72,0,.18)],[.05,.01],sk,8)]
    def move(s,t,run):
        for i,(l,(x,y)) in enumerate(zip(s.lg,s.hp)): w=t*16+(0,PI,PI,0)[i]; l.location=(x+.07*run*math.cos(w),y,.05*run*max(0,math.sin(w))); l.rotation_euler=(0,-.25*run*math.cos(w),0)
class Sahara(Racer):
    nose=.70; k=1.05
    def make(s):
        o=ant("sah",1); o.data=o.data.copy(); o.data.materials[0]=mat("silver1","#D5DCE6",.22,metal=.55,coat=.5); o.data.materials[1]=mat("silver2","#8C97AA",.35,metal=.3); o.rotation_euler=(0,0,PI/2-.62); o.location=(.05,0,0); o.scale=(1.1,1.1,1.1); s.o=o
        return [o,limb("sa1",[(.28+.15*math.cos(a),-.02+.15*math.sin(a)*.9,.47) for a in np.linspace(0,math.tau,18)],.045,mat("scarf","#F2404F",.9,sheen=.4),8)]
    def lift(s,t,run): return abs(math.sin(t*34))*.05*run
class Runner(Racer):
    """the fastest human: a friend with a headband and golden shoes"""
    nose=.50
    def make(s):
        s.fr=Friend("green",0,0,0,.42,hat=None); k=s.fr.k; hb=ring("hb",1.10,.115,mat("hband","#FFD21F",.8,sheen=.3)); hb.location.z=.44; hg=group("hbg",[hb]); hg.parent=s.fr.h; hg.rotation_euler=(-.40,.08,0); hg.scale=(k,k,k); s.ex=[]; gd=mat("gshoe","#FFC42E",.3,metal=.4); wh=mat("gsole","#FFFFFF",.5)
        s.sh=[group("shoe",[ball("s1",(.03,0,.10),.15,gd,24,(1.35,.75,.72)),box("s2",(.03,0,.025),(.40,.20,.05),wh,.02)]) for _ in(0,1)]; return s.sh
    def pose(s,t,x,y,z=0.,run=0.,on=True,sq=1.,k=1.,look=None,mood=1.,rot=0.,turn=None):
        super().pose(t,x,y,z,run,on,1.,k); q=k; s.fr.p[2]=0; s.fr.pose(t,(x-s.nose*q,y,z+(.62+run*(.10+.05*abs(math.sin(t*26))))*q),look or (1.,0.),mood,on=on,turn=.0); [show(o,on) for o in s.ex]
        for i,g in enumerate(s.sh): w=t*26+i*PI; g.location=(.30*run*math.cos(w),-.14 if i==0 else .14,.14*run*max(0,math.sin(w))); g.rotation_euler=(0,(.5*math.cos(w)+.2)*run,0)
class Cheetah(Racer):
    nose=1.0; k=.98
    def make(s):
        f=mat("chf","#F4B54A",.7,sheen=.3); w=mat("chw","#FFF3DC",.8); d=mat("chd","#2A1B12",.7); rg=np.random.default_rng(5); E=[((0,0,.66),(.54,.185,.20)),((.36,0,.66),(.23,.19,.235)),((-.38,0,.68),(.24,.19,.22))]; O=[ball("c1",c,1.,f,40,r) for c,r in E]+[ball("c2",(.05,0,.57),1.,w,32,(.46,.14,.14))]
        V=[];F=[]
        for n,(c,r) in zip((40,26,26),E):
            for _ in range(n):
                v=rg.normal(size=3); v[1]=-abs(v[1]); v/=np.linalg.norm(v)
                if v[2]<-.45: continue
                p=np.array(c)+v*np.array(r)*1.012; u=v/np.array(r); u/=np.linalg.norm(u); a=np.cross(u,(0,0,1.)); a/=np.linalg.norm(a)+1e-9; b=np.cross(u,a); q=rg.uniform(.016,.026); k=len(V); V+=[tuple(p+q*(a*math.cos(h)+b*math.sin(h))) for h in np.arange(7)/7*math.tau]; F.append(tuple(range(k,k+7)))
        O.append(mesh("cs",V,F,d,smooth=False)); O+=[limb("c3",[(.44,0,.72),(.62,0,.86),(.74,0,.96)],[.17,.13,.12],f,14),ball("c4",(.80,0,1.0),.185,f,32,(1.02,.95,.94)),ball("c5",(.945,-.03,.945),.092,w,20,(1.1,1,.8)),ball("c6",(1.03,-.035,.97),.030,d,12)]+[ball("c7",(.70,y,1.165),.062,f,16) for y in(-.10,.10)]+[limb("c8",[(x,-.172,.985),(x+.03,-.165,.93),(x+.05,-.13,.885)],.011,d,6) for x in(.76,.875)]
        s.tl=limb("ct",s.tail(0,0),s.tr(),f,10); s.lg=[limb("cl",s.leg(i,0,0),[.085,.062,.045,.05],f,10) for i in range(4)]; s.f=eyes((.815,-.165,1.04),.068,False); return O+[s.tl]+s.lg
    def tr(s): return np.linspace(.055,.035,10)
    def tail(s,t,run): u=np.linspace(0,1,10); return np.stack([-.58-.62*u,0*u,.72+.10*u+(.10*np.sin(u*4-t*(3+14*run))*u)+.18*u*u],1)
    def leg(s,i,t,run):
        fr=i<2; x=.38 if fr else -.42; y=(-.11,.11)[i%2]; w=t*21+(0,.5,2.6,3.1)[i]; a=run*.95*math.sin(w)+(.12 if fr else -.12)*run; b=run*max(0,math.cos(w))*1.1; L=.30; h=(x,y,.62); kn=(x+L*math.sin(a),y,.62-L*math.cos(a)); ft=(kn[0]+L*math.sin(a-b),y,kn[2]-L*math.cos(a-b)); return [h,kn,ft,(ft[0]+.07,y,ft[2]-.005)]
    def lift(s,t,run): return .07*run*abs(math.sin(t*10.5))
    def move(s,t,run): move(s.tl,tube(s.tail(t,run),s.tr(),10)[0]); [move(l,tube(s.leg(i,t,run),[.085,.062,.045,.05],10)[0]) for i,l in enumerate(s.lg)]
def wheel(r,w,hub="#DCE3EE"):
    a=lathe("w1",[(0,-w/2),(r*.62,-w/2),(r*.66,-w/2-.008),(r*.94,-w/2+.01),(r,-w/2+.05),(r,w/2-.05),(r*.94,w/2),(0,w/2)],mat("tyre","#20242E",.7),40); b=lathe("w2",[(0,-w/2-.012),(r*.58,-w/2-.012),(r*.58,-w/2+.02),(0,-w/2+.02)],mat("hub"+hub,hub,.3,metal=.5),24); S=[box("w3",(r*.33*math.cos(h),r*.33*math.sin(h),-w/2-.014),(.045,.045,.02),mat("hubd","#59637A",.5)) for h in np.arange(5)/5*math.tau]; return group("wheel",[a,b]+S)
class Car(Racer):
    nose=1.06; WH=[(.64,.22),(-.64,.22)]; WR=.22; WY=.42; WW=.20; C="#F2404F"; pilot=("blue",-.10,.80,.34,None)
    def make(s):
        m=mat("car"+s.C,s.C,.25,coat=.8); g=mat("glass","#BFE3FF",.05,alpha=.35); s.wh=[]
        for x,z in s.WH:
            for y in(-s.WY,s.WY): w=wheel(s.WR,s.WW); w.rotation_euler=(-PI/2 if y>0 else PI/2,0,0); w.rotation_mode="YXZ"; w.location=(x,y,z); s.wh.append((w,x,z,y))
        n,x,z,r,h=s.pilot; s.dr=Friend(n,0,0,0,r,hat="cap" if h else None); return s.body(m,g)+[w[0] for w in s.wh]
    def body(s,m,g): return [side("car1",[(-1.02,.30),(-1.06,.52),(-.98,.66),(-.50,.70),(-.44,.58),(.22,.58),(.30,.70),(.80,.62),(1.03,.50),(1.06,.32),(.92,.24),(-.90,.24)],.84,m,.07),side("car2",[(.24,.66),(.30,.66),(.10,1.02),(.05,1.02)],.70,g,.01),box("car3",(-.42,0,.72),(.12,.60,.34),mat("seat","#FFF3DC",.8),.05)]+[ball("car4",(1.0,y,.50),.075,mat("lamp","#FFF6C8",.3,emit=1.2),16,(.6,1,1)) for y in(-.28,.28)]+[box("car5",(1.05,0,.31),(.06,.70,.10),mat("bump","#DCE3EE",.3,metal=.5),.02),box("car6",(-1.06,0,.33),(.06,.70,.10),mat("bump"),.02)]
    def move(s,t,run):
        for w,x,z,y in s.wh: w.rotation_euler=((PI/2 if y<0 else -PI/2),0,0); w.rotation_mode="XYZ"; w.rotation_euler=((PI/2 if y<0 else -PI/2),s.spin if y<0 else s.spin,0)
    spin=0.
    def pose(s,t,x,y,z=0.,run=0.,on=True,sq=1.,k=1.,look=None,mood=1.,rot=0.,turn=None):
        q=s.k*k; s.spin=(x/(s.WR*q))%math.tau; super().pose(t,x,y,z,run,on,sq,k); n,px,pz,r,h=s.pilot; s.dr.pose(t,(x-s.nose*q+px*q,y-.04*q,z+pz*q*sq),look or (.9,.0),mood,on=on)
class Formula(Car):
    nose=1.28; WH=[(.80,.25),(-.84,.27)]; WR=.25; WY=.50; WW=.26; C="#FF6A13"; pilot=("mint",-.12,.60,.22,None); k=.98
    def body(s,m,g):
        k_=mat("carbon","#1B2029",.4,coat=.4); w=mat("fw","#FFFFFF",.35,coat=.4)
        O=[side("f1",[(-1.20,.20),(-1.18,.36),(-.62,.50),(-.36,.72),(-.27,.72),(-.22,.50),(.14,.46),(.50,.38),(1.18,.20),(1.24,.14),(-1.1,.14)],.34,m,.05),box("f2",(-.34,-.30,.28),(.95,.26,.26),m,.09),box("f2",(-.34,.30,.28),(.95,.26,.26),m,.09),box("f3",(0,0,.10),(2.0,.80,.03),k_),box("f4",(1.16,0,.12),(.22,1.20,.03),w,.01),box("f5",(1.12,0,.18),(.12,1.20,.025),k_,.01),box("f6",(-1.18,0,.78),(.24,.92,.04),w,.01),box("f7",(-1.22,0,.66),(.14,.92,.03),k_,.01)]
        O+=[box("f8",(-1.18,y,.68),(.34,.03,.34),m,.01) for y in(-.46,.46)]+[box("f9",(1.12,y,.18),(.28,.03,.16),m,.01) for y in(-.60,.60)]+[limb("fa",[(x,-.5,.25),(x+.0,0,.27),(x,.5,.25)],.018,k_,6) for x in(.72,.88,-.76,-.92)]; O.append(limb("halo",[(.16,0,.47),(.12,0,.74),(.02,-.15,.80),(-.20,-.19,.76),(-.34,-.14,.66)],.022,k_,8)); return O
class Falcon(Racer):
    nose=.78; fly=.86
    def make(s):
        g=mat("fg","#5F6F8C",.6,sheen=.2); d=mat("fd","#35415A",.6); c=mat("fc","#FFF0D6",.7); y=mat("fy","#FFC42E",.4); O=[along(lathe("fa",[(0,-.66),(.06,-.62),(.13,-.38),(.19,-.05),(.195,.16),(.16,.36),(.12,.50),(0,.60)],g,32)),ball("fb",(.08,-.01,-.045),.175,c,28,(1.9,1,.95)),ball("fh",(.52,0,.03),.165,d,30,(1.05,1,1)),ball("fc2",(.56,-.03,-.05),.125,c,20),mesh("bk",*tube([(.66,0,.03),(.74,0,.01),(.78,0,-.06)],[.055,.038,.006],10),y)]
        s.w=[ball("fw",(-.14,q*.19,.06),.5,d,32,(1.02,.10,.34)) for q in(-1,1)]; [setattr(w,"rotation_euler",(q*.25,.06,0)) for w,q in zip(s.w,(-1,1))]; O+=s.w+[box("ft",(-.78,0,.0),(.40,.20,.035),d,.015),box("ft2",(-.95,0,.0),(.10,.20,.037),c,.01)]+[mesh("fs",*tube([(-.08+.09*i,-.168+.006*i*i,-.10),(-.05+.09*i,-.160+.006*i*i,-.15)],.012,6),mat("chd","#2A1B12",.7)) for i in range(4)]; s.f=eyes((.565,-.145,.065),.075,False); return O
    def tip(s,t,run): return .10+.03*math.sin(t*3)
    def move(s,t,run): [setattr(w,"rotation_euler",(q*(.25+.05*math.sin(t*(4+26*run))),.06,0)) for w,q in zip(s.w,(-1,1))]
class Shuttle(Racer):
    nose=.56; fly=.86; k=.95
    def make(s):
        w=mat("sw","#FFFFFF",.7,emit=.05); r=mat("sr","#F2404F",.5); V=[];F=[]; n=16
        for i in range(n):
            a=i/n*math.tau; b=.17; k=len(V); 
            for x,R_,h in((.28,.15,b*.9),(-.20,.33,b),(-.44,.42,b*.95),(-.52,.44,b*.4)): V+=[(x,R_*math.cos(a-h),R_*math.sin(a-h)),(x,R_*math.cos(a+h),R_*math.sin(a+h))]
            F+=[(k+2*j,k+2*j+1,k+2*j+3,k+2*j+2) for j in range(3)]
        s.sk=mesh("skirt",V,F,w,smooth=False); R1=ring("r1",.245,.012,mat("sth","#B9C2D0",.6),40,6); R2=ring("r2",.30,.012,mat("sth"),40,6); along(R1,.0); along(R2,-.13); s.f=eyes((.42,-.145,.045),.062)
        return [s.sk,R1,R2,along(lathe("ck",[(0,-.10),(.16,-.10),(.165,.02),(.14,.13),(.08,.20),(0,.225)],mat("cork","#FFF8EA",.6),36),.34),along(lathe("cb",[(.168,-.07),(.172,-.06),(.172,-.01),(.168,0)],r,36),.34)]
    def move(s,t,run): s.sk.rotation_euler=(t*(1+20*run),0,0)
class Jet(Racer):
    nose=1.36; fly=1.02; C="#FFFFFF"
    def make(s):
        w=mat("jw","#FFFFFF",.25,coat=.6); b=mat("jb","#2B6FD0",.3,coat=.6); g=mat("jg","#C9D3E2",.35,coat=.3); k=mat("jk","#1B2440",.2,coat=.5); O=[along(lathe("j1",[(0,-1.34),(.05,-1.30),(.13,-1.0),(.235,-.60),(.25,0),(.25,.75),(.22,1.02),(.14,1.24),(.05,1.34),(0,1.36)],w,44)),box("j2",(-.02,-.244,-.02),(1.75,.03,.055),b)]
        for q in(-1,1): O+=[flat("j3",[(.32,q*.16),(-.28,q*.16),(-.62,q*1.10),(-.42,q*1.12)][::q],-.10,.05,g),flat("j4",[(-.98,q*.06),(-1.24,q*.06),(-1.36,q*.44),(-1.22,q*.46)][::q],.08,.035,g),along(lathe("j5",[(0,-.16),(.07,-.16),(.10,.02),(.105,.15),(.085,.18),(0,.14)],b,24),.02,q*.52,-.24)]
        O+=[side("j6",[(-.92,.16),(-1.24,.16),(-1.42,.66),(-1.24,.66)],.05,b,.015)]+[ball("j7",(x,-.236,.085),.028,k,10,(1,.5,1.2)) for x in np.linspace(-.75,.80,13) if not -.12<x<.38]+[box("j8",(1.08,0,.115),(.17,.24,.07),k,.03)]; s.pa=Friend("pink",0,0,0,.19,hat=None); rg=ring("j9",.20,.028,b,36,8); rg.rotation_euler=(PI/2,0,0); rg.location=(.13,-.235,.05); return O+[rg]
    def pose(s,t,x,y,z=0.,run=0.,on=True,sq=1.,k=1.,look=None,mood=1.,rot=0.,turn=None): super().pose(t,x,y,z,run,on,sq,k); q=s.k*k; s.pa.pose(t,(x-s.nose*q+.13*q,y-.16*q,z+(s.fly+s.lift(t,run)+.05)*q),look or (.3,-.2),mood,on=on)
class Note(Racer):
    """sound: a note with rings"""
    nose=.55; fly=.55
    def make(s):
        p=mat("note","#9B6BFF",.35,coat=.6); O=[ball("n1",(-.22,0,-.02),.20,p,30,(1.15,.8,.9)),ball("n1",(.30,0,.06),.20,p,30,(1.15,.8,.9)),limb("n2",[(-.03,0,.02),(-.03,0,.78)],.045,p),limb("n2",[(.49,0,.10),(.49,0,.86)],.045,p),side("n3",[(-.075,.62),(.535,.70),(.535,.90),(-.075,.82)],.09,p,.03)]; s.rg=[ring("nr",r,.022,mat("wave","#FFE27A",.5,emit=.8),44,8) for r in(.22,.36,.50,.64)]; s.f=eyes((.30,-.15,.09),.075); return O+s.rg
    def move(s,t,run):
        for i,r in enumerate(s.rg): u=(t*4+i*.25)%1; along(r,-.60-1.25*u,0,.30); q=(.30+.50*u)/(.22+.14*i); r.scale=(q,q,1); show(r,bool(run) and u<.97)
class Bullet(Racer):
    nose=.70; fly=.72
    def make(s): c=mat("cop","#E0864A",.22,metal=.75,coat=.3); b=mat("bra","#FFC964",.25,metal=.7); s.f=eyes((.12,-.20,.06),.10); return [along(lathe("b1",[(0,-.70),(.19,-.70),(.215,-.66),(.22,-.35),(.22,.05),(.20,.25),(.14,.50),(.06,.66),(0,.70)],c,44)),along(lathe("b2",[(.222,-.50),(.232,-.48),(.232,-.40),(.222,-.38)],b,44))]
class Black(Racer):
    """the fastest jet plane"""
    nose=1.62; fly=.95
    def make(s):
        k=mat("sr1","#2C3444",.45,coat=.3); d=mat("sr2","#1A202C",.5); r=mat("sr3","#F2404F",.5); H=[(1.62,0),(1.15,.07),(.55,.16),(.05,.19),(-.42,.80),(-.70,.84),(-.82,.62),(-.92,.20),(-1.20,.07)]; P=H+[(x,-y) for x,y in H[::-1] if y>0]; O=[flat("s1",P[::-1],0,.07,k,.025),along(lathe("s2",[(0,-1.25),(.05,-1.2),(.11,-.6),(.13,.2),(.115,.8),(.06,1.35),(0,1.60)],k,32),0,0,.03),ball("s3",(.92,0,.12),.10,mat("jk","#1B2440",.2,coat=.5),20,(1.9,.8,.7))]
        for q in(-1,1): O+=[along(lathe("s4",[(0,-.62),(.10,-.62),(.145,-.35),(.15,.20),(.125,.40),(.03,.62),(0,.64)],d,30),-.28,q*.50,.02),side("s5",[(-.50,.10),(-.86,.10),(-.86,.42),(-.68,.44)],.035,k,.01,(0,q*.50,0))]; O[-1].rotation_euler=(PI/2-q*.22,0,0)
        s.fl=[along(lathe("s6",[(0,-.55),(.045,-.30),(.085,-.06),(.07,0),(0,0)],mat("fire","#FF9A3D",.5,emit=3.),18),-.90,q*.50,.02) for q in(-1,1)]; s.f=eyes((1.02,-.115,.06),.062); return O+s.fl
    def move(s,t,run): [setattr(o,"scale",(1,1,(.25+1.1*run)*(1+.18*math.sin(t*47+i)))) for i,o in enumerate(s.fl)]
class Station(Racer):
    nose=1.30; fly=1.0; k=.92
    def make(s):
        w=mat("iw","#F4F7FB",.35,coat=.4); g=mat("ig","#AEB9CC",.4,metal=.4); p=mat("ip","#2B4FB0",.25,coat=.6); y=mat("iy","#E9B04A",.35,metal=.4); O=[box("i1",(0,0,0),(2.55,.09,.09),g,.02)]
        for x in(-1.16,-.84,.84,1.16):
            for z in(-1,1): O+=[box("i2",(x,0,z*.48),(.25,.02,.78),p,.005),box("i3",(x,-.012,z*.48),(.035,.02,.80),y)]+[box("i4",(x,-.013,z*(.48+d)),(.25,.02,.012),y) for d in(-.26,0,.26)]
        O+=[along(cyl("i5",.155,1.0,w),.0,-.12,.02),along(cyl("i5",.13,.42,w),-.52,-.12,.02),cyl("i6",.125,.86,w),along(cyl("i7",.158,.05,g),.28,-.12,.02),along(cyl("i7",.158,.05,g),-.20,-.12,.02)]; O[-3].location=(.16,-.10,-.02); s.f=eyes((.04,-.27,.05),.075); return O
class Apollo(Racer):
    nose=1.0; fly=.80
    def make(s):
        w=mat("aw","#E6EBF3",.25,metal=.45,coat=.3); g=mat("ag","#AEB9CC",.35,metal=.5); d=mat("ad","#39445C",.5); O=[along(cyl("a1",.36,.86,w,44),-.22),along(lathe("a2",[(0,0),(.36,0),(.37,.03),(.345,.10),(.10,.66),(.06,.70),(0,.71)],g,44),.24),along(lathe("a3",[(0,.0),(.07,0),(.11,-.10),(.20,-.34),(.18,-.34),(.05,-.05)],d,30),-.66)]+[box("a4",(x,-.345,z),(.03,.03,.20),d) for x,z in((-.5,0),(.06,0))]
        s.cr=[Friend(n,0,0,0,.165,hat=None) for n in("orange","blue","mint")]; O+=[box("a5",(-.22,-.20,.335),(.90,.34,.06),d,.03)]; return O
    def pose(s,t,x,y,z=0.,run=0.,on=True,sq=1.,k=1.,look=None,mood=1.,rot=0.,turn=None):
        super().pose(t,x,y,z,run,on,sq,k); q=s.k*k
        for i,f in enumerate(s.cr): f.pose(t+i,(x-s.nose*q+(-.52+.30*i)*q,y-.16*q,z+(s.fly+s.lift(t,run)+.44)*q),look or ((.9,0),(.2,.2),(.9,-.2))[i],mood,on=on)
class Voyager(Racer):
    nose=.95; fly=.95
    def make(s):
        w=mat("vw","#FFFFFF",.35,coat=.4); g=mat("vg","#FFC42E",.25,metal=.7); d=mat("vd","#39445C",.5); k=mat("vk","#8C97AA",.4,metal=.4); dish=lathe("v1",[(0,.02),(.20,.05),(.42,.15),(.58,.29),(.60,.29),(.60,.27),(.43,.11),(.20,.0),(0,-.04)],w,48); dish.rotation_euler=(0,-PI/2+.0,0); dish.location=(-.10,0,0); dish.rotation_euler=(.35,-PI/2+.35,0)
        O=[dish,limb("v2",[(-.10,0,0),(-.42,-.06,.16)],.02,k,8),ball("v2b",(-.43,-.06,.165),.05,d,14),lathe("v3",[(0,-.15),(.26,-.15),(.28,-.12),(.28,.12),(.26,.15),(0,.15)],d,10)]; O[-1].location=(.22,0,0); rec=cyl("v4",.14,.03,g); rec.rotation_euler=(PI/2,0,0); rec.location=(.22,-.29,-.02); hub=cyl("v4h",.03,.04,d); hub.rotation_euler=(PI/2,0,0); hub.location=(.22,-.295,-.02)
        O+=[rec,hub,limb("v5",[(.40,0,.05),(.95,-.05,.42)],.022,k,8),limb("v6",[(.15,0,-.12),(-.05,-.10,-.62)],.022,k,8),limb("v8",[(.45,0,-.05),(.90,-.10,-.20)],.02,k,8)]+[cyl("v7",.065,.17,d) for _ in range(3)]+[box("v9",(.92,-.10,-.20),(.14,.10,.10),d,.02)]
        for i,c in enumerate([o for o in O if o.name.startswith("v7")]): c.location=(.07-.06*i-.02,-.05-.02*i,-.32-.15*i); c.rotation_euler=(.1,.38,0)
        s.f=eyes((.20,-.30,.21),.095,False); return O
    def tip(s,t,run): return .06*math.sin(t*1.1)
class Parker(Racer):
    nose=.86; fly=.86
    def make(s):
        w=mat("pw","#FFFFFF",.5); h=mat("phot","#FFB36B",.5,emit=.9); k=mat("pk","#39445C",.45,metal=.3); g=mat("pg","#C9D3E2",.35,metal=.5); b=mat("pb","#2B4FB0",.25,coat=.6); O=[along(lathe("p1",[(0,-.07),(.48,-.07),(.50,-.04),(.50,.02),(.47,.05),(0,.05)],w,48),.72),along(lathe("p2",[(0,.052),(.44,.052),(.43,.065),(0,.07)],h,48),.72),along(cyl("p3",.24,.66,k,6,.02),.02),along(cyl("p3b",.25,.05,g,6,.01),.24),along(cyl("p3b",.25,.05,g,6,.01),-.22)]
        O+=[limb("p4",[(.34,.20*math.cos(a),.20*math.sin(a)),(.64,.36*math.cos(a+.3),.36*math.sin(a+.3))],.016,g,6) for a in np.arange(6)/6*math.tau]+[limb("p4",[(.34,.20*math.cos(a+1),.20*math.sin(a+1)),(.64,.36*math.cos(a+.3),.36*math.sin(a+.3))],.016,g,6) for a in np.arange(6)/6*math.tau]
        for q in(-1,1): o=box("p5",(-.02,-.05,q*.44),(.24,.03,.40),b,.01); o.rotation_euler=(0,q*.5,0); O+=[o,limb("p6",[(.5,q*.1,q*.30),(.10,q*.30,q*.86)],.010,g,6)]
        O+=[along(lathe("p7",[(0,0),(.05,0),(.09,-.12),(0,-.12)],g,18),-.34),limb("p8",[(-.30,0,0),(-1.0,0,.03)],.014,g,6)]; s.f=eyes((.02,-.24,.03),.095); return O
class Couch:
    """the couch with Yellow and popcorn; middle of the seat at the origin; 2 wide"""
    def __init__(s,who="yellow",col="#1E8E7E"):
        c=mat("couch"+col,col,.85,sheen=.5); d=mat("couchd","#157064",.9,sheen=.4); f=mat("cfoot","#7A4A22",.5); O=[box("o1",(0,.02,.30),(1.55,.78,.26),c,.08),box("o2",(0,.40,.66),(1.62,.24,.78),c,.11),box("o3",(-.84,.02,.42),(.24,.86,.52),c,.11),box("o3",(.84,.02,.42),(.24,.86,.52),c,.11),box("o4",(-.37,-.03,.46),(.72,.66,.15),d,.07),box("o4",(.37,-.03,.46),(.72,.66,.15),d,.07)]+[box("o5",(x,y,.09),(.09,.09,.18),f,.02) for x in(-.80,.80) for y in(-.28,.36)]
        bk=[lathe("o6",[(0,0),(.115,0),(.155,.28),(.145,.28),(.10,.02)],twotone(),12)]+[ball("o7",(.10*math.cos(a)*q,.10*math.sin(a)*q,.28+.05*(1-q)),.050,mat("pop","#FFF1C4",.8,emit=.05),12) for a,q in((0,1),(1.2,1),(2.4,1),(3.6,1),(4.8,1),(.5,.4),(3.1,.4),(5.5,.5))]; s.bk=group("bucket",bk); s.fl=[ball("o8",(0,0,0),.05,mat("pop"),12) for _ in range(9)]
        s.y=Friend(who,0,0,0,.40); s.g=group("couchg",O+[s.bk]); s.all=party_all(s.g); rg=np.random.default_rng(3); s.v=np.stack([rg.uniform(-1.2,.6,9),rg.uniform(-.8,.2,9),rg.uniform(2.2,4.2,9)],1)
    def pose(s,t,x,y,z=0.,k=1.,look=(.9,0),mood=.6,on=True,sq=1.,fly=None,eat=True,turn=0.,closed=0.):
        """x: middle; fly: second at which the popcorn goes up"""
        [show(o,on) for o in s.all]; R=Matrix.Rotation(turn,3,"Z"); s.g.location=(x,y,z); s.g.rotation_euler=(0,0,turn); s.g.scale=(k/math.sqrt(sq),k/math.sqrt(sq),k*sq); e=max(0,math.sin(t*1.7))**6 if eat else 0; s.bk.location=(.36,-.22,.53+.10*e); s.bk.rotation_euler=(0,-.25*e,0)
        p=R@Vector((-.16*k,-.06*k,(.94+.02*math.sin(t*5)*e)*k*sq)); s.y.p[2]=0; s.y.r0=getattr(s.y,"r0",s.y.r)
        if abs(k-1)<1e-6: s.y.pose(t,(x+p[0],y+p[1],z+p[2]),look,mood,on=on,turn=turn,closed=closed)
        else: s.y.pose(t,(0,0,0),look,mood,on=on,closed=closed); place(s.y,Matrix.Translation(Vector((x+p[0],y+p[1],z+p[2])))@Matrix.Rotation(turn,4,"Z")@Matrix.Scale(k,4))
        for o,v in zip(s.fl,s.v):
            u=-1 if fly is None else t-fly; h=.85+v[2]*u-4.9*u*u; show(o,on and 0<u<1.2 and h>.05); o.location=(x+(.36+v[0]*u)*k,y+(-.22+v[1]*u)*k,z+h*k); o.scale=(k,k,k)
def twotone():
    """popcorn stripes: red and white around the axis"""
    if "strp" in _M: return _M["strp"]
    m=mat("strp","#FFFFFF",.6); T=m.node_tree; b=next(q for q in T.nodes if q.type=="BSDF_PRINCIPLED"); tc=T.nodes.new("ShaderNodeTexCoord"); gr=T.nodes.new("ShaderNodeTexGradient"); gr.gradient_type="RADIAL"; mu=T.nodes.new("ShaderNodeMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=9.; fr=T.nodes.new("ShaderNodeMath"); fr.operation="FRACT"; cr=T.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.interpolation="CONSTANT"; E=cr.color_ramp.elements; E[0].color=lin("#F2404F"); E[1].position=.5; E[1].color=lin("#FFFFFF")
    T.links.new(tc.outputs["Object"],gr.inputs["Vector"]); T.links.new(gr.outputs["Fac"],mu.inputs[0]); T.links.new(mu.outputs[0],fr.inputs[0]); T.links.new(fr.outputs[0],cr.inputs[0]); T.links.new(cr.outputs[0],b.inputs["Base Color"]); _M["strp"]=m; return m
ALL=dict(snail=Snail,tortoise=Tortoise,sahara=Sahara,bolt=Runner,cheetah=Cheetah,car=Car,f1=Formula,falcon=Falcon,shuttle=Shuttle,jet=Jet,sound=Note,bullet=Bullet,sr71=Black,iss=Station,apollo=Apollo,voyager=Voyager,parker=Parker)
