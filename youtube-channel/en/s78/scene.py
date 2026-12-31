"""A gold chain of 7 links pays 7 nights with a single cut: link 3 is opened, the pieces 1, 2 and 4 go to and fro."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
H_,R_,r_=.34,.34,.125; PI=2*(H_+R_-r_)      # link: half the straight part, radius of the bends, thickness; distance from link to link
def link(name,m,gap=0.,k=1.):
    """a stadium-shaped link along x in the xy plane; with a gap in the middle of the long side at y<0"""
    P_=[(x,-R_,0) for x in np.linspace(gap/2,H_,7)]+[(H_+R_*math.sin(a),-R_*math.cos(a),0) for a in np.linspace(0,math.pi,17)[1:-1]]+[(x,R_,0) for x in np.linspace(H_,-H_,11)]+[(-H_-R_*math.sin(a),R_*math.cos(a),0) for a in np.linspace(0,math.pi,17)[1:-1]]+[(x,-R_,0) for x in np.linspace(-H_,-gap/2,7)]
    if not gap: P_=P_[:-1]
    V,F=tube(np.array(P_)*k,r_*k,14,closed=not gap); return mesh(name,V,F,m)
OUR=dict(A=(-1.55,-1.05),B=(2.05,-1.05),C=(-.35,-3.0)); HOT=dict(A=(-1.55,2.35),B=(2.05,2.35),C=(-.35,3.85)); W0=(0,-1.55)
WHO=dict(A=[0,1],B=[2],C=[3,4,5,6])
def snake(n,p,R=.94):
    """n link positions with headings on three rows joined by half circles"""
    L=(n-1)*p; w=(L-2*math.pi*R)/6; o=[]
    for i in range(n):
        s=i*p
        if s<2*w: x,y,a=-w+s,2*R,0.
        elif s<2*w+math.pi*R: q=(s-2*w)/R; x,y,a=w+R*math.sin(q),R+R*math.cos(q),-q
        elif s<4*w+math.pi*R: x,y,a=w-(s-2*w-math.pi*R),0.,math.pi
        elif s<4*w+2*math.pi*R: q=(s-4*w-math.pi*R)/R; x,y,a=-w-R*math.sin(q),-R+R*math.cos(q),math.pi+q
        else: x,y,a=-w+(s-4*w-2*math.pi*R),-2*R,0.
        o.append((x,y,a))
    return o
def build():
    global key,fill,L7,op,L23,op23,cu,fr,bell,hat,Kb
    room(wall=11.2); key,fill=lights(3000,820,size=5); board(9.8,12.4); gd=mat("gold","#FFB21E",.20,metal=.95,spec=.8,emit=.20); rd=mat("goldr","#FF6A4D",.25,metal=.7,spec=.8,emit=.9)
    box("tray",(0,3.05,.0),(7.9,3.9,.10),mat("velvet","#8E1F3C",.95,sheen=.6),.04); fr_=mat("brassf","#D9A441",.3,metal=.9); [box("fr",(x,y,.10),s,fr_,.05) for x,y,s in((0,1.05,(8.1,.16,.26)),(0,5.05,(8.1,.16,.26)),(-4.0,3.05,(.16,4.0,.26)),(4.0,3.05,(.16,4.0,.26)))]
    L7=[link(f"k{i}",gd) for i in range(7)]; op=link("open",gd,.34); Kb=.80; L23=[link(f"n{i}",gd,0.,Kb) for i in range(23) if i not in(3,10)]; op23=[link(f"o{i}",rd,.30,Kb) for i in(3,10)]
    # bolt cutter: jaws along +x, handles along -x, two halves turning around the pivot
    st=mat("steel","#DCE4EE",.35,metal=.75,spec=.6); hd=mat("handle","#E8483F",.35,coat=.4); hv=[]
    for q in(1,-1):
        P_=[(-.28,-.10),(.10,-.24),(.55,-.05),(1.02,.0),(1.02,.07),(.70,.30),(.15,.34),(-.30,.16)]; b=prism("jaw",[(x,y*q) for x,y in P_][::q],-.10,.10,st,None,.2,.03); V,F=tube([(-.20,-.02*q,0),(-.75,-.36*q,0),(-1.5,-.52*q,0),(-3.4,-.60*q,0)],[.13,.12,.115,.115],12); a=mesh("arm",V,F,st); V,F=tube([(-1.75,-.535*q,0),(-1.85,-.54*q,0),(-3.35,-.60*q,0),(-3.45,-.60*q,0)],[.10,.19,.20,.12],14); g=mesh("grip",V,F,hd); h=group("half",[b,a,g]); h.location.z=.05*q; hv.append(h)
    pv=lathe("pv",[(0,-.24),(.17,-.24),(.17,.24),(0,.24)],fr_,24); cu=group("cut",hv+[pv]); cu["h"]=1; build.hv=hv
    # hotel: owner with a bellhop hat, a desk bell
    o=Friend("pink",0,7.75,.35,1.25,hat=None); c=mat("bhat","#C8283C",.8,sheen=.3); k=o.k; hb=ring("hb",.755,.07,mat("brassh","#F2C14E",.3,metal=.8)); hb.location.z=.93; g=group("bh",[lathe("hc",[(0,.80),(.74,.80),(.76,.84),(.72,1.42),(.68,1.47),(0,1.47)],c,48),hb,ball("hp",(0,0,1.52),.12,mat("brassh"))]); g.parent=o.h; g.rotation_euler=(-.42,.22,0); g.scale=(k,k,k); hat=g
    bell=group("bell",[lathe("bb",[(0,.0),(.62,.0),(.62,.09),(.50,.12),(.0,.12)],mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4)),lathe("bd",[(.50,.14),(.50,.20),(.44,.40),(.30,.55),(.10,.62),(.0,.63)],fr_),ball("bk",(0,0,.70),.09,mat("steel"))]); bell.location=(3.9,5.62,0)
    fr=[o]
def key_(t,K):
    """K: [(start, (x,y), lift)…] -> position at t"""
    p=np.array([*K[0][1],0.]); 
    for t0,q,h in K[1:]:
        u=sm(t,t0,.55); q=np.array([*q,0.]); p=p*(1-u)+q*u; p[2]=max(p[2],0)+h*math.sin(math.pi*u) if 0<u<1 else p[2]*(1-u)
    return p
def place(o,x,y,z,a,tilt,on=True): o.location=(x,y,z); o.rotation_euler=(Matrix.Rotation(a,3,"Z")@Matrix.Rotation(tilt,3,"X")).to_euler(); show(o,on)
def pose(t):
    seven,links,pay,cutq,third,now,n1,n2,back,n3,n4,back4,every,upto,two,stay=[Q(k) for k in("seven","links","pay","cutq","third","now","n1","n2","back","n3","n4","back4","every","upto","two","stay")]; end=Q("total",36.); cd,go=Q("cd"),Q("go"); SN=third+.42; ST=n1+.35
    n5,n6,n7=every+.05,every+1.05,every+2.05; h=1.7
    K=dict(A=[(0,OUR["A"],0),(n2+.45,HOT["A"],h),(back4+.05,OUR["A"],h),(n6,HOT["A"],h)],B=[(0,OUR["B"],0),(n1+.45,HOT["B"],h),(back+.05,OUR["B"],h),(n3+.45,HOT["B"],h),(back4+.17,OUR["B"],h),(n5+.12,HOT["B"],h),(n6+.12,OUR["B"],h),(n7,HOT["B"],h)],C=[(0,OUR["C"],0),(n4+.45,HOT["C"],h),],)
    # night 5 = 4 + 1, night 6 = 4 + 2, night 7 = 4 + 2 + 1
    sep=sm(t,now-.10,.65); out=sm(t,two-.25,.55); zl=.38; num={}
    for g,ids in WHO.items():
        P_=key_(t,K[g]); m=(len(ids)-1)/2
        for j,i in enumerate(ids):
            x0=(i-3)*PI; u=x0; wy=.42*math.sin(u*.72+.4)*(1-.0*t); wa=math.atan(.42*.72*math.cos(u*.72+.4)); fl=max(0,1-t/.45); X0=np.array([W0[0]+x0*.985,W0[1]+wy,2.2*fl*fl]); X1=P_+np.array([(j-m)*PI,0,0]); p=X0*(1-sep)+X1*sep; p[1]+=9*out*out*(1 if g!="Z" else 1); p[2]+=3*out; a=wa*(1-sep); sh=.05*math.sin(26*(t-pay-.09*i))*math.exp(-5*(t-pay-.09*i)) if t>pay+.09*i else 0
            tilt=(math.pi/4 if i%2 else -math.pi/4)+sh*3; o=L7[i]; on=out<.99; num[i]=(p[0],p[1],p[2]+zl+.35)
            if i==2: show(o,on and t<SN); place(op,p[0],p[1],p[2]+zl,a,.62*(1)+.0,on and t>=SN); t<SN and place(o,p[0],p[1],p[2]+zl,a,tilt,on)
            else: place(o,p[0],p[1],p[2]+zl,a,tilt,on)
    # the cutter wanders over the links while everybody thinks, then bites the third one
    ci=sm(t,cutq+.05,.6); co=sm(t,SN+.30,.5); vis=ci>0 and co<1; show(cu,vis); [show(c,vis) for g in(cu,*build.hv) for c in g.children if c.type=="MESH"]
    if vis:
        seq=[(cutq+.6,5),(cd-.15,3),(cd+.55,0),(cd+1.2,6),(third-.25,2)]; x=5.
        for t0,i in seq: v=sm(t,t0,.45); x=x*(1-v)+i*v
        wy=.42*math.sin((x-3)*PI*.72+.4); u=sm(t,SN-.42,.32)*(1-sm(t,SN+.12,.3)); A_=math.radians(112); tip=np.array([(x-3)*PI*.985,W0[1]+wy-R_*.72,0]); ap=(1-u)*.85+co*7+(1-ci)*6; d=np.array([math.cos(A_),math.sin(A_),0]); at=tip-d*(.62+ap)+np.array([0,0,.46+.5*(1-u)]); cu.location=tuple(at); cu.rotation_euler=(0,0,A_); bite=sm(t,SN-.10,.10); o_=.42*(1-bite)+.05*math.sin(t*9)*(1-u)*(1-bite); [setattr(g,"rotation_euler",(0,0,q*o_)) for g,q in zip(build.hv,(1,-1))]
    # 23 links, two of them opened
    c2=sm(t,two+.10,.6); on=t>two; S_=snake(23,PI*Kb); k=j=0
    for i in range(23):
        x,y,a=S_[i]; isop=i in(3,10); o=op23[j] if isop else L23[k]; j+=isop; k+=not isop; w=sm(t,two+.10+.03*i,.45); gl=sm(t,two+.75+.35*(i==10),.2) if isop else 0
        place(o,x,y-1.52-9*(1-w),.32+1.6*(1-w),a,(math.pi/4 if i%2 else -math.pi/4) if not isop else .5,on)
        num[f"c{i}"]=(x,y-1.52,.75)
    # owner and bell
    tk=[n1+.98,n2+.98,n3+.98,n4+.98,n5+.67,n6+.55,n7+.55]; b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7); f=fr[0]; tg=(0,-1.5,.3)
    if t>now: tg=(0,(-1.,2.4)[int(t%2.2<1.1)],.3)
    y=sum(hop(t,q-.03,.40,.35) for q in tk)+hop(t,seven+.1,.42,.4)+hop(t,stay+.5,.45,.6)+hop(t,stay+1.0,.45,.6); f.at=np.array([*f.p]); f.pose(t,None,f.see(tg),1.,y,b_); [show(c,True) for c in hat.children]
    dg=sum(math.exp(-7*(t-q))*math.sin(40*(t-q)) for q in tk+[seven+.1] if t>q); bell.rotation_euler=(.10*dg,.06*dg,0)
    camera((.3*math.sin(t*.25),-13.2,21.0),(0,.75,-.1),9.35-.30*sm(t,0,4)); [anchor(f"k{i}",num[i]) for i in range(7)]; [anchor(f"c{i}",num[f"c{i}"]) for i in range(23)]; [anchor(g,tuple(key_(t,K[g])+np.array([dx,0,.4]))) for g,dx in(("A",-1.85),("B",1.32),("C",3.0))]; anchor("hot",(0,5.05,.3))
if __name__=="__main__": build(); run(pose)
