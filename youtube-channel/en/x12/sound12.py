"""x12, sound: every impact of the physics is heard (glass for the jars, marbles for the balls, the smaller the higher), a boxing bell for every round, a crowd that cheers and groans, a note for every country that climbs with the count; music in 1.8-second bars that is quiet while people think"""
from scenes12c import *
import tune,ast
from scipy.signal import butter,sosfilt
BAR=words.BAR; SR_=48000; KEYS={"open":0,"ring":0,"small":2,"cont":4,"copy":5,"china":-3,"world":0,"end":2}; KT_=sorted((TS[k],v) for k,v in KEYS.items())
def _take(f,names):
    f=open(os.path.join(H12,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI)
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,slurp_,crunch_,burp_,boing_,squeak_=_take("x07/sound7.py",["res","slurp_","crunch_","burp_","boing_","squeak_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"])
def key(t): return [v for a,v in KT_ if a<=t+.05][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/BAR)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
def bandp(x,a,b): return sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),x)
def ding_(n=1,f=1046.,gap=.19,d=1.5):
    """the bell of a boxing ring"""
    N=int((d+gap*n)*SR_); x=np.zeros(N); rg=np.random.default_rng(1)
    for k in range(n): t=np.arange(int(d*SR_))/SR_; y=sum(a*np.sin(math.tau*f*q*t+q)*np.exp(-t/c) for q,a,c in((1,.8,.55),(1.006,.5,.5),(1.52,.55,.34),(2.08,.5,.26),(2.77,.35,.16),(3.62,.3,.09),(5.1,.25,.04)))+.5*rg.normal(size=len(t))*np.exp(-t/.0025); i=int(k*gap*SR_); x[i:i+len(t)]+=y*np.minimum(1,(d-t)/.3)
    return (x/np.abs(x).max()).astype(np.float32)
def gong_(d=2.8,f=92.):
    t=np.arange(int(d*SR_))/SR_; rg=np.random.default_rng(2); x=sum(np.sin(math.tau*f*q*t+p)*np.exp(-t/c)*a*np.minimum(1,t/s_) for q,a,c,s_,p in((1,1,1.1,.004,0),(1.49,.7,.9,.01,1),(1.98,.6,.8,.02,2),(2.74,.5,.7,.05,3),(3.37,.45,.6,.08,4),(4.1,.4,.5,.10,5),(5.43,.3,.4,.12,6),(6.79,.25,.35,.14,1)))+.25*bandp(rg.normal(size=len(t)),900,4200)*np.exp(-t/.5)*np.minimum(1,t/.12); return (x/np.abs(x).max()*np.minimum(1,(d-t)/.4)).astype(np.float32)
VOW={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
def crowd_(d=2.2,kind="yeah",n=34,seed=1):
    """many voices: cheering (the pitch climbs), or a long oh (the pitch falls)"""
    N=int(d*SR_); x=np.zeros(N); rg=np.random.default_rng(seed); F=VOW[kind]; up=kind=="yeah"
    for v in range(n):
        a=rg.uniform(0,.28 if up else .10); L=rg.uniform(.45,.95)*(d-a); m=int(L*SR_); t=np.arange(m)/SR_; u=t/L; f0=rg.uniform(150,390)*(1+(.35 if up else -.22)*np.sin(u*PI/2)+.03*np.sin(math.tau*rg.uniform(4,7)*t+v)); ph=math.tau*np.cumsum(f0)/SR_; f_=float(f0.mean()); y=np.zeros(m)
        for k in range(1,int(3600/f_)+1): g=sum(w*math.exp(-((k*f_-f)/(110+.09*f))**2) for f,w in F)+.02; y+=g*np.sin(k*ph+rg.uniform(0,6.28))/k**.25
        e=np.minimum(1,t/.07)*np.minimum(1,(L-t)/(.45*L)); i=int(a*SR_); x[i:i+m]+=y*e*rg.uniform(.5,1)
    t=np.arange(N)/SR_; x=x/x.std()+(.9 if up else .25)*(lambda w:w/w.std())(bandp(rg.normal(size=N),700,3600)*(1+.5*np.sin(math.tau*3.1*t)))*np.minimum(1,t/.15); x*=np.minimum(1,t/.05)*np.minimum(1,(d-t)/(.5*d)); return (x/np.abs(x).max()).astype(np.float32)
def whistle_(d=.55):
    """the referee"""
    t=np.arange(int(d*SR_))/SR_; tr=.55+.45*np.sin(math.tau*31*t); x=(np.sin(math.tau*2850*t+.8*np.sin(math.tau*31*t))+.8*np.sin(math.tau*3040*t))*tr+.10*np.random.default_rng(4).normal(size=len(t)); return (x/np.abs(x).max()*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05)).astype(np.float32)
