"""The handle that flips over in space: the real equations of a free spin (../b3/spin.py). Then three ways to spin, and a phone that is thrown over a bed."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party,bedroom,spin
from onebox import globe
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
SX=200.; GO=Q("go",7.4); LET=Q("lets",2.34)+.10; W0=Q("three",11.6)-.30; XX=Q("tryit",21.)-.16; FZ=Q("nothing",3.27)+.72
I,YC=spin.tee(); PER=1.35; HALF=1.58; KB=1.28; PH=(1.55,3.2,.16)
S0=S1=S2=S3=SP=None
def phase(t):
    """turns of the handle at second t; the film stands almost still while the question is asked"""
    v1=.82; vs=.045; v2=2*HALF/PER; r=.22; p=-.52+v1*(min(t,FZ)-LET) if t<FZ else -.52+v1*(FZ-LET)
    if t<LET-.02: u=max(0,LET-t); p=-.52-v1*(u-.5*max(0,u-1.2)**2/2.6 if u<3.8 else u)
    if t>FZ: u=min(t,GO)-FZ; p+=vs*u+(v1-vs)*(r*(1-math.exp(-u/r)))
    if t>GO: u=t-GO; p+=v2*u-(v2-vs)*r*.6*(1-math.exp(-u/(r*.6)))
    return p
def handle(name,k=1.):
    y=mat("hy","#FFB51C",.24,coat=.8,emit=.05); b=mat("hb","#2459E8",.25,coat=.8,emit=.05); w=mat("hw","#F1F4FA",.25,coat=.8); r=mat("hr","#F5263B",.22,coat=.8,emit=.12); c=.05
    def rod(a0,a1,q,m,e0=True,e1=True): return lathe("rod",[(0,a0)]+([(q-c,a0),(q,a0+c)] if e0 else [(q,a0)])+([(q,a1-c),(q-c,a1)] if e1 else [(q,a1)])+[(0,a1)],m,36)
    P_=[rod(-1.5,-1.08,.27,b),rod(-1.08,1.08,.24,y,False,False),rod(1.08,1.5,.27,b)]
    for o in P_: o.rotation_euler=(0,math.pi/2,0); o.location=(0,-YC,0)
    Q_=[rod(0,1.0,.20,w,False,False),rod(1.0,1.52,.27,r)]
    for o in Q_: o.rotation_euler=(-math.pi/2,0,0); o.location=(0,.05-YC,0)
    h=ball("hub",(0,-YC,0),.34,y,30); return group(name,P_+Q_+[h])
def setm(g,R,at,k=1.): M=Matrix([list(r) for r in R]).to_4x4(); g.matrix_world=Matrix.Translation(Vector(at))@M@Matrix.Scale(k,4)
class Astro:
    """a friend in a space suit"""
    def __init__(s,n,x,y,z,r,suit):
        s.f=Friend(n,SX+x,y,z,r,hat=None); sm_=mat("suit"+suit,suit,.7,sheen=.25); wh=mat("helr","#F3F5FA",.35,coat=.5); s.r=r
        hel=ball("helm",(0,-.10*r,.02*r),1.50*r,mat("helm","#CFE6FF",.04,spec=.6,coat=1.,alpha=.10),56); nk=ring("neck",.98*r,.16*r,wh,40); nk.location.z=-1.12*r; nk.rotation_euler=(.06,0,0)
        to=ball("torso",(0,.10*r,-2.35*r),1.,sm_,40,(1.28*r,.95*r,1.35*r)); pk=box("pack",(0,1.15*r,-1.95*r),(1.9*r,.8*r,2.3*r),wh,.2*r); pn=box("panel",(0,-.86*r,-2.10*r),(.95*r,.22*r,.55*r),wh,.06*r); bt=[ball("btn",(d*.26*r,-.99*r,-2.10*r),.095*r,mat("btn"+q,q,.3,emit=1.),14) for d,q in((-1,"#F5263B"),(0,"#FFC21F"),(1,"#35D07F"))]
        s.g=group("astro",[hel,nk,to,pk,pn]+bt); s.ob=[q for q in s.g.children]; s.suit=sm_; s.arm=mesh("arm",*tube([(0,0,i*.1) for i in range(9)],.1,12),sm_); s.gl=ball("gl",(0,0,0),.36*r,mat("glove","#FFFFFF",.75,sheen=.3,spec=.25),22); s.a2=mesh("arm2",*tube([(0,0,i*.1) for i in range(9)],.1,12),sm_); s.g2=ball("gl2",(0,0,0),.36*r,mat("glove"),22)
    def limb(s,o,a,m,b,r0,r1): a,m,b=(np.asarray(q,float) for q in(a,m,b)); u=np.linspace(0,1,9)[:,None]; move(o,tube((1-u)**2*a+2*u*(1-u)*m+u*u*b,np.linspace(r0,r1,9),12)[0])
    def pose(s,t,look,mood=1.,up=0.,blinks=(),on=True,hand=None,wave=0.,side=1,free=True):
        x,y,z=s.f.p; z+=.10*math.sin(1.1*t+x); x+=.06*math.sin(.8*t+x*2); H=s.f.pose(t,(x,y,z),look,mood,up,blinks,on=on); s.g.location=H; r=s.r; [show(o,on) for o in s.ob]
        sh=np.array(H)+np.array([side*1.05*r,.0,-1.65*r]); so=np.array(H)+np.array([-side*1.05*r,.0,-1.65*r]); q=np.array(H)+np.array([-side*(2.0+.1*math.sin(1.7*t))*r,-.5*r,(-2.5+2.0*wave+.35*wave*math.sin(9*t))*r]); s.limb(s.a2,so,so+np.array([-side*.9*r,0,-.7*r]),q,.34*r,.27*r); s.g2.location=q; show(s.a2,on); show(s.g2,on)
        b=np.asarray(hand,float) if hand is not None else np.array(H)+np.array([side*(2.0+.1*math.sin(1.4*t+1))*r,-.5*r,-2.4*r]); s.limb(s.arm,sh,(sh+b)/2+np.array([0,-.2*r,-1.0*r]),b,.34*r,.25*r); show(s.arm,on); show(s.gl,on and hand is None); s.gl.location=b
def finger():
    """a white hand whose first finger points up; origin: the finger tip"""
    w=mat("glove"); P_=[]
    def rod(a,b,r_): P_.append(mesh("rod",*tube([a,b],r_,18),w)); P_.extend([ball("rk",a,r_,w,22),ball("rk",b,r_,w,22)])
    r=.185; rod((0,0,-r),(0,0,-1.45),r); P_.append(ball("palm",(.40,.03,-1.74),.70,w,36,(1.,.62,.84)))
    for p,q in(((.34,-.16,-1.50),(.34,-.34,-1.20)),((.64,-.14,-1.52),(.64,-.32,-1.24)),((.92,-.10,-1.60),(.90,-.26,-1.34))): rod(p,q,.20)
    rod((.02,-.30,-1.86),(.40,-.50,-1.60),.165); k=ring("cuff",.46,.14,mat("helr"),40,12); k.location=(.40,0,-2.34); P_.append(k); return group("finger",P_)
def phone():
    w,h,d=PH; q=.24; A=[]
    for cx,cz,a0 in((w/2-q,h/2-q,0),(-w/2+q,h/2-q,90),(-w/2+q,-h/2+q,180),(w/2-q,-h/2+q,270)): A+=[(cx+q*math.cos(math.radians(a0+i*10)),cz+q*math.sin(math.radians(a0+i*10))) for i in range(10)]
    b=crisp(slab("pbody",A,d,mat("pbody","#FF6A2B",.3,coat=.7,emit=.04)),40); e=crisp(slab("pedge",[(x*1.012,z*1.006) for x,z in A],d*.62,mat("pedge","#E9EDF5",.25,metal=.7)),40)
    m=.07; F_=[(x*(1-m/w*2),z*(1-m/h*2)) for x,z in A]; gl=crisp(slab("pgl",[(x*.992,z*.996) for x,z in A],.02,mat("pgl","#0A0F1E",.15,coat=1.)),40); gl.location.y=-d/2-.008
    n=len(F_); sc=mesh("scr",[(x,-d/2-.0195,z) for x,z in F_],[tuple(range(n))],mat("scrm",rough=.25,tex="phone_front",emit=.9,coat=.6),[(x/w/(1-m/w*2)+.5,z/h/(1-m/h*2)+.5) for x,z in F_],smooth=False)
    cb=box("cbump",(-.36,d/2+.03,h/2-.46),(.62,.08,.66),mat("cbump","#D94E12",.3,coat=.6),.035); cm=[]      # seen from behind: on the right
    for x,z in((-.50,.60),(-.50,.31),(-.21,.46)): l=lathe("lens",[(0,-.02),(.115,-.02),(.115,.03),(.085,.035),(.08,.01),(0,.01)],mat("lens","#10141F",.12,coat=1.),28); l.rotation_euler=(-math.pi/2,0,0); l.location=(x,d/2+.085,h/2-.0-z); cm.append(l)
    ht=heart(.62); ht.location=(0,d/2+.012,-.35); return group("phone",[b,e,gl,sc,cb,ht]+cm)
def heart(s):
    a=np.linspace(0,math.tau,41)[:-1]; P=[(s*16*math.sin(u)**3/17,s*(13*math.cos(u)-5*math.cos(2*u)-2*math.cos(3*u)-math.cos(4*u))/17) for u in a]; return slab("heart",P,.02,mat("hrt","#FFF4E0",.4,emit=.15))
def build():
    global H,mini,mi,ax,A1,A2,fing,lamps,suns,sp,tr,en,rm,fr,ph,pal,sl,S0,S1,S2,S3,SP,bg
    party.RX=-.30; bedroom.room(.72,.22); bedroom.bed(8.5,11.1,6.7); box("pillow",(0,4.9,.42),(6.2,2.2,.95),mat("pillow","#FFFFFF",.95,spec=.1,sheen=.3),.46,10); q=mat("quilt","#3B6BE0",.95,sheen=.35,spec=.1); box("quilt",(0,-.95,-.72),(8.9,7.5,2.0),q,.5,8); box("fold",(0,2.55,.22),(8.95,1.1,.28),mat("qfold","#F7C948",.95,sheen=.3),.13,6)
    for x in range(-3,4):
        for y in range(-3,2): ball("dot",(x*1.15,y*1.2-.3,.262),.14,mat("qdot","#8FB2FF",.9,sheen=.3),14,(1,1,.18))
    rm=[o for o in bpy.context.scene.objects if o.type=="MESH"]
    k=area("key",(-7,-10,14),(0,1,1),6,1900,"#FFF0DA"); f=area("fill",(9,-9,10),(0,1,2),9,520,"#BFD6FF"); lamps=[k,f]
    fr=[Friend("yellow",-2.9,3.1,.72,1.05,lean=-.15),Friend("mint",2.9,3.1,.72,1.05,lean=.15)]
    # space
    e=globe(20.,mat("earthm",rough=.55,tex="earth",spec=.3,coat=.2)); e.location=(SX+3,22,-22.2); e.rotation_mode="ZYX"; e.rotation_euler=(-.72,0,-math.pi/2-.30); at=ball("atmo",(SX+3,22,-22.2),20.45,mat("atmo","#4FA8FF",.9,emit=.8,alpha=.13),96); rg=np.random.default_rng(5); st=mat("star","#FFFFFF",.5,emit=3.)
    sp=[e,at]+[ball("star",(SX+rg.uniform(-26,26),30,rg.uniform(-6,27)),float(rg.choice([.03,.045,.07])),st,8) for _ in range(230)]
    suns=[sun("sun",(.50,.75,-.55),3.6,4,"#FFF4E0")]; a=area("sfill",(SX-7,-9,3),(SX,0,0),8,420,"#BFD6FF"); suns.append(a)
    H=handle("big"); A1=Astro("yellow",-2.15,.3,-2.75,.72,"#2E6BF0"); A2=Astro("pink",2.25,.6,-2.60,.68,"#FF7A1A"); fing=finger(); fing.scale=(.62,)*3
    tr=mesh("trail",*tube([(0,0,i*.1) for i in range(16)],.05,8),mat("trail","#FF8A96",.6,emit=1.1,alpha=.55)); en=[mesh("sw%d"%i,*tube([(0,0,i*.1) for i in range(12)],.05,8),mat("sw","#9FC0FF",.6,emit=.9,alpha=.40)) for i in range(2)]
    mini=[handle("m%d"%i) for i in range(3)]; am=mat("axm","#8CF5FF",.5,emit=2.2); ax=[ball("ax",(0,0,0),.045,am,14,(44,1,1)),ball("ax",(0,0,0),.10,am,18,(1,14,1)),ball("ax",(0,0,0),.045,am,14,(1,1,38))]
    ph=phone(); w=mat("glove"); pal=group("pal",[ball("pm",(0,.12,-.10),.62,w,32,(1.05,.62,.80)),mesh("th",*tube([(-.52,-.10,-.15),(-.34,-.30,.22),(-.18,-.27,.46)],.17,14),w),ball("tk",(-.18,-.27,.46),.17,w,18)]+[mesh("fg",*tube([(x,.34,0),(x*1.02,.30,.55+.1*z)],.155,14),w) for x,z in((-.34,0),(0,1),(.34,.4))]+[ball("fk",(x*1.02,.30,.55+.1*z),.155,w,18) for x,z in((-.34,0),(0,1),(.34,.4))]); sl=mesh("slv",*tube([(0,0,i*.1) for i in range(9)],.4,20),mat("slvb","#8A4FE0",.85,sheen=.3))
    S0=spin.Spin(I,(0,1,.01),(0,0,-1),-3.4,14); S1=spin.Spin(I,(1,.03,0),(1,0,0),0,18); S2=spin.Spin(I,(0,.03,1),(0,-1,0),0,8); S3=spin.Spin(I,(0,1,.012),(0,0,1),-.9,9); J=np.array([PH[1]**2+PH[2]**2,PH[0]**2+PH[1]**2,PH[0]**2+PH[2]**2]); SP=spin.Spin(J,(1,0,.17),(1,0,0),0,2)
    bg=bpy.context.scene.world.node_tree.nodes["Background"]
def tip(t): R=stand(t); return (R@np.array([0,1.52+.05-YC,0]))*KB
def cap(t,d): R=stand(t); return (R@np.array([d*1.5,-YC,0]))*KB
def stand(t):
    """orientation of the big handle; as long as the finger holds it, it stands exactly upright"""
    R=S0(phase(t)); k=sm(t,LET,.5)
    if k<1: y=R[:,1]; R=spin.turnto(y,np.array([0,0,-1.])*(1-k)+y*k)@R
    return R
HC=(SX,0,.45)
def flips(): return [GO+.0]
def pose(t):
    room_=t>=XX; w=not room_ and t>=W0
    [show(o,room_) for o in rm+lamps]; [show(o,not room_) for o in sp+suns]; bg.inputs[0].default_value=lin("#2A3F78" if room_ else "#0B1438"); bg.inputs[1].default_value=.72 if room_ else .55
    # the handle
    big=not room_ and not w; [show(o,big) for o in H.children]; R=stand(t); tu=sm(t,-.5,.8); hc=np.array(HC); setm(H,R,hc,KB)
    sp_=big and t>GO; 
    for o,fn,n,dt,r in((tr,tip,16,.020,.11),(en[0],lambda q: cap(q,1),12,.0085,.13),(en[1],lambda q: cap(q,-1),12,.0085,.13)):
        if sp_ and t-dt*n>GO-.05:
            P=np.array([fn(t-dt*j) for j in range(n)])+hc; L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum(); ok=L>.55; show(o,ok)
            if ok: move(o,tube(P,np.linspace(r,.01,n),8)[0])
        else: show(o,False)
    party.RX=-.10
    dn=sm(t,LET-.05,.55); tp=np.array([SX,0,.45-(1.57-YC)*KB]); fp=tp+np.array([-.10*dn,-.1*dn,-.015-2.9*dn]); fon=big and t<LET+.8; fing.location=fp; fing.rotation_euler=(0,0,math.pi); [show(o,fon) for o in fing.children]
    lk=lambda a: a.f.see((SX,0,.5+1.2*(tip(t)[2]/2 if t>GO else 0)),3.)
    F=[GO+.37+PER*i for i in range(4)]; wow=GO+.1<t
    A1.pose(t,lk(A1),.2 if FZ<t<GO else 1.,sum(hop(t,f,.45,.28) for f in F[:2]),[1.3,4.0,6.5,9.9],big,hand=fp+np.array([-.25,0,-1.50]) if fon else None,wave=sm(t,LET+.5,.4) if t<GO else sm(t,GO+.3,.3),side=1)
    A2.pose(t,lk(A2),.2 if FZ<t<GO else 1.,sum(hop(t,f+.08,.45,.28) for f in F[:2]),[.9,3.2,5.9,8.6,11.],big,wave=sm(t,GO+.35,.3),side=-1)
    # three ways to spin
    Z=(2.15,-.42,-3.02); B=(Q("fast",14.),Q("slow",15.8),Q("mid",17.8)); v=1.5; 
    for i,g in enumerate(mini):
        [show(o,w) for o in g.children]; show(ax[i],w)
        if not w: continue
        t0=W0+.45+.22*i; u=max(0,t-t0); u=u-.3*(1-math.exp(-u/.3)); a=sm(t,W0-.02+.10*i,.30); hi=sm(t,B[i]-.1,.25)*(1-sm(t,(B+(XX,))[i+1]-.15,.25)); k=.80*(.3+.7*a)*(1+.10*hi); c=(SX+.85,0,Z[i])
        if i==0: R=S1(v*u/I[0]*I[1]); R=R if u>0 else S1(0)
        elif i==1: R=S2(v*u*I[1]/I[2])
        else: R=S3(-.9+v*u)
        setm(g,R,c,k); ax[i].location=c; q=(44,1,1) if i==0 else (1,14,1) if i==1 else (1,1,38); ax[i].scale=tuple(x*(.05+.95*a) if x>1 else x*(.8+.6*hi) for x in q); anchor("z%d"%i,c)
    # the bed
    [f.pose(t,on=False) for f in fr] if not room_ else None; [show(o,room_) for o in ph.children]; 
    T1=Q("flipit",22.3)+.12; D1=1.0; T2=Q("bedd",26.)-.72; D2=1.10; hon=room_; P0=np.array([.15,-1.5,2.35]); HT=3.5; tilt=rotx(-.30); BACK=spin.rot((0,0,math.pi))
    if room_:
        party.RX=-.42; party_z=.0; up=-.30*sm(t,T1-.28,.16)+.75*sm(t,T1-.10,.12)-.45*sm(t,T1+.05,.30); hp=P0+np.array([0,0,up]); R=np.eye(3); p=hp.copy()
        ph1=1.088; fin=SP(ph1)
        if T1<=t<T1+D1: u=(t-T1)/D1; p=P0+np.array([0,0,.30+4*HT*u*(1-u)-.30*u]); R=SP(ph1*u)
        elif t>=T1+D1:
            k=sm(t,T1+D1,.14); R=fin if k<=0 else spin.rot(np.zeros(3))@mixr(fin,BACK,k); d=-.34*math.exp(-9*(t-T1-D1))*math.sin(min(math.pi,16*(t-T1-D1))) if t<T1+D1+.5 else 0; p=P0+np.array([0,0,d]); hp=p.copy()
        up2=-.30*sm(t,T2-.28,.16)+.75*sm(t,T2-.10,.12)
        if t>=T2-.28: hp=P0+np.array([0,0,up2]); p=hp.copy() if t<T2 else p
        if t>=T2:
            u=(t-T2)/D2; z0=P0[2]+.45; z1=.40; g_=2*(z0-z1+math.sqrt(HT*.92)*0)/1.; hh=3.0; a_=(math.sqrt(2*hh)+math.sqrt(2*(hh+z0-z1)))**2/D2**2; v0=math.sqrt(2*a_*hh); uu=min(t-T2,D2); z=z0+v0*uu-a_*uu*uu/2; lie=spin.rot((0,0,.28))@rotx(-math.pi/2)
            b=t-T2-D2; z+=hop(t,T2+D2,.30,.55)+hop(t,T2+D2+.30,.18,.14); p=np.array([P0[0]+.15*min(1,u),P0[1]+1.5*min(1,u),z]); q=min(1,u); R=mixr(BACK@SP(ph1*min(1.,q*1.15)),lie@rotx(-.0),sm(q,.66,.34)) if b<0 else spin.rot((.18*math.sin(min(math.pi,b/.30*math.pi)) if b<.30 else 0,0,0))@lie
            hp=P0+np.array([-2.0*sm(t,T2+.25,.5),-.6*sm(t,T2+.25,.5),.45-.45*sm(t,T2,.3)+.25*math.sin(9*t)*(1-sm(t,T2+D2,.3))*sm(t,T2+.4,.2)-3.4*sm(t,T2+D2+.15,.5)])
        M=tilt@R if t<T2 else mixr(tilt@R,R,sm(t,T2+.35,.6)); setm(ph,M,p); gr=hp+tilt@np.array([0,0,-PH[1]/2-.02]); pal.location=gr; pal.rotation_euler=(-.30,0,0); wr=gr+np.array([.02,.20,-.35]); u=np.linspace(0,1,9)[:,None]; e=np.array([2.3,-8.2,.9]); wr=gr+np.array([.04,-.02,-.45]); move(sl,tube((1-u)**2*wr+2*u*(1-u)*(wr+np.array([.10,-1.5,-1.0]))+u*u*e,np.linspace(.40,.66,9),20)[0]); anchor("ph",p)
        sc=(T2+D2); [f.pose(t,(f.p[0],f.p[1]),f.see(p,5.),1. if t>sc+.1 or t<T2 else -.5,hop(t,T1+.5+.06*i,.42,.3)+hop(t,sc+.06+.05*i,.36,.35),[XX+.5+.3*i,XX+2.6+.3*i,sc+1.0],turn=(.25,-.25)[i]) for i,f in enumerate(fr)]
    [show(o,hon) for o in pal.children]; show(sl,hon)
    if room_: camera((.5*math.sin(.5*(t-XX)),-15.5,8.4),(0,.3,lerp(3.05,2.35,sm(t,T2+.5,.8))),lerp(8.3,7.7,sm(t,T2+.5,.9)))
    elif w: camera((SX+.9*math.sin(.35*(t-W0)-.5),-17.,1.0),(SX,0,-.75),7.9)
    else: a=.40*sm(t,FZ-.1,GO-FZ)-.40*sm(t,GO+.4,2.2); camera((SX+17.*math.sin(a),-17.*math.cos(a),1.1),(SX,0,-.85),lerp(6.9,7.4,tu))
    anchor("h",tuple(HC)); anchor("tip",tuple(hc+tip(t)))
def rotx(a): return spin.rot((a,0,0))
def mixr(A,B,k):
    """from the orientation A to B"""
    D=A.T@B; v=np.array([D[2,1]-D[1,2],D[0,2]-D[2,0],D[1,0]-D[0,1]])/2; s=np.linalg.norm(v); a=math.atan2(s,(np.trace(D)-1)/2)
    if s<1e-6: 
        if np.trace(D)>0: return B
        w,V=np.linalg.eigh((D+np.eye(3))/2); v=V[:,2]; s=1.
    return A@spin.rot(v/s*a*k)
if __name__=="__main__": build(); run(pose)
