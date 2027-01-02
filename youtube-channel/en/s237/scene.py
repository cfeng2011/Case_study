"""A new and a used alkaline battery, which one is which? Drop them: the used one bounces. New: soft zinc paste, soaks up the hit. Used: zinc oxide bridges between the grains, springy. But it bounces long before it's empty (Princeton 2015)."""
import sys,os,importlib.util; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.14
from party import *
_s=importlib.util.spec_from_file_location("bulbs",D_+"/../s235/scene.py"); bulbs=importlib.util.module_from_spec(_s); _s.loader.exec_module(bulbs); party.RX=-.14
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["same","howc","cd","a_","bnc","insi","grai","soak","bean","asyo","cera","grow","spri","dont","long","empt","only","notn"]
same,howc,cd,a_,bnc,insi,grai,soak,bean,asyo,cera,grow,spri,dont,long,empt,only,notn=[Q(k,1e6) for k in E_]
R,H=.76,3.50; TAU_=2*math.pi; XN,XU=-1.42,1.42; HD=2.30; F_=R/.60; TF=.50; HIT=a_+.06+TF; C1,C2=insi-.16,dont-.16; XC=.0
def body(n):
    """the whole battery, bottom at z=0"""
    st=mat("can","#D3DAE6",.22,metal=.85,spec=.7); bl=mat("bsk","#0FA35A",.30,coat=.8); ye=mat("bsy","#FFC21F",.30,coat=.8); wt=mat("bsw","#FFFFFF",.35,coat=.6)
    o=[lathe("bd",[(0,0),(.56,0),(.62,.05),(R-.02,.05),(R,.09)],st,72),lathe("b1",[(R,.09),(R,2.18)],bl,72),lathe("b2",[(R,2.18),(R,2.26)],wt,72),lathe("b3",[(R,2.26),(R,H-.16),(R-.05,H-.08)],ye,72),lathe("tp",[(R-.05,H-.08),(R-.10,H-.06),(.36,H-.06),(.29,H-.03),(.29,H+.12),(.25,H+.16),(0,H+.16)],st,72)]
    # a lightning bolt and a plus, a little in front of the label
    def patch(P_,z0,m): R2=R+max(x*x for x,z in P_)/(2*R)*1.25+.006; V=[(R2*math.sin(x/R2),-R2*math.cos(x/R2),z0+z) for x,z in P_]; return mesh("pt",V,[tuple(range(len(V)))],m,smooth=False)
    bo=[(.10,.55),(-.24,-.02),(-.03,-.02),(-.12,-.55),(.24,.10),(.03,.10)]; o.append(patch([(x*1.15,z*1.20) for x,z in bo][::-1],1.14,ye)); pl=.065; L=.21
    for a,b in(((-L,-pl),(L,pl)),((-pl,-L),(pl,L))): o.append(patch([(a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1])],2.82,bl))
    return group("bat"+n,o)
