"""The reverse sprinkler. One file for the Short and for puzzle 12 of the film x23; what is shown when follows from the beats.
lawn: a sprinkler sprays and spins | tank: the same one under water, Pink sucks | bottle: Feynman's glass bottle, until it bursts | many: one turns this way, one that way, one not at all | float: it hangs from a life ring and turns very slowly | top: cut open, seen from above, beads swim with the computed flow (flow.cpp) | moon: the end of the film"""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import shape as SH
from shape import RI,RO,HI,HO,XB,RB,YE
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); BIG=1e6
YEL_,RED_,CYA_,NAV_="#FFC93C","#F2404F","#39DDFF","#13264C"
ZC=1.25; OM=3.0; SLOW=OM/50; FAST_=10.; TX,TY,TZ=2.72,2.34,2.72; LEV=2.28; G_=7.5
FILM="bang" in B_; TT=Q("tank",3.); FEY=Q("feyn",BIG); BANG=Q("bang",BIG); OTH=Q("others",BIG); FLO=Q("float_",BIG) if FILM else TT; TURN=Q("turned",BIG) if FILM else Q("go",8.); INS=Q("inside",14.); FAST=Q("slow",BIG)+1.45; BACK=Q("moon",BIG) if FILM else Q("years",BIG); END=Q("total",30.)
def mode(t):
    if t<TT: return "lawn"
    if t>=BACK: return "moon" if FILM else "float"
    if t>=INS: return "top"
    if t>=FLO: return "float"
    if t>=OTH: return "many"
    if t>=FEY: return "bottle"
    return "tank"
def rotz(P,a): c,s=math.cos(a),math.sin(a); P=np.asarray(P,float); return np.stack([P[...,0]*c-P[...,1]*s,P[...,0]*s+P[...,1]*c]+([P[...,2]] if P.shape[-1]>2 else []),-1)
# ---- many small balls in one mesh
def _unit(n=10,m=6): 
    V=[(0,0,1.)]+[(math.sin(math.pi*i/m)*math.cos(math.tau*j/n),math.sin(math.pi*i/m)*math.sin(math.tau*j/n),math.cos(math.pi*i/m)) for i in range(1,m) for j in range(n)]+[(0,0,-1.)]; F=[(0,1+j,1+(j+1)%n) for j in range(n)]+[(1+(i-1)*n+j,1+i*n+j,1+i*n+(j+1)%n,1+(i-1)*n+(j+1)%n) for i in range(1,m-1) for j in range(n)]+[(len(V)-1,1+(m-2)*n+(j+1)%n,1+(m-2)*n+j) for j in range(n)]; return np.array(V),F
UV_,UF_=_unit()
class Swarm:
    def __init__(s,name,n,m): k=len(UV_); s.n=n; s.o=mesh(name,np.zeros((n*k,3)),[tuple(q+i*k for q in f) for i in range(n) for f in UF_],m)
    def set(s,P,R,on=True):
        show(s.o,on)
        if not on: return
        P=np.asarray(P,float).reshape(-1,3)[:s.n]; R=np.broadcast_to(np.asarray(R,float),(len(P),)); X=np.zeros((s.n,3)); r=np.zeros(s.n); X[:len(P)]=P; X[len(P):,2]=-50; r[:len(P)]=R; move(s.o,(X[:,None]+r[:,None,None]*UV_[None]).reshape(-1,3))
def sweep(name,P,prof,mats,mi,ends=True):
    """profile [(sideways, up)…] moved along the flat path P (k,2) at height 0"""
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); q=np.asarray(prof,float); k=len(q); V=np.concatenate([np.stack([P[i,0]+N[i,0]*q[:,0],P[i,1]+N[i,1]*q[:,0],q[:,1]],1) for i in range(len(P))]); F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(P)-1) for j in range(k)]; M=[mi[j] for i in range(len(P)-1) for j in range(k)]
    if ends: F+=[tuple(range(k))[::-1],tuple((len(P)-1)*k+j for j in range(k))]; M+=[mi[0]]*2
    return mesh(name,V,F,mats,mi=M)
def arc(r,a0,a1,n=40): return [(r*math.cos(a),r*math.sin(a)) for a in np.linspace(a0,a1,n)]
def sprinkler(tag):
    """closed: red arms, yellow nozzles and hub"""
    red=mat("sred",RED_,.32,coat=.7,emit=.05); ye=mat("syel",YEL_,.34,coat=.6,emit=.06); dk=mat("sdk",NAV_,.6); o=[]
    for s in(1,-1):
        P=SH.arm(28)*s; o.append(mesh("arm"+tag,*tube(np.c_[P,0*P[:,0]],RO,18),red)); e=P[-1]; d=np.array([0,-1.])*s; o.append(mesh("noz"+tag,*tube([(*(e-d*.16),0),(*(e+d*.05),0)],RO+.045,22),ye)); q=ball("hole"+tag,(*(e+d*.052),0),RI+.02,dk,20,(1,.06,1)); o.append(q)
    o.append(lathe("hub"+tag,[(0,-.30),(.50,-.30),(HO,-.20),(HO,.20),(.52,.31),(0,.31)],ye,48)); o.append(lathe("cap"+tag,[(0,.30),(.30,.30),(.27,.42),(.16,.47),(0,.47)],red,32)); return o
