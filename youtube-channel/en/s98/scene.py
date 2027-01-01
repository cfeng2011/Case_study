"""A square table on bumpy grass: it rocks on two legs; turned by the right angle (found as the zero of h1+h3-h2-h4) all four stand."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.16
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
LEG=1.42; RAD=LEG*math.sqrt(2); HT=2.15; A0=.16
def hgt(x,y):
    r=math.hypot(x,y); f=math.atan2(y,x); s=A0*math.cos(2*(f-math.radians(55)))*min(1,r/RAD)**2*math.exp(-max(0,r-RAD-.3)**2/3.); return s+.035*math.sin(1.9*x+.5)*math.cos(1.6*y-.3)+.02*math.sin(3.7*x-1.1*y)
feet=lambda th:[(RAD*math.cos(th+math.pi/4+i*math.pi/2),RAD*math.sin(th+math.pi/4+i*math.pi/2)) for i in range(4)]
def odd(th): h=[hgt(*p) for p in feet(th)]; return h[0]+h[2]-h[1]-h[3]
def solve():
    a=0.; fa=odd(a); g=np.linspace(0,math.pi/2,181); 
    for b in g[1:]:
        if odd(b)*fa<=0:
            lo,hi=b-g[1],b
            for _ in range(50): m=(lo+hi)/2; lo,hi=(m,hi) if odd(m)*fa>0 else (lo,m)
            return lo
TH=solve()
def stand(th,w):
    """heights of the four feet; w -1..1 rocks between the two ways to stand on three legs"""
    h=[hgt(*p) for p in feet(th)]; d=h[0]+h[2]-h[1]-h[3]; u=(w+1)/2
    if d>=0: return [h[0],h[1]+d*u,h[2],h[3]+d*(1-u)],h
    return [h[0]-d*u,h[1],h[2]-d*(1-u),h[3]],h
def frame(th,w):
    z,h=stand(th,w); P_=feet(th); M=np.array([(x,y,1) for x,y in P_]); a,b,c=np.linalg.lstsq(M,np.array(z),rcond=None)[0]; n=Vector((-a,-b,1)).normalized(); R_=Vector((0,0,1)).rotation_difference(n).to_matrix()@Matrix.Rotation(th,3,"Z"); T=R_.to_4x4(); T.translation=(0,0,c); return T,z,h
def build():
    global tb,juice,fr,arc,dots,legm
    garden(hgt); top=mat("top",rough=.45,tex="oak",spec=.5); dark=mat("lg","#FFFFFF",.5,tex="walnut",rep=(1,1)); legm=[]; o=[box("tt",(0,0,HT+.10),(3.5,3.5,.20),top,.05,3,uvs=.3),box("ap",(0,0,HT-.13),(2.9,2.9,.26),dark,.03)]
    for i in range(4): a=math.pi/4+i*math.pi/2; x,y=RAD*math.cos(a),RAD*math.sin(a); l=lathe("leg",[(0,0),(.11,0),(.15,.10),(.17,HT),(0,HT)],dark,18); l.location=(x,y,0); f=lathe("foot",[(0,-.01),(.145,-.01),(.15,.16),(0,.16)],mat("foot%d"%(i%2),("#F2404F","#2F7BFF")[i%2],.4,emit=.25),18); f.location=(x,y,0); o+=[l,f]
    cloth=mesh("cloth",*(lambda n,w:(np.array([(-w+2*w*i/n,-w+2*w*j/n,HT+.215) for i in range(n+1) for j in range(n+1)]),[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n)]))(10,1.15),[mat("cw","#FFFFFF",.9),mat("cr","#F2545B",.9)],mi=[(i+j)%2 for i in range(10) for j in range(10)],smooth=False); o.append(cloth)
    gl=mat("glas","#DDF3FF",.05,alpha=.16,spec=.9); gx,gy=.45,-.35; o.append(lathe("gl",[(.30,0),(.34,.9),(.30,.9),(.27,.05),(0,.05)],gl,36)); o[-1].location=(gx,gy,HT+.22); juice=lathe("ju",[(0,.05),(.275,.05),(.305,.62),(0,.62)],mat("juice","#FF8A00",.15,spec=.6,emit=.35),36); juice.location=(gx,gy,HT+.22); o.append(juice); st=mesh("straw",*tube([(0,0,.1),(.22,.05,1.25)],.04,8),mat("straw","#F2404F",.5)); st.location=(gx,gy,HT+.22); o.append(st)
    pl_=lathe("plt",[(0,0),(.45,0),(.62,.07),(.60,.10),(.42,.04),(0,.04)],mat("chin","#FFFFFF",.25,coat=.5),40); pl_.location=(-.5,.25,HT+.22); o.append(pl_); ck=mat("cook","#C98745",.8); ch=mat("chip","#4A2616",.5)
    for i,(x,y,z) in enumerate(((-.66,.16,.05),(-.34,.18,.05),(-.50,.42,.05),(-.5,.26,.14))): k=lathe("ck",[(0,0),(.22,0),(.24,.05),(.18,.09),(0,.10)],ck,22); k.location=(x,y,HT+.22+z); o.append(k); o+=[ball("cc",(x+.13*math.cos(b+i),y+.13*math.sin(b+i),HT+.31+z),.032,ch,8) for b in(0,1.5,2.8,4.4)]
    tb=group("table",o); fr=[Friend("yellow",-3.05,3.3,hgt(-3.05,3.3)+.95,1.10,lean=-.28),Friend("mint",-.25,6.6,hgt(-.25,6.6)+1.15,1.22),Friend("pink",3.05,3.3,hgt(3.05,3.3)+.95,1.10)]
    g=mat("glow","#FFE14A",emit=6.); arc=mesh("arc",*tube(np.zeros((80,3))+np.linspace(0,1,80)[:,None],.045,8),g); dots=[ball("ok",(0,0,0),.20,mat("ok","#47E38A",emit=3.),20,(1,1,.25)) for _ in range(4)]
def turnang(t):
    turn,some,why,first,quarter,between=[Q(k) for k in("turn","some","why","first","quarter","between")]
    a=TH*sm(t,turn+.15,2.0); 
    if t>why-.3: a=TH*(1-sm(t,why-.1,1.1)); a=lerp(a,math.pi/2,sm(t,quarter-.3,1.5)) if t>quarter-.3 else a; a=lerp(math.pi/2,TH,sm(t,between+.1,1.6)) if t>between+.1 else a
    return a
def pose(t):
    wob,fix,turn,some,always,why,first,quarter,between=[Q(k) for k in("wob","fix","turn","some","always","why","first","quarter","between")]; end=Q("total",30.); th=turnang(t); d=abs(odd(th)); amp=(1-sm(t,turn+.1,.3))+(sm(t,why+.9,.3)*(1-sm(t,between+.1,.3)) if t>why else 0)
    w=math.sin((t-.1)*math.tau/1.30); w=max(-1,min(1,1.9*w))*min(1,amp); T,z,h=frame(th,w if amp>0 else 0.); tb.matrix_world=T; T2,_,_=frame(th,(max(-1,min(1,1.9*math.sin((t-.22)*math.tau/1.30)))*min(1,amp)) if amp>0 else 0.); 
    ok=sm(t,turn+2.15,.15)*(1-sm(t,why-.25,.2)) if t<why else sm(t,between+1.7,.15)
    for i,o in enumerate(dots): x,y=feet(th)[i]; show(o,ok>.02); o.location=(x,y,hgt(x,y)+.02); s=1.1+.9*ok*(1+.10*math.sin(t*7)); o.scale=(s,s,1)
    q=sm(t,some+.2,1.0)*(1-sm(t,why-.3,.25)) if t<why else 0; show(arc,q>.02)
    if q>.02: a=math.pi/4-math.pi/2+np.linspace(0,math.pi/2*q,80)-0*math.pi; R_=RAD+.45; move(arc,tube(np.array([(R_*math.cos(b),R_*math.sin(b),hgt(R_*math.cos(b),R_*math.sin(b))+.07) for b in a]),.05,8)[0])
    b_=(1.3,3.9,7.0,10.6,13.8,17.1,20.6,24.3)
    for i,f in enumerate(fr): jy=hop(t,turn+2.25+.12*i,.42,.6); f.pose(t,None,f.see((0,0,1.6)),1. if t>turn else .15,jy,[b+.4*i for b in b_],turn=(.12,0,-.12)[i])
    camera((.5*math.sin(t*.2),-15.2,7.4),(0,.2,1.95),7.05-.25*sm(t,0,4)); F_=feet(th)
    for i in range(4): anchor("f%d"%i,(F_[i][0],F_[i][1],(z[i]+h[i])/2+.05))
    anchor("gap",(F_[1][0],F_[1][1],h[1]))
if __name__=="__main__": print("turn",round(math.degrees(TH),1),"degrees; gap before",round(odd(0),3)); build(); run(pose)