class Cut:
    """the battery cut in half lengthwise, with its inside"""
    def __init__(s,n,used):
        st=mat("can"); bl=mat("bsk"); ye=mat("bsy"); ca=mat("cath","#2A2D38",.9); sp=mat("sepa","#F2EFE6",.9); ge=mat("gel"+n,"#8FA6C4" if not used else "#A9B3C2",.30,coat=.7,spec=.6); br=mat("nail","#E0B04A",.25,metal=.9); a=np.linspace(0,math.pi,37); s.o=[]
        def half(z0,z1,m): V=[(R*math.cos(q),R*math.sin(q),z) for z in(z0,z1) for q in a]; k=len(a); return mesh("hf",V,[(i,i+1,i+1+k,i+k) for i in range(k-1)],m)
        s.o+=[half(.05,2.2,bl),half(2.2,H-.1,ye)]; fl=lambda x0,x1,z0,z1,m,d=.0: box("fc",((x0+x1)/2,.06+d,(z0+z1)/2),(abs(x1-x0),.12,z1-z0),m,.012,2)
        s.o+=[fl(-R,R,.03,.12,st),fl(-R,R,H-.16,H-.06,st)]+[fl(d*(R-.055),d*R,.05,H-.08,st) for d in(-1,1)]+[fl(d*.415*F_,d*(R-.055),.12,H-.30,ca,.01) for d in(-1,1)]+[fl(d*.385*F_,d*.415*F_,.12,H-.28,sp,-.004) for d in(-1,1)]+[fl(-.385*F_,.385*F_,.12,H-.30,ge,.02),fl(-R+.06,R-.06,H-.30,H-.16,sp,.0)]; tp=lathe("nb",[(0,H-.07),(.29,H-.07),(.29,H+.12),(.25,H+.16),(0,H+.16)],st,40); s.o+=[tp]; s.nail=[box("nl",(0,-.02,1.75),(.055,.06,2.5),br,.02)]; s.o+=s.nail
        rg=np.random.default_rng(11); P=[]; k=0
        while len(P)<66 and k<9000:
            k+=1; p=np.array([rg.uniform(-.40,.40),rg.uniform(.22,H-.42)])
            if abs(p[0])<.10: continue
            if all(np.hypot(*(p-q))>.165 for q in P): P.append(p)
        s.P=np.array(P); zn=mat("zinc","#E9EEF7",.25,metal=.55,spec=.7); s.mz=mat("zno"+n,"#FFFFFF",.55); s.g=[ball("gr",(x,-.03,z),.070+.020*((i*7)%5)/4,s.mz if used else zn,16) for i,(x,z) in enumerate(s.P)]; s.br=[]
        if used:
            for i in range(len(P)):
                for j in range(i):
                    d=s.P[i]-s.P[j]; L=np.hypot(*d)
                    if L<.285 and s.P[i][0]*s.P[j][0]>0: b=lathe("bg",[(.040,0),(.040,1)],s.mz,10); b["i"]=i; b["j"]=j; s.br.append(b)
        s.used=used; s.grp=group("cut"+n,s.o+s.g+s.br)
    def pose(s,at,sq,k,sag=0.):
        """sq: squeeze of the inside at a hit; k: how far the bridges have grown (0..1); sag: paste slumps down"""
        s.grp.location=at; s.grp.scale=(1+.35*sq,1+.35*sq,1-sq); q=s.P.copy(); q[:,1]-=sag*(.35+.65*(q[:,1]/H))*(.6+.4*np.sin(np.arange(len(q))*2.3))
        for i,g in enumerate(s.g): g.location=(q[i,0],-.03,q[i,1]); g.scale=(1+.25*k,)*3
        for b in s.br:
            A,B=q[b["i"]],q[b["j"]]; d=B-A; L=float(np.hypot(*d)); b.matrix_basis=Matrix.Translation((A[0],-.03,A[1]))@Matrix.Rotation(math.atan2(d[0],d[1]),4,"Y")@Matrix.Diagonal((max(.02,k),max(.02,k),L*min(1,max(.01,k*1.2)),1))
    def show(s,on,k=1.): [show(o,on) for o in s.o+s.g]; [show(b,on and k>.02) for b in s.br]
def build():
    global K,BN,BU,CN,CU,fr,lamp,wire,bin_,FL
    room(bg="#4F7FB5",amb=.62,expo=.30,wall=8.2,wtex="wall",frames=False); K=lights(2500,650,size=5); board(10.8,8.6); bulbs.s_glass=bulbs.clear("clr"); BN,BU=body("n"),body("u"); CN,CU=Cut("n",False),Cut("u",True); fr=[Friend("yellow",0,0,0,.60,lean=.2),Friend("mint",0,0,0,.60,lean=-.25)]
    lamp=bulbs.Bulb("lp",.030,.12,12,False); lamp.g.scale=(.50,)*3; q=np.array([(XU+.60,0,.05),(XU+1.55,0,.02),(XU+1.45,0,2.2),(XU+1.35,0,H+.75),(XU+.28,0,H+.38)],float); u_=np.linspace(0,1,40)[:,None]; wire=mesh("wr",*tube([tuple(v) for v in (1-u_)**4*q[0]+4*u_*(1-u_)**3*q[1]+6*u_**2*(1-u_)**2*q[2]+4*u_**3*(1-u_)*q[3]+u_**4*q[4]],.05,12),mat("wrm","#F2404F",.4,coat=.5))
    gr=mat("bin","#3E8E6E",.45,coat=.4); bin_=group("bin",[lathe("bn",[(0,0),(.66,0),(.84,1.7),(.90,1.72),(.90,1.82),(.80,1.82),(.63,.06),(0,.06)],gr,56)]+[box("bs",(.77*math.cos(q),.77*math.sin(q),.95),(.06,.06,1.3),mat("bin2","#2F7057",.5),.02) for q in np.arange(10)*math.tau/10])
def bounce(u,e):
    """height of a ball-like drop: u seconds after the first touch, e how much of the height comes back"""
    h=HD*e
    for _ in range(9):
        T=2*math.sqrt(2*h/22.)
        if u<T: x=u-T/2; return h-11.*x*x,0
        u-=T; h*=e
        if h<.012: break
    return 0.,u
