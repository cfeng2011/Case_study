"""A cat on the middle step of a ladder that slips: the cat moves on a quarter of a circle around the corner, because the middle of the ladder is always half a ladder away from it. Higher up it is a quarter of an ellipse. Corner of wall and floor = origin, ladder in the plane y=0."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import importlib.util as iu
from pets import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
q_=iu.spec_from_file_location("s198scene",D_+"/../s198/scene.py"); m_=iu.module_from_spec(q_); q_.loader.exec_module(m_); bricks=m_.bricks
L=5.55; F0=math.radians(13.); F1=math.radians(87.5); HW=.56; ZL=.10      # length of the ladder, steep, flat, half its width, thickness under it
C_=dict(A="#FF3B4E",B="#FFFFFF",C="#FFC21F",E="#C6FF4A")
def on(k,f): return np.array([(1-k)*L*math.sin(f),0,k*L*math.cos(f)+ZL])      # the point k (0 foot, 1 top) of the ladder at the angle f from the wall
S0,E0=on(.5,F0),on(.5,F1)
def curve(w,n=60):
    """the three answers: A bends towards the corner, B straight, C away from it"""
    u=np.linspace(0,1,n)[:,None]
    if w=="C": return np.array([on(.5,lerp(F0,F1,x)) for x in u[:,0]])
    c=(S0+E0)/2 if w=="B" else np.array([.30,0,.42]); return S0*(1-u)**2+2*c*u*(1-u)+E0*u*u
def build():
    global lad,step,catg,cats,mouse_,ln,pth,rad,G,fr,dots,DK
    reset("#9CD2FF",.80,expo=.16); sun("sun",(.42,.75,-.95),3.0,6,"#FFF1D8"); area("fill",(9,-14,9),(2.5,0,2.5),9,700,"#D5E2FF")
    mesh("floor",[(-30,-14,0),(40,-14,0),(40,2.0,0),(-30,2.0,0)],[(0,1,2,3)],mat("flo",rough=.42,tex="oak",rep=(.35,1.),spec=.35,coat=.2),[(-30*.2,-14*.2),(40*.2,-14*.2),(40*.2,2*.2),(-30*.2,2*.2)]); box("bw",(5,2.1,9),(70,.2,18),mat("bwall","#3E78F0",.9,spec=.1),0,uvs=.13); area("wl",(4.5,-7,7.5),(4.,2.,2.8),6,900,"#FFFFFF"); pd=mat("dot","#5A8CF7",.9); [ball("pdot",(-1.5+i*1.15+(j%2)*.575,1.985,.95+j*.95),.085,pd,10,(1,.06,1)) for i in range(11) for j in range(14)]; box("sk",(5,1.95,.22),(70,.16,.44),mat("white","#F4EEE2",.5),.05)
    w=bricks(3.2,13.8,3.2); w.location=(-3.2,.45,0)
    y=mat("ladm","#F6F1E4",.45,coat=.3); r=mat("ladr","#F6F1E4",.45,coat=.3); o=[]
    for s in(-1,1): o+=[box("rail",(s*HW,0,L/2),(.13,.20,L),y,.04,3)]+[box("ft",(s*HW,0,.06),(.19,.28,.18),mat("rubber","#2A2F3E",.7),.05,3)]
    for i in range(1,10):
        if i!=5: o.append(mesh("rg",*tube([(-HW,0,L*i/10),(0,0,L*i/10),(HW,0,L*i/10)],.062,12),r))
    lad=group("lad",o); step=box("step",(0,0,0),(.62,2*HW-.13,.085),mat("stepm","#F2404F",.4,coat=.4),.03,3)      # the red step stays level
    cats=[put(bpy.data.objects.new("cat",cat(FUR[0],h))) for h in(False,True)]; catg=group("catg",cats); catg.scale=(1.55,)*3
    mouse_=put(bpy.data.objects.new("mouse",mouse("#F3F0EA",False))); mouse_.scale=(1.9,)*3
    ln={k:mesh("ln"+k,*tube(curve(k),.050,10),mat("ln"+k,C_[k],.4,emit=1.6)) for k in "ABC"}
    pth=[mesh("pth%d"%i,*tube(np.zeros((90,3))+np.linspace(0,1,90)[:,None],.085,10),mat("pth%d"%i,c,.4,emit=(1.7,1.5)[i])) for i,c in enumerate((C_["C"],C_["E"]))]
    g=mat("glowy","#FF4FA3",.4,emit=1.3); rad=[mesh("rad%d"%i,*tube([(0,0,0),(0,0,.5),(0,0,1)],.062,10),g) for i in range(3)]; dots=[ball("dt",(0,0,-50),.15,g,20) for _ in range(4)]
    G=[]
def ang(t,a,d,p=1.75): u=max(0.,min(1.,(t-a)/d)); return F0+(F1-F0)*(u**p if u<1 else 1.)      # the ladder gets faster and faster
def pose(t):
    go,quarter,look,corner,however,always,half,higher,then,ell=[Q(k) for k in("go","quarter","look","corner","however","always","half","higher","then","ell")]; end=Q("total",25.)
    a1=go-.20; d1=1.35; up1=look-.30; a2=however-.05; d2=max(2.2,half+.55-a2); up2=higher-.75; a3=then-.15; d3=max(1.2,ell+.15-a3)
    if t<up1: f=ang(t,a1,d1)
    elif t<up2: f=lerp(F1,F0,sm(t,up1,.75)); f=f if t<a2 else ang(t,a2,d2,1.25)
    else: f=lerp(F1,F0,sm(t,up2,.70)); f=f if t<a3 else ang(t,a3,d3)
    f+=math.radians(5.5)*(sm(t,.10,.22)-sm(t,.50,.30))+math.radians(1.)*math.sin(t*26)*sm(t,.32,.05)*(1-sm(t,.60,.3))      # at the start the mouse tugs at it
    k=.5+.30*sm(t,higher-.05,.45); top,foot,mid=on(1,f),on(0,f),on(.5,f); seat=on(k,f)
    lad.location=tuple(foot); lad.rotation_euler=(0,-f,math.pi/2) if False else (0,0,0); d=(top-foot)/L; X=Vector((0,1,0)); Z=Vector(d); lad.matrix_basis=Matrix.Translation(Vector(foot))@Matrix((X,Z.cross(X),Z)).transposed().to_4x4(); step.location=tuple(seat); step.rotation_euler=(0,0,0)
    hp=.55*4*max(0,min(1,(t-higher+.05)/.45))*(1-max(0,min(1,(t-higher+.05)/.45))); v=lambda a,d:sm(t,a,.2)*(1-sm(t,a+d,.25)); fast=v(a1+.2,d1-.3)+v(a3+.2,d3-.3); land=hop(t,a1+d1,.34,.34)+hop(t,a3+d3,.34,.34)
    catg.location=(seat[0],0,seat[2]+.05+hp+land); catg.rotation_euler=(0,.10*math.sin(t*23)*min(1,fast),.42+.10*math.sin(t*.9)); hy=t>a1+d1+.10 and t<up1+.2 or t>a3+d3+.1 or half<t<up2; show(cats[0],not hy); show(cats[1],hy); q=1-.10*max(0,1-abs(t-a1-d1-.36)/.10); catg.scale=(1.55,1.55,1.55*q)
    tug=abs(math.sin(t*15))*.10*(1 if .1<t<.6 or a1-.5<t<a1+d1 or a2<t<a2+d2 or a3-.3<t<a3+d3 else .25); mouse_.location=(foot[0]+.62+.05*math.sin(t*15)*(t<.7),-.30,tug); mouse_.rotation_euler=(0,0,-1.15+.06*math.sin(t*3))
    which=Q("which"); [show(ln[x],False) for x in ln]
    for i,x in enumerate("ABC"):
        a=sm(t,which+.10+.28*i,.45); b=1-sm(t,a1+d1+.10+.1*i,.25) if x!="C" else float(t<a1+.02); o=a>.01 and b>.01; show(ln[x],o)
        if o: P=curve(x); n=max(2,int(a*59)); j=np.minimum(np.arange(60),n); move(ln[x],tube(P[j]+np.outer(np.arange(60)*1e-5,[1,0,0]),.050*max(b,.02),10)[0])
    def line(o,kk,t0,f_,wd=.085):
        ok=t>t0; show(o,ok)
        if ok: a=np.linspace(F0,max(f_,F0+.01),90); P=np.array([on(kk,x) for x in a]); P[:,1]=-.02; move(o,tube(P,wd,10)[0])
    fm=f if a1<t<a1+d1 else F1 if t>=a1+d1 else F0; line(pth[0],.5,a1,fm); show(pth[1],False)
    if t>a3: line(pth[1],.8,a3,f if t<a3+d3 else F1)
    # three equal lines: corner, top, foot to the middle
    r=sm(t,corner-.05,.35)*(1-sm(t,higher-.35,.25)); O=np.array([0,0,ZL]); yy=np.array([0,-HW-.16,0])
    for o,p in zip(rad,(O,top,foot)):
        show(o,r>.01)
        if r>.01: p=np.array(p)+yy; m=mid+yy; move(o,tube([tuple(m+(p-m)*r*x) for x in(0,.5,1)],.062,10)[0])
    for o,p in zip(dots,(O,top,foot,mid)): show(o,r>.01); o.location=tuple(np.array(p)+yy); o.scale=(max(r,.01),)*3
    el=math.radians(8.); az=math.radians(13.+1.5*math.sin(t*.3)); z_=sm(t,a1-.15,1.15); T=np.array([lerp(1.72,2.62,z_),0,lerp(2.62,2.30,z_)]); D=26.; camera(tuple(T+D*np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(T),lerp(6.1-.35*sm(t,0,3.),7.75,z_))
    for x,u in(("A",.50),("B",.50),("C",.50)): anchor(x,tuple(curve(x)[int(u*59)]))
    anchor("hc",tuple((O+mid)/2+yy)); anchor("ht",tuple((top+mid)/2+yy)); anchor("hf",tuple((foot+mid)/2+yy)); anchor("mid",tuple(mid+yy)); anchor("O",tuple(O+yy)); anchor("seat",tuple(seat)); anchor("arc",tuple(on(.5,math.radians(45)))); anchor("arce",tuple(on(.8,math.radians(45)))); anchor("f",(f,0,0))
if __name__=="__main__": build(); run(pose)
