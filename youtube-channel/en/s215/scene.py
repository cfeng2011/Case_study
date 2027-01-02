"""The greedy cup of Pythagoras: fill it over the bend of the hidden tube and the siphon empties it, onto the friend below."""
import sys,os; D_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D_+"/../b3")
from water import *
B_=json.load(open(os.environ["BEATS"])) if "BEATS" in os.environ else {}; Q=lambda k,d=0.: B_.get(k,d)
go,half_,more,runs,every,inside,below,nothing,over,falls,pulls,greedy=[Q(k) for k in("go","half_","more","runs","every","inside","below","nothing","over","falls","pulls","greedy")]
ZF=-2.68; ZB,ZR=1.20,3.40; ZO,ZT=1.35,2.67; TR=.135; ZC=ZT-.02      # floor; cup from, to; the tube: opening, bend
def ri(z): return 1.88*max(0.,(z-1.11)/2.29)**.42
def bend(P,r=.34):
    P=[np.array(p,float) for p in P]; o=[P[0]]
    for a,c,b in zip(P,P[1:],P[2:]):
        u,v=a-c,b-c; lu,lv=np.linalg.norm(u),np.linalg.norm(v); d=min(r,lu*.49,lv*.49); p,q=c+u/lu*d,c+v/lv*d; o+=[p*(1-s)**2+c*2*s*(1-s)+q*s*s for s in np.linspace(0,1,9)]
    return np.array(o+[P[-1]])
class Path:
    def __init__(s,P,r=.34): X=bend(P,r); s.P=np.stack([X[:,0],0*X[:,0],X[:,1]],1); s.d=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(s.P,axis=0),axis=1))]); s.L=s.d[-1]
    def at(s,a): return np.stack([np.interp(a,s.d,s.P[:,k]) for k in range(3)],-1)
    def row(s,a,b,n): return s.at(np.linspace(a,b,n))