def copy_(d=.5,seed=0):
    """the copy machine: a motor and a roller"""
    t=np.arange(int(d*SR_))/SR_; rg=np.random.default_rng(seed); f=150+110*np.sin(PI*t/d); x=.5*np.sign(np.sin(math.tau*np.cumsum(f)/SR_))*(.6+.4*np.sin(math.tau*24*t))+.5*bandp(rg.normal(size=len(t)),1200,5200)*(.5+.5*np.sign(np.sin(math.tau*24*t))); return (bandp(x,180,5000)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.06)).astype(np.float32)
def creak_(d=.5,f=130.,seed=1):
    """the beam moves"""
    t=np.arange(int(d*SR_))/SR_; rg=np.random.default_rng(seed); p=f*(1+.5*t/d+.10*np.cumsum(rg.normal(size=len(t)))/SR_**.5); y=((np.cumsum(p)/SR_)%1<.12)*1.; return (bandp(y-y.mean(),500,2600)*np.sin(PI*t/d)**.5).astype(np.float32)
def thump_(d=.34,f=52.): t=np.arange(int(d*SR_))/SR_; return (np.sin(math.tau*np.cumsum(f*(1+2.2*np.exp(-t/.04)))/SR_)*np.exp(-t/.10)+.20*np.random.default_rng(3).normal(size=len(t))*np.exp(-t/.006)).astype(np.float32)
def _click(r,glass,v):
    """one impact of a ball with radius r"""
    rg=np.random.default_rng(int(r*7)+v*100+glass); f=(2350. if glass else 1500.)*(24/max(4.,r))**.42*(1+.05*rg.normal()); d=.16 if glass else .05; t=np.arange(int(d*SR_))/SR_
    x=sum(a*np.sin(math.tau*f*q*t+rg.uniform(0,6))*np.exp(-t/c) for q,a,c in(((1,.8,.045),(2.31,.55,.028),(4.2,.3,.014)) if glass else ((1,1.,.010),(1.63,.5,.006),(2.9,.35,.003))))+.35*rg.normal(size=len(t))*np.exp(-t/.0012); return (x*np.minimum(1,t/.0006)).astype(np.float32)
# which physics scene belongs to which second
WIN=[]
for N_,sc_,a_,b_ in STG:
    for k_ in {"drop":("open",),"intro":("ring",),"bob":("ring",),"vatican":("small",),"tiny":("small",),"climb":("small",),"europe":("europe",),"america":("america",),"africa":("africa",),"copyus":("copyus",),"copymore":tuple("jar_"+c for c,_,_ in JC),"copyice":("copyice",),"old":("old",),"kenya":("kenya",),"all":("all",),"seven":("seven",),"swap":("seven",),"tie":("tie",)}.get(N_,()): WIN.append((k_,a_,b_,N_))
