"""The loose hook of a tape measure: it slides exactly as far as it is thick, so a length hooked over an edge and a length pushed against a wall both come out right. Hammered tight, one of the two is wrong."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from faces import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
EL=math.radians(33); CAM=np.array([0,-math.cos(EL),math.sin(EL)]); UP=np.array([0,math.sin(EL),math.cos(EL)]); T0=np.array([0,.2,1.75])
XZ,U,e_=-2.62,.80,.22; XR=XZ+4*U; W=1.55; H0=.98; XC=XR+.52; CW,CD,CH=2.42,1.95,2.30      # where zero is, one unit, thickness of the hook; right edge of what is measured; blade width; height of the blocks; the case
cup=lambda y: .11*(2*y/W)**2
def pop2(x): return 0. if x<=0 else 1. if x>=1 else 1-(1-x)**3*math.cos(x*4.6)
def strip(name,x0,x1,w,dz,th,m,uv=False,n=14,nx=2):
    """a curved band from x0 to x1, th thick"""
    X=np.linspace(x0,x1,nx+1); Y=np.linspace(-w/2,w/2,n+1); V=[(x,y,cup(y)+dz+k*th) for k in(1,0) for x in X for y in Y]; a=(nx+1)*(n+1); I=lambda k,i,j:k*a+i*(n+1)+j; F=[];
    for i in range(nx):
        for j in range(n): F+=[(I(0,i,j),I(0,i+1,j),I(0,i+1,j+1),I(0,i,j+1)),(I(1,i,j),I(1,i,j+1),I(1,i+1,j+1),I(1,i+1,j))]
        F+=[(I(0,i,0),I(1,i,0),I(1,i+1,0),I(0,i+1,0)),(I(0,i,n),I(0,i+1,n),I(1,i+1,n),I(1,i,n))]
    for j in range(n): F+=[(I(0,0,j),I(0,0,j+1),I(1,0,j+1),I(1,0,j)),(I(0,nx,j),I(1,nx,j),I(1,nx,j+1),I(0,nx,j+1))]
    u=[((V[i][0])/(8*U),V[i][1]/W+.5) for f in F for i in f] if uv else None; return crisp(mesh(name,V,F,m,u),30)
def bricks(x1,h=3.0,d=2.9):
    o=[]; g=np.random.default_rng(3); C=["#D0694C","#C65A40","#DB7A59"]
    for r in range(int(h/.42)):
        x=x1; w=.95 if r%2 else .50
        while x>x1-4.2: c=C[int(g.integers(3))]; o.append(box("brick",(x-w/2+.01,0,.21+.42*r),(w-.05,d,.37),mat("br"+c,c,.85,spec=.2),.045)); x-=w; w=.95
    o.append(box("mortar",(x1-2.15,0,int(h/.42)*.21),(4.2,d-.10,int(h/.42)*.42-.06),mat("mortar","#E9DFD0",.95),0)); return group("wallg",o)
def hammer(L=4.6):
    st=mat("blade","#DCE3EC",.28,metal=.8,spec=.6); w=mat("hamw",rough=.4,tex="oak",rep=(.5,1.),coat=.4); V,F=tube([(-.15,0,.78),(-1.2,0,.78),(-L*.6,0,.78),(-L,0,.78)],[.13,.14,.19,.21],16); h=mesh("hh",V,F,w); g=mesh("hg",*tube([(-L*.62,0,.78),(-L-.05,0,.78)],[.215,.235],16),mat("hamg","#F2404F",.55))
    f=lathe("hf",[(0,0),(.30,0),(.33,.04),(.33,.26),(.22,.36),(.20,.62),(.25,.68),(.25,.92),(0,.92)],st,40); V,F=tube([(0,0,.85),(.03,0,1.12),(.16,0,1.38),(.42,0,1.56)],[.24,.20,.14,.05],14); c=mesh("hc",V,F,st); c.scale=(1,1.25,1); return group("hamr",[h,g,f,c])
def build():
    global TP,HK,RV,case,face,blk,wal,bx2,ham,ghost,fr,SL,nail
    room(wall=9.6); lights(2700,700,size=5); board(10.4,8.6); st=mat("steel","#DCE2EA",.26,metal=.72,spec=.6); ye=mat("tape",rough=.38,tex="tape",spec=.45,coat=.25); dk=mat("dark","#14161C",.5)
    L=XC+.6-XZ; blade=strip("blade",e_,L,W,0.,.035,ye,True,nx=1); RV=[]; r0=((.50,-.33),(.50,.33),(.86,0.))
    plate_=strip("plate",-e_,1.06,1.22,.045,.05,st,nx=4); lip=box("lip",(-e_/2,0,-.40),(e_,W+.10,1.02),st,.035,3); SL=[]
    for x,y in r0:      # rivets sit in the blade, the slots are in the plate
        q=group("slot",[box("sl",(x-e_/2,y,cup(y)+.100),(e_,.215,.012),dk,0),*[lathe("se",[(0,0),(.1075,0),(.1075,.012),(0,.012)],dk,24) for _ in(0,1)]]); q.children[1].location=(x-e_,y,cup(y)+.094); q.children[2].location=(x,y,cup(y)+.094); SL.append(q); RV.append(ball("rv",(x,y,cup(y)+.085),.098,mat("brass","#E3A93E",.25,metal=.85),26,(1,1,.85)))
    HK=group("hook",[plate_,lip,*SL]); TP=group("tapeg",[blade,HK,*RV]); cx=XC+CW/2-XZ; c1=mat("casec","#1F7FE0",.34,coat=.5,spec=.5); c2=mat("caser","#14223F",.55)
    case=group("caseg",[box("cs",(0,0,CH/2),(CW,CD,CH),c1,.52,8),box("cr",(0,0,CH/2),(CW+.07,CD*.52,CH+.07),c2,.54,8),box("cm",(-CW/2+.10,0,.10),(.34,W+.16,.20),c2,.05),box("cb",(-CW/2+.62,0,CH+.07),(.62,.62,.24),mat("lockb","#FFC928",.4,coat=.3),.10)]); case.parent=TP; case.location=(cx,0,-.10); face=Face(1.02)
    blk=box("blk",((XZ+XR)/2,0,H0/2-.005),(XR-XZ,2.5,H0),mat("blkm","#FF7FA8",.45,coat=.25),.05); bx2=box("bx2",(XR+2.3,0,H0/2-.005),(4.6,2.5,H0),mat("bx2m","#35C08E",.45,coat=.25),.05); wal=bricks(0.); ham=hammer(); ham.scale=(1.30,)*3
    ghost=box("ghost",(0,0,0),(e_,W+.14,1.05),mat("ghostm","#FFC21E",.4,emit=1.1,alpha=.80),.03); nail=[ball("star",(0,0,0),.07,mat("spark","#FFE14A",.4,emit=5.),10) for _ in range(9)]
    fr=[Friend("yellow",-2.35,5.9,.35,1.2),Friend("green",.52,5.9,.35,1.2,lean=-.28)]
def clicks(t,T,o0=1.):
    """position of the hook after every click: 1 out, 0 in"""
    v=o0
    for i,a in enumerate(T): v+=((o0 if i%2 else 1-o0)-(1-o0 if i%2 else o0))*sm(t,a,.055)
    return v
TQ=[.12,.36,.60,.84,1.30,1.54,2.05,2.29]
def times():
    q={k:Q(k) for k in("brok","go","nope","purp","slid","thic","edge","outw","insi","wall_","inw","outs","both","hamm","now_","alwa")}; q["hit"]=[q["hamm"]+x for x in(.42,.80,1.16)]; q["think"]=[q["cd"]+x for x in(.35,.60,1.15,1.40)] if "cd" in q else [Q("cd")+x for x in(.35,.60,1.15,1.40)]; return types_(**q)
class types_:
    def __init__(s,**k): s.__dict__.update(k)
def pose(t):
    b=times(); hit=b.hit; end=Q("total",32.)
    # the hook: 1 = pulled out (inside face at zero), 0 = pushed in (outside face at zero)
    if t<b.slid-.3: o=clicks(t,TQ+b.think+[b.nope+.10,b.nope+.32,b.purp+.25,b.purp+.47])
    elif t<b.edge: o=sm(t,b.slid+.30,.60)*1.+(1-sm(t,b.slid-.3,.15))*0.
    elif t<b.wall_: o=1-sm(t,b.edge-.05,.12)+sm(t,b.outw-.02,.10)
    elif t<b.hamm: o=1-sm(t,b.inw-.02,.10)
    else: o=sm(t,b.hamm+.05,.10)
    stuck=t>=hit[0]; o=1. if stuck else o; HK.location.x=e_*(1-o)
    # blocks come and go, the tape lifts up meanwhile
    lift=.62*(1-sm(t,b.edge+.30,.28))+.75*(hump(t,b.wall_-.30,.95))+.62*(sm(t,b.hamm-.15,.35)-sm(t,b.now_+.05,.28)); k1=sm(t,b.edge-.05,.42)*(1-sm(t,b.wall_-.25,.34)); k2=sm(t,b.wall_-.05,.42)*(1-sm(t,b.hamm-.22,.34))+sm(t,b.now_-.30,.40)
    show(blk,k1>0); blk.location=((XZ+XR)/2,-7.*(1-k1)**2,H0/2-.005); show(bx2,k2>0); bx2.location.x=XR+2.3+5.5*(1-k2); [show(c,k2>0) for c in wal.children]; wal.location=(XZ-3.2*(1-k2),0,0)
    push=e_*sm(t,b.now_+.28,.10)      # stuck hook against the wall: the whole tape stands one thickness too far right
    pull=.05*hump(t,b.outw-.08,.3)-.05*hump(t,b.inw-.08,.3); hitd=-.10*sum(math.exp(-max(0,t-h)*14)*(t>=h) for h in hit); wob=.035*math.sin(t*1.8)*(lift>.3)
    TP.location=(XZ+push+pull,0,H0+lift+wob+hitd); zt=TP.location.z
    for i,r in enumerate(RV): r.scale=(1+.45*stuck,1+.45*stuck,.85-.60*stuck)
    # the face on the case
    c=(XC+CW/2+push+pull,-.16,zt+CH*.52); scare=sm(t,b.hamm-.05,.2)*(1-sm(t,b.now_+.1,.2)); sad=sm(t,b.now_+.45,.3); worry=sm(t,.1,.2)*(1-sm(t,b.nope-.02,.12)); mood=1-1.5*worry*(t<b.nope)-1.9*sad; bl=[x for x in(3.1,6.9,10.3,13.8,17.6,21.3,24.4,28.9)]
    lk=(-1.1,-.9) if t<b.nope or scare>.5 else (-.9,-.7) if t<b.both else (0.,-.5); face.pose(c,1.02,lk,mood,1. if any(abs(t-x)<.07 for x in bl) else 0.,True,-.16,oh=scare>.5)
    # a copy of the hook goes into the gap: it fits exactly
    g=b.thic; on=b.slid+.9<t<b.edge-.1; show(ghost,on); u=sm(t,g+.05,.45); ghost.location=(XZ-e_/2+e_*u,0,zt-.40+.95*math.sin(math.pi*u))
    # the hammer
    a=.50
    for i,h in enumerate(hit): a=min(a,.50*(1-sm(t,h-.15,.15)**2)+.50*sm(t,h+.03,.18) if h-.16<t<h+.22 else .50)
    on=b.hamm-.15<t<b.now_+.1; [show(q,on) for q in ham.children]; PX=5.2; hx,hz=XZ+.66,zt-hitd*.6+.20; A=a+1.2*(1-sm(t,b.hamm-.15,.3))+1.2*sm(t,hit[2]+.3,.3); ham.rotation_euler=(0,-A,0); ham.location=Vector((hx-PX,0,hz+.78))+Matrix.Rotation(-A,3,"Y")@Vector((PX,0,-.78))
    for i,q in enumerate(nail):
        h=max([x for x in hit if x<=t],default=-9); s_=t-h; ok=0<=s_<.28; show(q,ok); an=i/9*math.tau+.3; d=.35+3.4*s_; q.location=(hx+d*math.cos(an),-.1+.6*d*math.sin(an),hz+.15+1.8*s_*(1.1-3.*s_)); q.scale=(max(.05,1-s_/.28),)*3
    # the two friends
    T_=((b.nope+.05,.6),(b.both+.05,.6)); jy=lambda i:sum(hop(t,a_+.10*i,.38,h) for a_,h in T_)
    for i,q in enumerate(fr):
        m=1-.7*sm(t,b.brok,.25)*(1-sm(t,b.nope,.2))-1.6*scare-1.5*sad; q.at=np.array([*q.p]); q.pose(t,None,q.see((XZ+.6 if t<b.nope or scare>.5 else XC,0,1.4)),m,jy(i),[x+.4*i for x in(1.9,4.9,8.2,11.5,15.1,19.4,22.8,26.1,30.)],turn=(.18,-.22)[i]-.05*math.sin(t*9)*(sad>.5))
    # camera: close at the hook, far for everything
    z1=1-sm(t,b.brok-.25,.55); z2=sm(t,b.slid-.25,.45)*(1-sm(t,b.edge-.20,.45)); z3=.45*sm(t,b.hamm-.1,.4)*(1-sm(t,b.now_-.25,.4)); c_=max(z1,z2,z3); near=np.array([XZ+.42,0,zt-.05 if c_==z2 or c_==z1 else zt]); P_=T0*(1-c_)+(near+np.array([0,0,.25]))*c_; w=math.exp(math.log(8.0)*(1-c_)+math.log(3.9)*c_); camera(tuple(P_+21.*(CAM+np.array([.02*math.sin(t*.3),0,0]))),tuple(P_),w)
    yf=-(W+.10)/2
    for k,p in dict(zin=(XZ,yf,zt-.55),zout=(XZ,yf,zt-.55),l0=(TP.location.x-e_+HK.location.x,yf,zt+.14),l1=(TP.location.x+HK.location.x,yf,zt+.14),b1=(TP.location.x+e_,yf,zt+.14),lb0=(TP.location.x-e_+HK.location.x,yf,zt-.91),lb1=(TP.location.x+HK.location.x,yf,zt-.91),zero=(XZ,-1.25,H0),four=(XR,-1.25,H0),mz=(XZ,-1.26,.48),mf=(XR,-1.26,.48),uz=(XZ,-1.26,H0+.02),uf=(XR,-1.26,H0+.02),zt_=(XZ,0,H0+.2),ft_=(XR,0,H0+.2)).items(): anchor(k,p)
def hump(t,a,d): u=(t-a)/d; return math.sin(math.pi*u)**2 if 0<u<1 else 0.
if __name__=="__main__": build(); run(pose)
