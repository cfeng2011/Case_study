"""The black dots at the edge of a windshield. The pane is glued into the car; a black ceramic band keeps the sunlight away from the glue, and the dots make the change from black to clear gradual, so that the hot glass gets no stress at a hard edge. Same dots behind the mirror, which is glued on, too."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.22
from places import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["why","dot","cd","go","a_","scr","glu","sun","ban","shd","hrd","stre","fad","dbd","loo","sam","too","total"]
why,dot,cd,go,a_,scr,glu,sun_,ban,shd,hrd,stre,fad,dbd,loo,sam,too,total=[Q(k,1e6) for k in E_]
TAU=math.tau; X2,X3=400.,800.; C2=sun_-.14; C3=hrd-.14; C4=loo-.14; GLUE="#FF6FB1"
# ------------------------------------------------ the pane: x across, h up along the glass, n outward
TILT=math.radians(40); O=np.array([0,-1.15,.35]); W_=np.array([0,math.sin(TILT),math.cos(TILT)]); N_=np.array([0,-math.cos(TILT),math.sin(TILT)]); HH=4.3; XB,XT=4.05,3.35; RC=1.15
def P3(x,h,n=0.): return O+np.array([x,0,0])+W_*h+N_*(n+.62*(1-(x/4.05)**2))
def outline(d,seg=34,arc=26):
    """rounded trapezoid, inset by d; the same number of points for every d"""
    C=np.array([(XB,0),(XT,HH),(-XT,HH),(-XB,0)],float); k=4; A=[]; cen=[]
    nrm=[]
    for i in range(k): a,b=C[i],C[(i+1)%k]; e=(b-a)/np.linalg.norm(b-a); nrm.append(np.array([-e[1],e[0]]))      # inward (counterclockwise)
    for i in range(k):
        n0,n1=nrm[i-1],nrm[i]; M=np.array([n0,n1]); cen.append(np.linalg.solve(M,np.array([n0@C[i]+RC,n1@C[i]+RC])))
    P=[]
    for i in range(k):
        n0,n1=nrm[i-1],nrm[i]; a0=math.atan2(-n0[1],-n0[0]); a1=math.atan2(-n1[1],-n1[0]); da=(a1-a0)%TAU; r=max(.02,RC-d); off=max(0.,d-(RC-.02)); c=cen[i]+off*(n0+n1)/(1+n0@n1)
        P+=[c+r*np.array([math.cos(a0+da*j/arc),math.sin(a0+da*j/arc)]) for j in range(arc+1)]
        n2=nrm[i]; j=(i+1)%k; m1=nrm[j]; c2=cen[j]+off*(n2+m1)/(1+n2@m1); p=P[-1]; q=c2-r*n2; P+=[p+(q-p)*u for u in np.linspace(0,1,seg)[1:-1]]
    return np.array(P)
def evenly(P,s):
    Q_=np.vstack([P,P[:1]]); D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q_,axis=0),axis=1))]; n=int(round(D[-1]/s)); u=np.arange(n)*D[-1]/n; return np.stack([np.interp(u,D,Q_[:,0]),np.interp(u,D,Q_[:,1])],1)
def strip(name,A,B,m,na=0.,nb=0.,smooth=True): n=len(A); V=[P3(*p,na) for p in A]+[P3(*p,nb) for p in B]; return mesh(name,V,[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m,smooth=smooth)
def disks(name,C,R,m,n=.014,k=14):
    V=[];F=[]
    for (x,h),r in zip(C,R): b=len(V); V+=[P3(x+r*math.cos(TAU*j/k),h+r*math.sin(TAU*j/k),n) for j in range(k)]; F.append(tuple(range(b,b+k)))
    return mesh(name,V,F,m,smooth=False)
def loopat(d,u):
    P=outline(d); Q_=np.vstack([P,P[:1]]); D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q_,axis=0),axis=1))]; x=(u%1)*D[-1]; return np.array([np.interp(x,D,Q_[:,0]),np.interp(x,D,Q_[:,1])])
BAND=.46; ROWS=[(.10+.150*k,.074*(1-k/6.3)) for k in range(6)]
def patch(d,k=60,a=.56,b=.50): # rounded black patch behind the mirror, and rings of dots around it
    return np.array([((a+d)*np.sign(math.cos(t))*abs(math.cos(t))**.62,HH-1.02+(b+d)*np.sign(math.sin(t))*abs(math.sin(t))**.62) for t in np.linspace(0,TAU,k,endpoint=False)])
# ------------------------------------------------ the cut through the edge
GX0,GX1,GZ0,GZ1=-2.36,-.98,-.17,.92; TOPG=(1.075-GZ0)/(GZ1-GZ0)
def build():
    global pane,bead,fr,screws,strands,fgl,beadc,bandc,gl2,pel,cracks,crumb,sunf,rays_,strips,bandh,rowh,flames,shadeb,bs,ov
    reset("#8CCBFF",.80,expo=.12); sun("sun",(.35,.75,-.95),3.6,6,"#FFF1D8"); area("front",(-9,-16,12),(0,0,1.6),8,1300,"#FFFFFF"); body=mat("bodyc","#2F7BEA",.24,coat=.9); bodyd=mat("bodyd","#2460BE",.4,coat=.4); dk=mat("dark","#232B3E",.6); blk=mat("frit","#05070C",1.,spec=.02); gls=mat("glass","#DFF6FF",.5,spec=.05,alpha=.07); chrome=mat("chrome","#E3E9F4",.2,metal=.85); glue=mat("glue",GLUE,.35,coat=.6,emit=.10)
    # ---- the car from the front
    asp=mat("asp","#6A7289",.95); mesh("rd",[(-60,-40,-3.42),(60,-40,-3.42),(60,14,-3.42),(-60,14,-3.42)],[(0,1,2,3)],asp,smooth=False); mesh("gr",[(-90,14,-3.41),(90,14,-3.41),(90,27,-3.41),(-90,27,-3.41)],[(0,1,2,3)],mat("grass2","#74BE5A",.95),smooth=False); rg=np.random.default_rng(3); leaf=[mat("lf%d"%i,c,.85) for i,c in enumerate(("#3F9B4F","#55AE55","#2F8750"))]
    for i in range(18): x=-17+2*i+rg.uniform(-.5,.5); k=rg.uniform(1.2,2.1); y=15+rg.uniform(0,5); [ball("bush",(x+dx*k,y,-3.3+(.5+z)*k),r*k,leaf[(i+j)%3],22) for j,(dx,z,r) in enumerate(((0,.35,1.),(.8,.15,.75),(-.8,.1,.7)))]
    for i in range(5): x=-22+11*i; [ball("cl",((x+dx)*.42,30,.3+1.2*(i%2)+dz*.55),r*.55,mat("cloud","#FFFFFF",1.,emit=.45),24,(1.25,.6,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4))]
    rings=[(-.16,-.06),(-.42,.02),(-.78,-.10),(-1.05,-.42),(-1.20,-1.1)]; A=[outline(d) for d,_ in rings]
    for (a,(_,na)),(b,(_,nb)) in zip(list(zip(A,rings))[:-1],list(zip(A,rings))[1:]): strip("roof",a,b,body,na,nb)
    strip("fl0",outline(-.16),outline(-.13),bodyd,-.06,-.34); strip("flange",outline(-.14),outline(.46),bodyd,-.33,-.33); strip("fl1",outline(.46),outline(.46),bodyd,-.33,-.60)
    b=box("hood",(0,-3.0,-.95),(8.9,4.6,2.1),body,.85,8); box("hood2",(0,-3.3,.02),(4.6,3.2,.5),body,.24,6); box("face",(0,-5.0,-1.7),(8.6,1.2,2.0),body,.55,8); box("bump",(0,-5.55,-2.45),(8.9,.7,.75),mat("bumper","#DDE4F2",.35,metal=.3),.3,6); box("grille",(0,-5.62,-1.55),(3.3,.12,.72),dk,.2,5); [box("gb",(0,-5.70,-1.78+.23*i),(3.0,.06,.07),chrome,.02) for i in range(3)]
    for s in(-1,1):
        h=ball("hl",(s*3.05,-5.5,-1.45),.72,mat("lampc","#FFF7D6",.12,coat=1.,emit=.35),36,(1,.34,1)); q=hoop("hr",.72,.085,chrome,40,10); q.location=(s*3.05,-5.55,-1.45); box("wheel",(s*3.55,-3.6,-2.55),(1.05,1.9,1.75),dk,.42,6); ball("mir",(s*5.35,-.9,1.15),.62,body,30,(1,.55,.72)); V,F=tube([(s*4.3,-.7,.75),(s*4.9,-.8,.95)],.13,10); mesh("arm",V,F,body); box("sideb",(s*4.25,2.2,-.7),(1.0,6.,2.9),body,.4,6)
    box("inb",(0,4.2,.2),(8.6,.3,5.4),mat("inside","#3B4670",.9),.1); box("dash",(0,.35,.02),(7.6,2.2,.62),mat("dashm","#2C3554",.8),.25,5); area("inl",(0,-.5,4.2),(0,2.2,1.),2.,90,"#FFE9CF"); w=ring("stw",.85,.10,dk,44,12); w.location=(1.75,.55,1.0); w.rotation_euler=(math.radians(62),0,0); 
    fr=[Friend("mint",1.75,1.85,1.75,1.05,hat=None),Friend("yellow",-1.75,1.95,1.6,.95,hat=None)]
    # ---- the pane with band, dots and mirror
    p=[]; ce=np.array([0,HH/2]); R0=outline(0.); k=14; V=[P3(*(ce+(q-ce)*(1-i/k)),0.) for i in range(k) for q in R0]+[P3(*ce,0.)]; n=len(R0); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]+[((k-1)*n+j,(k-1)*n+(j+1)%n,k*n) for j in range(n)]; p.append(mesh("gl",V,F,gls)); p.append(strip("edge",R0,outline(.05),mat("gedge","#A9E6EE",.15,coat=.8,emit=.2),.02,.02))
    p.append(strip("band",outline(.05),outline(BAND),blk,.010,.010)); C=[];R=[]
    for i,(d,r) in enumerate(ROWS): e=evenly(outline(BAND+d),.172); e=evenly(np.roll(outline(BAND+d),i%2,axis=0),.172); C+=list(e); R+=[r]*len(e)
    for d,r in ROWS[:4]:
        e=evenly(patch(d+.02,160),.172); C+=[q for q in e if q[1]<HH-BAND-.55]; R+=[r]*len([q for q in e if q[1]<HH-BAND-.55])
    p.append(disks("dots",C,R,blk)); pp=patch(0.); V=[P3(*q,.012) for q in pp]; p.append(mesh("patch",V,[tuple(range(len(V)))],blk,smooth=False)); M0=P3(0,HH-1.05,-.72); mi=box("mirror",tuple(M0),(2.5,.34,.72),mat("mirb","#39435F",.35,coat=.6),.16,6); mi.rotation_euler=(math.radians(-6),0,0); V,F=tube([P3(0,HH-.98,-.02),P3(0,HH-.95,-.55)],.10,10); p+=[mi,mesh("marm",V,F,mat("mirb"))]; pane=group("pane",p)
    V,F=tube([P3(*q,-.22) for q in outline(.17)],.125,12,True); bead=mesh("bead",V,F,glue)
    screws=[]
    for i in range(8): q=loopat(.22,(i+.5)/8); g=group("screw",[lathe("sh",[(0,.20),(.20,.20),(.27,.12),(.27,0),(.10,0),(.09,-.75),(0,-.86)],chrome,26),box("sl",(0,0,.205),(.36,.06,.04),dk,0),box("sl",(0,0,.205),(.06,.36,.04),dk,0)]); screws.append((g,q,rg.uniform(-1,1,3)))
    strands=[mesh("strand",*tube([(0,0,0),(0,0,1)],.05,8),glue) for _ in range(26)]
    # ---- the cut through the edge of the pane
    X=X2; sk=mat("steel","#3B82EE",.3,coat=.8); cut=mat("cutm","#A9C7F7",.4,metal=.2); PR=[(-7,1.66),(-2.95,1.66),(-2.80,1.60),(-2.72,1.46),(-2.72,-.17),(-.45,-.17),(-.45,-.50),(-3.05,-.50),(-3.05,1.30),(-7,1.30)]; o=rslab("fl",PR,3.2,sk,.05); o.location=(X,1.6,0); q=slab("flc",[(x+(.03 if x<-5 else 0),z) for x,z in PR],.01,cut,0); q.location=(X,-.035,0)
    g2=box("g2",(X+2.3,1.6,1.35),(9.7,3.1,.55),mat("glass2","#9FE8FB",.3,spec=.2,alpha=.30),.03); gc=box("g2c",(X+2.3,-.02,1.35),(9.7,.05,.55),mat("gcut","#74D9F0",.35,emit=.05),.02); gl2=group("gl2",[g2,gc]); 
    bs=mat("beadm",GLUE,.45,coat=.4,emit=.08); u=np.linspace(0,1,15); L=[(GX0+.10*math.sin(math.pi*v),GZ0+(GZ1-GZ0)*v) for v in u]; R_=[(GX1-.10*math.sin(math.pi*v),GZ0+(GZ1-GZ0)*v) for v in u[::-1]]; beadc=slab("bd",[(x,z-GZ0) for x,z in L+R_],2.9,bs,0); beadc.location=(X,1.5,GZ0); bandc=box("bandc",(0,0,0),(1.,3.10,.17),blk,0)
    fgl=Friend("pink",X-1.67,-.22,.44,.50,hat=None); dkc=mat("crk","#5B4A44",.9); cracks=[]
    for s in range(7): x0=GX0+.16+.17*s; z=GZ0+.1; pts=[(x0,z)]; [pts.append((min(GX1-.05,max(GX0+.05,pts[-1][0]+rg.uniform(-.16,.16))),pts[-1][1]+rg.uniform(.13,.22))) for _ in range(5)]; V,F=tube([(a,-.02,c) for a,c in pts],.018,6); o=mesh("ck",V,F,dkc); o.location=(X,0,0); cracks.append(o)
    crumb=[(box("crumb",(0,0,0),tuple(rg.uniform(.06,.16,3)),mat("crm","#CDB7A6",.9),.01),rg.uniform(0,1,4)) for _ in range(22)]
    ye=mat("sunm","#FFD23F",.5,emit=.9); sunf=Friend("yellow",X+1.95,1.2,3.28,.70,hat=None); rays_=[lathe("ray",[(0,0),(.13,0),(.0,.42)],ye,14) for _ in range(12)]; pm=mat("pel","#FFF07A",.4,emit=3.2); pel=[[mesh("pel",*tube([(0,0,-.16),(0,0,.16)],.055,8),pm) for _ in range(7)] for _ in range(7)]
    box("room",(X,4.2,-5.0),(40,.3,12.0),mat("inside2","#55649B",.9),0); d=box("dash2",(X+2.2,1.2,-3.1),(5.2,3.0,1.1),mat("dashm"),.3,5); fr.append(Friend("mint",X+1.55,.7,-1.62,.80,hat=None))
    # ---- the pane in the oven
    X=X3; box("ovb",(X,3.,0),(30,.3,30),mat("oven","#33285A",.9),0); strips=[]
    for i in range(76): z=1.55-.0605*(i+.5); m=mat("st%d"%i,"#9BE4F6",.25,coat=.5,emit=.30); strips.append((box("st",(X,.30,z),(7.6,.06,.0605),m,0),m,z))
    [setattr(o,'location',(X2,30,0)) for o in rays_]+[setattr(o,'location',(X2,30,0)) for L in pel for o in L]+[setattr(o,'location',(X2,30,0)) for o,_ in crumb]
    ov=mat("bandhot","#07090F",.5,emit=.0); bandh=box("bh",(X,.16,2.55),(7.6,.10,2.0),ov,0); rowh=[]
    for r in range(8): z=1.55-.30-.50*r; rr_=.20*(1-r/8.6); G=[]; nn=17; G=[ball("dt",(X-3.6+.45*(i+.5*(r%2)),.20,z+.05),rr_,mat("dh%d"%r,"#07090F",.5),18,(1,.14,1)) for i in range(nn)]; rowh.append((G,z))
    flames=[]
    for i in range(9): f=[lathe("fl",[(.34*math.sin(math.pi*v**.62)**.9,1.35*v) for v in np.linspace(0,1,26)],mat("fl0","#FF6A12",.7,emit=.75),30),lathe("fl",[(.19*math.sin(math.pi*v**.62)**.9,.03+.78*v) for v in np.linspace(0,1,20)],mat("fl1","#FFD23F",.7,emit=1.1),24)]; f[1].location=(0,-.25,.02); g=group("flame",f); g.location=(X,0,-9); flames.append(g)
def fly(t,T,v,g=12.):
    q=max(0,t-T); return q,v*q-.5*g*q*q
def heat(u):
    """cold 0 .. hot 1 as a colour"""
    P=[(0,(.33,.83,.97)),(.35,(.62,.86,.80)),(.6,(1.,.80,.32)),(.8,(1.,.48,.12)),(1,(.95,.20,.06))]; x=[p[0] for p in P]; return [float(np.interp(u,x,[p[1][i] for p in P])) for i in range(3)]
def col(m,c,e): b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*[x**2.2 for x in c],1); b.inputs["Emission Color"].default_value=(*[x**2.2 for x in c],1); b.inputs["Emission Strength"].default_value=e
def pose(t):
    bl=[2.0,4.5,6.4,8.9,11.6,13.9,16.,19.,22.6,25.2,27.3]
    A_=t<C2 or t>=C4; el=math.radians(17)
    # ---------------- the whole car
    if A_:
        up=0.; stick=0.
        if a_-.05<t<scr: up=2.5*(1-(1-min(1,(t-a_+.05)/.55))**3)*(1-sm(t,scr-.42,.34)) if t<1e5 else 0
        if t>=glu and t<C2: q=(t-glu)/.95; stick=1.35*math.sin(min(1,q*1.15)*math.pi/2) if q<.82 else max(0.,1.35*(1-((q-.82)/.10)**2)) if q<.92 else .05*math.exp(-6*(q-.92))*abs(math.sin(22*(q-.92)))
        n=up+stick; pane.location=tuple(N_*n); pane.rotation_euler=(-.10*min(1,up/2.5),0,0); show(bead,True)
        for i,o in enumerate(strands):
            on=.04<stick and t<C2; show(o,on)
            if on: q=loopat(.17,(i+.3*math.sin(i*2.3))/len(strands)); a=P3(*q,-.20); b=P3(*q,-.02)+N_*n; u=np.linspace(0,1,12); k=.17*max(.30,1-.55*n); V=np.concatenate([tube([tuple(a+(b-a)*v) for v in u],1.,8)[0]]); V=V.reshape(12,8,3); cc=np.array([a+(b-a)*v for v in u])[:,None,:]; V=cc+(V-cc)*(k*(.35+1.5*np.abs(u-.5)**1.3*1.7))[:,None,None]; move(o,V.reshape(-1,3)) if len(o.data.vertices)==96 else regrow(o,V.reshape(-1,3))
        for i,(g,q,r) in enumerate(screws):
            T0=scr+.08+.05*i; T1=scr+.98+.04*i; on=T0<t<T1+1.2 and t<C2; [show(o,on) for o in g.children]
            if on: s_=min(1.,(t-T0)/.14); s_*=1+.35*math.sin(math.pi*s_); tq,z=fly(t,T1,7.5+1.5*r[0],15); g.location=tuple(P3(*q,.03)+N_*(.8*tq+.35*(1-min(1,s_)))+np.array([1.8*r[1]*tq+.35*q[0]*tq,-3.*tq,z])); g.rotation_mode="QUATERNION"; g.rotation_quaternion=Matrix.Rotation(r[2]*9*tq,4,"X").to_quaternion()@Vector((0,0,1)).rotation_difference(Vector(N_)); g.scale=(max(.02,s_),)*3
        for i,f in enumerate(fr[:2]):
            lk=(0,.1) if t<dot-.1 else (-.9,.8) if t<a_ else (0,.9) if t<C2 else ((-.7,.95) if i==0 else (.7,.95)); f.pose(t,f.p,lk,-.2 if glu<t<glu+1.0 else 1.,hop(t,a_+.1+.1*i,.4,.3),[b+.5*i for b in bl])
        if t<a_: u=sm(t,min(dot-.45,.05),1.30); C=P3(-2.55+.55*sm(t,1.5,3.6),3.35,0); Z=np.array([0,-1.,1.35])*(1-u)+C*u; wide=11.2*(1-u)+3.5*u; el=math.radians(17+10*u); wide*=1-.05*sm(t,2.6,2.3)
        elif t<C2: u=1-sm(t,a_-.02,.55); C=P3(-2.55,3.35,0); Z=np.array([0,-1.,1.75])*(1-u)+C*u; wide=11.4*(1-u)+3.32*u; el=math.radians(17+10*u)
        else: u=sm(t,C4+.25,1.3); C=P3(0,HH-1.15,0); Z=np.array([0,-1.,1.55])*(1-u)+C*u; wide=10.6*(1-u)+4.3*u; el=math.radians(17+2*u)
        for n_,q in(("d",(-2.28,3.02)),("m",(0,HH-1.0)),("gl",(0,.17))): anchor(n_,tuple(P3(*q,.1)))
        anchor("b",tuple(P3(-XT+.55,2.2,-.2)))
    # ---------------- the cut
    elif t<C3:
        X=X2; d=sm(t,sun_+.55,1.25) if t<ban-.12 else 0.; safe=t>=ban-.12; c0=np.array([1.,.435,.694]); c1=np.array([.80,.70,.62]); c=c0*(1-d)+c1*d; col(bs,c,.08*(1-d)); col(fgl.skin,c,.06*(1-d)); hgt=TOPG*(1-.17*d) if not safe else TOPG+(1-TOPG)*sm(t,ban-.05,.25); beadc.scale=(1,1,hgt); sink=.17*d*(GZ1-GZ0); gl2.location=(0,0,0); gl2.rotation_euler=(0,0,0)
        gl2.location=(0,0,-.10*d*(t>sun_+1.0)); gl2.rotation_euler=(0,0,0)
        b=sm(t,ban+.20,1.15) if safe else 0.; show(bandc,b>.01); wB=2.30; bandc.scale=(max(.01,wB*b),1,1); bandc.location=(X-2.48+wB*b/2,1.49,.995)
        fgl.pose(t,(X-1.67,-.22,.40-.10*d),(.5,.75) if t<sun_+.5 or t>ban+1.2 else (.6,.85),1.-2.*d if not safe else (1. if t>ban+1.1 else .0),hop(t,shd+.1,.34,.10)+hop(t,shd+.45,.34,.10),[x+.2 for x in bl])
        for i,o in enumerate(cracks): on=d>.18+.1*i; show(o,on); k_=max(.05,min(1,(d-.15-.1*i)*5))*hgt*.98; o.scale=(1,1,k_); o.location=(X,0,GZ0*(1-k_))
        for i,(o,r) in enumerate(crumb):
            T=sun_+.95+.045*i; q=t-T; on=q>0 and not safe; show(o,on)
            if on: h0=.95*r[0]-.1; tl=math.sqrt(2*(h0+.12+.05)/11) if h0>-.17 else .05; u=min(q,tl); x=GX1-.02+.55*r[1]*u/max(.1,tl)*.9 if i%2 else GX0-.02-.25*r[1]*u/max(.1,tl); o.location=(X+x,-.06-.35*r[2]*min(1,q*2),max(-.12,h0-5.5*u*u)); o.rotation_euler=(r[3]*9*u,r[1]*7*u,0)
        # sunlight
        S=np.array([X+1.95,1.2,3.28]); sunf.pose(t,tuple(S),(-.75,-.75),1.,0.,bl); a0=t*.5
        for i,o in enumerate(rays_): a=a0+TAU*i/12; r=.88+.06*math.sin(t*5+i); o.location=(S[0]+r*math.cos(a),S[1],S[2]+r*math.sin(a)); o.rotation_euler=(0,math.pi/2-a,0)
        on0=sm(t,sun_+.1,.3)
        for j,L in enumerate(pel):
            tx=(-2.15,-1.67,-1.19,-.05,.75,1.55,2.4)[j]; zt=1.07 if j<3 else -3.0; e=np.array([X+tx,-.05 if j<3 else .5,zt]); st=S+np.array([(-.75+.10*j) if j<3 else (-.2+.1*j),-1.25,-.48]); dv=e-st; ln=np.linalg.norm(dv); dv=dv/ln; stop=ln-(0 if j<3 else .2)
            for k,o in enumerate(L):
                s=((t*2.9+k*ln/len(L)+.23*j)%ln); s_=s; vis=on0>.5 and s<stop-.12 and s>.1; show(o,vis)
                if vis: o.location=tuple(st+dv*s); o.rotation_mode="QUATERNION"; o.rotation_quaternion=Vector((0,0,1)).rotation_difference(Vector(dv)); o.scale=(1,1,1)
        fr[2].pose(t,fr[2].p,(-.8,.9),-.6*(d>.3)+.9*(d<=.3),0.,[x+.4 for x in bl]); Z=np.array([X-.15,0,.72]); wide=6.5-.2*sm(t,C2,5.); el=math.radians(9)
        anchor("gl",(X-1.67,-.3,-.35)); anchor("sun",(X+1.9,1.,4.05)); anchor("band",(X-1.45,-.1,1.03)); anchor("pane",(X+1.7,-.1,1.35)); anchor("body",(X-2.9,-.1,1.5))
    # ---------------- the oven
    else:
        X=X3; h=sm(t,hrd+.15,1.0); dots=sm(t,fad,.25) if t>=fad else 0.; col(ov,tuple(np.array([.03,.035,.06])*(1-h)+np.array([.93,.20,.03])*h),.30*h)
        sh=0.
        for o,m,z in strips:
            y=(1.55-z)/4.6
            if dots<=0: u=0.
            else: k=min(1.,max(0.,(t-fad)/1.9)); u=max(0.,1-y/max(.02,.95*k))*.98
            col(m,heat(u*h if dots>0 else 0.),.55)
        for r,(G,z) in enumerate(rowh):
            T=fad+.10+.21*r; q=min(1.,max(0.,(t-T)/.18)); s=q*(1+.4*math.sin(math.pi*q)); [(show(o,q>0),setattr(o,"scale",(max(.01,s),.14,max(.01,s)))) for o in G]; y=(1.55-z)/4.6; c=np.array(heat(min(1,(1-y)*1.0)))*h; m=G[0].data.materials[0]; col(m,tuple(np.array([.03,.035,.06])*.55+np.array([.98,.28,.05])*.45*(1-y)),.5*(1-y)*h)
        for i,g in enumerate(flames): s=.95+.16*math.sin(t*11+i*1.9)+.08*math.sin(t*17+i); g.location=(X-3.2+.8*i,-.4,-4.55+.05*math.sin(i)); g.scale=(1.+.05*math.sin(t*13+i),1,1.05*s); g.rotation_euler=(0,.10*math.sin(t*7+i*1.3),0)
        Z=np.array([X,0,-.20]); wide=6.3; el=math.radians(3); anchor("edge",(X,0,1.55)); anchor("hot",(X-2.0,0,2.3)); anchor("cold",(X-1.9,0,-1.2)); anchor("bot",(X,0,-2.9))
    camera(tuple(Z+40*np.array([.02*math.sin(t*.5),-math.cos(el),math.sin(el)])),tuple(Z),wide)
def regrow(o,V):
    k=8; n=len(V)//k; F=[(i*k+j,(i+1)*k+j,(i+1)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n-1) for j in range(k)]; me=o.data; ms=list(me.materials); me.clear_geometry(); me.from_pydata([tuple(v) for v in V],[],F); me.update(); [p.__setattr__("use_smooth",True) for p in me.polygons]
if __name__=="__main__": build(); run(pose)
