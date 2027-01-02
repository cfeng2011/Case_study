"""Ball or pin? How a bowling alley sends back only the ball: pins slip through a gap, the ball is too fat, a big wheel rolls it up, a belt shoots it home under the lane.
Places: the lane at x=0, the ball return at x=100, the machine at x=200, under the lane from x=320. The strike and the sweep are a computed simulation (b3/bowlsim.py)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from bowling import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q_=lambda k,d=0.: B_.get(k,d); E_=["pns","onl","how","oa","ob","oc","cd","go","a_","gap","slm","thr","fat","grb","rol","blt","und","mel","isb","total"]
pns,onl,how,oa,ob,oc,cd,go,a_,gap,slm,thr,fat,grb,rol,blt,und,mel,isb,total=[Q_(k,1e6) for k in E_]
CO,CH,C2,CU,CX,CI=onl-.14,how-.14,a_-.12,blt-.14,mel-.14,isb-.10
bk=[1.9,4.4,6.7,9.3,11.8,14.1,16.9,19.3,21.7,24.9,27.3,30.1]; cl=lambda t,d=0.: 1. if any(abs(t-x-d)<.07 for x in bk) else 0.
XR,XM,XU=100.,200.,320.
# ---- the machine: a big ring that turns around its face
ZC,RI,RO=3.6,3.0,3.38; RHO=RI-RB      # middle of the ring, its inner and outer radius, the way of the middle of the ball
pt=lambda r,a,y=0.: (XM+r*math.cos(a),y,ZC+r*math.sin(a))
def ringmesh():
    """broad ring around the y axis: painted outside, rubber with grooves inside"""
    n=144; y0,y1=-.95,.95; P=[(RO,y1),(RO,y0+.10),(RO-.07,y0),(RI+.07,y0),(RI,y0+.08),(RI,y1)]; k=len(P); V=[(r*math.cos(a),y,r*math.sin(a)) for a in np.arange(n)/n*TAU for r,y in P]; F=[]; M=[]
    for i in range(n):
        j=(i+1)%n
        for q in range(k-1): F.append((i*k+q,i*k+q+1,j*k+q+1,j*k+q)); M.append((1+(i//3)%2) if q==4 else 0)
    return crisp(mesh("ringm",V,F,[mat("ringo","#FF8A1F",.32,spec=.5,coat=.5),mat("rub1","#4A3326",.9),mat("rub2","#8A6244",.9)],None,M),40)
def trough():
    xs=np.linspace(-3.6,3.6,37); ys=np.linspace(-7.4,-.98,9); V=[]; T=[]; F=[]; z=lambda x,y: .62+(4.4-math.sqrt(4.4**2-x*x))*.9+.16*(-.98-y)
    for y in ys:
        for x in xs: V.append((x,y,z(x,y)))
    m=len(xs)
    for i in range(len(ys)-1):
        for j in range(m-1): F.append((i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j))
    M=[(j//2)%2 for i in range(len(ys)-1) for j in range(m-1)]; o=mesh("trough",V,F,[mat("tr1","#7C8BB0",.40,metal=.2,spec=.5),mat("tr2","#93A2C6",.40,metal=.2,spec=.5)],None,M); return o,z
def arc(name,r,y,a0,a1,rr,m): return mesh(name,*tube([(r*math.cos(a),y,r*math.sin(a)) for a in np.linspace(a0,a1,60)],rr,12),m)
A0,A1=rad(-90),rad(66)      # where the ball gets stuck, where it leaves the ring
def build():
    global ST,pins,bal,eyes,sweep,mbal,fr,bb2,ring_,tro,tz,hub,hubf,lamp,mpins,rods,bolts,mel_,gapa,belt,pul,ub,ufr,upn,ulig,strp,rbal,hood,rpins,ties
    party.RX=-.36; reset("#4A3FB0",.62,expo=.30); sun("sun",(.30,.62,-.80),2.2,9,"#FFF1DC"); sun("fil",(-.5,.7,-.25),.9,20,"#BFD0FF")
    # the lane
    ST=Strike(D_+"/sim/strike.npz"); alley(); pins=[Pin()]; pins+=[Pin(pins[0]) for _ in range(9)]; bal=BBall(); eyes=Face(1.55); eyes.m.data.materials[0]=mat("mlight","#8FE8FF",.5,emit=1.); eyes.o.data.materials[0]=mat("mlight")
    sweep=box("sweep",(0,0,0),(8.2,.30,1.7),mat("swm","#FFD23F",.4,coat=.3),.10); area("al",(0,-9,14),(0,1,0),8,900,"#FFF4E0"); area("al2",(-7,-16,6),(0,2,2),6,420,"#FF9AD2")
    # the ball return: a hood with a dark mouth, two rails, two balls that wait
    f=mat("rfl","#6B5AE0",.45,coat=.2); box("rfloor",(XR,0,-1.1),(40,40,.2),f); box("rwall",(XR,7.2,6),(40,.3,16),mat("rwall","#3A2E96",.6)); [box("rstripe",(XR+x,7.0,6),(1.0,.1,16),mat("rstr","#4A3DB4",.6)) for x in range(-18,19,3)]
    hm=mat("hoodm","#F2404F",.28,coat=.6,spec=.5); hood=[box("hood",(XR,2.9,.95),(3.5,3.4,3.9),hm,.62,8),ball("hmouth",(XR,1.22,.95),1.13,mat("dark"),40,(1,.02,1)),hoop("hrim",1.16,.13,mat("hrm","#FFD23F",.3,coat=.5))]; hood[2].location=(XR,1.20,.95)
    rl=mat("railm","#FFD23F",.25,metal=.45,spec=.6,coat=.3); [rod("rrail",(XR+q*.46,1.3,-.02),(XR+q*.46,-6.6,-.30),.10,rl) for q in(-1,1)]; [rod("rleg",(XR+q*.46,y,-.1),(XR+q*.46,y,-1.1),.07,rl) for q in(-1,1) for y in(-1.,-4.)]; rod("rstop",(XR-.6,-6.5,.1),(XR+.6,-6.5,.1),.10,hm)
    rbal=[BBall("swirl"),melon(),BBall(None,"#FF9A4D",name="bo")]; fr=[Friend("mint",XR-2.55,.3,0,1.05,hat=None),Friend("yellow",XR+2.55,.1,0,1.05,hat=None)]
    area("rl",(XR-4,-9,13),(XR,0,0),6,950,"#FFF1DC"); area("rl2",(XR+6,-8,7),(XR,1,1),6,420,"#B9D0FF")
    # the machine
    box("mwall",(XM,2.3,4),(40,.2,30),mat("mwallm","#35459A",.6)); [box("mst",(XM+x,2.15,4),(.5,.1,30),mat("mstm","#3F51AE",.6)) for x in range(-18,19,3)]; ball("mvoid",(XM,2.12,ZC),RO+.25,mat("dark"),64,(1,.012,1)); box("mfl",(XM,-4,-2.2),(40,16,.2),mat("mflm","#2A3580",.6))
    ring_=ringmesh(); ring_.location=(XM,0,ZC); bolts=[ball("bolt",(0,0,0),.10,mat("boltm","#FFF3D0",.3,coat=.4),14) for _ in range(18)]
    gold=mat("goldm","#FFD23F",.22,metal=.55,spec=.6,coat=.4); rods=[arc("rodb",1.80,.85,rad(-170),A1,.075,gold),arc("rodf",1.27,-.25,rad(-35),A1,.07,gold)]; [setattr(o,"location",(XM,0,ZC)) for o in rods]
    tro,tz=trough(); tro.location=(XM,0,0); [box("tside",(XM+q*3.75,-4.1,1.6),(.3,6.6,2.6),mat("tsid","#52619A",.45,metal=.2),.08) for q in(-1,1)]; box("tfront",(XM,-7.5,-.2),(7.8,.3,3.0),mat("tsid"),.08)
    hub=lathe("hub",[(0,-.45),(.95,-.45),(1.08,-.32),(1.10,.2),(0,.2)],mat("hubm","#4FD1B5",.35,coat=.4,spec=.4)); hub.rotation_euler=(-math.pi/2,0,0); hub.location=(XM,-.55,ZC); hubf=Face(1.15); lamp=ball("lamp",(XM,-.55,ZC+1.22),.17,mat("lampm","#FF4D5E",.3,emit=.8,coat=.4)); rod("lst",(XM,-.55,ZC+1.0),(XM,-.55,ZC+1.2),.06,gold); [rod("spoke",(XM,1.4,ZC),(XM+1.6*math.cos(b),2.1,ZC+1.6*math.sin(b)),.12,mat("spk","#7F8CB8",.5)) for b in(.5,2.6,4.7)]
    for q in(-1,1): mesh("xrail",*tube([tuple(np.array(pt(RHO,A1,0.))+np.array([2.6*e+3.*e*e,-4.2*e,.9*e-3.2*e*e-.92])+q*np.array([.34,.28,0])) for e in np.linspace(.03,1.15,24)],.08,12),gold)
    mpins=[Pin(pins[0]) for _ in range(5)]; mbal=BBall(); mel_=melon(); gapa=[mesh("gapa",*tube([((RI+1.87)/2*math.cos(a),0,(RI+1.87)/2*math.sin(a)) for a in np.linspace(rad(-128),rad(-52),24)],.50,14),mat("gapg","#FFE45C",.5,emit=1.3,alpha=.55))]; gapa[0].location=(XM,1.2,ZC)
    area("ml",(XM-5,-10,13),(XM,0,3),6,1150,"#FFF1DC"); area("ml2",(XM+7,-8,4),(XM,0,3),6,420,"#B9D0FF")
    # under the lane: cut open, the lane on top, the track below
    L=120.; lm=mat("ulane","#E9BE7F",.35,coat=.4); box("ul",(XU,1.0,-.17),(L,6.,.34),lm); box("ul2",(XU,1.02,-.44),(L,6.,.20),mat("ul2m","#A8713E",.6)); [box("ulg",(XU+x,-2.02,-.17),(.05,.04,.34),mat("ulgm","#B98A54",.6)) for x in np.arange(-L/2,L/2,2.4)]
    box("uback",(XU,3.2,-1.9),(L,.3,2.9),mat("ubackm","#232A66",.7)); [box("ubs",(XU+x,3.0,-1.9),(.34,.14,2.9),mat("ubsm","#3A46A0",.6)) for x in np.arange(-L/2,L/2,3.2)]; box("ufl",(XU,1.,-5.2),(L,6.,3.9),mat("uflm","#4B3A8C",.8)); [box("ust",(XU+x,-2.03,-4.2-1.3*((i*.618)%1)),(.9+.8*((i*.37)%1),.06,.26),mat("ustm","#5E4BA6",.8),.06) for i,x in enumerate(np.arange(-L/2,L/2,1.7))]
    [rod("urail",(XU-L/2,y,-3.02),(XU+L/2,y,-3.02),.085,rl) for y in(-.62,.30)]; [box("utie",(XU+x,-.16,-3.16),(.22,1.5,.12),mat("utm","#8792BC",.5)) for x in np.arange(-L/2,L/2,1.6)]
    box("uwall",(XU,9,6),(L,.3,20),mat("uwallm","#5B49C8",.7)); [box("uws",(XU+x,8.8,6),(1.2,.1,20),mat("uwsm","#6A57DA",.7)) for x in np.arange(-L/2,L/2,4.)]
    ub=BBall(); ufr=[Friend(n,XU+x,.8,RBZ,1.,hat=None) for n,x in(("yellow",2.6),("pink",-3.4),("green",-9.2),("mint",-14.6),("orange",-20.2),("yellow",-25.8),("pink",-31.4))]; upn=[Pin(pins[0]) for _ in range(4)]; ulig=area("ulig",(XU,-9,-3.4),(XU,0,-2.0),4,620,"#FFF1DC")
    pul=[lathe("pul",[(0,-.5),(.42,-.5),(.42,.5),(0,.5)],mat("pulm","#FFD23F",.35,coat=.4)) for _ in(0,1)]; [setattr(o,"rotation_euler",(math.pi/2,0,0)) for o in pul]; belt=beltmesh(); belt.location=(XU,-.16,0)
RBZ=1.0
BX=(1.0,6.4); BZ=-.98      # the two pulleys of the belt, height of their middle
def beltmesh():
    x0,x1=BX; r=.50; w=.50; n=150; P=[]; 
    L=2*(x1-x0)+TAU*r
    for i in range(n):
        s=i/n*L
        if s<x1-x0: P.append((x0+s,BZ-r))
        elif s<x1-x0+math.pi*r: a=(s-(x1-x0))/r; P.append((x1+r*math.sin(a),BZ-r*math.cos(a)))
        elif s<2*(x1-x0)+math.pi*r: P.append((x1-(s-(x1-x0)-math.pi*r),BZ+r))
        else: a=(s-2*(x1-x0)-math.pi*r)/r; P.append((x0-r*math.sin(a),BZ+r*math.cos(a)))
    V=[(x,q*w,z) for x,z in P for q in(-1,1)]; F=[]; M=[]
    for i in range(n): j=(i+1)%n; F.append((2*i,2*i+1,2*j+1,2*j)); M.append(0)
    o=mesh("belt",V,F,[mat("blt1","#1E2444",.6),mat("blt2","#F2404F",.5)],None,M); m=o.modifiers.new("s","SOLIDIFY"); m.thickness=.07; return o
def pose(t):
    wob=.03*math.sin(t*.6); rx,rz=0.,0.
    A=t<CO or CH<=t<C2; R=CO<=t<CH or t>=CI; MC=C2<=t<CU or CX<=t<CI; U=CU<=t<CX
    # ---- the lane
    if A:
        party.RX=-.30; ts=.0375+(t-.26)*.46 if t<1.25 else .0375+.99*.46+(t-1.25)*max(.5,(2.2-.493)/max(.5,CO-.25-1.25)); ts=min(ts,2.55); P,Q=ST.at(ts); dead=t>=CH
        for i,p in enumerate(pins): p.pose(tuple(P[i]),[float(v) for v in Q[i]],(.15*math.sin(i),-.9) if t<.32 else (0,0),t<1.6 or True,not dead and P[i,2]>-1.6)
        bal.pose(tuple(P[10]),quat(Q[10]),on=not dead and P[10,2]>-1.5,face=False)
        y=float(np.interp(ts,[.9,1.15,2.1],[-2.6,-2.6,7.3])); z=float(np.interp(ts,[.9,1.15],[6.,1.05])); sweep.location=(0,y,z); show(sweep,ts>.9 and not dead)
        k=sm(t,CH+.25,.25); lk=(.8*math.sin((t-CH)*3.1),-.2) if t<oa-.1 else ((-.9,-.6) if t<ob else (0.,-.8) if t<oc else (.9,-.6) if t<cd else (.9*math.sin((t-cd)*5),.1)); eyes.pose((0,8.6,2.45),1.75,lk,-.1,cl(t) if k>=1 else 1-k,t>=CH+.2,up=-.20,oh=t>=oc)
    for p in pins if not A else []: p.pose((0,0,-50),on=False)
    if not A: bal.pose((0,0,-50),on=False); eyes.pose((0,0,-50),1.75,on=False); show(sweep,False)
    # ---- the ball return
    b0,mm,b1=rbal
    if R:
        party.RX=-.46; t0=CO if t<CH else CI; me=t>=CI; o,x=(mm,b0) if me else (b0,mm); w=lambda d: -6.5+1.0+d*1.72
        v=(t-t0-(.10 if not me else .05)); y=3.2-7.6*v if v>0 else 3.2; stop=w(1); q=(3.2-stop)/7.6; hit=max(0.,v-q); y=stop+(.25*math.exp(-6*hit)*abs(math.sin(9*hit)) if v>=q else 0) if v>=q else y; zz=RB+.02-.26*(1.3-min(1.3,y))/7.9+.08; up=hop(t,t0+.62,.45,.55)
        o.pose((XR,y,zz+.16+up*.55),Matrix.Rotation((stop-y)/RB,3,Vector((1,0,0))),(0,-.2) if not me else (.5*math.sin(t*2.2),-.1),1.,cl(t,.05),y<2.6,up=-.44); x.pose((0,0,-50),on=False)
        b1.pose((0,0,-50),on=False) if me else b1.pose((XR,w(0)-.10*math.exp(-5*hit)*math.sin(14*hit)*(1 if v>=q else 0),RB-.12+.0),None,(0,.5),.9 if not me else .1,cl(t,.3),True,up=-.44)
        for i,f in enumerate(fr):
            g=t-t0; look=f.see((XR,y,.8)); sad=me and g>.28
            f.pose(t,(f.p[0],f.p[1],-.0),look,1. if not sad else -.35 if i else .9,(hop(t,t0+.30+.12*i,.42,.75)+hop(t,t0+1.0+.12*i,.4,.45)) if not me else (hop(t,t0+.34,.30,.35) if i else hop(t,t0+.7,.4,.6)+hop(t,t0+1.3,.4,.5)),(),cl(t,.1*i) if not(sad and i and g<1.6) else 0.)
    else: [o.pose((0,0,-50),on=False) for o in rbal]; [f.pose(t,(f.p[0],f.p[1],-60),on=False) for f in fr]
    # ---- the machine
    if MC:
        sh=.022*math.sin(t*97)*(1 if t>=gap else .3); tro.location=(XM,0,sh); turn=.55*(t-C2)+(1.55-.55)*max(0,t-grb)*(1 if t<CX else 0)+(1.55*(t-CX) if t>=CX else 0); ring_.rotation_euler=(0,-turn,0)
        for i,b in enumerate(bolts): a=turn+i*TAU/18; b.location=pt((RI+RO)/2,a,-.95); show(b,True)
        show(gapa[0],False)
        # pins: one after the other slides to the ring and through the gap
        T0=[slm-.25,slm+.35,thr-.05,thr+.38,thr+.80]; X=[0.,.62,-.55,.25,-.2]; G=[.9,-1.2,1.0,-.6,1.3]
        for i,p in enumerate(mpins):
            u=(t-T0[i])/1.05; on=0<=u<1 and t<CX
            if not on: p.pose((0,0,-50),on=False); continue
            y=lerp(-6.6,4.0,u**1.25); k=sm(u,.08,.42); ro=G[i]*(1-k); x=X[i]*(1-.55*sm(u,.2,.5)); z=max(tz(x,min(y,-.98)),ZC-math.sqrt(RI**2-x*x)) if y>-1.2 else tz(x,y); z+=.50+abs(sh)+.12*abs(math.sin(u*14))*(1-k)
            M=Matrix.Rotation(ro,3,"Z")@Matrix.Rotation(rad(-88),3,"X"); q=M.to_quaternion(); p.pose((XM+x,y,z),tuple(q),(0,.6),True,y<2.05+1.2,True)
        # the ball (or the melon): too fat, then rolled up along the two golden rods
        def ride(o,t0,tg,quick=1.):
            u=(t-t0)/.62
            if u<=0: o.pose((0,0,-50),on=False); return None
            if t<tg+.05 or u<1:
                y=lerp(-7.,0.,min(1,u)**1.1); y-=.55*math.exp(-5*max(0,t-t0-.62))*abs(math.sin(11*max(0,t-t0-.62))); z=max(ZC-math.sqrt(max(0,RI**2-0)),0)+RB if y>-.98 else tz(0,y)+RB; z=max(z,tz(0,min(y,-.98))+RB); c=(XM,y,z+sh); roll=Matrix.Rotation((y)/RB,3,Vector((-1,0,0))); ho=max(0,1-abs(t-t0-.68)/.10)*.16; o.pose(c,roll,(0,.6) if t<tg-.3 else (.6,.3),.2 if t>t0+.55 else 1.,cl(t),True,up=-.42,oh=t0+.56<t<t0+1.15,sq=1-ho); return c
            a=A0+(A1-A0)*min(1.,quick*(t-tg-.05)/1.28)**1.15; c=list(pt(RHO,a,0.)); ex=max(0.,quick*(t-tg-.05)-1.28)
            if ex>0: c=[c[0]+2.6*ex+3.*ex*ex,c[1]-4.2*ex,c[2]+.9*ex-3.2*ex*ex]
            o.pose(tuple(c),Matrix.Rotation((a-A0)*RHO/RB*1.,3,Vector((0,1,0))),(.5*math.cos(a+1.2),.9),1.,cl(t),True,up=-.42); return c
        if t<CX: c=ride(mbal,fat-.34,grb); mel_.pose((0,0,-50),on=False)
        else: c=ride(mel_,CX-.28,CX+.72,1.25); mbal.pose((0,0,-50),on=False)
        # the face in the middle
        lo=(0,-.9); tgt=c if c else None; dz=cl(t,.15); up=0.; shr=0.; y0=-.55
        if t<gap: k=t-a_; look=(.9*math.sin(k*4.4),.75); mood=-.15; shr=.16*math.sin(min(1,max(0,k/.5))*math.pi); oh=False
        elif t<fat-.3: look=(.15*math.sin(t*2),-1.); mood=.7; oh=False
        else: d=np.array(tgt if tgt else (XM,0,0))-np.array((XM,-.6,ZC)); n=np.hypot(d[0],d[2])+1e-6; look=(float(d[0]/n),float(d[2]/n)); mood=1. if t>grb or t>=CX+.7 else .2; oh=False
        hz=ZC+shr; hub.location=(XM,y0,hz); hub.scale=(1+.25*shr,1-.35*shr,1); hubf.pose((XM,y0-.45+.78*1.02/1.18*1.18,hz),1.18,look,mood,dz,True,up=-.20,oh=oh); lamp.location=(XM,y0,hz+1.25); I=mat("lampm").node_tree.nodes["Principled BSDF"].inputs; I["Emission Strength"].default_value=.3+1.2*(math.sin(t*9)>0)
    else:
        [p.pose((0,0,-50),on=False) for p in mpins]; mbal.pose((0,0,-50),on=False); mel_.pose((0,0,-50),on=False); hubf.pose((0,0,-50),1.,on=False); [show(b,False) for b in bolts]; show(gapa[0],False)
    # ---- under the lane
    if U:
        party.RX=-.12; k=t-CU; v0=4.2; tb=.95; x=9.2-v0*k-.5*6.*k*k if k<tb else None
        if x is None: x1=9.2-v0*tb-3.*tb*tb; v1=v0+6*tb; x=x1-v1*(k-tb)-.5*5.*min(k-tb,.6)**2-5.*.6*max(0,k-tb-.6)
        c=(XU+x,-.16,-2.05); ub.pose(c,Matrix.Rotation(x/RB,3,Vector((0,1,0))),(-.9,0.),1.,cl(t),True,up=-.05)
        s_=(t*9.)%1.; n=len(belt.data.polygons); mi=np.zeros(n,np.int32); ph=int(t*190)%15
        for i in range(n): mi[i]=1 if (i+ph)%15<4 else 0
        belt.data.polygons.foreach_set("material_index",mi); belt.data.update(); show(belt,True)
        for o,q in zip(pul,BX): o.location=(XU+q,-.16,BZ); show(o,True)
        for f in ufr: h=max(0,1-abs(x-(f.p[0]-XU)+.6)/2.4); f.pose(t,tuple(f.p),f.see((c[0],-3.5,c[2])) if abs(x-(f.p[0]-XU))<9 else (.8,-.6),1.,hop(t,t,1.,0.)+.55*math.sin(h*math.pi/2)**2,(),cl(t))
        rx=x; ulig.location=(XU+x,-9,-3.4)
        for i,p in enumerate(upn): p.pose((XU+5.6+1.5*i,.6+.9*(i%2),COM+.0),(1,0,0,0),(-.5,-.8),False,True)
    else: ub.pose((0,0,-50),on=False); [f.pose(t,(f.p[0],f.p[1],-60),on=False) for f in ufr]; show(belt,False); [show(o,False) for o in pul]; [p.pose((0,0,-50),on=False) for p in upn]
    # anchors
    if MC: anchor("gapp",pt((RI+1.87)/2,rad(-90),.9)); anchor("g0",pt(1.87,rad(-90),.85)); anchor("g1",pt(RI,rad(-90),.85)); anchor("gapt",pt(RI,rad(-90),-.9)); anchor("hubp",(XM,-1.,ZC)); anchor("bm",tuple(c) if c else (XM,0,ZC-RHO)); anchor("pinp",(XM+.0,-3.2,tz(0,-3.2)+.5))
    if R: anchor("rb",(XR,y,1.0)); anchor("frr",tuple(fr[1].at)); anchor("frl",tuple(fr[0].at))
    if U: anchor("ub",(XU+x,-.16,-2.05))
    if A: anchor("dark",(0,7,2.5))
    # ---- the camera
    if A:
        k=sm(t,0,1.5); k2=sm(t,CH,1.1) if t>=CH else 0.; c=np.array([0,lerp(1.0,1.8,k),lerp(2.2,2.4,k)]); w=9.4+1.0*k; el=rad(17); yw=rad(-6+6*k)
        if t>=CH: c=np.array([0,5.0,2.3]); w=11.0-1.6*k2; el=rad(14); yw=wob
        D=24.
    elif R: me=t>=CI; k=sm(t,CI if me else CO,1.); c=np.array([XR,-1.0,.75]); w=7.7-.4*k; el=rad(27); yw=rad(-8 if not me else 8)*(1-.5*k); D=24.
    elif MC:
        D=28.; el=rad(27); yw=rad(-7)+wob; c=np.array([XM,-1.0,3.0]); w=8.6
        if t<gap: k=sm(t,C2,.35); w=6.9+.4*k; c=np.array([XM,-.6,3.45]); el=rad(18)
        elif t<CX: k=sm(t,gap-.1,.55)-sm(t,grb-.1,.7); w=8.5-1.15*k; c=np.array([XM,-1.0,3.15-.10*k]); el=rad(27-3*k); yw=rad(-7+3*k)+wob
        else: w=8.3; c=np.array([XM,-1.0,3.05])
    else: k=sm(t,CU+.35,1.0); c=np.array([XU+lerp(5.2,rx-.9,k),0,-.55]); w=8.4; el=rad(9); yw=wob; D=24.
    camera(tuple(c+D*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(c),w)
if __name__=="__main__": build(); run(pose)
