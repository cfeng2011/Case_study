"""Two crossed cuts through a bagel, one full turn on the way around: four rings, and every one goes through the other three."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from bagel import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
PH=math.pi/4; AS=math.pi      # the two knives start at the left side of the ring, where you see them as an X, handles up
def build():
    global whole,sW,G,C1,C2,kn,ln,fr,key,fill
    room(wall=9.6); key,fill=lights(2700,700,size=5); board(9.8,8.6); prism("bd",[(x*3.3,y*2.3) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))],0,.14,mat("walb",rough=.45,tex="walnut",rep=(.5,1.),coat=.2),None,.18,.06)
    cr,cb,sd,S=crusts(); g=[mat("gl0","#FFE14A",emit=8.),mat("gl1","#FF4FA3",emit=2.6),mat("gl2","#4FC3FF",emit=2.4),mat("gl3","#6BE36B",emit=2.2)]
    whole=bagel("whole",cr); sW=seeds("sw",S,sd); C1=Cut(1.,2,[cr,cb],S,sd,g); C2=Cut(1.,4,[cr,cb],S,sd,g,ph=PH)
    ln=[mesh(f"l{i}",*tube(pt(np.linspace(0,1,200),np.zeros(200)),.045,8),g[0]) for i in range(4)]; G=group("G",[whole,sW]+ln); G.rotation_mode="ZYX"; kn=[Knife(2.95,.42),Knife(2.95,.42)]
    for k in kn: k.g.scale=(.8,)*3; k.g.parent=G
    fr=[Friend("yellow",-2.9,5.9,.35,1.2),Friend("pink",2.9,5.9,.35,1.2,lean=-.28)]
def pose(t):
    one,linked,so,two,knives,around,turn_,pull,four,chain,every,three_,cut1,cut2,ask=[Q(k) for k in("one","linked","so","two","knives","around","turn_","pull","four","chain","every","three_","cut1","cut2","ask")]
    wob=(.06*math.sin(t*1.3),.06*math.sin(t*.9),.10*math.sin(t*.7)); stage=np.array(scr(0,.22,2.)); CL=so-.10; K0=around-.10; K1=max(K0+1.8,pull-.12); TO=pull+.02
    # one cut: the two linked rings fall in, and close again
    o1=1-sm(t,CL,.55); on1=t<CL+.55; z1=.78*(1-o1)+2.55/C1.size()*o1; jig=.10*math.sin(math.tau*min(1,max(0,(t-linked)/.7))*2)*(0<t-linked<.7)
    C1.pose(on1,o1,stage+np.array([0,0,.05*math.sin(t*1.7)+drop(t,-.05,3.2,.40)]),z1,(.62+.30*o1+wob[0],wob[1]+jig,wob[2]),1.,.05*o1+.03*(1-o1))
    cutd=t>=TO; w2=not on1 and not cutd; [show(o,w2) for o in(whole,sW)]; G.location=tuple(stage+np.array([0,0,.05*math.sin(t*1.7)])); G.scale=(.78,)*3; G.rotation_euler=(.62+wob[0],wob[1],wob[2])
    u=max(0.,min(1.,(t-K0)/(K1-K0))); u=u*u*(3-2*u)*.35+u*.65; ak=AS+TAU*u
    for i,o in enumerate(ln):
        on=u>.002 and not cutd; show(o,on)
        if on: q=np.linspace(AS,max(ak,AS+.02),200); move(o,tube(pt(q,q+PH+i*math.pi/2,r+.014),.045,8)[0])
    ink=.62*sm(t,two-.45,.45)+.38*sm(t,knives+.75,.40); out=sm(t,K1-.02,.30)
    for j,k in enumerate(kn):
        if ink>0 and out<1:
            e_=Vector(er(np.array(ak))); e2=Vector(et(np.array(ak))); p=ak+PH+math.pi+j*math.pi/2; d=e_*math.cos(p)+Vector((0,0,math.sin(p))); X=-d; Z_=-e2; Y=Z_.cross(X); M=Matrix((X,Y,Z_)).transposed(); k.pose(tuple(e_*R+d*(r+.10+3.6*(1-ink)+4.5*out)),M.to_euler(),True)
        else: k.pose((0,0,-60),on=False)
    # four rings
    o=pop2((t-TO)/1.15); oo=min(1,max(0,o)); z=.78*(1-oo)+3.0/C2.size()*o*(o>0) if o<1 else 3.0/C2.size(); z=.78*(1-oo)+3.0/C2.size()*oo; T=[every-.05+.52*i for i in range(4)]; bump=[math.sin(math.pi*min(1,max(0,(t-a)/.5))) for a in T]
    C2.pose(cutd,o,stage+np.array((.05*math.sin(t*1.7)+.34*sm(t,cut1-.15,.5))*UP),z*(1-.03*sm(t,cut1-.15,.5))*(1+.03*pop_((t-ask)/.4)*(1-sm(t,ask+.4,.3))),(.62+.16*oo+wob[0],wob[1],wob[2]+.10*max(0.,t-TO)*oo),1.,[.05+.05*b for b in bump],[.42*b for b in bump])
    mx=C2.g.matrix_basis
    for i in range(4): d,f=C2.far(i,.05); anchor(f"n{i}",tuple(mx@Vector(tuple(f+d*.42*bump[i]))))
    anchor("cen",tuple(stage)); b_=(1.5,3.9,6.8,10.1,13.7,17.4,20.8,24.6,28.1,31.7,34.9); tg=tuple(stage)
    if K0<t<K1: tg=tuple(G.matrix_world@Vector((R*1.4*math.cos(ak),R*1.4*math.sin(ak),0)))
    jy=lambda i:sum(hop(t,T_+.10*i,.38,h) for T_,h in((.30,.45),(linked+.1,.35),(four,.60),(four+.6,.4),(three_+.1,.45)))
    for i,q in enumerate(fr): q.at=np.array([*q.p]); q.pose(t,None,q.see(tg),1.-.7*sm(t,two,.25)*(1-sm(t,pull+.1,.3)),jy(i),[x+.4*i for x in b_],turn=(.22,-.22)[i])
    camera(tuple(T0+21.*np.array([.02*math.sin(t*.3),-math.cos(EL),math.sin(EL)])),tuple(T0),7.9-.30*sm(t,0,3.)+.30*sm(t,so-.1,.6))
if __name__=="__main__": build(); run(pose)
