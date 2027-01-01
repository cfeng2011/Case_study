"""Two marbles, a level track and one with a dip. The rolling comes from track.py; the second run is the same one in slow motion."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from party import *
import party; party.RX=-.50
from track import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
R0,XO,LY,HW=.36,3.75,(-.66,.66),.52; YAW,PIT=math.radians(47),math.radians(34); EY=np.array([math.sin(YAW)*math.cos(PIT),-math.cos(YAW)*math.cos(PIT),math.sin(PIT)])
def strip(T,y0,y1,x0,x1,m,dz=0.,th=0.,n=150):
    q0,q1=(float(np.interp(v,T.x,T.q)) for v in(x0,x1)); L=[T.at(q) for q in np.linspace(q0,q1,n)]; up=[(x-XO+math.sin(a)*dz,z+math.cos(a)*dz) for x,z,a in L]; V=[(x,y,z) for x,z in up for y in(y0,y1)]; F=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]; k=2*n
    if th: V+=[(x-math.sin(a)*th,y,z-math.cos(a)*th) for (x,z),(_,_,a) in zip(up,L) for y in(y0,y1)]; F+=[(k+2*i+1,k+2*i+3,k+2*i+2,k+2*i) for i in range(n-1)]+[(2*i,k+2*i,k+2*i+2,2*i+2) for i in range(n-1)]+[(2*i+1,2*i+3,k+2*i+3,k+2*i+1) for i in range(n-1)]+[(0,1,k+1,k),(k-2,2*k-2,2*k-1,k-1)]
    return mesh("strip",V,F,m,smooth=False)
def build():
    global TR,mb,r1,rp,ch,tl,fr,G1,G2
    room(wall=9.5); box("wall",(0,9.7,17.6),(70,.4,14),mat("wall"),0,uvs=.14); lights(2400,900); board(17.,13.5); TR=[Track(True),Track(False)]; cols=("#FFC93C","#57A6FF"); wd=mat("wood2",tex="oak",rough=.55)
    for i,T in enumerate(TR):
        y=LY[i]; strip(T,y-HW,y+HW,X0,XE+.02,mat(f"trk{i}",cols[i],.45,coat=.3),0,.13); strip(T,y-HW+.10,y+HW-.10,X0,XE+.02,mat(f"trl{i}",("#FFEFC2","#D8E9FF")[i],.6),.005)
        for d in(-1,1): P_=[T.at(q) for q in np.linspace(T.s0,T.se,170)]; mesh("rail",*tube([(x-XO+math.sin(a)*.03,y+d*(HW-.03),z+math.cos(a)*.03) for x,z,a in P_],.05,8),mat(f"trk{i}"))
        strip(T,y-HW+.1,y+HW-.1,-.03,.03,mat("sl","#FFFFFF",.5,emit=.2),.010,n=3)
        for a in range(3):
            for b in range(4): w=(2*HW-.2)/4; strip(T,y-HW+.1+b*w,y-HW+.1+(b+1)*w,XF+.15*a,XF+.15*(a+1),mat("ckb","#10182E",.6) if (a+b)%2 else mat("ckw","#FFFFFF",.6,emit=.15),.010,n=3)
        for x in((-.5,1.3,XF+.6) if i==0 else (-.5,1.3,3.2,5.1,7.0,XF+.6)):
            z=float(height(x,i==0)); [box("leg",(x-XO,y+d*(HW-.12),(z-.12)/2),(.14,.14,z-.12),wd,.03,2) for d in(-1,1)]
    z=float(height(XE,False)); box("cush",(XE-XO+.24,0,z+.10),(.48,2.5,.40),mat("cush","#7C5CFF",.8,sheen=.3),.15,5); mb=[beachball("mb0",R0,"#FFFFFF","#F2404F","#FFC93C"),beachball("mb1",R0,"#FFFFFF","#2F6BFF","#FFC93C")]; ch=[box("ck",(0,0,0),(.08,.40,.10),mat("chock","#E5122B",.5),.02,2) for _ in range(2)]
    tl=TrafficLight((-.35-XO,1.75,float(height(0,False))),EY); fr=[]
    for i,(n,x,h) in enumerate((("mint",-.9,1.05),("yellow",1.0,.72),("pink",2.9,.40))): box("st",(x,3.05,h/2),(1.55,1.35,h),mat(f"std{i}",("#F2404F","#3D8BFF","#F2404F")[i],.6),.08,3); fr.append(Friend(n,x,3.05,h+.60,.62,lean=-.05))
    G1,G2=Q("gate"),Q("why")+.10; r1=[Roll(T,pull(TR[0],Q("wins")+.10-G1,R0),R0) for T in TR]; rp=Replay(G2,Q("rolls")+.15,Q("ahead")+.25,r1[0].tf); print("finish: dip %.2f, level %.2f | slow: %.2f %.2f"%(G1+r1[0].tf,G1+r1[1].tf,rp.when(r1[0].tf),rp.when(r1[1].tf)))
def run_at(i,t):
    """way and speed of marble i at the film time t; before the second run everything rewinds"""
    a,b=G2-.62,G2-.05
    if t<a: return r1[i](t-G1)
    if t<b: u=(t-a)/(b-a); u=u*u*(3-2*u); return r1[i](min(r1[i].te,a-G1)*(1-u))
    return r1[i](rp(t))
def pose(t):
    end=Q("total",27.); P_=[]
    for i,o in enumerate(mb):
        q,v=run_at(i,t); x,z,a=TR[i].at(q); u=(t+.22-.30*i)/.34; g=0 if u<=0 else 1 if u>=1 else 1-(1-u)**3*math.cos(u*7); up=.35*hop(t,Q("marbles",.5)+.22*i,.3,1.); p=np.array([x-XO+math.sin(a)*(R0*g+up),LY[i],z+math.cos(a)*(R0*g+up)]); o.location=p; o.rotation_euler=(0,q/R0+.5,0); o.scale=(max(.01,g),)*3; show(o,g>.02); P_.append(p); e_=np.array([math.cos(a),0,-math.sin(a)]); vm=r1[0].V.max(); anchor(f"m{i}",tuple(p)); anchor(f"t{i}",(p[0],p[1],p[2]+R0+.10)); anchor(f"v{i}",tuple(p+e_*(R0+.10))); anchor(f"w{i}",tuple(p+e_*(R0+.10+1.9*v/vm)))
        gt=G1 if t<G2-.3 else G2; d=sm(t,gt-.02,.07); on=t<G1+.1 or G2-.12<t<G2+.1; c=ch[i]; x,z,a=TR[i].at(math.sqrt(2*R0*.10)+.05); c.location=(x-XO+math.sin(a)*(.05-.18*d),LY[i],z+math.cos(a)*(.05-.18*d)); c.rotation_euler=(0,a,0); show(c,on)
    rd,st=Q("ready"),Q("set_"); tl.pose((None if t<rd-.05 else 0 if t<st else 1 if t<G1 else 2) if t<G2-.6 else 0 if t<G2 else 2); lead=P_[0]; tf=G1+r1[0].tf; t2=rp.when(r1[0].tf); bl=(1.4,5.0,8.2,12.3,15.9,19.7,23.1,26.)
    for i,q in enumerate(fr): d=lead-q.at; q.pose(t,None,(float(np.clip(d@np.array([math.cos(YAW),math.sin(YAW),0])*.45,-1,1)),float(np.clip(d[2]*.3-.45,-1,1))),1. if t>tf or t<Q("which") or t>G1 else .2,hop(t,tf+.05+.1*i,.42,.5)+hop(t,tf+.60+.1*i,.42,.4)+hop(t,t2+.1+.1*i,.42,.5),[b+.5*i for b in bl],turn=YAW)
    pan=sm(t,G1+1.0,tf-G1-.9)*(1-sm(t,G2-.62,.55))+sm(t,G2+2.2,t2-G2-2.2); c=np.array([.72,.02,.92])+np.array([1.25,.10,-.14])*pan; camera(tuple(c+EY*24+np.array([.25*math.sin(t*.2),0,0])),tuple(c),9.75-.30*sm(t,0,4)-.95*pan)
if __name__=="__main__": build(); import b3; b3.run(pose)
