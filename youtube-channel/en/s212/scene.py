"""Two paper rolls on a bathroom wall, one half as wide as the other: how much paper is left? Two balls of the same speed run around the first and the last turn."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
go,widh,how,half_,no,only,outer,one,long_,sheets,thirty,looks,empty=[Q(k) for k in("go","widh","how","half_","no","only","outer","one","long_","sheets","thirty","looks","empty")]
R0,RB,RS=2/3,2.0,1.0; BX,SX,ZR=-2.02,2.16,2.02; YAW=-.36; W=1.7; GA,GB=one+.12,one+2.62      # when the two balls run
UA,UB=looks+.55,empty+.55      # the small roll runs empty
class Roll:
    N=128
    def __init__(s,name,x,r):
        s.x=x; s.r=r; n=s.N; a=np.arange(n)/n*math.tau; s.c=np.stack([np.cos(a),np.sin(a)],1); pm=mat("paper","#FFFEFA",.95,spec=.1,sheen=.2,emit=.16); s.face=mesh(name+"f",np.zeros((2*n,3)),[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat("rollend",rough=.95,tex="rollend",spec=.05,emit=.14),np.zeros((4*n,2)),smooth=False); s.side=mesh(name+"s",np.zeros((2*n,3)),[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],pm)
        s.tube=lathe(name+"t",[(R0-.055,-W/2-.03),(R0,-W/2-.03),(R0,W/2+.03),(R0-.055,W/2+.03),(R0-.055,-W/2-.03)],mat("card","#B98352",.9,spec=.1),64); s.tube.rotation_euler=(math.pi/2,0,0); s.m=30; s.tail=mesh(name+"p",np.zeros((2*s.m,3)),[(i,i+1,s.m+i+1,s.m+i) for i in range(s.m-1)],mat("sheet",rough=.95,tex="sheet",spec=.05,rep=(1,1),emit=.14),np.zeros((4*(s.m-1),2)))
        ch=mat("chrome","#DCE4EE",.15,metal=.95); rod=lathe(name+"r",[(0,-W/2-.30),(.13,-W/2-.30),(.15,-W/2-.26),(.15,1.5),(0,1.5)],ch,28); rod.rotation_euler=(-math.pi/2,0,0); rod.location=(0,0,R0-.06-.15); pl=lathe(name+"w",[(0,0),(.42,0),(.40,.10),(0,.12)],ch,40); pl.rotation_euler=(math.pi/2,0,0); pl.location=(0,1.02,R0-.21)
        s.g=group(name,[s.face,s.side,s.tube,s.tail,rod,pl]); s.g.location=(x,.35,ZR); s.g.rotation_euler=(0,0,YAW)
    def world(s,u,y,z): c,q=math.cos(YAW),math.sin(YAW); return (s.x+u*c-y*q,.35+u*q+y*c,ZR+z)
    def pose(s,t,r,spin,tail,run=0.,loose=None):
        n=s.N; r=max(r,R0+.002); V=np.zeros((2*n,3)); V[:n,0]=s.c[:,0]*R0; V[:n,2]=s.c[:,1]*R0; V[n:,0]=s.c[:,0]*r; V[n:,2]=s.c[:,1]*r; V[:,1]=-W/2; move(s.face,V); on=r>R0+.01; show(s.face,on); show(s.side,on)
        cs,sn=math.cos(spin),math.sin(spin); q=np.stack([V[:,0]*cs-V[:,2]*sn,V[:,0]*sn+V[:,2]*cs],1)/(2*RB)+.5; L=s.face.data.uv_layers[0].data; idx=np.array([(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]).ravel(); L.foreach_set("uv",q[idx].astype(np.float32).ravel())
        V=np.zeros((2*n,3)); V[:n,0]=V[n:,0]=s.c[:,0]*r; V[:n,2]=V[n:,2]=s.c[:,1]*r; V[:n,1]=-W/2; V[n:,1]=W/2; move(s.side,V)
        m=s.m; k=np.linspace(0,tail,m); top=0. if loose is None else loose; x=r+.012+.05*np.sin(1.3*k+2.1*t)*np.clip(k/1.5,0,1)+(0 if loose is None else .25*np.sin(3*k+5*t)*min(1,-loose)); V=np.zeros((2*m,3)); V[:m,0]=V[m:,0]=x; V[:m,2]=V[m:,2]=top-k; V[:m,1]=-W/2+.02; V[m:,1]=W/2-.02; move(s.tail,V); show(s.tail,tail>.05)
        v=(k-run)/1.15; u=np.zeros((m-1,4,2)); u[:,0]=np.stack([0*v[:-1],v[:-1]],1); u[:,1]=np.stack([0*v[1:],v[1:]],1); u[:,2]=np.stack([0*v[1:]+1,v[1:]],1); u[:,3]=np.stack([0*v[:-1]+1,v[:-1]],1); s.tail.data.uv_layers[0].data.foreach_set("uv",u.astype(np.float32).ravel()); s.tail.data.update()
def toilet(x,y=.35,z=-3.75):
    w=mat("porc","#FFFFFF",.12,spec=.6,coat=.8); st=mat("seat","#F2F6FA",.25,coat=.6); b=lathe("bowl",[(0,0),(.50,0),(.48,.10),(.34,.34),(.36,.62),(.60,.98),(.74,1.16),(.74,1.22),(.60,1.24),(0,1.24)],w,64); b.scale=(1,1.25,1); b.location=(x,y,z); r=ring("seat",.60,.13,st,64,14); r.scale=(1,1.25,.55); r.location=(x,y,z+1.29)
    l=lathe("lid",[(0,-.05),(.70,-.05),(.74,0),(.70,.05),(0,.05)],st,56); l.rotation_euler=(math.pi/2-.12,0,0); l.scale=(1,1.12,1); l.location=(x,y+.80,z+2.05); box("tank",(x,y+1.12,z+1.95),(1.55,.5,1.35),w,.14); box("tankl",(x,y+1.10,z+2.66),(1.66,.62,.16),w,.07); lathe("btn",[(0,0),(.15,0),(.13,.06),(0,.07)],mat("chrome","#DCE4EE",.15,metal=.95),30).location=(x,y+1.10,z+2.74)
def build():
    global big,sml,fr,bo,bi,to,ti
    reset("#9CC8E8",.85,expo=.38); mesh("wall",[(-12,1.45,-3.75),(12,1.45,-3.75),(12,1.45,12),(-12,1.45,12)],[(0,1,2,3)],mat("bath",rough=.25,tex="bath",spec=.5,coat=.4),[(-12/4.4,0),(12/4.4,0),(12/4.4,15.75/4.4),(-12/4.4,15.75/4.4)],smooth=False)
    mesh("floor",[(-12,-12,-3.75),(12,-12,-3.75),(12,1.45,-3.75),(-12,1.45,-3.75)],[(0,1,2,3)],mat("flo","#FFB84D",.35,spec=.4,coat=.3),smooth=False); box("skirt",(0,1.38,-3.55),(24,.14,.42),mat("white","#F4F8FA",.4),.04)
    area("key",(-7,-13,13),(0,0,0),6.5,2700,"#FFF3E2"); area("fill",(9,-14,5),(0,0,0),10,1050,"#DCEBFF")
    big=Roll("big",BX,RB); sml=Roll("sml",SX,RS); [toilet(x) for x in(BX,SX)]
    fr=[Friend("yellow",BX,.28,-1.86,.66,lean=.16),Friend("pink",SX,.28,-1.86,.66,lean=-.16)]
    bo=ball("bo",(0,0,-50),.125,mat("bo","#FF5A00",.3,emit=.35),24); bi=ball("bi",(0,0,-50),.105,mat("bi","#1448FF",.3,emit=.35),24)
    to=mesh("to",*tube([(i*.1,0,0) for i in range(140)],.055,10),mat("to","#FF5A00",.4,emit=.30)); ti=mesh("ti",*tube([(i*.1,0,0) for i in range(140)],.050,10),mat("ti","#1448FF",.4,emit=.30))
def cam(t):
    K=[(-9,(0.,.02,8.55)),(half_-.2,(1.15,.35,7.2)),(outer-.25,(-1.75,1.55,5.5)),(sheets-.30,(0.,.02,8.55))]; p=np.array(K[0][1])
    for (b,q) in K[1:]: p=p+(np.array(q)-p)*sm(t,b,.8)
    return p
def pose(t):
    sw=.05*math.sin(1.7*t); big.pose(t,RB,sw,2.05+.06*math.sin(1.1*t))
    u=max(0.,min(1.,(t-UA)/(UB-UA))); u=u*u*(3-2*u); r=math.sqrt(RS**2-(RS**2-R0**2)*u); run=9.*u; fall=max(0.,t-UB); ln=min(1.15+run,ZR+3.55); off=-9.*fall*fall/2 if fall>0 else None
    sml.pose(t,r,-sw-4.5*u*1.6,(ln if off is None else max(0.,min(ln,ZR+3.55+off))),run,off)
    # two balls, the same speed: once around outside, three times around inside
    on=GA-.45<t<sheets-.12; k=max(0.,min(1.,(t-GA)/(GB-GA))); fin=pop1(t,GA-.45,.3)
    for o,tr,rr_,n in((bo,to,RB-.07,1),(bi,ti,R0+.115,3)):
        show(o,on); A=math.pi/2-math.tau*n*k; o.scale=(fin,)*3
        if on: o.location=big.world(rr_*math.cos(A),-W/2-.06,rr_*math.sin(A))
        L=min(n*k,1.); on2=on and k>.01; show(tr,on2)
        if on2: a=np.linspace(A,A+math.tau*L*.999,140); move(tr,tube([big.world(rr_*math.cos(q),-W/2-.03,rr_*math.sin(q)) for q in a],.055,10)[0])
    look=(SX,0,ZR) if widh-.1<t<how else (0,0,ZR) if t<half_ else (SX,0,ZR) if t<outer-.1 else (BX,0,ZR) if t<thirty else (SX,0,ZR)
    bl=(1.3,3.9,6.6,9.7,12.9,15.6,18.3,20.9,23.4); m2=.5 if t<no else -.8 if t<outer else -.3 if t<sheets else .3 if t<thirty else -.9
    for i,f in enumerate(fr): d=np.array(look)-f.at; n=np.hypot(d[0],d[2])+1e-6; f.pose(t,None,(float(d[0]/n)*1.1,float(d[2]/n)*1.1),(1.,m2)[i],hop(t,.15+.12*i,.4,.3)+(hop(t,sheets+.9,.42,.4)+hop(t,empty+.5,.42,.4) if i==0 else .10*abs(math.sin(9*(t-no)))*(no<t<no+.7)),[b+.45*i for b in bl],turn=(.20,-.20)[i])
    for nm,o,r_ in(("B",big,RB),("S",sml,RS)): 
        anchor(nm,o.world(0,-W/2,0)); anchor(nm+"l",o.world(-r_,-W/2,0)); anchor(nm+"r",o.world(r_,-W/2,0)); anchor(nm+"t",o.world(0,-W/2,r_)); anchor(nm+"b",o.world(0,-W/2,-r_))
    anchor("H",big.world(0,-W/2,-.16)); anchor("p",tuple(fr[1].at)); anchor("l",(-1,0,2)); anchor("r",(1,0,2))
    x,z,w=cam(t); camera((x*.55+.10*math.sin(t*.45),-30,z+3.2),(x,0,z),w-.25*sm(t,0,go))
def pop1(t,a,d): u=max(0.,min(1.,(t-a)/d)); return u*(1+.5*math.sin(u*math.pi)*(1-u)*2) if u<1 else 1.
if __name__=="__main__": build(); run(pose)
