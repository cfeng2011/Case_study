"""Straight, steep, curved: three friends ride down. The motion comes from slides.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.50
from slidepark import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
KIND=(("mint","straight"),("yellow","curve"),("pink","steep")); YAW,PIT=math.radians(31),math.radians(33); EY=np.array([math.sin(YAW)*math.cos(PIT),-math.cos(YAW)*math.cos(PIT),math.sin(PIT)])
def plan():
    """both runs: pull, first run, the slow second one"""
    g1=Q("gate"); T=Q("wins")+.05-g1; ways=[Way(k) for _,k in KIND]; g=(ways[1].tf/T)**2; R=[Ride(w,g,RR) for w in ways]; g2=Q("slow")-.25; F=Film([(g2,0.),(Q("steep2"),.34*T),(Q("curve2"),.74*T),(Q("mix")+.35,1.0*T),(Q("nos")+.15,1.20*T)]); return g1,g2,ways,R,F
def build():
    global ln,fr,tl,G1,G2,RD,FI,fl
    room(wall=8.6); box("wall",(0,8.8,17.6),(60,.4,14),mat("wall"),0,uvs=.14); lights(2500,950); board(15.5,11.5); G1,G2,ways,RD,FI=plan(); ln=[Lane(n,w,y) for (n,_),w,y in zip(KIND,ways,(LN,0,-LN))]; top=ZC+H-.16; tower(-LN-HW,LN+HW,top); cushion(XL+W+RUN,-LN-HW,LN+HW); fl=flags([n for n,_ in KIND],(LN,0,-LN),top)
    fr=[Friend(n,0,l.y,1.,RR,lean=0.) for (n,_),l in zip(KIND,ln)]; tl=TrafficLight((1.1,2.35,0),EY); print("finish: ",[round(G1+r.tf,2) for r in RD],"slow:",[round(FI.when(r.tf),2) for r in RD])
def run_at(i,t):
    a,b=G2-.70,G2-.12; r=RD[i]
    if t<a: return r(t-G1)
    if t<b: u=(t-a)/(b-a); u=u*u*(3-2*u); q=r(a-G1)[0]; return q+(r.w.q0-q)*u,0.
    return r(FI(t))
def pose(t):
    end=Q("total",27.); w1=G1+RD[1].tf; bl=(1.6,4.9,8.0,11.9,15.4,19.3,22.7,26.); vm=RD[1].vm
    for i,(f,l) in enumerate(zip(fr,ln)):
        q,v=run_at(i,t); tf=G1+RD[i].tf; t2=FI.when(RD[i].tf); mv=v/vm; u=(t+.25-.12*i)/.34; up=(drop(t,-.16+.20*i,3.2,.30) if t<2. else 0.)+(.55*hop(t,w1+.55,.40,1.)+.55*hop(t,w1+1.0,.40,1.) if i==1 else 0)+(.5*hop(t,t2+.75+.02*i,.4,1.) if i==1 else 0); m=1. if t<Q("who") or v>.02 or i==1 else .25
        c,a=ride(f,t,l,q,v,vm,(.95,-.55) if v>.02 else (.55,-.25) if q<1 else (-.7,.25) if i==1 else (-.5,.1),m,[b+.4*i for b in bl],turn=YAW*.6,up=up); gt=G1 if t<G2-.3 else G2; l.doors(sm(t,gt-.02,.07) if t<G2-.7 or t>G2-.1 else 1-sm(t,G2-.30,.15)); x,z,s=l.w.at(q); e_=np.array([math.cos(s),0,-math.sin(s)]); anchor(f"m{i}",tuple(c)); anchor(f"t{i}",(c[0],c[1],c[2]+RR+.78)); anchor(f"v{i}",tuple(c+e_*(RR+.12))); anchor(f"w{i}",tuple(c+e_*(RR+.12+1.75*mv)))
    rd,st=Q("ready"),Q("set_"); tl.pose((None if t<rd-.05 else 0 if t<st else 1 if t<G1 else 2) if t<G2-.6 else 0 if t<G2 else 2); wave(fl,t)
    for i,(k,q) in enumerate((("straight",.50),("curve",.44),("steep",.60))): w=ln[i].w; x,z,a=w.at(q*w.qf); anchor("k%d"%i,(x+XL-math.sin(a)*RR,ln[i].y-.3,z+ZC-math.cos(a)*RR))
    c=np.array([-.12,.0,1.95]); camera(tuple(c+EY*24+np.array([.3*math.sin(t*.2),0,0])),tuple(c),8.35-.25*sm(t,0,4))
if __name__=="__main__": build(); import b3; b3.run(pose)
