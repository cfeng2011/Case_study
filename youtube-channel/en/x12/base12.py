"""x12, part 2: which ball falls at which second (from the words), the scenes on the scale as physics, the cameras"""
from show12 import *
rg12=np.random.default_rng(12); dx=lambda r,w=150.: float(rg12.uniform(-w+r*.3,w-r*.3)); FALL=.70
def flow(cs,ta,tb,side=1,rad_=rad1,w=150.,pw=1.,**k):
    """countries cs fall one after another between ta and tb"""
    n=len(cs); return [(c,side,ta+(tb-ta)*((i+.5)/n)**pw,dx(rad_(c),w),rad_(c),POP[c]) for i,c in enumerate(cs)]
inside=lambda c,side,r,t=0.: (c,side,t,0.,r,POP[c],"in")
rk=lambda a,b: ORDER[a-1:b]      # number a to b, the smallest first
def drops(*marks,t0):
    """marks: (number, second when it lands): the numbers in between fall evenly; returns balls and the landing times by number"""
    B=[]; L={}; n0,tl=0,t0
    for n,t in marks:
        cs=rk(n0+1,n); m=len(cs)
        for j,c in enumerate(cs): u=(j+1)/m; tt=tl+(t-tl)*u; B.append((c,1,tt-FALL,dx(rad1(c)),rad1(c),POP[c])); L[n0+1+j]=tt
        n0,tl=n,t
    return B,L
SIM={}
def S_(name,balls,a,b,ev=(),th0=-TMAX,sub=16,flaps=None):
    q=Sim(name,balls,b-a,ev,th0,a,sub); q.flaps=flaps or {}; q.spec=balls; SIM[name]=q; return q
# --- the first scene: India, then one hundred countries --------------------------------------------------------
a,b=st("drop"); tH=W("o3","One hundred",.12); BO,LO12=drops((1,W("o2","One after",.1)),(10,W("o3","Ten",.10)),(50,W("o3","Fifty",.10)),(100,tH),t0=W("o2","And these",.3)); S_("open",[("in",0,a-.25,0.,RI,POP["in"],-60.,900.)]+BO,a-.25,b,th0=0.)
# --- the ring: India alone, then Bob sits down ------------------------------------------------------------------
a,b=st("intro")[0],st("bob")[1]; tSIT=Z_("r3")+.34; tUP=AT["r5"]+.10; S_("ring",[inside("in",0,RI,a)],a,b,[(tSIT,tUP,"extra",1,IND*50.)])
# --- round 1 ----------------------------------------------------------------------------------------------------
a,b=st("vatican")[0],st("climb")[1]; w=lambda k,x,o=.0: W(k,x,o)
MARK=[(1,w("a1","Vatican",.25)),(2,w("a4","Tuvalu",.15)),(3,w("a4","Nauru",.15)),(4,w("a4","Palau",.15)),(5,w("a4","San Marino",.25)),(24,w("a4","Iceland",.20)),(33,w("a4","Luxembourg",.20)),(50,w("a4","Slovenia",.20)),
 (65,w("a7","Mongolia",.20)),(76,w("a7","Ireland",.15)),(79,w("a7","Norway",.15)),(97,w("a7","Belarus",.20)),(106,w("a8","Tajikistan",.15)),(131,w("a10","One hundred",.1)),(132,w("a10","Kazakhstan",.25)),(141,w("a10","Australia",.20)),(144,w("a10","Nepal",.15)),(148,w("a10","Peru",.15)),(149,w("a10","Ghana",.15)),(152,w("a10","Poland",.15)),(154,w("a10","One hundred fifty",.35)),(155,w("a10","Morocco",.20)),(156,w("a11","Ukraine",.42))]
