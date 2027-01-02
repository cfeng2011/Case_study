"""All the gold in one box. Lengths in meters, drawn S(t) units per meter around the corner PV. A metric ton of gold is a cube of 37.3 cm."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from onebox import *
import party; party.RX=-.16
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
YAW,PIT=math.radians(-24),math.radians(11.5); PV=np.array([-3.35,-1.2,0.]); S0,S1=.95,4.25/22.6; T1,T2=.3728,3.728; BIG=22.6; RHO=19.32
def scl(t): return S0*(S1/S0)**sm(t,Q("all_")-.05,1.0)
def bar(m):
    V=[(x*(.5 if z else .62),y*(.5 if z else .68),z) for z in(0,1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; V=[(x*.9,y*.42,z*.32) for x,y,z in V]; o=mesh("bar",V,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,smooth=False); q=o.modifiers.new("b","BEVEL"); q.width=.03; q.segments=3; return o
def crown(m):
    n=10; L=[lathe("cr",[(.50,0),(.56,0),(.58,.10),(.58,.24),(.52,.24),(.50,.10)],m,48)]
    for i in range(n):
        a=i*math.tau/n; d=.30/n*math.tau*.30; p=[(.55*math.cos(a+k*math.pi/n*.86),.55*math.sin(a+k*math.pi/n*.86),z) for k,z in((-1,.22),(1,.22),(0,.72))]; c=np.mean(p,0)*np.array([.90,.90,1]); q=[tuple(np.array(v)*np.array([.90,.90,1])) for v in p]; L.append(mesh("sp",p+q,[(0,1,2),(5,4,3),(0,2,5,3),(2,1,4,5),(1,0,3,4)],m,smooth=False)); L.append(ball("pe",(.535*math.cos(a),.535*math.sin(a),.76),.065,mat("ruby","#E8324A",.15,coat=.9),16))
    return group("crown",L)
def car():
    """toy car, 3.6 m long along y, front towards -y, middle on the ground at 0"""
    b=mat("carb","#E8414F",.25,coat=.8,spec=.5); g=mat("carg","#16233F",.08,coat=.9,spec=.6); d=mat("card","#20242E",.7); c=mat("carc","#DCE3EE",.3,metal=.8); L=[box("cb",(0,0,.60),(1.62,3.60,.62),b,.16,6),box("cc",(0,.28,1.10),(1.34,1.90,.62),g,.18,6),box("cr",(0,.30,1.37),(1.26,1.50,.10),b,.05,4),box("bu",(0,-1.80,.44),(1.5,.12,.18),c,.05,4)]
    for x in(-1,1):
        L+=[ball("hl",(x*.56,-1.78,.68),.14,mat("hl","#FFF6D8",.2,emit=1.2),20,(1,.5,1))]
        for y in(-1.12,1.12): L+=[w:=ring("ty",.25,.095,d,32,12),h:=lathe("hub",[(0,-.07),(.18,-.07),(.20,0),(.18,.07),(0,.07)],c,24)]; [(setattr(o,"rotation_euler",(0,math.pi/2,0)),setattr(o,"location",(x*.80,y,.345))) for o in(w,h)]
    return group("car",L)
def house():
    """seven floors, 22 m"""
    w=mat("tw","#F3E6D2",.7); g=mat("tg","#3F6EA8",.2,coat=.6); h=22.; L=[box("b",(0,0,h/2),(9.,9.,h),w,.1),box("rf",(0,0,h+.25),(9.6,9.6,.5),mat("rf","#C8553D",.7),.08),box("dr",(0,-4.55,1.25),(1.5,.15,2.5),mat("dr","#7A4A2E",.6),.03)]
    for i in range(7):
        for j in(-1,0,1):
            z=h*(i+.52)/7
            if i or j: L.append(box("w",(2.7*j,-4.53,z),(1.5,.12,1.7),g))
            L.append(box("w",(-4.53,2.7*j,z),(.12,1.5,1.7),g))
    return group("house",L)
def build():
    global grid,heap,cube1,st1,st2,fra,cr,hs,fr
    meadow("#A9D3F5","#EBCF9E"); grid=grids(3,"#FFF4DC"); gold=mat("gold","#FFB42A",.22,metal=1.,coat=.3); [card([(-14+a,-4.2-4.0*i,.03),(16+a,-7.5-4.0*i,.03),(16+a,-9.4-4.0*i,.03),(-14+a,-6.1-4.0*i,.03)],"#FFF4DA",p) for i,(a,p) in enumerate(((0,3.2),(0,2.2),(0,1.6)))]; card([(-60,70,2),(110,70,2),(110,70,55),(-60,70,55)],"#FFE9B8",1.5); card([(-30,6,.05),(-6,40,.05),(-16,46,.05),(-40,12,.05)],"#FFE2A8",1.6)
    L=[]; c0=(-.35,1.0)
    for lv,(n,y) in enumerate(((4,3),(3,2),(2,1))):
        for i in range(n):
            for j in range(y): o=bar(gold); o.location=(c0[0]+(i-(n-1)/2)*1.16,c0[1]+(j-(y-1)/2)*.66,.33*lv); L.append(o)
    k=crown(gold); k.location=(c0[0],c0[1],.99); k.scale=(1.35,1.35,1.35); k.rotation_euler=(-.12,0,.2); rg=np.random.default_rng(2)
    for i in range(46):
        a=rg.uniform(-2.9,-.1); r=rg.uniform(1.25,2.0); o=lathe("coin",[(0,0),(.17,0),(.17,.035),(0,.035)],gold,24); o.location=(c0[0]+r*1.25*math.cos(a),c0[1]+r*.85*math.sin(a),.008+.036*(i%4)); L.append(o)
    heap=group("heap",L+[k]); cube1=box("t1",(0,0,0),(1,1,1),gold,.03,4); st1=stack("st1",10,box("t1c",(0,0,0),(.985,.985,.985),gold,.04,3)); st2=stack("st2",6,tiles("t2c",gold)); st1,st2=(st1,st1[0].children[0]),(st2,st2[0].children[0]); fra=[mesh("frame",*frame_v(1.,.01),mat("edge","#FFFFFF",.3,spec=.5,coat=.5,emit=.25)) for _ in(0,1)]
    cr=car(); hs=house(); fr=[Friend("blue",2.05,-2.75,.45,.45,lean=.2)]
def pose(t):
    s=scl(t); f=s/S0; a0=Q("ton")-.25; first=t<a0; g0=sm(t,a0,.22); heap.scale=(max(.001,1.2*(1-g0)),)*3; heap.location=(.1,-.25,0); hv=[q for o in heap.children for q in([o]+list(o.children))]; [show(q,g0<1) for q in hv]
    for i,o in enumerate(sorted(heap.children,key=lambda o: (round(o.get("z0",o.location[2]),2),o.name))):
        if "z0" not in o: o["z0"]=o.location[2]
        o.location[2]=o["z0"]+(party.drop(t,-.27+.95*i/max(1,len(heap.children)),4.2,.30) if t<2. else 0.)
    dr=max(0,1-(t-a0-.10)/.36)**2*6; on=t>a0+.05 and t<Q("thou")+.2; show(cube1,on); cube1.scale=(T1*s,)*3; cube1.location=(PV[0]+T1*s/2,PV[1]+T1*s/2,T1*s/2+dr)
    u=layers(t,Q("thou")+.02,10,.082); v1=t>Q("thou") and t<Q("all_")+1.1; show(st1[1],v1); st1[1].scale=(T1*s,)*3; v1 and drop(st1[0],T1*s,PV,u)
    u=layers(t,Q("all_")+.42,6,.15,.16); v2=t>Q("all_")+.1; show(st2[1],v2); c=BIG/6*s; st2[1].scale=(c*.995,)*3; v2 and drop(st2[0],c,PV,u,t>Q("all_")+1.1)
    for o,sz,on in((fra[0],4.25 if first else T2*s,first or t>Q("thou")-.05),(fra[1],BIG*s,t>Q("all_")+.05)): on=on and .3<sz<9; show(o,on); on and (move(o,frame_v(sz,.022)[0]),setattr(o,"location",tuple(PV)))
    lay(grid,(s,10*s,100*s),PV)
    w=sm(t,a0+.10,.3); cr.location=(PV[0]+4.2*s,PV[1]-2.55*s,(1-w)**2*5); cr.scale=(s,s,s); [show(q,w>0) for q in cr.children]
    h=sm(t,Q("all_")+1.05,.35)*(1.1-.1*sm(t,Q("all_")+1.3,.2)); hs.location=(PV[0]+30.6*s,PV[1]+5.*s,0); hs.scale=(max(.001,h*s),)*3; [show(q,h>0) for q in hs.children]
    M=around(PV,f)
    for i,q in enumerate(fr):
        p=(PV[0]+q.p[0]*S0,PV[1]+q.p[1]*S0,q.r*(1+0)+sum(hop(t,b+.1*i,.4,.5) for b in(Q("car_")+.3,Q("just")+.2,Q("just")+.65))); q.pose(0.,p,(-.9,-.7) if i==0 and a0<t<Q("thou") else (-.8,.3) if t>=Q("thou") else (-.3,.1),1.,0.,(),1. if any(abs(t-b-.6*i)<.07 for b in(1.5,4.6,8.1,11.3,15.2,18.4)) else 0.,on=f>.12)
        for o in [q.h,q.m]+[e for g in q.eyes for e in g[:3]]: o.matrix_basis=M@o.matrix_basis
    anchor("c1",(PV[0]+T1*s/2,PV[1],T1*s)); anchor("car",(PV[0]+4.2*s,PV[1]-2.55*s,1.45*s)); anchor("hs",(PV[0]+30.6*s,PV[1]+5*s,22.6*s)); anchor("bx",(PV[0]+BIG*s/2,PV[1],BIG*s)); e=np.array([math.sin(YAW)*math.cos(PIT),-math.cos(YAW)*math.cos(PIT),math.sin(PIT)]); cc=np.array([.05,0,2.15]); camera(tuple(cc+e*23),tuple(cc),8.3)
if __name__=="__main__": build(); run(pose)
