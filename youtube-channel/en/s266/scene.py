"""Why a steel ribbon stands straight out of a tape measure: it is curved across. Pressed flat it folds and hangs down; curved it can only bend along its length if its edges stretch. The same with a slice of pizza.
The coil is the real thing: 33 units of band wound up with its own pitch, every point of the tape keeps its number."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
import party
from bike import *
from faces import Face
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d); E_=["rib","pul","stay","whi","oa","ob","cd","go","a_","prs","flo","crv","cant","unl","hat","piz","cur2","stp","total"]
rib,pul,stay,whi,oa,ob,cd,go,a_,prs,flo,crv,cant,unl,hat,piz,cur2,stp,total=[Q(k,1e6) for k in E_]
rad=math.radians; TAU=math.tau; C2,CB,C3,C4=a_-.12,prs-.14,crv-.14,piz-.14; FL=-3.6
bk=[1.1,3.4,5.2,7.1,9.6,12.1,14.7,17.2,19.5,21.6,24.3]; cl=lambda t,d=0.: 1. if any(abs(t-x-d)<.07 for x in bk) else 0.
def hmp(t,a,d): u=(t-a)/d; return math.sin(math.pi*u) if 0<u<1 else 0.
def spring(t,T,f=3.2,d=3.4): u=t-T; return 0. if u<0 else 1-math.exp(-d*u)*math.cos(TAU*f*u)      # 0 → 1 with a few swings
# ---- the band: rows along the tape, 13 points across, two layers
NC=13
def bandF(n):
    a=n*NC; I=lambda k,i,j:k*a+i*NC+j; F=[]; M=[]
    for i in range(n-1):
        for j in range(NC-1): F+=[(I(0,i,j),I(0,i+1,j),I(0,i+1,j+1),I(0,i,j+1)),(I(1,i,j),I(1,i,j+1),I(1,i+1,j+1),I(1,i+1,j))]; M+=[0,1]
        F+=[(I(0,i,0),I(1,i,0),I(1,i+1,0),I(0,i+1,0)),(I(0,i,NC-1),I(0,i+1,NC-1),I(1,i+1,NC-1),I(1,i,NC-1))]; M+=[2,2]
    for i in(0,n-1): F+=[(I(0,i,j),I(0,i,j+1),I(1,i,j+1),I(1,i,j))[::1 if i==0 else -1] for j in range(NC-1)]; M+=[3]*(NC-1)
    return F,M
def bandV(P,th,c,W,A,t):
    """P (n,2): middle line in x and z, th: slope (0 = to the left, 90° = down), c: how curved (0..1), A: depth of the curve, t: thickness"""
    y=np.linspace(-1,1,NC); h=A*np.asarray(c)[:,None]*(y[None,:]**2-.35); ux,uz=-np.sin(th)[:,None],np.cos(th)[:,None]; o=[]
    for k in(.5,-.5): H=h+k*t; o.append(np.stack([P[:,:1]+ux*H,np.broadcast_to(W/2*y,H.shape),P[:,1:]+uz*H],2).reshape(-1,3))
    return np.concatenate(o)
class Band:
    def __init__(s,name,S_,W,A,t,U,u0,mats,deg=40):
        """S_: place of every row along the tape, from the tip; U: length of one printed unit"""
        s.S,s.W,s.A,s.t=np.asarray(S_,float),W,A,t; n=len(s.S); F,M=bandF(n); a=n*NC; uv=[((s.S[(i%a)//NC]/U+u0)/8,((i%a)%NC)/(NC-1)) for f in F for i in f]; s.o=mesh(name,np.zeros((2*a,3)),F,mats,uv,M); crisp(s.o,deg)
    def pose(s,P,th,c,on=True): show(s.o,on); on and move(s.o,bandV(P,th,c,s.W,s.A,s.t))
# ---- the tape in its case
XC,ZC,CS,DP,RH,PI_,LT,W1,A1=2.75,1.47,2.94,1.56,.66,.082,32.,1.15,.19; XS=XC-CS/2; ZS=.36; XE=.95      # case: middle, size, depth; hub, distance of two turns, length of the tape; slot; edge of the bench
def line(s,Lo,fold=0.,press=0.,eps=0.):
    """where the points s (distance from the tip) are when Lo is out of the slot; fold: angle at the edge of the bench"""
    Lt=Lo+CS/2; Ro=math.sqrt(RH**2+(LT-Lt)*PI_/math.pi); q=Lt-s; P=np.zeros((len(s),2)); th=np.zeros(len(s)); c=np.zeros(len(s)); i=q<0
    r=np.sqrt(np.maximum(Ro**2+PI_*q[i]/math.pi,1e-6)); ps=(Ro-r)*TAU/PI_; al=-math.pi/2+ps; P[i]=np.stack([XC+r*np.cos(al),ZC+r*np.sin(al)],1); th[i]=-ps
    o=~i; qo=q[o]; z0=ZC-Ro; qh=XC-XE+.02; lf=.80; u=np.clip((qo-qh)/lf,0,1); T=fold*u*u*(3-2*u)+.035*np.clip((qo-CS/2)/5,0,1)**2+eps*np.clip((qo-CS/2)/2.2,0,1); k=np.argsort(qo); qs,Ts=qo[k],T[k]; dq=np.diff(qs,prepend=qs[0]); Tm=(Ts+np.concatenate([[Ts[0]],Ts[:-1]]))/2
    x=XC-qs[0]-np.cumsum(np.cos(Tm)*dq); z=-np.cumsum(np.sin(Tm)*dq); v=np.clip(qs/(CS/2),0,1); z+=z0+(ZS-z0)*v*v*(3-2*v); X=np.zeros(len(qs)); Z=np.zeros(len(qs)); X[k]=x; Z[k]=z; P[o]=np.stack([X,Z],1); th[o]=T; w=np.clip((qo-.35)/1.1,0,1); w=w*w*(3-2*w); c[o]=w*(1-max(press,min(1,abs(fold)*2.5))*np.exp(-((qo-qh-lf*.5)/.62)**2)); return P,th,c
def fallsim():
    """the free part falls around the fold: angle against time, 600 steps a second; it bumps into the legs of the bench and swings out"""
    o=[]; a=.04; v=0.; h=1/600
    for i in range(3600):
        v+=(13.5*math.cos(a)-1.1*v)*h; a+=v*h
        if a>rad(97): a=rad(97); v*=-.42
        o.append(a)
    return o
FS=fallsim(); foldat=lambda t,T: 0. if t<T else FS[min(len(FS)-1,int((t-T)*600))]
def sqring(a,r,n=14):
    """outline of a square with round corners, half width a"""
    return [(sx*(a-r)+r*math.cos(w0+k/n*math.pi/2),sz*(a-r)+r*math.sin(w0+k/n*math.pi/2)) for sx,sz,w0 in((1,1,0),(-1,1,math.pi/2),(-1,-1,math.pi),(1,-1,3*math.pi/2)) for k in range(n+1)]
def frame4(name,a0,a1,r0,r1,d,m):
    p,q=sqring(a0,r0),sqring(a1,r1); n=len(p); V=[(x,y,z) for y in(-d/2,d/2) for L in(p,q) for x,z in L]; F=[]
    for i in range(n): j=(i+1)%n; F+=[(i,n+i,n+j,j),(2*n+i,2*n+j,3*n+j,3*n+i),(i,j,2*n+j,2*n+i),(n+i,3*n+i,3*n+j,n+j)]
    return crisp(mesh(name,V,F,m),40)
def hookobj(W,A,k=1.):
    """steel hook at the tip: lip and a curved plate with two rivets; origin at the tip, the tape goes to +x"""
    st=mat("steel","#DCE2EA",.26,metal=.72,spec=.6); x=np.linspace(0,.62*k,6); P=np.stack([x,0*x+.055],1); o=Band("hpl",x,W*.80,A*.64,.05,1.,0.,[st]*4); o.pose(P,np.zeros(6),np.ones(6)); rv=[ball("rv",(.28*k,y,.05),.075*k,mat("brass","#E3A93E",.25,metal=.85),20,(1,1,.7)) for y in(-.2*k,.2*k)]; lip=box("lip",(-.035,0,-.25*k),(.07,W+.05,.70*k),st,.03,3); return group("hook",[o.o,lip,*rv])
# ---- the piece for the close look
L3,W3,A3,U3=4.7,2.35,.50,1.18
S3=np.linspace(0,L3,48)
def piece(kap,lift=0.):
    """bent down by the angle kap from the middle to each end"""
    u=(S3-L3/2)/(L3/2); th=-kap*u; d=np.diff(S3,prepend=S3[0]); tm=(th+np.concatenate([[th[0]],th[:-1]]))/2; x=np.cumsum(np.cos(tm)*d); z=np.cumsum(np.sin(tm)*d); m=len(x)//2; return np.stack([x-L3/2-(x[m]-L3/2),z-z[m]+Z3+lift],1),th
Z3=.55
# ---- the slice of pizza
RP,HA=5.0,rad(20.)
def sliceobj():
    nr,na=46,22; r=np.concatenate([np.linspace(.04,.86,34),np.linspace(.875,1.,12)])*RP; b=np.linspace(-HA,HA,na+1); cz=lambda q: .26 if q<.86 else .26+.24*math.sin(min(1,(q-.86)/.11)*math.pi*.5) if q<.97 else .50*math.sqrt(max(0.,1-((q-.97)/.032)**2)*.9+.1)
    T=[(x*math.cos(w),x*math.sin(w),cz(x/RP)+(.012*math.sin(9*w*6+x*5)+.010*math.sin(x*7+w*20) if x<.86*RP else 0)) for x in r for w in b]; B=[(x*math.cos(w),x*math.sin(w),.05 if x<.97*RP else .12) for x in r for w in b]; n=na+1; a=nr*n; F=[]; M=[]; UV=[]; I=lambda k,i,j:k*a+i*n+j; V=np.array(T+B)
    A0=rad(230.5); uvt=lambda v:(.5+math.hypot(v[0],v[1])/RP/2/.868*.91*math.cos(A0+math.atan2(v[1],v[0])),.5+math.hypot(v[0],v[1])/RP/2/.868*.91*math.sin(A0+math.atan2(v[1],v[0]))); uvb=lambda v:(v[0]*.5,(v[1]+v[2]*2)*.5)
    def add(f,m): F.append(f); M.append(m); UV.extend([uvt(V[i]) if m==1 else uvb(V[i]) for i in f])
    for i in range(nr-1):
        for j in range(na): add((I(0,i,j),I(0,i+1,j),I(0,i+1,j+1),I(0,i,j+1)),1 if r[i+1]<=.866*RP else 0); add((I(1,i,j),I(1,i,j+1),I(1,i+1,j+1),I(1,i+1,j)),0)
        add((I(0,i,0),I(1,i,0),I(1,i+1,0),I(0,i+1,0)),2); add((I(0,i,na),I(0,i+1,na),I(1,i+1,na),I(1,i,na)),2)
    for j in range(na): add((I(0,0,j),I(0,0,j+1),I(1,0,j+1),I(1,0,j)),2); add((I(0,nr-1,j),I(1,nr-1,j),I(1,nr-1,j+1),I(0,nr-1,j+1)),0)
    return crisp(mesh("slice",V,F,[mat("crust","#D9954A",.6,"bread",(1.,1.),spec=.3),mat("pizza",rough=.38,tex="pizza",spec=.5,coat=.15),mat("dough","#EFC27A",.75)],UV,M),50),V
def slbend(V,drop,ro,X,Z):
    """the slice held at its crust (x=X on the right), hanging by the angle drop at the tip, rolled across with the radius ro"""
    q=RP-V[:,0]; u=np.clip((q-.8)/(RP-.8),0,1); th=drop*(1-(1-u)**1.9); g=np.linspace(0,RP,400); ug=np.clip((g-.8)/(RP-.8),0,1); tg=drop*(1-(1-ug)**1.9); dx=np.concatenate([[0],np.cumsum(np.cos(tg[1:])*np.diff(g))]); dz=np.concatenate([[0],np.cumsum(np.sin(tg[1:])*np.diff(g))])
    px,pz=X-np.interp(q,g,dx),Z-np.interp(q,g,dz); f=V[:,1]/ro; y=(ro-V[:,2])*np.sin(f); h=ro-(ro-V[:,2])*np.cos(f); return np.stack([px-np.sin(th)*h,y,pz+np.cos(th)*h],1)
def build():
    global SET,tape,hk,case,face,fistA,glA,frs,pc,pcl,edg,glB,fa,fb,fr3,sli,SV,fistP,yel,pep,drip,pp,bench,pk4
    party.RX=-.34; room(bg="#7C8FC0",amb=.95,expo=.55,z=FL,wall=9.,frames=False,wtex="wall"); lights(3000,1000,size=5); SET={}; lo=lambda:{o for o in bpy.context.scene.objects if o.type!="LIGHT"}; k=lo(); ye=mat("tape",rough=.36,tex="tape",spec=.45,coat=.25); yb=mat("tapeb","#F2B90C",.4,coat=.2); dk=mat("dark","#14161C",.5)
    c1=mat("casec","#1F7FE0",.34,coat=.5,spec=.5); c2=mat("caser","#14223F",.55); S_=np.concatenate([np.linspace(0,7.2,92),np.linspace(7.2,LT,310)[1:]]); tape=Band("tapeb",S_,W1,A1,.045,W1/1.55*.80,0.,[ye,yb,yb,dk]); hk=hookobj(W1,A1)
    hb=lathe("hub",[(0,-.70),(RH-.06,-.70),(RH-.02,-.66),(RH-.02,.66),(0,.66)],mat("hubm","#FF7FA8",.4,coat=.3),64); hb.rotation_euler=(math.pi/2,0,0); hb.location=(0,0,0); bk_=mesh("cback",[(x,DP/2-.02,z) for x,z in sqring(CS/2-.02,.68)],[tuple(range(60))],mat("cbk","#DDE8FF",.6)); case=group("case",[frame4("cf",CS/2-.13,CS/2,.56,.68,DP,c1),frame4("cr",CS/2-.14,CS/2+.05,.56,.72,DP*.42,c2),hb,bk_,box("cm",(-CS/2+.02,0,ZS-ZC),(.34,W1+.20,.50),c2,.07),box("cb",(-.25,0,CS/2+.10),(.66,.62,.26),mat("lockb","#FFC928",.4,coat=.3),.10)]); face=Face(1.0)
    bench=[box("bt",(XE+2.9,.15,-.17),(5.8,3.3,.34),mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2),.09,5,uvs=.16)]+[box("bl",(x,y,(FL-.34)/2),(.42,.42,-FL-.34),mat("oakd","#B98A54",.5),.06) for x in(XE+.62,XE+5.2) for y in(-1.05,1.35)]; fistA=Fist("#F2404F"); glA=Glove("#F2404F",long=.55); frs=[Friend("mint",-1.75,1.72,FL+1.02,1.02,hat=None),Friend("yellow",.42,1.64,FL+.90,.90,hat=None)]; SET[1]=lo()-k
    k=lo(); pc=Band("piece",S3,W3,A3,.075,U3,2.,[ye,yb,yb,mat("cutm","#FF7A1F",.5,emit=.25)]); rm=mat("edgm","#F5152E",.45,emit=.35); am=mat("arcm","#F0187C",.45,emit=.35); pcl=mesh("arcl",*tube(np.zeros((25,3))+np.arange(25)[:,None]*[0,.1,0],.055,10),am); edg=[mesh("edg",*tube(np.zeros((48,3))+np.arange(48)[:,None]*[.1,0,0],.06,10),rm) for _ in(0,1)]; glB=Glove("#3D8BFF",long=.3); fa,fb=Fist("#F2404F"),Fist("#35C08E"); fr3=[Friend("pink",-.60,2.41,FL+.95,.95,hat=None),Friend("green",2.5,.18,FL+.95,.95,hat=None)]; SET[3]=lo()-k
    k=lo(); sli,SV=sliceobj(); fistP=Fist("#35C08E"); yel=Friend("yellow",-2.35,.2,-1.9,1.22,hat=None); pk4=Friend("blue",1.9,2.6,FL+1.02,1.02,hat=None); pm=mat("pepm","#C8322B",.42,coat=.35); pep=lathe("pep",[(0,0),(.40,0),(.44,.05),(.42,.10),(0,.09)],pm,36); drip=mesh("drip",*tube([(0,0,-.1*i) for i in range(16)],.05,10),mat("chee","#FFCB45",.3,coat=.5)); pp=mesh("slow",[(0,0,0),(1,0,0),(0,1,0)],[(0,1,2)],mat("skirtp","#FFFFFF")); SET[4]=lo()-k
def posefist(f,at,tilt=0.,on=True,flip=1): f.pose(at,tilt,on,flip)
def pose(t):
    pl=4 if t>=C4 else 3 if t>=C3 or C2<=t<CB else 1; party.RX={1:-.36,3:-.36,4:-.20}[pl]
    for k,v in SET.items():
        for o in v: show(o,k==pl)
    # ---- 1: the tape measure on the bench
    on=pl==1; FT=flo-.28; u=min(1,max(0,(t+.02)/.50)); Lo=.22+4.58*(1-u*u) if t<1.2 else .22+4.58*sm(t,pul-.10,.66); ba=0.
    if t>pul+.55: w=t-pul-.55; ba=.10*math.exp(-1.9*w)*math.sin(TAU*2.1*w)+.012*math.sin(t*2.6)
    if cd<t<C2: ba+=.05*math.exp(-3*(t-cd-.5))*math.sin(TAU*2.2*(t-cd-.5)) if t>cd+.5 else 0.
    pr=sm(t,prs+.16,.35); f_=foldat(t,FT); ba=ba if t<CB else .010*math.sin(t*2.6)*(t<FT)+.05*pr*(t<FT); jolt=.16*hmp(t,.48,.20)+.05*hmp(t,.70,.14); dz=jolt
    if on:
        P,th,c=line(tape.S,Lo,f_,pr,ba); P[:,1]+=dz; tape.pose(P,th,c); hk.location=(P[0,0],0,P[0,1]-.06); hk.rotation_euler=(0,-th[0],0); anchor("tip",(P[0,0],-.5,P[0,1])); j=int(np.argmin(abs(tape.S-max(.2,Lo*.5)))); anchor("mid",(P[j,0],-.3,P[j,1]))
    case.location=(XC,0,ZC+dz); k=.68; face.pose((XC,-.70+.60*k,ZC+.02+dz),k*1.18,(-.9 if pul-.2<t<whi else .5*math.sin(t*1.3),.0),.9 if t<FT else -.8,max(cl(t,.3),hmp(t,.46,.26)>.3),on,-.30)
    hx=XS-.22-(4.58*sm(t,pul-.10,.66)); gone=sm(t,pul+.66,.34); ar=1-sm(t,1.30,.42); posefist(fistA,(hx-.12-4.2*ar-3.8*gone,0,ZS-.10+1.2*gone+.5*ar),.0,on and 1.25<t<pul+1.2)
    g=sm(t,CB-.05,.42); zt=ZS+.10-.12*pr-.55*sm(t,FT,.16)+3.6*(1-g); lx=XE-.42; glA.pose((lx,0,zt+1.2*sm(t,FT+.35,.4)),(.50,.10,0),on and t>=CB-.02)
    for i,(f,T) in enumerate(zip(frs,(.55,.63))):
        tip=np.array([P[0,0],0,P[0,1]]) if on else np.zeros(3); f.pose(t,None,f.see(tip),-.5 if FT+.1<t<flo+.9 else .9,hop(t,T,.34,.35)+hop(t,stay+.1+.12*i,.40,.6)+(hop(t,cd+.35+.5*i,.36,.45)+hop(t,cd+1.25+.4*i,.36,.45) if t<C2 else 0)+hop(t,FT+.42,.34,.5),[b+.13*i for b in bk],turn=.0,on=on)
    anchor("coil",(XC,-.8,ZC)); anchor("press",(lx,-.4,ZS+.3))
    # ---- 3: a piece of it, close
    on=pl==3; tr=t>=C3; push=(.17*(sm(t,cant+.16,.22)-sm(t,cant+.46,.10))+.17*(sm(t,cant+.66,.22)-sm(t,unl-.20,.12))) if tr else 0.; virt=.62*(sm(t,unl+.02,.60)-sm(t,hat-.30,.16)) if tr else 0.; w=t-(hat-.14); ring_=.10*math.exp(-3*w)*math.sin(TAU*3.4*w) if tr and w>0 else 0.; kap=push+virt+ring_; tug=sm(t,hat-.05,.25) if tr else 0.
    if on:
        P,th=piece(kap,.05*math.sin(t*1.7)+.25*virt); P[:,0]+=.05*tug*math.sin(t*41); pc.pose(P,th,np.ones(len(P))*(.55+.45*sm(t,C2,.45) if not tr else 1.)); V=bandV(P,th,np.ones(len(P)),W3,A3,.075).reshape(2,len(P),NC,3); y=np.linspace(-1,1,25); q=V[:,0].mean(0); arc=np.stack([np.interp(y,np.linspace(-1,1,NC),q[:,i]) for i in range(3)],1)+np.array([-.05,0,0]); show(pcl,True); k=min(1,max(.02,sm(t,a_-.05,.45) if not tr else sm(t,C3,.4))); yy=np.linspace(-k,k,25); arc=np.stack([np.interp(yy,np.linspace(-1,1,25),arc[:,i]) for i in range(3)],1); move(pcl,tube(arc,.062,10)[0])
        for i in range(7): anchor("c%d"%i,tuple(np.interp(-1+i/3,np.linspace(-1,1,NC),V[0,0,:,a]) for a in range(3)))
        for o,j in zip(edg,(0,NC-1)): show(o,tr and unl-.05<t<hat+.0); move(o,tube(V[0,:,j]+np.array([0,0,.035]),.02+.055*sm(t,unl,.4),10)[0])
        for i in range(7): anchor("n%d"%i,tuple(V[0,int(i/6*(len(P)-1)),0]))
        anchor("m3",tuple(V[0,len(P)//2,NC//2])); anchor("l3",tuple(V[0,0,NC//2])); anchor("far",tuple(V[0,len(P)//2,NC-1]))
        z_=P[3,1]; ga=sm(t,cant-.20,.34)*(1-sm(t,unl-.12,.28)); glB.pose((P[4,0],0,z_-A3*.35+.06+6.2*(1-ga)),(.42,-.12,0),tr and cant-.3<t<unl+.3)
        for f,x,s_ in((fa,-1,1),(fb,1,-1)): e_=1-sm(t,hat-.22,.28); i=1 if x<0 else -2; f.pose((P[i,0]+x*(.02+4.*e_)+.05*x*math.sin(t*37),-.10,P[i,1]+.30),0.,tr and t>hat-.24,s_)
    else: [show(o,False) for o in edg]
    for i,f in enumerate(fr3): f.pose(t,None,f.see((0,0,Z3)) if on else (0,0),.9 if t<cant or t>hat+.2 else -.3,hop(t,a_+.08+.1*i,.4,.6)+(hop(t,hat+.12+.1*i,.34,.4)+hop(t,hat+.75+.1*i,.34,.4) if tr else 0),[b+.2+.1*i for b in bk],on=on)
    # ---- 4: the slice
    on=pl==4; cu=sm(t,cur2+.02,.62); st=spring(t,cur2+.24,2.1,3.0) if t>cur2+.24 else 0.; dr=1.16*(1-st)+.05*st+.025*math.sin(t*3.1)*(1-cu); ro=40.*(1-cu)**3+1.58
    if on:
        XH,ZH=2.55,1.05+.06*math.sin(t*1.9)+.14*hmp(t,cur2+.05,.5); V=slbend(SV,dr,ro,XH,ZH); move(sli,V); T=V[11]; d=np.array([-math.cos(dr),0,-math.sin(dr)]); anchor("ptip",tuple(T)); anchor("pmid",tuple(V[24*23+11])); anchor("pcr",tuple(V[40*23+11]))
        fistP.pose((XH-.42,-.05,ZH+.34),0.,True,-1)
        # a slice of salami slides down and falls on the friend
        s0=piz+.10; s1=s0+.85; u=min(1,max(0,(t-s0)/.85)); i=int(round((26-22*u*u)))*23+11; n=np.array([-math.sin(dr*.8),0,math.cos(dr*.8)]); pp_=V[i]+n*.02 if t<s1 else None
        if t<s1: pep.location=tuple(pp_); pep.rotation_euler=(0,-dr*.85,0)
        else: w=t-s1; pep.location=(T[0]-.5*w if w<.25 else -2.35,-.0+.2*min(1,w/.25),max(T[2]-4.*w-6*w*w,-1.9+1.22+hop(t,cur2+.72,.5,1.)+hop(t,stp+.45,.4,.6))); pep.rotation_euler=(0,-dr*max(0,1-w/.25),0)
        show(pep,True); L=.95*(1-sm(t,cur2+.25,.25))+.22+.1*math.sin(t*4); move(drip,tube([(T[0]+.05*math.sin(t*3)*(i/15)**2,T[1],T[2]-.05-L*i/15) for i in range(16)],[.10-.055*math.sin(math.pi*min(1,i/13))+.03*(i>12) for i in range(16)],10)[0]); show(pp,False)
        yel.pose(t,None,yel.see(T),.2 if t<cur2+.4 else 1.,hop(t,cur2+.72,.5,1.)+hop(t,stp+.45,.4,.6),[b+.1 for b in bk],on=True); pk4.pose(t,None,pk4.see(T),.8,hop(t,cur2+.8,.4,.6)+hop(t,stp+.6,.4,.5),bk,on=True)
    # ---- the camera
    if pl==1: el=rad(20); k=sm(t,pul-.2,.9); yw=rad(-22)+.03*math.sin(t*.6); w=8.8-.25*k; c=np.array([.25,0,-.28])
    if pl==1 and t>=CB: k=sm(t,FT-.02,.50); w=lerp(5.3,8.75,k); c=np.array([lerp(XE-.55,.25,k),0,lerp(.25,-.28,k)])
    elif pl==3: el=rad(24); yw=rad(-36)+.04*math.sin(t*.7); w=6.0-.3*sm(t,C2 if not tr else C3,1.5); c=np.array([.05,0,.35])
    else: el=rad(24); yw=rad(-30)+.03*math.sin(t*.6); k=sm(t,cur2-.05,1.0); yw-=rad(20)*k; w=7.8-.5*k; c=np.array([-.1,0,-.60])
    camera(tuple(c+28*np.array([math.sin(yw)*math.cos(el),-math.cos(yw)*math.cos(el),math.sin(el)])),tuple(c),w)
if __name__=="__main__": build(); run(pose)