B1,LND=drops(*MARK[:1],t0=MARK[0][1]-.5)
for (n0,t0),(n1,t1) in zip(MARK,MARK[1:]):
    cs=rk(n0+1,n1); m=len(cs); g0=max(t0+.12,t1-{24:1.5,33:1.1,50:1.5,65:2.0,106:2.0,131:3.4}.get(n1,1e9))
    for j,c in enumerate(cs): tt=g0+(t1-g0)*(j+1)/m; B1.append((c,1,tt-FALL,dx(rad1(c)),rad1(c),POP[c])); LND[n0+1+j]=tt
tTIP=LND[156]; S_("small",[inside("in",0,RI,a)]+B1,a,b)
TL=np.array([LND[i] for i in range(1,157)])
def count1(t): n=int((TL<=t).sum()); return n,CUM[n]
# --- round 2: continents ----------------------------------------------------------------------------------------
def cont(name,cs,named,wide=1.35,out=True):
    a,b=st(name); t0=a+.10; cs=sorted(cs,key=lambda c: rg12.random()); T=dict(zip(cs,np.linspace(t0,t0+wide,len(cs)))); [T.__setitem__(c,t-.55) for c,t in named.items()]; B=[(c,1,t,dx(rad1(c),190),rad1(c),POP[c]) for c,t in sorted(T.items(),key=lambda q:q[1])]
    ev=[(b-.42,b+9,"open",1,1.)] if out else []; S_(name,[inside("in",0,RI,a)]+B,a,b,ev,flaps={1:[(b-.42,b+9)]} if out else None); return B
