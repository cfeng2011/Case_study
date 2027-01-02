"""Level two of the six glasses: number 3 empties itself through a bent pipe (a siphon), number 4 runs off halfway, 5 is corked, so 6 gets full first."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from water import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
H,R,TB=1.25,.82,.10; G={1:(0.,5.35),2:(-2.72,3.85),3:(2.15,3.75),4:(-.05,1.95),5:(2.15,.70),6:(-2.72,.35)}
go,two,no,lower,three,then,siph,four_,five,full=[Q(k) for k in("go","two","no","lower","three","then","siph","four_","five","full")]
# the water, moment by moment
T0=go-.05; TB_=no+.95; TC=TB_+.60; TD=TC+.18; TS=then+.35; TF=TS+.42; TH=TF+1.75; T6=TH+.72; TG=full+.72; STOP=full+1.15
def bend(P,r=.34):
    """corners cut round"""
    P=[np.array(p,float) for p in P]; o=[P[0]]
    for a,c,b in zip(P,P[1:],P[2:]):
        u,v=a-c,b-c; lu,lv=np.linalg.norm(u),np.linalg.norm(v); d=min(r,lu*.49,lv*.49); p,q=c+u/lu*d,c+v/lv*d; o+=[p*(1-s)**2+c*2*s*(1-s)+q*s*s for s in np.linspace(0,1,9)]
    return np.array(o+[P[-1]])
class Path:
    def __init__(s,P): X=bend(P); s.P=np.stack([X[:,0],0*X[:,0],X[:,1]],1); s.d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(s.P,axis=0),axis=1))]); s.L=s.d[-1]
    def at(s,a): return np.stack([np.interp(a,s.d,s.P[:,k]) for k in range(3)],-1)
    def row(s,a,b,n): return s.at(np.linspace(a,b,n))
W12=Path([(-.80,6.35),(-2.2,6.27),(-2.2,5.24)]); W13=Path([(.79,5.95),(2.15,5.86),(2.15,5.14)]); W34=Path([(1.40,3.98),(.92,3.98),(.92,4.80),(-.05,4.80),(-.05,3.34)]); W45=Path([(.77,2.38),(2.15,2.31),(2.15,2.05)]); W46=Path([(-.82,2.62),(-2.72,2.48),(-2.72,1.74)])
S45=.72; SB=float(W34.d[np.argmax(W34.P[:,2])]+.45)       # the cork, and the top of the bend, along the pipes
class Water:
    """the water in a glass"""
    def __init__(s,k):
        x,z=G[k]; s.x,s.z=x,z; n=48; a=np.arange(n)/n*math.tau; s.c=np.stack([np.cos(a),np.sin(a)],1); s.n=n; V=np.zeros((2*n,3)); s.o=mesh("w%d"%k,V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1]],mat("wat","#0AA2FF",.08,spec=.7,coat=.5,emit=.34)); s.t=mesh("t%d"%k,np.zeros((4*n+1,3)),[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)]+[(3*n+i,3*n+(i+1)%n,4*n) for i in range(n)],mat("top","#6CC8FF",.05,spec=.9,coat=.8,emit=.36))
    def pose(s,l,t,wild=0.):
        on=l>.004; show(s.o,on); show(s.t,on)
        if not on: return
        rr_=lambda z:R*(.92+.08*z/H)-.055; z0,z1=s.z+TB+.005,s.z+TB+l; r0,r1=rr_(TB),rr_(TB+l); V=np.zeros((2*s.n,3)); V[:s.n,:2]=s.c*r0; V[s.n:,:2]=s.c*r1; V[:,0]+=s.x; V[:s.n,2]=z0; V[s.n:,2]=z1; move(s.o,V)
        T=np.zeros((4*s.n+1,3)); q=(1.,.72,.45,.2)
        for j,k in enumerate(q): T[j*s.n:(j+1)*s.n,:2]=s.c*r1*k; T[j*s.n:(j+1)*s.n,2]=z1+(.022*wild*math.sin(9*k-17*t) if j else 0)
        T[:,0]+=s.x; T[-1,2]=z1+.022*wild*math.sin(-17*t); move(s.t,T)
def glass(k):
    x,z=G[k]; g=mat("glass","#F2FBFF",.04,spec=.9,coat=1.,alpha=.13); o=lathe("g%d"%k,[(0,0),(R*.90,0),(R*.92,.03),(R,H-.01),(R-.022,H+.012),(R-.045,H-.01),(R*.92-.05,TB),(0,TB)],g,64); o.location=(x,0,z); r=ring("rim",R-.022,.030,mat("rimm","#F6FCFF",.1,spec=.9,coat=1.,emit=.35),64,10); r.location=(x,0,z+H); b=lathe("gb",[(0,.0),(R*.90,0),(R*.915,.05),(0,.06)],mat("gbm","#CFEBF7",.08,spec=.9,coat=1.,alpha=.45),64); b.location=(x,0,z); return [o,r,b]
def build():
    global W,pw,st,sp,hand,fr,ovr,drp,bds
    reset("#B8B0F0",.85,expo=.36); box("wall",(0,1.45,4),(40,.3,34),mat("wl","#6A48C8",.85,spec=.15),0)
    for i in range(-9,10): box("ln",(i*1.5+.75,1.29,4),(.05,.03,34),mat("wl2","#5A3AB4",.9),0)
    area("key",(-7,-13,15),(0,0,4),6.5,2900,"#FFF1DC"); area("fill",(9,-14,7),(0,0,3),10,1150,"#D6E6FF")
    wd=mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2); [box("sh",(x,.33,z-.07),(1.98,1.95,.14),wd,.04,uvs=.3) for x,z in G.values()]
    pm=mat("pipe","#F2FBFF",.05,spec=.9,coat=1.,alpha=.17); br=mat("brass","#E3AE45",.25,metal=.85); 
    for w in(W12,W13,W34,W45,W46):
        mesh("pipe",*tube(w.row(0,w.L,70),.175,20),pm)
        for s in(.03,w.L-.02): p=w.at(s); q=w.at(s+.02 if s<1 else s-.02)-p; c=ring("col",.178,.040,br,30,10); c.rotation_euler=Vector(tuple(q)).to_track_quat("Z","Y").to_euler(); c.location=tuple(p)
    cork=mat("cork","#F0A050",.9,spec=0.,emit=.25)
    for w,s in((W45,S45),): p=w.at(s); q=w.at(s+.02)-p; c=lathe("cork",[(0,-.15),(.140,-.15),(.155,-.12),(.155,.12),(.140,.15),(0,.15)],cork,28); c.rotation_euler=Vector(tuple(q)).to_track_quat("Z","Y").to_euler(); c.location=tuple(p)
    [glass(k) for k in G]; W={k:Water(k) for k in G}; jm=mat("jetw","#18AEFF",.06,spec=.9,coat=.7,emit=.40); pw=[mesh("pw%d"%i,*tube([(j*.01,0,0) for j in range(60)],.128,14),jm) for i in range(5)]
    st=[Stream("st%d"%i,.092) for i in range(4)]; sp=[Swarm("sp%d"%i,22,drop_m()) for i in range(4)]; bds=Swarm("bds",12,mat("bead","#FFFFFF",.3,emit=1.2)); ovr=Swarm("ovr",40,drop_m()); drp=Swarm("drp",4,drop_m())
    ch=mat("chrome","#E4EAF2",.14,metal=.95); mesh("fauc",*tube([(0,1.4,7.44),(0,.55,7.44),(0,.25,7.43),(0,.08,7.36),(0,0,7.22),(0,0,7.02)],.15,24),ch); lathe("fc",[(0,-.06),(.21,-.06),(.21,.10),(0,.10)],ch,30).location=(0,0,7.0)
    hand=group("hand",[ring("hr",.27,.055,mat("hred","#FF3B3B",.3,coat=.6),40,12)]+[box("hs",(0,0,0),(.50,.07,.05),mat("hred"),.02),box("hs",(0,0,0),(.07,.50,.05),mat("hred"),.02)]); hand.location=(0,.55,7.86); lathe("stem",[(0,7.5),(.06,7.5),(.06,7.9),(0,7.9)],ch,16).location=(0,.55,0)
    for x in(-3.10,3.14): box("sh",(x,.45,5.98),(1.30,1.6,.14),wd,.04,uvs=.3)
    fr=[Friend("green",-3.10,.10,6.50,.50,lean=.18),Friend("yellow",3.14,.10,6.50,.50,lean=-.18)]
def lev(t):
    """water height in every glass"""
    f=lambda L:float(np.interp(t,[a for a,_ in L],[b for _,b in L])); M=H-TB-.03
    return {1:f([(T0+.26,0),(TB_,.37),(TB_+.7,.52),(STOP+.2,.52),(STOP+.7,.44)]),2:0.,3:f([(TD,0),(TD+.3,.05),(TS,1.0),(TS+.3,.96),(TS+2.9,.14),(STOP+1.,.14),(STOP+1.5,.10)]),4:f([(TF+.15,0),(TF+.3,.04),(TH,.47),(TH+.6,.58),(STOP+1.6,.58),(STOP+2.,.52)]),5:0.,6:f([(T6+.1,0),(T6+.3,.05),(T6+2.3,.74),(TG,M)])}
def front(t,a,b,w,end): return w*max(0.,min(1.,(t-a)/(b-a)))
def cam(t):
    K=[(-9,(0.,3.90,8.50)),(two-.35,(-.95,4.95,6.5)),(lower-.10,(.45,4.9,6.6)),(three+.1,(.85,4.55,6.1)),(siph+.75,(.20,3.55,6.7)),(four_+.9,(-.10,2.75,6.9)),(full-.45,(-1.05,2.2,6.1)),(full+1.75,(0.,3.50,9.05))]; p=np.array(K[0][1])
    for (b,q) in K[1:]: p=p+(np.array(q)-p)*sm(t,b,.75)
    return p
def pose(t):
    L=lev(t); wild={1:1. if T0+.3<t<STOP+.2 else 0.,3:1. if TD<t<STOP+.7 else 0.,4:1. if TF<t<STOP+1.3 else 0.,6:1. if T6<t<STOP+1.7 else 0.}
    for k,w in W.items(): w.pose(L[k],t,wild.get(k,0.))
    # water in the pipes: from, to
    z3=G[3][1]+TB+L[3]; n_=int(np.argmax(W34.P[:,2])); up=float(np.interp(z3,np.maximum.accumulate(W34.P[:n_+1,2]),W34.d[:n_+1])) if L[3]>.05 else 0.
    b34=up if t<TS else lerp(SB,W34.L,min(1.,((t-TS)/.40)**1.3)); a34=front(t,STOP+.9,STOP+1.5,W34.L,0) if t>TS else 0.
    c45=front(t,TF+1.35,TF+1.9,S45-.16,0); rows=((W12,0,0.),(W13,front(t,STOP+.25,STOP+.75,W13.L,0),front(t,TB_,TC,W13.L,0)),(W34,a34,b34),(W45,0,c45),(W46,front(t,STOP+1.3,STOP+1.8,W46.L,0),front(t,TH,T6,W46.L,0)))
    for o,(w,a,b) in zip(pw,rows): on=b-a>.03; show(o,on); on and move(o,tube(w.row(a,b,60),.128,14)[0])
    bds.set([tuple(W34.at((i*W34.L/12+3.6*t)%W34.L)+np.array([0,-.19,0])) for i in range(12)] if TS+.42<t<STOP+.9 else [],.050)
    # falling water
    def fall(i,x,z0,z1,a,b):
        z1=max(z1,z0-3.); u0=max(0.,t-b); u1=t-a; g=15.; top=z0-g*u0*u0/2; low=max(z1,z0-g*u1*u1/2-1.2*u1); on=u1>0 and top>low+.03; st[i].pose(t,[(x,0,top),(x,0,(top+low)/2),(x,0,low)],1. if u0==0 else .8,1.,on); hit=on and low<=z1+1e-6; l,r_=splash(t,(x,-.02,z1+.03),22,11*i,(.9,.7,1.5)) if hit else ([],[]); q=[(p,w) for p,w in zip(l,r_) if p[2]>z1+.01 and math.hypot(p[0]-x,p[1])<.66]; sp[i].set([p for p,_ in q],[w for _,w in q] if q else .05)      # drops stay in the glass
    srf=lambda k:G[k][1]+TB+max(L[k],.01)
    fall(0,0.,7.0,srf(1),T0,STOP); fall(1,2.15,5.14,srf(3),TC,STOP+.75); fall(2,-.05,3.34,srf(4),TF,STOP+1.5); fall(3,-2.72,1.74,srf(6),T6,STOP+1.8)
    hand.rotation_euler=(0,0,-2.6*sm(t,T0-.40,.45)+2.6*sm(t,STOP-.35,.40))
    # number 6 runs over
    P=[];R_=[]; x4,z4r=G[6][0],G[6][1]+H
    if t>TG-.05:
        for i in range(40):
            k=.55+.35*rnd(i,1); b0=TG+rnd(i,2)*(STOP+1.9-TG); u=t-b0
            if 0<u<k: a=-math.pi/2+(rnd(i,3)*2-1)*1.25; r=R+.03+.10*u; P.append((x4+r*math.cos(a),r*math.sin(a),z4r+.03-4.2*u*u-.25*u)); R_.append(.040+.028*rnd(i,4))
    ovr.set(P,R_ if P else .05)
    D=[]; Z=[]
    if t<T0-.1:
        u=(t-.35)%.80; h=7.0-15.*max(0.,u-.34)**2/2
        if t>.35-.80 and h>G[1][1]+TB+.03: D.append((0,0,h-.05)); Z.append(.085*sm(u,0,.34))
    drp.set(D,Z if D else .05)
    look=(-1.9,0,5.6) if t<no+.3 else (0,0,5.9) if t<TC else (2.1,0,4.5) if t<TF else (0,0,2.8) if t<five else (2.1,0,1.3) if t<full-.3 else (-2.7,0,1.2)
    if t<go: k=int(max(0,t-.2)/.45)%6+1; look=(G[k][0],0,G[k][1]+.6)
    bl=(1.7,4.1,7.3,10.2,13.3,16.6,19.9,23.4,26.)
    for i,f in enumerate(fr): d=np.array(look)-f.at; n=np.hypot(d[0],d[2])+1e-6; f.pose(t,None,(float(d[0]/n)*1.1,float(d[2]/n)*1.1),-.5 if no<t<no+1. or TS<t<TS+1.3 or five<t<five+.9 else 1. if t>full else .5,hop(t,full+.25+.12*i,.42,.45)+hop(t,full+.85+.12*i,.42,.35)+hop(t,.15+.1*i,.4,.3),[b+.4*i for b in bl],turn=(.25,-.25)[i])
    for k,(x,z) in G.items(): anchor("n%d"%k,(x,-R,z+.56)); 
    anchor("l",(-1,0,3)); anchor("r",(1,0,3)); anchor("k1",tuple(W12.at(.30))); anchor("k2",tuple(W45.at(S45))); anchor("bend",(.43,0,4.80)); anchor("half4",(-.9,0,2.62)); anchor("rim3a",(.55,0,4.86)); anchor("rim3b",(3.1,0,4.86)); anchor("low",(.95,0,5.93))
    x,z,w=cam(t); camera((x*.55+.10*math.sin(t*.45),-30,z+4.6),(x,0,z),w-.22*sm(t,0,go))
if __name__=="__main__": build(); run(pose)
