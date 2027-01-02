"""Space for the 3D puzzles: astronaut friends, a space station, the Earth with stars. All built around the place X."""
from party import *
from onebox import globe
class Astro:
    """a friend in a space suit"""
    def __init__(s,n,x,y,z,r,suit):
        s.f=Friend(n,x,y,z,r,hat=None); sm_=mat("suit"+suit,suit,.7,sheen=.25); wh=mat("helr","#F3F5FA",.35,coat=.5); s.r=r
        hel=ball("helm",(0,-.10*r,.02*r),1.50*r,mat("helm","#CFE6FF",.04,spec=.6,coat=1.,alpha=.10),56); nk=ring("neck",.98*r,.16*r,wh,40); nk.location.z=-1.12*r; nk.rotation_euler=(.06,0,0)
        to=ball("torso",(0,.10*r,-2.35*r),1.,sm_,40,(1.28*r,.95*r,1.35*r)); pk=box("pack",(0,1.15*r,-1.95*r),(1.9*r,.8*r,2.3*r),wh,.2*r); pn=box("panel",(0,-.86*r,-2.10*r),(.95*r,.22*r,.55*r),wh,.06*r); bt=[ball("btn",(d*.26*r,-.99*r,-2.10*r),.095*r,mat("btn"+q,q,.3,emit=1.),14) for d,q in((-1,"#F5263B"),(0,"#FFC21F"),(1,"#35D07F"))]
        lg=[]
        for d in(-1,1): lg+=[mesh("leg",*tube([(d*.55*r,.05*r,-3.2*r),(d*.68*r,0,-3.9*r),(d*.62*r,.22*r,-4.55*r)],.40*r,14),sm_),ball("boot",(d*.62*r,.10*r,-4.75*r),.46*r,wh,24,(1,1.25,.72))]
        s.g=group("astro",[hel,nk,to,pk,pn]+bt+lg); s.ob=[q for q in s.g.children]; s.suit=sm_; s.arm=mesh("arm",*tube([(0,0,i*.1) for i in range(9)],.1,12),sm_); s.gl=ball("gl",(0,0,0),.36*r,mat("glove","#FFFFFF",.75,sheen=.3,spec=.25),22); s.a2=mesh("arm2",*tube([(0,0,i*.1) for i in range(9)],.1,12),sm_); s.g2=ball("gl2",(0,0,0),.36*r,mat("glove"),22)
    def limb(s,o,a,m,b,r0,r1): a,m,b=(np.asarray(q,float) for q in(a,m,b)); u=np.linspace(0,1,9)[:,None]; move(o,tube((1-u)**2*a+2*u*(1-u)*m+u*u*b,np.linspace(r0,r1,9),12)[0])
    def pose(s,t,look,mood=1.,up=0.,blinks=(),on=True,wave=(0.,0.)):
        x,y,z=s.f.p; z+=.10*math.sin(1.1*t+x); x+=.06*math.sin(.8*t+x*2); H=s.f.pose(t,(x,y,z),look,mood,up,blinks,on=on); s.g.location=H; r=s.r; [show(o,on) for o in s.ob]; h=np.array(H)
        for (a,g),d,w in zip(((s.a2,s.g2),(s.arm,s.gl)),(-1,1),wave):
            sh=h+np.array([d*1.05*r,0,-1.65*r]); q=h+np.array([d*(2.0+.1*math.sin(1.7*t+d))*r,-.5*r,(-2.5+2.0*w+.35*w*math.sin(9*t+d))*r]); s.limb(a,sh,sh+np.array([d*.9*r,0,-.7*r]),q,.34*r,.27*r); g.location=q; show(a,on); show(g,on)
def station(k=1.):
    """a small space station; origin in its middle, long side along x"""
    w=mat("stw","#EDF1F8",.35,coat=.4); g=mat("stg","#9AA6BC",.4,metal=.5); b=mat("stb","#2B62D9",.25,coat=.8,spec=.6,emit=.12); y=mat("sty","#FFC21F",.35,coat=.5); gl=mat("win","#8CF0FF",.1,emit=1.2); P_=[]
    def cyl(r,a,b_,m,ax="x",at=(0,0,0),c=.05): o=lathe("cy",[(0,a),(r-c,a),(r,a+c),(r,b_-c),(r-c,b_),(0,b_)],m,32); o.rotation_euler=(0,math.pi/2,0) if ax=="x" else (0,0,0) if ax=="z" else (-math.pi/2,0,0); o.location=at; P_.append(o)
    cyl(.34,-1.15,1.15,w); cyl(.38,-.16,.16,g); cyl(.24,1.15,1.45,g); cyl(.24,-1.45,-1.15,g); cyl(.30,-.95,.95,w,"z"); cyl(.18,.95,1.2,y,"z"); cyl(.18,-1.2,-.95,y,"z")
    for d in(-1,1):
        P_.append(mesh("bm",*tube([(d*1.45,0,0),(d*2.0,0,0)],.05,8),g))
        for z in(-.62,.62):
            P_.append(box("pan",(d*2.55,0,z),(1.15,.05,1.05),b,.02)); [P_.append(box("ln",(d*(2.2+.35*i),-.032,z),(.03,.015,1.03),w,0)) for i in range(3)]
        P_.append(box("bar",(d*2.55,0,0),(.10,.09,2.3),g,.02))
    for x in(-.75,.75): P_.append(ball("wn",(x,-.31,.06),.13,gl,18,(1,.35,1)))
    s=group("station",P_); s.scale=(k,k,k); return s
def space_(X,n=230,R=20.,earth=(3,22,-22.2)):
    """stars, the edge of the Earth below; list of objects"""
    e=globe(R,mat("earthm",rough=.55,tex="earth",spec=.3,coat=.2)); c=(X+earth[0],earth[1],earth[2]); e.location=c; e.rotation_mode="ZYX"; e.rotation_euler=(-.72,0,-math.pi/2-.30); at=ball("atmo",c,R*1.0225,mat("atmo","#4FA8FF",.9,emit=.8,alpha=.13),96); return [e,at]+starfield(X,n)
def starfield(X,n=230,y=30,seed=5): rg=np.random.default_rng(seed); st=mat("star","#FFFFFF",.5,emit=3.); return [ball("star",(X+rg.uniform(-26,26),y,rg.uniform(-16,27)),float(rg.choice([.03,.045,.07])),st,8) for _ in range(n)]
