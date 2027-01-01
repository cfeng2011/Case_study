"""A car with square wheels: hops on a flat road, glides on a road of upside-down hanging chains (y = q cosh(x/q)). Side view, x is the way ahead."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.16
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
q=.74; PER=2*math.asinh(1)*q; WB=3*PER; ZA=math.sqrt(2)*q; V1,V2=1.45,2.75; NB=24; K0,K1=-12,70; HB=.52
def bump(x): u=(x/PER+.5)%1-.5; return ZA-q*math.cosh(u*PER/q)      # road height, 0 at the notches, axle always at ZA
def roll(x): k=math.floor(x/PER+.5); return k*math.pi/2+math.atan(math.sinh((x-k*PER)/q))
def flat(x): k=math.floor(x/(2*q)+.5); u=(x-k*2*q)/q; return k*math.pi/2+math.pi/4+math.asin(max(-1,min(1,u/math.sqrt(2)))),q*math.sqrt(2-u*u)      # angle (0: a side is down), height of the middle; tips over the corner at u=0, hits the road at u=1
def spline_road(u):
    x=XR; h=HV*u; z=h; return x,z
def build():
    global road,stripe,XR,HV,wheels,car,cup,cof,drops,dr,trace,sky,hits
    S=reset("#9CD2FF",.80,expo=.12); sun("sun",(.45,.80,-.75),4.3,5,"#FFF1D8"); snow=mat("snow","#F4F8FF",.85,spec=.2); n=(K1-K0)*NB; XR=(np.arange(n+1)/NB+K0-.5)*PER; HV=np.array([bump(x) for x in XR]); m=len(XR)
    # road: front edge, back edge, coloured rim that matches the sides of the wheels, earth below
    asph=mat("asph","#5B6478",.75); earth_=mat("earthc","#8C5B3C",.95); cA=mat("cA","#F2404F",.45,emit=.10); cB=mat("cB","#FFC629",.45,emit=.10); Y0,Y1=-1.62,1.75; global RV
    RV=lambda z: np.concatenate([np.stack([XR,np.full(m,Y0),z],1),np.stack([XR,np.full(m,Y1),z],1),np.stack([XR,np.full(m,Y0),z-.13],1),np.stack([XR,np.full(m,Y0),np.full(m,-9.)],1)]); F=[];MI=[]
    for i in range(m-1): c=1+(int(round((XR[i]+XR[i+1])/2/PER)))%2; F+=[(i,i+1,m+i+1,m+i),(2*m+i,2*m+i+1,i+1,i),(3*m+i,3*m+i+1,2*m+i+1,2*m+i)]; MI+=[0,c,3]
    road=mesh("road",RV(HV*0),F,[asph,cA,cB,earth_],None,MI,smooth=False); mesh("snowf",[(-60,Y1-.01,-.04),(130,Y1-.01,-.04),(130,90,-.04),(-60,90,-.04)],[(0,1,2,3)],snow); rg=np.random.default_rng(3)
    for i in range(26): r=rg.uniform(5,11); ball("hill",(-26+i*4.6+rg.uniform(-1,1),rg.uniform(26,44),-r*.55),r,mat("hill"+str(i%3),("#DCEBFF","#CFE2FB","#E8F2FF")[i%3],.9),40,(1.5,1,.95))
    pine=[mat("pine","#2F7F5B",.8),mat("pine2","#3C9468",.8)]; trunk=mat("trunk","#6B4630",.8)
    for i in range(34):
        x=-16+i*2.9+rg.uniform(-.8,.8); y=rg.uniform(5.2,15); s=rg.uniform(1.0,1.7); P_=[lathe("tr",[(0,0),(.16,0),(.16,.7),(0,.7)],trunk,10)]
        for j,(r,z,h) in enumerate(((1.0,.5,1.25),(.78,1.25,1.1),(.52,2.0,1.0))): P_+=[lathe("cn",[(0,z+h),(r,z),(0,z+.06)],pine[i%2],22),lathe("sn",[(0,z+h+.05),(r*.52,z+h*.50),(r*.30,z+h*.52),(0,z+h*.60)],snow,22)]
        g=group("tree",P_); g.location=(x,y,-.05); g.scale=(s,s,s)
    for i in range(11):
        x,y,z=-20+i*9+rg.uniform(-2,2),60,rg.uniform(15,27); [ball("cl",(x+dx,y,z+dz),r,mat("cloud","#FFFFFF",1.,emit=.45),24,(1.25,.6,.8)) for dx,dz,r in((0,0,2.),(2.1,-.2,1.5),(-2.1,-.3,1.4),(.8,.9,1.4))]
    st_=[mat("st"+c,c,.8) for c in("#B98A62","#6E4630","#C9A77F","#9C8B7C")]; bone=mat("bone","#F3E9D2",.7)
    for i in range(150): r=rg.uniform(.07,.26); ball("stone",(rg.uniform(-14,58),Y0+.02,-rg.uniform(.5,1.)**1.5*8.5-.12),r,st_[i%4],14,(rg.uniform(1.1,1.8),.35,rg.uniform(.7,1.)))
    for i in range(6):      # bones deep in the ground
        x,z,a=-2+i*9.5+rg.uniform(-1,1),-rg.uniform(2.0,2.7),rg.uniform(-.7,.7); u=np.array([math.cos(a),0,math.sin(a)]); v=np.array([-u[2],0,u[0]]); c=np.array([x,Y0,z]); mesh("bn",*tube([c-u*.42,c,c+u*.42],[.10,.075,.10],10),bone); [ball("be",tuple(c+u*d*.46+v*e*.10),.125,bone,16) for d in(-1,1) for e in(-1,1)]
    # car
    red=mat("paint","#2F7BFF",.22,spec=.5,coat=.9); dark=mat("dark","#1D2436",.5); chrome=mat("chrome","#E8EEF6",.18,metal=.9); glassy=mat("wind","#BFE6FF",.05,alpha=.35,spec=.8)
    L=WB+1.75; body=box("body",(0,0,.52),(L,2.0,.80),red,.30,7); hood=box("hood",(1.45,0,.98),(1.9,1.8,.36),red,.17,6); tail=box("tail",(-2.0,0,1.02),(1.1,1.8,.44),red,.20,6); tub=box("tub",(-.45,0,.96),(1.9,1.6,.30),mat("seat","#FFE9C4",.7),.10); st=box("stripe",(0,-1.005,.55),(L-.7,.03,.13),mat("white","#FFFFFF",.4,emit=.1),.01)
    bp=[box("bp",(d*(L/2+.02),0,.26),(.18,1.9,.22),chrome,.09,5) for d in(-1,1)]; lt=[ball("lamp",(L/2-.10,y,.72),.19,mat("lamp","#FFF6C9",.2,emit=1.6),24,(.7,1,1)) for y in(-.72,.72)]; ws=box("ws",(.72,0,1.50),(.07,1.55,.85),glassy,.03); ws.rotation_euler=(0,-.30,0); fr_=mesh("wsf",*tube([(.60,-.80,1.10),(.86,-.80,1.93),(.86,.80,1.93),(.60,.80,1.10)],.05,8),chrome); dr=Friend("yellow",-.45,-.1,1.86,.90)
    cup=group("cup",[lathe("cp",[(0,0),(.26,0),(.30,.04),(.37,.62),(.335,.62),(.27,.10),(0,.10)],mat("china","#FFFFFF",.2,spec=.6,coat=.5),40),ring("cr",.352,.022,mat("cup2","#F2404F",.3),40)]); cup.children[1].location.z=.62; hd=mesh("ch",*tube([(.33+.24*math.sin(a),0,.32+.19*math.cos(a)) for a in np.linspace(0.05,math.pi-.05,12)],.045,8),mat("china")); hd.parent=cup; cof=lathe("cof",[(0,0),(.345,0)],mat("coffee","#6B3A1E",.12,spec=.6,coat=.6),40); cof.parent=cup; cup.location=(1.55,-.15,1.15)
    car=group("car",[body,hood,tail,tub,st,*bp,*lt,ws,fr_,cup]); wheels=[]
    for sx in(-1,1):
        for y in(-1.20,1.20):
            t_=[box("rub",(0,0,0),(2*q-.03,.44,2*q-.03),dark,.05,3)]; 
            for k in range(4): b=box("side",(0,0,0),(2*q*.985,.46,.10),(cA,cB)[k%2],.02,2); a=k*math.pi/2; b.rotation_euler=(0,a,0); b.location=(-math.sin(a)*(q-.05),0,-math.cos(a)*(q-.05)); t_.append(b)
            for yy in(-.235,.235): h=lathe("hub",[(0,-.02),(q*.60,-.02),(q*.60,.02),(q*.30,.05),(0,.06)],chrome,40); h.rotation_euler=(math.pi/2 if yy<0 else -math.pi/2,0,0); h.location=(0,yy,0); t_.append(h); t_+=[ball("bolt",(q*.42*math.cos(b_),yy*1.12,q*.42*math.sin(b_)),.05,dark,12) for b_ in(math.pi/4,3*math.pi/4,5*math.pi/4,7*math.pi/4)]
            wheels.append((sx,y,group("wh",t_)))
    drops=[ball("dp",(0,0,0),.075,mat("coffee"),14) for _ in range(40)]; trace=mesh("trace",*tube(np.stack([np.linspace(0,1,90),np.zeros(90),np.zeros(90)],1),.05,8),mat("glow","#FFE14A",emit=7.))
def way(t):
    """position of the middle of the car, 0..1 how far the road has changed, height of the jump"""
    T1=Q("change")+.12; D=.85
    if t<T1: return V1*t,0.,0.
    u=t-T1; x=V1*T1+(V1*u+(V2-V1)*u*u/(2*D) if u<D else (V1+V2)/2*D+V2*(u-D)); return x,u/D,(4*1.15*(u/D)*(1-u/D) if u<D else 0.)
def axle(x,w,j):
    """angle and height of a wheel whose axle is at x"""
    a0,z0=flat(x); a1,z1=roll(x),ZA
    if w<=0: return a0,z0
    if w>=1: return a1,z1
    d=(a1-a0+math.pi/2)%math.pi-math.pi/2; return a0+d*w*w*(3-2*w),lerp(z0,z1,w)+j
def grow(w): return 0 if w<=0 else 1 if w>=1.25 else 1-math.exp(-5.5*w)*math.cos(8*w)
def pose(t):
    square,ever,noton,change,now,middle,never,drop,hang=[Q(k) for k in("square","ever","noton","change","now","middle","never","drop","hang")]; end=Q("total",24.); X,w,j=way(t); g=grow(w); move(road,RV(HV*g+.0)); s0=t; A=[axle(X+d*WB/2,w,j) for d in(-1,1)]
    zr,zf=A[0][1],A[1][1]; car.location=(X,0,(zr+zf)/2); car.rotation_euler=(0,-math.atan2(zf-zr,WB),0)
    for sx,y,o in wheels: a,z=A[(sx+1)//2]; o.location=(X+sx*WB/2,y,z); o.rotation_euler=(0,a,0)
    # coffee: hits of the wheels on the flat road
    H=[]; 
    for sx in(-1,1):
        x0=V1*(t-.75)+sx*WB/2; k=math.ceil((x0-q)/(2*q))
        while True:
            th=((k*2*q+q)-sx*WB/2)/V1
            if th>t: break
            if th<change+.05: H.append((th,k*2+(sx>0)))
            k+=1
    n=0; cz=car.matrix_basis@Vector((1.55,-.15,1.15+.55))
    for th,sd in H:
        rg=np.random.default_rng(abs(int(sd))+5); u=t-th; Xh=V1*th; zh=(axle(Xh-WB/2,0,0)[1]+axle(Xh+WB/2,0,0)[1])/2+1.68
        for i in range(5):
            v=np.array([V1+rg.uniform(-1.,1.0),rg.uniform(-1.2,.2),rg.uniform(2.0,3.7)]); p=np.array([Xh+1.55,-.15,zh])+v*u-np.array([0,0,4.9*u*u]); rg_=n<40 and p[2]>.05
            if n<40: drops[n].location=p; show(drops[n],bool(rg_)); n+=1
    for o in drops[n:]: show(o,False)
    sl=math.exp(-1.1*max(0,t-change-1.0)) if t>change+.9 else 1.; cof.location=(0,0,.47); cof.rotation_euler=(.10*sl*math.sin(t*9),.20*sl*math.sin(t*11.3)-car.rotation_euler.y*.8,0)
    dz=max(0,-0); hp=0.05*abs(math.sin(t*9)) if w<=0 else 0; M=car.matrix_basis; p=M@Vector((-.45,-.1,1.86)); b_=(1.1,2.9,5.2,7.7,10.4,13.6,16.8,20.3); dr.pose(t,tuple(p),(.55,.05+(.5 if t<change else 0)*math.sin(t*9)),1.-2.1*(1-sm(t,change+.5,.5)),hp+hop(t,drop+.1,.42,.35),b_,turn=.50)
    # line of the axle: hops on the flat road, straight on the new one
    x1=X+WB/2; v=sm(t,middle-.05,.6)*(1-0); L=3.5; show(trace,t>middle-.05 or t<change+.1 and t>ever)
    lim=max(V1*max(0,ever),x1-WB-1.6) if t<change+.2 else x1-(WB+1.9)*v; xs=np.linspace(min(lim,x1-.02),x1,90); T1=change+.12
    zs=[flat(x)[1] if t<=change+.12 else ZA for x in xs]; move(trace,tube(np.stack([xs,np.full(90,-1.75),zs],1),.05,8)[0])
    z=sm(t,change+.1,1.1); z3=sm(t,drop-.15,.8); camera((X+.25+.9*z3,-19.,6.2),(X+.25+.9*z3,0,1.95-.25*z3),8.6-.25*sm(t,0,4)-.0*z-1.5*z3); anchor("axle",(x1,-1.75,A[1][1])); anchor("cup",(X+1.55,-.15,2.9)); anchor("car",(X,-1.,2.)); anchor("rim",(X,-1.6,0.))
if __name__=="__main__": build(); run(pose)