def opened():
    """the same one cut in half, for the view from above"""
    red=mat("sred",RED_,.32,coat=.7,emit=.05); cut=mat("scut","#FFD7DB",.5,emit=.35); flo=mat("sflo",NAV_,.75,spec=.1); ye=mat("syel",YEL_,.34,coat=.6,emit=.06); cuy=mat("scuy","#FFF0BF",.5,emit=.35); k=12; o=[]
    pr=[(RO*math.cos(a),RO*math.sin(a)) for a in np.linspace(math.pi,math.tau,k)]+[(RI*math.cos(a),RI*math.sin(a)) for a in np.linspace(math.tau,math.pi,k)]; mi=[0]*(k-1)+[1]+[2]*(k-1)+[1]
    for s in(1,-1): P=np.array([p for p in SH.arm(36,x0=HI-.02)])*s; o.append(sweep("half",P,pr,[red,cut,flo],mi)); e=P[-1]; d=np.array([0,-1.])*s; o.append(sweep("hnoz",[e-d*.20,e-d*.07,e+d*.05],[((RO+.05)*math.cos(a),(RO+.05)*math.sin(a)) for a in np.linspace(math.pi,math.tau,k)]+[(RO*math.cos(a),RO*math.sin(a)+.002) for a in np.linspace(math.tau,math.pi,k)],[ye,cuy,ye],mi))
    g=math.asin(RI/HI)
    for a0,a1 in((g,math.pi-g),(math.pi+g,math.tau-g)): o.append(sweep("hwal",arc((HI+HO)/2,a0,a1,48),[(-(HO-HI)/2,0),((HO-HI)/2,0),((HO-HI)/2,-.34),(-(HO-HI)/2,-.34)],[ye,cuy],[1,0,0,0]))
    o.append(lathe("hflo",[(0,-RI-.02),(HI+.02,-RI-.02),(HI+.02,-.36),(0,-.36)],flo,48)); return o
def frame(tag,sc=1.):
    """open glass tank"""
    g=mat("tank","#EAF4FF",.03,alpha=.045,spec=.5); ed=mat("tanke","#F4FAFF",.06,alpha=.55,spec=.8,emit=.10); d=.05; X,Y,Z=TX,TY,TZ; o=[]
    for at,sz in(((0,-Y-d/2,Z/2+.04),(2*X+2*d,d,Z)),((0,Y+d/2,Z/2+.04),(2*X+2*d,d,Z)),((-X-d/2,0,Z/2+.04),(d,2*Y,Z)),((X+d/2,0,Z/2+.04),(d,2*Y,Z))): o.append(box("gl"+tag,at,sz,g,0))
    for z in(.05,Z+.05):
        o+=[box("edg"+tag,(0,y,z),(2*X+.16,.10,.07),ed,.02,2) for y in(-Y-d/2,Y+d/2)]+[box("edg"+tag,(x,0,z),(.10,2*Y+.06,.07),ed,.02,2) for x in(-X-d/2,X+d/2)]
    o+=[box("edv"+tag,(x,y,Z/2),(.07,.07,Z),ed,.02,2) for x in(-X-d/2,X+d/2) for y in(-Y-d/2,Y+d/2)]; return o
def wmats(): return [mat("wtop","#5CC4FF",.05,alpha=.20,spec=.5,coat=.35,emit=.08),mat("wbody","#1E9BFF",.08,alpha=.13,spec=.3,emit=.12)]
NX,NY=44,30; gx,gy=np.meshgrid(np.linspace(-TX+.01,TX-.01,NX+1),np.linspace(-TY+.01,TY-.01,NY+1),indexing="ij")
def water(tag):
    M=NY+1; N=(NX+1)*M; F=[(i*M+j,(i+1)*M+j,(i+1)*M+j+1,i*M+j+1) for i in range(NX) for j in range(NY)]; mi=[0]*len(F); rim=[(i,0) for i in range(NX+1)]+[(NX,j) for j in range(1,NY+1)]+[(i,NY) for i in range(NX-1,-1,-1)]+[(0,j) for j in range(NY-1,0,-1)]; R=[i*M+j for i,j in rim]; m=len(R); K=[k for k in range(m) if not(rim[k][1]==NY and rim[(k+1)%m][1]==NY)]; F+=[(N+k,N+(k+1)%m,R[(k+1)%m],R[k]) for k in K]; mi+=[1]*len(K); o=mesh("water"+tag,np.zeros((N+m,3)),F,wmats(),mi=mi); o["rim"]=R; return o
def setwater(o,t,lev,amp=1.,z0=.06):
    z=lev+amp*(.012*np.sin(2.3*gx+1.9*t)+.009*np.sin(3.9*gx-2.6*t+1.7*gy)); top=np.stack([gx,gy,z],-1).reshape(-1,3); R=list(o["rim"]); bt=top[R].copy(); bt[:,2]=z0; move(o,np.concatenate([top,bt]))
