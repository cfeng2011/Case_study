"""A fish of eight matches swims to a hook; three matches move and it swims the other way. Lattice steps p=(1,1), m=(1,-1), nose at (0,0)."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
L=2.45; K=L/math.sqrt(2); Z=.12; P=lambda i,j:np.array([(i-1.65)*K+.35,(j+.92)*K,Z])
STAY=[((1,-1),(0,0)),((1,1),(2,0)),((2,0),(1,-1)),((2,0),(3,-1)),((1,-1),(2,-2))]; MOVE=[(((0,0),(1,1)),((0,-2),(1,-1))),(((2,0),(3,1)),((2,-2),(3,-1))),(((1,1),(2,2)),((1,-3),(2,-2)))]      # (from, to), each as (tail, head)
def build():
    global M,fr,eye,hook,worm,key,fill,ripple
    room(wall=11.4); key,fill=lights(2900,800,size=5); board(9.9,12.6); box("sea",(0,-.1,.012),(8.7,11.2,.03),mat("sea","#1F5FA8",.55,spec=.4,sheen=.1),.012); ripple=[]
    for i in range(15):
        x0=-3.7+1.15*((i*3)%7)+.45*(i%2); y0=-5.0+.72*i; V,F=tube([(u,.10*math.sin(u*7),0) for u in np.linspace(-.42,.42,17)],.026,6); o=mesh("rip",V,F,mat("ripple","#7FB6EC",.6)); o.location=(x0*.95,y0,.035); ripple.append(o)
    M=[Match(L) for _ in range(8)]; fr=[Friend("yellow",-2.7,7.7,.35,1.2),Friend("pink",2.7,7.7,.35,1.2,lean=-.28)]
    eye=group("eye",[ball("ew",(0,0,.10),.27,mat("eyew","#FFFFFF",.25,coat=.5),32,(1,1,.55)),ball("ep",(-.06,-.02,.21),.135,mat("pupil","#0B1020",.2,coat=.6),24,(1,1,.5))])
    st=mat("steel","#DCE4EE",.25,metal=.9); a=np.linspace(0,math.pi*1.18,30); pts=[(0,0,7.),(0,0,1.0)]+[(.46-.46*math.cos(q),0,1.0-.46*math.sin(q)*1.25) for q in a[1:]]; V,F=tube(pts,[.055]*len(pts),10); h=mesh("hook",V,F,st); b=lathe("barb",[(0,.22),(.09,.0),(0,0)],st,16); b.location=(pts[-1][0]+.0,0,pts[-1][2]); w=mesh("worm",*tube([(.46-.62*math.cos(q),.10*math.sin(q*4),.86-.52*math.sin(q)) for q in np.linspace(.35,2.5,22)],[.15*min(1,1.3-abs(i-11)/13) for i in range(22)],12),mat("worm","#FF7FA8",.4,coat=.3)); hook=group("hk",[h,b,w])
def pose(t):
    eight,swim,can,just,m1,m2,m3,five,now,two,no,off,bye=[Q(k) for k in("eight","swim","can","just","m1","m2","m3","five","now","two","no","off","bye")]; end=Q("total",36.); cd=Q("cd",99)
    dan=.10*math.sin(t*5.)*sm(t,swim,.4)*(1-sm(t,cd,.5)); aw=sm(t,off-.10,3.4); go=9.5*aw*aw+.0; wig=.12*math.sin(t*11)*sm(t,off-.15,.3); drift=-.35*sm(t,swim,2.2)*(1-sm(t,cd-.1,.6)); X=drift+go
    def W(p): x=p[0]-0; return np.array([p[0]+X,p[1]+(wig*math.cos((p[0]-2.)*1.1) if aw>0 else dan*(p[0]*.35)),p[2]])
    for i,(a,b) in enumerate(STAY):
        d=1-sm(t,.02+.05*i,.32); q=np.array([0,0,4.2*d*d]); M[i].pose(W(P(*a))+q,W(P(*b))+q)
    for i,((a,b),(c,d_)) in enumerate(MOVE):
        T0=(m1,m2,m3)[i]; u=sm(t,T0+.05,(.85,.85,1.15)[i]); d=1-sm(t,.27+.05*i,.32); q=np.array([0,0,4.2*d*d+1.5*math.sin(math.pi*u)]); w=1.1*math.sin(math.pi*u)*(1,-1,1)[i]; p0=P(*a)*(1-u)+P(*c)*u; p1=P(*b)*(1-u)+P(*d_)*u; cn=(p0+p1)/2; r=lambda v:cn+np.array([math.cos(w)*(v-cn)[0]-math.sin(w)*(v-cn)[1],math.sin(w)*(v-cn)[0]+math.cos(w)*(v-cn)[1],0]); M[5+i].pose(W(r(p0))+q,W(r(p1))+q)
    e0=P(.98,0.14); e1=P(2.02,-.86); u=sm(t,m3+1.05,.5); g=sm(t,.55,.25); p=W(e0*(1-u)+e1*u); p[2]=.03+.9*math.sin(math.pi*u); bl=1 if any(abs(t-b)<.07 for b in (2.2,4.9,9.1,14.,18.8,21.7)) else 0; eye.location=tuple(p); eye.scale=(g*(1-2*u),g*(1-.85*bl),g) if abs(1-2*u)>.05 else (.05,g,g); [show(o,t>.55) for o in eye.children]
    hy=1.35*(1-sm(t,swim-.35,.7))*5+7.5*sm(t,bye-.05,1.1); hook.scale=(1.45,)*3; hook.location=(-3.72,P(0,0)[1]-.15,.05+hy); hook.rotation_euler=(0,.05*math.sin(t*2.3),.25*math.sin(t*1.3)); [show(o,t>swim-.4) for o in hook.children]
    for i,o in enumerate(ripple): o.location.x+=0; o.delta_location=(.16*math.sin(t*1.1+i*1.7),0,0)
    dang=sm(t,swim+.3,.4)*(1-sm(t,now,.4)); tgt=(0,-.5,0)
    if swim<t<can: tgt=(-3.6,-.3,.8)
    for T0,m in((m1,0),(m2,1),(m3,2)):
        if T0<t<T0+1.3: tgt=tuple((P(*MOVE[m][0][0])+P(*MOVE[m][1][0]))/2)
    if t>off: tgt=(min(9,2+go),-.6,0)
    if t>bye: tgt=(-3.6,0,6)
    b_=(1.5,3.6,6.6,9.9,13.1,16.8,20.3,23.6,27.1); jy=lambda i:hop(t,now+.2+.1*i,.42,.6)+hop(t,off+.2+.12*i,.42,.5)+hop(t,bye+.35+.1*i,.40,.5)
    for i,f in enumerate(fr): f.at=np.array([*f.p]); f.pose(t,None,f.see(tgt),1-1.8*dang,jy(i),[b+.45*i for b in b_],turn=(.22,-.22)[i])
    camera((.4*math.sin(t*.25),-13.6,20.4),(0,.35,-.1),9.5-.3*sm(t,0,4.)+.25*sm(t,off,1.))
    for i,((a,b),(c,d_)) in enumerate(MOVE): anchor(f"a{i}",tuple((P(*a)+P(*b))/2)); anchor(f"b{i}",tuple((P(*c)+P(*d_))/2))
    anchor("hook",(-3.62,-.2,1.9)); anchor("nose",tuple(P(3,-1))); anchor("tail",tuple(P(0,-1)))
if __name__=="__main__": build(); run(pose)
