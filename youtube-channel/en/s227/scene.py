"""Striped toothpaste: the classic tube is almost all white inside. The paste has to pass a short pipe at the opening; a little red paste sits around the pipe and is pushed through small holes onto the white one: one stripe per hole. Other tubes have the colors filled in side by side."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.10
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
TWO=math.tau; EL=math.radians(12); T0=np.array([0,0,.85]); ZT,ZS,ZN,ZO=4.35,.60,.22,-.50; RP,RW=.30,.38; ZP=1.22; HO=(.34,.50); RED1=1.02      # flat end, shoulder, neck, opening; the pipe; its upper end; its holes; how high the red paste reaches
ZB=-1.72; RS=.30; ZL=ZB+.25; K=100      # top of the bristles, radius of the paste, its height on the brush
SQ=[0.]; LAST=[0.]; DENT=[]      # how much the tube is pressed in, and every surface that follows
def wid(z):
    if z>=ZS: return 1.28+.46*(z-ZS)/(ZT-ZS)-SQ[0]*.27*math.exp(-((z-1.95)/.72)**2)*min(1,(z-ZS)/.5)
    if z>=ZN: u=(ZS-z)/(ZS-ZN); return .50+.78*math.cos(u*math.pi/2)**.8
    return .50
def dep(z): return .06+1.22*max(0,(ZT-z)/(ZT-ZS))**.72 if z>=ZS else wid(z)
ZZ=list(np.linspace(ZT,ZS,26))+list(np.linspace(ZS,ZN,12))[1:]+[ZO]
def loft(name,a0,a1,m,k=1.,n=40,uv=True):
    fn=lambda:[(k*wid(z)*math.sin(a),-k*dep(z)*math.cos(a),z) for z in ZZ for a in np.linspace(a0,a1,n+1)]; V=fn(); F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(len(ZZ)-1) for j in range(n)]; u=[(j_/n,(ZZ[i_]-ZN)/(ZT-ZN)) for i in range(len(ZZ)-1) for j in range(n) for i_,j_ in((i,j),(i,j+1),(i+1,j+1),(i+1,j))]
    o=mesh(name,V,F,m,u if uv else None); DENT.append((o,fn)); return o
def paste(name,x0,x1,z0,z1,m,y=0.,amp=.05,nx=26,nz=60,seed=1,flat=None):
    """a soft surface between the curves x0(z) and x1(z)"""
    rg=np.random.default_rng(seed); ph=rg.uniform(0,6,(5,2)); fr_=rg.uniform(1.2,4.2,(5,2)); U=np.linspace(0,1,nx+1); Z=np.linspace(z1,z0,nz+1); E=np.minimum(1,8*np.minimum(U,1-U))
    Yn=[]
    for z in Z: x=x0(z)+(x1(z)-x0(z))*U; k=1. if flat is None else min(1,max(0,(z-flat)/.5)); Yn.append(y-amp*k*E*(.5+.25*sum(np.sin(f[0]*x+p[0])*math.cos(f[1]*z+p[1]) for p,f in zip(ph,fr_))))
    def fn():
        V=[]
        for z,yy in zip(Z,Yn): a,b=x0(z),x1(z); V+=[(a+(b-a)*u,q,z) for u,q in zip(U,yy)]
        return V
    o=mesh(name,fn(),[(i*(nx+1)+j,(i+1)*(nx+1)+j,(i+1)*(nx+1)+j+1,i*(nx+1)+j+1) for i in range(nz) for j in range(nx)],m); DENT.append((o,fn)); return o
def stripe(name,cols,rule,n=36):
    V,F=tube([(0,0,-.01*i) for i in range(K)],RS,n); mi=[rule(q) for i in range(K-1) for q in range(n)]+[rule(0)]*2; return mesh(name,V,F,cols,None,mi)
def strand(o,ell,x0=0.,off=0.,sep=0.):
    """the paste: ell long, first down from the opening, then along the brush to the left; sep: torn off at the top"""
    zn=ZO+.06; rc=.34; v1=zn-(ZL+rc); arc=rc*math.pi/2; n=K; S=np.linspace(0,max(.02,ell),n); q_=sep; P_=[]
    for s in S:
        if s<=v1: p=(0.,0.,zn-s)
        elif s<=v1+arc: a=(s-v1)/rc; p=(-rc+rc*math.cos(a),0.,ZL+rc-rc*math.sin(a))
        else: d=s-v1-arc; p=(-rc-d,0.,ZL+.055*math.sin(d*6.5)*min(1,d*2))
        P_.append(p)
    P_=np.array(P_,float)
    if q_>0: k=P_[:,2]>ZL+rc; zt=zn*(1-q_)+(ZL+.55)*q_; P_[k,2]=(ZL+rc)+(P_[k,2]-(ZL+rc))*(zt-(ZL+rc))/(zn-(ZL+rc)); P_[k,0]-=.22*q_*((P_[k,2]-(ZL+rc))/max(1e-6,zt-(ZL+rc)))**2
    P_[:,0]+=x0+off; tip=np.clip((S[-1]-S)/.26,0,1); R=RS*np.sqrt(np.clip(1-(1-tip)**2,.0004,1)); 
    if q_>0: R=R*(1-q_*(1-np.clip(S/.55,.10,1)**.8))
    move(o,tube(P_,R,36)[0])
def brush(col):
    b=[box("bh",(0,0,ZB-.62),(3.5,.95,.26),mat("bru"+col,col,.35,coat=.4),.12),box("bn",(4.6,0,ZB-.64),(6.,.42,.22),mat("bru"+col),.10)]; w=mat("bris","#FFFFFF",.6); b2=mat("bris2","#8FD3FF",.6)
    for i in range(12):
        for j in range(4): q=lathe("br",[(0,-.50),(.105,-.50),(.125,0),(0,.02)],(w,b2)[(i//3)%2],12); q.location=(-1.5+.273*i,-.33+.22*j,ZB); b.append(q)
    return group("brush",b)
def build():
    global front,upg,white,bands,redz,pipe,streak,st1,st2,br1,br2,fr,shade_,pil; pil=[]
    room(wall=7.5,z=-5.2); lights(2500,760,key=(-7,-12,11),size=6); area("low",(2,-11,-6),(0,0,0),6,300,"#FFE9D6"); tq=mat("tq","#16B5B0",.42,spec=.5,coat=.3); dk=mat("tqd","#0C7E80",.5); wp=mat("wpaste","#FFFFFF",.22,spec=.6,coat=.6,emit=.05); rp=mat("rpaste","#EE1C2E",.25,spec=.6,coat=.6); ap=mat("apaste","#17B890",.25,spec=.6,coat=.6); ye=mat("pipem","#FFC21F",.35,spec=.5,coat=.4)
    back=loft("back",math.pi/2,1.5*math.pi,tq,uv=False); crimp=[box("cr",(0,0,ZT+.17),(3.62,.13,.52),dk,.03)]+[box("cr2",(0,-.075,ZT+.02+.10*i),(3.56,.03,.03),tq,0) for i in range(4)]; hk=[mesh("hk",*tube([(0,0,ZT+.35),(0,0,9.5)],.05,10),mat("rope","#E9D8B4",.9)),box("clip",(0,0,ZT+.42),(1.1,.34,.34),mat("clip","#F2A33C",.5,coat=.3),.06)]
    wf=lambda s:(lambda:tube([(s*(wid(z)-.02),-.02,z) for z in ZZ[:-1]],.062,10)[0]); walls=[mesh("wall_",*tube([(s*(wid(z)-.02),-.02,z) for z in ZZ[:-1]],.062,10),tq) for s in(-1,1)]; DENT.extend((o,wf(s)) for o,s in zip(walls,(-1,1))); nk=[box("nk",(s*.445,-.02,(ZN+ZO)/2),(.13,.12,ZN-ZO),tq,.01) for s in(-1,1)]
    white=paste("white",lambda z:-wid(z)+.03,lambda z:wid(z)-.03,ZN-.02,ZT-.02,wp,amp=.11,seed=2,flat=RED1+.05); chan=paste("chan",lambda z:-RP,lambda z:RP,ZO,ZP,wp,y=-.02,amp=.03,nx=10,seed=3)
    redz=[paste("redz",(lambda z:-min(wid(z)-.05,1.25)) if s<0 else (lambda z:RW),(lambda z:-RW) if s<0 else (lambda z:min(wid(z)-.05,1.25)),ZN+.01,RED1,rp,y=-.03,amp=.045,nx=14,nz=20,seed=5+s) for s in(-1,1)]
    bands=[paste("band",f0,f1,ZN-.02,ZT-.02,m,y=-.215,amp=.06,seed=7+i) for i,(f0,f1,m) in enumerate(((lambda z:-wid(z)+.03,lambda z:-wid(z)*.36,rp),(lambda z:-wid(z)*.36,lambda z:wid(z)*.36,wp),(lambda z:wid(z)*.36,lambda z:wid(z)-.03,ap)))]+[paste("bandn",lambda z,a=a:a,lambda z,b=b:b,ZO,ZN+.02,m,y=-.22,amp=.02,nx=6,nz=10,seed=12) for a,b,m in((-.38,-.14,rp),(-.14,.14,wp),(.14,.38,ap))]
    pipe=[box("pi",(s*(RP+RW)/2,-.05,(z0+z1)/2),(RW-RP,.16,z1-z0),ye,.012) for s in(-1,1) for z0,z1 in((ZO,HO[0]),(HO[1],ZP))]; streak=[box("sk",(s*(RP-.035),-.055,0),(.085,.03,1.),rp,0) for s in(-1,1)]+[box("sk2",(s*(RP+.03),-.085,(HO[0]+HO[1])/2),(.16,.03,HO[1]-HO[0]-.02),rp,0) for s in(-1,1)]
    front=group("front",[loft("fr",-math.pi/2,math.pi/2,mat("label",rough=.36,tex="tubel",spec=.5,coat=.35),1.03)]+[mesh("thr",*tube([(.52*math.sin(a),-.52*math.cos(a),ZN-.12-.17*i) for a in np.linspace(-math.pi/2,math.pi/2,24)],.045,8),dk) for i in range(4)]); upg=group("upg",[back,white]+walls+crimp+bands[:3])
    st1=stripe("st1",[wp,rp],lambda q:1 if q%6 in(5,0) else 0); st2=stripe("st2",[wp,rp,ap],lambda q:2 if q<=7 or q>=31 else 1 if 11<=q<=25 and 13<=q<=23 else 0); br1=brush("#7C5CE0"); br2=brush("#FF7A3D")
    for s in(-1,1): pil.append(lathe("pil",[(0,-5.2),(.75,-5.2),(.70,-5.0),(.52,-4.8),(.52,.75),(.78,.95),(.80,1.12),(0,1.12)],mat("pilm","#F4EEE2",.6),40)); pil[-1].location=(s*2.85,1.1,0)
    fr=[Friend("yellow",-2.85,1.1,1.12+.86,.86),Friend("green",2.85,1.1,1.12+.86,.86,lean=-.28)]
def showg(g,on): [show(o,on) for o in g.children]
def pose(t):
    insd,a_,pip,thru,arou,sque,hole,evry,othr,side,thik=[Q(k) for k in("insd","a_","pipe","thru","arou","sque","hole","evry","othr","side","thik")]; bl=[1.3,3.7,6.1,9.0,12.2,15.7,19.1,22.4,25.5,28.9]
    # the whole tube at first, then its front half flies away
    f=sm(t,a_-.05,.55); front.location=(7.5*f*f,-1.9*f,.5*f); front.rotation_euler=(0,0,-.9*f); showg(front,f<1)
    # two kinds: pipe with red paste, or the colors side by side
    sw=sm(t,othr-.05,.5); k1=sw<.5; [show(o,k1) for o in redz+pipe]; [show(o,sw>0) for o in bands]; zc=ZT-(ZT-ZO)*sw
    for o in bands: o.scale=(1,1,max(.01,sw)); o.location=(0,0,ZT*(1-max(.01,sw)))
    # paste on the brush: 1 at the start, 2 while the trick is shown, 3 with the colors side by side
    v0=ZO+.06-ZL-.34+.34*math.pi/2; go1=sm(t,-1.6,4.0); e1=v0+.34+2.2*go1; s1=e1-v0; sp1=sm(t,2.45,.3); out=sm(t,a_+.15,.55); b1=t<a_+.75
    e2=max(0.,min(1.,(t-hole-.15)/(othr-.45-hole-.15)))*(v0+2.35); s2=max(0,e2-v0); sp2=sm(t,othr-.42,.25); o2=sm(t,othr-.10,.45); b2=sque-.7<t<othr+.40; in2=1-sm(t,sque-.65,.6)
    e3=max(0.,min(1.,(t-othr-.55)/(thik+.75-othr-.55)))*(v0+2.35); s3=max(0,e3-v0); sp3=sm(t,thik+.80,.3); b3=t>othr+.15; in3=1-sm(t,othr+.15,.5)
    showg(br1,b1 or b3); showg(br2,b2); show(st1,b1 or(b2 and e2>.02)); show(st2,b3 and e3>.02)
    if b1: br1.location=(1.2-s1+.34-9*out*out,-.0,0); strand(st1,e1,0,-9*out*out,sp1)
    elif b2: br2.location=(1.2-s2+.34-9*o2*o2+8*in2,0,0); strand(st1,max(.02,e2),0,-9*o2*o2,sp2)
    if b3: br1.location=(1.2-s3+.34+8*in3,0,0); strand(st2,max(.02,e3),0,0,sp3)
    # red through the holes
    fl=max(0.,min(1.,(t-hole+.10)/.35)) if k1 else 0.; L=(HO[1]-ZO)*fl
    for o in streak[:2]: show(o,fl>0 and k1); o.scale=(1,1,max(.01,L)); o.location=(o.location.x,-.055,HO[1]-L/2)
    for o in streak[2:]: show(o,t>sque-.05 and k1)
    sink=.16*max(0,min(1,(t-hole)/(othr-hole))) if k1 else 0; [setattr(o,"scale",(1,1,1-sink)) or setattr(o,"location",(0,0,ZN*sink)) for o in redz]
    pu=sm(t,pip,.25)*(1-sm(t,pip+.55,.35)); [setattr(o,"scale",(1+.55*pu*0,1+1.5*pu,1)) for o in pipe]
    # squeezing
    push=lambda T,d: sm(t,T,.3)*(1-sm(t,d,.3)); sq=max(push(-1.,2.5),push(sque+.1,othr-.5),push(othr+.5,thik+.8)); pul=sq*(.80+.20*math.sin(t*9)); SQ[0]=pul
    for o,fn in DENT:
        if abs(pul-LAST[0])>1e-4: move(o,fn())
    LAST[0]=pul
    jy=sum(hop(t,T_,.36,.4) for T_ in(a_+.35,a_+.75,thik+1.2,thik+1.6)); fear=sm(t,insd,.3)*(1-sm(t,a_,.2))
    lo=-1.12*(1-sm(t,1.22,.42))  # the faces stay below the big words, then they rise
    for o in pil: o.location.z=lo
    for i,g in enumerate(fr): s_=1-2*i; g.pose(t,(g.p[0]+s_*(.80*pul),g.p[1]-.80*sq,g.p[2]+lo),(.8*s_,-.75 if t>thru else -.45),.9-1.4*fear,jy if i==0 else sum(hop(t,T_+.1,.36,.4) for T_ in(a_+.35,a_+.75,thik+1.2,thik+1.6)),[b+.6*i for b in bl])
    # camera: the brush, the whole tube, the opening, tube and brush
    z1=1-sm(t,insd-.35,.7); z2=sm(t,pip-.45,.7)*(1-sm(t,evry-.35,.6)); z3=sm(t,evry-.35,.6)*(1-sm(t,othr-.25,.6)); r=1-z1-z2-z3; A=(T0-np.array([0,0,.42*sm(t,thik+1.0,.7)]))*r+np.array([-.45,0,-.62])*z1+np.array([0,0,.62])*z2+np.array([-.35,0,-.55])*z3; w=math.exp(math.log(8.1)*r+math.log(5.0)*z1+math.log(3.5)*z2+math.log(4.5)*z3); camera(tuple(A+21.*np.array([.03*math.sin(t*.35),-math.cos(EL),math.sin(EL)])),tuple(A),w)
    anchor("pl",(-RW,-.15,.95)); anchor("pr",(RW,-.15,.95)); anchor("c1",(0,-.15,1.85)); anchor("c0",(0,-.15,-.30)); anchor("hl",(-RW-.05,-.15,.42)); anchor("hr",(RW+.05,-.15,.42)); anchor("rl",(-.82,-.15,.78)); anchor("rr_",(.82,-.15,.78)); anchor("top",(0,-.15,2.7)); anchor("noz",(0,-.3,-.8)); anchor("lay",(-1.,-.3,ZL))
if __name__=="__main__": build(); run(pose)
