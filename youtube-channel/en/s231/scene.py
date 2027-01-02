"""A coin-operated pool table. Every ball rolls down the same track inside; a slanted bar hangs just above the numbered balls. The white ball is a little bigger, so it hits the bar, is pushed to the front and falls into the chute that leads back to the player. Other tables use a ball with metal inside, and a magnet."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party; party.RX=-.16
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
TWO=math.tau; r0=.42; r1=.443; TOP=1.55; YT=1.05; RG=.22; RT=.055      # a ball, the white ball (2 1/4 and 2 3/8 inches, the same ratio), cloth, track: depth, half gauge, rail
SL=-.285; X0,ZR0=-3.45,.62; rail=lambda x: ZR0+SL*(x-X0); up_=lambda r: math.sqrt((r+RT)**2-RG**2); XB=-.35; CA=math.cos(math.atan(SL)); BAR=(up_(r0)+r0+up_(r1)+r1)/2      # track height; how high a ball's middle is; where the bar is and its height above the rails
def onr(x,r): return (x,YT,rail(x)+up_(r)/CA)
def uvball(name,r,m,nu=56,nv=28):
    V=[(r*math.cos(a)*math.cos(b),r*math.sin(a)*math.cos(b),r*math.sin(b)) for b in np.linspace(-math.pi/2,math.pi/2,nv+1) for a in np.linspace(0,TWO,nu+1)]; F=[(i*(nu+1)+j,i*(nu+1)+j+1,(i+1)*(nu+1)+j+1,(i+1)*(nu+1)+j) for i in range(nv) for j in range(nu)]; uv=[(j_/nu,i_/nv) for i in range(nv) for j in range(nu) for i_,j_ in((i,j),(i,j+1),(i+1,j+1),(i+1,j))]
    return mesh(name,V,F,m,uv)
class Roll:
    """a ball that rolls along points with times; the turning follows from the way"""
    def __init__(s,o,r,K,turn=0.):
        s.o=o; T=np.array([k[0] for k in K],float); X=np.array([k[1] for k in K],float); s.t0,s.t1=T[0],T[-1]; n=max(2,int((s.t1-s.t0)*120)); s.T=np.linspace(s.t0,s.t1,n); P=np.stack([np.interp(s.T,T,X[:,i]) for i in range(3)],1); w=9
        for _ in range(2): Y=np.pad(P,((w//2,w//2),(0,0)),"edge"); P=np.stack([np.convolve(Y[:,i],np.ones(w)/w,"valid") for i in range(3)],1)
        s.P=P; R=Matrix.Rotation(turn,3,"Z"); s.R=[R]
        for a,b in zip(P,P[1:]):
            d=b-a; l=math.hypot(d[0],d[1])
            if l>1e-7: R=Matrix.Rotation(l/r,3,Vector((-d[1],d[0],0)).normalized())@R
            s.R.append(R)
    def pose(s,t,on=True):
        i=int(np.clip((t-s.t0)*120,0,len(s.T)-1)); show(s.o,on); M=s.R[i].to_4x4(); M.translation=Vector(s.P[i]); s.o.matrix_basis=M; return s.P[i]
def roll_to(x0,x1,t0,v=2.3,r=r0,a=.0): n=12; L=abs(x1-x0); return [(t0+(L*i/n)/v,onr(x0+(x1-x0)*i/n,r)) for i in range(n+1)]
def build():
    global balls,R_,panel,barg,mag,fr,ln,core,wg,chute,white,wx,line2
    room(wall=10.5,z=-4.2); lights(2700,800,key=(-7,-12,12),size=6); area("in",(1,-9,-3),(0,1,-.4),6,520,"#FFE9D0"); wd=mat("tw",rough=.42,tex="walnut",rep=(.45,.45),coat=.4); ok=mat("to",rough=.5,tex="oak",rep=(.5,.5),coat=.2); gr=mat("cloth","#0F8F5A",.95,sheen=.4); bk=mat("hole","#07090D",.9); st=mat("steel","#DCE2EA",.22,metal=.85,spec=.6); dk=mat("inner","#4A2C22",.85); gd=mat("gold","#FFB81F",.28,metal=.55,spec=.6,coat=.4); yb=mat("ybar","#FFD21F",.35,coat=.6,emit=.35)
    # the top: cloth, wooden rails, pockets
    box("cl",(0,2.9,TOP-.10),(7.9,5.8,.20),gr,.02); [box("ra",(0,y,TOP+.10),(8.5,.52,.44),wd,.10) for y in(-.05,5.9)]; [box("rb",(x,2.9,TOP+.10),(.52,6.4,.44),wd,.10) for x in(-4.05,4.05)]; [box("cu",(0,y,TOP+.10),(6.6,.22,.20),gr,.07) for y in(.32,5.53)]
    for x in(-3.45,3.45):
        for y in(.62,5.2): h=lathe("ph",[(0,0),(.60,0),(.60,.012),(0,.012)],bk,48); h.location=(x,y,TOP+.003); q=ring("pr",.62,.07,dk,48,10); q.location=(x,y,TOP+.02)
    # the body: open at the front
    box("bb",(0,2.55,-.45),(8.3,.2,3.3),dk,0); [box("bs",(s*4.08,1.25,-.45),(.24,2.6,3.5),wd,.04) for s in(-1,1)]; box("bf",(0,1.25,-2.15),(8.3,2.6,.20),wd,.04); [box("lg",(s*3.4,.6,-3.2),(.8,.8,2.1),wd,.08) for s in(-1,1)]
    # the track: two rails, the front one has a gap at the bar; sleepers
    f=lambda x0,x1,y:mesh("rl",*tube([(x0,y,rail(x0)),(x1,y,rail(x1))],RT,12),st); f(-3.9,3.75,YT+RG); f(-3.9,XB-.30,YT-RG); f(XB+.62,3.75,YT-RG); [box("sl",(x,YT,rail(x)-.13),(.10,.75,.09),ok,.02) for x in np.arange(-3.6,3.8,.62) if not XB-.3<x<XB+.6]; box("stop",(3.82,YT,rail(3.82)+.45),(.10,.9,1.1),ok,.03); [box("ps",(x,YT+.55,(rail(x)-2.05)/2-.05),(.12,.12,rail(x)+2.05),ok,.02) for x in(-3.3,-1.7,1.4,3.3)]
    # the slanted bar above the track, hanging from a post at the back
    V=[]; a=math.radians(40); ux,uy=math.sin(a),-math.cos(a)      # from the back left to the front right... pushes to the front
    bl=box("bar",(0,0,.17),(1.25,.10,.34),yb,.02); bl.rotation_euler=(0,0,-a); po=box("bp",(-.44,.37,.45),(.13,.13,.60),st,.02); barg=group("barg",[bl,po]); barg.location=(XB+.12,YT,rail(XB)+BAR)
    # the chute back to the player
    c0,c1=np.array([.15,.42,-.98]),np.array([-2.35,.42,-1.52]); L=c1-c0; ang=math.atan2(L[2],-L[0]); chute=group("chute",[box("cf",(0,0,0),(2.95,.86,.07),ok,.02),box("cw",(0,.44,.16),(2.95,.06,.36),ok,.02),box("cw2",(.28,-.44,.10),(2.3,.06,.24),ok,.02),box("ce",(1.46,0,.16),(.06,.9,.36),ok,.02)]); chute.location=tuple((c0+c1)/2); chute.rotation_euler=(0,ang,0)
    tr=[box("t0",(-2.35,-.62,-1.66),(1.25,1.5,.10),wd,.03),box("t1",(-2.35,-1.36,-1.52),(1.25,.10,.26),wd,.03)]+[box("t2",(-2.35+s*.62,-.62,-1.52),(.10,1.5,.26),wd,.03) for s in(-1,1)]
    # the front panel with a window and the hole for the white ball
    pw=[box("p",(x,-.02,z),(w,.16,h),wd,.03) for x,z,w,h in((0,.95,8.3,.80),(0,-1.98,8.3,.20),(-3.57,-.665,1.16,2.43),(-.55,-.665,2.35,2.43),(3.95,-.665,.40,2.43),(-2.35,-.26,1.3,1.62))]; fb=[box("fb",(x,-.10,z),(w,.07,h),gd,.02) for x,z,w,h in((2.2,.52,3.3,.09),(2.2,-1.88,3.3,.09),(.62,-.68,.09,2.4),(3.78,-.68,.09,2.4))]+[mesh("jb",*tube([(x,-.06,-1.86),(x,-.06,.50)],.045,12),gd) for x in(1.15,1.68,2.2,2.72,3.25)]; cs=[box("cs",(-.62,-.12,-.55),(.62,.08,.85),st,.05),box("ct",(-.62,-.17,-.35),(.07,.03,.30),bk,0)]; panel=group("panel",pw+fb+cs)
    balls={n:uvball("b%d"%n,r0,mat("pl%d"%n,rough=.12,tex="pool%d"%n,spec=.6,coat=.8)) for n in(1,2,3,5)}; white=uvball("bw",r1,mat("pl0",rough=.12,tex="pool0",spec=.6,coat=.8)); wx=ball("wx",(0,0,0),r0,mat("xray","#EAF4FF",.08,alpha=.26,spec=.8),48); core=ball("core",(0,0,0),.25,mat("iron","#FF9F1F",.30,metal=.35,spec=.6,emit=.25),32); wg=group("wg",[wx,core])
    line2=box("ln",(0,0,0),(2.3,.04,.028),mat("lng","#FF3B4E",.4,emit=1.2),0)
    # the magnet
    A=np.linspace(0,math.pi,20); arc=[(-.42,0,.20),(-.42,0,.46)]+[(-.42*math.cos(a),0,.50+.42*math.sin(a)) for a in A]+[(.42,0,.46),(.42,0,.20)]; mg=mesh("mg",*tube(arc,.17,16),mat("mred","#F2303F",.3,coat=.6)); tp=[mesh("mt",*tube([(s*.42,0,0),(s*.42,0,.22)],.172,16),mat("mtip","#E8EDF2",.2,metal=.7)) for s in(-1,1)]; mag=group("mag",[mg]+tp)
    fr=[Friend("pink",-1.75,7.3,TOP+1.15,1.15),Friend("green",1.75,7.3,TOP+1.15,1.15,lean=-.25)]
    only,how_,a_,insd,bar_,othe,whit,push_,back_,some,magn=[Q(k) for k in("only","how_","a_","insd","bar_","othe","whit","pusd","bac_","some","magn")]; c=TOP+r0; tray=(-2.35,-.66,-1.61+r1); cin=lambda u,r: tuple(c0*(1-u)+c1*u+np.array([0,0,.035+r]))
    pk=lambda x,y,t,d: [(t,(x,y,c)),(t+.10,(x+.15*d,y-.05,c-.35)),(t+.30,(x+.2*d,y+.3,c-1.3))]
    way=lambda t0,x1,r=r0,v=2.9: [(t0,(-3.40,.75,.9)),(t0+.12,onr(-3.35,r))]+roll_to(-3.3,x1,t0+.14,v,r)
    E=[3.24,2.36,1.48]      # where the trapped balls stop
    hit=whit+.52; xs=XB-.30
    def pullr(t0,x0,r,T): P0=onr(x0,r); q=(XB+.10,.34,rail(XB)+.98-r-.05); return [(t0,P0),(t0+.20*T,(P0[0]+.20,YT-.30,P0[2]+.02)),(t0+.34*T,q),(t0+.62*T,q),(t0+.84*T,cin(.10,r)),(t0+.93*T,tuple(np.array(cin(.12,r))+np.array([0,0,.06])))]+[(t0+(1.+.95*u**.8)*T,cin(.14+.86*u,r)) for u in np.linspace(0,1,9)]+[(t0+2.15*T,(-2.35,.10,-1.57+r)),(t0+2.45*T,(-2.35,-.55,-1.61+r)),(t0+2.58*T,(-2.35,-.66,-1.61+r))]
    def over(t0,x0,r,T): P0=onr(x0,r); return [(t0,P0),(t0+.16*T,(P0[0]+.17,YT-.14,P0[2]+.0)),(t0+.34*T,(P0[0]+.33,YT-.40,P0[2]-.05)),(t0+.52*T,(.10,.47,-.58)),(t0+.62*T,cin(0.,r)),(t0+.72*T,(.06,.42,-.90+r+.06))]+[(t0+(.80+.95*u**.8)*T,cin(.04+.96*u,r)) for u in np.linspace(0,1,9)]+[(t0+1.95*T,(-2.35,.10,-1.57+r)),(t0+2.25*T,(-2.35,-.55,-1.61+r)),(t0+2.38*T,(-2.35,-.66,-1.61+r))]
    R_=dict(q1=Roll(balls[1],r0,[(0,(-1.0,2.6,c)),(.75,(-3.35,.72,c))]+pk(-3.45,.62,.80,0)+[(1.30,onr(-3.3,r0))]+roll_to(-3.2,E[0],1.35,3.6)),q3=Roll(balls[3],r0,[(0,(1.9,2.9,c)),(.9,(1.9,2.9,c)),(1.65,(3.35,.72,c))]+pk(3.45,.62,1.70,0)+[(2.02,(3.3,.9,.3)),(2.15,onr(E[1]+.35,r0)),(2.45,onr(E[1],r0))]),
        q0=Roll(white,r1,[(0,(.3,1.7,TOP+r1)),(only-.15,(.3,1.7,TOP+r1)),(only+.50,(-3.35,.72,TOP+r1))]+[(only+.55,(-3.45,.62,TOP+.3)),(only+.75,(-3.3,.9,.4)),(only+1.30,(-2.6,.5,-1.05)),(only+1.45,(-2.35,.30,-1.57+r1)),(only+1.85,(-2.35,-.55,-1.61+r1)),(only+2.0,tray)]),
        c0=Roll(white,r1,[(a_,onr(.40,r1)),(a_+.1,onr(.40,r1))],.4),c2=Roll(balls[2],r0,[(a_,onr(1.34,r0)),(a_+.1,onr(1.34,r0))]),
        w5=Roll(balls[5],r0,way(insd-.15,E[2],r0,3.1)),w2=Roll(balls[2],r0,[(othe-.55,onr(-1.9,r0)),(othe-.45,onr(-1.9,r0))]+roll_to(-1.9,.50,othe-.40,1.28)+[(othe+1.60,onr(E[2]-.88,r0))]),
        w0=Roll(white,r1,[(whit-.60,onr(-2.6,r1))]+roll_to(-2.6,xs,whit-.55,(xs+2.6)/(hit-whit+.55),r1)+over(hit+.02,xs,r1,1.28)),
        m0=Roll(wg,r0,[(some,onr(-3.3,r0))]+roll_to(-3.3,xs+.05,some+.35,(xs+3.35)/(magn+.25-some-.35),r0)+pullr(magn+.27,xs+.05,r0,1.15)))
    global H_; H_=hit
def pose(t):
    only,how_,a_,insd,bar_,othe,whit,push_,back_,some,magn=[Q(k) for k in("only","how_","a_","insd","bar_","othe","whit","pusd","bac_","some","magn")]; bl=[1.1,3.7,6.6,9.9,13.,16.2,19.5,22.8,25.9,29.]
    S1=a_+.10; S2=insd-.20; S3=some-.10; vis=lambda a,b:a<=t<b
    P1=R_["q1"].pose(min(t,S1),True); R_["q3"].pose(min(t,S1),True); wp=None
    if t<S1: wp=R_["q0"].pose(t)
    elif t<S2: wp=R_["c0"].pose(t)
    elif t<S3: wp=R_["w0"].pose(t,t>whit-.60)
    else: show(white,False)
    R_["c2"].pose(t,vis(S1,S2)) if t<S2 else R_["w2"].pose(t,t>othe-.55); R_["w5"].pose(t,t>=insd-.15);
    if t>=S3: wp=R_["m0"].pose(t)
    [show(o,t>=S3) for o in(wx,core)]
    g=sm(t,a_-.06,.45); panel.location=(0,-1.2*g,-7.5*g*g); panel.rotation_euler=(.5*g,0,0); [show(o,g<1) for o in panel.children]
    k=sm(t,S1+.1,.3)*(1-sm(t,S2-.15,.2)); z_=rail(.87)+(up_(r0)+r0)/CA+.016; line2.location=(.87,YT-.46,z_); line2.rotation_euler=(0,-math.atan(SL),0); line2.scale=(max(.001,k),1,1); show(line2,k>0)
    # bar: shakes when it is hit, goes up when the magnet comes
    q=(t-H_); sh=.05*math.sin(q*42)*math.exp(-q*7) if 0<q<1 else 0; u=sm(t,S3-.05,.4); gl=sm(t,bar_-.1,.2)*(1-sm(t,bar_+1.1,.3)); barg.location=(XB+.12+sh,YT,rail(XB)+BAR+2.6*u); [show(o,u<1) for o in barg.children]; barg.scale=(1+.06*gl*math.sin(t*12),)*3
    d=drop(t,some+.35,2.5,.30); v=d<50; pull=sm(t,magn+.1,.3)*(1-sm(t,magn+.9,.3)); mag.location=(XB+.10+.03*math.sin(t*30)*pull,.10,rail(XB)+.98+(d if v else 0)); mag.rotation_euler=(-.25,0,0); mag.scale=(.80,.80,.80); [show(o,v) for o in mag.children]
    J=lambda e:sum(hop(t,T_+e,.36,.5) for T_ in(a_+.45,a_+.85,back_+.55,back_+.95)); fear=sm(t,how_,.3)*(1-sm(t,a_,.2)); Lk=[f.see(wp) if wp is not None else (0,-.5) for f in fr]
    for i,f in enumerate(fr): f.pose(t,f.p,Lk[i],1.-1.5*fear,J(.1*i),[b+.5*i for b in bl])
    # camera
    z1=sm(t,a_-.02,.5)*(1-sm(t,insd-.35,.6)); z2=sm(t,insd-.35,.6); zc=sm(t,bar_-.35,.7)*(1-sm(t,push_+.35,.8)); zm=sm(t,some+.1,.8)*.55; z2=max(0,z2-zc-zm); r=max(0,1-z1-z2-zc-zm); el=math.radians(25*r+7*z1+13*z2+17*zc+16*zm); az=math.radians(-4*r+0*z1-3*z2-12*zc-9*zm); w=math.exp(math.log(8.5)*r+math.log(2.9)*z1+math.log(8.2)*z2+math.log(3.9)*zc+math.log(5.3)*zm)
    A=np.array([0,1.6,.18])*r+np.array([.87,YT,rail(.87)+.38])*z1+np.array([0,1.,-.10])*z2+np.array([XB+.05,YT,rail(XB)+.12])*zc+np.array([XB-.15,YT,rail(XB)+.34])*zm
    camera(tuple(A+24.*np.array([-math.sin(az)*math.cos(el)+.02*math.sin(t*.4),-math.cos(az)*math.cos(el),math.sin(el)])),tuple(A),w)
    anchor("bar",(XB+.1,YT-.4,rail(XB)+BAR+.1)); anchor("wt",(.40,YT-.4,rail(.40)+(up_(r1)/CA+r1))); anchor("st",(1.34,YT-.4,rail(1.34)+(up_(r0)/CA+r0))); anchor("hole",(-2.35,-.3,-1.2)); anchor("win",(2.2,-.1,-.99)); anchor("mag",(XB+.05,-.55,rail(XB)+.42)); anchor("bt",(XB+.1,YT-.4,rail(XB)+.5))
if __name__=="__main__": build(); run(pose)
