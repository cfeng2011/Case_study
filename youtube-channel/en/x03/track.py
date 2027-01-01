"""The road of x03: 10 units long in every race, start line at x=0, racers run to the right, one lane each. Times come from times.json."""
import sys,os,json; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from racers import *
sys.path.insert(0,D)      # x03 before x02: both have a words.py
from words import DIST
W_=json.load(open(D+"/times.json")); GO,AT,DUR=W_["GO"],W_["AT"],W_["DUR"]; SH={n:(a,b) for n,a,b in W_["SHOTS"]}; GAP=1.5; END=lambda k: AT[k]+DUR[k]; HERE=lambda t: next((a for a,b in SH.values() if a<=t+1e-3<b),0.)
BAR=dict(snail="#E2703A",tortoise="#5FA24A",sahara="#C4CCD9",pink="#FF8FB4",bolt="#7ED957",cat="#F7A04A",cheetah="#FFC94A",car="#F2404F",f1="#FF7A2B",falcon="#5A78B0",shuttle="#FFFFFF",jet="#6CC6FF",sound="#9B6BFF",bullet="#E0864A",sr71="#2C3A5A",moon="#D5DCE6",iss="#3F6FD0",apollo="#E8EDF5",voyager="#FFD23A",parker="#FF7A2B",couch="#22B29C")
def stripe(key,y,z,w=.17): c=BAR[key]; o=mesh("bar",[(0,y-w,0),(1,y-w,0),(1,y+w,0),(0,y+w,0)],[(0,1,2,3)],mat("bar"+c,c,.6,emit=.35),smooth=False); o.location.z=z; return o      # a colored strip from the start line to where the racer is
def grow(o,x): show(o,x>.004); o.scale.x=max(.001,x)
def sky(col="#9CD2FF",ground="#8CCB6B",hills=True,clouds=True,amb=.85,key=(.35,.75,-.95),power=3.6,warm="#FFF1D8"):
    reset(col,amb,expo=.12); sun("sun",key,power,5,warm); area("fill",(-4,-16,8),(4,0,1),10,700,"#DCEBFF"); mesh("gr",[(-260,-60,-.03),(260,-60,-.03),(260,420,-.03),(-260,420,-.03)],[(0,1,2,3)],mat("gr",ground,.95,spec=.1)); rg=np.random.default_rng(4)
    if hills:
        for i in range(17): r=rg.uniform(16,27); ball("hill",(-120+i*15+rg.uniform(-4,4),rg.uniform(92,125),-r*.55),r,mat("hill%d"%(i%3),("#7CC25E","#69B352","#8CCB6B")[i%3],.95),36,(1.5,1,.9))
    if clouds:
        cl=mat("cloud","#FFFFFF",1.,emit=.45)
        for i in range(13): x,y,z=-110+i*18+rg.uniform(-5,5),150,rg.uniform(32,62); [ball("cl",(x+dx*2.4,y,z+dz*2.4),r*2.4,cl,20,(1.25,.6,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4),(.8,.9,1.4))]
def road(col="#566077",line="#FFFFFF",lanes=5,edge="#DCE3EE",lane=True,x0=-5.2,x1=14.5,front=-.85):
    """front: the y where it begins; lanes at y=0, 1.5, 3 …"""
    y1=GAP*(lanes-1)+.85; mesh("road",[(x0,front,0),(x1,front,0),(x1,y1,0),(x0,y1,0)],[(0,1,2,3)],mat("road"+col,col,.85,spec=.2)); V=[];F=[]; E=[];G=[]
    def q(V,F,a,b,c,d,z): k=len(V); V+=[(a,c,z),(b,c,z),(b,d,z),(a,d,z)]; F.append((k,k+1,k+2,k+3))
    for i in range(1,11): q(V,F,i-.022,i+.022,front,y1,.006)
    if lane:
        for j in range(lanes-1):
            for x in np.arange(x0,x1,1.0): q(V,F,x+.25,x+.75,GAP*(j+.5)-.02,GAP*(j+.5)+.02,.005)
    mesh("lines",V,F,mat("line"+line,line,.7,emit=.15),smooth=False); n=int(round((y1-front)/.2)); s_=(y1-front)/n; A=[];a=[];B=[];b=[]
    for i in range(2):
        for j in range(n): (q(A,a,-.4+.2*i,-.2+.2*i,front+s_*j,front+s_*(j+1),.008) if (i+j)%2 else q(B,b,-.4+.2*i,-.2+.2*i,front+s_*j,front+s_*(j+1),.008))
    mesh("st1",A,a,mat("chk1","#FFFFFF",.6,emit=.15),smooth=False); mesh("st2",B,b,mat("chk2","#141B2C",.6),smooth=False)
    if edge: q(E,G,x0,x1,front-.10,front,.03); q(E,G,x0,x1,y1,y1+.10,.03); mesh("edge",E,G,mat("edge"+edge,edge,.7),smooth=False)
