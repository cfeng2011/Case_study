"""267 to 306 s: the big scale in space: all ants against the Moon, then against the Earth. Earth radius .75; the ants at their real size (600 kg per cubic meter)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
from party import Scales,step
RE=.75; rb=lambda n: RE*(vol(n)*3/4/math.pi)**(1/3)/6.371e6
CAM=[(267,.62),(268.2,.74),(269.5,3.5),(271,3.9),(283.6,4.2),(285.1,9.8),(287,10.4),(299.6,11.0),(302.5,13.2),(306,15)]
T0,TA,TM,MV,OFF,TE,TIP=268.95,269.75,271.3,282.03,284.35,285.55,300.03
def build():
    global Sc,AB,Mn,E_,C
    space(n=330,y=34,w=24,h=15); area("fill",(4,-9,3),(0,0,1.5),6,420,"#BFD6FF"); area("top",(-6,-5,10),(0,0,1),6,700,"#FFF0DA"); Sc=Scales((0,0),2.4,1.30,.95); AB=AntBall(2600); Mn=Planet("moonx",rough=.8,coat=0.); E_=Planet("earth"); C=Cat()
def sit(pan,r,kS,rp=1.30):
    """the middle of a ball with radius r in a dish whose lowest point is pan"""
    b=pan[2]+r; q=rp*.97*kS
    if r>q: b=max(b,pan[2]+.175*kS+math.sqrt(r*r-q*q))
    return (pan[0],pan[1]-.0,b)
def pose(t):
    n=NN(t,.7); r=rb(n); kS=lerp(.40,1.,back((t-284.5)/.7,1.6) if t>284.5 else 0.); z0,sq,on=land(t,T0,7.); sq=sq if t<270 else 1.
    R=2.**(n-math.log2(5.972e24/M0)); th=.16*(step(t,TA)-2*step(t,TM)+2*step(t,MV)-step(t,OFF)*.0-2*step(t,TE)+2*step(t,TIP,6.2,2.4))+(.16*.55*min(R,.56) if 290<t<TIP else 0.)
    p=Sc.pose(-th,0.,on)[::-1]; Sc.root.scale=(kS,kS,kS*sq); Sc.root.location=(0,0,z0-.0); W=[(a*kS,b*kS,c*kS*sq+z0) for a,b,c in p]
    # the ball of ants waits in the air until the scale is there
    c=sit(W[1],r,kS); air=(-.96,0,1.25); u=sm(t,269.25,.5); at=tuple(mix3(air,c,u**2)) if t<270 else c; AB.pose(t,at,r,.095)
    # Moon
    rm=RE*1737.4/6371; zm,_,om=land(t,TM,5.); uo=max(0,(t-OFF)/.8); mm=sit(W[0],rm,kS); mp=(mm[0]+uo*3.2,mm[1]+uo*1.,mm[2]+zm+(3.2*uo-1.0*uo*uo if uo>0 else 0)+hop(t,MV+.05,.45,.22)); Mn.pose(t+1.1,mp,rm,-1.2+.05*t,.1,(-1,.1) if t>273 else (0,-.3),lerp(.9,-1.,sm(t,MV+.1,.25)),on=om and uo<1.2)
    # Earth
    ze,sqe,oe=land(t,TE,9.,.5); me=sit(W[0],RE,kS); j=hop(t,TIP+.04,.62,.95); E_.pose(t,(me[0],me[1],me[2]+ze+j),RE,-.5+.10*(t-285),.18,(-1.,.25 if t<300.2 else .05),lerp(1.,-1.,sm(t,TIP+.05,.2)) if t<300 else -1.,closed=False,on=oe,sq=sqe,big=1+.14*sm(t,TIP,.15)*(1-sm(t,304.4,.5)))
    w=wide_(CAM,t); z=1-sm(t,268.2,1.5); cz=lerp(lerp(.80,2.20,sm(t,283.8,1.4)),1.27,z); cx=lerp(0.,-.96,z); q=quake(t,(T0,TE),w)*.8; e=math.radians(7); D=w*2.2; shoot((cx,-D*math.cos(e),cz+D*math.sin(e)+q),(cx,0,cz+q),w,.05,200)
    kc=lerp(.045,.030,sm(t,285,1))*w if t>268 else .045*w; C.pose(t,(at[0],at[1]-.0,at[2]+r*.985),kc,0,(.9*sm(t,271,.4)*(1-sm(t,287.,1)),-.2),closed=(291.8<t<293.6) or (295.2<t<296.6))
    for nme,pp in dict(cat=(at[0],0,at[2]+r+kc*2.1),ball=at,ballr=(at[0]+r,0,at[2]),moon=(mp[0],0,mp[2]+rm),earth=(me[0],0,me[2]+RE),earthb=(me[0],0,me[2]-RE),pivot=(0,0,1.9*kS)).items(): anchor(nme,pp)
if __name__=="__main__": build(); run(pose)
