"""Two paper cups taped together roll on two rails: fat in the middle (A) steers itself back to the middle, thin in the middle (B) steers off the rails. Train wheels are cones like A: that's how a train gets through a curve."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.72
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["fata","thnb","whic","go","a_","fall","says","fatr","furt","back","bopp","moar","offr","trn","cone","curv","whee"]
fata,thnb,whic,go,a_,fall,says,fatr,furt,back,bopp,moar,offr,trn,cone,curv,whee=[Q(k,1e6) for k in E_]
RM,RB_,LC,G,ZR=.66,.42,1.0,.52,1.15; XA,XB=-2.02,1.22; X1=34.; X3=80.; C1,C2=says-.18,trn-.18; SL=(RM-RB_)/LC; RC=5.6; GT=.80; TAU=math.tau
Rz=lambda a:Matrix.Rotation(a,4,"Z"); Ry=lambda a:Matrix.Rotation(a,4,"Y"); Rx=lambda a:Matrix.Rotation(a,4,"X"); Tr=lambda *p:Matrix.Translation(p)
def rad(kind,x): x=min(LC,abs(x)); return RM-SL*x if kind=="A" else RB_+SL*x
def pair(kind,col):
    """two cups, axis along y; A: openings together, B: bottoms together"""
    c=mat("cup"+col,col,.45,coat=.35); w=mat("cupw","#FFFFFF",.5,coat=.3); tp=mat("tape","#FFC93C",.4,coat=.5); o=[]
    for d in(-1,1):
        if kind=="A": P=[(RM,0),(RB_,d*LC),(RB_-.03,d*LC),(RB_-.05,d*(LC-.07)),(0,d*(LC-.07))]; ru=lambda i,a:(0 if int(a*12)%2 else 1) if i==0 else 1
        else: P=[(RB_,0),(RM,d*LC),(RM+.03,d*(LC+.01)),(RM+.02,d*(LC+.04)),(RM-.03,d*(LC+.03)),(RB_-.04,d*.10),(0,d*.10)]; ru=lambda i,a:(0 if int(a*12)%2 else 1) if i==0 else 1
        o.append(turned("cup",P,[c,w],ru,96))
    r=RM if kind=="A" else RB_; o.append(turned("tp",[(r+.012,-.11),(r+.022,-.09),(r+.022,.09),(r+.012,.11)],[tp],lambda i,a:0,96)); return group("pair",o)
def put_(g,x,y,z,yaw,tilt,roll): g.matrix_world=Tr(x,y,z)@Rz(yaw)@Ry(tilt)@Rx(roll)@Rz(math.pi/2)
def track(X,y0,y1,x):
    st=mat("rod","#31405F",.28,metal=.55,coat=.5); wd=mat("leg",rough=.55,tex="oak",rep=(.4,1.),coat=.2); o=[]
    for s in(-1,1): o.append(mesh("rl",*tube([(X+x+s*G,y0,ZR-.07),(X+x+s*G,y1,ZR-.07)],.07,16),st))
    for y in np.arange(min(y0,y1)+.6,max(y0,y1),2.2): o+=[box("sl",(X+x,y,ZR-.25),(1.56,.22,.20),wd,.04)]+[box("lg",(X+x+s*.62,y,(ZR-.3)/2),(.16,.20,ZR-.3),wd,.03) for s in(-1,1)]
    return o
def wheelset(g_=GT,r0=.66):
    """axle with two cone-shaped wheels, flanges inside; axis along y"""
    st=mat("steel","#C3CCDB",.22,metal=.85,spec=.7); rd=mat("whr","#F2404F",.35,coat=.6); o=[turned("ax",[(0,-g_-.52),(.13,-g_-.52),(.13,g_+.52),(0,g_+.52)],[mat("axl","#4A556E",.3,metal=.7)],lambda i,a:0,40)]
    for d in(-1,1): o.append(turned("wl",[(.20,d*(g_-.33)),(r0+.30,d*(g_-.33)),(r0+.30,d*(g_-.22)),(r0+.17,d*(g_-.14)),(r0-.15,d*(g_+.34)),(r0-.24,d*(g_+.36)),(r0-.26,d*(g_+.30)),(.24,d*(g_+.30)),(.22,d*(g_+.40)),(.13,d*(g_+.40))],[st,rd],lambda i,a:1 if i==6 and int(a*10)%2 else 0,90))
    return group("wset",o)
def build():
    global A,B,A2,B2,ws,ws2,fr,rings,wag,wh3,kids,A3
    reset("#BFE9E6",.62,expo=.16); area("key",(-9,-11,20),(0,0,0),6,3300,"#FFF0DA"); area("fill",(12,-8,15),(0,1,0),9,900,"#CFE0FF"); tb=mat("tbl","#2FAFA6",.75,spec=.2); box("floor",(0,0,-.1),(26,60,.2),tb,0); track(0,14,-3.6,XA); track(0,14,-16,XB); track(0,0,0.01,XB)[0:0]
    box("bump",(XA,-3.75,ZR-.1),(1.9,.28,1.5),mat("bmp","#FFC93C",.4,coat=.5),.08)
    A,B=pair("A","#F2404F"),pair("B","#2F7BEA"); fr=[Friend("pink",0,0,0,.50,lean=.2),Friend("yellow",0,0,0,.62,lean=-.25)]
    # near view: one track
    area("key2",(X1-9,-11,20),(X1,0,0),6,3300,"#FFF0DA"); area("fill2",(X1+12,-8,15),(X1,1,0),9,900,"#CFE0FF"); box("floor",(X1,0,-.1),(26,60,.2),tb,0); track(X1,16,-22,0); A2,B2=pair("A","#F2404F"),pair("B","#2F7BEA"); rings=[mesh("rg",*tube([(math.cos(a),0,math.sin(a)) for a in np.arange(64)/64*TAU],.055,10,True),mat("rgm"+c,c,.3,emit=1.3)) for c in("#FFD21F","#39E0FF")]
    # the curve, a lawn, far away
    area("key3",(X3-9,-11,20),(X3,0,0),6,3300,"#FFF0DA"); area("fill3",(X3+12,-8,15),(X3,1,0),9,900,"#CFE0FF"); g=mat("grass",rough=.95,tex="grass",spec=.1); mesh("lawn",[(X3-16,-26,0),(X3+16,-26,0),(X3+16,34,0),(X3-16,34,0)],[(0,1,2,3)],g,[(0,0),(6,0),(6,11),(0,11)]); rl=mat("rail3","#AEB9CC",.25,metal=.8,spec=.7); wd=mat("slp","#8B5E3C",.9)
    for s in(-1,1): mesh("rc",*tube([(X3+CX+(RC+s*GT)*math.cos(a),CY+(RC+s*GT)*math.sin(a),.28) for a in np.linspace(-1.9,3.6,150)],.085,12),rl)
    for a in np.arange(-1.9,3.6,.135): b=box("sp",(0,0,0),(2.5,.26,.18),wd,.04); b.matrix_world=Tr(X3+CX+RC*math.cos(a),CY+RC*math.sin(a),.10)@Rz(a)
    ws=wheelset(); A3=pair("A","#F2404F"); rg=np.random.default_rng(4); pc=[mat("pt%d"%i,c,.7) for i,c in enumerate(("#FFFFFF","#FFD84A","#FF8FB8"))]
    for i in range(46):
        x,y=rg.uniform(-4.6,4.6),rg.uniform(-9,9); d=math.hypot(x-CX,y-CY)
        if abs(d-RC)>1.9: [ball("pl",(X3+x+.09*math.cos(b),y+.09*math.sin(b),.10),.07,pc[i%3],8,(1,1,.4)) for b in np.arange(5)*TAU/5]
    # the train: engine and two wagons, nose along +x
    R_=lambda c:mat("toy"+c,c,.35,coat=.7); wag=[]; wh3=[]; lo=[box("b",(0,0,.95),(2.3,1.15,.34),R_("#26304A"),.08),box("cb",(-.72,0,1.75),(.86,1.15,1.30),R_("#2F7BEA"),.08),box("rf",(-.72,0,2.46),(1.10,1.36,.16),R_("#FFC93C"),.06),turned("bo",[(0,-.9),(.46,-.9),(.50,-.84),(.50,.62),(0,.62)],[R_("#F2404F")],lambda i,a:0,48),lathe("ch",[(0,1.8),(.16,1.8),(.16,2.3),(.26,2.55),(.26,2.66),(.15,2.66),(0,2.4)],R_("#26304A"),30),box("bf",(1.24,0,.85),(.18,1.25,.30),R_("#FFC93C"),.05),ball("lg",(1.02,0,1.62),.13,mat("lmp","#FFF3B0",.3,emit=2.5),18)]; lo[3].rotation_euler=(0,0,math.pi/2); lo[3].location=(.34,0,1.60); lo[4].location.x=.72; wag.append(group("loco",lo))
    for c in("#FFC93C","#2FBF6B"): wag.append(group("wagon",[box("b",(0,0,.90),(1.95,1.1,.28),R_("#26304A"),.07),box("s1",(0,-.53,1.30),(1.9,.10,.62),R_(c),.04),box("s2",(0,.53,1.30),(1.9,.10,.62),R_(c),.04),box("e1",(-.92,0,1.30),(.10,1.1,.62),R_(c),.04),box("e2",(.92,0,1.30),(.10,1.1,.62),R_(c),.04),box("fl",(0,0,1.06),(1.8,1.0,.10),R_("#26304A"),.02)]))
    for g_ in wag:
        for x in(-.66,.66): w=wheelset(GT,.34); w.scale=(.98,)*3; wh3.append((g_,x,w))
    kids=[Friend("pink",0,0,0,.50),Friend("mint",0,0,0,.50)]
CX,CY=-3.9,-1.6
def drive(t):
    """how far A and B have rolled"""
    u=max(0.,t-a_-.05); return 2.9*u*u/(1+.42*u) if u>0 else 0.
def first(f,a,b):
    """first moment at which f(t) is true"""
    for q in np.arange(a,b,1/240):
        if f(q): return float(q)
    return b
tB=first(lambda q:drive(q)>=3.45,a_,a_+6) if a_<1e5 else 1e6; tT=first(lambda q:.07*math.cosh(.85*1.35*(q-bopp))>=.54,bopp,bopp+8) if bopp<1e5 else 1e6
def rollB(g,X,x0,y,dl,yaw,roll,u):
    """B with the drift dl; u: seconds since it tipped over the right rail"""
    if u<=0: z=ZR+.5*(rad("B",G-dl)+rad("B",-G-dl)); put_(g,X+x0+dl,y,z,yaw,(rad("B",G-dl)-rad("B",-G-dl))/(2*G)*-1.,roll); return
    k=min(1.,u/.50); z=max(.66,ZR+.50-4.9*u*u); b=.16*abs(math.sin((u-.42)*9))*math.exp(-4*(u-.42)) if u>.42 else 0; x=x0+dl+1.02*k+.18*(1-math.exp(-2.2*max(0,u-.5))); put_(g,X+x,y-.9*min(u,1.)*(1-.3*min(u,1.)),z+b,yaw-.5*k,1.05*math.sin(math.pi*min(1,u/.62))*.8,roll+5*min(u,.9))
def pose(t):
    p1,p2,p3=t<C1,C1<=t<C2,t>=C2; r0A=rad("A",G); bl=[1.1,3.6,6.0,8.9,11.7,14.4,17.6,20.2,23.1,26.,29.]
    for g,on in((A,p1),(B,p1),(A2,p2 and t<bopp-.12),(B2,p2 and t>=bopp-.12),(A3,p3 and t<curv-.25),(ws,p3)): [show(o,on) for o in g.children]
    # the race
    S=drive(t); Y0=4.7+1.75*(1-min(1.,t/1.15))**2*(t<1.15); in_=(Y0-4.7); yA=max(-2.95,Y0-S); sA=Y0-yA; wob=.09*math.sin(t*5)*math.exp(-1.5*t); hA=hop(t,fata-.05,.40,.45); hB=hop(t,thnb-.05,.40,.45)
    dA=.17*math.sin(.92*sA)*(1-.5*sm(sA,4,3.5)); yw=math.atan(.17*.92*math.cos(.92*sA)*min(1,sA))*(1-.5*sm(sA,4,3.5)) if 0<sA<7.6 else 0.; stop=sm(sA,7.4,.3); bo=.25*math.sin(max(0,t-a_-2.45)*12)*math.exp(-5*max(0,t-a_-2.45)) if yA<=-2.94 else 0
    put_(A,XA+dA,yA+abs(bo)*.6,ZR+.5*(rad("A",G-dA)+rad("A",-G-dA))+hA,yw,(rad("A",G-dA)-rad("A",-G-dA))/(2*G)*-1.,(sA-in_)/r0A+wob*(t>1.1)+bo)
    dB=min(.56,.050*math.cosh(.92*S)-.05*(1-min(1,S))); ywB=math.atan(.050*.92*math.sinh(.92*min(S,3.45))); ub=0. if S<3.45 else t-tB; yB=Y0-S if S<3.45 else Y0-3.45; rollB(B,0,XB,yB,dB,ywB,(S-in_)/rad("B",G)+wob*(t>1.1) if S<3.45 else 3.45/rad("B",G),ub) if hB==0 else put_(B,XB,Y0,ZR+rad("B",G)+hB,0,0,0)
    joy=sum(hop(t,a_+q,.38,.55) for q in(1.9,2.4)); up=hop(t,a_+1.35,.5,.9)
    fr[0].pose(t,(-.40,2.55 if t<a_ else 2.55-4.2*sm(t,a_+.1,2.1),.50),((.9 if math.sin(t*1.5)>0 else -.9),.5) if t<a_+1.3 else (.9,.3) if t<a_+2.0 else (-.9,-.1),1.,joy,bl,on=p1); fr[1].pose(t,(3.25,-1.75,.66),(-.3,.9),1.-1.9*sm(t,a_+1.25,.25),up,[b+.3 for b in bl],on=p1)
    # near view
    if p2:
        isA=t<bopp-.12; t0=says if isA else bopp; y=(1.35-.52*(t-t0)) if isA else 1.1-.62*(t-t0)
        if isA:
            d=.34*sm(t,says+.25,1.15)*(1-sm(t,back-.15,1.25)); v=(.34*(sm(t+.05,says+.25,1.15)-sm(t-.05,says+.25,1.15))*(1-sm(t,back-.15,1.25))-d/max(1e-6,1-sm(t,back-.15,1.25))*(sm(t+.05,back-.15,1.25)-sm(t-.05,back-.15,1.25)))/.1 if t<back+1.05 else 0.; yaw=math.atan(v/1.35)*.95; rR,rL=rad("A",G-d),rad("A",-G-d); put_(A2,X1+d,y,ZR+.5*(rR+rL),yaw,-(rR-rL)/(2*G),(1.35-y)/r0A+.6)
            for i,(r,x) in enumerate(((rR,G),(rL,-G))): on=t>(fatr-.05 if i==0 else furt-.9); show(rings[i],on); rings[i].matrix_world=Tr(X1+x+.0,y+(x-d)*math.sin(yaw),ZR+r)@Rz(yaw+math.pi/2)@Matrix.Scale(r+.005,4)
            anchor("cR",(X1+G+.12,y-.42,ZR)); anchor("cL",(X1-G-.12,y-.42,ZR)); anchor("eR",(X1+G+.12,y-.42-2.0,ZR)); anchor("eL",(X1-G-.12,y-.42-1.25,ZR))
        else:
            u=t-bopp; S2=1.35*u; d=min(.56,.07*math.cosh(.85*S2)); tip=2.42/.85+.0; yaw=min(.75,math.atan(.07*.85*math.sinh(.85*S2))); uo=max(0.,t-tT); rollB(B2,X1,0,y if uo<=0 else 1.1-.62*(tT-bopp),d,yaw,(1.1-y)/rad("B",G),uo); [show(r,False) for r in rings]
        ty=y if isA or t<tT else 1.1-.62*(tT-bopp)
    else: [show(r,False) for r in rings]
    # the curve
    if p3:
        th=.55+(0 if t<curv-.2 else .42*(t-curv+.2)**1.25); el_=RC*(th-.55); turn=-(el_)/.60-(.9*math.sin((t-C2)*1.4) if t<curv-.2 else 0); M=Tr(X3+CX+(RC+.05)*math.cos(th),CY+(RC+.05)*math.sin(th),.365+.62)@Rz(th); ws.matrix_world=M@Rx(-turn)@Rz(math.pi/2); big=hop(t,cone,.4,.35); ws.matrix_world=Tr(0,0,big)@ws.matrix_world
        fl=1.75+.10*math.sin(t*2.2); A3.matrix_world=Tr(X3+CX+RC*math.cos(.55),CY+RC*math.sin(.55)+.25,.98+fl)@Rz(.55)@Rx(.9*math.sin((t-C2)*1.4))@Rz(math.pi/2)
    uT=max(0,t-curv+.25); st=-1.55+.88*uT-.065*uT*uT if p3 else 0
    for i,g_ in enumerate(wag):
        a=st-.42*i-(.02 if i else 0); on=p3 and t>curv-.3; g_.matrix_world=Tr(X3+CX+RC*math.cos(a),CY+RC*math.sin(a),.0)@Rz(a+math.pi/2); [show(o,on) for o in g_.children]
        for g2,x,w in wh3:
            if g2 is g_: w.matrix_world=g_.matrix_world@Tr(x,0,.365+.33)@Ry(RC*a/.33)@Matrix.Identity(4); [show(o,on) for o in w.children]
        if i: kids[i-1].pose(t,tuple(g_.matrix_world@Vector((0,0,1.55))),(-.3,.5),1.,hop(t,whee+.1+.25*i,.34,.35),bl,on=on)
    # cameras
    if p1:
        k=sm(t,go-.35,.9); el=math.radians(lerp(40,50,k)); A_=np.array([lerp(-.40,.30,k)-.06*sm(t,a_+.9,1.1),lerp(3.9,1.0,k),lerp(1.05,.6,k)]); w=lerp(6.5,8.55,k)-.25*sm(t,0,1.2)*(1-k); az=math.radians(1.6*math.sin(t*.5))
    elif p2: el=math.radians(38); A_=np.array([X1+.15+.75*sm(t,tT-.2,.5)*(t>bopp),ty-.55,1.0]); w=3.9+.5*sm(t,offr-.3,.6)*(t>bopp); az=math.radians(3*math.sin(t*.5))
    else: k=sm(t,curv-.35,1.1); el=math.radians(lerp(30,44,k)); A_=np.array([X3+lerp(CX+RC*math.cos(.55),.15,k),lerp(CY+RC*math.sin(.55),1.3,k),lerp(1.95,.7,k)]); w=lerp(4.3,8.6,k); az=math.radians(lerp(14,0,k))
    camera(tuple(A_+26*np.array([-math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A_),w)
    anchor("A",(XA,yA,ZR+1.75)); anchor("B",(XB+(dB if t<tB else 1.66),yB,ZR+1.75 if t<tB else 2.1)); anchor("A3",(X3+CX+RC*math.cos(.55),CY+RC*math.sin(.55)+.25,.98+1.75)); anchor("ws",(X3+CX+RC*math.cos(.55),CY+RC*math.sin(.55),.98)); anchor("m2",(X1,0,ZR))
if __name__=="__main__": build(); run(pose)
