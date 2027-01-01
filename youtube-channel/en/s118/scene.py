"""Five friends, from hard as steel to soft as slime, fall on a plate with a hole. The shapes come from soft.cpp."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from softy import *
import party; party.RX=-.16
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R,H,ZP,TH,RE=.95,.66,2.75,.20,.095; Z0=ZP+1.72; LEV=(("blue",3000),("purple",250),("orange",80),("pink",70),("green",11)); YAW,PIT=math.radians(0),math.radians(9); EY=np.array([math.sin(YAW)*math.cos(PIT),-math.cos(YAW)*math.cos(PIT),math.sin(PIT)])
def times():
    a=[.25,Q("b0")+.62,Q("c0")+.30,Q("d0")+.55,Q("e0")+.55]; return a,[Q("b0")-.05,Q("c0")-.05,Q("d0")-.05,Q("e0")-.05,1e9]
def build():
    global so,SIM,T0,T1,fr
    room(wall=7.2); box("wall",(0,7.4,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2300,900); area("low",(0,-10,2.2),(0,0,2.0),5,330,"#FFF3E2"); board(13.5,10.5); bl=mat("plate","#F4F7FF",.28,coat=.6,spec=.5); rb=mat("prim","#3D8BFF",.35,coat=.5)
    a=np.linspace(-math.pi/2,-3*math.pi/2,18); P=[(1.95,ZP-TH),(1.95,ZP),(H+RE,ZP)]+[(H+RE+RE*math.cos(q),ZP-TH/2-(TH/2-RE)*(-1 if math.sin(q)>0 else 1)+RE*math.sin(q)) for q in -a]+[(H+RE,ZP-TH)]; lathe("plate",P,bl,96); ring("rim",1.95,.115,rb,96,16).location.z=ZP-TH/2; ring("hrim",H+RE*.95,.035,rb,72,10).location.z=ZP+.004
    for q in(.62,2.52,3.76,5.66): x,y=1.72*math.cos(q),1.72*math.sin(q); mesh("leg",*tube([(x,y,ZP-TH),(x*1.10,y*1.10,0)],.085,14),rb); lathe("foot",[(0,0),(.17,0),(.17,.06),(.09,.12),(0,.12)],rb,24).location=(x*1.10,y*1.10,0)
    SIM=[SO.simulate(R=R,k=k,hole=H,zp=ZP,th=TH,re=RE,z0=Z0,x0=.015,y0=-.02,T=4.6,ed=(4 if i<4 else 7)) for i,(n,k) in enumerate(LEV)]; so=[Softy(n,R) for n,_ in LEV]; T0,T1=times(); fr=[Friend("yellow",-2.42,-.9,.62,.62,lean=.25),Friend("mint",2.42,-.9,.62,.62,lean=-.25)]
    for (n,k),A in zip(LEV,SIM): print(n,k,"through at",next((round(i/30,2) for i in range(len(A)) if A[i,:,2].max()<ZP-TH),None))
def skin(i,u):
    A=SIM[i]; f=min(len(A)-1.001,max(0,u*30)); k=int(f); return A[k]*(1-(f-k))+A[k+1]*(f-k)
def pose(t):
    act=sum(t>=x for x in T1[:4]); end=Q("total",26.); rep=Q("hole_")-.25
    for i,s in enumerate(so):
        if i!=act and not(t>rep and i==3) or (t>rep and i!=3): s.pose(None,on=False); continue
        u=t-T0[i]; 
        if t>rep: u=float(np.interp(t,[rep,rep+.35,Q("shape"),Q("vol"),end],[1.3,1.35,2.15,2.85,4.3]))
        X=skin(i,max(0,u)); cz=float(X[:,2].mean()); thr=X[:,2].max()<ZP-TH; stuck=u>1.1 and not thr; X=X+np.array([0,0,.05*math.sin(t*5)*(u<0)]); s.pose(X,(0,-.9) if u<.5 else (.55*math.sin(t*2.2),.15) if stuck else (0,.3),.6 if u<0 else -.2 if u<.45 else (-.7 if i in(0,1) else -.4) if stuck else 1.,1. if (.42<u<.60) or any(abs(t-b)<.07 for b in(1.9,5.5,9.4,13.9,18.1,22.2)) else 0.,plate=ZP); C=(0,0,cz); anchor("top",(0,0,float(X[:,2].max()))); anchor("mid",(0,-R,cz)); anchor("low",(0,0,float(X[:,2].min()))); anchor("hl",(-H,-.02,ZP));  anchor("hr",(H,0,ZP)); anchor("wl",(-float(abs(X[:,0]).max()),0,cz)); anchor("wr",(float(abs(X[:,0]).max()),0,cz))
    hit=[T0[i]+.45 for i in range(5)]
    for j,q in enumerate(fr): q.pose(t,None,q.see(C),1. if act>=3 or t<1 else .2,sum(hop(t,b+k+.06*j,.40,.42) for b in(T0[3]+2.5,T0[4]+1.3) for k in(0,.45)),[b+.5*j for b in(1.4,4.9,8.2,11.9,15.6,19.2,22.8)],turn=(.45,-.45)[j])
    c=np.array([0.,0.,2.42]); z=sm(t,rep,.8); c=c*(1-z)+np.array([0,0,2.35])*z; camera(tuple(c+EY*26+np.array([.25*math.sin(t*.25),0,0])),tuple(c),(6.85-.25*sm(t,0,4))*(1-z)+5.5*z)
if __name__=="__main__": build(); run(pose)
