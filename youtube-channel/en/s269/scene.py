"""A perfect strike: the ball touches only four of the ten pins (1, 3, 5, 9), the pins knock over the rest. Both throws are computed (b3/bowlsim.py): sim/strike.npz and sim/middle.npz.
One lane. The first throw is shown fast, then it runs backwards to the start; the answer is the same throw in slow motion from above; then the chain of the pins; then a ball dead center."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from bowling import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q_=lambda k,d=0.: B_.get(k,d); E_=["fal","hom","oa","ob","oc","cd","go","a_","n1","n3","n5","n9","res","c1","c2","c3","dom","aim","ded","stu","total"]
fal,hom,oa,ob,oc,cd,go,a_,n1,n3,n5,n9,res,c1,c2,c3,dom,aim,ded,stu,total=[Q_(k,1e6) for k in E_]
C2,CR,CX=a_-.12,res-.10,aim-.14
bk=[4.3,6.4,8.7,11.2,20.9,23.6,26.2]; cl=lambda t,d=0.: 1. if any(abs(t-x-d)<.07 for x in bk) else 0.
TB={1:.0375,3:.0823,5:.1302,9:.2042}; TC={2:.075,6:.129,4:.146,8:.183,10:.221,7:.258}      # when the ball and when a pin hits them, in seconds of the simulation
def build():
    global ST,MI,pins,bal,white,gold,blue
    party.RX=-.30; reset("#B04A9E",.62,expo=.32); sun("sun",(.30,.62,-.80),2.1,9,"#FFF1DC"); sun("fil",(-.5,.7,-.25),.9,20,"#FFD0E8"); ST=Strike(D_+"/sim/strike.npz"); MI=Strike(D_+"/sim/middle.npz"); alley(panel="#C2335F",side="#6B2C8F")
    pins=[Pin()]; pins+=[Pin(pins[0]) for _ in range(9)]; white=mat("pinw"); gold=mat("ping","#FFC400",.25,spec=.5,coat=.6,emit=.35); blue=mat("pinb","#5CC8FF",.25,spec=.5,coat=.6,emit=.25)
    for p in pins: p.o.material_slots[0].link="OBJECT"; p.o.material_slots[0].material=white
    bal=BBall("swirlr"); area("al",(0,-9,14),(0,1,0),8,1000,"#FFF4E0"); area("al2",(-7,-16,6),(0,2,2),6,420,"#FFC79A")
def ipl(t,K): return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def pose(t):
    wob=.03*math.sin(t*.6); mid=t>=CX; SIM=MI if mid else ST; col={}; face=False; look=(0,-.3); mood=1.; on=True
    REW=hom-.35; RE=hom+1.05      # the throw runs backwards between these two times
    if t<C2:
        if t<REW: ts=ipl(t,[(0,-.085),(.30,.0375),(1.35,.46),(REW,1.25)])
        elif t<RE: u=(t-REW)/(RE-REW); ts=1.25+(-.022-1.25)*(u**.75)
        else: ts=-.022
        face=t>=RE-.05; k=t-RE; look=(.8*math.sin(k*2.6),-.15) if t<oa else ((-.3,.5) if t<cd else (.7*math.sin((t-cd)*6),.6)); mood=.9
    elif t<CR: ts=ipl(t,[(C2,-.022),(n1-.02,TB[1]),(n3-.02,TB[3]),(n5-.02,TB[5]),(n9-.02,TB[9]),(CR,.285)]); col={k:gold for k in TB if ts>=TB[k]-.002}
    elif t<CX:
        K=[(CR,.285),(CR+.40,.285),(CR+.95,.030),(c1,.045),(c1+.42,TC[2]),(c2+.42,TC[4]),(c3+.42,TC[7]),(dom+.10,.31),(dom+.75,.62),(CX,1.15)]; ts=ipl(t,K); col={k:gold for k in TB if t<CR+.45 or ts>=TB[k]-.002}
        if t>CR+.95: col.update({k:blue for k in TC if ts>=TC[k]-.002})
        if t>CR+.95: col={k:v for k,v in col.items() if v is blue or k==1}
    else: ts=ipl(t,[(CX,-.17),(ded+.05,.0375),(ded+.75,.30),(stu,1.10),(stu+.6,1.9),(total,2.7)])
    P,Q=SIM.at(ts); calm=ts<.03
    for i,p in enumerate(pins):
        n=i+1; stay=mid and n in(4,6,7,10); P_=P[i].copy(); q=[float(v) for v in Q[i]]; o=True; look_p=(.15*math.sin(i),-.9) if not(stay and t>stu-.1) else (0,-.2); oh=not(stay and t>stu-.1)
        if stay and t>stu: P_[2]+=hop(t,stu+.05+.11*(4,6,7,10).index(n),.36,.34)+hop(t,stu+.85+.11*(4,6,7,10).index(n),.36,.28)
        if t<C2 and t>=RE: look_p=(.2*math.sin(i*2+t*.8),-.9); oh=(i+int(t*1.4))%3!=0
        p.o.material_slots[0].material=col.get(n,white); p.pose(tuple(P_),q,look_p,oh,P_[2]>-1.9,closed=cl(t,.03*i) if calm or stay else 0.); anchor("p%d"%n,tuple(P_+np.array(quat(Q[i])@Vector((0,0,1.62)) if o else (0,0,1.6)))); x,y=PINS[i]; anchor("g%d"%n,(x,y,1.15)); anchor("h%d"%n,(x,y,3.05))
    c=P[10]; sh=0.
    if face: sh=.02*math.sin(t*40)*sm(t,cd,.6)
    bal.pose(tuple(c+np.array([sh,0,0])),quat(Q[10]) if not face else None,look,mood,cl(t,.1),c[2]>-1.5,up=-.44,face=face); anchor("ball",tuple(c)); anchor("four",(0,4.6,2.2))
    # the camera
    if t<C2: k=sm(t,hom-.3,1.4); k0=sm(t,0,1.2); el=rad(21+7*k); yw=rad(16-4*k0-12*k)+wob; w=9.2+.3*k0+.3*k; c0=np.array([.45*(1-k),lerp(1.4,.6,k),lerp(2.0,1.5,k)])
    elif t<CX: k=sm(t,C2,.7); el=rad(28+20*k); yw=wob*.6; w=9.7-.5*k; c0=np.array([0,1.9,1.1])
    else: k=sm(t,stu-.5,1.); el=rad(22+6*k); yw=rad(-12+5*k)+wob; w=9.4-.9*k; c0=np.array([0,1.5+1.3*k,1.9-.2*k])
    camera(tuple(c0+24.*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(c0),w)
if __name__=="__main__": build(); run(pose)
