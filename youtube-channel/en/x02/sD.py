"""132 to 171 s in New York: lighter than the ants are the Empire State Building, the Great Pyramid, and soon everything is under them. 1 unit = 10 m."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
h_=lambda n: high(n)/10; CAM=[(132,29),(135.3,104),(141,108),(147,117),(152,138),(158,165),(165,235),(171,330)]; PYR=152.95; EX,EY=25.,7.
def build():
    global H,C,F_,PF,pyr,esb
    reset("#9CD2FF",.80,expo=.06); sun("sun",(.45,.80,-.95),4.0,5,"#FFF1D8"); rg=np.random.default_rng(12); mesh("water",[(-4000,-900,-.5),(4000,-900,-.5),(4000,6000,-.5),(-4000,6000,-.5)],[(0,1,2,3)],mat("water","#3E93D6",.25,spec=.5)); prism_=lambda n,P,z,m: mesh(n,[(x,y,z) for x,y in P],[tuple(range(len(P)))],m,smooth=False)
    prism_("island",[(-86,-44),(-60,-58),(0,-66),(60,-58),(86,-42),(104,120),(112,420),(-112,420),(-104,120)],0,mat("street","#AEB9C8",.9)); mesh("quay",*tube([(-86,-44,-.1),(-60,-58,-.1),(0,-66,-.1),(60,-58,-.1),(86,-42,-.1),(104,120,-.1)],.9,8),mat("quay","#8E99AA",.9)); prism_("park",[(-15,-34),(13,-34),(13,17),(-15,17)],.05,mat("lawn","#7CC257",.95))
    cols=("#F2D9B8","#E3EAF2","#D7A98C","#BFD3E8","#F0C4B4"); M=[mat("bd%d"%i,c,.8,tex="windows",emit=.02) for i,c in enumerate(cols)]; L=[]
    for i in range(-12,13):
        for j in range(-6,40):
            x,y=i*8.2+rg.uniform(-.3,.3),j*9.+rg.uniform(-.3,.3)
            if abs(x)>84+max(0,y)*.14 or y<-50+.12*abs(x) or(-18<x<16 and -37<y<20) or(abs(x-EX)<11 and abs(y-EY)<9) or (EX-9<x<EX+12 and y<EY and y>-30 and False) or(-66<x<-26 and -27<y<13): continue
            hm=(1.6,4.4) if y<-4 else (3.,9.) if y<22 else (7.,24.) if y<80 else (9,30); h=rg.uniform(*hm)
            if x>14 and y<EY: h=min(h,3.+.04*abs(y-EY))
            a,b=rg.uniform(4.6,6.3),rg.uniform(5.,6.8); k=int(rg.integers(5)); L.append((x,y,0,a,b,h,k))
            if h>9 and rg.uniform()<.6: L.append((x,y,h,a*.66,b*.66,h*rg.uniform(.12,.3),k))
    boxes("city",L,M,.27); g=mat("bdg","#57A84E",.9); tr=mat("tk","#7A5236",.9)
    for i in range(26): x,y=rg.uniform(-14,12),rg.choice([rg.uniform(-33,-20),rg.uniform(10,16)]); [ball("tr",(x+dx,y,1.5+dz),r,g,12) for dx,dz,r in((0,0,1.),(.7,-.3,.7),(-.6,-.2,.75))]
    w=mat("esb","#F3E6C8",.75,tex="windows",emit=.05); esb=group("esb",[boxes("e",[(0,0,0,13.5,9,5.,0),(0,0,5,11,7.6,6,0),(0,0,11,8.6,6.2,21,0),(0,0,32,6.4,5,3,0),(0,0,35,4.2,3.6,3,0)],[w],.30),lathe("em",[(1.25,38),(1.15,40.5),(.5,41.2),(.22,42),(.10,45.5),(0,45.5)],mat("esm","#DDE4EC",.35,metal=.5),20)]); esb.location=(EX,EY,0); F_=Face(eye=.80); H=Heap(3400,scale=24.)
    st=mat("pyr","#F0C667",.9); V=[];F=[]; s=12; a=11.5; hh=14.6      # steps
    for i in range(s): q=a*(1-i/s); q2=a*(1-(i+1)/s)+.0; z0,z1=hh*i/s,hh*(i+1)/s; k=len(V); V+=[(x*q,y*q,z) for z in(z0,z1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]; F+=[(k+j,k+(j+1)%4,k+4+(j+1)%4,k+4+j) for j in range(4)]+[(k+4,k+5,k+6,k+7)]
    pb=mesh("pb",V,F,st,smooth=False); PF=Face(eye=.72); pyr=group("pyr",[pb,PF.g]); C=Cat(); clouds([(-120+i*62+rg.uniform(-15,15),620,rg.uniform(95,190),rg.uniform(11,17)) for i in range(-5,10)]+[(-560,900,210,24),(620,900,230,24)])
def pose(t):
    n=NN(t); h=h_(n); R=1.732*h; H.pose(t,R,h,(0,0,0),R*.058); k=int(t/STEP+1e-6)
    sad=sm(t,138.1,.3); up=sm(t,160.5,6); F_.pose(t,(EX,EY-3.45,26.5),1.95,(-1.,-.35-.3*up),lerp(.9,-1.,sad),on=True,w=.75); j=hop(t,138.0,.35,1.2); esb.scale=(1,1,1+.02*math.sin(t*2.)+.012*j); esb.rotation_euler=(0,.012*math.sin(t*1.3),0)
    z,sq,on=land(t,PYR,90.); px=-(h_(51)*1.732+15.5); pyr.location=(px,-9,z); pyr.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq); [show(o,on) for o in party_all(pyr)]; PF.pose(t,(0,-8.4,5.0),1.75,(.9,.35),lerp(.8,-.9,sm(t,153.9,.4)),on=on,w=.7)
    w=view(t,CAM,lerp(15,20,sm(t,150,18)),lerp(.215,.175,sm(t,146,10)),1.6,lerp(.0,.10,sm(t,132.6,3)*(1-sm(t,149,3.2)))-.06*sm(t,150,3)*(1-sm(t,158,8)),shake=(PYR,))
    top=H.top(h)[2]; kc=.030*w; C.pose(t,(0,0,top-.02*w*.3),kc,0,(.8*(1-sm(t,149,1))-.8*sm(t,152.6,.2)*(1-sm(t,157,1)),-.2),closed=143.9<t<147.8)
    for nme,p in dict(heap=(0,0,top),cat=(0,0,top+kc*2.1),esb=(EX,EY,46),pyr=(px,-9,15.5),side=(R,0,0)).items(): anchor(nme,p)
if __name__=="__main__": build(); run(pose)
