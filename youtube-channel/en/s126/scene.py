"""Newton's cannon with a ball: every path is computed (orbit.py), heights to scale with the Earth. Only Yellow is a giant."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from onebox import *
import party,orbit; party.RX=-.06
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
RE=3.02; EC=np.array([0.,0.,-.18]); PIT=math.radians(3); RF=.47; Y0=-.50; NP=90
SP=(6000,12000,16500,17000,25000); COL=("#19B4FF","#25D958","#FF8A00","#FFC400","#FF2F55"); DUR=(.75,.95,1.55,None,2.4); PT=[orbit.path(v,far=3.2) for v in SP]
def start(i): return Q(("t6","t12","t16","t17","t25")[i])+(.12,.12,.12,.55,.15)[i]
def bonk(): return Q("ninety")+1.28
def dur(i): return DUR[i] if DUR[i] else bonk()-start(3)
def spot(a,r): return np.array([RE*r*math.sin(a),Y0,RE*r*math.cos(a)])+EC*np.array([1,0,1])
def at(i,u):
    """the ball of throw i, u = share of the flight time; the clock runs evenly, so the ball is fastest where it is lowest"""
    w,T,A,R=PT[i]; k=min(1,max(0,u))*(len(T)-1); j=min(int(k),len(T)-2); f=k-j; return A[j]*(1-f)+A[j+1]*f,R[j]*(1-f)+R[j+1]*f
def build():
    global earth,face,ye,balls,arcs,sat,puff,sp
    reset("#16235C",.62,expo=.15); sun("sun",(.55,.80,-.60),3.4,5,"#FFF4E0"); area("fill",(5,-9,2),(0,0,0),7,360,"#BFD6FF"); stars()
    earth=globe(RE,mat("earthm",rough=.42,tex="earth",spec=.4,coat=.4)); earth.location=EC; earth.rotation_euler=(.18,0,-1.05); face=Friend("blue",*EC,RE,hat=None); ye=Friend("yellow",0,Y0,EC[2]+RE+RF-.03,RF,lean=.2)
    bm=mat("ballm","#FF2A2A",.25,coat=.8,emit=.18); balls=[ball("b",(0,0,0),.135,bm,24) for _ in range(2)]; arcs=[mesh("arc",*tube([(0,0,i*.01) for i in range(NP)],.042,8),mat("arc%d"%i,c,.5,emit=.55)) for i,c in enumerate(COL)]
    b=mat("satb","#FFF6E4",.35,emit=.35); p=mat("satp","#4F86FF",.25,coat=.6,emit=.35); sat=group("sat",[box("sb",(0,0,0),(.60,.34,.34),b,.05,3),box("sc",(0,0,0),(2.9,.10,.10),b,.02)]+[box("sp",(d*x,0,z),(.44,.05,.92),p,.01) for d in(-1,1) for x in(.95,1.42) for z in(-.56,.56)])
    dm=mat("dust","#F2F6FF",.9,emit=.35); puff=[[ball("pf",(0,0,0),.10,dm,12) for _ in range(7)] for _ in range(3)]
    st=mat("starm","#FFE34D",.4,emit=1.6); sp=[]
    for _ in range(5):
        P=[((.10 if k%2==0 else .043)*math.sin(k*math.pi/5),(.10 if k%2==0 else .043)*math.cos(k*math.pi/5)) for k in range(10)]; sp.append(slab("sst",P,.03,st))
def throw(t,t0):
    """lean of the thrower: back, then forward, and up again"""
    return -.42*sm(t,t0-.34,.20)+.80*sm(t,t0-.10,.14)-.38*sm(t,t0+.12,.35)
def pose(t):
    demo=(.30,Q("back",3.)+.12); bk=bonk(); hits=(demo[1],bk); pos=None; T0=[demo[0]]+[start(i) for i in range(5)]
    show(balls[0],False); show(balls[1],False)
    def put_(j,p,s=1.): show(balls[j],True); balls[j].location=p; balls[j].scale=(s,s,s); 
    hand=spot(0.,1+400/6371)+np.array([RF+.06,0,0])
    # flying ball
    if demo[0]<=t<demo[1]: u=(t-demo[0])/(demo[1]-demo[0]); a,r=at(3,u); pos=spot(a,r)
    for i in range(5):
        t0,d=start(i),dur(i)
        if t0<=t<t0+d: a,r=at(i,(t-t0)/d); pos=spot(a,r)
        u=min(1,max(0,(t-t0)/d)); fade=sm(t,Q("station")-.35,.3) if i<4 else 0; on=u>0 and fade<1; show(arcs[i],on)
        if on: P=[spot(*at(i,u*k/(NP-1))) for k in range(NP)]; move(arcs[i],tube([tuple(p+np.array([0,.02*i,0])) for p in P],max(.001,.042*(1-fade)),8)[0])
    if pos is not None: put_(0,tuple(pos))
    for hit in hits:      # the ball bounces off his back
        u=(t-hit)/.75
        if 0<=u<1: q=spot(0,1+400/6371)+np.array([-RF-.05-1.0*u,-.1,1.9*u-2.2*u*u]); put_(0,tuple(q),max(.01,1-max(0,u-.7)/.3))
    nxt=min([b for b in T0 if b>t],default=None)
    if pos is None and nxt is not None and not any(0<=t-h<.45 for h in hits): g=sm(t,max([h+.45 for h in hits if h<t]+[start(i)+dur(i)+.02 for i in range(3) if start(i)+dur(i)<t]+[-1]),.18); lean=throw(t,nxt); put_(1,tuple(hand+np.array([.55*min(0,lean)*.5+.10*max(0,lean),0,.0])),max(.01,g))
    # Yellow
    lean=sum(throw(t,b) for b in T0); ouch=max([max(0,1-(t-h)/.9) if t>=h else 0 for h in hits]); kick=sum(.55*math.sin(min(1,(t-h)/.55)*math.pi) if 0<=t-h<.55 else 0 for h in hits); up=sum(hop(t,h,.42,.42) for h in hits)+sum(hop(t,start(4)+1.35+.42*k,.36,.22) for k in range(2))
    gone=t>start(4)+.9; lk=(1,.0) if pos is not None and pos[0]>0 else (.9,-.2) if pos is None else (-.2,-.2); wait_=demo[0]+.9<t<demo[1] or start(3)+2.2<t<bk
    if wait_: lk=(.9*math.sin(t*3.2),-.1)
    trn=.80 if not wait_ else .25; bl=any(abs(t-q)<.07 for q in(1.9,4.3,6.6,8.8,13.0,18.1)); ye.pose(0.,(ye.p[0],ye.p[1],ye.p[2]+up),lk,-.9 if ouch>.05 or gone and t<Q("total",25)-.5 else 1.,0.,(),1. if bl or ouch>.55 else 0.,trn)
    pv=Vector((0,Y0,EC[2]+RE)); tilt(ye,Matrix.Translation(pv)@Matrix.Rotation(lean+kick,4,"Y")@Matrix.Translation(-pv))
    for k,o in enumerate(sp):
        h=next((h for h in hits if 0<=t-h<.8),None); show(o,h is not None)
        if h is not None: u=(t-h)/.8; an=math.radians(200-38*k); o.location=(-RF+1.5*u*math.cos(an)*(1-.3*u),Y0-.55,EC[2]+RE+.45+1.5*u*math.sin(an)+.2); s_=math.sin(min(1,u*1.15)*math.pi)**.6 if u<.87 else .01; o.scale=(s_*2.1,)*3; o.rotation_euler=(0,u*3+k,0)
    for i,G in enumerate(puff):
        tl=start(i)+dur(i); u=(t-tl)/.5; c=spot(PT[i][2][-1],1.); n=(c-EC*np.array([1,0,1])-np.array([0,Y0,0])); n=n/np.linalg.norm(n); tg=np.array([n[2],0,-n[0]])
        for k,o in enumerate(G): on=0<=u<1; show(o,on); on and (setattr(o,"location",tuple(c+n*(.05+.32*u*(1-abs(k-3)/5))+tg*(k-3)*.16*u**.5+np.array([0,-.05,0]))),setattr(o,"scale",(max(.01,(1-u)*1.5),)*3))
    # the space station on the same way around
    u=(t-Q("thats")-.1)/2.9; a=math.radians(28+120*u); on=0<=u<=1; [show(o,on) for o in sat.children]; g=min(1,u*8,(1-u)*8); sat.location=spot(a,1+430/6371); sat.scale=(max(.001,.40*g),)*3; sat.rotation_euler=(.25,a,0); anchor("sat",tuple(spot(a,1.16)))
    # the Earth watches
    q=pos if pos is not None else np.array(sat.location) if on else None; d=(q-EC)[[0,2]] if q is not None else np.array([0,.9]); d=d/max(1e-6,np.linalg.norm(d)); face.pose(0.,tuple(EC),(float(d[0]),float(d[1])),1.,0.,(),1. if any(0<=t-h<.55 for h in hits) or any(abs(t-b)<.07 for b in(2.6,7.7,11.9,16.0,21.0)) else 0.); show(face.h,False)
    for i in range(3): anchor(f"l{i}",tuple(spot(PT[i][2][-1],1.17)))
    anchor("ye",(0,Y0,EC[2]+RE+RF)); anchor("top",(0,Y0,EC[2]+RE+2*RF+.3)); e=np.array([0,-math.cos(PIT),math.sin(PIT)]); cc=np.array([0,0,.42]); camera(tuple(cc+e*26),tuple(cc),7.9)
if __name__=="__main__": build(); run(pose)
