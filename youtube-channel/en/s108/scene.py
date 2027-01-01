"""Four houses and the shortest road between them: three sides, the cross, the double Y. Then a soap film between four pins finds the double Y by itself. The length is measured in the scene."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from party import *
import party; party.RX=-.55
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
A=1.75; FT=100/(2*A); C=np.array([(-A,-A),(-A,A),(A,-A),(A,A)],float); DS=A-A/math.sqrt(3); BF=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; HC=("#FF6B81","#FFC93C","#4FD1B5","#7C5CFF")
def length(n1,n2): return float(np.linalg.norm(n2-n1)+sum(np.linalg.norm(C[i]-(n1 if i<2 else n2)) for i in range(4)))*FT
class Road:
    """a road from p to q with a curb and a dashed line; u0..u1 is the part that is already there"""
    N=0
    def __init__(s,k=12): s.h=.0022*Road.N; Road.N+=1; z=np.zeros((8,3)); s.a=mesh("curb",z,BF,mat("curb","#D5DAE4",.8),smooth=False); s.b=mesh("road",z,BF,mat("road","#3A4152",.85),smooth=False); s.d=[box("rd",(0,0,0),(.17,.045,.014),mat("rdash","#FFF3C4",.6,emit=.3),.004,1) for _ in range(k)]
    def pose(s,p,q,u0=0.,u1=1.,dz=0.,on=True):
        p,q=np.asarray(p,float),np.asarray(q,float); P,R=p+(q-p)*u0,p+(q-p)*u1; L=np.linalg.norm(R-P); on=on and L>.01; [show(o,on) for o in(s.a,s.b)]
        if not on: [show(o,False) for o in s.d]; return
        e=(R-P)/L; n=np.array([-e[1],e[0]])
        for o,w,z1 in((s.a,.25,.110),(s.b,.19,.125)): move(o,[(*(v),z) for z in(.02+dz,z1+dz+s.h) for v in(P-n*w,R-n*w,R+n*w,P+n*w)])
        L0=np.linalg.norm(q-p); m=max(0,int((L0-.50)/.34)+1)
        for i,o in enumerate(s.d):
            x=.25+(L0-.50)*(i+.5)/m if m else 0; v=i<m and u0*L0<=x<=u1*L0 and L0>.6; show(o,v)
            if v: o.location=(*(p+(q-p)*x/L0),.128+dz+s.h); o.rotation_euler=(0,0,math.atan2(e[1],e[0]))
class Node:
    N=0
    """round end of a road"""
    def __init__(s): h=.018+.0012*Node.N; Node.N+=1; s.o=[lathe("nd",[(0,z+h),(r,z+h),(r,z-.08)],m,40) for r,z,m in((.25,.0925,mat("curb")),(.19,.1255,mat("road")))]
    def flat(s): [o.data.polygons.foreach_set('use_smooth',np.zeros(len(o.data.polygons),bool)) for o in s.o]; return s
    def pose(s,p,g=1.,dz=0.): [(setattr(o,"location",(p[0],p[1],dz)),setattr(o,"scale",(max(.01,g),)*2+(1,)),show(o,g>.02)) for o in s.o]
def house(i):
    c=mat("hw%d"%i,"#FFF6E6",.7); f=mat("hr%d"%i,HC[i],.5,coat=.3); w,d,h=.74,.62,.52; o=[box("bd",(0,0,h/2),(w,d,h),c,.02,2)]; x,y=w/2+.07,d/2+.07; V=[(-x,-y,h-.02),(x,-y,h-.02),(x,y,h-.02),(-x,y,h-.02),(-x+.10,0,h+.40),(x-.10,0,h+.40)]
    o.append(mesh("rf",V,[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4),(3,2,1,0)],f,smooth=False)); o+=[box("dr",(0,-d/2-.01,.16),(.15,.03,.32),mat("door","#8A4B2D",.5),.01,2)]+[box("wn",(x_,-d/2-.01,.30),(.15,.03,.15),mat("win","#8FD8FF",.15,coat=.8,emit=.25),.01,2) for x_ in(-.23,.23)]+[box("ch",(.20,.12,h+.36),(.11,.11,.28),mat("chm","#C9826B",.8),.01,2)]; return group("house%d"%i,o)
def build():
    global ro,us,no,ho,pin,pl,fm,fr
    room(wall=7.6); lights(2100,760); board(13.5,12.5); box("lawn",(0,0,-.01),(6.5,5.5,.12),mat("lawn",tex="grass",rough=.95),.05,3,.22)
    us=[Road() for _ in range(3)]; ro=[Road() for _ in range(5)]; no=[Node().flat() for _ in range(8)]; ho=[house(i) for i in range(4)]
    au=mat("gold","#FFC93C",.25,metal=.7,spec=.7,coat=.5); pin=[group("pin",[lathe("pn",[(0,0),(.10,0),(.10,.80),(0,.80)],au,28),ball("pb",(0,0,.84),.15,au,24)]) for _ in range(4)]
    g=mat("plate","#CFE6FF",.06,alpha=.05,spec=.12); e_=mat("plates","#F4FAFF",.1,alpha=.6,emit=.15); W_=4.5; pl=[group("plt",[mesh("pg",[(-W_/2,-W_/2,0),(W_/2,-W_/2,0),(W_/2,W_/2,0),(-W_/2,W_/2,0)],[(0,1,2,3)],g,smooth=False)]+[box("pe",p,q,e_,.01,2) for p,q in(((0,-W_/2,0),(W_+.05,.05,.06)),((0,W_/2,0),(W_+.05,.05,.06)),((-W_/2,0,0),(.05,W_,.06)),((W_/2,0,0),(.05,W_,.06)))]) for _ in range(2)]
    N=24; F=[(i,i+1,N+2+i,N+1+i) for i in range(N)]; UV=[[((i+a)/N*k,b) for i in range(N) for a,b in((0,0),(1,0),(1,1),(0,1))] for k in(1.,1.,.6,1.,1.)]; m=mat("soap",tex="soap",rough=.08,alpha=.66,spec=.9,coat=1.,emit=.50); fm=[mesh("film",np.zeros((2*N+2,3)),F,m,UV[i]) for i in range(5)]; rm=mat("frim","#FFFFFF",.2,emit=.7,alpha=.9); fm+=[mesh("frm",*tube(np.zeros((N+1,3))+np.arange(N+1)[:,None]*.01,.022,8),rm) for _ in range(5)]
    fr=[Friend("mint",-2.1,3.75,.55,.80),Friend("yellow",0,4.0,.55,.80),Friend("pink",2.1,3.75,.55,.80,lean=-.26)]
def pose(t):
    three,cross,split,soap,end=Q("three"),Q("cross"),Q("split"),Q("soap"),Q("total",30.); gone=soap-.15
    for i,h in enumerate(ho):
        u=(t+.12-.13*i)/.34; g=0 if u<=0 else 1 if u>=1 else 1-(1-u)**3*math.cos(u*7.); g*=1-sm(t,gone+.05*i,.25); x,y=C[i]; h.location=(x+math.copysign(.62,x),y+.06,.05+.16*hop(t,split+.28+.06*i,.38,1.)); h.scale=(max(.01,g),)*3; [show(o,g>.02) for o in h.children]
    dz=-.16*sm(t,gone,.35); u=3*min(1,max(0,(t-three+.10)/1.35)); r=3*sm(t,cross-.42,.34); W=[C[1],C[0],C[2],C[3]]
    for i,o in enumerate(us): o.pose(W[i],W[i+1],min(1,max(0,r-i)),min(1,max(0,u-i)),0.,t>three-.1 and r-i<1)
    for i in range(4): no[i].pose(W[i],(1. if u>i-.02 and t>three-.1 else 0.)*(r<=i+.02) if t<cross-.05 else 1.,dz if t>gone else 0.)
    k=sm(t,cross-.08,.62); d=DS*step(t,split+.10,8.2,3.9); n1,n2=np.array([-d,0.]),np.array([d,0.]); on=t>cross-.08 and dz>-.155
    for i in range(4): ro[i].pose(C[i],(n1,n1,n2,n2)[i],0.,k,dz,on)
    ro[4].pose(n1,n2,0.,1.,dz,on and d>.02); [no[4+i].pose(p,1. if on and k>.97 else 0.,dz) for i,p in enumerate((n1,n2))]; [no[6+i].pose((0,0),0.) for i in range(2)]
    w=t-soap-.42; g=sm(t,soap-.05,.3)
    for i,o in enumerate(pin): o.location=(*C[i],.10); q=max(0,min(1,(t-soap+.05-.05*i)/.28)); o.scale=(max(.01,q*(1+.5*(1-q)*math.sin(3.1*q))),)*3; [show(c,q>.02) for c in o.children]
    for i,o in enumerate(pl): z=(.13,.80)[i]; o.location=(0,0,z+(0,3.4)[i]*(1-sm(t,soap-.02,.42))**1.); [show(c,g>.02) for c in o.children]
    st=lambda u,w_=7.,d_=2.3: step(u,0,w_,d_); m1=np.array([-.06-(DS-.06)*st(w),.62*(1-st(w,6.1,2.1))]); m2=np.array([.06+(DS-.06)*st(w,7.6,2.4),-.58*(1-st(w,6.6,2.2))]); s_=np.linspace(0,1,25)
    for i in range(5):
        p,q=(C[i],(m1,m1,m2,m2)[i]) if i<4 else (m1,m2); e=(q-p)/(np.linalg.norm(q-p)+1e-9); n=np.array([-e[1],e[0]]); b=(.30,-.26,.24,-.32,.14)[i]*math.exp(-2.1*max(0,w))*math.cos(6.5*w+i); L=p+(q-p)*s_[:,None]+n*(b*np.sin(math.pi*s_))[:,None]; f=min(1,max(0,w/.10+1)); zt=.145+(.775-.145)*f
        for o in(fm[i],fm[5+i]): show(o,w>-.10)
        if w>-.10: move(fm[i],np.concatenate([np.column_stack([L,np.full(25,.15)]),np.column_stack([L,np.full(25,zt)])])); move(fm[5+i],tube(np.column_stack([L,np.full(25,zt)]),.022,8)[0])
    bl=(1.2,4.9,8.1,12.,15.7,19.4,23.); foc=(0,0,.3)
    for i,q in enumerate(fr): q.pose(t,None,q.see((C[0][0],C[0][1],0) if t<three else foc),1. if t>Q("yes") or t<three else .2,hop(t,split+.62+.1*i,.42,.5)+hop(t,soap+1.9+.1*i,.42,.5)+hop(t,end-1.0+.1*i,.42,.42),[c+.5*i for c in bl],turn=(.12,0,-.12)[i])
    z=sm(t,Q("now")-.1,.7)*(1-sm(t,gone,.5)); z2=sm(t,soap+.1,.8); camera((.25*math.sin(t*.22),-9.4+1.6*z2,12.6-.3*z2),(0,.42-.30*z-.22*z2,.1),7.05-.25*sm(t,0,4)-1.3*z-.75*z2)
    for i,p in enumerate((n1,n2)):
        for j in range(3): a=math.pi*(1-i)+j*math.tau/3; anchor(f"d{i}{j}",(p[0]+.50*math.cos(a),p[1]+.50*math.sin(a),.12))
    anchor("side",(0,-A,.1)); anchor("mid",(0,0,.1)); anchor("lw",(-A,0,.1))
if __name__=="__main__":
    print("cross %.1f ft, double Y %.1f ft"%(length(np.zeros(2),np.zeros(2)),length(np.array([-DS,0.]),np.array([DS,0.])))); build(); run(pose)