TU=Path([(-.27,ZO),(-.27,ZT+.13),(.27,ZT+.13),(.27,1.27),(0,.92),(0,-.30)],.26); SB=float(TU.d[np.argmax(TU.P[:,2])])      # SB: where the top of the bend is, along the tube
# the water, moment by moment: (time, height)
S1,E1=runs-.02,every+.80; S2,E2=over+.66,greedy+.05; LO=ZO-.02
K=[(.35,ZB+.03),(half_+.55,2.13),(runs-.95,2.13),(S1,ZC),(S1+.28,ZC+.16),(E1,LO),(inside+.45,LO),(nothing-.1,2.37),(over-.05,2.37),(S2,ZC),(S2+.25,ZC+.13),(E2,LO)]
def lev(t): return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
POUR=((.35,half_+.50),(runs-.95,S1+.40),(inside+.45,nothing-.1),(over-.05,S2+.40))
def build():
    global wat,top,pil,tw,jug,js,fr,drips,out,spl,pud,beads,fillspl
    reset("#F4C8B0",.9,expo=.36).cycles.transparent_max_bounces=20; box("wall",(0,3.6,4),(40,.3,34),mat("wl","#FF8A5E",.85,spec=.15),0); mesh("floor",[(-14,-12,ZF),(14,-12,ZF),(14,3.5,ZF),(-14,3.5,ZF)],[(0,1,2,3)],mat("flo","#F3E3C4",.4,spec=.3,coat=.2),smooth=False)
    area("key",(-7,-13,14),(0,0,1),6.5,2900,"#FFF1DC"); area("fill",(9,-14,6),(0,0,1),10,1150,"#D6E6FF"); wh=mat("marble","#FFF8EA",.6,spec=.3)
    for x in(-3.75,3.75):      # two columns
        a=np.arange(160)/160*math.tau; rr=.62-.055*np.abs(np.sin(8*a))**.6; z=np.linspace(ZF+.45,9.,2); V=np.array([(x+rr[i]*math.cos(a[i]),2.35+rr[i]*math.sin(a[i]),zz) for zz in z for i in range(160)]); mesh("col",V,[(i,(i+1)%160,160+(i+1)%160,160+i) for i in range(160)],wh); box("cb",(x,2.35,ZF+.13),(1.75,1.5,.26),wh,.05); lathe("ct",[(0,0),(.80,0),(.86,.08),(.80,.17),(.64,.2),(0,.2)],wh,48).location=(x,2.35,ZF+.26)
    gl=mat("glass","#F2FBFF",.04,spec=.9,coat=1.,alpha=.10); bl=mat("glass2","#E2F4FF",.05,spec=.9,coat=1.,alpha=.34); Z=np.linspace(1.12,ZR,26)
    lathe("bowl",[(ri(z)+.03,z) for z in Z],gl,96); ring("rim",ri(ZR)+.03,.040,mat("rimm","#F6FCFF",.1,spec=.9,coat=1.,emit=.35),96,10).location=(0,0,ZR); lathe("stem",[(0,0),(1.10,0),(1.12,.05),(.95,.13),(.34,.30),(.21,.50),(.20,.76),(.27,1.0),(.45,1.15)],bl,72)
    pil=mat("gold","#F2B632",.22,metal=.75,coat=.5); lathe("pillar",[(.56,1.23),(.56,1.31),(.50,1.37),(.50,2.83),(.46,2.99),(.34,3.11),(.18,3.18),(0,3.20)],pil,56); [ball("hole",(.50*math.cos(a),.50*math.sin(a),1.49),.07,mat("dark","#3A2408",.9),14) for a in(-.5,-1.1,-1.6,-2.1,-2.7)]
    mesh("tube",*tube(TU.row(0,TU.L-.02,110),TR,18),mat("pipe","#FFC04A",.10,spec=.9,coat=1.,alpha=.42)); tw=mesh("tw",*tube([(j*.01,0,0) for j in range(90)],.148,14),mat("tw","#0038E0",.15,spec=.6,emit=.35))
    n=72; M=14; wat=mesh("wat",np.zeros((n*M,3)),[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(M-1) for i in range(n)]+[tuple(range(n))[::-1]],mat("wat","#1F8CFF",.06,spec=.7,coat=.5,emit=.16,alpha=.40)); top=mesh("top",np.zeros((3*n,3)),[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(2) for i in range(n)]+[tuple(range(2*n,3*n))],mat("top","#7ED0FF",.05,spec=.9,coat=.8,emit=.34,alpha=.72))
    wd=mat("oak",rough=.42,tex="oak",rep=(.45,1.),spec=.4,coat=.2); lathe("seat",[(.24,-.24),(1.62,-.24),(1.70,-.18),(1.70,-.06),(1.62,0),(.24,0),(.24,-.24)],mat("walr",rough=.45,tex="walnut",rep=(.35,1.),coat=.3),80); [box("leg",(a*1.22,b*1.05,(ZF-.24)/2),(.20,.20,-.24-ZF),mat("legm","#8A5A34",.5),.05) for a in(-1,1) for b in(-1,1)]
    cl=mat("clay","#1D4FC4",.30,spec=.5,coat=.6); ws=mat("band","#FFF3DC",.5); body=lathe("jb",[(0,-.78),(.42,-.78),(.46,-.72),(.72,-.35),(.80,0),(.70,.34),(.46,.60),(.40,.74),(.50,.92),(.46,.94),(.36,.76),(0,.70)],cl,64); bd=lathe("jw",[(.795,-.12),(.815,-.06),(.815,.10),(.785,.16)],ws,64); h=mesh("jh",*tube([(.66+.42*math.sin(a),0,.24+.44*math.cos(a)) for a in np.linspace(.35,math.pi-.25,20)],.085,12),cl); lip=mesh("jl",*tube([(-.30,0,.80),(-.44,0,.90),(-.60,0,.97)],[.20,.16,.09],14),cl); jug=group("jug",[body,bd,h,lip])
    js=Stream("js",.085); fillspl=Swarm("fs",20,drop_m()); fr=[Friend("yellow",0,.0,ZF+.68,.68,lean=.10),Friend("mint",2.72,-.35,ZF+.68,.68,lean=-.20)]; out=[Stream("o%d"%i,[.115,.062,.055,.055,.05,.05][i]) for i in range(6)]; spl=Swarm("spl",30,drop_m()); pud=lathe("pud",[(0,0),(.96,0),(1.,.018),(.97,.045),(.90,.055),(0,.055)],mat("pud","#6CC8FF",.03,spec=.9,coat=1.,alpha=.75),72); beads=Swarm("bd",12,mat("bead","#FFFFFF",.3,emit=1.2))
