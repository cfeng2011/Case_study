"""A ball comes out of a curved tube lying on a table: it goes straight on. Inside, the wall pushes it towards the middle all the time; outside nothing does. The same with the Moon: gravity pulls it around the Earth, without it the Moon would fly straight on."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.90
from party import *
from onebox import globe
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["whic","A_","B__","C_","a_","ever","insi","only","outh","noth","bend","moon","grav","turn","flie","total"]
whic,pA,pB,pC,a_,ever,insi,only,outh,noth,bend,moon,grav,turn_,flie,total=[Q(k,1e6) for k in E_]
TAU=math.tau; CX,CY,R=-1.45,-2.15,1.85; RO,RI,RB,ZC=.38,.32,.265,.39; XE=CX+R; T0=-2.5*math.pi; XM=60.; C1=moon-.16; V0=7.0
def cen(th): r=.30+(R-.30)*min(1.,(th-T0)/(1.5*math.pi)); return CX+r*math.cos(th),CY+r*math.sin(th)
TH=np.linspace(T0,0,400); PT=np.array([cen(a) for a in TH]); LS=np.r_[0,np.cumsum(np.linalg.norm(np.diff(PT,axis=0),axis=1))]; L=LS[-1]
def at(s):
    """place of the ball after the way s: in the tube, then straight on over the table"""
    if s<=L: return np.array([np.interp(s,LS,PT[:,0]),np.interp(s,LS,PT[:,1]),ZC-RI+RB])
    d=s-L; return np.array([XE,CY+d,max(RB,ZC-RI+RB-.9*max(0,d-.05)**2)])
def sweep(name,P,prof,m,closed=True,z=ZC,caps=True):
    T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([T[:,1],-T[:,0]],1); k=len(prof); V=[(p[0]+n[0]*u,p[1]+n[1]*u,z+v) for p,n in zip(P,N) for u,v in prof]; F=[(i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j) for i in range(len(P)-1) for j in range(k if closed else k-1)]
    if closed and caps: F+=[tuple(range(k)),tuple(range((len(P)-1)*k+k-1,(len(P)-1)*k-1,-1))]
    return crisp(mesh(name,V,F,m),40)
class Roll:
    """a ball along the way s(t), the turning follows from the way"""
    def __init__(s,o,K,r=RB):
        s.o=o; T=np.array([k[0] for k in K],float); S=np.array([k[1] for k in K],float); s.t0,s.t1=T[0],T[-1]; n=max(2,int((s.t1-s.t0)*120)); q=np.linspace(s.t0,s.t1,n); s.S=np.interp(q,T,S); P=[at(x) for x in s.S]; s.P=P; M=Matrix.Rotation(.5,3,"X"); s.M=[M]
        for a,b in zip(P,P[1:]):
            d=b-a; l=math.hypot(d[0],d[1])
            if l>1e-7: M=Matrix.Rotation(l/r,3,Vector((-d[1],d[0],0)).normalized())@M
            s.M.append(M)
    def i(s,t): return int(np.clip((t-s.t0)*120,0,len(s.S)-1))
    def pose(s,t,on=True,k=1.):
        i=s.i(t); show(s.o,on); M=s.M[i].to_4x4()@Matrix.Scale(k,4); M.translation=Vector(s.P[i]); s.o.matrix_basis=M; return s.P[i]
def dash(name,P,m,l=.30,g=.20,w=.13):
    """flat rounded pieces along a curve on the table"""
    P=np.asarray(P,float); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; o=[]; s=.42
    while s+l<d[-1]: a=np.array([np.interp(s,d,P[:,i]) for i in(0,1)]); b=np.array([np.interp(s+l,d,P[:,i]) for i in(0,1)]); q=box(name,(*((a+b)/2),.03),(l,w,.05),m,.022); q.rotation_euler=(0,0,math.atan2(b[1]-a[1],b[0]-a[0])); o.append(q); s+=l+g
    return o
def arrow3(name,m,l=.80,w=.16,hw=.44,hl=.36,h=.14): P=[(0,-w/2),(l-hl,-w/2),(l-hl,-hw/2),(l,0),(l-hl,hw/2),(l-hl,w/2),(0,w/2)]; return prism(name,P,0,h,m,m,bev=.02)
def build():
    global balls,paths,bulb,arr,trail,fr,earth,mo,orb,lin,garr,R_,tubes
    reset("#E4E0FF",.62,expo=.14); area("key",(-9,-9,20),(0,0,0),6,3200,"#FFF1DE"); area("fill",(12,-6,15),(0,1,0),9,850,"#D6E2FF"); tb=mat("tbl","#4F46E0",.75,spec=.25); box("floor",(0,0,-.1),(26,60,.2),tb,0); og=mat("org","#FF7A0F",.35,coat=.6); od=mat("orgd","#D95400",.35,coat=.6); gl=mat("gls","#FFFFFF",.06,alpha=.075,spec=.9,coat=1.)
    a=np.linspace(math.pi,TAU,15); sweep("pipe",PT,[(RO*math.cos(q),RO*math.sin(q)) for q in a]+[(RI*math.cos(q),RI*math.sin(q)) for q in a[::-1]],og); rm=(RO+RI)/2; b=np.linspace(0,math.pi,13); sweep("glas",PT,[(rm*math.cos(q),rm*math.sin(q)) for q in b],gl,False)
    for s_ in(-1,1): sweep("rim",PT,[(s_*rm+.045*math.cos(q),.045*math.sin(q)) for q in np.arange(8)/8*TAU],od)
    mr=ring("mouth",RO-.01,.055,od,48,10); mr.rotation_euler=(math.pi/2,0,0); mr.location=(XE,CY,ZC)
    bulb=group("bulb",[ball("bu",(0,0,.50),.56,mat("red","#FF3B4E",.45,coat=.5),40),lathe("bb",[(0,0),(.60,0),(.60,.10),(.52,.16),(0,.16)],od,48)]); bulb.location=(CX,CY,0)
    balls=[beachball("bl",RB,"#FFFFFF",c1,c2) for c1,c2 in(("#F2404F","#FFC93C"),("#22B8F0","#FFC93C"),("#2FCB7A","#FFFFFF"),("#F2404F","#FFC93C"))]
    em=lambda n,c,e=.55: mat(n,c,.5,emit=e); r=2.2; q=np.linspace(0,1,80); ar=lambda s_: np.array([(XE-s_*r+s_*r*math.cos(u*math.radians(118)),CY+r*math.sin(u*math.radians(118))) for u in q])
    paths=[dash("pa",ar(1),em("ma","#FF6FB5")),dash("pb",[(XE,CY),(XE,4.35)],em("mb","#FFE14D")),dash("pc",ar(-1),em("mc","#5FF0AE"))]; trail=mesh("tr",*tube([(XE,CY+i*.01,.3) for i in range(24)],.1,8),em("mt","#FFF3B0",1.6))
    arr=[arrow3("ar",em("push","#FF4FA0",.7)) for _ in range(7)]; fr=[Friend("yellow",-2.55,2.0,.76,.74,lean=.2),Friend("mint",3.0,2.0,.76,.74,lean=-.25)]
    K=[[(.02,.45),(.30,1.5),(1.75,L+.42),(a_-.05,L+.46),(a_+1.3,L+.46+1.35*V0)],[(a_+.40,.45),(a_+.62,1.2),(a_+1.85,L),(a_+3.2,L+1.35*V0)],[(ever+.25,.45),(ever+.47,1.2),(ever+1.70,L),(ever+3.0,L+1.3*V0)]]
    g0=np.interp(-1.02*math.pi,TH,LS); K.append([(insi-.2,g0),(only,np.interp(-.55*math.pi,TH,LS)),(outh-.10,L+.0),(noth,L+1.3),(bend+1.6,L+5.2),(bend+2.6,L+9.)]); R_=[Roll(o,k) for o,k in zip(balls,K)]
    # the Earth and the Moon
    area("key2",(XM-9,-14,8),(XM,0,0),6,2300,"#FFF4E2"); area("fill2",(XM+10,-12,-4),(XM,0,0),8,260,"#9DB8FF"); box("sky",(XM,9,0),(60,.2,80),mat("sky","#0A1030",.95,spec=0.),0); rg=np.random.default_rng(4); st=mat("star","#FFFFFF",.5,emit=3.); [ball("star",(XM+rg.uniform(-7,7),8.5,rg.uniform(-11,11)),float(rg.choice([.025,.035,.055])),st,8) for _ in range(150)]
    earth=globe(1.35,mat("earthm","#FFFFFF",.5,"earth",spec=.3,coat=.3,emit=.10)); mo=globe(.50,mat("moonm","#FFFFFF",.9,"w_moon",spec=.1,emit=.05)); dt=em("dot","#9FB4FF",1.0); orb=[ball("od",(XM+2.9*math.cos(u),0,-.55+2.9*math.sin(u)),.045,dt,10) for u in np.arange(44)/44*TAU]; lin=[box("ol",(XM+2.9,0,-.55+.6+i*.50),(.11,.05,.30),paths[1][0].data.materials[0],.022) for i in range(16)]; garr=arrow3("ga",em("push","#FF4FA0"),1.0,.17,.46,.38,.10)
def pose(t):
    p1=t<C1; bl=[1.6,4.2,6.9,9.6,12.7,15.9,19.2,22.3,25.6,28.7]; w1=insi-.12<=t
    # balls
    on=[t<a_+1.2,a_+.40<t<insi-.15,ever+.25<t<insi-.15,w1]; P=[r.pose(t,p1 and o) for r,o in zip(R_,on)]
    if p1 and 1.8<t<a_-.05: k=1+.10*max(0,math.sin((t-1.8)*5.5)); R_[0].pose(t,True,k)
    sq=sum(math.exp(-((t-T_-.10)/.09)**2) for T_ in(.02,a_+.40,ever+.25)); bulb.scale=(1+.16*sq,1+.16*sq,1-.34*sq)
    # the glowing trail behind the ball in front
    j=0 if t<a_+.75 else 1 if t<ever+1.35 else 2 if not w1 else 3; r=R_[j]; s0=r.S[r.i(t)]; v=s0-r.S[r.i(t-.10)]; ln=min(2.4,v*3.2) if not w1 else 0.; S_=[s0-ln*(1-i/23) for i in range(24)]; show(trail,p1 and ln>.12); move(trail,tube([at(max(.3,x)) for x in S_],np.linspace(.01,.15,24),8)[0])
    # the three ways
    for i,(ds,T_) in enumerate(zip(paths,(pA,pB,pC))):
        for k,o in enumerate(ds):
            a=sm(t,T_+.05*k,.22) if (i!=1 or o.location[1]<1.9) else sm(t,a_+.02*k,.2)
            if i!=1: a*=1-sm(t,a_+.02*k,.25)
            if w1: a=0 if i!=1 else sm(t,outh+.1+.09*k,.22)
            o.scale=(max(.01,a),)*3; show(o,p1 and a>.02)
    # the wall pushes: arrows outside the tube, pointing to the middle, one after the other as the ball comes along
    al=(1-sm(t,outh-.1,.3)); thb=np.interp(R_[3].S[R_[3].i(t)],LS,TH)
    for i,o in enumerate(arr):
        th=-math.pi*(.93-.135*i); a=sm(thb,th-.25,.30)*al if w1 else 0; near=math.exp(-((thb-th)/.30)**2); rr_=R+RO+.10+.80+.10*(1-near); o.matrix_basis=Matrix.Translation((CX+rr_*math.cos(th),CY+rr_*math.sin(th),.08))@Matrix.Rotation(th+math.pi,4,"Z")@Matrix.Scale(max(.01,a*(.78+.62*near)),4); show(o,p1 and a>.02)
    J=sum(hop(t,T_,.36,.5) for T_ in(a_+.1,ever+.1)); lk=.55
    c_=sm(t,insi-.15,.35)*(1-sm(t,outh-.05,.45)) if t>insi-.2 else 0.
    for i,f in enumerate(fr): f.pose(t,(f.p[0],f.p[1]+4.5*c_,f.p[2]),((lk,-lk)[i],-.5),1.,J,[b+.4*i for b in bl],on=p1)
    # the Moon goes around the Earth; then gravity is off
    w_=.62; off_=turn_+.62; an0=-(off_-moon)*w_; an=an0+(t-moon)*w_ if t<off_ else 0.; d=max(0.,t-off_)*w_*2.9*1.35; mp=np.array([XM+2.9*math.cos(an),0,-.55+2.9*math.sin(an)+d]); mo.location=tuple(mp); mo.rotation_euler=(0,-an,math.pi/2); show(mo,not p1); earth.location=(XM,0,-.55); earth.rotation_mode="ZYX"; earth.rotation_euler=(.35,0,-1.2+.25*(t-moon)); show(earth,not p1)
    [show(o,not p1) for o in orb]; [show(o,not p1 and d>.5*i+.55) for i,o in enumerate(lin)]
    a=sm(t,grav-.05,.3)*(1-sm(t,off_-.08,.10)); show(garr,not p1 and a>.02); u=np.array([-math.cos(an),-math.sin(an)]); q=mp+np.array([u[0]*.55,0,u[1]*.55]); garr.matrix_basis=Matrix.Translation(tuple(q))@Matrix.Rotation(math.atan2(-u[1],u[0]),4,"Y")@Matrix.Rotation(math.pi/2,4,"X")@Matrix.Scale(max(.01,a*(1+.08*math.sin(t*7))),4)
    # camera
    if p1:
        c=sm(t,insi-.1,.7)*(1-sm(t,outh-.15,.9)) if w1 or t>insi-.2 else 0.; up=sm(t,outh-.15,.9); el=math.radians(56+5*c); w=(7.85+.35*sm(t,.1,1.3) if t<insi-.2 else 8.2-1.7*c-1.2*up); A=np.array([-.10*(1-c)-1.30*c,-.62*(1-c)-2.45*c,.2]); A=A+np.array([.45,1.0,0])*up*(1-0*c)
    else: el=math.radians(2); w=8.3; A=np.array([XM,0,.25])
    az=math.radians(1.6*math.sin(t*.45)); camera(tuple(A+26*np.array([-math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A),w)
    i=3 if w1 else 0; anchor("ball",tuple(R_[i].P[R_[i].i(t)])); anchor("A",(paths[0][-1].location[0]-.05,paths[0][-1].location[1],.1)); anchor("B",(XE,2.15,.1)); anchor("C",(paths[2][-1].location[0]+.05,paths[2][-1].location[1],.1)); anchor("exit",(XE,CY,ZC)); anchor("wall",(CX+(R+RO)*math.cos(-.5*math.pi),CY+(R+RO)*math.sin(-.5*math.pi),.3)); anchor("earth",(XM,0,-.55)); anchor("moon",tuple(mp)); anchor("pull",tuple(mp+np.array([u[0]*1.1,0,u[1]*1.1])))
if __name__=="__main__": build(); run(pose)