def trees(L,seed=3):
    rg=np.random.default_rng(seed); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]; trunk=mat("trunk","#7A5236",.85)
    for x,y,s in L: t=group("tree",[lathe("tr",[(0,0),(.20,0),(.15,1.5),(0,1.5)],trunk,10)]+[ball("lv",(dx,dy,dz),r,leaf[int(rg.integers(3))],20) for dx,dy,dz,r in((0,0,2.2,1.05),(.6,.1,1.8,.75),(-.6,-.1,1.85,.78))]); t.location=(x,y,0); t.scale=(s,s,s)
class Pink(Racer):
    nose=.42
    def __init__(s,who="pink"): s.fr=Friend(who,0,0,0,.42); s.g=None
    def pose(s,t,x,y,z=0.,run=0.,on=True,sq=1.,k=1.,look=None,mood=1.,rot=0.,turn=None): s.fr.p[2]=0; s.fr.pose(t,(x-s.nose*k,y,z+.44*k+abs(math.sin(t*6.28))*.16*run),look or (.8,-.1),mood,on=on)
class CatR(Racer):
    nose=.30; kk=.46
    def __init__(s): s.c=Cat()
    def pose(s,t,x,y,z=0.,run=0.,on=True,sq=1.,k=1.,look=None,mood=1.,rot=0.,turn=None): s.c.pose(t,(x-s.nose*k,y,z),s.kk*k,(.45 if run else 0.) if turn is None else turn,look or (.3,0),on=on); s.c.g.rotation_euler[1]=-.22*run
class MoonR(Racer):
    nose=.55
    def __init__(s,tex="moonx",R=.55): s.p=Planet(tex,rough=.8,coat=0.); s.R=R; s.nose=R
    def pose(s,t,x,y,z=0.,run=0.,on=True,sq=1.,k=1.,look=None,mood=1.,rot=0.,turn=None): s.p.pose(t,(x-s.R*k,y,z+s.R*k*1.12+.03*math.sin(t*2)),s.R*k,-1.2-x*1.2,.1,look or (.9,.0),mood,on=on,sq=sq)
def new(key): return {"pink":Pink,"cat":CatR,"moon":MoonR}.get(key,ALL.get(key))()
class Run:
    """one racer of a race: comes in at second tin, runs for one second, stays where it gets"""
    def __init__(s,key,lane,D,tin,k=1.,cheer=.28,off=None,floor=0.): s.key=key; s.o=new(key); s.x1=DIST[key]/D*10; s.go=GO[key]; s.tin=tin; s.y=lane*GAP; s.k=k; s.ch=cheer; s.off=off; s.z=0.; s.x=0.; s.fl=floor; s.bar=stripe(key,s.y,floor+.012)
    def pose(s,t,mood=None,look=None,k=1.):
        u=max(0.,min(1.,t-s.go)); s.x=u*s.x1; run=1. if 0<t-s.go<1 else 0.; on=t>=s.tin and (s.off is None or t<s.off); a=max(.02,back((t-s.tin)/.35)); v=t-s.go-1; w=s.go-t; sq=1.; rot=0.
        if 0<w<.45: sq=1-.13*sm(t,s.go-.45,.3)
        if 0<v<1.2: sq=1-.20*math.exp(-7*v)*math.cos(20*v); rot=.16*math.exp(-6*v)*math.cos(15*v)
        z=hop(t,s.tin,.36,.4)+(hop(t,s.go+1.30,.34,s.ch)+hop(t,s.go+1.70,.30,s.ch*.7)); s.z=z; grow(s.bar,s.x if on else 0.); s.o.pose(t,s.x,s.y,z+s.fl,run,on,sq,s.k*a*k,look=look,**({} if mood is None else dict(mood=mood)),rot=rot); anchor("r_"+s.key,(s.x-s.o.nose*.5*s.k,s.y,s.fl+z+1.45*s.k)); anchor("m_"+s.key,(s.x,s.y,0)); anchor("n_"+s.key,(s.x-s.o.nose*(1.7 if s.o.nose>.9 else 2.)*s.k,s.y,s.fl+1.25*s.k)); return s.x
def cam(t,C):
    """C: (second, target or function of the second, width, elevation, azimuth, how fast it moves in); hard cuts; the first one starts with the scene"""
    c=[q for q in C if q[0]<=t+1e-6]; t0,to,w,el,az,dr=(c or C[:1])[-1]; t0=max(t0,HERE(t)); to=to(t) if callable(to) else to; w*=math.exp(-dr*(t-t0)); d=w*(1.55 if w<10 else 1.9); e,a=math.radians(el),math.radians(az); shoot((to[0]+d*math.cos(e)*math.sin(a),to[1]-d*math.cos(e)*math.cos(a),to[2]+d*math.sin(e)),to,w,.05,900); return len(c)
WIDE_=((3.5,1.9,.60),16.4,23,5,.004)
def solo(run,name,res,wide=WIDE_,near=5.0,far=5.7,back_=None,pre=.28,el=7,up=.62):
    """three pictures for one racer: at the start line, the whole road, at its mark"""
    C=[(AT[name]-pre,(-.15,run.y,up+run.fl),near,el,10,.012),(run.go-.32,*wide),(run.go+1.28,(run.x1-run.o.nose*.5,run.y,up-.16+run.fl),far,el+2,-8,.012)]
    if back_: C.append((back_,*wide))
    return C
def marks(D):
    for i in range(0,11): anchor("x%d"%i,(i,-.95,0))
