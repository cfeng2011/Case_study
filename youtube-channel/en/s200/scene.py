"""A boat of one ton and one bucket of water. Cut view: the pool around the boat shrinks to a dock of the boat's own shape, the water level stays, so the boat floats on a thin layer. Then a giant ship and three trucks."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from places import *
from water import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
GO=Q("go",7.5); W0=Q("feel",10.5)-.28; TC=Q("touch",13.2)-.1; BD=Q("build",15.)-.15; TH=Q("thin",18.)-.20; X0=Q("giant",21.5)-.28; TK=Q("trucks",24.)-.15
CX=200.; SX=400.; HW=1.55; DP=1.25; FB=.80; LB=2.7; GAP=.10; WP,DPP=7.2,2.3; LAND=.36
def sect(s):
    """how wide, how deep and how high the hull is at s (-1 bow .. 1 stern)"""
    return ((1-abs(s)**2.6)**.75 if s<0 else 1-.20*s*s),(1-.38*s*s if s<0 else 1-.15*s*s),(1+.75*s*s if s<0 else 1+.18*s*s)
def hullv(a,b,m=22,n=40,inn=0.):
    """hull between s=a and s=b, along y"""
    V=[]
    for s in np.linspace(a,b,m):
        w,d,f=sect(s); w=max(w*HW-inn,.012); d=d*DP-inn; f=f*FB
        for q in np.linspace(-1,1,n):
            if abs(q)>.72: u=(abs(q)-.72)/.28; x=w*(1+.10*u); z=f*u
            else: th=q/.72*math.pi/2; x=w*abs(math.sin(th))**.8; z=-d*abs(math.cos(th))**.9
            V.append((x*(1 if q>=0 else -1),s*LB,z))
    return np.array(V),[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(m-1) for j in range(n-1)]
def boat(name,a=-1.,b=1.):
    """cut: a=0. Its middle at y=0, water line at z=0, bow to -y"""
    n=40; V,F=hullv(a,b); rd=mat("hr","#E5323F",.35,coat=.6); wt=mat("hw","#F7F4EC",.45,coat=.3); wd=mat("plank",rough=.55,tex="oak",rep=(.3,1.),coat=.2); bl=mat("hb","#8E4F27",.45,coat=.4); mi=[0 if max(V[i][2] for i in f)<.16 else 1 for f in F]; o=[mesh("ho",V,F,[rd,wt],mi=mi)]; Vi,_=hullv(a,b,inn=.13); m=len(V)
    o.append(mesh("hi",Vi,[f[::-1] for f in F],wd)); rim=[i*n+j for i in range(22) for j in(0,n-1)]
    R_=np.concatenate([V[[i*n for i in range(22)]],Vi[[i*n for i in range(22)]],V[[i*n+n-1 for i in range(22)]],Vi[[i*n+n-1 for i in range(22)]]]); o.append(mesh("rim",R_,[(i,i+1,22+i+1,22+i) for i in range(21)]+[(44+i,66+i,66+i+1,44+i+1) for i in range(21)],bl)); [o.append(mesh("rt",*tube([tuple(p) for p in R_[k:k+22]],.075,10),bl)) for k in(0,44)]
    for k,i in(((1,21),) if a<0 else ((1,0),(1,21))):      # the cut face, the stern
        o.append(mesh("cut",np.concatenate([V[i*n:i*n+n],Vi[i*n:i*n+n]])+np.array([0,-.004 if i==0 else 0,0]),[(j,j+1,n+j+1,n+j) for j in range(n-1)],mat("cutw","#F3CE95",.6) if i==0 else wt))
    w,d,f=sect(1.); tr=[(V[21*n+j][0],V[21*n+j][1],V[21*n+j][2]) for j in range(n)]; o.append(mesh("stern",tr,[tuple(range(n))],wt,smooth=False)); o+=[box("seat",(0,y,.10),(2.75*sect(y/LB)[0],.42,.10),wd,.03) for y in((1.55,) if a>=0 else (-1.1,.35,1.7))]
    o+=[lathe("mast",[(0,-1.0 if a<0 else .2),(.07,-1.0 if a<0 else .2),(.055,3.1),(0,3.1)],wd,16)]; o[-1].location=(0,1.15 if a>=0 else -.35,0); fl=mesh("flag",[(0,0,0),(1.05,0,-.30),(0,0,-.62)],[(0,1,2)],mat("flg","#FFC928",.6,emit=.1),smooth=False); fl.location=(.06,1.15 if a>=0 else -.35,3.05); o.append(fl); return group(name,o)
def hsec(v):
    """outline of the hull in the cut, v -1..1 from water line to water line"""
    th=v*math.pi/2; return (HW*abs(math.sin(th))**.8*(1 if v>=0 else -1),-DP*abs(math.cos(th))**.9)
NV=81; VV=np.sign(np.linspace(-1,1,NV))*np.abs(np.linspace(-1,1,NV))**1.0; HS=np.array([hsec(v) for v in VV])
def offset(g):
    T=np.gradient(HS,axis=0); N=np.stack([T[:,1],-T[:,0]],1); N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; N*=np.where((N*np.stack([HS[:,0],HS[:,1]+.4],1)).sum(1)<0,-1,1)[:,None]; N[0]=(-1,0); N[-1]=(1,0); return HS+g*N
def pool(w=WP,d=DPP): return np.array([(w*(1 if v>0 else -1),-d*(1-(abs(v)-.75)/.25)) if abs(v)>=.75 else (w*v/.75,-d) for v in VV])
OUT=pool(11.,10.)
def dockv(k,g,deep=0.):
    """k: 0 wide pool .. 1 the boat's own shape"""
    C=pool()*(1-k)+(offset(g)+np.array([0,-deep]))*k; C[0,1]=C[-1,1]=0; yb=lerp(7.,LB+.06,k); y=-.02; f=lambda P,y_: [(p[0],y_,p[1]) for p in P]; cx=C[-1,0]
    V=f(C,y)+f(OUT,y)+f(C,yb)+[(s*q,yy,zz) for s in(-1,1) for q,yy,zz in((cx,y,0),(cx,y,LAND),(11.,y,LAND),(11.,y,0),(cx,yb,0),(cx,yb,LAND),(11.,12.,LAND),(cx,12.,LAND))]; return np.array(V),C,yb