def pose(t):
    L=lev(t); al=1-.90*sm(t,inside-.15,.6); pil.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value=al
    pouring=[a+.18<t<b for a,b in POUR]; w=1. if any(pouring) else .25; n=72; M=14; on=L>ZB+.05 and t>.5
    show(wat,on); show(top,on)
    if on:
        z=np.linspace(ZB+.02,L,M); a=np.arange(n)/n*math.tau; c=np.stack([np.cos(a),np.sin(a)],1); V=np.concatenate([np.concatenate([c*(ri(q)-.02),np.full((n,1),q)],1) for q in z]); move(wat,V); rt=ri(L)-.02; T=np.concatenate([np.concatenate([c*rt*k,np.full((n,1),L+.004)+(0 if j==0 else .020*w*np.sin(7*c[:,:1]*k*3-15*t))],1) for j,k in enumerate((1.,.8,.56))]); move(top,T)
    # the tube
    sip=[S1<t<E1+.35,S2<t<E2+.35]; X=TU.P[:,2]; up=float(np.interp(min(max(L,ZO),ZC+.10),X[:int(np.argmax(X))+1],TU.d[:int(np.argmax(X))+1])) if on else 0.; a_,b_=0.,up
    if any(sip): s0,e0=((S1,E1),(S2,E2))[sip.index(True)]; b_=lerp(SB,TU.L,min(1,((t-s0)/.30)**1.3)); a_=TU.L*max(0,(t-e0)/.35)
    elif t>E1 and L<=LO+.03: b_=0.
    show(tw,b_-a_>.03); b_-a_>.03 and move(tw,tube(TU.row(a_,min(b_,TU.L),90),.148,14)[0])
    run=any(sip) and b_>=TU.L-1e-6 and a_<TU.L; beads.set([tuple(TU.at((i*TU.L/12+4.4*t)%TU.L)+np.array([0,-.16,0])) for i in range(12)] if any(sip) and al<.5 and b_>=TU.L-.01 and a_<.02 else [],.045)
    # out of the foot, onto the hat, over the brim
    f=fr[0]; k=f.k; tip=ZF+.68+2.16*k; ph=0 if not any(sip) else (S1,S2)[sip.index(True)]+.30; q=t-ph if any(sip) else 0.; wet=any(sip) and q>0 and a_<TU.L*.98
    out[0].pose(t,[(0,0,-.28),(0,0,-.5),(0,0,max(tip+.03,-.28-7.5*q*q-.8*q))],1.,1.,wet)
    for i,an in enumerate((-90,-48,-132,-8,-172)):
        g=math.radians(an); r1=1.24*k; P=[(.03*math.cos(g),.03*math.sin(g),tip),(r1*.55*math.cos(g),r1*.55*math.sin(g),tip-.80*k),(r1*math.cos(g),r1*math.sin(g),ZF+.68+.52*k),((r1+.10)*math.cos(g),(r1+.10)*math.sin(g),ZF+.68+.10*k),((r1+.13)*math.cos(g),(r1+.13)*math.sin(g),ZF+.03)]
        out[1+i].pose(t,P,.9,1.1,wet and q>.22)
    l,r_=splash(t,(0,0,tip+.05),30,3,(1.5,1.1,1.9)) if wet and q>.15 else ([],[]); spl.set(l,r_ if l else .05); p=1.45*sm(t,S1+.5,E1-S1)+.45*sm(t,S2+.5,1.8); show(pud,p>.05); pud.location=(0,-.15,ZF+.005); pud.scale=(max(p,.01),max(p,.01)*.8,1.)
    # the jug
    th=0.; 
    for a,b in POUR: th=max(th,sm(t,a-.42,.50)*(1-sm(t,b-.05,.50)))
    th*=-math.radians(74); o=np.array([2.42,0.,4.07+.05*math.sin(1.9*t)]); jug.location=tuple(o); jug.rotation_euler=(0,th,0); lx,lz=-.60,.97; lip=(o[0]+lx*math.cos(th)+lz*math.sin(th),0,o[2]-lx*math.sin(th)+lz*math.cos(th)); act=[(a,b) for a,b in POUR if a<t<b+.45]
    if act:
        a,b=act[0]; zt=max(L,ZB+.03) if on else ZB+.03; g=15.; u0=max(0.,t-b); T=math.sqrt(2*max(.2,lip[2]-zt)/g); u1=min(T,t-a); s_=np.linspace(u0,u1,14) if u1>u0+.02 else None
        if s_ is not None: js.pose(t,[(lip[0]-1.35*x,0,lip[2]-g*x*x/2) for x in s_],1.,.8); hit=u1>=T-1e-6; l,r_=splash(t,(lip[0]-1.35*T,-.02,zt+.03),20,7,(.7,.5,1.2)) if hit else ([],[]); q_=[(p,v_) for p,v_ in zip(l,r_) if p[2]>zt+.01 and math.hypot(p[0],p[1])<ri(zt)-.08]; fillspl.set([p for p,_ in q_],[v_ for _,v_ in q_] if q_ else .05)
        else: js.pose(t,[(0,0,0),(0,0,.1)],on=False); fillspl.set([])
    else: js.pose(t,[(0,0,0),(0,0,.1)],on=False); fillspl.set([])
    bl=[b+.35*i for i in(0,1) for b in(1.3,3.7,5.9,9.0,12.1,15.3,18.4,21.2,24.1)]; soak=(S1+.35<t<E1+1.0) or (S2+.35<t<E2+3.); z=0.
    f.pose(t,(f.p[0]+(.03*math.sin(50*t) if wet else 0),f.p[1]),(.25*math.sin(1.1*t),1.) if t<S1+.3 else (.9,.1) if not soak else (0,-.3),-.9 if soak else .2 if t>E1 else .8,.10*abs(math.sin(13*t)) if wet else 0.,bl[:9],closed=1. if wet and q>.25 else 0.)
    fr[1].pose(t,None,fr[1].see((0,0,2.6) if not soak else (0,0,-2.)),1. if soak else .6,hop(t,.2,.4,.3)+sum(hop(t,x+.5+.5*i,.42,.35) for x in(S1,S2) for i in(0,1)),bl[9:],turn=-.30)
    for n_,p_ in (("lineL",(-ri(ZC)-.45,0,ZC)),("lineR",(ri(ZC)+.45,0,ZC)),("bend",(0,0,ZT+.13)),("top",(0,0,ZR)),("l",(-1,0,2)),("r",(1,0,2)),("half",(ri(2.13)+.1,0,2.13))): anchor(n_,p_)
    z=sm(t,inside-.35,.9)*(1-sm(t,greedy-.35,.8)); x0,z0,wd_=lerp(.12,.05,z),lerp(1.10,1.92,z),lerp(8.55,5.5,z); camera((x0*.55+.12*math.sin(t*.45),-30,z0+4.9),(x0,0,z0),wd_-.28*sm(t,0,go)*(1-z))
if __name__=="__main__": build(); run(pose)
