"""213 to 267 s: the ants spread over the whole Earth. Earth radius 1."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ants import *
US=(math.radians(-98),math.radians(39)); J,K=44,150; NA=3400
CAM=[(213,1.5),(216,2.0),(220,3.0),(225,4.1),(232,4.75),(267,4.95)]
def build():
    global E_,Mn,C,sh,sw,u_,a_,edge,yaw,ph,sz,B0
    space(n=320,y=40,w=22,h=13); area("fill",(3,-6,1),(0,0,0),5,90,"#BFD6FF"); E_=Planet("earth"); Mn=Planet("moonx",rough=.8,coat=0.); C=Cat(); rg=np.random.default_rng(9); A=np.arange(K)/K*math.tau; edge=lambda a: .10*np.sin(3*a+.6)+.07*np.sin(5*a+2.1)+.05*np.sin(11*a+4)+.03*np.sin(19*a+1)
    sh=mesh("shell",np.zeros((J*K,3)),[(j*K+i,(j+1)*K+i,(j+1)*K+(i+1)%K,j*K+(i+1)%K) for j in range(J-1) for i in range(K)],antmat("shm",15.)); sw=swarm("sw",NA,ant("sa")); u_=rg.uniform(0,1,NA); a_=rg.uniform(0,math.tau,NA); yaw=rg.normal(0,.5,NA); ph=rg.uniform(0,6.3,NA); sz=rg.uniform(.85,1.2,NA)
    c=np.array([math.cos(US[1])*math.cos(US[0]),math.cos(US[1])*math.sin(US[0]),math.sin(US[1])]); e=unit(np.cross((0,0,1.),c)); B0=np.stack([e,np.cross(c,e),c],1)      # columns: east, north, up at the place where it starts
def turnz(t): return lerp(-.30,-1.42,sm(t,226,12))+lerp(0,-.9,sm(t,241,26))
def pose(t):
    n=NN(t,.75); f=min(1.,2.**(n-80)); R=np.array((Matrix.Rotation(turnz(t),3,"Z"))) ; R=np.array(Matrix.Rotation(.18,3,"X"))@R; M=R@B0; Ac=np.arange(K)/K*math.tau; thc=lambda q: np.arccos(np.clip(1-2*f*q,-1,1)); fe=(1-f)**.7
    g=(np.linspace(0,1,J))[:,None]; th=np.minimum(thc(1.)*np.minimum(1,g*1.03)*(1+fe*edge(Ac)[None,:]),math.pi*.9999); th[0]=1e-4; lift=.030+.012*sm(t,240,20); rad=1+lift*(1-np.clip(g,0,1)**14*1.9*(f<.999))+0*th; rad=rad+.008*np.sin(9*th+2*np.sin(3*Ac)[None,:])*(1-g**14); V=np.stack([np.sin(th)*np.cos(Ac),np.sin(th)*np.sin(Ac),np.cos(th)],-1)*rad[...,None]; move(sh,(V.reshape(-1,3)@M.T)); on=t>213.
    s=.050+.040*f**.5; area_=4*math.pi*f; m=min(NA,int(2.3*area_/s**2*.9)+6); tq=np.minimum(thc(u_)*(1+fe*edge(a_))*.985,math.pi); P=np.stack([np.sin(tq)*np.cos(a_),np.sin(tq)*np.sin(a_),np.cos(tq)],1)@M.T; yw=yaw+.35*np.sin(t*1.0+ph*3); S_=sz*s; S_[m:]=1e-5; S_[P[:,1]>.35]=1e-5; set_(sw,P*(1+lift*.95+s*.05*np.abs(np.sin(t*2.6+ph)))[:,None],np.stack([np.sin(yw),-np.cos(yw),0*yw],1),P*.8+np.array([0,-.18,.36]),S_)
    fr=sm(t,214.3,.4); cov=sm(t,236.6,1.2); man=sm(t,248.0,.3)*(1-sm(t,251.6,.5)); lk=(lerp(0,-.9,fr)*(1-sm(t,232,6)),lerp(0,.8,fr)*(1-sm(t,232,8))) if t<239.5 else ((0,-.2) if man>.5 else (.95*math.sin((t-240)*1.1)*(t<262),.15)); shake_=.02*math.sin(t*38)*(sm(t,239.9,.1)*(1-sm(t,241.2,.4))); E_.pose(t,(shake_,0,0),1.,turnz(t),.18,lk,lerp(.9,-1.,sm(t,214.6,.5)),closed=240.0<t<240.35,lift=.035*sm(t,233,6)+.01*sm(t,240,20),big=1+.14*man)
    w=wide_(CAM,t); z=1-sm(t,213,8); cz=lerp(.13,.60,z); cx=lerp(.0,-.34,z)+.28*sm(t,254,4); e=math.radians(8); D=9.; shoot((cx,-D*math.cos(e),cz+D*math.sin(e)),(cx,0,cz),w,.1,200)
    mu=sm(t,254.5,2.6); Mn.pose(t+1.3,(lerp(3.4,1.72,mu),1.2,.62),.272,t*.05-1.2,.1,(-1,-.15),lerp(.3,-.8,sm(t,258,.6)),on=t>253.5)
    top=1+lift*sm(t,229,3)+.01; kc=.030*w; C.pose(t,(0,-.02,top-.01),kc,0,(-.8*(1-sm(t,233,2)),-.3),closed=(243.5<t<247.5),on=t>214)
    for nme,p in dict(cat=(0,0,top+kc*2.1),earth=(0,-1,0),top=(0,0,1.03),moon=(lerp(3.4,1.72,mu),1.2,.95),us=tuple((M@np.array([0,0,1.05])))).items(): anchor(nme,p)
if __name__=="__main__": build(); run(pose)