def dockf():
    n=NV; F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; M=[0]*(n-1); F+=[(i,2*n+i,2*n+i+1,i+1) for i in range(n-1)]; M+=[1]*(n-1); F.append(tuple(range(2*n,3*n))); M.append(1); b=3*n
    for s in(0,1): q=b+8*s; F+=[(q,q+1,q+2,q+3),(q,q+4,q+5,q+1),(q+1,q+5,q+7,q+6,q+2)]; M+=[0,1,2]
    F.append((b+5,b+13,b+15,b+7)); M.append(2); F.append((b+4,b+12,b+13,b+5)); M.append(1); return F,M
def waterv(C,yb,lev,dz=0.):
    """the water between the hull (moved by dz) and the walls C, up to the level lev"""
    H=HS+np.array([0,dz]); H=np.stack([H[:,0],np.minimum(H[:,1],lev)],1); D=np.stack([C[:,0],np.minimum(C[:,1],lev)],1); y=-.03; V=[(p[0],y,p[1]) for p in H]+[(p[0],y,p[1]) for p in D]; cx=C[-1,0]; ys=np.linspace(y,LB,10)
    for q in ys: w=sect(max(0,q/LB))[0]*HW; V+=[(-cx,q,lev),(-w,q,lev),(w,q,lev),(cx,q,lev)]
    V+=[(-cx,yb,lev),(cx,yb,lev)]; return np.array(V)
def waterf():
    n=NV; F=[(i,n+i,n+i+1,i+1) for i in range(n-1)]; b=2*n
    for i in range(9): p=b+4*i; F+=[(p,p+1,p+5,p+4),(p+2,p+3,p+7,p+6)]
    p=b+36; F.append((p,p+3,p+5,p+4)); return F
def bucket(): 
    m=mat("bk","#FFC928",.35,coat=.6); o=[lathe("bb",[(0,.02),(.50,.02),(.53,.06),(.70,1.10),(.74,1.12),(.74,1.17),(.68,1.17),(.50,.10),(0,.10)],m,56)]; h=mesh("bh",*tube([(.72*math.cos(a),0,1.12+.62*math.sin(a)) for a in np.linspace(.12,math.pi-.12,18)],.03,8),mat("chrome")); return group("bucket",o+[h]),h
