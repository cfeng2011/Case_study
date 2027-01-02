"""The kitchen of x27 (16:9). Every shot file sX.py builds the cuts that it needs; act() shows one bagel: it arrives, is cut, waits, opens, leaves."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from bagel import *
TM=json.load(open(D_+"/times.json")); AT,DUR=TM["AT"],TM["DUR"]; GU=[g for g,_ in TM["GUESS"]]; SHOT={n:(a,b) for n,a,b in TM["SHOTS"]}
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
STG=np.array(scr(0,.06,2.)); K_={}
def kitchen(friends=4):
    """room, a long table, the chopping board, the whole bagel with its glowing cut lines, the friends"""
    room(wall=9.6); K_["key"],K_["fill"]=lights(2700,700,size=5); board(17.5,8.6); prism("bd",[(x*3.9,y*2.3) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.14,mat("walb",rough=.45,tex="walnut",rep=(.5,1.),coat=.2),None,.18,.06)
    for x,k,c in((-9.6,48,"#4FA8FF"),(9.6,3,"#B98CFF")): box("pf",(x,9.5,.9),(2.7,.16,2.7),mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4),.07); box("pp",(x,9.43,.9),(2.25,.08,2.25),mat("paper","#FBF4E4",.8),.01); mesh("ps",[(x+.78*math.cos(math.pi/2+j*TAU/k),9.37,.9+.78*math.sin(math.pi/2+j*TAU/k)) for j in range(k)],[tuple(range(k))],mat("pic"+c,c,.6),smooth=False)
    cr,cb,sd,S=crusts(); K_.update(mats=[cr,cb],sd=sd,S=S,glow=[mat("gl0","#FFE14A",emit=8.),mat("gl1","#FF4FA3",emit=2.6),mat("gl2","#4FC3FF",emit=2.4),mat("gl3","#6BE36B",emit=2.2),mat("gl4","#FF9A3D",emit=2.6),mat("gl5","#B98CFF",emit=2.4)])
    K_["whole"]=[bagel("whole",cr),seeds("sw",S,sd)]; K_["ln"]=[mesh(f"l{i}",*tube(pt(np.linspace(0,1,260),np.zeros(260)),.045,8),K_["glow"][0]) for i in range(6)]; G=K_["G"]=group("G",K_["whole"]+K_["ln"]); G.rotation_mode="ZYX"
    K_["fr"]=[Friend(n,x,5.9,.35,1.2,lean=l) for n,x,l in (("yellow",-3.9,.30),("pink",3.9,-.28),("mint",-6.9,.30),("purple",6.9,-.28))[:friends]]
def cutof(m,n=2,ph=0.,col=None,name=""): g=K_["glow"]; return Cut(m,n,K_["mats"],K_["S"],K_["sd"],[g[i] for i in (col or range(6))],name=name,ph=ph)
class YBlade:
    """three short blades that meet in the middle of the dough, one of them carries the handle"""
    def __init__(s):
        st=mat("blade","#E6ECF4",.30,metal=.75,spec=.6); q=1.32; L=1.62; P_=[]
        for a,l in((math.pi,q),(math.pi/3,L),(-math.pi/3,L)):
            b=box("yb",(0,0,0),(l,.045,.40),st,.01,2); b.location=(q+math.cos(a)*l/2,math.sin(a)*l/2,.2); b.rotation_euler=(0,0,a); P_.append(b)
        k=Knife(.2,.42); P_+=[o for o in k.g.children if "grip" in o.name or "rivet" in o.name or "bolster" in o.name]; [show(o,False) for o in k.g.children if o not in P_]; s.g=group("yknife",P_); s.ob=P_
    def pose(s,at,rot=(0,0,0),on=True): s.g.location=at; s.g.rotation_euler=rot; [show(o,on) for o in s.ob]
class Act:
    """one bagel: cut with m turns of a blade with n rays. AS: where on the ring the knife starts; side: handle on the far side (pi) or on the near side (0) of the first ray"""
    def __init__(s,m,n=2,ph=0.,AS=A0,side=math.pi,big=2.62,col=None,name=""):
        s.m,s.n,s.ph,s.AS,s.side,s.big=m,n,ph,AS,side,big; s.C=cutof(m,n,ph,col,name or f"a{m:.2f}{n}"); s.tools=[YBlade()] if n==3 else [Knife(2.95,.42) for _ in range(n//2)]
        for k in s.tools: k.g.scale=(.8,)*3; k.g.parent=K_["G"]
    def f(s,q): return s.m*(q-A0)+A0+s.ph
    def off(s): s.C.pose(False); [k.pose((0,0,-60),on=False) for k in s.tools]
    def knives(s,ak,ink,out):
        for j,k in enumerate(s.tools):
            if ink>0 and out<1:
                e_=Vector(er(np.array(ak))); e2=Vector(et(np.array(ak))); p=s.f(ak)+s.side+j*TAU/s.n; d=e_*math.cos(p)+Vector((0,0,math.sin(p))); X=-d; Z_=-e2; Y=Z_.cross(X); M=Matrix((X,Y,Z_)).transposed(); k.pose(tuple(e_*R+d*(r+.10+3.6*(1-ink)+4.5*out)),M.to_euler(),True)
            else: k.pose((0,0,-60),on=False)
    def o(s,t,op,dur=1.15): return pop2((t-op)/dur)
    def place(s,t,o,at,k=1.,tilt=.16,wob=(0,0,0),**kw):
        oo=min(1,max(0,o)); z=(.84*(1-oo)+s.big/s.C.size()*oo)*k; s.C.pose(True,o,tuple(at),z,(.62+tilt*oo+wob[0],wob[1],wob[2]),kw.pop("v",1.),**kw)
TIL={}
def sway(t,a=1.): return (.06*math.sin(t*1.3)*a,.06*math.sin(t*.9)*a,.10*math.sin(t*.7)*a)
def uncut(t,A,tin,k0,k1,op,at=None,fall=True,k=.84,ready=.9):
    """the whole bagel of act A until it opens at op: falls in at tin, the knife comes before k0, cuts until k1. Returns True while it is there"""
    G=K_["G"]; on=tin<=t<op; [show(o,on) for o in K_["whole"]]
    u=max(0.,min(1.,(t-k0)/max(.1,k1-k0))); u=u*u*(3-2*u)*.35+u*.65; ak=A.AS+TAU*u
    for i,o in enumerate(K_["ln"]):
        v=on and i<A.n and u>.002; show(o,v)
        if v: N=260; q=np.linspace(A.AS,max(ak,A.AS+.02),N); move(o,tube(pt(q,A.f(q)+i*TAU/A.n,r+.014),.045,8)[0])
    if on:
        at=STG if at is None else np.asarray(at,float); w=sway(t); G.location=tuple(at+np.array([0,0,.05*math.sin(t*1.7)+(drop(t,tin-.05,3.6,.40) if fall else 0.)])); G.scale=(k,)*3; G.rotation_euler=(.62+w[0],w[1],w[2])
    A.knives(ak,sm(t,k0-ready,.45) if on or t<op+.4 else 0.,sm(t,k1-.02,.30)); return on
def gaze(t,tg=None,jumps=(),mood=1.,think=(),sad=()):
    """everybody looks at tg and jumps at the given times (time, height); think: stretches in which nobody smiles"""
    b_=[1.5+3.3*i+.35*((i*7)%5) for i in range(90)]
    for i,f in enumerate(K_["fr"]):
        m=mood-sum(.7*sm(t,a,.25)*(1-sm(t,b,.25)) for a,b in think)-sum(1.7*sm(t,a,.25)*(1-sm(t,b,.25)) for a,b in sad); f.at=np.array([*f.p]); f.pose(t,None,f.see(tuple(STG) if tg is None else tg),m,sum(hop(t,T+.09*i,.38,h) for T,h in jumps),[x+.4*i for x in b_],turn=(.22,-.22,.34,-.34)[i])
def view(t,wide=13.6,y=0.,x=0.,t0=0.,push=0.,d=8.):
    """the camera; push: how much closer it gets in d seconds after t0"""
    c=T0+np.array([x,0,0])+y*UP; camera(tuple(c+21.*np.array([.02*math.sin(t*.3),-math.cos(EL),math.sin(EL)])),tuple(c),wide-push*sm(t,t0,d))
mix=lambda a,b,u:np.asarray(a,float)*(1-u)+np.asarray(b,float)*u