def spline(P,n=60):
    P=np.asarray(P,float); u=np.linspace(0,len(P)-1,n); i=np.clip(u.astype(int),0,len(P)-2); f=(u-i)[:,None]; q=lambda k:P[np.clip(k,0,len(P)-1)]; a,b,c,d=q(i-1),q(i),q(i+1),q(i+2); return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
PINK_AT=(1.72,TY+.10,TZ+.68); YEL_AT=(-1.62,TY+.10,TZ+.68); MOUTH=(1.72,TY-.72,TZ+.44)
HOSE=spline([(.0,.0,.14),(1.6,-.15,.12),(2.9,.2,.13),(3.18,1.1,.9),(3.15,1.5,2.2),(2.75,1.45,3.15),(2.1,1.5,3.30),MOUTH],120); HOSE0=spline([(.0,.0,.14),(1.5,-.2,.12),(3.2,.3,.12),(5.5,.1,.12),(9.,.9,.12),(14.,.4,.12)],120); STRAW=spline([MOUTH,(1.25,1.25,3.42),(.62,.62,3.60),(.10,.12,3.40),(0,0,2.9),(0,0,2.2),(0,0,1.5)],90)
HOSEB=spline([(.0,.0,.14),(1.4,-.3,.12),(2.8,-.9,.12),(3.9,-1.15,.16),(4.5,-1.2,.42)],90)
BOT=[(0,.06),(1.75,.06),(2.18,.20),(2.36,.62),(2.38,1.9),(2.24,2.45),(1.75,2.92),(1.05,3.22),(.58,3.45),(.46,3.72),(.46,4.20)]
def build():
    global clo,ope,post,tank,wat,hose,hose0,hoseb,bump,straw,float_,bottle,bwat,pump,drops,splash,beads,bed,pink,yel,A1,A2,A3,fan,marks,shards,burst,puddle,many,moon,walker,dots,corks
    garden(lambda x,y:0.,size=11.,n=40); area("soft",(-6,-9,12),(0,0,1),8,520,"#FFF4E0")
    clo=group("closed",sprinkler("")); ope=group("opened",opened()); st=mat("steel","#C9D3E2",.3,metal=.6,spec=.6); post=group("post",[lathe("pst",[(0,0),(.42,0),(.40,.07),(.13,.12),(.13,ZC-.28),(0,ZC-.28)],st,28)])
    tank=group("tank",frame("")); wat=water(""); gr=mat("hose","#2FA85A",.45,coat=.4); hose=mesh("hose",*tube(HOSE,.105,12),gr); hose0=mesh("hose0",*tube(HOSE0,.105,12),gr); hoseb=mesh("hoseb",*tube(HOSEB,.105,12),gr); bump=Swarm("bump",16,gr)
    wh,rd=mat("lwh","#FFFFFF",.4,coat=.5,emit=.05),mat("lrd","#F2404F",.4,coat=.5,emit=.05); V,F=tube(STRAW,.085,14); mi=[(i//4)%2 for i in range(len(STRAW)-1) for _ in range(14)]+[0,0]; straw=mesh("straw",V,F,[wh,rd],mi=mi)
    a=np.arange(64)/64*math.tau; V,F=tube(np.stack([.66*np.cos(a),.66*np.sin(a),0*a],1),.20,18,True); lr=mesh("life",V,F,[wh,rd],mi=[(i//8)%2 for i in range(64) for _ in range(18)]); lr.location=(0,0,LEV+.02-ZC); nk=mat("syel",YEL_,.34,coat=.6,emit=.06); up=lathe("neck",[(.36,.28),(.36,LEV-ZC+.16),(.30,LEV-ZC+.16),(.30,.28)],nk,36); spk=[mesh("spk",*tube([(.34*math.cos(b),.34*math.sin(b),LEV-ZC+.06),(.58*math.cos(b),.58*math.sin(b),LEV-ZC+.04)],.045,10),nk) for b in(.5,.5+math.tau/3,.5+2*math.tau/3)]; float_=group("float",[lr,up]+spk)
    # Feynman's bottle
    gl=mat("bott","#E6F6EE",.03,alpha=.085,spec=.6); be=mat("botte","#F4FFF8",.06,alpha=.50,spec=.8,emit=.10); c=[lathe("bot",BOT,gl,56)]
    for r,z in((1.78,.07),(.48,4.20)): q=ring("botr",r,.05,be,56,10); q.location.z=z; c.append(q)
    ck=lathe("cork",[(0,4.02),(.42,4.02),(.47,4.50),(0,4.50)],mat("cork","#C98B4B",.85),28); corks=ck; air=mesh("air",*tube(spline([(0,0,4.45),(-.1,0,4.95),(-1.3,-.1,5.15),(-3.0,-.2,4.2),(-3.9,-.3,2.2),(-4.05,-.35,.5)],60),.07,10),mat("air","#3B4664",.5)); bottle=group("bottle",c); z1=2.50; pr=[(r-.035,z) for r,z in BOT if z<z1]; bwat=lathe("bwat",pr+[(2.20,z1),(0,z1)],mat("bwat","#1E9BFF",.06,alpha=.22,spec=.5,emit=.18),48)
    pc=mat("pump","#3D8BFF",.35,coat=.5); pump=[air,lathe("pcy",[(0,0),(.55,0),(.52,.09),(.24,.12),(.24,1.35),(0,1.35)],pc,28),mesh("rod",*tube([(0,0,0),(0,0,1.35)],.055,10),mat("steel","#C9D3E2",.3)),box("grip",(0,0,1.35),(1.05,.20,.20),mat("grip",RED_,.4,coat=.4),.09,4)]
    for o in pump[1:]: o.location=(-4.05,-.35,0)
    dw=mat("drop","#9FDCFF",.06,spec=.9,coat=.6,emit=.30); drops=Swarm("drops",420,dw); splash=Swarm("splash",240,dw); burst=Swarm("burst",420,mat("drop2","#59BEFF",.06,spec=.9,coat=.6,emit=.28)); beads=[Swarm("bdy",420,mat("bdy","#FFB400",.5,emit=.62)),Swarm("bdc",420,mat("bdc","#19C3FF",.5,emit=.62))]
    bed=box("bed",(0,0,ZC-.75),(16,16,.1),mat("bed","#2C7FD0",.9,spec=.05,emit=.10),0); pink=Friend("pink",0,0,.5,.72); yel=Friend("yellow",0,0,.5,.72)
    def arrow3(name,r,a0,a1,w,col,h=.10):
        """a flat bent arrow; the head is at a1"""
        n=30; s=1 if a1>a0 else -1; ah=a1-s*.30; V=[];F=[]
        for a in np.linspace(a0,ah,n): V+=[(q*math.cos(a),q*math.sin(a),z) for q,z in((r-w/2,0),(r+w/2,0),(r+w/2,h),(r-w/2,h))]
        F+=[(4*i+j,4*i+(j+1)%4,4*i+4+(j+1)%4,4*i+4+j) for i in range(n-1) for j in range(4)]+[(0,1,2,3)]; k=len(V); T=[((r-w*1.15)*math.cos(ah),(r-w*1.15)*math.sin(ah)),((r+w*1.15)*math.cos(ah),(r+w*1.15)*math.sin(ah)),(r*math.cos(a1),r*math.sin(a1))]; V+=[(*p,0) for p in T]+[(*p,h) for p in T]; F+=[(k,k+1,k+2),(k+3,k+4,k+5),(k,k+1,k+4,k+3),(k+1,k+2,k+5,k+4),(k+2,k,k+3,k+5)]; return mesh(name,V,F,mat("ar"+col,col,.5,emit=.75),smooth=False)
    A1=arrow3("aG",2.42,math.radians(-142),math.radians(-38),.30,YEL_); A2=[arrow3("aS",2.15,math.radians(-80),math.radians(-14),.30,YEL_),arrow3("aO",2.15,math.radians(-100),math.radians(-166),.30,"#FF6FA0")]; A3=arrow3("aT",1.28,math.radians(150),math.radians(66),.24,"#FF6FA0")
    fan=mesh("fan",np.zeros((2*41,3)),[(2*i,2*i+1,2*i+3,2*i+2) for i in range(40)],mat("fan","#FF6FA0",.6,emit=.9)); marks=[mesh("mrk",*tube([(0,0,0),(.34,0,0)],.035,8),mat("mrk","#FFFFFF",.5,emit=.8)) for _ in range(2)]
    def jet(c_): V=[(0,-.028,0),(.80,-.028,0),(.80,-.085,0),(1.,0,0),(.80,.085,0),(.80,.028,0),(0,.028,0)]; return mesh("jet"+c_,V,[tuple(range(7))],mat("jet"+c_,c_,.5,emit=.9),smooth=False)
    dots=[jet("#FFF3C4"),jet("#DDF7FF")]
    # the bottle in pieces
    global SHV; rs=np.random.default_rng(5); p=np.array(BOT); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; prof=lambda u:np.stack([np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1])],-1); shards=[]; SHV=[]; nu,na=8,13; gs=mat("shard","#F2FFFA",.03,alpha=.42,spec=.9,emit=.18)
    for i in range(1,nu):
        for j in range(na):
            u0,u1=d[-1]*i/nu,d[-1]*(i+1)/nu; a0,a1=math.tau*(j+.5*(i%2))/na,math.tau*(j+1+.5*(i%2))/na; q=[(u0+.10*rs.random()*(u1-u0),a0),(u0,(a0+a1)/2+.1*rs.normal()),(u0+.15*(u1-u0),a1),(u1,a1-.1*rs.random()),(u1-.2*rs.random()*(u1-u0),(a0+a1)/2),(u1,a0+.1*rs.random())]; V=[]
            for uu,aa in q: rr_,zz=prof(uu); V.append((rr_*math.cos(aa),rr_*math.sin(aa),zz))
            V=np.array(V); ce=V.mean(0); o=mesh("sh",V-ce,[tuple(range(6))],gs,smooth=False); o.location=tuple(ce); shards.append(o); r_=np.array([ce[0],ce[1],0]); r_/=np.linalg.norm(r_)+1e-6; SHV.append((ce,r_*rs.uniform(3.,7.)+np.array([0,0,rs.uniform(1.5,6.5)]),rs.normal(size=3),rs.uniform(4,13)))
    global BUR; n=420; r=2.2*np.sqrt(rs.random(n)); a=rs.random(n)*math.tau; P0=np.stack([r*np.cos(a),r*np.sin(a),rs.uniform(.2,2.4,n)],1); dirv=np.stack([np.cos(a),np.sin(a),0*a],1); BUR=(P0,dirv*(rs.uniform(1.5,6.5,n)*(.4+r/2.2))[:,None]+np.array([0,0,1.])*rs.uniform(1.,7.5,n)[:,None],rs.uniform(.05,.17,n)); puddle=lathe("pud",[(0,.03),(1.,.03),(1.,.0)],mat("pud","#4DB4F5",.08,alpha=.55,spec=.9,coat=.6,emit=.12),56)
    many=[]
    if FILM:
        for i in range(3): tk=frame("m%d"%i); w=box("mw%d"%i,(0,0,LEV/2+.05),(2*TX-.03,2*TY-.03,LEV),mat("mwat","#1E9BFF",.06,alpha=.20,spec=.4,emit=.16),0); g=group("m%d"%i,tk+[w]); sp=group("ms%d"%i,sprinkler("m%d"%i)+[]); ps=lathe("mps%d"%i,[(0,0),(.42,0),(.40,.07),(.13,.12),(.13,ZC-.28),(0,ZC-.28)],st,20); sp.parent=g; ps.parent=g; sp.location=(0,0,ZC); g.scale=(.56,)*3; g.location=((-2.75,.75,4.25)[i],-.2,0); many.append((g,sp,ps))
        mo=ball("moon",(0,0,0),3.0,mat("moon","#D9DCE6",.95,emit=.30),72); cr=mat("crat","#B4B9C8",.95,emit=.22); cs=[]
        for x,y,z,r in((-.45,-.75,.35,.52),(.35,-.85,-.05,.40),(-.15,-.9,-.45,.34),(.62,-.6,.45,.30),(-.75,-.6,-.15,.26),(.1,-.8,.62,.22),(.55,-.75,-.5,.28)): v=Vector((x,y,z)).normalized(); q=ball("cr",tuple(v*2.93),r,cr,28,(1,1,.22)); q.rotation_euler=v.to_track_quat("Z","Y").to_euler(); cs.append(q)
        fl=[mesh("fpo",*tube([(.75,-.1,2.85),(.75,-.1,4.25)],.035,8),mat("steel","#C9D3E2",.3)),box("ffl",(1.14,-.1,4.00),(.74,.03,.46),mat("ffl",YEL_,.6,emit=.3),.01)]; moon=group("moong",[mo]+cs+fl); walker=(Friend("white",0,0,.5,.52,hat=""),ball("visor",(0,0,0),.72,mat("visor","#DFF3FF",.03,alpha=.20,spec=.9,coat=.5),32))
    swim()
def swim():
    """beads in the cut-open sprinkler, in its own (turning) frame, 30 positions a second"""
    global TR; F_=SH.Flow(D_+"/flow.bin") if os.path.exists(D_+"/flow.bin") else None; n=420; TR=[]; T0,T1=INS-.1,min(BACK,END)+.1; K=max(1,int((T1-T0)*30)+2)
    if F_ is None or INS>1e5: TR=None; return
    for side in(1,-1):
        rg=np.random.default_rng(7+side); e=np.array([XB+RB,-YE])*side
        def seed(k): a=rg.uniform(-math.pi,0,k)*(1 if side>0 else 1); r=rg.uniform(.10,.52,k); q=np.stack([np.cos(a)*r,np.sin(a)*r*.98],1); return e+q*(1 if side>0 else -1)
        P=seed(n); Z=rg.uniform(-.11,.02,n); L=rg.uniform(0,3.,n); ph=rg.random(n); sz=np.zeros(n); out=[]; dt=1/120
        for f in range(-90,K):
            for _ in range(4):
                V=F_.at(P); v2=F_.at(P+V*dt*.5*1.45); P=P+v2*dt*1.45; L+=dt; r=np.hypot(P[:,0],P[:,1]); gone=(r<.33)&(rg.random(n)<dt*1.9); lost=(np.abs(P[:,0])>2.15)|(np.abs(P[:,1])>1.36)|((L>6.5)&(r>.6)); stuck=(np.linalg.norm(V,axis=1)<.03)&(r<2.)&(L>1.2)&(rg.random(n)<dt*2); k=gone|lost|stuck
                if k.any(): P[k]=seed(int(k.sum())); L[k]=0; sz[k]=0
            sz=np.minimum(1,sz+.16); f>=0 and out.append((P.copy(),Z.copy(),sz.copy()))
        TR.append(out)
def emitted(t):
    """water from the two nozzles while it spins: every drop flies on its own"""
    rate,jet,up=150.,7.0,2.3; T1=(up+math.sqrt(up*up+2*G_*ZC))/G_; te=np.arange(math.ceil((t-T1)*rate),math.floor(t*rate)+1)/rate; te=te[te<TT-.12] if TT<BIG else te; P=[];
    for s in(1,-1):
        h=np.array([XB+RB,-YE-.05])*s; i=np.round(te*rate); j=.5*(np.sin(i*12.9898)*43758.5453%1-.5); k=.5*(np.sin(i*78.233)*12543.123%1-.5); a=OM*te+TH0; p0=rotz(np.broadcast_to(h,(len(te),2)),0)[...]; c,sn=np.cos(a),np.sin(a); R=lambda x,y:np.stack([x*c-y*sn,x*sn+y*c],1); X0=R(h[0]+0*te,h[1]+0*te); d=np.array([0,-1.])*s; V=R(d[0]*jet+k*.9,d[1]*jet*(1+.10*j))+OM*np.stack([-X0[:,1],X0[:,0]],1); u=(t-te)[:,None]; q=X0+V*u; z=ZC+(up*(1+.22*k))*u[:,0]-.5*G_*u[:,0]**2; P.append(np.c_[q,z])
    P=np.concatenate(P) if P else np.zeros((0,3)); return P[P[:,2]>.04]
STOP=math.radians(24 if not FILM else 12); TH0=STOP-OM*(TT-.02)-OM*.16      # so that the S lies broadside when it has stopped
def theta(t):
    """angle of the sprinkler"""
    m=mode(t); tb=TT-.02
    if m=="lawn" and t<tb: return TH0+OM*t
    stop=TH0+OM*tb+OM*.16*(1-math.exp(-max(0,t-tb)/.16))
    if m=="top": return math.radians(8 if WIDE>1 else 84)-SLOW*(t-INS)
    if m=="tank": return stop
    if m=="bottle": h=Q("harder",BANG); return math.radians(-14)+(math.radians(2.4)*math.sin(t*23)*min(1,max(0,(t-h)/.8)) if t>h and t<BANG else 0)
    s0=base()
    return s0-SLOW*(max(0,min(t,FAST)-TURN)+FAST_*max(0,t-FAST))      # slow, then ten times as fast (it says so in the picture)
def base():
    """angle at which the slow turn begins"""
    return STOP
def pose(t):
    m=mode(t); th=theta(t); under=m in("tank","float","moon"); wet=m=="lawn" or t<TT+.4; bob=.018*math.sin(2.1*t) if m in("float","moon") else 0.
    fall=0. if t>=TT+.42 else 9.*(1-((t-TT+.0)/.42)**2) if t>=TT else 30.; fall+=.10*abs(math.sin((t-TT-.42)*13))*math.exp(-9*(t-TT-.42)) if TT+.42<t<TT+1.2 else 0.; lev=.12+(LEV-.12)*sm(t,TT+.50,.95) if (m=="tank" or not FILM and t<INS) else LEV
    for o in clo.children: show(o,m!="top" and m!="many")
    for o in ope.children: show(o,m=="top")
    clo.location=(0,0,ZC+bob); clo.rotation_euler=(0,0,th); ope.location=(0,0,ZC); ope.rotation_euler=(0,0,th)
    fl_on=m in("float","moon") and (FILM or t>TT+.62); [show(o,fl_on) for o in float_.children]; float_.location=(0,0,ZC+bob); float_.rotation_euler=(0,0,th); [show(o,m in("lawn","tank","bottle") or (m=="float" and not fl_on)) for o in post.children]
    [show(o,under and t>=TT) for o in tank.children]; tank.location=(0,0,fall if (m=="tank" or not FILM and t<TT+1.3) else 0); show(wat,under and t>TT+.50); under and setwater(wat,t,lev,1.+3*math.exp(-2.5*max(0,t-TT-.5)))
    show(hose0,m=="lawn"); show(hose,m=="tank" and t>TT+.42); show(hoseb,m=="bottle" and t<BANG); show(straw,m in("float","moon") and fl_on)
    hs,d_=(HOSE0,-1) if m=="lawn" else (HOSE,1) if m=="tank" else (HOSEB,1); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(hs,axis=0),axis=1))]; su=Q("suck",TT+2); run=(m=="lawn") or (m=="tank" and t>su) or (m=="bottle" and t<BANG); q=(np.arange(16)*.95+d_*2.6*t)%(16*.95); q=q[(q>.35)&(q<L[-1]-.15)]; bump.set(np.stack([np.interp(q,L,hs[:,k]) for k in range(3)],1),.165,run)
    P=emitted(t) if wet else np.zeros((0,3)); drops.set(P,.066,wet); sp=m=="bottle" and t<BANG
    if sp: n=150; u=((t*1.9+np.arange(n)/n)%1)*.62; i=np.arange(n); j=np.sin(i*12.9898)*43758.5453%1-.5; k=np.sin(i*78.233)*12543.123%1-.5; pw=.55+.75*sm(t,Q("harder",BANG)-.1,1.6); splash.set(np.stack([4.5+u*(1.9+j)*pw*1.5,-1.2+k*1.1*u,.42+(3.0*pw)*u-.5*G_*u*u],1),np.where(.42+(3.0*pw)*u-.5*G_*u*u>.03,.05,0.))
    else: splash.set([],0,False)
    # friends
    hit=m=="lawn"; su_on=(m=="tank" and t>su) or (m in("float","moon") and fl_on and t>(su if not FILM else FLO))
    if m=="lawn": pa,ya=(1.75,3.15,.72),(-1.75,3.15,.72)
    elif m in("tank","float","moon"): k=sm(t,TT+.45,.45) if (m=="tank" or not FILM and t<TT+1.2) else 1.; h=1.6*4*k*(1-k); pa=tuple(lerp(np.array((1.75,3.15,.72)),np.array(PINK_AT),k)+np.array([0,0,h])); ya=tuple(lerp(np.array((-1.75,3.15,.72)),np.array(YEL_AT),k)+np.array([0,0,h]))
    elif m=="bottle": pa,ya=(4.9,1.3,.72),(-4.05,.85,.80)
    else: pa=ya=(0,0,-30)
    vis=m not in("top","many"); up_y=0.
    if m=="bottle": h=Q("harder",BANG); fr=1.3+1.7*sm(t,h-.1,1.5); ph_=(t-FEY)*fr*math.tau/2; z=.48*(.5+.5*math.cos(ph_)) if t<BANG else .48; pump[2].location=(-4.05,-.35,z); pump[3].location=(-4.05,-.35,1.35+z); up_y=.10+z*.45; u=(t-BANG)/1.25; up_y=up_y if t<BANG else (3.0*4*u*(1-u) if 0<u<1 else 0.)
    [show(o,m=="bottle") for o in pump]; pump[0].hide_render=not(m=="bottle" and t<BANG)
    blink=any(0<(t-b)%2.6<.10 for b in(.4,1.5)); look_c=(0,0,ZC); ps=pink.see(look_c); ys=yel.see(look_c)
    pink.pose(t,pa,ps,-.25 if su_on and m!="moon" else (-.35 if hit else 1.),hop(t,.5,.4,.35) if hit else 0.,(1.3,4.1,7.7,11.9,15.3,20.6,25.2,31.4,37.,43.,49.,55.),on=vis); yel.pose(t+.4,ya,ys,(-1. if m=="bottle" and BANG<t<BANG+1.5 else (-.35 if hit else 1.)),up_y+(hop(t,.9,.4,.35) if hit else 0.),(2.4,5.2,9.3,13.1,17.7,23.3,29.,34.,40.1,46.,52.),on=vis)
    # arrows
    ask=(m in("tank","float")) and Q("same",BIG)-.05<=t and t<(Q("mach",BIG) if FILM else Q("go")); show(A1,m=="lawn" and t>Q("spin_",.6)); A1.location=(0,0,.10); A1.rotation_euler=(0,0,0)
    for o,b in zip(A2,("same","other")): g=min(1,max(0,(t-Q(b,BIG)+.05)/.22)); on=ask and g>0; show(o,on); o.location=(0,0,TZ+.32); o.scale=(max(.02,g),)*3
    ro=m=="float" and t>(TURN if not FILM else Q("other2",BIG)); g=min(1,max(0,(t-(TURN if not FILM else Q("other2",BIG)))/.25)); 
    if ro: show(A2[1],True); A2[1].location=(0,0,TZ+.32+.04*math.sin(t*5)); A2[1].scale=(max(.02,g),)*3
    tr=m=="float" and t>TURN+.1 and t<INS; show(fan,tr); [show(o,tr) for o in marks]
    if tr:
        b0=base(); V=[]
        for i in range(41): a=b0+(th-b0)*i/40-math.radians(25.9); V+=[(1.72*math.cos(a),1.72*math.sin(a),0),(2.16*math.cos(a),2.16*math.sin(a),0)]
        move(fan,np.array(V)+np.array([0,0,LEV+.045]))
        for k,(o,a) in enumerate(zip(marks,(b0-math.radians(25.9),))): o.location=(1.75*math.cos(a),1.75*math.sin(a),LEV+.05); o.rotation_euler=(0,0,a); o.scale=(1.3,1,1)
        show(marks[1],False)
    # bottle, burst
    bb=m=="bottle"; [show(o,bb and t<BANG) for o in bottle.children]; show(corks,bb); show(bwat,bb and t<BANG); sh=.025*math.sin(t*41)*min(1,max(0,(t-Q("harder",BANG))/1.2)) if bb and t<BANG else 0.; bottle.location=(sh,0,0); bwat.location=(sh,0,0); corks.location=(sh,0,0)
    u=max(0.,t-BANG); u=u*.75
    if bb and t>=BANG: corks.location=(-.4*u,.3*u,max(-3.9,9.*u-.5*G_*u*u)); corks.rotation_euler=(5*u,3*u,0)
    for o,(c,v,ax,w) in zip(shards,SHV):
        show(o,bb and t>=BANG)
        if bb and t>=BANG: z=c[2]+v[2]*u-.5*G_*u*u; gr_=z<.06; o.location=(c[0]+v[0]*u*(1 if not gr_ else .9),c[1]+v[1]*u,max(.05,z)); o.rotation_mode="AXIS_ANGLE"; a=ax/np.linalg.norm(ax); o.rotation_axis_angle=(w*min(u,1.4),*a)
    if bb and t>=BANG: X=BUR[0]+BUR[1]*u; X[:,2]-=.5*G_*u*u; burst.set(X,np.where(X[:,2]>.03,BUR[2],0.)); show(puddle,True); r=2.2+2.6*sm(t,BANG,1.4); puddle.scale=(r,r,1)
    else: burst.set([],0,False); show(puddle,False)
    for i,(g_,s_,p_) in enumerate(many):
        on=m=="many"; [show(o,on) for o in list(g_.children)+list(s_.children)]; s_.rotation_euler=(0,0,math.radians(-15)+(1.5,0.,-1.5)[i]*max(0,t-Q("one_",OTH)-(0,0,Q("other_",OTH)-Q("one_",OTH))[i])*(1 if i!=1 else 0))
    if many: 
        mo_=m=="moon"; g=sm(t,BACK+.1,1.1); [show(o,mo_) for o in moon.children]; moon.location=(4.6,13.5,1.5+6.4*g); W_,Vi=walker; p=np.array(moon.location)+np.array([-.35,-.35,3.38]); p[2]+=hop(t,BACK+1.7,.75,.9)+hop(t,BACK+3.2,.75,.9); W_.pose(t,tuple(p),(0,-.5),1.,0.,(BACK+1.3,BACK+3.9),on=mo_); Vi.location=tuple(p+np.array([0,0,.02])); show(Vi,mo_)
    show(bed,m=="top")
    for s,(B,D_s) in enumerate(zip(beads,dots)):
        on=m=="top" and TR is not None
        if on: P,Z,sz=TR[s][min(len(TR[s])-1,max(0,int(round((t-INS+.1)*30))))]; X=rotz(P,th); r=np.hypot(P[:,0],P[:,1]); B.set(np.c_[X,ZC+Z+.02],.027*sz)
        else: B.set([],0,False)
        ms=Q("miss",BIG); sg=(1,-1)[s]
        g=sm(t,ms-.05,.45) if m=="top" else 0; show(D_s,g>.02); p=rotz(np.array([sg*.72,.115*sg]),th); D_s.location=(p[0],p[1],ZC+.13); D_s.rotation_euler=(0,0,th+(math.pi if sg>0 else 0)); D_s.scale=(max(.02,1.35*g),1.25,1)
    pu=Q("pushes",BIG); on=m=="top" and t>pu; show(A3,on); A3.location=(0,0,ZC+.10); A3.rotation_euler=(0,0,th+math.radians(6)*math.sin(4*(t-pu))); A3.scale=(max(.02,min(1,(t-pu)/.25)),)*3
    # camera
    if m=="top": k=sm(t,Q("dont",Q("miss",BIG)-1.0),1.1); W0=4.9 if WIDE>1 else 3.35; w=lerp(W0,2.2 if WIDE>1 else 2.0,k); w=lerp(w,W0,sm(t,pu-.35,.8)); camera((0,-.01,ZC+14),(0,0,ZC),w)
    elif m=="bottle": w=8.6+.9*sm(t,BANG,.5); sk=.10*math.sin(60*t)*math.exp(-5*(t-BANG)) if t>BANG else 0; camera((.15*math.sin(.3*t)+sk,-17.,6.6+sk),(0+sk,0,2.0),w)
    elif m=="many": camera((-.9,-16.,7.0),(-.9,0,1.25),8.2)
    elif m=="moon": k=sm(t,BACK+.05,1.1); camera((0,-17.,lerp(7.2,5.4,k)),(0,0,lerp(1.75,3.55,k)),lerp(7.2,8.9,k))
    elif m=="float" and FILM: k=sm(t,TURN-.3,1.2); camera((0,-15.,lerp(8.6,11.5,k)),(0,0,lerp(2.0,1.95,k)),lerp(7.0,6.1,k))
    else:
        k=sm(t,TT+.1,1.0); cz,tz,w=lerp(7.6,8.0,k),lerp(1.05,1.95,k),lerp(7.5,7.3,k)
        if not FILM and m=="float": k=sm(t,TURN-.1,1.0); cz,tz,w=lerp(cz,11.5,k),lerp(tz,1.95,k),lerp(w,6.5,k)
        if FILM and m=="tank": k=sm(t,Q("mach",BIG),3.5); w=lerp(w,6.2,k)
        camera((.20*math.sin(.3*t),-15.,cz),(0,0,tz),w)
    anchor("c",(0,0,ZC)); a=th; n1=rotz(np.array([XB+RB,-YE]),a); n2=rotz(np.array([-XB-RB,YE]),a); anchor("n1",(*n1,ZC)); anchor("n2",(*n2,ZC)); anchor("aS",(2.35,-1.15,TZ+.42)); anchor("aO",(-2.35,-1.15,TZ+.42)); anchor("no",(0,-TY-.05,TZ-.55)); anchor("gnd",(0,-2.9,.1)); anchor("pink",pa); anchor("yel",ya)
    jl=rotz(np.array([-.95,-.40]),th); jr=rotz(np.array([.95,.40]),th); anchor("jl",(*jl,ZC)); anchor("jr",(*jr,ZC)); anchor("hub",(*rotz(np.array([0,HO+.02]),th),ZC)); anchor("moon",(4.6,13.5,1.5+6.4)); [anchor("m%d"%i,((-2.75,.75,4.25)[i],-.2,TZ*.56+.25)) for i in range(3)]; anchor("bot",(0,0,4.9))
if __name__=="__main__": build(); run(pose)