def truck(c):
    dk=mat("dk2","#26304A",.5); bl=mat("tk","#37A6FF",.28,coat=.8); m=mat("tc"+c,c,.35,coat=.6); O=[box("ch",(0,0,.36),(3.1,.80,.16),dk,.03),box("cab",(-1.18,0,.92),(.74,.98,1.0),m,.12,4),box("wn",(-1.40,0,1.10),(.36,1.0,.40),mat("win2","#BDEBFF",.1,coat=.8),.05)]; t=lathe("tank",[(0,-1.12),(.44,-1.12),(.52,-1.02),(.52,1.02),(.44,1.12),(0,1.12)],bl,40); t.rotation_euler=(0,math.pi/2,0); t.location=(.50,0,1.0); O.append(t); O.append(box("tl",(.50,0,1.53),(1.5,.30,.08),dk,.02)); d=ball("dr",(.50,-.52,1.0),.18,mat("wht","#FFFFFF",.4,emit=.2),18,(1,.25,1.25)); O.append(d)
    for x in(-1.15,.35,1.15):
        for y in(-.42,.42): w=lathe("w",[(0,-.11),(.24,-.11),(.28,-.07),(.28,.07),(.24,.11),(0,.11)],dk,28); w.rotation_euler=(math.pi/2,0,0); w.location=(x,y,.28); h=lathe("wc",[(0,-.125),(.12,-.125),(.12,.125),(0,.125)],mat("chrome"),18); h.rotation_euler=(math.pi/2,0,0); h.location=(x,y,.28); O+=[w,h]
    return group("truck",O)
