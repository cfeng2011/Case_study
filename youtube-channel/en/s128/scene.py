"""The same jump on five worlds, in real time: 3.13 m/s off the ground (half a meter on Earth). 1 m = US units; planets and friends are not to scale."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3"); sys.path.insert(0,D_)
from onebox import *
import party; party.RX=-.06
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
V0=math.sqrt(2*9.81*.5); G=(24.79,9.81,1.62,.62,.0002); N=5; C=N-1; US=.625; RP=.69; RF=.36; ZP=-2.52; LX=[-3.06+1.53*i for i in range(N)]; PIT=math.radians(2.5)
def J(): return Q("go")+.25
def height(i,t):
    """meters above the ground"""
    u=t-J(); return 0. if u<=0 else max(0.,V0*u-G[i]*u*u/2) if u<2*V0/G[i] else 0.
def land(i): return J()+2*V0/G[i]
def build():
    global F,pl,st,marks
    reset("#131E52",.70,expo=.15); sun("sun",(.45,.85,-.55),3.6,5,"#FFF4E0"); area("fill",(5,-9,2),(0,0,0),7,360,"#BFD6FF"); st=group("stars",stars(420,6,24,10,30)); pl=[]
    for i,(k,rot) in enumerate(zip(("jup","earth","moonx","pluto","comet"),(-.5,-1.05,.9,-math.pi/2,.4))):
        o=globe(RP,mat("p_"+k,rough=.75,tex=k,spec=.2),56); o.location=(LX[i],0,ZP); o.rotation_euler=(.18 if i<C else 0,0,rot)
        if k=="comet":
            V=np.array([v.co for v in o.data.vertices]); n=V/np.linalg.norm(V,axis=1)[:,None]; f=.92+.13*np.sin(n[:,0]*4+1)*np.sin(n[:,1]*5+2)+.07*np.sin(n[:,2]*9+n[:,0]*6); W_=V*f[:,None]*np.array([.80,.80,.78]); side=n[:,0]; W_[:,0]*=1+.25*np.abs(side); W_[:,2]*=1-.32*np.exp(-(W_[:,0]/.16)**2); W_*=1.12; move(o,W_)
        pl.append(o)
    F=[Friend(k,LX[i],0,ZP+RP+RF-.02-(.08 if i==C else 0),RF,lean=.2*(-1)**i) for i,k in enumerate(("orange","green","blue","pink","yellow"))];
    marks=[(mesh("mk",*tube([(0,0,0),(0,0,1)],.030,10),m),mesh("mc",*tube([(-.17,0,0),(.17,0,0)],.030,10),m)) for m in [mat("mk"+k,SKIN[k],.5,emit=.55) for k in("orange","green","blue","pink","yellow")]]
def cam(t):
    """where the picture is centered: down here, then up behind Yellow"""
    c0=.42; a=Q("nev")-.40; u=sm(t,a,1.15); z=F[C].p[2]+height(C,t)*US-.42; return c0*(1-u)+z*u
def pose(t):
    j=J(); zc=cam(t); st.location=(0,0,.93*(zc-.42)); tops=[land(i) for i in range(C)]
    for i,f in enumerate(F):
        h=height(i,t); air=t>j and(i==C or t<land(i)); f.h.scale=f.m.scale=(1,1,1); cr=sm(t,j-.30,.24)*(1-sm(t,j-.03,.06)); ld=0. if i==C or t<land(i) else math.exp(-(t-land(i))*7)*math.cos((t-land(i))*16); sq=1-.26*cr-(.16*ld)+(.14*(1-sm(t,j,.35)) if air else 0)
        y=F[C].p[2]+height(C,t)*US; me=f.p[2]+h*US; look=(0,.5) if air else ((.75 if LX[i]<2.4 else 0),max(-1,min(1,(y-me)*.5))) if t>j else (.25*math.sin(t*1.3+i),.1)
        if i==C: look=(-.5,-.9) if t<j+1.2 and t>j else (-.3,-1) if air and t<Q("nev") else (0,0) if air else look
        m=1. if t<j+.3 else (-.3 if i==0 and t<j+2.5 else 1.); 
        if i==C and t>Q("com")+1.0: m=-1.
        bl=any(abs(t-b-.37*i)<.07 for b in(.9,3.1,8.,11.9,15.5)); f.pose(0.,(f.p[0],f.p[1],me+(hop(t,.3+.13*i,.34,.16) if t<2 else 0)),look,m,0.,(),1. if bl or cr>.6 else 0.); f.h.rotation_euler=f.m.rotation_euler=(0,0,0); base=Vector((f.p[0],f.p[1],me-RF))
        if abs(sq-1)>.002: tilt(f,Matrix.Translation(base)@Matrix.Diagonal((1/math.sqrt(sq),1/math.sqrt(sq),sq,1))@Matrix.Translation(-base))
        if i==C and t>Q("com")+.6: a=.9*sm(t,Q("com")+.6,1.5)*math.sin((t-Q("com")-.6)*1.1); pv=Vector((f.p[0],0,me)); tilt(f,Matrix.Translation(pv)@Matrix.Rotation(a,4,"Y")@Matrix.Translation(-pv))
        g0=f.p[2]-RF; top=V0**2/2/G[i]*US if i<C else 99.; cur=min(top,h*US) if t<j+V0/G[i] else top; bar,cap=marks[i]; on=t>j+.02; bx=LX[i]+RF+.13 if i<C else LX[i]-RF-.13
        for o in(bar,cap): show(o,on)
        bar.location=(bx,0,g0); bar.scale=(1,1,max(.001,cur)); cap.location=(bx,0,g0+cur)
        anchor(f"n{i}",(LX[i],0,ZP-RP-.25)); i<C and anchor(f"a{i}",(LX[i],0,g0+top+2*RF+.66))
        if i==C: anchor("ye",(f.p[0],0,me))
    x=lerp(0.,LX[C],sm(t,Q("nev")-.40,1.15)); w=lerp(7.9,3.9,sm(t,Q("nev")-.25,1.3)); e=np.array([0,-math.cos(PIT),math.sin(PIT)]); cc=np.array([x if False else lerp(0.,LX[C],sm(t,Q("nev")-.40,1.15)),0,zc]); camera(tuple(cc+e*26),tuple(cc),w)
if __name__=="__main__": build(); run(pose)