def pose(t):
    main=t<C1 or t>=C2; bl=[1.2,3.7,6.1,9.0,12.2,15.1,18.4,21.3,24.7,27.9,30.5]
    up=sm(t,howc+.1,.9)*HD; u=t-(a_+.06); wb=.05*math.sin(t*3.1)*(up>0)
    if t<a_+.06: zn=zu=up
    elif u<TF: zn=zu=HD*(1-(u/TF)**2)
    else: zn=bounce(u-TF,.035)[0]; zu=bounce(u-TF,.50)[0]
    lean=0.
    if t>=C2:
        zn=0.; zu=hop(t,long-.35,.45,.5); lean=.30*sm(t,dont+.05,.4)*(1-sm(t,long-.5,.35))
    tn=1-sm(t,-.22,1.15); tu=1-sm(t,-.10,1.2)  # they turn into place: nothing to see from any side
    BN.location=(XN-.55*tn,0,zn); BU.location=(XU+.55*tu,0,zu); BN.rotation_euler=(0,wb*(t<a_+.1),-TAU_*tn); BU.rotation_euler=(0,-wb*(t<a_+.1)+lean,TAU_*tu); [show(o,main) for o in list(BN.children)+list(BU.children)]
    # the inside
    cut=not main; second=t>=asyo-.12
    if cut:
        # new: falls once at "soaks up the hit"
        v=t-(soak+.10); h=.80; T=math.sqrt(2*h/22.); z=h*sm(t,soak-.75,.6) if v<0 else h*(1-(v/T)**2) if v<T else bounce2(v-T,h,.05); sq=.10*math.exp(-9*max(0,v-T))*(v>T)*math.cos(max(0,v-T)*14); sag=.13*(1-math.exp(-7*max(0,v-T)))*math.exp(-.9*max(0,v-T)) if v>T else 0.
        CN.pose((XC,0,max(0,z)),sq,0.,sag); CN.show(not second)
        k=sm(t,cera-.35,1.6); v=t-(spri-.55); z=h*sm(t,spri-1.3,.6) if v<0 else h*(1-(v/T)**2) if v<T else bounce2(v-T,h,.62); ph=v-T; sq=.085*math.exp(-7*max(0,ph))*math.cos(max(0,ph)*26)*(ph>0); CU.pose((XC,0,max(0,z)),sq,k); CU.show(second,k); c=CU.mz.node_tree.nodes["Principled BSDF"].inputs["Base Color"]; c.default_value=(*mix3((.62,.68,.78),(1.,.98,.92),k),1)
    else: CN.show(False); CU.show(False,0)
    # friends
    low=t<HIT+1.2; joy=hop(t,HIT+.35,.36,.5)+hop(t,empt+.35,.36,.5); yh=max(zn,zu)
    fr[0].pose(t,(-3.22,.4,.64),(.8,.25+.5*min(1,zn/HD)),1.,joy if t>=HIT else 0,bl,on=main); fr[1].pose(t,(3.22,.4,.64) if t<C2 else (-.02,.9,.64),(-.8,.25+.5*min(1,zu/HD)) if t<C2 else (.9,-.1 if t<long else .6),1. if t<dont or t>long-.2 else 1-1.9*sm(t,dont,.25),joy,[b+.3 for b in bl],on=main)
    # the bin, and the lamp on the used battery
    bz=drop(t,dont-.10,6.,.30); gone=sm(t,long-.55,.5); bon=t>=C2 and bz<50 and gone<1; bin_.location=(3.15+3.5*gone,-.35,(bz if bz<50 else 0)+hop(t,long-.55,.4,.5)); [show(o,bon) for o in bin_.children]
    lz=drop(t,long+.15,5.,.34); lon=t>=C2 and lz<50; L=sm(t,empt-.15,.12)*(1-.3*abs(math.sin(t*34))*(t<empt+.25)) if lon else 0.; lamp.g.location=(XU,0,H+.16-.45*.50+(lz if lon else 0)); [show(o,lon) for o in lamp.up]; lamp.glow(.75*L,420); show(wire,lon and lz<.02)
    day=1.-.40*sm(t,empt-.2,.4)*(1-sm(t,only,.6)*.5); K[0].data.energy=2500*day; K[1].data.energy=650*day
    # cameras
    if main: k2=sm(t,long-.3,.8) if t>C2 else 0.; w=8.0-.15*sm(t,0,1.)+.2*k2; A_=np.array([0,0,2.55+.08*k2]); el=math.radians(9+1.*math.sin(t*.5)); az=math.radians(2.*math.sin(t*.45))
    else: w=3.75-.15*sm(t,insi,2.5); A_=np.array([XC,0,1.50]); el=math.radians(7); az=math.radians(-9+4*math.sin((t-insi)*.5))
    camera(tuple(A_+26*np.array([math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A_),w)
    anchor("n",(XN-.55*tn,-R,zn+H+.62)); anchor("u",(XU+.55*tu,-R,zu+H+.62)); anchor("nb",(XN,-.9,-.02)); anchor("ub",(XU,-.9,-.02)); anchor("gl",(XC-.30,-.1,1.7)); anchor("gr",(XC+.30,-.1,1.7)); anchor("lamp",(XU,0,H+1.55)); anchor("bin",(3.15,-.9,1.1))
def bounce2(u,h,e):
    h=h*e
    for _ in range(9):
        T=2*math.sqrt(2*h/22.)
        if u<T: x=u-T/2; return h-11.*x*x
        u-=T; h*=e
        if h<.012: break
    return 0.
if __name__=="__main__": build(); run(pose)
