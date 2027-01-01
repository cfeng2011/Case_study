"""171 to 213 s: the heap grows through the clouds and becomes higher than Mount Everest. 1 unit = 100 m."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
h_=lambda n: high(n)/100; CAM=[(171,36),(175,46),(180,74),(186.4,118),(192,180),(198,270),(204,430),(208,520),(213,690)]; EV=203.93
def mount(name,R,Hh,seed,m,n=(46,110),rough=.30):
    rg=np.random.default_rng(seed); A=np.arange(n[1])/n[1]*math.tau; ph=rg.uniform(0,6.3,8); V=[(0,0,Hh)]
    def z(r,a): q=sum(np.sin(k*a+ph[k]+2.5*r*math.sin(k))/ (1+.25*k) for k in range(2,8)); return Hh*((1-r)**1.25*(1+rough*q*r*(1-r)*2.6)+.018*math.sin(23*r+5*a)*(1-r)*r*3)
    for r in np.linspace(0,1,n[0])[1:]: V+=[(R*r*math.cos(a)*(1+.10*math.sin(3*a+ph[1])+.06*math.sin(7*a+ph[2])),R*r*math.sin(a)*(1+.10*math.sin(3*a+ph[1])+.06*math.sin(7*a+ph[2])),max(-.5,z(r,a))) for a in A]
    k=n[1]; F=[(0,1+i,1+(i+1)%k) for i in range(k)]+[(1+j*k+i,1+(j+1)*k+i,1+(j+1)*k+(i+1)%k,1+j*k+(i+1)%k) for j in range(n[0]-2) for i in range(k)]; return crisp(mesh(name,V,F,m),28)
def build():
    global H,C,EF,ev,cl,pl
    reset("#8FCBFF",.80,expo=.06); sun("sun",(.45,.80,-.95),4.0,5,"#FFF1D8"); rg=np.random.default_rng(21); mesh("land",[(-9000,-2500,-.3),(9000,-2500,-.3),(9000,9000,-.3),(-9000,9000,-.3)],[(0,1,2,3)],mat("land","#7DBF5B",.95,spec=.1)); snow=[(0.,"#6FB04F"),(.26,"#6F9458"),(.42,"#66748A"),(.60,"#7E8BA0"),(.68,"#F6FAFF"),(1.,"#FFFFFF")]; ms=rampmat("hm",snow,noise=.22,scale=7.)
    B=[mount("m%d"%i,1.,1.,40+i,ms,(26,64)) for i in range(5)]; [show(o,False) for o in B]
    for i in range(64):
        y=rg.uniform(70,1500); x=rg.uniform(-1,1)*(90+y*1.1); 
        if abs(x)<60 and y<120: continue
        o=put(B[i%5].copy()); show(o,True); hh=rg.uniform(7,16)*(1+y/420); o.location=(x,y,-.3); o.scale=(hh*rg.uniform(1.3,1.9),hh*rg.uniform(1.3,1.9),hh); o.rotation_euler=(0,0,rg.uniform(0,6.3))
    w=mat("lake","#3E93D6",.15,spec=.6); [setattr(q,"scale",(s,s*.45,1)) or setattr(q,"location",(x,y,-.2)) for x,y,s in((-34,-6,10),(62,28,24),(-120,40,46),(190,-60,60),(-260,-90,80)) for q in(lathe("lk",[(0,0),(1,0)],w,40),)]; lf=mat("wood","#3F8F4A",.95)
    V=[];F=[]      # woods: many small balls in one object
    for i in range(520):
        d=rg.uniform(20,420)**1.; a=rg.uniform(0,math.tau); x,y=d*math.cos(a),d*math.sin(a)*.8; r=rg.uniform(.5,1.0)*(1+d/90); k=len(V); V+=[(x+r*math.sin(p)*math.cos(q),y+r*math.sin(p)*math.sin(q),.8*r*math.cos(p)) for p in(.05,.6,1.1,1.57) for q in np.arange(8)/8*math.tau]; F+=[(k+j*8+e,k+(j+1)*8+e,k+(j+1)*8+(e+1)%8,k+j*8+(e+1)%8) for j in range(3) for e in range(8)]
    mesh("woods",V,F,lf); H=Heap(4200,scale=26.); cl=clouds([(a,b,c,d) for a,b,c,d in((-22,6,17.,2.2),(24,16,19,2.6),(-52,34,20,3.4),(58,48,22,4.),(-15,40,23,3.2),(96,20,21,4.2),(-98,60,24,5),(-150,10,23,5),(160,70,26,6),(30,90,27,5),(-60,120,30,6.),(-230,90,30,8),(250,110,32,8),(120,-20,20,4.),(-90,-22,20,3.6))]+[(-2600+i*420,5200,rg.uniform(500,1000),rg.uniform(60,110)) for i in range(13)])
    ev=group("everest",[mount("ev",96.,88.5,7,rampmat("evm",[(0.,"#4F5D73"),(.24,"#5D6C84"),(.50,"#74839B"),(.60,"#EDF4FF"),(1.,"#FFFFFF")],noise=.20,scale=6.),(60,150),.42)]); EF=Face(eye=.72); EF.g.parent=ev; C=Cat(); wt=mat("plw","#FFFFFF",.35,coat=.4); rd=mat("plr","#F2404F",.4); pl=group("plane",[ball("pb",(0,0,0),1.,wt,28,(3.4,.52,.52)),box("pw",(-.1,0,-.05),(1.0,6.4,.10),wt,.04),box("pt",(-2.9,0,.15),(.6,2.3,.08),rd,.03),box("pf",(-2.95,0,.65),(.7,.10,1.2),rd,.03)])
def pose(t):
    n=NN(t); h=h_(n); R=1.732*h; H.pose(t,R,h,(0,0,0),R*.050); z,sq,on=land(t,EV,330.,.5); R0=h_(68)*1.732; ex=R0+66.; ev.location=(ex,20,z-.5); ev.scale=(1/math.sqrt(sq),1/math.sqrt(sq),sq); [show(o,on) for o in party_all(ev)]; EF.pose(t,(0,-51.,39.),11.,(-1,.25),lerp(.9,-.9,sm(t,207.0,.4)),on=on,w=.7)
    w=view(t,CAM,lerp(6.,8.,sm(t,186,20)),lerp(.175,.185,sm(t,186,16)),1.7,.14*sm(t,201,3.)-.05*sm(t,207,6),shake=(EV,)); top=H.top(h)[2]; kc=.030*w; C.pose(t,(0,0,top-.006*w),kc,0,(.9*sm(t,203.6,.3)*(1-sm(t,208,1)),.0),closed=(174<t<178) or (195<t<199))
    for i,o in enumerate(cl[:15]): o.location.x+=0; o.rotation_euler=(0,0,0)
    u=(t-196.5)/10.; on2=0<u<1; pz=106.; x=lerp(-1,1,u); py=-60.+0*u; pl.location=(x*lerp(210,330,u),-40-120*math.exp(-((x)/.22)**2)*.45,pz+6*math.sin(t*2)); pl.rotation_euler=(.25*math.sin(x*3.),0,.55*math.sin(x*math.pi)*-.6); k=5.2; pl.scale=(k,k,k); [show(o,on2) for o in pl.children]
    for nme,p in dict(heap=(0,0,top),cat=(0,0,top+kc*2.1),everest=(ex,20,92),plane=tuple(pl.location),side=(R,0,0)).items(): anchor(nme,p)
if __name__=="__main__": build(); run(pose)