def build():
    global A,ba,bk,frA,spl,B,bc,dock,wat,frB,bk2,stream,coin,C_,fleet,big,cm
    reset("#9ED8FF",.85,expo=.14); sun("sun",(.42,.75,-.95),3.6,5,"#FFF1D8"); mat("chrome","#DDE4EE",.20,metal=.95,spec=.7); wd=mat("pier",rough=.6,tex="oak",rep=(.25,1.)); sea=mat("sea","#2C9BE8",.10,spec=.8,coat=.6); cm=mat("cloud","#FFFFFF",1.,emit=.45); rg=np.random.default_rng(6); lo=lambda: set(bpy.context.scene.objects)
    k=lo(); [box("pl",(-12+1.05*i,1.0,-.14),(1.0,11.,.28),wd,.03,2,.12) for i in range(24)]; [lathe("pp",[(0,-4),(.28,-4),(.28,.55),(.20,.66),(0,.66)],mat("walr",rough=.45,tex="walnut",rep=(.35,1.)),24) for _ in range(4)]; P=[o for o in lo()-k if o.name.startswith("pp")]; [setattr(o,"location",(x,y,0)) for o,(x,y) in zip(P,((-3.6,5.9),(3.5,5.9),(-9,5.9),(9,5.9)))]; mesh("sea",[(-120,6.4,-1.1),(120,6.4,-1.1),(120,160,-1.1),(-120,160,-1.1)],[(0,1,2,3)],sea)
    for i in range(6): x,y,z=-38+i*15+rg.uniform(-4,4),120,rg.uniform(22,46); [ball("cl",(x+dx,y,z+dz),r*1.9,cm,24,(1.3,.6,.8)) for dx,dz,r in((0,0,2.2),(3.2,-.3,1.7),(-3.2,-.4,1.5),(1.,1.4,1.5))]
    isl=[ball("isl",(x,110,-6),r,mat("isl","#63B85C",.95),40,(1.6,.7,.9)) for x,r in((-30,14.),(24,17.),(52,13.))]
    ba=boat("boatA"); ba.scale=(.90,)*3; bk,_=bucket(); wA=lathe("bw",[(0,.98),(.66,.98)],sea,40); wA.parent=bk; frA=[Friend("yellow",-3.28,-.5,.82,.82),Friend("pink",3.28,-.4,.82,.82,lean=-.2)]; spl=Swarm("spl",46,drop_m()); A=[o for o in lo()-k if o.parent is None]
    # cut view
    k=lo(); bc=boat("boatB",0.); bc.location=(CX,0,0); V,C,yb=dockv(0,GAP); F,M=dockf(); dock=mesh("dock",V,F,[mat("conc","#E3CDA4",.9,spec=.1),mat("conc2","#C9AE80",.9),mat("quay","#8FCB6B",.95)],mi=M,smooth=False); dock.location.x=CX; wat=mesh("wat",waterv(C,yb,0.),waterf(),mat("watm","#0B78F2",.12,spec=.6,coat=.4,alpha=.94,emit=.16),smooth=False); wat.location.x=CX
    mesh("sky2",[(CX-60,60,-6),(CX+60,60,-6),(CX+60,60,60),(CX-60,60,60)],[(0,1,2,3)],mat("sky2","#5FB2FF",1.,emit=.50)); [ball("cl",(CX+x+dx,55,z+dz),r,cm,22,(1.3,.6,.8)) for x,z in((-13,17),(9,23),(20,13)) for dx,dz,r in((0,0,2.2),(2.6,-.3,1.6),(-2.6,-.4,1.5),(.9,1.1,1.5))]; [ball("hl",(CX+x,42,-7),r,mat("isl"),44,(1.5,.7,.9)) for x,r in((-18,13.),(4,11.),(22,14.))]
    frB=[Friend("mint",CX+.0,1.05,.52,.62,lean=.15),Friend("yellow",CX-3.05,.55,LAND+.70,.70)]; bk2,_=bucket(); wB=lathe("bw2",[(0,.98),(.66,.98)],mat("watm"),40); wB.parent=bk2; bk2.scale=(.72,)*3; stream=Stream("st",.10,24); coin=Coin(.74,.112,"dime"); B=[o for o in lo()-k if o.parent is None]
    # a giant ship
    k=lo(); gm=mat("glassd","#DDF1FF",.05,spec=.6,coat=.6,alpha=.05); bl=mat("film","#0B78F2",.10,spec=.6,coat=.4,alpha=.42,emit=.10); V,F=hullv(-1,1,40); S_=lambda V,k_: V*np.array([.92*k_,2.02,1.05*k_]); rot=lambda V: np.stack([V[:,1],-V[:,0],V[:,2]],1); mi=[0 if max(V[i][2] for i in f)<.16 else 1 for f in F]; H=rot(S_(V,1.)); hl=mesh("bh",H,F,[mat("hr"),mat("navy","#24407A",.4,coat=.4)],mi=mi); hl.location.x=SX; G=H.copy(); keep=[f for f in F if max(G[i][2] for i in f)<.14]; V2=V*np.array([1,1,1]); c=V2[:,2]<.14; V2[c]*=np.array([1.09,1.012,1.10]); fm=mesh("film",rot(S_(V2,1.)),keep,bl); fm.location.x=SX
    dk=[(p[0],p[1]) for p in H[::40]]; n=40; top=[tuple(H[i*n]) for i in range(40)]+[tuple(H[i*n+n-1]) for i in range(39,-1,-1)]; t=mesh("deck",[(x,y,.74) for x,y,z in top],[tuple(range(len(top)))],mat("deckm","#B9C3D6",.7),smooth=False); t.location.x=SX; cc=("#FFC21F","#22B8A0","#F2404F","#FF8A1F","#6C7BD9","#F7F4EC")
    for i in range(7):
        for z in range(4 if 0<i<6 else 3):
            for y in(-.66,0,.66): q=cc[int(rg.integers(6))]; box("ct",(SX-3.75+1.06*i,y*(1 if i else .8),.98+.47*z),(1.0,.62,.44),mat("ct"+q,q,.6),.02,2)
    w=mat("hw"); box("br",(SX+4.15,0,2.1),(.72,2.3,2.7),w,.06); box("bt",(SX+4.15,0,3.55),(.80,2.7,.34),w,.05); [box("bwn",(SX+4.15+.0,-1.16,1.5+.5*i),(.5,.05,.20),mat("port","#9FDCFF",.1,emit=.35,coat=.6),.02) for i in range(4)]; f=lathe("fn",[(0,2.6),(.28,2.6),(.26,4.3),(0,4.3)],mat("fnm","#F2404F",.4,coat=.4),30); f.location=(SX+4.85,0,0)
    # the dock: a block with a window in front
    cb=mat("conc"); box("fl",(SX,0,-2.05),(13.,3.9,1.0),cb,.03); box("bk",(SX,1.80,-.55),(13.,.35,2.1),cb,.03); [box("sd",(SX+s*6.15,0,-.55),(.7,3.9,2.1),cb,.04) for s in(-1,1)]; g=box("win",(SX,-1.80,-.58),(11.6,.10,2.05),gm,0); mesh("g3",[(SX-90,-30,-2.55),(SX+90,-30,-2.55),(SX+90,70,-2.55),(SX-90,70,-2.55)],[(0,1,2,3)],mat("grs","#7CC75B",.95,spec=.1)); mesh("rd3",[(SX-90,-6.3,-2.54),(SX+90,-6.3,-2.54),(SX+90,-3.0,-2.54),(SX-90,-3.0,-2.54)],[(0,1,2,3)],mat("road","#6E7891",.9)); [box("ln3",(SX-20+2.*i,-4.65,-2.53),(1.0,.12,.01),mat("hw"),0) for i in range(20)]
    [ball("cl",(SX+x+dx,68,z+dz),r,cm,22,(1.3,.6,.8)) for x,z in((-15,22),(8,28),(22,18)) for dx,dz,r in((0,0,2.6),(3.,-.3,1.9),(-3.,-.4,1.8),(.9,1.3,1.8))]; [ball("hl",(SX+x,58,-9),r,mat("isl"),44,(1.5,.7,.9)) for x,r in((-22,15.),(6,12.),(26,16.))]; fleet=[truck(c) for c in("#F2404F","#FFC928","#22B8A0")]; C_=[o for o in lo()-k if o.parent is None]
