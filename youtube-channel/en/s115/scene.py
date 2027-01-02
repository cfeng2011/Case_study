"""Three identical curved slides, three different starting heights, one finish time. The motion comes from slides.py and plan.py."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.50
from slidepark import *
from plan import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
N_=("mint","yellow","pink"); YAW,PIT=math.radians(31),math.radians(33); EY=np.array([math.sin(YAW)*math.cos(PIT),-math.cos(YAW)*math.cos(PIT),math.sin(PIT)])
def build():
    global ln,fr,tl,P,fl
    room(wall=8.6); box("wall",(0,8.8,17.6),(60,.4,14),mat("wall"),0,uvs=.14); lights(2500,950); board(15.5,11.5); P=plan(B_); ln=[Lane(n,r.w,y) for n,r,y in zip(N_,P["R"],(LN,0,-LN))]; top=ZC+H-.16; tower(-LN-HW,LN+HW,top); cushion(XL+W+RUN,-LN-HW,LN+HW); fl=flags(N_,(LN,0,-LN),top)
    fr=[Friend(n,0,l.y,1.,RR,lean=0.) for n,l in zip(N_,ln)]; tl=TrafficLight((1.1,2.35,0),EY); print("finish",[round(P["F1"].when(r.tf),2) for r in P["R"]],"slow",[round(P["F2"].when(r.tf),2) for r in P["R"]],"third",[round(P["F3"].when(r.tf),2) for r in P["R3"]])
def pose(t):
    bl=(1.6,4.9,8.0,12.7,15.9,19.3,22.7,26.); g1,g2,g3=P["g1"],P["g2"],P["g3"]; vm=max(r.vm for r in P["R"]); end=Q("total",29.); ph=g1+P["T"]
    for i,(f,l) in enumerate(zip(fr,ln)):
        q,v=way(P,i,t); l.w=(P["R"] if t<g3-.72 else P["R3"])[i].w; still=ph<t<ph+PHOTO-.15; mv=v/vm; u_=(Q("one_"),Q("mid"),Q("low"))[i]; up=(drop(t,-.16+.20*i,3.2,.30) if t<2. else .32*hop(t,u_,.36,1.))+sum(.5*hop(t,ph+PHOTO+.55+.08*i+k,.38,1.) for k in(0,.42))+.45*hop(t,P["F3"].when(P["R3"][i].te)+.25,.38,1.); m=1. if t<Q("who") or v>.02 or t>ph else .25
        c,a=ride(f,t if not still else ph,l,q,v,vm,(0.,-.35) if still else (.95,-.55) if v>.02 else (.55,-.25) if q<4 else (-.5,.1),m,[b+.4*i for b in bl if not still],turn=YAW*.6 if not still else YAW,up=up); r=P["R"][i].w; l2=l.w; l.w=r; gt=g1 if t<g2-.3 else g2; l.doors(sm(t,gt-.02,.07) if t<g2-.62 or g2-.08<t<g3-.72 else 1. if t>g3-.72 else 1-sm(t,g2-.25,.15)); l.w=l2
        x,z,s=l.w.at(q); e_=np.array([math.cos(s),0,-math.sin(s)]); anchor(f"m{i}",tuple(c)); anchor(f"t{i}",(c[0],c[1],c[2]+RR+.78)); anchor(f"v{i}",tuple(c+e_*(RR+.12))); anchor(f"w{i}",tuple(c+e_*(RR+.12+1.75*mv)))
    rd,st=Q("ready"),Q("set_"); tl.pose((None if t<rd-.05 else 0 if t<st else 1 if t<g1 else 2) if t<g2-.6 else 0 if t<g2 or g3-.72<t<g3 else 2); wave(fl,t); c=np.array([-.12,.0,1.95]); camera(tuple(c+EY*24+np.array([.3*math.sin(t*.2),0,0])),tuple(c),8.35-.25*sm(t,0,4))
if __name__=="__main__": build(); import b3; b3.run(pose)
