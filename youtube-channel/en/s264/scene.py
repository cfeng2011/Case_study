"""A full pen that does not write: it wrote on a wall, the ink sank away from the ball and a bubble of air sits there now. Cut open: tip, ball, ink, bubble. At the end a space pen: gas pushes the ink up to the tip."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.34
from places import *
from faces import Face
from space import Astro
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["ful","won","wal","wha","cd","go","a_","tin","dwn","tup","snk","bal","noa","spc","gas_","ups","total"]
ful,won,wal,wha,cd,go,a_,tin,dwn,tup,snk,bal,noa,spc,gas_,ups,total=[Q(k,1e6) for k in E_]
rad=math.radians; TAU=math.tau; X2,X3,X4,X5,X6=400.,800.,1200.,1600.,2000.; W1,W2,C3,C4,C5=wal-.14,wha-.14,a_-.12,dwn-.14,spc-.14
bk=[2.3,4.9,7.3,10.6,13.5,16.2,19.0,21.9,24.4]; cl=lambda t,d=0.: 1. if any(abs(t-x-d)<.07 for x in bk) else 0.
def hmp(t,a,d): u=(t-a)/d; return math.sin(math.pi*u) if 0<u<1 else 0.
def frame(p,d,front,k=1.):
    """matrix that puts something built along +z (tip at the origin) at p: +z goes along d, the side that looked to -y looks along front"""
    Z=Vector(d).normalized(); f=Vector(front); f=(f-Z*f.dot(Z)).normalized(); Y=-f; X=Y.cross(Z); return Matrix.Translation(Vector(p))@Matrix((X,Y,Z)).transposed().to_4x4()@Matrix.Scale(k,4)
def put_face(f,M): 
    for o in [e for g in f.e for e in g[:3]]+[f.m,f.o]: o.matrix_basis=M@o.matrix_basis
class Pen:
    """a clear pen, full of ink; tip at the origin, 7.35 long, a face on its body"""
    def __init__(s,ink=1.):
        bl=mat("inkm","#1F4FE6",.22,coat=.7,emit=.16); ye=mat("plast","#FFC928",.30,coat=.7,spec=.5); gl=mat("clear","#DDEBFF",.5,spec=.05,alpha=.10)
        o=[lathe("cone",[(.16,.36),(.24,.36),(.52,1.0),(.93,1.95),(.95,2.12),(.80,2.12),(.16,.50)],ye,56),lathe("tp",[(0,.9),(.20,.9),(.17,.34),(.10,.16),(0,.16)],mat("brass","#E3A93E",.25,metal=.85),28),ball("tb",(0,0,.10),.095,mat("ste","#E3E9F4",.2,metal=.7,coat=.4),20),lathe("ink",[(0,2.0),(.74,2.0),(.74,6.28),(.70,6.36),(0,6.36)],bl,56),lathe("brl",[(.92,2.1),(.92,6.95)],gl,56),lathe("plug",[(0,6.90),(.96,6.90),(.99,6.97),(.99,7.22),(.90,7.34),(0,7.38)],ye,56)]
        for z in(2.14,6.92): r=ring("rg",.93,.035,mat("rgm","#FFFFFF",.3,coat=.5),56,10); r.location.z=z; o.append(r)
        s.g=group("pen",o); s.f=Face(1.)
    def pose(s,M,look=(0,0),mood=1.,closed=0.,on=True,oh=False,flip=False):
        s.g.matrix_basis=M; [show(o,on) for o in s.g.children]; s.f.pose((0,-.90+.76,0),.92,look,mood,closed,on,-.05,oh=oh); put_face(s.f,M@Matrix.Translation((0,0,4.55))@(Matrix.Rotation(math.pi,4,"Y") if flip else Matrix.Identity(4)))
PD=(-2.15,-2.5); DD=(.62,.78,.0)
# ---- the tip cut open: ball r .44 at z .44, channel r .47, above it the ink chamber
CH=[(.47,.42),(.47,3.0),(.62,3.35),(1.42,4.5),(1.50,4.8),(1.50,12.)]
def rch(z): return np.interp(z,[q[1] for q in CH],[q[0] for q in CH])
def cutlathe(name,poly,m,mc,n=36):
    """back half of a turned body with the closed outline poly (r,z), its two cut faces in their own color"""
    a=np.linspace(0,math.pi,n+1); V=[(r*math.cos(u),r*math.sin(u),z) for r,z in poly for u in a]; k=n+1; N=len(poly); F=[(i*k+j,i*k+j+1,((i+1)%N)*k+j+1,((i+1)%N)*k+j) for i in range(N) for j in range(n)]; o=crisp(mesh(name,V,F,m),30); q=[]
    for d in(-1,1): f=slab(name+"c",[(d*r,z) for r,z in (poly if d>0 else poly[::-1])],.05,mc); f.location.y=.02; q.append(f)
    return [o]+q
def inkprof(z0,z1,n=46):
    """outline of the ink between z0 and z1: follows the channel, both ends round"""
    u=np.linspace(0,1,n); u=u*u*(3-2*u)*.5+u*.5; z=z0+(z1-z0)*u; r=rch(z)*.955; d0=np.clip((z-z0)/.34,0,1); d1=np.clip((z1-z)/.30,0,1); return r*np.sqrt(np.clip(1-(1-d0)**2,0,1))*np.sqrt(np.clip(1-(1-d1)**2,0,1)),z
def turnv(r,z,n=48): a=np.arange(n)/n*TAU; return np.stack([(r[:,None]*np.cos(a)).ravel(),(r[:,None]*np.sin(a)).ravel(),np.repeat(z,n)],1)
class Cut:
    """the big tip: cut(M) places it; ink(z0,z1) fills it"""
    def __init__(s,body="#FFC928",inner="#FFE58C",face_="#FFD95C",space=False):
        b=mat("plast" if body=="#FFC928" else "pl"+body,body,.30,coat=.7,spec=.5); br=mat("brass"); bi=mat("brin","#B98327",.5,metal=.3); bc=mat("brcut","#F0BE5A",.45); i_=mat("pin"+inner,inner,.6); c=mat("pct"+face_,face_,.5); st=mat("ste2","#D9E1EE",.22,metal=.55,coat=.5); H=12.
        tip=[(.47,.42),(.47,3.0),(.62,3.35),(1.05,3.35),(.98,2.6),(.80,1.15),(.60,.30),(.50,.16),(.43,.20)]; con=[(.62,3.35),(1.42,4.5),(1.50,4.8),(1.50,H),(1.86,H),(1.86,4.9),(1.05,3.35)]
        s.o=cutlathe("tipc",tip,br,bc)+cutlathe("conc",con,b,c); s.ball_=ball("bb",(0,0,.44),.435,st,48); s.sp=[ball("sp",(0,0,0),.075,mat("spm","#7F8DA6",.5),14) for _ in range(5)]; s.o+=[s.ball_]+s.sp; r,z=inkprof(1.,8.); s.ik=mesh("inkp",turnv(r,z),[(i*48+q,i*48+(q+1)%48,(i+1)*48+(q+1)%48,(i+1)*48+q) for i in range(len(r)-1) for q in range(48)],mat("inkm")); s.o.append(s.ik); s.g=group("cutg",s.o)
    def pose(s,M,z0,z1,spin=0.,on=True):
        s.g.matrix_basis=M; [show(o,on) for o in s.o]
        if not on: return
        move(s.ik,turnv(*inkprof(z0,z1)))
        for i,o in enumerate(s.sp): a=spin+i*TAU/5; e_=(.25,-.3,.05,.35,-.15)[i]; v=Vector((math.cos(a)*math.cos(e_),-abs(math.sin(a))*.0+math.sin(a)*math.cos(e_),math.sin(e_))); o.location=Vector((0,0,.44))+Matrix.Rotation(.0,3,"X")@Vector((v.x,-abs(v.y) if False else v.y,v.z))*.40
def build():
    global pen,fr,dent,blue0,wl,pen2,chalk,fr3,mag,cut,bub,bf,lnA,cut4,bub4,bf4,airs,lnW,cut5,fl5,gasb,ln5,face5,fr5
    reset("#DDF3FF",.70,expo=.10)
    for X in(0,X2,X3,X4,X6): area("k%d"%X,(X-8,-13,14),(X,0,2),6,2600,"#FFF0DA"); area("f%d"%X,(X+10,-12,7),(X,0,2),9,1000,"#D5E2FF")
    area("k5",(X5-8,-13,10),(X5,0,0),6,2300,"#FFF0DA"); area("f5",(X5+10,-12,-3),(X5,0,0),9,1100,"#8FB6FF")
    def wall(X,c,d,y=7.,z0=-8): box("wall",(X,y,9),(60,.4,60),mat("wl"+c,c,.9),0); [ball("dt",(X+x*2.1+(1.05 if j%2 else 0),y-.22,z0+j*1.8),.11,mat("dt"+d,d,.9,emit=.1),12,(1,.3,1)) for j in range(15) for x in range(-4,5)]
    wall(0,"#FF8A5C","#FFB79A"); wall(X3,"#8F7BFF","#B9ACFF"); wall(X4,"#35C9A5","#8FE8D2")
    # ---- 1: the sheet on the table, lines that stay white
    def sheet(X,m="pap"): box("pap",(X,-6,-.25),(60,26,.5),mat("pap","#FFFFFF",.85),0); [box("ru",(X,y,.006),(60,.035,.012),mat("ru","#BBD0F2",.9),0) for y in(-4.8,-3.2,-1.6,0,1.6,3.2,4.8)]
    sheet(0); pen=Pen(); fr=[Friend("mint",-3.05,-.1,.95,.95,hat=None),Friend("pink",3.05,-.1,.95,.95,hat=None)]; dent=mesh("dent",*tube(scrib(0.),.06,8),mat("dentm","#C3CBDA",.9)); u=np.linspace(0,1,60); blue0=mesh("old",*tube(np.stack([-7.2+2.6*u,-1.55+.34*np.sin(u*21),0*u+.03],1),.085,8),mat("inkl","#1F4FE6",.45))
    # ---- 1b: where the pen was found
    box("nfl",(X6,4,-.25),(60,60,.5),mat("nfl","#3A4C96",.9),0); H_=[(.12,-.10),(.34,.34),(.62,1.0),(1.10,1.95),(1.14,7.30),(1.0,7.55)]; H_=np.array([(r+.62,z) for r,z in H_]+[(.8,8.05),(-.8,8.05)]+[(-(r+.62),z) for r,z in H_[::-1]]+[(-.35,-.75),(.35,-.75)]); q=np.concatenate([H_,H_[:1]]); ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; w_=np.linspace(0,ds[-1],170,endpoint=False); q=np.stack([np.interp(w_,ds,q[:,i]) for i in(0,1)],1)
    for _ in range(9): q=(q+np.roll(q,1,0)+np.roll(q,-1,0))/3
    M=frame((X6+PD[0]+.05,PD[1]-.02,0),DD,(0,0,1.)); chalk=mesh("chk",*tube([tuple(M@Vector((a,0,b))+Vector((0,0,.02))) for i,(a,b) in enumerate(q)],.085,8,True),mat("chkm","#FFFFFF",.95,emit=.25)); hr=mat("magh","#F2404F",.3,coat=.6); mag=group("mag",[hoop("mgr",.52,.085,mat("magr","#FFD23C",.3,coat=.6,emit=.1),48,12),mesh("mgh",*tube([(.40,0,-.42),(.62,0,-.66),(1.18,0,-1.26)],np.array([.085,.12,.13]),12),hr)])
    # ---- 2: the list on the wall
    box("w2",(X2,3.6,9),(60,.4,60),mat("wl2","#FFD76A",.9),0); box("cal",(X2-.35,3.34,4.55),(7.0,.10,8.6),mat("pap"),.04); box("calh",(X2-.35,3.27,8.30),(7.0,.10,1.1),mat("calr","#F2404F",.5),.04); [ball("pinb",(X2-.35+d*2.9,3.14,8.38),.17,mat("pinw","#FFFFFF",.3,coat=.5),20) for d in(-1,1)]; [box("ruw",(X2-.35,3.28,z),(6.3,.02,.035),mat("ru"),0) for z in(6.6,5.1,3.6,2.1,.6)]
    wl=mesh("wline",*tube(wlist(1.),.09,8),mat("inkl")); pen2=Pen()
    # ---- 3: the tip, cut open, and the bubble
    sheet(X3); cut=Cut(); am=mat("bubm","#D8F4FF",.20,spec=.7,coat=.9,emit=.42,alpha=.55); bub=ball("bub",(0,0,0),1.,am,48); bf=Face(1.15); lnA=mesh("lnA",*tube(np.stack([np.linspace(-9,0,80),0*np.linspace(0,1,80),0*np.linspace(0,1,80)+.02],1),.10,8),mat("dentm")); fr3=Friend("pink",X3+1.78,.5,.52,.52,hat=None)
    # ---- 4: the wall, the tip points up
    box("w4",(X4+5.2,0,0),(10.4,14,60),mat("w4m","#FFF6E6",.85),0); box("pap4",(X4-.02,0,2),(.06,8,24),mat("pap"),0); cut4=Cut(); bub4=ball("bub4",(0,0,0),1.,am,48); bf4=Face(1.15); airs=[ball("as",(0,0,-60),1.,mat("airs","#6FD0FF",.3,coat=.6,emit=.55),18) for _ in range(12)]; lnW=mesh("lnW",*tube(np.stack([0*np.linspace(0,1,60),0*np.linspace(0,1,60),np.linspace(0,8,60)],1),.13,8),mat("inkl"))
    # ---- 5: the space pen
    box("nite",(X5,30,0),(120,.4,90),mat("nite","#0B1440",1.,emit=.35),0); rg=np.random.default_rng(4); sm_=mat("star","#FFFFFF",.5,emit=3.); [ball("star",(X5+rg.uniform(-16,16),27,rg.uniform(-16,20)),float(rg.choice([.05,.07,.10])),sm_,8) for _ in range(150)]
    cut5=Cut("#DCE4F2","#8FA0BF","#F4F7FC"); fl5=lathe("flo",[(0,-.28),(1.42,-.28),(1.46,-.22),(1.46,.22),(1.42,.28),(0,.28)],mat("flom","#FF7A3C",.4,coat=.5),48); gasb=[ball("gb",(0,0,-60),1.,mat("gbm","#FFD23C",.35,coat=.5,emit=.9),14) for _ in range(44)]; box("ceil",(X5,-1,.30),(40,14,.56),mat("ceilm","#FFFFFF",.85),.05); ln5=mesh("ln5",*tube(ceilw(0.),.11,8),mat("inkl")); fr5=Astro("yellow",X5+2.95,-.1,-3.35,.74,"#FF7A1A")
def camdir(el): return (0,-math.cos(rad(el)),math.sin(rad(el)))
def scrib(t,n=260):
    """the path of the pen on the sheet up to now"""
    T=np.linspace(0,1,n)*max(.02,min(t,W1)); return np.stack([*tipat(T),0*T+.02],1)
def tipat(T): T=np.asarray(T,float); k=np.clip((T-.05)/4.,0,1); return -1.5+3.0*k+.34*np.sin(13*T),-1.1+.55*np.sin(13*T+1.3)+.15*np.sin(3*T)
def wlist(f,n=300):
    """handwriting on the list; f: how much of it is written"""
    u=np.linspace(0,1,n)*max(.004,f); x=-3.0+4.1*u; return np.stack([X2+x+.22*np.sin(u*62),0*u+3.25,5.5+.36*np.cos(u*62)+.04*np.sin(9*u)],1)
def ceilw(x1,x0=-9.,n=200): u=np.linspace(0,1,n); x=x0+(x1-x0)*u; return np.stack([X5+x,-.0+.55*np.sin(2.4*x),0*x-.02],1)
def pose(t):
    pl=1 if t<W1 else 2 if t<W2 else 1 if t<C3 else 3 if t<C4 else 4 if t<C5 else 5; dead=pl==1 and t>=W2
    # ---- 1
    on=pl==1; tx,ty=tipat(min(t,W1)); tx,ty=float(tx),float(ty); jz=.0+hop(t,ful+.02,.34,.0); worry=sm(t,won-.1,.2)
    if not dead: M=frame((tx,ty,.02+jz),(.24+.05*math.sin(13*t+.6),.20,1.),(.10,-1,.12))
    else: u=sm(t,W2,.30); M=frame((X6+PD[0],PD[1],.98+1.6*max(0,1-(t-W2)/.16)**2),DD,(.0,-.55,1.))
    pen.pose(M,(.1,-.9) if not dead else (0,0),.75-1.5*worry if not dead else -.75,cl(t) if not dead else 1.,on,oh=(won-.05<t<won+.9))
    for i,f in enumerate(fr):
        p=None if not dead else ((X6-2.62,2.55,.95),(X6+2.75,-2.1,.95))[i]; f.pose(t,p,f.see((tx,ty,.4)) if not dead else ((.45,-.95),(-.7,.35))[i],(.35 if t<won else -.35) if not dead else -.7,(hop(t,won+.05+.1*i,.36,.4) if not dead else hop(t,cd+.35+.5*i,.36,.3)),[x+.3*i for x in bk],turn=(.30,-.30)[i] if not dead else (.35,-.3)[i],on=on)
    e_=fr[0].eyes[1]; show(chalk,dead); [show(o,dead) for o in mag.children]
    if dead:
        for o in e_[:2]: o.scale=(1.55,1.55,1.55*o.scale[2])
        v=Vector(camdir(56)); mag.location=Vector(e_[0].location)+v*.42+Vector((.02,0,.0)); mag.rotation_euler=(-rad(56),0,.06*math.sin(3*t)); e_[1].location=Vector(e_[0].location)+v*.36+Vector((.10,0,-.08))
    move(dent,tube(scrib(t),.06,8)[0]); show(dent,on and not dead); show(blue0,on and not dead); anchor("lvl",tuple(M@Vector((.0,-.9,6.3)))); anchor("pm",tuple(M@Vector((0,-.9,4.5)))); anchor("tip1",tuple(M@Vector((0,0,0))))
    # ---- 2
    on=pl==2; f=min(1.,max(0.,(t-W1)/1.35))*.96; P=wlist(f); p=P[-1]; r=np.interp(np.linspace(0,1,300)*f,[0,.45,.8,.96],[.10,.10,.055,.022]); move(wl,tube(P,r,8)[0]); show(wl,on); M=frame((p[0],p[1]-.04,p[2]),(.36,-.60,-.72),(-.30,-1,.35)); pen2.pose(M,(-.7,.8),.9 if t<W1+1.0 else -.2,cl(t),on,flip=True)
    # ---- 3
    on=pl==3; u=t-C3; k=sm(t,a_+.02,.3); wig=.05*math.sin(9*t); dx=-.5+.5*sm(t,C3,.5)+.10*math.sin(7*t); M=Matrix.Translation((X3+dx,0,.0)); z0=1.98+.03*math.sin(6*t); cut.pose(M,z0,9.,t*3.,on); rb=.455*(1+.9*max(0,1-u/.28)**2*.0); bz=1.43+.05*abs(math.sin(5*t)); sq=1+.07*math.sin(9*t); bub.location=(X3+dx,0,bz); bub.scale=(rb*(2-sq),rb*(2-sq),rb*sq); show(bub,on); bf.pose((X3+dx,0,bz),rb*.98,(.5*math.sin(2.2*t),.4),1.,cl(t,.2),on,-.02); show(lnA,on); lnA.location=(X3+dx,0,0); fr3.pose(t,None,fr3.see((X3+dx,0,1.4)),-.2,hop(t,a_+.1,.38,.5),[x+.2 for x in bk],turn=-.3,on=on); anchor("bub",(X3+dx,-.5,bz)); anchor("ink3",(X3+dx,-.5,3.6))
    # ---- 4: direction from the tip to the other end: to the left and down
    on=pl==4; g=sm(t,tup-.45,.55); al=rad(-62+(62+38)*g); d=(-math.cos(al),0,-math.sin(al)); wz=3.4-.16*(t-C4)-1.5*sm(t,noa-.05,1.3); M=frame((X4-.06,0,wz),d,(0,-1,0)); s_=sm(t,snk-.05,.95); more=sm(t,bal-.1,1.5); z0=.86+.55*s_+.95*more; z1=9.2+.5*s_+.3*more; cut4.pose(M,z0,z1,(t*5. if t<noa+.4 else noa*5),on)
    lz=np.linspace(0,1,60); top=wz+9; brk=wz0(tup)
    V=np.stack([0*lz+X4-.05,0*lz,brk+(top-brk)*lz],1) if t>tup+.3 else np.stack([0*lz+X4-.05,0*lz,wz+(top-wz)*lz],1); move(lnW,tube(V,np.interp(lz,[0,.05,.1],[.03,.09,.13]),8)[0]); show(lnW,on)
    bz=1.40+.05*abs(math.sin(5*t)); bs=.455*min(1.,sm(t,bal+.25,.35)+.0)*(1.+.0*more); b_=M@Vector((0,0,bz)); bub4.location=b_; bub4.scale=(max(.01,bs),)*3; show(bub4,on and bs>.03); bf4.pose(tuple(b_),max(.02,bs*.98),(.3*math.sin(2.*t),.2),1.,cl(t,.2),on and bs>.1,-.02)
    for i,o in enumerate(airs):
        q=(t-bal+.05-i*.16)/.55; ok=on and 0<q<1; show(o,ok)
        if ok: s1=(-1)**i; z_=-.25+1.55*q; rr_=.52 if z_<.75 else .25; h=M@Vector((s1*rr_*min(1,1.3-q*.4),-.16,z_)); o.location=h; r_=.125*min(1,q*6,(1-q)*6); o.scale=(max(.01,r_),)*3
    anchor("b4",tuple(M@Vector((0,-.4,.44)))); anchor("ik4",tuple(M@Vector((0,-1.5,4.3)))); anchor("ik5",tuple(M@Vector((0,-1.5,6.4)))); anchor("bu4",tuple(b_)); anchor("w4",(X4,-.3,wz-2.2)); anchor("gapm",tuple(M@Vector((.0,-.4,1.4))))
    # ---- 5
    on=pl==5; x=-2.6+1.05*(t-C5); x=-2.5+2.9*(1-math.exp(-.55*(t-C5))); y=.55*math.sin(2.4*x); M=frame((X5+x,y,-.03),(0,0,-1),(0,-1,0)); adv=.30*(t-C5)/max(.1,total-C5); z1=6.1-adv; cut5.pose(M,.84,z1,t*5,on); fl5.matrix_basis=M@Matrix.Translation((0,0,z1+.28)); show(fl5,on); move(ln5,tube(ceilw(x),.11,8)[0]); show(ln5,on)
    for i,o in enumerate(gasb):
        a,b,c_=((i*.618)%1,(i*.377)%1,(i*.755)%1); s_=.5+.5*math.sin(t*(2.2+2.*b)+i*2.4); z_=z1+.75+(.25+4.3*((c_+.10*math.sin(t*(3+a)+i))%1)); h=M@Vector((1.25*math.cos(TAU*a+1.2*math.sin(t*2+i)),-abs(1.25*math.sin(TAU*a+1.2*math.sin(t*2+i)))*.35-.05,z_)); o.location=h; o.scale=(.10+.05*b,)*3; show(o,on)
    fr5.pose(t,(-.8,.9),1.,hop(t,ups+.1,.5,.4),[c_+.2 for c_ in bk],on,(0.,1.*sm(t,ups,.3))); anchor("gas",tuple(M@Vector((0,-.5,z1+2.6)))); anchor("ink5",tuple(M@Vector((0,-.5,3.4)))); anchor("flo",tuple(M@Vector((1.9,-.4,z1+.3))))
    # ---- the camera
    if pl==1 and not dead: el=rad(30); k=sm(t,won-.15,.5); w=8.6-.5*k; c=np.array([.10*tx,0,3.0-.2*k]); yw=.03*math.sin(t*.6)
    elif pl==1: el=rad(56); k=sm(t,W2,1.6); w=9.2-.5*k; c=np.array([X6+.15,.2,.5]); yw=.0
    elif pl==2: el=rad(5); k=sm(t,W1,1.6); w=8.7-.3*k; c=np.array([X2+.25,0,4.35]); yw=rad(-7)
    elif pl==3: k=sm(t,C3+.02,.55); el=rad(8); w=7.6-2.9*k; c=np.array([X3+.20*(1-k)+.12,0,3.0-.95*k]); yw=.04*math.sin(t)
    elif pl==4: el=rad(7); k=sm(t,tup-.5,.6); k2=sm(t,bal-.25,.6); w=9.2-.9*k-2.9*k2; wc=3.4-.16*(t-C4)-.9*sm(t,noa-.05,1.3); c=np.array([X4-2.4-.1*k+.98*k2,0,lerp(4.6,wc-.9+.35*k2,k)]); yw=rad(-20)
    else: el=rad(-7); k=sm(t,C5,2.); w=8.6-.3*k; c=np.array([X5+.35+.10*x,0,-3.3]); yw=.05*math.sin(t*.5)
    camera(tuple(c+28*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(c),w)
def wz0(T): return 3.4-.16*(T+.3-C4)
if __name__=="__main__": build(); run(pose)
