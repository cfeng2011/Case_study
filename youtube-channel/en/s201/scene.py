"""A spinning bicycle wheel on a rope, held by one end of its axle: the real equations of a heavy top. Then the same wheel without its spin, a push that turns by a quarter turn, and the axis of the Earth."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party
from bike import Fist,hoop,rod
from onebox import globe
from space import Astro
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
GO=Q("go",7.4); SPN=Q("spin",3.)-.05; LET=Q("let",4.1); W0=Q("wo",11.5)-.28; TIP=Q("grav",12.8)-.05; BU=Q("but",15.)-.16; PU=Q("push",16.6)-.05; QU=Q("quart",17.6)-.05; SO=Q("so",19.)-.15; SI=Q("side",20.4)-.05; EX=Q("earth",23.)-.28; AX=Q("axis",25.)-.05; YE=Q("years",28.); EN=Q("total",32.); NO=Q("north",1e9); TV=Q("twelve",1e9); VG=Q("vega",1e9); W12=12000/25772      # the last three: only in the film
HZ=3.30; A_=1.02; EE=.80; R=1.36; PHI=math.radians(-34); OM=-math.tau/4.7; NU=-13.; G_=OM*NU; SX=400.; EC=np.array([SX,0.,3.75]); RE=1.72; TL=math.radians(23.4); ROD=2.75
FP=240
def pendulum(T=5.,c=2.3,th0=0.,v0=0.):
    """a wheel that does not spin: angle below the horizontal"""
    o=[]; th,v=th0,v0; h=1/(FP*4)
    for i in range(int(T*FP)):
        o.append(th)
        for _ in range(4): a=G_*math.cos(th)-c*v; v+=a*h; th+=v*h
    return np.array(o)
def top(T=12.,c=1.0,phi=PHI):
    """a fast heavy top, let go at rest: direction of its axle"""
    z=np.array([0,0,1.]); e=np.array([math.cos(phi),math.sin(phi),0.]); v=np.zeros(3); h=1/(FP*4); o=[]
    def f(e,v): a=NU*np.cross(e,v)+G_*(e*e[2]-z)-c*(v-OM*np.cross(z,e)); return v,a-(a@e)*e-(v@v)*e
    for i in range(int(T*FP)):
        o.append(e.copy())
        for _ in range(4):
            k1=f(e,v); k2=f(e+h/2*k1[0],v+h/2*k1[1]); k3=f(e+h/2*k2[0],v+h/2*k2[1]); k4=f(e+h*k3[0],v+h*k3[1]); e=e+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); v=v+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); e/=np.linalg.norm(e); v-=(v@e)*e
    return np.array(o)
PN=pendulum(); PN2=pendulum(c=1.7); TP=top(); at_=lambda A,u: A[int(max(0,min(len(A)-1,round(u*FP))))]
def frame(phi,th):
    """axes of the wheel: along the axle (outward), sideways, up"""
    e=np.array([math.cos(th)*math.cos(phi),math.cos(th)*math.sin(phi),-math.sin(th)]); Y=np.array([-math.sin(phi),math.cos(phi),0.]); return e,Y,np.cross(e,Y)
def spokes():
    """a bicycle wheel; its axle along x, hook at the origin, middle of the wheel at x=A_"""
    w=mat("rimw","#F6F7FB",.25,metal=.25,coat=.6); d=mat("tyre","#22283A",.7); s=mat("spoke","#E3E8F2",.25,metal=.6); ye=mat("whub","#FF5A36",.3,coat=.7,emit=.06); o=[hoop("ty",R-.115,.115,d,90,14),hoop("rm",R-.27,.06,w,90),hoop("rm2",R-.205,.028,ye,90,8)]
    for i in range(6):
        for q in(-.13,.13): a=i/6*math.tau+q; b=i/6*math.tau-q*3.2; o.append(rod("sp",(.13*math.cos(b),.10 if q>0 else -.10,.13*math.sin(b)),((R-.30)*math.cos(a),0,(R-.30)*math.sin(a)),.026,s,8))
    h=lathe("hub",[(0,-.20),(.11,-.20),(.11,-.14),(.17,-.13),(.17,.13),(.11,.14),(.11,.20),(0,.20)],ye,26); h.rotation_euler=(math.pi/2,0,0); o.append(h); a=.0; c=box("refl",((R-.60)*math.cos(a),0,(R-.60)*math.sin(a)),(.40,.10,.20),mat("refl","#FFC21F",.3,emit=.9),.04); o.append(c)
    sp=group("wheelspin",o); ax=mat("chrome","#DDE4EE",.20,metal=.95,spec=.7); fx=[mesh("axle",*tube([(0,0,0),(A_,0,0),(A_+EE,0,0)],.055,14),ax),ball("end",(A_+EE,0,0),.10,mat("grip2","#2F7BFF",.4,coat=.4),20,(1.3,1,1))]; r=ring("eye",.12,.035,ax,26,10); r.location=(0,0,.02); r.rotation_euler=(math.pi/2,0,0); fx.append(r)
    mid=put(bpy.data.objects.new("mid",None)); mid.location=(A_,0,0); mid.rotation_euler=(0,0,-math.pi/2); sp.parent=mid; g=group("wheel",fx+[mid]); st=[]
    for i in range(3):      # streaks of a fast wheel
        a=np.linspace(0,1.25,22); q=(R+.085); P=np.stack([q*np.cos(a),0*a,q*np.sin(a)],1); st.append(mesh("streak",*tube(P,np.linspace(.050,.004,22),8),mat("streak","#FFFFFF",.6,emit=.9,alpha=.55)))
    sg=group("streaks",st); sg.parent=mid; return g,sp,sg,st
def put_(g,phi,th): e,Y,Z=frame(phi,th); g.matrix_basis=Matrix([[e[0],Y[0],Z[0],0],[e[1],Y[1],Z[1],0],[e[2],Y[2],Z[2],HZ],[0,0,0,1]]); return e,Y,Z
def dusk():
    """a garden in the evening, a tree with a strong branch and little lamps"""
    reset("#C9B4F2",.62,expo=.16); cols=["#FFB25E","#FF9F6B","#F98A7C","#E4789A","#B96BB4","#8A62C2","#5F58BE","#4450AE"]; H=[-12,3.,8.,14,20,27,35,45,80]; mixc=lambda a,b,u: "#%02X%02X%02X"%tuple(int(round(int(a[i:i+2],16)*(1-u)+int(b[i:i+2],16)*u)) for i in(1,3,5)); k=6
    for i in range(7):
        for j in range(k): u0,u1=j/k,(j+1)/k; z0,z1=lerp(H[i+1],H[i+2],u0),lerp(H[i+1],H[i+2],u1); c=mixc(cols[i],cols[i+1],(u0+u1)/2); mesh("sky",[(-70,75,z0),(70,75,z0),(70,75,z1),(-70,75,z1)],[(0,1,2,3)],mat("sk%d_%d"%(i,j),c,1.,emit=.72,spec=0),smooth=False)
    mesh("skyb",[(-90,76,-14),(90,76,-14),(90,76,90),(-90,76,90)],[(0,1,2,3)],mat("skbb",cols[2],1.,emit=.72,spec=0),smooth=False); mesh("sky0",[(-70,75,-14),(70,75,-14),(70,75,3.),(-70,75,3.)],[(0,1,2,3)],mat("sk00",cols[0],1.,emit=.72,spec=0),smooth=False); ball("sunb",(9.5,73,9.),3.6,mat("sunb","#FFF2C4",1.,emit=1.6),40,(1,.1,1)).visible_shadow=False
    rg=np.random.default_rng(4); hl=[mat("hd%d"%i,c,.95) for i,c in enumerate(("#4D7F72","#3F6B74","#5E8F6A"))]
    for i in range(11): r=rg.uniform(8,13); ball("hill",(-34+i*6.8+rg.uniform(-1,1),rg.uniform(40,54),-r*.52),r,hl[i%3],40,(1.5,1,.86))
    mesh("lawn",[(-80,-40,0),(80,-40,0),(80,90,0),(-80,90,0)],[(0,1,2,3)],mat("grass",rough=.95,tex="grass",spec=.1),[(-20,-20),(20,-20),(20,20),(-20,20)]); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F8F57","#56A65A","#2F7A57"))]; trunk=mat("walr",rough=.75,tex="walnut",rep=(.5,1.6),bump=.3)
    for i in range(12):
        x,y,s=-17+i*3.1+rg.uniform(-.7,.7),rg.uniform(13,20),rg.uniform(1.,1.7); t=group("tree",[lathe("tr",[(0,0),(.20,0),(.15,1.5),(0,1.5)],trunk,10)]+[ball("lv",(dx,dy,dz),r,leaf[(i+j)%3],22) for j,(dx,dy,dz,r) in enumerate(((0,0,2.2,1.05),(.6,.1,1.8,.75),(-.6,-.1,1.85,.78)))]); t.location=(x,y,0); t.scale=(s,s,s)
    def cm_(P,n=9):
        P=np.array(P,float); E=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); return np.array([.5*(2*E[i]+(E[i+1]-E[i-1])*u+(2*E[i-1]-5*E[i]+4*E[i+1]-E[i+2])*u*u+(3*E[i]-E[i-1]-3*E[i+1]+E[i+2])*u**3) for i in range(1,len(P)) for u in np.linspace(0,1,n+1)[:n+(i==len(P)-1)]])
    T_=cm_([(-4.15,1.5,-.3),(-4.0,1.45,1.6),(-3.95,1.4,3.6),(-3.85,1.3,5.6),(-3.9,1.2,9.)]); mesh("trunk",*tube(T_,np.linspace(.98,.62,len(T_)),22),trunk); Bp=cm_([(-4.0,1.35,4.55),(-2.9,.8,5.25),(-1.5,.22,5.62),(0,0,5.74),(1.6,.02,5.86),(3.1,.1,6.15),(4.6,.2,6.5)]); mesh("branch",*tube(Bp,np.linspace(.50,.15,len(Bp)),18),trunk); ball("kn",(-3.95,1.3,4.4),.72,trunk,26)
    for i in range(34): a,b=rg.uniform(-5.4,-1.9),rg.uniform(7.9,10.8); ball("lv",(a,1.4+rg.uniform(-.9,1.),b),rg.uniform(.55,.95),leaf[i%3],20)
    for i in range(14): x=rg.uniform(2.6,4.8); ball("lv",(x,.15+rg.uniform(-.5,.5),6.2+.25*(x-2.6)+rg.uniform(-.35,.65)),rg.uniform(.26,.5),leaf[i%3],18)
    n=24; C=[]; bc=("#FFD45A","#FF7A7A","#7AE0FF","#9BFF9B")
    for i in range(n+1): u=i/n; C.append((lerp(-3.4,3.9,u),-.25,5.15-1.5*math.sin(math.pi*u)*.42+.85*u))
    mesh("wire",*tube(C,.018,6),mat("wirem","#2A2F45",.7)); lp=[ball("bulb",(x,y-.02,z-.12),.085,mat("bulb%d"%(i%4),bc[i%4],.3,emit=3.2),14,(1,1,1.25)) for i,(x,y,z) in enumerate(C) if i%2==1 and abs(x)>.55]
    pc=[mat("pt%d"%i,c,.7) for i,c in enumerate(("#FFFFFF","#FFD84A","#FF8FB8"))]
    for i in range(46): x,y=rg.uniform(-7,7),rg.uniform(-4.5,9); ball("fl",(x,y,.10),rg.uniform(.05,.10),pc[i%3],10,(1,1,.6)) if math.hypot(x,y)>1.2 else None
    return Bp
def build():
    global nst,beam,A,C_,bg,wh,sp,sg,st,hand,slap,fr,trail,rope,earth,rodg,ringt,cone,au,lampA,lampS,atmo
    lo=lambda: set(bpy.context.scene.objects); k=lo(); party.RX=-.34; dusk(); lampA=[sun("sun",(.62,.62,-.62),3.6,5,"#FFCF9A"),area("fill",(-6,-10,7),(0,0,3),8,520,"#FFE3F0")]; wh,sp,sg,st=spokes(); hand=Fist("#FF8A1F"); slap=Glove("#FF8A1F"); hand.g.scale=slap.g.scale=(.86,)*3
    fr=[Friend("yellow",-1.52,-.05,6.47,.60,lean=-.15),Friend("pink",1.58,-.05,6.60,.60),Friend("mint",-2.30,-1.15,1.62,.70),Friend("blue",2.62,.9,1.50,.70,lean=-.2)]; [stump(*p) for p in((-2.30,-1.15,.95),(2.62,.9,.83))]; rope=mesh("rope",*tube([(0,0,HZ+.1+(5.5-HZ)*i/30) for i in range(31)],.050,10),mat("rope","#F3DEB0",.85)); knot=ring("knot",.37,.065,mat("rope"),30,10); knot.location=(0,0,5.74); knot.rotation_euler=(0,math.pi/2-.07,0)
    trail=mesh("trail",*tube([(0,0,i*.01) for i in range(120)],.045,8),mat("trail","#FFE25A",.6,emit=1.5,alpha=.85)); A=[o for o in lo()-k if o.parent is None]
    k=lo(); earth=globe(RE,mat("earthm",rough=.5,tex="earth",spec=.3,coat=.3,emit=.10),96); rm=mat("rodm","#FFC21F",.25,metal=.3,coat=.6,emit=.35); rodg=group("rodg",[mesh("rod",*tube([(0,0,-ROD+.25),(0,0,0),(0,0,ROD)],.065,16),rm),ball("tp",(0,0,ROD),.15,mat("rtip","#FF3B5C",.3,coat=.6,emit=.5),24),ball("bt",(0,0,-ROD+.25),.11,rm,20)]); atmo=ball("atmo",tuple(EC),RE*1.035,mat("atmo2","#4FA8FF",.9,emit=.7,alpha=.14),64); ringt=mesh("ringt",*tube([(0,0,i*.01) for i in range(140)],.05,10),mat("ringm","#FFE25A",.5,emit=1.8)); rr=ROD*math.sin(TL); rg0=ring("rg0",rr,.022,mat("rg0","#8FA6D8",.6,emit=.5,alpha=.6),90,8); rg0.location=tuple(EC+np.array([0,0,ROD*math.cos(TL)]))
    rg=np.random.default_rng(9); stm=mat("star","#FFFFFF",.5,emit=3.); [ball("star",(SX+rg.uniform(-24,24),30,rg.uniform(-16,27)),float(rg.choice([.03,.045,.07])),stm,8) for _ in range(230)]; au=[Astro("yellow",SX-2.50,-.6,2.12,.52,"#2E6BF0"),Astro("pink",SX+2.50,-.6,2.22,.52,"#FF7A1A")]; C_=[o for o in lo()-k if o.parent is None]
    nst=[ball(n,(SX,0,8),.17,mat("nst%d"%i,c,.5,emit=6.),20) for i,(n,c) in enumerate((("pol","#FFF6D8"),("veg","#CFE4FF")))]; beam=mesh("beam",*tube(np.linspace((SX,0,6),(SX,0,7),6),.035,8),mat("beamm","#FFE25A",.6,emit=1.6,alpha=.7)); [show(o,False) for o in nst+[beam]]
    lampS=[sun("sun2",(.62,.78,-.35),4.2,4,"#FFF4E0"),area("sfill",(SX-7,-9,3),(SX,0,3),8,380,"#BFD6FF")]; bg=bpy.context.scene.world.node_tree.nodes["Background"]
def stump(x,y,h):
    o=group("stump",[lathe("sb",[(0,0),(.82,0),(.66,.18),(.60,h-.05),(.56,h),(0,h)],mat("walr"),30),lathe("st",[(0,h),(.53,h),(.53,h+.02),(0,h+.02)],mat("cutw2","#E8C48E",.7),30),lathe("s1",[(.30,h+.021),(.34,h+.021),(.34,h+.03),(.30,h+.03)],mat("cutl","#B98A55",.8),30)]); o.location=(x,y,0); return o
def kids(L,on):
    for o in L:
        show(o,on)
        for c in o.children_recursive: show(c,on)
V0,V1=1.55,.40
def psi(t):
    """turned angle of the wheel (turns)"""
    if t<BU:
        if t>=W0: return 0.
        u=max(0.,t-SPN); return sum(V0/3*max(0.,u-d-.06) for d in(0.,.34,.68))
    return (t-BU)*(V1 if t<SO else V1)+max(0.,t-SI)*.55
def pose(t):
    inS=t>=EX; kids(A,not inS); kids(C_,inS); [show(o,not inS) for o in lampA]; [show(o,inS) for o in lampS]; bg.inputs[0].default_value=lin("#0B1233" if inS else "#C9B4F2"); bg.inputs[1].default_value=.45 if inS else .62; show(trail,False); bl=[1.7+.45*i for i in range(4)]
    if not inS:
        ho=True; hx=0.; phi=PHI; sl=None
        if t<GO:
            th=at_(PN,t+.16); L0,L1=1.30,.95
            if t>L0: th=lerp(at_(PN,L0+.16),0.,sm(t,L0,L1))
            hx=1.9*(1-sm(t,.85,.45)); hz=lerp(-.0,0,1); th+=.018*math.sin(21*t)*sm(t,LET-.1,.3)*(1-sm(t,GO-.1,.1))
            for d in(0.,.34,.68):
                u=(t-SPN-d)/.30
                if 0<=u<=1: sl=(u,d)
                elif -.9<u<0 and sl is None: sl=(u*.25,d)
            if t>SPN+.68+.30: sl=None
        elif t<W0:
            e=at_(TP,t-GO); th=math.asin(-e[2]); phi=math.atan2(e[1],e[0]); hx=2.6*sm(t,GO,.35)
        elif t<BU:
            phi=math.radians(-20); th=at_(PN2,t-TIP) if t>TIP else 0.; hx=2.4*sm(t,TIP-.03,.30)
        else: phi=math.radians(-90)-.06+(OM*1.05*(max(0,t-SI)-.25*(1-math.exp(-max(0,t-SI)/.25))) if t>SI else 0); th=.07; ho=False
        e,Y,Z=put_(wh,phi,th); E=np.array([0,0,HZ])+e*(A_+EE); sp.rotation_euler=(0,-math.tau*psi(t),0); fast=(SPN+.5<t<W0); sg.rotation_euler=(0,-math.tau*.62*t,0)
        for i,o in enumerate(st): o.rotation_euler=(0,-i*math.tau/3,0); show(o,fast)
        hand.pose((E[0]+hx+.10,E[1],E[2]+.50),tilt=.10*math.sin(1.3*t),on=ho and hx<2.55,flip=-1)
        if sl: u,d=sl; top_=np.array([0,0,HZ])+e*A_+Z*(R+.02); P=top_+Y*lerp(-.75,.85,max(0,u))+np.array([0,0,.10+(.5*(-u) if u<0 else .55*max(0,u-.75)/.25)]); slap.pose(tuple(P),(0,math.pi/2-.10,0),True)
        else: slap.pose((0,0,0),on=False)
        M=np.array([0,0,HZ])+e*A_; f0,f1,f2,f3=fr; w=tuple(M); hp=lambda a,h=.42,d=.5: hop(t,a,d,h)
        if t<GO: j=hp(.34,.5,.45); m_=[.9,.9,-.5 if .2<t<1.2 else .8,.8]; m_=[-.15 if t>LET+.2 else q for q in m_]; ups=[hp(.36,.18,.35),hp(.40,.18,.35),j,hp(.42,.3,.4)]
        elif t<W0: m_=[1.]*4; ups=[hp(GO+.55,.20,.35),hp(GO+.7,.20,.35),hp(GO+.45)+hp(GO+1.0),hp(GO+.6)+hp(GO+1.15)]
        elif t<BU: m_=[-.3 if t>TIP+.2 else .6]*4; ups=[0,0,hp(TIP+.42,.5,.45),hp(TIP+.5,.3,.4)]
        else: m_=[1.]*4; ups=[0]*4
        for i,f in enumerate(fr): f.pose(t,on=not(t>=BU and i<2),look=f.see(w,3.),mood=m_[i],up=ups[i],blinks=[b+2.6*k for k in range(12) for b in(bl[i],)],turn=(.5,-.5,.55,-.55)[i] if i<2 else (.45,-.45)[i-2])
        if GO<t<W0:
            n=120; u=np.linspace(0,t-GO,n); P=[np.array([0,0,HZ])+at_(TP,q)*(A_+EE) for q in u]; P=np.array(P)+np.linspace(0,1e-4,n)[:,None]; move(trail,tube(P,np.linspace(.012,.045,n),8)[0]); show(trail,t>GO+.10)
        if t<GO: z=sm(t,SPN-.3,1.2); camera((.25*math.sin(.5*t),-17.,4.6),(.12,0,3.95),lerp(7.35,6.75,z))
        elif t<W0: z=sm(t,GO+.3,1.6); camera((.25*math.sin(.5*t),-17.,lerp(4.6,8.0,z)),(lerp(.12,0,z),0,lerp(3.95,3.80,z)),lerp(6.75,7.3,z))
        elif t<BU: camera((.0,-17.,4.5),(.12,0,3.90),7.0)
        else: z=sm(t,SI-.1,1.2); camera((0,-17.,lerp(3.5,6.2,z)),(0,0,lerp(3.05,3.35,z)),lerp(5.2,7.0,z))
        anchor("hook",(0,0,HZ+.02)); anchor("hub",tuple(M)); Mn=np.array([0,0,HZ])+e*(A_+EE); anchor("tip",tuple(Mn)); a=math.radians(phi/math.pi*180); g=np.array([math.sin(phi),-math.cos(phi),0.]); anchor("sd",tuple(M+g*1.45)); anchor("dn",tuple(M+np.array([0,0,-1.2]))); anchor("rt",tuple(M+np.array([R,0,0])))
    else:
        u=max(0.,t-AX); w=u/(YE+1.3-AX); w=w-.10*(1-math.exp(-w/.10))*(1-min(1,w)); w=min(1.,w)+W12*sm(t,TV-.1,VG+.25-TV) if NO<1e8 else w; al=math.radians(-60)-math.tau*w; d=np.array([math.sin(TL)*math.cos(al),math.sin(TL)*math.sin(al),math.cos(TL)]); q=Vector(d).to_track_quat("Z","Y") if False else Vector((0,0,1)).rotation_difference(Vector(d)); M4=q.to_matrix().to_4x4(); earth.matrix_basis=Matrix.Translation(Vector(EC))@M4@Matrix.Rotation(math.tau*(t-EX)/1.9+2.2,4,"Z"); rodg.matrix_basis=Matrix.Translation(Vector(EC))@M4; show(earth,True)
        n=140; aa=np.linspace(math.radians(-60),max(al,math.radians(-60)-math.tau*.9995)-1e-3,n); rr=ROD*math.sin(TL); P=np.stack([EC[0]+rr*np.cos(aa),EC[1]+rr*np.sin(aa),EC[2]+ROD*math.cos(TL)+0*aa],1); move(ringt,tube(P,.05,10)[0]); show(ringt,w>.004)
        if NO<1e8:
            for i,(o,a_) in enumerate(zip(nst,(0.,W12))): b=math.radians(-60)-math.tau*a_; v=np.array([math.sin(TL)*math.cos(b),math.sin(TL)*math.sin(b),math.cos(TL)]); q=EC+v*(4.35+.0*i); o.location=q; k=(1+.14*math.sin(5*t+i))*(1+.45*sm(t,(NO,VG)[i],.3)*(1-.6*sm(t,TV,.5)*(i==0)))*sm(t,(NO-.2,TV-.2)[i],.4); o.scale=(k,k,k); show(o,k>.02); anchor(("pol","veg")[i],tuple(q))
            g=sm(t,NO-.1,.5)*(1-sm(t,TV-.1,.3))+sm(t,VG+.1,.35); move(beam,tube(np.linspace(EC+d*ROD,EC+d*(ROD+max(.01,(4.35-.35-ROD)*g)),6),.035,8)[0]); show(beam,g>.02)
        for i,a in enumerate(au): a.pose(t,a.f.see((SX,0,6.),4.),1.,0.,[EX+1.1+.7*i,EX+3.4+.5*i,EX+6.],on=True,wave=((1.,.1),(.1,1.))[i])
        z=sm(t,NO-.5,1.2) if NO<1e8 else 0.; camera((SX+.4*math.sin(.4*(t-EX)),-17.,lerp(7.2,6.2,z)),(SX,0,lerp(3.95,5.0,z)),lerp(7.0,8.4,z)); anchor("np",tuple(EC+d*(ROD+.2))); anchor("rc",tuple(EC+np.array([0,0,ROD*math.cos(TL)+.25])))
if __name__=="__main__": build(); run(pose)
