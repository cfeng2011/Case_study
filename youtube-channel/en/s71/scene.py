"""Triangle table -> square table with three cuts (Dudeney 1902), pieces on hinges. Plane coordinates: triangle A(0,0) C(2,0) B(1,sqrt3)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
K=3.62; a=2.; A=np.array([0,0.]); C=np.array([a,0.]); B=np.array([a/2,a*math.sqrt(3)/2]); D=(A+B)/2; E=(B+C)/2; SQ=a*3**.25/2; J=np.array([E[0]-math.sqrt(SQ*SQ-E[1]**2),0]); K_=J+[a/2,0]; U=(J-E)/SQ; ft=lambda P:E+U*((P-E)@U); L,M=ft(D),ft(K_)
P={"P1":[A,J,L,D],"P2":[D,L,E,B],"P3":[E,M,K_,C],"P4":[J,K_,M]}; CEN=np.array([1.,a*math.sqrt(3)/6]); ar=lambda p:abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2; TH=.34
def rt(p,c,t): c_,s_=math.cos(t),math.sin(t); d=np.asarray(p)-c; return np.array([c_*d[0]-s_*d[1],s_*d[0]+c_*d[1]])+c
def cen(p):
    x=y=z=0
    for i in range(len(p)): q=p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1]; x+=(p[i][0]+p[(i+1)%len(p)][0])*q; y+=(p[i][1]+p[(i+1)%len(p)][1])*q; z+=3*q
    return np.array([x/z,y/z])
TOP={}; CP={k:cen(v) for k,v in P.items()}; WT={k:ar(v)/math.sqrt(3) for k,v in P.items()}; FIN=-math.atan2(*(E-J)[::-1])
def frames(q):
    """rigid motion (angle, function) of every piece at swing 0..1; the whole keeps its centre and turns until the square is upright"""
    t=q*math.pi; f={"P2":(0.,lambda x:np.asarray(x)),"P1":(-t,lambda x:rt(x,D,-t)),"P3":(t,lambda x:rt(x,E,t))}; k=f["P3"][1](K_); f["P4"]=(2*t,lambda x:rt(rt(x,E,t),k,t)); c=sum(WT[n]*f[n][1](CP[n]) for n in P); g=FIN*sm(q,0,1)
    w=lambda x:(rt(x,c,g)-c)*K; return {n:(f[n][0]+g,(lambda x,h=f[n][1]:w(h(x)))) for n in P}
def build():
    global T,key,fill,saw,ln,hg,fr,pz,pl
    room(wall=8.8); key,fill=lights(2700,700)
    global whole; oak=mat("oak",rough=.40,tex="oak",rep=(.42,.95),spec=.4,coat=.25); side=mat("side","#C79A62",.5); T={}; TOP.clear(); whole=prism("whole",[tuple((x-CEN)*K) for x in (A,C,B)],-TH,0,oak,side,.16,.03)
    for n,p in P.items():
        c=CP[n]; o=prism(n,[tuple((x-CEN)*K) for x in p],-TH,0,oak,side,.16,.03); d=o.data; q=np.zeros(len(d.vertices)*3,np.float32); d.vertices.foreach_get("co",q); q=q.reshape(-1,3); q[:,:2]-=(c-CEN)*K; move(o,q)
        lg=lathe("leg",[(0,-3.4),(.17,-3.4),(.20,-3.2),(.13,-2.7),(.22,-1.6),(.15,-1.2),(.27,-.8),(.27,-TH),(0,-TH)],side,24); T[n]=group("T"+n,[o,lg]); TOP[n]=o
    g=mat("glow","#FFE14A",emit=9.); ln=[mesh(f"l{i}",*tube([(0,0,0),(1,0,0)],.055,8),g) for i in range(3)]; br=mat("brass","#E2AE45",.25,metal=.9); hg=[]
    for i in range(3): hg.append(group(f"h{i}",[lathe("hub",[(0,-.02),(.20,-.02),(.20,.07),(.14,.13),(0,.13)],br,32),ball("scr",(0,0,.13),.07,mat("steel2","#DCE4EE",.3,metal=.8),16)]))
    saw=Saw(3.6); fr=[Friend("yellow",lean=.30),Friend("pink",lean=-.28),Friend("green",lean=.28),Friend("orange",lean=-.25)]
    d=lathe("dough",[(0,.02),(1.30,.02),(1.52,.06),(1.60,.17),(1.52,.29),(1.38,.27),(1.30,.18),(0,.18)],mat("crust","#D9954A",.6,spec=.3),72); n=64; V=[(0,0,.19)]+[(1.36*math.cos(i*math.tau/n),1.36*math.sin(i*math.tau/n),.19) for i in range(n)]; F=[(0,i+1,(i+1)%n+1) for i in range(n)]; uv=[]; [uv.extend([(.5+V[j][0]/1.36*.465,.5+V[j][1]/1.36*.465) for j in f]) for f in F]; top=mesh("ptop",V,F,mat("pizza",rough=.38,tex="pizza",spec=.5,coat=.15),uv); pz=group("pz",[plate(1.86,"#2B6FD0","pp"),d,top]); d.location.z=.06; top.location.z=.06
def pose(t):
    fourth,sq,three,long_,s1,s2,hing,swing,wood,four,nothing,only,years,proof,no,dinner=[Q(k) for k in("fourth","square","three","long","short","short2","hinges","swing","wood","four","nothing","only","years","proof","no","dinner")]; end=Q("total",36.)
    q=sm(t,swing-.05,2.15); fm=frames(q); opn=.045*sm(t,hing+.05,.4)*(1-sm(t,swing+1.8,.3)); hopt=0
    dz=drop(t,-.05,2.4,.40); whole.location.z=dz      # the table falls in
    for n in P:
        an,f=fm[n]; x,y=f(CP[n]); k=T[n]; pu=dz+.10*math.exp(-max(0,t-four-.12*list(P).index(n))*5)*abs(math.sin((t-four-.12*list(P).index(n))*8)) if t>four+.12*list(P).index(n) else dz; k.location=(x,y,pu); k.rotation_euler=(0,0,an)
    cutd=t>=hing-.12; show(whole,not cutd); [show(TOP[n],cutd) for n in P]
    W=lambda n,x,z=0.:(*fm[n][1](x),z)
    # cut lines and saw
    cuts=[(E,J,long_-.30,1.15,"P2"),(D,L,s1-.16,.52,"P2"),(K_,M,s2,.52,"P4")]; saw_on=False
    for i,(p0,p1,ti,du,n) in enumerate(cuts):
        u=sm(t,ti,du); a_=np.array(W(n,p0,.03)); b_=np.array(W(n,p1,.03)); show(ln[i],u>.01 and t<swing+.02)
        if u>.01: move(ln[i],tube([a_,a_+(b_-a_)*max(u,.02)],.05*(1-.0*q),8)[0])
    path=[]      # where the saw is: comes in, follows the three cuts, leaves
    for i,(p0,p1,ti,du,n) in enumerate(cuts): a_,b_=np.array(W(n,p0,0)),np.array(W(n,p1,0)); d=b_-a_; path.append((ti,a_,math.atan2(d[1],d[0]))); path.append((ti+du,b_,math.atan2(d[1],d[0])))
    t0=path[0][0]-.5; t1=path[-1][0]+.45
    if t0<t<t1:
        far=np.array([7.,-7.,3.])
        if t<path[0][0]: u=sm(t,t0,.5); p=far*(1-u)+path[0][1]*u; an=path[0][2]
        elif t>path[-1][0]: u=sm(t,path[-1][0],.45); p=path[-1][1]*(1-u)+np.array([7.,-6.,3.])*u; an=path[-1][2]
        else:
            i=max(j for j in range(len(path)) if path[j][0]<=t); i=min(i,len(path)-2); u=sm(t,path[i][0],path[i+1][0]-path[i][0]); p=path[i][1]*(1-u)+path[i+1][1]*u; d=(path[i+1][2]-path[i][2]+math.pi)%math.tau-math.pi; an=path[i][2]+d*u; p=p+np.array([0,0,.9*math.sin(math.pi*u) if i%2 else 0])
        st=.38*math.sin(t*26); dr=np.array([math.cos(an),math.sin(an),0]); p=p-dr*(1.5+st); saw.pose(tuple(p+np.array([0,0,.06])),(0,-.16,an),True)
    else: saw.pose((0,0,-50),(0,0,0),False)
    for i,(n,x) in enumerate((("P2",D),("P2",E),("P3",K_))): g=sm(t,hing+.16*i-.05,.22); g=g*(1+.5*math.sin(math.pi*g)); hg[i].scale=(g+1e-4,)*3; hg[i].location=W(n,x,.0); [show(o,g>.01) for o in hg[i].children]
    # friends: three at the sides, jump back for the swing, then four at the square; the fourth comes hopping in
    ri=a*math.sqrt(3)/6*K; dg=lambda w,r:np.array([r*math.cos(math.radians(w)),r*math.sin(math.radians(w))]); S0=[dg(150,ri+1.42),dg(30,ri+1.42),dg(270,ri+1.62)]; half=SQ*K/2; S1=[np.array([-half-1.30,0]),np.array([half+1.30,0]),np.array([0,-half-1.52]),np.array([0,half+1.30])]; WAIT=np.array([3.25,5.7]); bl=(1.2,3.1,5.0,8.2,11.4,14.9,18.8,22.3,26.1,29.5)
    back=sm(t,swing-.30,.45)*(1-sm(t,swing+2.05,.5)); u=sm(t,swing+.5,1.5)
    look_=[(0,0,0)]
    for ti,p in ((0,(0,0,0)),(fourth,(3.4,5.6,0)),(three,(0,0,0)),(long_-.3,None),(hing,None),(swing,(0,0,0)),(only,(0,-6,3)),(dinner,(0,0,1.5))):
        if t>=ti: look_=p
    if look_ is None:
        if t<hing: i=max([0]+[j for j in range(3) if cuts[j][2]<=t]); p0,p1,ti,du,n=cuts[i]; uu=sm(t,ti,du); look_=W(n,p0+(p1-p0)*uu)
        else: i=min(2,int((t-hing)/.16)); look_=W(("P2","P2","P3")[i],(D,E,K_)[i])
    joy=lambda i:max(0.,(hop(t,.36+.04*i,.40,.42) if i<3 else 0.)+hop(t,dinner+.12*i,.42,.55)+hop(t,dinner+.5+.1*i,.40,.4)+hop(t,swing+2.5+.09*i,.36,.35))
    for i in range(3): p=S0[i]*(1-u)+S1[i]*u; n=np.linalg.norm(p); p=p*(1+back*2.15/n); fr[i].at=np.array([*p,.1]); fr[i].pose(t,tuple(p),fr[i].see(look_),1.-.9*(sm(t,fourth+.5,.3)*(1-sm(t,long_-.3,.3))),joy(i)+.35*math.sin(math.pi*sm(t,swing-.30,.45)),[b+.31*i for b in bl],turn=(.35,-.35,0)[i]*(1-.3*u))
    v=sm(t,fourth-.15,1.15); w=sm(t,swing+1.35,.95); p=np.array([8.2,7.2])*(1-v)+WAIT*v; p=p*(1-w)+S1[3]*w; h_=sum(hop(t,fourth-.15+.29*j,.29,.55) for j in range(4))+sum(hop(t,swing+1.35+.32*j,.32,.5) for j in range(3)); fr[3].at=np.array([*p,.1]); fr[3].pose(t,tuple(p),fr[3].see(look_ if t>three+.8 else (0,0,0)),(-.75 if fourth+1.0<t<long_ else 1.),h_+joy(3),[b+.8 for b in bl],turn=-.25*(1-w),on=t>fourth-.2)
    y=1-sm(t,dinner-.15,.55); z=9*y*y; pz.location=(0,0,.01+z+.35*abs(math.sin(max(0,t-dinner-.40)*9))*math.exp(-max(0,t-dinner-.40)*5)*(t>dinner+.40)); [show(o,t>dinner-.2) for g in pz.children for o in ([g] if g.type=="MESH" else g.children)]
    u=t/max(1.,end); wd=10.0-.2*sm(t,.0,5.)+2.3*back-.3*sm(t,dinner,1.5); camera((.5*math.sin(t*.22),-15.2,19.2),(0,.10+.1*back,-.5),wd)
    anchor("E",W("P2",E)); anchor("J",W("P2",J)); anchor("D",W("P2",D)); anchor("L",W("P2",L)); anchor("K",W("P4",K_)); anchor("M",W("P4",M)); anchor("cen",(0,0,0)); [anchor("c"+n,W(n,CP[n],.1)) for n in P]; anchor("new",(*p,1.2)); anchor("low",(0,-half,0))
if __name__=="__main__": build(); run(pose)