def kids(L,on):
    for o in L:
        show(o,on)
        for c in o.children_recursive: show(c,on)
FILL=(GO+.55,GO+1.9)
def pose(t):
    a=t<GO; b=GO<=t<X0; c=t>=X0; kids(A,a); kids(B,b); kids(C_,c); show(spl.o,False)
    if a:
        T0=.05; T1=.34; u=t-T1; z=2.05+1.14-.13+(5.6*(1-((t-T0)/(T1-T0))**2) if t<T1 and t>T0 else 5.6 if t<=T0 else 0.); r=(.10*math.exp(-1.1*u)*math.sin(7*u)+.022*math.sin(2.6*t)) if u>0 else 0.; ba.rotation_euler=(0,r,-math.pi/2); ba.location=(.06*math.sin(2.1*t) if u>0 else 0,0,z-1.14+.0); q=.10*math.exp(-9*u)*math.sin(40*u) if u>0 else 0.; ba.location.z+=q; bk.scale=(1+.3*max(0,-q),1+.3*max(0,-q),1-max(0,-q)); bk.rotation_euler=(0,.25*r,0)
        L=[];R=[]
        if 0<u<.95:
            for i in range(46): w=rnd(i,1)*math.tau; v=1.2+2.3*rnd(i,2); vz=4.5+5.*rnd(i,3); zz=1.1+vz*u-9*u*u; L.append(((.5+v*u)*math.cos(w),(.5+v*u)*math.sin(w)-.2,zz)); R.append(.05+.06*rnd(i,4) if zz>.03 else .001)
        spl.set(L,R if L else .05,0<u<.95)
        for i,f in enumerate(frA): s=-1 if i==0 else 1; j=.55*sm(t,T1,.3); f.pose(t,(f.p[0]+s*j*.3,f.p[1]),f.see((0,0,2.2),4.),-.4 if .2<t<1.3 else .1 if GO-.9<t else 1.,hop(t,T1+.02,.45,.9),[2.2+.5*i,4.6+.4*i,6.7],turn=-s*.25); 
        camera((.4*math.sin(.35*t),-17.,4.6),(0,0,3.05),8.4)
    elif b:
        k=0. if t<W0 else 0; k=1. if t<W0 else sm(t,BD+.10,1.9); lev=0.
        if t<W0: u=max(0,min(1,(t-FILL[0]-.15)/(FILL[1]-FILL[0]))); lev=-DP-GAP+(DP+GAP)*u**.75; lift=sm(t,FILL[1]-.05,.45); dz=-GAP*.98*(1-lift)+(.05*math.sin(7*(t-FILL[1]))*math.exp(-1.6*(t-FILL[1])) if t>FILL[1]+.1 else 0.)
        else: dz=.035*math.sin(2.0*t)*(1-k)+.012*math.sin(2.3*t)
        V,C,yb=dockv(k,GAP); move(dock,V); W_=waterv(C,yb,lev,dz); show(wat,lev>-DP-GAP+.01); move(wat,W_); bc.location=(CX,0,dz); bc.rotation_euler=(0,.012*math.sin(1.7*t)*(1-k),0)
        frB[0].pose(t,(CX,1.05,.52+dz),(.0,-.2) if t>W0 else (-.7,-.5),.1 if t<FILL[1]-.3 else 1.,hop(t,FILL[1]+.25,.4,.3)+hop(t,TH+.5,.4,.3),[GO+2.9,W0+1.4,W0+4.2,BD+2.1,TH+2.],on=True)
        fo=t<W0; frB[1].pose(t,(CX-3.05,.55),(.9,-.5),1.,hop(t,FILL[1]+.3,.4,.45),[GO+.9,GO+2.6],turn=.5,on=fo); p=sm(t,GO+.15,.40)*(1-sm(t,FILL[1]+.05,.35)); bx,bz=CX-2.15,1.25; kids([bk2],fo); bk2.location=(bx-.45*(1-p),.02,bz-.25*(1-p)); bk2.rotation_euler=(0,1.75*p,0); wl=[o for o in bk2.children if o.name.startswith("bw2")][0]; show(wl,fo and p<.35)
        e=CX-HW-GAP*.5; on=fo and FILL[0]<t<FILL[1]+.05; z1=max(lev,-DP) if False else -.05; x0,z0=bx+.58,bz+.18; n=np.linspace(0,1,24); stream.pose(t,np.stack([x0+(e-x0)*n,0*n-.02,z0+(.12*n-(z0-z1+.12)*n*n)],1),1.,.7,on)
        co=t>TH; kids([coin.g],co); u=t-TH; q=sm(t,TH+1.05,.7); cx=lerp(CX+2.62,CX+HW+GAP+.20,q); coin.g.location=(cx,-.12-.55*(1-q),-.02+.02+(1.9*max(0,1-u/.35)**2)); coin.g.rotation_euler=(0,0,lerp(-.10,math.pi/2-.16,q))
        if t<W0: camera((CX+.3*math.sin(.4*t),-17.,3.4),(CX-.35,0,.72),lerp(7.4,6.9,sm(t,GO,2.)))
        else: z=sm(t,TH-.05,.9); camera((lerp(CX,CX+1.7,z)+.3*math.sin(.4*t)*(1-z),-17.,lerp(3.2,2.0,z)),(lerp(CX,CX+1.62,z),0,lerp(.55,-.02,z)),lerp(8.0,3.5,z))
    else:
        for i,g in enumerate(fleet): u=sm(t,TK+.18*i,.75); g.location=(SX+lerp(9.5,-3.6+3.55*i,u),-4.7,-2.54+.02*math.sin(20*t+i)*(1-u)); g.rotation_euler=(0,0,0)
        camera((SX+.5*math.sin(.35*(t-X0)),-20.,6.4),(SX,0,.55),lerp(13.6,13.2,sm(t,X0,3.)))
    for i,j in enumerate((6,16,27,40,53,64,74)):
        N=offset(1.)-HS; anchor("h%d"%i,(CX+HS[j,0],-.05,HS[j,1])); anchor("n%d"%i,(CX+HS[j,0]+N[j,0]*.95,-.05,HS[j,1]+N[j,1]*.95))
    anchor("bu",(0,0,.5)); anchor("film",(CX+HW+GAP/2,-.05,-.05)); anchor("coin",(CX+HW+GAP+.2,-.1,.78)); anchor("tr",(SX,-4.7,-.8))
if __name__=="__main__": build(); run(pose)
