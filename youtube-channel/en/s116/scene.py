"""Four friends try the loop from growing heights. The motion comes from loop.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.26
import loop as K
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
HW,ZF=.42,K.ZF; YAW,PIT=math.radians(-17),math.radians(17); EY=np.array([math.sin(YAW)*math.cos(PIT),-math.cos(YAW)*math.cos(PIT),math.sin(PIT)]); XO=-.42
TRY=(("mint",50),("pink",100),("orange",115),("yellow",125.3)); WAIT=((-3.25,-1.55),(-2.45,-1.85),(-1.65,-1.55),(-.85,-1.85)); DONE=((1.05,-2.15),(1.85,-1.95),(2.65,-2.2))
def times():
    """when each rider starts, and when the next one takes over"""
    a=[.35,Q("b0")+.80,Q("c0")+.95,Q("d0")+1.05]; return a,[Q("b0")-.05,Q("c0")-.05,Q("d0")-.05,1e9]
def crisp_strip(name,q0,q1,y0,y1,m,dz=0.,th=0.,n=220):
    p=K.PATH; L=[p.at(q) for q in np.linspace(q0,q1,n)]; up=[(x+XO+math.sin(a)*(K.r-dz),y,z+ZF+K.r-math.cos(a)*(K.r-dz)) for x,y,z,a,k in L]; V=[(x,y+d,z) for x,y,z in up for d in(y0,y1)]; F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]; k=2*n
    if th: V+=[(x+math.sin(a)*th,y+d,z-math.cos(a)*th) for (x,y,z),(_,_,_,a,_) in zip(up,L) for d in(y0,y1)]; F+=[(k+2*i+1,k+2*i+3,k+2*i+2,k+2*i) for i in range(n-1)]+[(2*i,k+2*i,k+2*i+2,2*i+2) for i in range(n-1)]+[(2*i+1,2*i+3,k+2*i+3,k+2*i+1) for i in range(n-1)]+[(0,1,k+1,k),(k-2,2*k-2,2*k-1,k-1)]
    return mesh(name,V,F,m,smooth=True)
def build():
    global fr,RU,T0,T1,gate,star,runs
    room(wall=8.6); box("wall",(0,8.8,17.6),(60,.4,14),mat("wall"),0,uvs=.14); lights(2500,950); board(15.5,11.); p=K.PATH; bl=mat("lb","#2F8BFF",.42,coat=.35); pa=mat("lp","#D3E6FF",.5); wh=mat("slw","#FFFFFF",.5,emit=.15); wd=mat("wood2",tex="oak",rough=.55); q0,q1=p.ql
    crisp_strip("loopo",q0-.02,q1+.02,-HW,HW,bl,0,.06); crisp_strip("track",0,p.qe,-HW+.08,HW-.08,pa,.006,n=700)
    for d in(-1,1): L=[p.at(q) for q in np.linspace(0,p.qe,420)]; mesh("rail",*tube([(x+XO+math.sin(a)*(K.r-.045),y+d*(HW-.03),z+ZF+K.r-math.cos(a)*(K.r-.045)) for x,y,z,a,k in L],.058,10),bl)
    def body(a,b,y):      # solid block below a part of the track
        L=[p.at(q) for q in np.linspace(a,b,160)]; su=[(x+XO+math.sin(a_)*K.r,z+ZF+K.r-math.cos(a_)*K.r) for x,_,z,a_,k in L]; P_=[(su[0][0],0)]+su+[(su[-1][0],0)]; slab("body",P_[::-1],2*HW,bl).location.y=y
    body(0,q0+.05,K.D); body(q1-.05,p.qe,-K.D); top=p.z[0]+ZF+K.r-math.cos(p.a[0])*K.r; x0=p.x[0]+XO+math.sin(p.a[0])*K.r; box("tower",(x0-.42,K.D,top/2),(.84,2*HW,top),wd,.06,4,.2); box("cush",(p.x[-1]+XO+.22,-K.D,.50),(.46,1.05,.96),mat("cush","#7C5CFF",.8,sheen=.3),.18,6)
    xr=K.XC+XO+K.R+.13; [box("post",(xr,K.D*.0+d*.42,(ZF+K.R)/2),(.14,.12,ZF+K.R),wd,.03,2) for d in(-1,1)]; gate=box("gate",(0,0,0),(.06,.66,.50),mat("gate","#E5122B",.45,coat=.4),.03,3)
    fr=[Friend(n,0,0,1.,K.r,lean=0.) for n,_ in TRY]; runs=[K.run(c) for _,c in TRY]; T0,T1=times(); star=[ball("star",(0,0,0),.055,mat("star","#FFD338",.3,emit=.8),12) for _ in range(4)]
def put_(f,t,c,turn_,look,mood,blinks,closed,lean,tn=0.):
    f.pose(t,tuple(c),look,mood,0.,blinks,closed,tn); H=Vector(f.h.location); M=Matrix.Translation(H)@Matrix.Rotation(-turn_,4,"Y")@Matrix.Translation(-H)
    for o in [f.h,f.m]+[k for e in f.eyes for k in e[:3]]: o.matrix_basis=M@o.matrix_basis
    for g in f.h.children:
        if g.name.startswith("capg"): g.rotation_euler=(-.30,lean,0)
def pose(t):
    KN=K.replay(runs[3],Q("yes")+.55,Q("top_")+.75,Q("quart")-.35,Q("quart")+1.1); act=sum(t>=x for x in T1[:3]); bl=(1.9,5.3,8.7,12.6,15.9,19.3,22.7,26.); end=Q("total",26.); diz=None
    for i,f in enumerate(fr):
        if i==act:
            u=t-T0[i]; u=float(np.interp(t,[k[0] for k in KN],[k[1] for k in KN])) if i==3 and t>=KN[0][0] else u; P=K.at(runs[i],max(0,u)); c=np.array([P[0]+XO,P[1],P[2]+ZF+K.r]); st=int(P[4]); v=P[5]; crash=st==2 or(st==1 and any(h[0]<u for h in runs[i]["hit"])); win=i==3 and runs[i]["done"] is not None and u>runs[i]["done"]; up=(.45*hop(t,end-1.5,.38,1.)+.45*hop(t,end-1.05,.38,1.)) if i==3 else 0
            wig=.05*math.sin(t*9)*(u<0); put_(f,t,c+np.array([0,0,up]),P[3]+wig,(0.,0.) if crash else (.75,-.5) if u>0 else (.6,-.2),-1. if crash or st==1 else 1. if win else .5 if u<0 else (.9 if i!=0 or u<1.6 else -.2),bl,1. if st==2 and abs(v)<1.2 else 0.,-.34*min(1,abs(v)/6)); diz=c if crash and i<3 else None
            x,y,z,a,k=K.PATH.at(K.PATH.start(TRY[i][1])); o=sm(t,T0[i]-.03,.07) if i<3 or t<KN[0][0] else 1.; q=(x+XO+math.cos(a)*(K.r+.04)+math.sin(a)*(K.r-.22+.55*o),y,z+ZF+K.r+math.sin(a)*(K.r+.04)-math.cos(a)*(K.r-.22+.55*o)); gate.location=q; gate.rotation_euler=(0,-a,0); show(gate,o<.98); anchor("ri",tuple(c)); lead=c; e_=np.array([math.cos(P[3]),0,math.sin(P[3])]); anchor("v0",tuple(c+e_*(K.r+.10))); anchor("v1",tuple(c+e_*(K.r+.10+.19*abs(v))))
        elif i>act: x,y=WAIT[i]; put_(f,t,(x,y,K.r),0.,(.4,.5),.8 if t<2 else .1,[b+.4*i for b in bl],0.,-.1,tn=.35)
        else:
            x,y=DONE[i]; d=t-T1[i]; put_(f,t,(x,y,K.r+.4*hop(t,T0[3]+runs[3]["done"]+.25+.12*i,.4,1.)+.4*hop(t,T0[3]+runs[3]["done"]+.75+.12*i,.4,1.)),.10*math.sin(t*2.2+i),(-.5,.6),1. if t>T0[3]+runs[3]["done"] else -.55,[b+.4*i for b in bl],0.,.25*math.sin(t*2+i),tn=-.30)
            if diz is None and d<2.2 and act<4 and t<T1[i]+2.2: diz=np.array([x,y,K.r])
    for j,o in enumerate(star):
        show(o,diz is not None)
        if diz is not None: q=t*5+j*math.tau/4; o.location=(diz[0]+.48*math.cos(q),diz[1]+.34*math.sin(q),diz[2]+.62+.05*math.sin(2*q))
    for j,(_,c) in enumerate(TRY): x,y,z,a,k=K.PATH.at(K.PATH.start(c)); anchor(f"h{j}",(x+XO+math.sin(a)*K.r-.05,K.D-HW,z+ZF+K.r)); 
    anchor("top",(K.XC+XO,0.,ZF+K.r+2*K.RHO)); anchor("lt",(K.XC+XO+K.R,0.,ZF+K.r+2*K.RHO)); c=np.array([-.30,0.,1.98]); camera(tuple(c+EY*24+np.array([.3*math.sin(t*.2),0,0])),tuple(c),8.55-.25*sm(t,0,4))
if __name__=="__main__": build(); run(pose)
