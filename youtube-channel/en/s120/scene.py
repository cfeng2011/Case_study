"""Ten friends on strings of different lengths, let go together. pend.py knows the angles."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.15
import pend as P
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
H,L0,R,Y0,DY=7.1,5.25,.50,-3.6,.80; PIT=math.radians(27); TR=1.0; NAMES="red orange yellow green mint blue purple pink red orange".split()
def ends(): return [np.array([math.sin(-P.TH0)*P.length(k,L0),Y0+DY*k,H-math.cos(P.TH0)*P.length(k,L0)]) for k in range(P.NK)]
def build():
    global fr,st,rail
    room(wall=8.4); box("wall",(0,8.6,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2100,900); area("low",(0,-12,5.),(0,0,3.),7,420,"#FFF3E2"); box("stage",(0,.3,-.25),(9.6,13.2,.5),mat("stage","#18264E",.20,coat=.6),.18,5); wd=mat("wal",rough=.4,tex="walnut",rep=(.5,1.),coat=.4)
    ye=Y0+DY*(P.NK-1); box("beam",(0,(Y0-.4+ye+1.2)/2,H+.10),(.20,ye+1.2-Y0+.4,.20),wd,.05,4); box("post",(0,ye+1.1,H/2),(.42,.42,H+.3),wd,.08,4); sm_=mat("str","#F4F7FF",.5)
    fr=[]; st=[]
    for k,n in enumerate(NAMES):
        f=Friend(n,0,Y0+DY*k,1.,R,lean=0.); fr.append(f); g=mesh("string",*tube([(0,0,0),(0,.75*f.k,-(P.length(k,L0)-2.42*f.k))],.020,8),sm_); g.location=(0,Y0+DY*k,H); st.append(g); ball("knot",(0,Y0+DY*k,H),.055,mat("brass","#D9A441",.3,metal=.9),12)
    u=np.array([-math.cos(P.TH0),0,math.sin(P.TH0)]); E=ends(); A=[e+u*(R+.07) for e in E]; A=[A[0]*2-A[1]]+A+[A[-1]*2-A[-2]]; rail=mesh("rail",*tube([tuple(a) for a in A],.09,14),mat("prim","#FFFFFF",.35,coat=.5))
def pose(t):
    u=t-TR; end=Q("total",22.); a_=[P.angle(k,u) for k in range(P.NK)]; b_=[P.angle(k,u+.02) for k in range(P.NK)]; hold=u<0 or u>P.T
    for k,(f,s,a,b) in enumerate(zip(fr,st,a_,b_)):
        L=P.length(k,L0); c=(L*math.sin(a),Y0+DY*k,H-L*math.cos(a)); v=0. if hold else (b-a)/.02; f.pose(0.,c,(max(-1,min(1,.28*v)) if not hold else .2,-.1),1.,0.,(),1. if any(abs(t-q-.13*k)<.07 for q in(3.1,7.9,13.2,17.4)) else 0.); C=Vector(f.h.location); M=Matrix.Translation(C)@Matrix.Rotation(-a,4,"Y")@Matrix.Translation(-C)
        anchor(f"n{k}",tuple(C)); 
        for o in [f.h,f.m]+[q for e in f.eyes for q in e[:3]]: o.matrix_basis=M@o.matrix_basis
        for g in f.h.children:
            if g.name.startswith("capg"): g.rotation_euler=(-.20,0,0); g.location=(0,0,.20*f.k)
        s.rotation_euler=(0,-a,0)
    o=ease(u+.10,.42)-ease(u-P.T+.62,.5); rail.location=(-5.5*o,0,1.2*o); anchor("c0",(0,Y0,H-L0)); anchor("cl",(0,Y0+DY*(P.NK-1),H-P.length(P.NK-1,L0)))
    w=2*math.pi*t/end; yaw=math.radians(5)*math.sin(w); e=np.array([math.sin(yaw)*math.cos(PIT),-math.cos(yaw)*math.cos(PIT),math.sin(PIT)]); c=np.array([0.,0.,3.17]); camera(tuple(c+e*40),tuple(c),7.3)
def ease(x,d): x=max(0.,min(1.,x/d)); return x*x*(3-2*x)
if __name__=="__main__": build(); run(pose)