BEU=cont("europe",EU,{"ru":w("b3","Russia",.1)}); BAM=cont("america",AM,{"ca":w("b4","Canada",.1),"cl":w("b4","Chile",.1)},1.2); BAF=cont("africa",AF,{},1.5,False)
# --- round 3: the copy machine ------------------------------------------------------------------------------------
a,b=st("copyus"); WN=("One","Two","Three","Four","Five"); S_("copyus",[inside("in",0,RI,a)]+[("us",1,w("k2",x+("!" if x=="Five" else "."),-.50),(-70,80,-40,90,0)[j],rad1("us"),POP["us"]) for j,x in enumerate(WN)],a,b)
a,b=st("copymore"); JC=[("de",18,w("k3","Germany")),("ca",36,w("k3","Canada")),("au",54,w("k3","Australia")),("nl",81,w("k3","The Neth"))]
for c,n,t in JC: S_("jar_"+c,[(c,1,t-.45+1.15*(j+.5)/n,dx(rad1(c),200),rad1(c),POP[c]) for j in range(n)],a,b,[(a,b+9,"tilt",1,0.)],th0=0.)
a,b=st("copyice"); NI=3736; tI=w("k4","And Iceland",.35); rI=K1*POP["is"]**.5; S_("copyice",[inside("in",0,RI,a)]+[("is",1,tI-.6+(Z_("k4")-.15-tI)*(j+.5)/NI,float(rg12.uniform(-225,225)),rI,POP["is"],-30.-float(rg12.uniform(0,60)),600.) for j in range(NI)],a,b,sub=28)
# --- round 4: China -------------------------------------------------------------------------------------------------
a,b=st("old"); H0,H1=AT["c2"]+.05,w("c2","India took",-.1); NH=60      # 1950 to 2023: China's lead over India, 57 % at first (about 544 to 347 million), then less and less
def lead(u): return float(np.interp(1950+73*u,[1950,1960,1970,1980,1990,2000,2010,2020,2023],[1.57,1.49,1.48,1.41,1.32,1.19,1.09,1.02,1.0]))
HIST=[(H0+(H1-H0)*j/NH,H0+(H1-H0)*(j+1)/NH+1e-4,"extra",1,IND*lead((j+.5)/NH)-POP["cn"]) for j in range(NH)]
S_("old",[inside("in",0,RI,a),("cn",1,w("c1","China",-.35),-6.,rad1("cn"),POP["cn"])],a,b,HIST)
a,b=st("kenya"); KT=dict(kr=(w("c4","South Korea",-.45),w("c4","Colombia",-.45)),co=(w("c4","Colombia",-.30),w("c4","And Kenya",-.10)),ke=(w("c4","And Kenya",.28),1e9)); S_("kenya",[inside("in",0,RI,a),inside("cn",1,rad1("cn"),a)]+[(c,1,t0,40.,rad1(c),POP[c],None,420.,t1) for c,(t0,t1) in KT.items()],a,b,th0=-TMAX*.45); tKE=KT["ke"][0]+.55
# --- the whole world ------------------------------------------------------------------------------------------------
REST=[c for c in POP if c not in BIG7]; a,b=st("all"); mixd=sorted(POP,key=lambda c:rg12.random()); S_("all",[(c,int(j%2 if c not in("in","cn") else c=="cn"),a-.2+2.6*(j+.5)/195,dx(rad2(c),190),rad2(c),POP[c]) for j,c in enumerate(mixd)],a-.25,b,th0=0.)
a,b=st("seven")[0],st("swap")[1]; t7=w("d3","The seven"); tR=w("d3","and everybody"); XB=dict(zip(BIG7,(-115,118,-150,0,150,-60,70))); T7={c:t7-.30+.19*j for j,c in enumerate(BIG7)}
tBR=w("d5","Brazil",.30); tET=w("d5","Ethiopia",.15); tEO=w("d5","Out!",.0); tVN=w("d5","Vietnam",.05); FLYT=.62
S7=[(c,0,T7[c],XB[c],rad2(c),POP[c],None,420.,tBR if c=="br" else 1e9) for c in BIG7]+[(c,1,tR-.35+1.5*(j+.5)/188,dx(rad2(c),200),rad2(c),POP[c],None,300.,tET if c=="et" else tVN if c=="vn" else 1e9) for j,c in enumerate(sorted(REST,key=lambda c:rg12.random()))]+[("br",1,tBR+FLYT,-60.,rad2("br"),POP["br"],-40.,500.),("et",0,tET+FLYT,60.,rad2("et"),POP["et"],-40.,500.,tEO),("et",1,tEO+FLYT,40.,rad2("et"),POP["et"],-40.,500.),("vn",0,tVN+FLYT,30.,rad2("vn"),POP["vn"],-40.,500.)]
S_("seven",S7,a,b,th0=0.); MOVES=[("br",0,1,tBR),("et",1,0,tET),("et",0,1,tEO),("vn",1,0,tVN)]
def lists7(t):
    """who is on which side at second t"""
    L=set(BIG7); L.discard("br") if t>=tBR+FLYT*.5 else None; t>=tET+FLYT*.5 and t<tEO+FLYT*.5 and L.add("et"); t>=tVN+FLYT*.5 and L.add("vn"); return L
NS=10; SPL=[]
for q in range(NS):
    r=np.random.default_rng(100+q); L=[c for c in POP if c!="va" and r.random()<.5]; L=[c for c in L if c not in("in","cn")]+(["in"] if q%2 else ["cn"]); R=[c for c in POP if c not in L and c!="va"]; SPL.append((L,R)); S_(f"try{q}",[(c,z,.35*r.random(),float(r.uniform(-200,200)),rad2(c),POP[c],60.,500.) for z,G_ in((0,L),(1,R)) for c in G_],0.,4.2,th0=0.)
a,b=w("d9","it found",-.1),st("you")[1]; tFND=a; TIE=[(c,z,a-.10+1.1*(j+.5)/97,dx(rad2(c),190),rad2(c),POP[c],None,420.) for z in(0,1) for j,c in enumerate(sorted(TEAMS[z],key=lambda c:rg12.random()))]; S_("tie",TIE,a-.15,b,[(a+1.5,b+9,"tilt",1,0.)],th0=0.)
RIV12=[("br","ar"),("au","nz"),("es","pt")]