WIN.append(("tie",tFND,st("search")[1],"search"))
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); CR=[crunch_(.25+.07*j,np.random.default_rng(j)) for j in range(6)]; D1,D2,D3=ding_(1),ding_(2),ding_(3); YE=[crowd_(2.4+.5*j,"yeah",34+6*j,j+1) for j in range(3)]; OH=crowd_(1.3,"ooh",30,7); AW=crowd_(1.5,"aww",30,9); TH=thump_()
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        def land_(T,m0,m1,g=.24,loud=()):
            """a note for every country that arrives"""
            T=sorted(T); n=len(T); l=-9.
            for j,t in enumerate(T):
                if t-l>=.028 or j in loud: add(t,"mar",note(t,m0+(m1-m0)*j/max(1,n-1)),g*(1.7 if j in loud else 1.),.15+.35*(j%3-1)); l=t
        # countdowns and questions, the bell of every round
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.34,.07)
        for k,ws in(("a6",("A: fifty","B: one","Or C")),("b2",("A: all","B: all","Or C")),("c3",("A: Kenya","B: South","Or C"))): [add(W(k,w,-.03),"wood",392.*2**(i/6),.55,i/1.5-.66) for i,w in enumerate(ws)]; a=AT[k]-.05; bells(a,(67,72),.26,.06)
        for k,n in(("r1",D2),("a1",D1),("b1",D1),("k1",D1),("c1",D1),("d1",D3)): fx(AT[k]-.42,n,.17)
        # opening
        fx(.27,TH,1.5); thud(.27,1.2,40.); fx(.30,OH,.10); bells(W("o1","One point",-.05),(60,67),.3,.08); land_(LO12.values(),54,84,.22); [(add(W("o3",w,.0),"wood",330*2**(j/4),.6,.4),bells(W("o3",w,.0),(67+5*j,72+5*j),.28,.05)) for j,w in enumerate(("Ten","Fifty","One hundred"))]; t=AT["o4"]-.05; fx(t,boing_(.5),.09,-.4); fx(t+.1,AW,.07); buzz(t,.4)
        t=W("o5","So how",-.05); thud(t,1.,42.); bells(t,(60,67,72,76),.34,.05); add(W("o5","Write",-.05),"wood",440.,.55,0.); t=W("o5","And at",-.05); thud(t,1.1,34.); t=W("o5","one single",-.05); [add(t+.11*j,"bell",note(t,(72,76,79,84,88,91)[j]),.26,j/2.5-1) for j in range(6)]
        # the ring
        fx(AT["r1"]-.3,YE[0],.075); t=W("r1","In the left",-.15); fx(t,whoosh_(.7,seed=4),.10); t=W("r1","India",-.03); thud(t,1.,42.); bells(t,(60,67,72),.3,.05); t=W("r1","the heavy",-.03); thud(t,.9,48.); [add(t+.07*j,"bell",note(t,(67,72,76,79,84)[j]),.3,j/2-1) for j in range(5)]; fx(W("r1","of the world",.1),YE[1],.12)
        fx(AT["r2"]-.3,whoosh_(.6,seed=5),.08); [(add(W("r2",w,-.05),"wood",392.*2**(j/4),.55,0.),bells(W("r2",w,-.05),(67+5*j,72+5*j),.26,.06)) for j,w in enumerate(("One person","The side"))]
        t=AT["r3"]-.25; fx(t,whoosh_(tSIT-t,300.,1500.,11),.14,.4); fx(tSIT,TH,1.5,.3); thud(tSIT,1.3,34.); fx(tSIT+.05,creak_(.5,120.),.16); fx(tSIT+.12,OH,.13); [add(tSIT+.35+.4*j,"wood",(740.,554.)[j%2],.34,0.) for j in range(max(2,int((tUP-tSIT-.4)/.4)))]; fx(tUP,whoosh_(.55,1200.,300.,12),.12,.4); fx(tUP+.28,creak_(.5,100.,3),.14); fx(AT["r5"]-.05,boing_(.45),.09,.4)
        # round one
        L=[LND[n] for n in range(1,157)]; land_(L,50,90,.26,{i-1 for i in(1,2,3,4,5,24,33,50,65,76,79,97,106,132,141,144,148,149,152,155,156)}); bells(W("a1","Vatican",-.05),(79,84),.24,.08)
        t=AT["a2"]-.15; fx(t,whoosh_(.5,seed=6),.08); t0=W("a2","how many",-.1); t1=Z_("a2")-.1; [add(t0+(t1-t0)*j/44,"soft",300*2**(1.6*j/44),.26,(j%9)/4.5-1) for j in range(44)]; bells(t1,(72,76,79,84),.3,.05); [fx(t1+.05+.17*j,squeak_(.15,900+170*(j%3)),.07,.3*(j%3-1)) for j in range(4)]; fx(AT["a3"]-.05,boing_(.4),.08,-.4)
        t=W("a4","two percent",-.05); buzz(t,.55); fx(t+.1,AW,.08); fx(AT["a5"]-.05,boing_(.4),.07,-.3)
        t=W("a7","That",-.05); thud(t,.9,46.); bells(t,(60,67,72),.28,.06); t=W("a7","And together",-.05); add(t,"wood",294.,.55,0.); bells(W("a7","Indonesia",-.05),(64,60),.28,.10); buzz(W("a8","Not even",-.05),.5); t=W("a10","Halfway",-.05); bells(t,(67,72,76),.28,.06); t=W("a10","It's moving",-.15); fx(t,creak_(.8,105.,5),.18); bells(t+.1,(72,79),.26,.07); t=W("a10","Ninety-eight",-.05); bells(t,(76,81),.3,.07); fx(t,OH,.08)
        t=tTIP; fx(t-.05,creak_(.6,90.,6),.20); fx(t+.03,TH,1.2); thud(t+.03,1.1,40.); bells(t+.1,(60,64,67,72,76,79,84),.40,.05); fx(t+.15,YE[2],.16); fx(t+.3,D3,.13); fx(AT["a12"]+.1,YE[0],.07); t=AT["a13"]-.05; bells(t,(67,72),.28,.07); f=W("a13","That's four",-.1); [(add(f+.07*j,"bell",note(f,67+3*j),.28,j/2-1)) for j in range(4)]; add(f+.28,"wood",220.,.6,.4)
        # round two
        t=W("b1","I'm sending",-.05); thud(t,.9,44.); bells(t,(60,67,72,76),.3,.05)
        for k,m in(("europe",(52,76)),("america",(54,79)),("africa",(52,86))): land_([v[2]+FALL for v in SIM[k].spec if v[1]==1 and v[2]>0],*m,.28)
        for k,w in(("b3","only half"),("b4","Not enough")): t=W(k,w,-.05); buzz(t,.55); fx(t+.05,AW,.09)
        t=W("b5","Africa wins"); fx(t-.15,creak_(.5,95.,7),.18); thud(t,1.1,42.); bells(t,(60,64,67,72,76,79,84),.38,.05); fx(t+.1,YE[1],.14); fx(AT["b6"]-.05,boing_(.35),.07,-.3)
        k="b7"; t=AT[k]-.1; fx(t,whoosh_(.5,seed=8),.07); [[add(W(k,w,-.05)+.9*j/n,"soft",330*2**((q+j/n)/3.),.26,2*j/n-1) for j in range(n)] for q,(w,n) in enumerate((("Europe",16),("North America",14),("all the islands",10)))]; [bells(W(k,w,-.05),(67+j%5*2,74+j%5*2),.22,.05) for j,w in enumerate(("Australia","New Zealand","Chile","Bolivia","Ecuador","Paraguay","Uruguay","Guyana","Suriname"))]; t=W(k,"eighty-nine",-.05); thud(t,1.,44.); bells(t,(60,67,72,76),.32,.05)
        t=W("b9","India still",-.05); thud(t,1.1,38.); buzz(t,.6); fx(t+.05,AW,.13); bells(W("b9","By one",-.05),(64,60),.28,.12)
        # round three
        t=W("k1","I've",-.05); add(t,"wood",392.,.5,0.); bells(t,(67,74),.26,.06)
        for j in range(5): t=SIM["copyus"].spec[j+1][2]; fx(t-.30,copy_(.55,j),.16,.45); thud(t+.62,.6,52.); bells(t+.50,(64+3*j,71+3*j),.30,.05)
        t=SIM["copyus"].spec[5][2]+.8; fx(t-.1,creak_(.5,95.,8),.16); bells(t,(60,67,72,76,79),.34,.05); fx(t+.1,YE[0],.12); fx(W("k2","You need",-.05),whoosh_(.4,seed=9),.05)
        for j,(cc,n,t0) in enumerate(JC): land_([v[2]+FALL for v in SIM["jar_"+cc].spec],50+3*j,74+4*j,.26); bells(t0+1.3,(67+3*j,72+3*j,79+3*j),.28,.05); thud(t0-.02,.5,60.)
        a=SIM["copyice"].spec[1][2]; b_=SIM["copyice"].spec[-1][2]; n=int((b_-a)/.5); [fx(a+.5*j,copy_(.52,j),.11,.45) for j in range(n)]; run_(a,b_-a,50,88,.20,40); t=SceneB.t_ice; t<1e8 and (fx(t-.1,creak_(.5,95.,9),.16),bells(t,(60,67,72,76,79,84),.34,.05),fx(t+.1,YE[0],.10)); fx(AT["k5"]-.1,boing_(.5),.08,.4); t=AT["k6"]-.03; thud(t,1.,40.); buzz(t,.5)
        # round four
        t=SIM["old"].spec[1][2]+.58; fx(t,TH,1.5,.3); thud(t,1.2,36.); fx(t+.02,gong_(),.24,.2); fx(t+.1,OH,.11); t0,t1=H0,H1; [add(t0+(t1-t0)*j/36,"tick",700+22*j,.24,0.) for j in range(36)]; run_(t0,t1-t0,48,76,.18,24); fx(t0,creak_(.5,100.,10),.14); t=t1; fx(t,whoosh_(.85,300.,1600.,13),.16); fx(t+.2,creak_(.6,90.,11),.15); thud(t+.8,1.,44.); bells(t+.8,(60,64,67,72,76,79),.36,.05); fx(t+.85,YE[1],.14)
        for j,k in enumerate(("kr","co","ke")): t=KT[k][0]; fx(t-.02,whoosh_(.5,1500.,500.,20+j),.06,.4); thud(t+.5,.6,58.); k!="ke" and (buzz(W("c4",("Not enough","Still not")[j],-.05),.5),fx(KT[k][1],boing_(.45),.10,.5))
        t=tKE+.25; t_=W("c4","And Kenya",-.1); [add(t_+.09*j,"tick",1500-500*(j%2),.4,0.) for j in range(max(1,int((t-t_)/.09)))]; fx(t-.15,creak_(.6,92.,12),.19); thud(t,1.1,40.); bells(t,(60,64,67,72,76,79,84),.40,.05); fx(t+.1,YE[2],.16); t=W("c5","By two",-.05); bells(t,(72,79),.28,.07); t=AT["c6"]-.05; fx(t,D2,.10); bells(t,(67,72,76),.28,.06)
        # the whole world
        q=SIM["all"]; land_([v[2]+FALL for v in q.spec],48,88,.20); t=W("d1","Eight",-.05); thud(t,1.,42.); bells(t,(60,67,72,79),.32,.06); t=W("d2","two teams",-.25); bells(t,(64,71),.30,.25); t=W("d2","exactly",-.05); bells(t,(72,76),.3,.06)
        [(thud(T7[c]+.55,.7,70-5*j),add(T7[c]+.55,"wood",392.*2**(-j/8),.5,-.5)) for j,c in enumerate(BIG7)]; land_([v[2]+FALL for v in SIM["seven"].spec if v[1]==1 and v[2]<tR+2],52,84,.18); t=W("d4","Seven",-.05); bells(t,(64,71),.28,.08); t=W("d4","And the seven",-.05); buzz(t,.55); fx(t+.3,AW,.09)
        for j,(cc,z0,z1,t0) in enumerate(MOVES): fx(t0,whoosh_(FLYT+.1,500.,1300.,30+j),.13,.5*(z1*2-1)); fx(t0+.05,boing_(.35),.06); thud(t0+FLYT+.25,.7,58.); fx(t0+FLYT+.2,creak_(.5,100.+6*j,13+j),.13)
        buzz(W("d5","Too light",-.03),.45); buzz(W("d5","Too heavy",-.03),.5); t=W("d5","Argh",-.03); thud(t,.9,44.); fx(t,squeak_(.3,500.),.07,-.3); t=W("d5","Still six",-.05); buzz(t,.5); fx(W("d5","This is",-.05),boing_(.5),.09,-.4)
        k="d6"; t=W(k,"Every",-.05); [(add(t+.63*j,"wood",(330.,440.)[j%2],.5,(-.5,.5)[j%2])) for j in range(max(2,int((W(k,"two countries",-.1)-t)/.63)))]; [add(W(k,"two countries",.25)+.07*j,"bell",note(t,67+3*j),.28,j/1.5-1) for j in range(4)]; [add(W(k,"Three",.25)+.07*j,"bell",note(t,64+3*j),.28,j/3.5-1) for j in range(8)]; t0=W(k,"And all",-.1); [add(t0+.5+.03*j,"tick",700+60*(j%20),.26,(j%20)/10-1) for j in range(int((W(k,"This many",-.1)-t0-.5)/.03))]; t=W(k,"This many",-.05); thud(t,1.1,38.); [add(t+.05*j,"bell",note(t,60+1.7*j),.22,(j%7)/3.5-1) for j in range(20)]; t=AT["d7"]-.05; thud(t,1.2,32.); bells(t+.05,(55,60),.32,.1); fx(AT["d8"]-.15,boing_(.45),.08,.5)
        a=st("search")[0]; n=int((tFND-a)/.10); [add(a+.10*j,"clack",900*2**(1.6*j/n),.34,(j%5)/2.5-1) for j in range(n)]; [fx(a+.2*j,_click(18.,1,j%3),.20,0.) for j in range(int((tFND-a)/.2))]; t=tFND; thud(t,1.3,36.); bells(t,(60,64,67,72,76,79,84,88),.42,.05); fx(t,D2,.10); land_([v[2]+FALL for v in SIM["tie"].spec],50,86,.20)
        t=W("d10","Ninety-seven coun",-.05); add(t,"wood",330.,.55,-.6); bells(t,(64,71),.26,.06); t=W("d10","Ninety-seven on",-.05); add(t,"wood",392.,.55,.6); bells(t,(67,74),.26,.06); t=W("d10","Vatican",-.1); bells(t,(79,84),.24,.07); fx(Z_("d10")+.02,whistle_(.5),.06); [(thud(W("d11",w,-.05),.7,54.),add(W("d11",w,-.03),"clack",1500.,.45,-.5),add(W("d11",v,-.03),"clack",1800.,.45,.5)) for w,v in(("Brazil","Argentina"),("Australia","New Zealand"),("Spain","Portugal"))]
        t=W("d12","Both",-.05); bells(t,(67,72,76),.3,.06); bells(W("d12","And the same",-.05),(72,76,79,84),.32,.06); t=W("d13","Wait",-.03); fx(t,whistle_(.30),.05); thud(t,1.2,38.); buzz(t,.6); t=W("d13","one more",-.05); bells(t,(84,),.34,.1); fx(t+.2,OH,.11); t=W("d14","The number",-.05); add(t,"wood",262.,.5,0.); t=W("d14","So one",-.05); bells(t,(64,67,71),.28,.16)
        t=AT["d16"]-.15; fx(t-.2,whoosh_(.7,200.,1700.,40),.14); thud(t+.42,1.5,34.); bells(t+.42,(60,64,67,72,76,79,84,88),.44,.045); fx(t+.5,YE[2],.15); t=W("d17","So you",-.05); thud(t,.9,44.); bells(t,(67,74),.3,.08); add(W("d17","Orange",-.05),"bell",note(t,67),.36,-.7); add(W("d17","Orange",-.05),"wood",330.,.55,-.7); add(W("d17","or blue",.05),"bell",note(t,72),.36,.7); add(W("d17","or blue",.05),"wood",440.,.55,.7); q=Z_("d17")+.2; [add(q+.18*j,"tick",1500-500*(j%2),.45,0.) for j in range(6)]
        # the teams, Bob
        a=st("teams")[0]; [add(a+.05+.016*j,"tick",800+14*j,.16,(j%17)/8.5-1) for j in range(60)]; bells(a,(67,72,79),.3,.07); bells(W("e1","Then",-.1),(72,76,79),.32,.07); q=Z_("e1")+.5; [add(q+.5*j,"tick",1000.,.24,0.) for j in range(int((st("teams")[1]-q-.3)/.5))]
        t=AT["e2"]-.05; thud(t,1.1,34.); t0=Z_("e2")+.02; fx(t0-.05,slurp_(1.0,300.,2400.,3),.38); run_(t0,.95,91,45,.24,24); [fx(t0+.30+.11*j,CR[(j*3)%6],.30,.3*(j%3-1)) for j in range(9)]; fx(t0+1.0,TH,1.1); thud(t0+1.0,1.2,36.); fx(t0+.10,OH,.12); fx(t0+.5,creak_(.8,110.,15),.16); fx(Z_("e3")+.05,burp_(84.,.45),.20); t=W("e4","Subscribe",-.05); thud(t,1.,46.); bells(t,(60,67,72,76,79,84),.36,.06); bells(W("e4","We need",-.05),(72,67),.26,.12); q=Z_("e4")+.45; add(q,"wood",392.,.6,0.); add(q+.14,"wood",392.,.6,0.); thud(q+.42,.9,50.); add(q+.42,"bell",note(q,72),.34,0.); fx(q+.5,D1,.12)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(st(n,c_)[0]-.1,"whoosh") for n,c_ in(("quiz","small"),("climb","small"),("europe","cont"),("america","cont"),("africa","cont"),("copymore","copy"),("copyice","copy"),("quizk","china"),("kenya","china"),("seven","world"),("ways","world"),("teams","end"),("last","end"))]; return super().track(out)
    def clinks(s,n):
        """what the physics hits"""
        x=np.zeros((n+SR_,2),np.float32); C={}
        for k,a,b,N in WIN:
            H=[h for h in SIM[k].hits() if a<=h[0]<b]; m=len(H)
            if not m: continue
            T=np.array([h[0] for h in H]); D_=np.histogram(T,np.arange(a,b+.1,.1))[0]; G=(.30 if N!="copyice" else .17)*(.75 if N.startswith("copymore") else 1)
            for j,(t,sd,r,v,gl) in enumerate(H):
                if r<4 and j%2: continue
                R=float(np.round(np.log2(max(3.,r))*3)/3); c=C.setdefault((R,gl,j%3),None)
                if c is None: c=C[(R,gl,j%3)]=_click(2**R,int(gl),j%3)
                q=max(1.,float(D_[min(len(D_)-1,int((t-a)/.1))])); g=G*min(1.,(v/2200))**.9*(min(r,130.)/24)**.35*(1.2 if gl else .8)/q**.42; i=int(t*SR_); p=(-.45 if sd==0 else .45) if "jar_" not in k else {"de":-.7,"ca":-.25,"au":.25,"nl":.7}[k[4:]]; e=min(len(c),len(x)-i)
                if e>0: x[i:i+e,0]+=c[:e]*g*math.sqrt((1-p)/2); x[i:i+e,1]+=c[:e]*g*math.sqrt((1+p)/2)
        return x[:n]
    def noises(s,n):
        x=np.zeros((n+4*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.55; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.55
        return x[:n]+s.clinks(n)+s.hall_(n)
    def hall_(s,n):
        """the murmur of the crowd, very quiet"""
        t=np.arange(n)/SR_; o=[]
        for c_ in(1,2): rg=np.random.default_rng(c_+50); w=bandp(rg.normal(size=n),220,950); w/=w.std(); o.append(w*.0042*(1+.5*np.sin(math.tau*t/3.7+c_)+.3*np.sin(math.tau*t/1.3+2*c_)))
        q=np.ones(n,np.float32)
        for N,sc,a,b in STG:
            if N in("quiz","quizc","quizk","map","ways","teams"): i,j=int(a*SR_),min(n,int(b*SR_)); q[i:j]=.35
        return (np.stack(o,1)*q[:,None]).astype(np.float32)
    def bed(s,n):
        LY=("kick","hat","fast","bass","pad","pluck"); lay={k:[] for k in LY}; hits=[(.27,1.2)]; rise=[]; drone=[]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        GAME=(1.,.8,.55,1.,.45,.85); INFO=(.6,.4,.15,.85,.6,.85); SOFT=(.3,.25,0.,.7,.7,.7); FULL=(1.,.95,.95,1.,.45,1.); HUSH=(0,.1,0,.3,.9,.25); OFF=(0,0,0,.25,.7,.1); BOB_=(.35,.2,0,.8,.5,.7)
        for N,sc,a,b in STG:
            if N=="drop": at(a,*GAME); t=W("o3","One hundred",.1); rise.append((AT["o2"],t,.35)); hits.append((t,1.)); at(AT["o4"]-.05,*HUSH); at(W("o5","So how",-.05),*INFO); t=W("o5","And at",-.05); at(t,*OFF); drone+=[(t-.05,0.),(t,.4),(b-.4,.35),(b-.2,0.)]; rise.append((t+.3,b-.3,.35))
            elif N=="intro": at(a,0,.2,0,.5,.8,.3); t=W("r1","the heavy",-.05); rise.append((a+.3,t,.35)); hits.append((t,1.1)); at(t,*FULL); at(AT["r2"]-.1,*INFO)
            elif N=="bob": at(a,*BOB_); hits.append((tSIT,1.3)); at(tSIT,*OFF); at(tUP,*INFO)
            elif N=="vatican": at(a,0,.2,0,.5,.8,.4); at(AT["a2"]-.1,*INFO)
            elif N=="tiny": at(a,*GAME); at(W("a4","two percent",-.1),*HUSH)
            elif N in("quiz","quizc","quizk"): q0,q1=ask(sc); at(a,*INFO); at(q0,0.,0.,0.,.25,.5,.45); at(q1,*INFO)
            elif N=="climb": at(a,*GAME); t=W("a7","That",-.05); at(t,*INFO); at(AT["a9"]-.1,*FULL); rise.append((W("a10","It's moving",-.1),AT["a11"],.45)); at(W("a10","Ninety-eight",-.05),0,.4,0,.3,.9,.3); hits.append((tTIP+.03,1.4)); at(tTIP+.03,*FULL); at(AT["a13"]-.1,*INFO)
            elif N=="europe": at(a,*GAME); at(W("b3","only half",-.05),*HUSH)
            elif N=="america": at(a,*GAME); at(W("b4","Not enough",-.05),*HUSH)
            elif N=="africa": at(a,*FULL); t=W("b5","Africa wins"); rise.append((a+.5,t,.4)); hits.append((t,1.2)); at(t,*GAME)
            elif N=="map": at(a,*INFO); at(W("b7","eighty-nine",-.1),*GAME); t=W("b9","India still",-.05); hits.append((t,1.1)); at(t,*HUSH)
            elif N=="copyus": at(a,.3,.2,0,.8,.6,.5); at(AT["k2"]-.1,*GAME)
            elif N=="copymore": at(a,*FULL)
            elif N=="copyice": at(a,*GAME); rise.append((a+.8,Z_("k4"),.4)); at(AT["k5"]-.1,*HUSH)
            elif N=="old": at(a,.3,.2,0,.8,.6,.5); t=SIM["old"].spec[1][2]+.58; hits.append((t,1.3)); at(t,*HUSH); at(H0,*INFO); rise.append((H0+2,H1,.35)); hits.append((H1+.8,1.)); at(H1,*FULL)
            elif N=="kenya": at(a,.4,.4,0,.8,.7,.6); rise.append((W("c4","And Kenya",-.1),tKE+.25,.45)); hits.append((tKE+.25,1.3)); at(tKE+.25,*FULL); at(AT["c6"]-.1,*GAME)
            elif N=="all": at(a,*FULL); t=AT["d2"]-.1; at(t,*HUSH)
            elif N=="seven": at(a,*GAME); at(W("d4","And the seven",-.05),*HUSH)
            elif N=="swap": at(a,.9,.8,.6,1.,.3,.9); at(W("d5","Argh",-.05),*HUSH)
            elif N=="ways": at(a,*SOFT); t=W("d6","This many",-.05); rise.append((W("d6","And all",-.1),t,.4)); hits.append((t,1.2)); at(t,*INFO); at(AT["d7"]-.1,*HUSH); at(AT["d8"]-.2,*BOB_)
            elif N=="search": at(a,.0,.9,.9,.4,.5,.3); rise.append((a+.3,tFND,.5)); hits.append((tFND,1.4)); at(tFND,*FULL)
            elif N=="tie": at(a,*GAME); at(AT["d11"]-.1,*INFO); t=AT["d12"]-.1; at(t,*SOFT); rise.append((t+1.5,W("d13","Wait"),.35)); t=W("d13","Wait",-.03); hits.append((t,1.2)); at(t,*OFF); at(AT["d14"]-.05,*HUSH)
            elif N=="you": t=AT["d16"]+.27; rise.append((a-.9,t,.45)); hits.append((t,1.5)); at(a,0,0,0,.2,.8,0); at(t,0,.2,0,.5,1.,.5); drone+=[(t-.05,0.),(t,.5),(AT["d17"]+2.5,.3),(AT["d17"]+3.5,0.)]; at(W("d17","So you",-.05),*GAME)
            elif N=="teams": at(a,.7,.5,.3,.9,.6,.95)
            elif N=="last": at(a,*HUSH); t0=Z_("e2")+.02; rise.append((t0-.2,t0+1.,.5)); hits.append((t0+1.,1.3)); at(t0+1.,*OFF); at(AT["e4"]-.05,.6,.4,0.,.9,.5,.9); at(Z_("e4")+.67,0,0,0,0,.0,0)
            else: at(a,*INFO)
        for k in LY: z=sorted(lay[k],key=lambda q:q[0]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,BAR,dict(lay,rise=rise,drone=sorted(drone) or [(0,0)]),hits,key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g_=.060/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g_*2.6)/2.6+s.noises(n)
