"""Two ice cubes, one on a block of steel, one on a block of wood, both at the temperature of the room. Two friends sit down on them: the steel feels colder. And it melts the ice first."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from water import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
go,steel,wood_,which,sit,feels,same_,pulls,pushes,first_,keeps=[Q(k) for k in("go","steel","wood_","which","sit","feels","same_","pulls","pushes","first_","keeps")]
SX,SW,SD,SH=2.02,3.72,3.5,.66; A=1.42; CX,CY=1.16,-.62; FX,FR=2.98,.72; FRONT=-SD/2-.03
M0,M1=pushes+.35,first_+1.15      # the ice on the steel melts
J0,J1=sit-.30,sit+.35      # the jump onto the blocks
class Cube:
    def __init__(s,x):
        s.x=x; m=mat("ice","#BFE9FF",.05,spec=.9,coat=1.,alpha=.50); s.o=box("ice",(0,0,0),(1,1,1),m,.13,6); s.i=box("icei",(0,0,0),(.70,.70,.70),mat("icei","#F4FCFF",.3,alpha=.30),.16,4); s.e=[]
        for d in(-.21,.21): s.e.append((ball("ew",(0,0,0),.155,mat("eyew","#FFFFFF",.25,coat=.5),24),ball("pu",(0,0,0),.085,mat("pupil","#0B1020",.2,coat=.6),16),d))
        s.m=mesh("mo",*tube([(0,0,0),(1,0,0)]*8,.03,8),mat("mouth","#5A1626",.4)); s.p=lathe("pud",[(0,0),(.96,0),(1.,.018),(.97,.045),(.90,.055),(0,.055)],mat("pud","#8FD6FF",.03,spec=.9,coat=1.,alpha=.72),72)
    def pose(s,t,k,h,pud,look,mood,blink=False,tilt=0.):
        """k: size left, h: height above the block, pud: radius of the puddle"""
        z0=SH+h; a=A*k; on=k>.10; q_=t-(steel if s.x<0 else wood_)-.40; sq=1-.10*math.exp(-9*q_)*math.cos(26*q_) if h<=.001 and 0<q_ and t<go else 1.
        for o,f in((s.o,1.),(s.i,1.)): o.location=(s.x,CY,z0+a/2*sq+.01); o.scale=(a*(2-sq),a*(2-sq),a*sq); o.rotation_euler=(0,0,tilt); show(o,on)
        g=max(k,.62); c=np.array([s.x,CY,z0+a*.56*sq]); fl=sm(.40-k,0,.25)      # when it is nearly gone, the eyes lie in the puddle
        for ew,pu,d in s.e:
            p=np.array([c[0]+d*A*g*1.15,CY-a*.5-.02-.10*fl,lerp(c[2]+.06*a,SH+.14*A*g+.02,fl)]); ew.location=tuple(p); ew.scale=(A*g*1.0,A*g*.55,A*g*(.08 if blink else 1.)); v=np.array([look[0]*.05,-.085,look[1]*.05])*A*g; pu.location=tuple(p+v); pu.scale=(A*g,A*g*.5,A*g*(.08 if blink else 1.))
        w=.17*A*g; P_=[(c[0]+u*w,CY-a*.5-.025,c[2]-.20*a-.07*A*g*mood*(1-u*u)) for u in np.linspace(-1,1,16)]; move(s.m,tube(P_,.030*A*g,8)[0]); show(s.m,k>.34)
        show(s.p,pud>.05); s.p.location=(s.x,CY,SH+.004); s.p.scale=(max(pud,.01),max(pud,.01)*.92,1.)
def build():
    global c1,c2,fr,hot,drip
    room(wall=8.2,bg="#6FA0E8",wtex="wall",frames=False); box("wall",(0,8.4,17.6),(48,.4,14),mat("wall"),0,uvs=.14); lights(2700,820,size=5); board(10.6,7.0)
    st=mat("steel","#D3DDE6",.34,metal=.45,spec=.9,coat=.4,emit=.07); box("st",(-SX,0,SH/2),(SW,SD,SH),st,.09); [lathe("riv",[(0,0),(.13,0),(.11,.045),(.05,.07),(0,.075)],mat("rivet","#AEBAC6",.25,metal=.8),24).__setattr__("location",(-SX+a*(SW/2-.28),b*(SD/2-.28),SH)) for a in(-1,1) for b in(-1,1)]; box("wd",(SX,0,SH/2),(SW,SD,SH),mat("walr",rough=.5,tex="walnut",rep=(.35,1.),coat=.25),.09)
    c1,c2=Cube(-CX),Cube(CX); fr=[Friend("yellow",-2.35,4.1,.35,FR/.72*.80,lean=.18),Friend("pink",2.35,4.1,.35,FR/.72*.80,lean=-.18)]
    hot=Swarm("hot",64,mat("hot","#FF4200",.4,emit=.55)); drip=Swarm("drip",20,drop_m())
def steam(t,x0,cx,sg,n,a,b,c,d,speed,seed):
    """dots of heat on the front of a block: out of the friend between a and b, into the ice between c and d"""
    P=[]; R=[]
    for i in range(n):
        u0=a+(b-a)*rnd(i,1+seed); T=.55+.25*rnd(i,2+seed); tx=x0+sg*(rnd(i,3+seed)*2.60*speed+.05); z=.12+.38*rnd(i,4+seed); v=t-u0
        if v<0: continue
        p0=np.array([x0+(rnd(i,5+seed)-.5)*.9,-.2-FR*1.02,SH+.35+.5*rnd(i,6+seed)]); p1=np.array([x0+(rnd(i,5+seed)-.5)*1.1,FRONT-.05,SH+.02]); p2=np.array([tx,FRONT-.05,z])
        q=c+(d-c)*rnd(i,7+seed); T2=.45+.2*rnd(i,8+seed); w=t-q
        if w<0: k=min(1.,v/T); p=p0+(p1-p0)*min(1,2*k) if k<.5 else p1+(p2-p1)*sm(k,.5,.5); p=p+np.array([.03*math.sin(5*t+i),0,.025*math.cos(4*t+2*i)]); r=.088
        else:
            k=w/T2
            if k>1.: continue
            e0=np.array([cx+(rnd(i,9+seed)-.5)*1.1,FRONT-.05,SH+.02]); e1=np.array([e0[0],CY-A*.45,SH+.25]); p=p2+(e0-p2)*min(1,k/.6) if k<.6 else e0+(e1-e0)*(k-.6)/.4; r=.088*(1-.5*max(0,k-.6)/.4)
        P.append(tuple(p)); R.append(r)
    return P,R
def pose(t):
    u=max(0.,min(1.,(t-M0)/(M1-M0))); k=lerp(1.,.06,u*u*(3-2*u)) if u>0 else 1.; k2=1-.07*sm(t,M0,M1-M0+1.)
    look1=(.9,.1) if steel-.2<t<wood_ else (.9,0) if which-.2<t<go and int(t*1.1)%2==0 else (0,-.1); look2=(-.9,.1) if t>first_+.6 else (-.9,0) if which-.2<t<go and int(t*1.1)%2 else (0,-.1)
    h1=hop(t,.06,.42,.55)+hop(t,steel-.06,.46,.85); h2=hop(t,.16,.42,.55)+hop(t,wood_-.06,.46,.85); bl=lambda s0:any(abs(t-b-s0)<.07 for b in(3.2,5.1,7.9,10.3,12.7,15.5,18.1,20.9,22.8))
    c1.pose(t,k,min(h1,9),.98*sm(t,M0+.2,M1-M0) ,look1,.7 if t<sit else .2 if t<M0 else -.9,bl(0)); c2.pose(t,k2,min(h2,9),.80*sm(t,M0+.6,2.4),look2,.8 if t<first_ else 1.,bl(.5))
    for c,h in((c1,h1),(c2,h2)): h>50 and [show(o,False) for o in [c.o,c.i,c.m,c.p]+[q for e in c.e for q in e[:2]]] or h<=50 and [show(q,True) for e in c.e for q in e[:2]]
    for i,f in enumerate(fr):
        sg=(-1,1)[i]; s0=np.array([sg*2.35,4.1,.35]); s1=np.array([sg*FX,-.2,SH+FR*.97]); v=sm(t,J0,J1-J0); p=s0+(s1-s0)*v+np.array([0,0,2.1*math.sin(math.pi*v)]); cold=i==0 and feels-.15<t<keeps
        if cold: p[0]+=.035*math.sin(62*t); p[2]+=.012*math.sin(75*t)
        lk=(0,0,1.4) if t<sit else (sg*CX,CY,SH+.5) if t>pushes else (0,-9,2.)
        f.pose(t,tuple(p),f.see(lk),(.9 if t<feels-.15 or t>keeps else -.85) if i==0 else 1.,hop(t,.12+.1*i,.4,.3)+(hop(t,keeps+.5,.42,.35) if i else 0)+(hop(t,first_+.35,.4,.3)),[b+.37*i for b in(1.4,4.2,7.1,10.0,13.2,16.4,19.6,22.0)],turn=sg*-.18*(1-v)+sg*-.10*v)
    P1,R1=steam(t,-FX,-CX,1.,44,pulls-.15,pulls+1.5,pushes-.1,M1-.5,1.,0); P2,R2=steam(t,FX,CX,-1.,7,pulls+.3,pulls+2.2,pushes+.9,M1+2.5,.34,50); hot.set(P1+P2,R1+R2 if P1+P2 else .05)
    D=[];Z=[]
    if M0+.3<t<M1+.2:      # drops run off the edge
        for i in range(14):
            p=.7+.5*rnd(i,31); v=(t/p+rnd(i,32))%1*p
            if v<.55: D.append((-CX+(rnd(i,33)-.5)*1.3,FRONT-.06-.1*v,SH-4.5*v*v)); Z.append(.05+.03*rnd(i,34))
    drip.set(D,Z if D else .05)
    for n,x in(("S",-SX),("W",SX)): anchor(n,(x,FRONT,SH*.50))
    anchor("c1",(-CX,CY-A/2,SH+A*1.0)); anchor("c2",(CX,CY-A/2,SH+A)); anchor("f1",tuple(fr[0].at)); anchor("f2",tuple(fr[1].at)); anchor("l",(-1,0,1)); anchor("r",(1,0,1))
    el=math.radians(31); T_=np.array([0.,0.,1.25]); D_2=27.; z=sm(t,pushes-.2,1.)*(1-sm(t,keeps-.2,.8)); camera(tuple(T_+D_2*np.array([.02*math.sin(t*.45),-math.cos(el),math.sin(el)])),(0.,0.,1.25-.10*z),8.55-.28*sm(t,0,4.)-.20*z)
if __name__=="__main__": build(); run(pose)
