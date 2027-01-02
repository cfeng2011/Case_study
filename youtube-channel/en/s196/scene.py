"""A ball that doesn't fit through a steel ring. The ring is heated: the hole grows, and the ball falls through. Then the ring from above (for the phone), and a jar under hot water."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from water import *
from faces import soft_mat
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
HEAT=Q("heat",2.6); GLOW=Q("glows",4.); GO=Q("go",8.); W0=Q("makes",11.)-.28; ZO=Q("zoom",13.); HO=Q("hole",16.); J0=Q("jar",18.5)-.28; HOT=Q("under",20.5); END=Q("total",24.)
RB=.955; RR=1.12; RT=.17; EXP=1.0084; ZR=2.75; SEAT=math.sqrt((RB+RT)**2-RR**2); WL=.78; G_=30.      # ball, ring, tube of the ring, growth at 700 degrees more, height of the ring, how high the stuck ball sits
assert RR-RT<RB<(RR-RT)*EXP
HI=5.35; T0=.10; HIT=T0+math.sqrt(2*(HI-.55-ZR-SEAT)/G_); PICK=HEAT-.55
def build():
    global ba,rg,clw,main,torch,fl,drops,hotm,ring2,clo,jar,lid,stream,steam,fr,wat,sp,jw
    room(wall=8.4,bg="#55639A",wtex="wall2",frames=False); lights(2300,700,size=5); board(14.,9.5); ch=mat("chrome","#DDE4EE",.20,metal=.95,spec=.7); dk=mat("iron","#4A556E",.35,metal=.6,coat=.3)
    hotm=mat("hot","#9AA3B5",.32,metal=.75,spec=.6,emit=.01); rg=ring("ring",RR,RT,hotm,96,28); ba=ball("ball",(0,0,HI),RB,mat("steel","#3F8CFF",.16,metal=.35,spec=.8,coat=.9),64)
    st=[lathe("rod",[(0,0),(.13,0),(.13,4.1),(0,4.1)],ch,24),box("foot",(0,0,.10),(1.7,1.3,.20),dk,.06),box("nut",(0,0,ZR),(.42,.42,.44),dk,.06)]; [setattr(o,"location",(-2.95,.9,o.location.z)) for o in st]; st.append(mesh("arm",*tube([(-2.95,.9,ZR),(-2.1,.45,ZR),(-RR-RT*.6,0.1,ZR)],.085,14),ch))
    bk=lathe("buck",[(0,.04),(1.02,.04),(1.28,1.18),(1.34,1.20),(1.32,1.27),(1.24,1.24),(.98,.10),(0,.10)],mat("buckm","#FFC928",.35,coat=.5),60); wat=lathe("wt",[(0,WL),(1.14,WL)],mat("wtop","#4FB8FF",.05,spec=.9,coat=.6,alpha=.9,emit=.2),60); main=[ba,rg,*st,bk,wat]
    clw=Claw(R=1.08,col="#F2404F",h=1.62); torch=[]; fl=[]
    for d in(-1,1):
        o=[lathe("tb",[(0,-1.9),(.30,-1.9),(.34,-1.8),(.34,-.9),(.20,-.72),(0,-.72)],mat("tank","#22B8A0",.3,coat=.6),30),lathe("tn",[(0,-.74),(.11,-.74),(.11,-.28),(.17,-.24),(.17,0),(0,0)],ch,24)]; g=group("torch",o); torch.append(g)
        f=[lathe("fo",[(0,0),(.15,.06),(.21,.30),(.17,.62),(.08,.95),(0,1.12)],mat("flo","#FF8A1F",.5,emit=5.,alpha=.55),24),lathe("fi",[(0,0),(.11,.04),(.13,.20),(.08,.45),(0,.66)],mat("fli","#6FC3FF",.5,emit=8.,alpha=.8),20)]; [setattr(q,"parent",g) for q in f]; fl.append(f)
    drops=Swarm("drops",70,drop_m()); fr=[Friend("yellow",-2.0,3.1,.9,.9),Friend("pink",2.35,2.7,.9,.9,lean=.15)]
    ring2=ring("ring2",RR,RT,mat("cold","#B9C2D6",.25,metal=.8,spec=.7),96,28); ring2.location=(0,0,RT+.02); clo=box("cloth",(0,0,.005),(13.,16.,.02),mat("cloth","#F2557C",.95,sheen=.3),.0)
    jg=mat("jarg","#E4F6FF",.04,spec=.9,coat=1.,alpha=.22); jar=[lathe("jar",[(0,.02),(.92,.02),(1.06,.14),(1.08,.32),(1.08,1.72),(.98,1.98),(.84,2.08),(.84,2.36)],jg,64),lathe("jam",[(0,.08),(.90,.08),(1.0,.20),(1.02,.34),(1.02,1.56),(0,1.60)],mat("jam","#C4163A",.25,coat=.5,emit=.05),64),box("lab",(0,-1.075,.92),(1.1,.05,.72),mat("paper","#FBF4E4",.8),.02)]; h=heart(.24); h.location=(0,-1.115,.90); jar.append(h)
    lid=group("lid",[lathe("ld",[(0,.0),(.88,.0),(.95,.03),(.95,.42),(.88,.50),(0,.50)],mat("lidm","#F4F7FF",.22,metal=.55,coat=.5),64)]+[box("rb",(.955*math.cos(a),.955*math.sin(a),.23),(.05,.07,.34),mat("lidr","#F2404F",.35,coat=.4),.015,2) for a in np.arange(28)/28*math.tau]); [setattr(o.rotation_euler,"z",a) for o,a in zip([c for c in lid.children if c.name.startswith("rb")],sorted(math.atan2(c.location.y,c.location.x) for c in lid.children if c.name.startswith("rb")))]
    for c in lid.children:
        if c.name.startswith("rb"): c.rotation_euler.z=math.atan2(c.location.y,c.location.x)
    P=[(-5.5,.25,5.35),(-.75,.25,5.35)]+[(-.75+.6*math.sin(a),.25,4.75+.6*math.cos(a)) for a in np.linspace(.15,math.pi/2,10)]+[(-.15,.25,4.62)]; jar+=[mesh("tap",*tube(P,.22,20),ch)]; nz=lathe("nz",[(0,4.5),(.27,4.5),(.27,4.72),(.2,4.78)],ch,28); nz.location=(-.15,.25,0); jar.append(nz); kn=box("knob",(-1.35,.25,5.78),(.5,.5,.28),mat("hred","#FF3B3B",.3,coat=.6),.08); jar.append(kn)
    jw=mat("jet","#8AD6FF",.06,spec=.9,coat=.7,emit=.30); stream=mesh("stream",*tube([(0,0,i*.05) for i in range(24)],.12,12),jw); sp=Swarm("sp",60,drop_m()); steam=[ball("stm",(0,0,-60),.50,soft_mat("steam",a=.42),28) for _ in range(26)]; jar+=[stream]
def heart(r):
    u=np.linspace(0,math.tau,41)[:-1]; P=[(r*16*math.sin(a)**3/13,r*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/13) for a in u]; return slab("heart",P,.03,mat("mred","#F2303F",.5))
def pose(t):
    A=t<W0; B=W0<=t<J0; C=t>=J0; [show(o,A) for o in main]; show(ring2,B); show(clo,B); [show(o,C) for o in jar]; [show(o,C) for o in lid.children]
    h=sm(t,HEAT+.05,GLOW+.35-HEAT); k=lerp(1.,EXP,h); rg.location=(0,0,ZR); rg.scale=(k,k,k); I=hotm.node_tree.nodes["Principled BSDF"].inputs; c=mix3(lin("#A01000")[:3],lin("#FF4A00")[:3],sm(h,.25,.75)); I["Emission Color"].default_value=(*c,1); I["Emission Strength"].default_value=1.7*h*h*(1+.04*math.sin(23*t)); I["Base Color"].default_value=(*mix3(lin("#9AA3B5")[:3],lin("#7A1E04")[:3],h),1); I["Metallic"].default_value=.75*(1-h)
    # ball and claw
    zs=ZR+SEAT
    if t<PICK:
        u=t-T0; z=HI-.55 if u<0 else HI-.55-G_*u*u/2
        if t>HIT: w=t-HIT; z=zs+(.22*4*(w/.26)*(1-w/.26) if w<.26 else .05*4*((w-.26)/.13)*(1-(w-.26)/.13) if w<.39 else 0.)
        cz=HI-.55+.9*sm(t,HIT,.5)-(HI-.55+.9-zs)*sm(t,PICK-.55,.5) if t>HIT else HI-.55; op=sm(t,T0-.06,.12)*(1-sm(t,PICK-.10,.16))
    elif t<GO+.05: z=zs+(HI-zs)*sm(t,PICK+.10,.55); cz=z; op=0.
    else:
        u=t-GO-.05; z=HI-G_*u*u/2; b=.10+RB; cz=HI+.5*sm(t,GO+.3,.5); op=sm(t,GO+.0,.12)
        if z<WL+.55: u1=math.sqrt(2*(HI-WL-.55)/G_); q=t-GO-.05-u1; z=max(b,WL+.55-7.*q*math.exp(-1.4*q)*.55)
    ba.location=(0,0,z); ba.rotation_euler=(.3,0,.2); clw.pose((0,0,cz-.35),op,A)
    # water drops when the ball falls into the bucket
    u=t-GO-.05-math.sqrt(2*(HI-WL-.55)/G_); L=[]; R=[]
    if A and 0<u<.9:
        for i in range(70):
            a=rnd(i,1)*math.tau; c_=.5+1.2*rnd(i,2); vz=5.+6.*rnd(i,3); zz=WL+vz*u-G_*.72*u*u/2
            if zz>.05: L.append(((.95+c_*u)*math.cos(a),(.95+c_*u)*math.sin(a),zz)); R.append(.05+.06*rnd(i,4))
    drops.set(L,R if L else .05); wat.location.z=-.02+(.16*sm(u,0,.25) if u>0 else 0.)+(.03*math.sin(22*u)*math.exp(-3*u) if u>0 else 0.)
    for d,g,f in zip((-1,1),torch,fl):
        e=sm(t,HEAT-.35,.45)*(1-sm(t,GO-.45,.35)); x=d*(RR+.95+(1-e)*4.5); g.location=(x,-.85,ZR-.78); g.rotation_euler=(0,-d*math.radians(52),0) ; g.rotation_euler=(math.radians(-26),-d*math.radians(48),0)
        on=A and 0<e; [show(o,on) for o in g.children]; fire=A and e>.55; [show(o,fire) for o in f]; s_=(1+.14*math.sin(37*t+d))*(.4+.6*sm(e,.55,.4)); [setattr(o,"scale",(1+.08*math.sin(51*t),1+.08*math.sin(47*t),s_)) for o in f]
    for i,f in enumerate(fr):
        x,y=f.p[0],f.p[1]; lk=(0,0,z) if A else (0,0,2.)
        if C: x,y=((-2.35,.9),(2.55,1.0))[i]
        strain=C and i==1 and t<HOT+.3; f.pose(t,(x+(.05*math.sin(37*t) if strain else 0.),y),f.see(lk),-.3 if strain else .1 if GO-.3<t<GO+.5 else 1.,hop(t,GO+.75+.1*i,.42,.55)+hop(t,HIT+.02,.25,.15)+(hop(t,HOT+.75+.1*i,.42,.6)+hop(t,HOT+1.2+.1*i,.36,.35) if C else 0),[q+.5*i for q in(1.4,3.9,6.6,9.9,18.9,21.8,23.6)],closed=1. if strain and math.sin(5*t)>.2 else 0.,turn=(.15,-.15)[i],on=not B)
    # the jar
    if C:
        fl_=sm(t,J0+.35,.2); zt=2.34; n=np.linspace(4.5,max(zt+.50,4.5-14*max(0,t-J0-.35)**2),24); move(stream,tube(np.stack([-.15+.014*np.sin(9*n+30*t),.25-.10+0*n,n],1),.15*(1+.08*np.sin(7*n+38*t)),12)[0]); show(stream,t>J0+.40 and t<HOT+.62)
        o=HOT+.62; u=t-o; up=1.15*sm(u,0,.45)-.9*sm(u,.95,.4) if u>0 else 0.; x=1.55*sm(u,.45,.6) if u>0 else 0.; tw_=(.05*math.sin(37*t) if t<HOT-.1 else 0.)+(3.5*sm(t,HOT+.05,.6)); lid.location=(x,-.25*sm(u,.45,.6),zt-.02+up-(1.35 if False else 0.)); lid.rotation_euler=(0,.25*math.sin(math.pi*sm(u,.45,.6)),tw_*1.6)
        if u>.95: lid.location.z=lerp(zt-.02+1.15,.02,sm(u,.95,.35)); lid.location.x=1.55+.75*sm(u,.95,.35); lid.location.y=-.25-1.2*sm(u,.95,.35)
        L=[];R=[]
        if J0+.62<t<HOT+.62:
            for i in range(44): p=.42+.14*rnd(i,1); k_=math.floor(t/p+rnd(i,2)); v=(t/p+rnd(i,2)-k_)*p; a=rnd(i+44*k_,3)*math.tau; c_=1.0+1.2*rnd(i+44*k_,4); zz=zt+.55+1.4*v-14*v*v/2; L.append((-.15+(.2+c_*v)*math.cos(a),.15+(.2+c_*v)*math.sin(a),zz)); R.append(.04+.035*rnd(i,5))
        sp.set(L,R if L else .05)
    else: sp.set([],.05,False)
    for i,s_ in enumerate(steam):
        p=1.7+.5*rnd(i,1); v=((t/p+rnd(i,2))%1); on=C and J0+.9<t<HOT+1.3; show(s_,on); s_.location=(-.1+1.3*(rnd(i,3)-.5)*(1+v)+.15*math.sin(3*t+i),.3+.8*(rnd(i,4)-.5),2.9+2.1*v); q=(.5+1.3*v)*(1-v)**.5+.02; s_.scale=(q,q,q)
    if A: camera((.4*math.sin(.35*t),-15.4,9.6),(0,0,2.72),lerp(7.5,6.9,sm(t,HEAT,1.6)))
    elif B: z=sm(t,ZO-.05,.9)*.55+sm(t,HO-.1,1.0)*.45; camera((0,-5.2,15.),(0,0,.1),lerp(7.9,4.9,z))
    else: camera((.3*math.sin(.5*t),-16.,6.6),(0,0,2.3),7.4)
    anchor("c",(0,0,ZR)); anchor("rt",(RR+RT,0,ZR)); anchor("lf",(-RR-RT,0,ZR)); anchor("ir",(RR-RT,0,.19)); anchor("il",(-RR+RT,0,.19)); anchor("m",(0,0,.19)); anchor("lid",(0,0,2.9))
if __name__=="__main__": build(); run(pose)
