"""A mirror, seen through the eyes of the one who stands in front of it. What you see of yourself doesn't depend on the distance. The mirror is a real one (ray-traced); wall at y=0, we stand at y=-d and look north."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.05
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
STR=["#F2404F","#FF8A1F","#FFD338","#3FC46E","#3D8BFF","#9B5BF0"]; BZ0,BH=.62,.62; R=.95; HZ=BZ0+6*BH+R*.62; EYE=HZ+.20; TOP=HZ+2.62      # body: six stripes upwards from BZ0 (purple at the bottom), head on top
def zs(k): return BZ0+(6-k)*BH      # upper edge of stripe k (0 red … 5 purple)
CUTZ=zs(4); MT=(EYE+TOP+.10)/2; MB1=(EYE+CUTZ)/2; MB2=(EYE-.06)/2; MW=2.9; D0,D1=4.3,8.4
def build():
    global fr,body,frame_,glass,line,mark
    reset("#B9CBE6",.75,expo=.30); wl=mat("wallp","#FFFFFF",.85,"wall2",(1.,1.),spec=.15); z1=12.; 
    mesh("floor",[(-12,-26,0),(12,-26,0),(12,.1,0),(-12,.1,0)],[(0,1,2,3)],mat("oakf",rough=.5,tex="oak",rep=(1,1),spec=.35),[(0,0),(6,0),(6,6.5),(0,6.5)]); mesh("wallN",[(-12,0,0),(12,0,0),(12,0,z1),(-12,0,z1)],[(0,1,2,3)],wl,[(0,0),(4.4,0),(4.4,2.2),(0,2.2)])
    b2=mat("wallb","#7FB7C9",.9); mesh("wallS",[(12,-26,0),(-12,-26,0),(-12,-26,z1),(12,-26,z1)],[(0,1,2,3)],b2); [mesh("wallE",[(x,-26,0),(x,.1,0),(x,.1,z1),(x,-26,z1)],[(0,1,2,3)],b2) for x in(-12,12)]; mesh("ceil",[(-12,-26,z1),(12,-26,z1),(12,.1,z1),(-12,.1,z1)],[(0,1,2,3)],mat("ceil","#FFFFFF",.9)); box("skirt",(0,-.08,.25),(24,.16,.5),mat("white","#FFFFFF",.5),.04)
    area("key",(0,-9,11.6),(0,-5,0),9,1500,"#FFF0DA"); area("front",(0,-1.2,11.2),(0,-6,2.5),5,800,"#FFFFFF"); area("back",(0,-20,11),(0,-9,2),8,700,"#DCE8FF")
    glass=mesh("glass",[(-MW/2,-.06,0),(MW/2,-.06,0),(MW/2,-.06,1),(-MW/2,-.06,1)],[(0,1,2,3)],mat("mirror","#F4F8FA",.0,metal=1.,spec=1.),smooth=False); gold=mat("gold","#E2A93B",.25,metal=.7,spec=.6); frame_=[box("fr%d"%i,(0,0,0),(1,1,1),gold,0.) for i in range(4)]
    # furniture: door behind us, plant, lamp, coat rack: gives the eye something to hold on to
    dr=box("door",(-5.2,-25.8,3.6),(3.2,.3,7.2),mat("doorc","#D8643C",.6),.05); ball("knob",(-4.0,-25.5,3.4),.16,gold); box("rug",(0,-6.5,.03),(5.2,11,.06),mat("rug","#E8536B",.95,sheen=.4),.02); box("rug2",(0,-6.5,.04),(4.5,10.3,.06),mat("rug2","#FFE7C2",.95,sheen=.4),.02)
    for sx in(-1,1):
        pot=lathe("pot",[(0,0),(.55,0),(.72,1.1),(.62,1.1),(.5,.2),(0,.2)],mat("pot","#F4F0E6",.4,coat=.3),30); pot.location=(sx*3.9,-1.0,0); rg=np.random.default_rng(3+sx)
        for j in range(13): a=rg.uniform(0,math.tau); l=rg.uniform(1.6,2.9); w=rg.uniform(.5,1.1); pts=[(w*math.cos(a)*u*u,w*math.sin(a)*u*u*.7,1.0+l*u-.45*l*u*u*u) for u in np.linspace(0,1,12)]; n=len(pts); V=[];F=[]; sd=np.array([-math.sin(a),math.cos(a),0])
        for j in range(13):
            a=rg.uniform(0,math.tau); l=rg.uniform(1.7,3.0); w=rg.uniform(.45,1.0); sd=np.array([-math.sin(a),math.cos(a),0]); V=[];F=[]
            for i_,u in enumerate(np.linspace(0,1,12)): c=np.array([w*math.cos(a)*u*u,w*math.sin(a)*u*u*.7,1.0+l*u-.45*l*u**3]); h=.17*math.sin(math.pi*min(1,u*.92+.08)); V+=[c-sd*h,c+sd*h]; i_ and F.append((2*i_-2,2*i_-1,2*i_+1,2*i_))
            o=mesh("leaf",V,F,mat("leaf%d"%(j%2),("#2F9B57","#45B56A")[j%2],.55,coat=.2)); o.location=(sx*3.9,-1.0,0)
    for x,c,k in((-4.1,"#4FD1B5",48),(4.1,"#FFD338",4)): box("pf",(x,-.10,6.6),(2.0,.14,2.4),mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4),.05); box("pp",(x,-.19,6.6),(1.65,.06,2.05),mat("paper","#FBF4E4",.8),.01); mesh("ps",[(x+.55*math.cos(math.pi/4+j*math.tau/k),-.235,6.6+.55*math.sin(math.pi/4+j*math.tau/k)) for j in range(k)],[tuple(range(k))],mat("pic"+c,c,.6),smooth=False)
    # you: head with hat, striped sweater, boots
    fr=Friend("yellow",0,-D0,HZ,R,lean=0.); P_=[]
    for k,c in enumerate(STR):
        z0,z1_=zs(k+1),zs(k); f=lambda z: .62+.52*math.sin(math.pi*min(1,max(0,(z-BZ0+.25)/(6*BH+.55))))**.8; prof=[(0,z0)]+[(f(z),z) for z in np.linspace(z0,z1_,9)]+[(0,z1_)]; P_.append(lathe("st%d"%k,prof,mat("str%d"%k,c,.85,sheen=.3),48))
    for sx in(-1,1): P_+=[lathe("leg",[(0,.2),(.27,.2),(.27,BZ0+.1),(0,BZ0+.1)],mat("jeans","#2B4C8C",.9),24),ball("boot",(0,.16,.20),.36,mat("boot","#5A3523",.45,coat=.3),28,(1,1.45,.62))]; [setattr(o,"location",Vector(o.location)+Vector((sx*.42,0,0))) for o in P_[-2:]]
    for sx in(-1,1): a=mesh("arm",*tube([(sx*(.95+.35*math.sin(u*2.4)),.10+.25*u,zs(0)-.35-1.75*u) for u in np.linspace(0,1,12)],.20,12),mat("arm","#F2404F",.85,sheen=.3)); P_.append(a); P_.append(ball("hand",(sx*(.95+.35*math.sin(2.4)),.35,zs(0)-2.2),.25,mat("skinyellow"),24))
    body=group("body",P_); hide=[fr.h,fr.m]+[x for q in fr.eyes for x in q[:3]]+list(P_)
    for o in list(bpy.data.objects):
        if o in hide or o.parent in hide or (o.parent and o.parent.parent in hide): o.visible_camera=False
def dist(t):
    back,no,far,half=[Q(k) for k in("back","no","far","half")]; end=Q("total",30.); d=D0+(D1-D0)*(sm(t,no+.10,1.5)); d+=(D0-.2-D1)*sm(t,far-.3,1.6)+(D1-D0+.2)*sm(t,far+1.45,1.3)-(D1-5.55)*sm(t,half+.05,1.2)
    return d
def pose(t):
    back,no,still,far,half,tall,try_,why=[Q(k) for k in("back","no","still","far","half","tall","try_","why")]; d=dist(t); u=sm(t,half+.95,.9); mb=lerp(MB1,MB2,u); V=[(-MW/2,-.06,mb),(MW/2,-.06,mb),(MW/2,-.06,MT),(-MW/2,-.06,MT)]; move(glass,V); w=.20
    for o,(x,z,sx,sz) in zip(frame_,((0,MT+w/2,MW+2*w,w),(0,mb-w/2,MW+2*w,w),(-MW/2-w/2,(MT+mb)/2,w,MT-mb),(MW/2+w/2,(MT+mb)/2,w,MT-mb))): o.location=(x,-.09,z); o.scale=(sx,.22,sz)
    v=abs(dist(t+.05)-dist(t-.05))/.1; st=.05*abs(math.sin(d*math.pi/1.25))*min(1,v*.8); wob=.02*math.sin(t*1.1); fr.p=np.array([0,-d,HZ+st]); body.location=(0,-d,st); body.rotation_euler=(0,.05*math.sin(d*math.pi/1.25)*min(1,v*.8),0)
    fr.pose(t,None,(.15*math.sin(t*.7),-.25 if t<no else .0),1. if t<no or t>half else .1,0,(1.9,4.7,8.2,11.6,15.2,18.9,22.4),turn=math.pi); body.scale=(1,1,1)
    mz=(MT+mb)/2; eye=(0,-d,EYE+st); camera(eye,(0,0,lerp(EYE,EYE-.0,u)-.55),lerp(6.1,6.1,0)*d/6.3*1.0 if False else d*.98)
    anchor("bl",(-MW/2,-.06,mb)); anchor("br",(MW/2,-.06,mb)); anchor("tl",(-MW/2,-.06,MT)); anchor("tr",(MW/2,-.06,MT)); anchor("top",(0,-.06,MT))
if __name__=="__main__": build(); run(pose)
