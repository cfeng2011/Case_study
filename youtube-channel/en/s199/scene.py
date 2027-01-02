"""A train goes forward, but the lowest edge of its wheels goes backward. True rolling: a point on the running surface draws a cycloid with a sharp tip, a point on the edge (drawn bigger than in real life) a loop below the rail."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
from faces import soft_mat
from water import rnd
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e9
GO=Q("go",8.); W0=Q("where",11.)-.28; STOP=Q("still",13.)+.15; ED=Q("edge",14.5)-.35; RW=Q("down",17.)-.75; RO=Q("down",17.)-.10; X0=Q("even",20.)-.28; END=Q("total",25.)
NX=200.; R1=.62; FL=1.30; R2=1.5; WX=(-1.72,-.17,1.38)      # place of the near view, wheels of the train and of the near view, size of the edge
def wheel(R,col="#F2404F",spokes=10,w=.26,front=-1):
    """running surface with the radius R, the edge (R*FL) on the side away from the camera (front=-1) or towards it (1); axis along y, origin in the middle"""
    st=mat("tire","#C9D2E0",.25,metal=.85,spec=.7); rd=mat("whl"+col,col,.38,coat=.5); fm=mat("flange","#FF3B4E",.30,coat=.5,emit=.02); k=R/.62; e=-front
    a=lathe("tr",[(R-.13*k,-w/2),(R,-w/2),(R,w/2),(R-.13*k,w/2)],st,72); f=lathe("fl",[(R-.10*k,0),(R*FL-.03*k,0),(R*FL,.03*k),(R*FL,.07*k),(R*FL-.05*k,.10*k),(R-.10*k,.10*k)],fm,72); h=lathe("hb",[(0,-w/2-.05*k),(.15*k,-w/2-.05*k),(.15*k,w/2+.02),(0,w/2+.02)],rd,30); ax=lathe("ax",[(0,-w/2-.09*k),(.07*k,-w/2-.09*k),(.07*k,w/2),(0,w/2)],mat("brass","#E0A93F",.25,metal=.9),24); O=[a,h,ax]
    for o in(a,h,ax): o.rotation_euler=(-math.pi/2,0,0)
    f.rotation_euler=(-math.pi/2,0,0); f.location=(0,(w/2-.02) if front<0 else -(w/2+.08*k),0)
    for i in range(spokes): q=i/spokes*math.tau; b=box("sp",(0,0,0),(.075*k,.11*k,R-.12*k),rd,.02*k,2); b.location=(.5*R*math.sin(q),0,.5*R*math.cos(q)); b.rotation_euler=(0,q,0); O.append(b)
    return group("wheel",O+[f])
def build():
    global F2,tr,wh,rods,puffs,slp,trees,poles,cl,fr,driver,smk,W2,da,db,ta,tb,nr,shelf,rg_,bits,near,ride,tops,wagw,gl
    reset("#9ED4FF",.85,expo=.14); sun("sun",(.40,.72,-.95),3.8,5,"#FFF1D8"); g=mat("grass0","#7CC75B",.95,spec=.1); mesh("ground",[(-60,-30,-.62),(100,-30,-.62),(100,90,-.62),(-60,90,-.62)],[(0,1,2,3)],g); cm=mat("cloud","#FFFFFF",1.,emit=.45); hm=[mat("hill%d"%i,q,.95) for i,q in enumerate(("#69B653","#5AA84D","#8FD06A"))]
    for X in(0,NX):
        for i,(x,y,r) in enumerate(((-16,46,11.),(-3,54,13.),(12,48,10.),(26,56,15.),(-30,56,14.))): ball("hill",(X+x,y,-5.),r,hm[i%3],50,(1.5,.8,.85))
    cl=[]; rg=np.random.default_rng(3)
    for X in(0,NX):
        for i in range(7): x,y,z=X-30+i*10.+rg.uniform(-3,3),70,rg.uniform(19,36); cl.append([(ball("cl",(x+dx,y,z+dz),r_*1.25,cm,24,(1.25,.6,.8)),x+dx) for dx,dz,r_ in((0,0,2.2),(2.3,-.2,1.6),(-2.3,-.35,1.5),(.9,1.,1.5))])
    # track
    bal=mat("ballast","#B9AD9C",.95); st=mat("railm","#9AA7BC",.28,metal=.85,spec=.7); wd=mat("slpm","#8B5E3C",.9); gl=mat("railg","#BFD4F2",.18,metal=.3,spec=.7,coat=.5)
    def rail(X,y,m,L=46.):
        P=[(-.13,0),(.13,0),(.13,-.11),(.04,-.15),(.04,-.36),(.20,-.42),(.20,-.47),(-.20,-.47),(-.20,-.42),(-.04,-.36),(-.04,-.15),(-.13,-.11)]; n=len(P); V=[(X+s*L/2,y+a,z) for s in(-1,1) for a,z in P]; return crisp(mesh("rail",V,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m),30)
    bed=slab("bed",[(-1.9,-.66),(1.9,-.66),(1.45,-.50),(-1.45,-.50)],60.,bal); bed.rotation_euler=(0,0,math.pi/2); rail(0,.80,st); rail(0,-.66,gl); slp=[box("slp",(0,0,-.50),(.34,2.7,.16),wd,.03) for _ in range(44)]
    # the train; x=0 in its middle, rail top z=0
    rd=mat("lred","#E5323F",.30,coat=.8); bu=mat("lblue","#2459D6",.32,coat=.7); dk=mat("ldark","#26304A",.45,coat=.3); br=mat("brass","#E0A93F",.25,metal=.9); ye=mat("lyel","#FFC928",.35,coat=.6); wt=mat("lwh","#F7F3EA",.5); O=[]
    O+=[box("fm",(-.05,0,.98),(5.5,1.0,.26),dk,.05),box("run",(.55,0,1.15),(4.0,1.5,.10),rd,.04)]
    b=lathe("boil",[(0,-1.25),(.78,-1.25),(.78,1.78),(.70,1.90),(0,1.90)],rd,56); b.rotation_euler=(0,math.pi/2,0); b.location=(.55,0,2.02); O.append(b)
    for x in(-.30,.70,1.70): r=ring("bnd",.785,.035,br,56,10); r.rotation_euler=(0,math.pi/2,0); r.location=(x,0,2.02); O.append(r)
    O+=[lathe("chim",[(0,2.6),(.22,2.6),(.20,3.25),(.34,3.62),(.34,3.72),(.24,3.72),(.16,3.4),(0,3.4)],dk,36),lathe("dome",[(0,2.6),(.34,2.6),(.34,2.95),(.28,3.12),(.14,3.22),(0,3.24)],br,36),lathe("bell",[(0,2.7),(.10,2.7),(.10,2.86),(.06,2.95),(0,2.96)],br,24)]; O[-3].location.x=1.95; O[-2].location.x=.95; O[-1].location.x=.15
    for y in(-.72,.72): O+=[box("cabl",(-1.55,y,1.62),(1.55,.10,1.10),bu,.03),box("cb",(-2.27,y,2.72),(.11,.10,1.2),bu,.02),box("cb",(-.83,y,2.72),(.11,.10,1.2),bu,.02),box("cs",(-1.55,y-.03*(1 if y<0 else -1),2.16),(1.66,.16,.09),ye,.03)]
    O+=[box("back",(-2.27,0,1.62),(.10,1.5,1.10),bu,.03),box("froc",(-.80,0,1.9),(.08,1.45,1.65),bu,.03),box("roof",(-1.55,0,3.42),(1.95,1.85,.20),ye,.09,5),box("floor",(-1.55,0,1.12),(1.5,1.4,.08),dk,.02)]
    O+=[slab("cow",[(2.45,.24),(3.15,.14),(2.72,1.02),(2.45,1.02)],1.25,ye),box("bump",(2.66,0,1.06),(.16,1.5,.24),rd,.05),lathe("lamp",[(0,0),(.16,0),(.20,.24),(0,.24)],br,26),ball("lg",(2.74,0,2.98),.13,mat("lampl","#FFF3B0",.3,emit=3.),18)]; O[-2].rotation_euler=(0,math.pi/2,0); O[-2].location=(2.50,0,2.98); O.append(box("lb",(2.40,0,2.86),(.18,.18,.30),dk,.02))
    # a wagon with friends
    O+=[box("wf",(-4.75,0,.98),(3.7,1.0,.24),dk,.05),box("cp",(-2.82,0,.96),(.62,.16,.12),dk,.03)]
    for y in(-.78,.78): O+=[box("ws",(-4.75,y,1.50),(3.6,.10,.80),ye,.04)]+[box("wl",(-4.75,y-.03*(1 if y<0 else -1),z),(3.66,.12,.08),wt,.02) for z in(1.90,1.12)]
    O+=[box("we",(x,0,1.50),(.10,1.6,.80),ye,.04) for x in(-6.55,-2.95)]+[box("wb",(-4.75,0,1.12),(3.5,1.5,.08),dk,.02)]
    tr=group("train",O); wh=[]
    for x in WX:
        for y in(-.66,.80): w=wheel(R1,front=-1 if y<0 else 1); w.location=(x,y,R1); wh.append(w)
    wagw=[]
    for x in(-5.75,-3.75):
        for y in(-.66,.80): w=wheel(.46,"#2459D6",8,front=-1 if y<0 else 1); w.location=(x,y,.46); wagw.append(w)
    rods=[box("rod",(0,-.90,0),(WX[2]-WX[0]+.24,.07,.14),mat("chrome","#DDE4EE",.20,metal=.95,spec=.7),.03)]+[ball("pin",(0,-.94,0),.065,br,16) for _ in WX]
    sm_=soft_mat("steam","#FFFFFF",a=.75,pw=1.3,em=.55); puffs=[ball("pf",(0,0,-60),1.,sm_,26) for _ in range(26)]; driver=Friend("yellow",-1.55,-.05,2.42,.60,hat="cap",lean=-.2); fr=[Friend("pink",-3.85,-.05,2.10,.66),Friend("mint",-5.45,-.05,2.10,.66,lean=.12)]
    trees=[]; lf=[mat("lf%d"%i,q,.85,sheen=.2) for i,q in enumerate(("#3FA34D","#56BC5E","#2F8F46"))]; tk=mat("trunk","#8A5A34",.85)
    for i in range(16):
        k=rg.uniform(.9,1.5); y=(5.5,8.5,13.)[i%3]+rg.uniform(-.8,.8); t=group("tree",[lathe("tk",[(0,-.62),(.22,-.62),(.16,1.2),(0,1.2)],tk,16)]+[ball("lf",(a*k,0,(1.9+b_)*k),r_*k,lf[(i+j)%3],22) for j,(a,b_,r_) in enumerate(((0,0,.95),(-.6,-.3,.62),(.6,-.25,.66),(.1,.65,.62)))]); trees.append((t,rg.uniform(0,44),y))
    poles=[(group("pole",[lathe("po",[(0,-.62),(.09,-.62),(.07,4.6),(0,4.6)],tk,12),box("pa",(0,0,4.2),(.12,1.3,.10),tk,.02)]),i*11.,3.1) for i in range(4)]; fm=[mat("flo"+q,q,.7,emit=.1) for q in("#FFFFFF","#FFE066","#FF9AC1")]; bits=[(ball("fl",(0,0,0),.10,fm[i%3],8,(1,1,.55)),rg.uniform(0,44),float(rg.choice([-1,1])*rg.uniform(2.2,7.5)+(0 if i%2 else -1))) for i in range(70)]
    # near view: one wheel, seen from the middle of the track
    near=[]; bed=slab("bed",[(-1.9,-1.42),(1.9,-1.42),(1.45,-1.22),(-1.45,-1.22)],60.,bal); bed.rotation_euler=(0,0,math.pi/2); bed.location=(NX,.45,0); r=rail(NX,0,st); r.scale=(1,2.2,2.2); r.location.y=.52
    for i in range(30): box("slp",(NX-15+i*1.25+.4,.2,-1.20),(.56,3.4,.34),wd,.05)
    mesh("g2",[(NX-90,-30,-1.44),(NX+90,-30,-1.44),(NX+90,90,-1.44),(NX-90,90,-1.44)],[(0,1,2,3)],g); W2=wheel(R2,"#2F7BFF",12,w=.50,front=1); F2=next(o for o in W2.children if o.name.startswith("fl")); F2.data.materials.clear(); F2.data.materials.append(mat("flange2","#FF2D45",.25,coat=.6,emit=.35,alpha=.62)); da=ball("da",(0,0,0),.13,mat("dotw","#FFFFFF",.3,emit=1.6),24); db=ball("db",(0,0,0),.14,mat("doty","#FFC400",.3,emit=1.0),24); ta=mesh("ta",*tube([(i*.1,0,0) for i in range(110)],.045,8),mat("trw","#FFFFFF",.5,emit=1.3)); tb=mesh("tb",*tube([(i*.1,0,0) for i in range(110)],.050,8),mat("try","#FFC400",.5,emit=.8)); rg_=ring("glow",R2*FL,.045,mat("glr","#FFC400",.4,emit=1.),90,10); rg_.rotation_euler=(math.pi/2,0,0)
def dist(t):
    """how far the train has gone"""
    a=5.2*t; return a if t<X0 else 5.2*X0+12.*(t-X0)
def roll(t):
    """place of the near wheel: first one turn until the white dot touches the rail and stays, then back, then once more, slowly through the loop"""
    X1=-4.9
    if t<STOP: u=max(0,(t-W0)/(STOP-W0)); return X1*(1-u)**1.35 if u<1 else 0.
    if t<RW: return 0.
    if t<RO: return -2.5*sm(t,RW,RO-RW)
    u=t-RO; a=-2.5; T1=.72; v=2.9                 # quickly to the loop, slowly through it, on
    if u<T1: return a+(2.5-.55)*sm(u,0,T1)
    u-=T1; T2=1.35
    if u<T2: return -.55+1.10*(u/T2)
    return .55+2.6*(u-T2)
def kids(L,on):
    for o in L:
        show(o,on)
        for c in o.children_recursive: show(c,on)
def pose(t):
    nv=W0<=t<X0; s=dist(t); en=-9.5*max(0,1-t/.62)**2.2 if t<.62 else 0.; v=5.2 if t<X0 else 12.; bob=.018*math.sin(14*t); ans=GO<=t<W0
    tr.location=(en,0,bob); 
    for i,w in enumerate(wh): w.location.x=WX[i//2]+en; w.rotation_euler=(0,(s+en)/R1,0)
    for i,w in enumerate(wagw): w.location.x=(-5.75,-3.75)[i//2]+en; w.rotation_euler=(0,(s+en)/.46,0)
    th=(s+en)/R1; c=(.30*math.sin(th),.30*math.cos(th)); rods[0].location=(WX[1]+c[0]+en,-.90,R1+c[1]); [setattr(o,"location",(x+c[0]+en,-.95,R1+c[1])) for o,x in zip(rods[1:],WX)]
    for i,o in enumerate(slp): o.location.x=((i*.95-s)%(44*.95))-20
    for L_,y_ in((trees,0),(poles,0)):
        for g,x0,y in L_: g.location=(((x0-s*(1 if y<4 else 1))%44)-22,y,0)
    for o,x0,y in bits: o.location=(((x0-s)%44)-22,y-1.5 if y<0 else y+1.,-.56)
    for L_ in cl:
        for o,x in L_: o.location.x=x-.35*s*(1 if x<100 else 0)
    for i,o in enumerate(puffs):
        p=1.55; u=(t/p+i/len(puffs))%1; age=u*p; born=t-age; ok=born>.05; k=(.18+.66*u**.8)*(1-u)**.35; o.location=(1.95+en-(v*.62)*age*u**.5+.10*math.sin(9*i),.15*math.sin(5*i),3.75+1.9*age**.8+.15*math.sin(7*i+3*t)); o.scale=(k,k,k) if ok else (.001,)*3
    sad=.1 if GO-.9<t<GO+.2 else 1.; driver.pose(t,(-1.55+en,-.05,2.42+bob),(.9,-.1) if t<GO+.3 or t>X0 else (.2,-1.),sad,0,[1.2,4.1,6.6,9.7,21.9],turn=.45)
    for i,f in enumerate(fr): f.pose(t,(f.p[0]+en,-.05,2.10+bob),(.9,-.1) if t<GO+.3 or t>X0 else (.3,-1.),sad,hop(t,GO+.9+.12*i,.4,.3)+hop(t,X0+1.+.15*i,.4,.3)+hop(t,X0+2.2+.15*i,.4,.3),[1.9+.5*i,5.+.5*i,9.4,21.5+.4*i],turn=.25)
    # the near rail becomes glass when the answer comes
    k=sm(t,GO+.05,.5); I=gl.node_tree.nodes["Principled BSDF"].inputs; I["Alpha"].default_value=1-.78*k; fm=mat("flange").node_tree.nodes["Principled BSDF"].inputs; fm["Emission Strength"].default_value=.02+(.55+.30*math.sin(8*t))*k*(1 if t<W0 or ED<t<RW+.2 or t>X0 else .25)
    # the near view
    x=roll(t); W2.location=(NX+x,.52,R2); W2.rotation_euler=(0,x/R2,0); yd=-.16; P=lambda q,r: (NX+q-r*math.sin(q/R2),yd,R2-r*math.cos(q/R2)); first=t<ED-.1; sec=t>=RO
    da.location=P(x,R2); show(da,t<RW); db.location=P(x,R2*FL); show(db,sec); db.location.y=yd-.10
    a=-4.9 if t<RW else None; on=t<RW and x-(-4.9)>.05; show(ta,on)
    if on: move(ta,tube([P(q,R2) for q in np.linspace(-4.9,x,110)],.045,8)[0])
    on=sec and x+2.5>.05; show(tb,on)
    if on: q0=-2.5; move(tb,tube([(P(q,R2*FL)[0],yd-.10,P(q,R2*FL)[2]) for q in np.linspace(q0,x,110)],.050,8)[0])
    q=sm(t,ED+.05,.40); show(F2,nv and q>0); q=.76+.24*q+.05*math.sin(math.pi*q); F2.scale=(q,q,1)
    g=sm(t,ED+.3,.3)*(1-sm(t,RW,.3)); show(rg_,g>.02); rg_.location=(NX+x,.16,R2); rg_.scale=(1,1,1)
    if nv:
        z=sm(t,ED,1.1); z3=sm(t,X0-.9,.8)*0; camera((NX+.2*math.sin(.5*t),-15.,lerp(5.2,2.6,z)),(NX,0,lerp(1.75,.92,z)),lerp(8.3,4.9,z))
    elif ans or (t>=GO and t<W0): z=sm(t,GO+.05,.9); camera((lerp(-.6,-.17,z),-17.,lerp(5.2,3.3,z)),(lerp(-.6,-.17,z),0,lerp(2.2,.95,z)),lerp(8.6,4.9,z))
    elif t>=X0: camera((-1.1+.8*math.sin(.5*(t-X0)),-17.,4.6),(-1.1,0,2.05),8.6)
    else: camera((-.6+.5*math.sin(.45*t),-17.,5.2),(-.6,0,2.2),8.6)
    for i,x_ in enumerate(WX): anchor("b%d"%i,(x_,-.66,-R1*(FL-1)))
    for i,x_ in enumerate((-3.75,-5.75)): anchor("b%d"%(i+3),(x_,-.66,-.46*(FL-1)))
    anchor("n",(NX+x,yd,0)); anchor("nb",(NX+x,yd,-R2*(FL-1))); anchor("lp",(NX,yd,-R2*(FL-1))); anchor("rl",(NX-2.1,.1,0)); anchor("rr",(NX+2.1,.1,0)); anchor("front",(3.0,-.6,2.0)); anchor("top",(0,0,4.6))
if __name__=="__main__": build(); run(pose)
