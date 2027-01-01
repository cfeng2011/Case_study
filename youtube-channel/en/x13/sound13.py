"""x13, sound: every collision of the physics is heard (glass on glass, glass on steel, a ping at the bumpers), a note for everybody who gets out, a crunch for everybody who doesn't; whistle, bells and a crowd; music in 1.8-second bars that changes with every level"""
from scenes13c import *
import tune,ast
from scipy.signal import butter,sosfilt
BAR=words.BAR; SR_=48000; KEYS={"open":0,"bell":0,"drum":2,"belts":3,"scale":-2,"pin":4,"cups":0,"final":2,"again":-3,"luck":0}; KT_=sorted((TS[k],v) for k,v in KEYS.items())
def _take(f,names):
    f=open(os.path.join(H13,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt); ns["bandp"]=lambda x,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),x); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,slurp_,crunch_,burp_,boing_,squeak_=_take("x07/sound7.py",["res","slurp_","crunch_","burp_","boing_","squeak_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); ding_,gong_,crowd_,whistle_,creak_,thump_=_take("x12/sound12.py",["ding_","gong_","crowd_","whistle_","creak_","thump_"])
def key(t): return [v for a,v in KT_ if a<=t+.05][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/BAR)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
def click(r,kind,v):
    """one collision: 0 glass on glass, 1 glass on steel, 2 a pin or a bumper that kicks"""
    rg=np.random.default_rng(int(r*7)+v*100+kind*13); f=(3300.,1750.,980.)[kind]*(18/max(8.,r))**.5*(1+.06*rg.normal()); d=(.05,.07,.28)[kind]; t=np.arange(int(d*SR_))/SR_
    M=(((1,1.,.009),(1.52,.55,.006),(2.6,.3,.003)),((1,.9,.014),(2.13,.5,.009),(3.4,.25,.004)),((1,.8,.085),(2.02,.5,.05),(3.01,.35,.03),(5.4,.2,.01)))[kind]; x=sum(a*np.sin(math.tau*f*q*t+rg.uniform(0,6))*np.exp(-t/c) for q,a,c in M)+.30*rg.normal(size=len(t))*np.exp(-t/.0011); return (x*np.minimum(1,t/.0005)*np.minimum(1,(d-t)/.01)).astype(np.float32)
def heart_(): t=np.arange(int(.5*SR_))/SR_; return (sum(np.where(t>=a,np.sin(math.tau*np.cumsum(58*(1+1.3*np.exp(-np.maximum(0,t-a)/.03)))/SR_)*np.exp(-np.maximum(0,t-a)/.07)*g,0) for a,g in((0,1.),(.19,.7)))).astype(np.float32)
# which room is heard at which second: (track, clock, from, to, gain, side)
def clock2(t): return stopped(2,t,STOP[2])
PLAY=[(TR[1],lambda t:min(TGO-.1,.10+t),0.,st("rain")[1],2.2,0.)]+[(TR[n],(clock2 if n==2 else (lambda n:(lambda t:sec(n,t)))(n)),TS[SCN[n]],(st("final")[1] if n==7 else TE[SCN[n]]),g,0.) for n,g in((1,1.35),(2,.95),(3,1.25),(4,1.0),(5,.72),(6,.85),(7,1.2))]+[(TR[1],lambda t:sec(1,t,"x"),*st("split"),.55,-.75),(AGAIN[0],lambda t:sec(1,t,"x"),*st("split"),.55,.75)]
EAT_=sorted((float(DIE[i]),i) for i in range(195) if DIE[i]<1e8)
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); CR=[crunch_(.22+.05*j,np.random.default_rng(j)) for j in range(6)]; YE=[crowd_(2.4+.5*j,"yeah",34+6*j,j+1) for j in range(3)]; OH=crowd_(1.3,"ooh",30,7); AW=crowd_(1.5,"aww",30,9); TH=thump_(); SL=[slurp_(.34,400.+90*j,1900.,j) for j in range(4)]; WH=whistle_(.42)
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        def pick(k,ws,m=67): [(add(W(k,w,-.03),"wood",392.*2**(i/6),.55,i/1.5-.66),bells(W(k,w,-.03),(m+3*i,m+5+3*i),.22,.05)) for i,w in enumerate(ws)]
        # questions
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.30,.07)
        # every level: the name, the whistle
        for n,sc in SCN.items(): t=AT[{1:"a1",2:"b1",3:"c1",4:"d1",5:"e1",6:"f1",7:"g1"}[n]]-.38; thud(t,1.,44.); bells(t,(60,67,72,76),.30,.05); g0=GO[str(n)]; fx(g0-.02,WH,.055); thud(g0,1.1,42.); fx(g0,whoosh_(.5,500.,1500.,40+n),.09); bells(g0,(67,72,79),.26,.05)
        # the beginning
        th=W("o1","And one",-.05); fx(th,OH,.11); thud(th,1.2,38.); fx(th+.1,slurp_(1.1,300.,1700.,3),.20); t=W("o2","Seven",-.05); fx(t-.1,whoosh_(.6,300.,1500.,4),.10); [add(t+.30*j,"wood",294*2**(j/7),.42,0.) for j in range(7)]; t=W("o2","Only one",-.05); thud(t,1.,44.); bells(t,(72,76,79,84,88),.30,.06); t=AT["o3"]-.05; thud(t-.15,1.1,36.); fx(t-.15,TH,.9); fx(Z_("o3")+.05,burp_(84.,.35),.13); a=st("find")[0]; [add(a+.02+.0088*j,"tick",700+22*(j%50),.13,(j%9)/4.5-1) for j in range(0,49)]; bells(a,(67,72,79),.28,.06); t=W("o5","don't leave",-.05); thud(t,1.,42.); bells(t,(60,67),.3,.05); t=W("o5","At the end",-.05); bells(t,(67,72,76),.28,.06)
        # level 1
        t=W("a1","into one",-.05); [add(t+.05*i,"mar",note(t,60+2*i),.34,i/5-1) for i in range(11)]; t=W("a1","The fullest",-.05); thud(t,1.,40.); buzz(t,.5); pick("a2",("At the edge","or in")); [(add(W("a3",w,-.03),"wood",523.,.6,0.),add(W("a3",w,-.03),"tick",1500.,.5,0.)) for w in("Three","two","one")]
        t=W("a6","Thirty",-.05); bells(t,(72,79),.3,.1); t=AT["a7"]-.05; thud(t,1.1,40.); buzz(t,.55); fx(t+.05,OH,.11); run_(AT["a6"]-.1,AT["a7"]-AT["a6"],55,76,.15,30,"tick")
        # Bob eats: levels 1, 2 and 4
        for n,V in VAC.items():
            fx(V["in"]-.05,whoosh_(.6,1200.,300.,12),.11); thud(V["in"]+.35,1.1,36.); t0,t1=V["t0"],V["t1"]; fx(t0-.1,slurp_(t1-t0+.25,300.,2300.,n),.42); run_(t0,t1-t0,90,46,.20,24); [fx(t0+.45+.10*j,CR[(j*3+n)%6],.28,.3*(j%3-1)) for j in range(int((t1-t0+.5)/.10))]; fx(t1+.05,TH,1.0); fx(t1+.75,burp_(84.-6*n,.42),.20); fx(t0+.1,AW,.08); a=V["out"]; bells(a+.15,(67,64,60),.24,.09)
        # 1 way, 70 ways
        k="a11"; t1=W(k,"you have",-.1); [add(t1+.22*j,"wood",330*2**(j/10),.5,-.1*j) for j in range(8)]; add(t1+1.75,"bell",note(t1,60),.34,-.8); t2=W(k,"But there",-.05); d=Z_(k)-t2-.9; [add(t2+d*j/70,"mar",note(t2,54+34*j/70),.26,(j%9)/4.5-1) for j in range(70)]; bells(t2+d,(72,76,79,84),.32,.06)
        # everybody who gets out of the drum, off the belts
        for n,(m0,m1) in((2,(50,86)),(3,(52,84))):
            T=[film(n,te-TGO) for _,te in TR[n].passed()]; l=-9.
            for j,t in enumerate(T):
                if t-l>=.03: add(t,"mar",note(t,m0+(m1-m0)*j/max(1,len(T)-1)),.30,.25*(j%3-1)); l=t
        t=AT["b3"]-.05; bells(t,(67,72,76),.28,.06); t=W("b4","Fifty",-.05); bells(t,(64,71),.26,.07); t=AT["b6"]-.05; buzz(t,.45); t=STOP[2]; fx(t,TH,1.5); thud(t,1.3,34.); fx(t+.05,OH,.12); [add(AT["b6"]+.25*j,"tick",1500-500*(j%2),.34,0.) for j in range(int((STOP[2]-AT["b6"])/.25))]
        # level 3: the chase
        t=AT["c2"]-.05; fx(t,boing_(.4),.08,-.3); t=AT["c3"]-.05; thud(t,1.4,32.); fx(t,TH,1.4); fx(t+.1,AW,.10); [bells(W("c6",w,-.05),(67+3*j,74+3*j),.28,.06) for j,w in enumerate(("Austria","Uganda","Togo"))]; t=AT["c12"]-.05; bells(t,(60,72),.28,.18); t=AT["c13"]-.05; bells(t,(72,76,79),.30,.06); t=W("c13","And Russia",-.05); buzz(t,.55); t=st("beltseat")[0]; fx(t+.1,burp_(64.,.55),.22); bells(t+.35,(67,64,60),.24,.09)
        # level 4: a note for every marble on the scale, low left, high right
        t=W("d1","Left",-.05); add(t,"wood",330.,.55,-.7); add(W("d1","right",-.05),"wood",440.,.55,.7); t=W("d1","The heavier",-.05); buzz(t,.5); thud(t,.9,42.)
        for j,(te,z,i) in enumerate(ARR): t=film(4,te); add(t,"mar",note(t,(56 if z<0 else 68)+j*.18),.30,.6*z); add(t,"wood",(262. if z<0 else 349.),.22,.6*z)
        for j,S0 in enumerate((6.,10.,14.5,18.3,20.4)): fx(film(4,S0),creak_(.6,(120,110,100,92,86)[j],j+1),.13)
        for ft,i in FELL: fx(ft-.5,slurp_(.5,1500.,420.,5),.12,-.7); fx(ft+.1,CR[2],.25,-.6)
        t=AT["d4"]-.05; bells(t,(72,79),.28,.07); t=AT["d6"]-.05; fx(t,boing_(.6),.10,-.5); t=W("d6","Neutral",-.05); bells(t,(64,60),.30,.16); [add(W("d7","Right",-.05,j),"wood",392*2**(j/6),.55,.5) for j in range(3)]; t=AT["d8"]-.05; thud(t,1.1,38.); fx(t+.05,OH,.12)
        # level 5
        t=AT["e2"]-.05; fx(t,OH,.10); thud(t,1.,36.); t=AT["e5"]-.05; buzz(t,.5); fx(t+.05,AW,.10); [(bells(AT[k]-.05,(72-2*j,76-2*j),.28,.07),buzz(AT[k]-.05,.35)) for j,k in enumerate(("e6","e7","e8"))]; t=st("sixteen")[0]; fx(t-.05,TH,1.4); thud(t-.05,1.2,36.); fx(t+.3,WH,.05); fx(t+.35,YE[0],.09); [bells(W("e9",w,-.05),(67+2*j,72+2*j),.24,.05) for j,w in enumerate(("USA","Japan","rkiye","Colombia","South","Nauru"))]; fx(Z_("e10")+.02,burp_(70.,.45),.15)
        # level 6
        t=W("f1","Ten cups",-.05); [add(t+.06*i,"mar",note(t,64+2*i),.34,i/4.5-1) for i in range(10)]
        for te,i,q in SEAT: t=film(6,te); thud(t,.7,58.); bells(t,(72,76,79,84),.34,.05)
        t=AT["f6"]-.05; fx(t,boing_(.45),.08,-.3); t=AT["f7"]-.05; fx(t-.3,burp_(66.,.5),.16); thud(t,1.1,34.); t=st("cupseat")[0]; fx(t+.1,YE[0],.10); bells(t+.1,(60,67,72,76,79),.32,.06); [add(W("f8","And four",-.05)+.08*j,"wood",294.,.34,0.) for j in range(4)]
        # the final
        t=W("g1","and Bob",-.05); fx(t,whoosh_(.5,900.,260.,13),.12); thud(t+.25,1.1,34.); t=W("g1","Only the",-.05); bells(t,(64,71),.28,.08)
        for k in("g3","g4","g5"): t=AT[k]-.05; bells(t,(67,72,76),.30,.06); thud(t,.7,50.)
        t=AT["g5"]; fx(t,YE[0],.09); t=AT["g7"]-.1; fx(t,slurp_(.7,260.,900.,6),.16); thud(t,1.,32.); t=AT["g8"]-.05; buzz(t,.55); fx(t,AW,.10); t=AT["g11"]-.05; thud(t,1.1,40.); bells(t,(72,76,79,84),.34,.05); fx(t+.05,OH,.14); a,b=film(7,27.5),film(7,28.35); [fx(a+.55*j,heart_(),.95) for j in range(int((b-a)/.55)+1)]; t=AT["g12"]-.05; bells(t,(76,79),.3,.07)
        # the winner, the door
        t=AT["h1"]-.15; fx(t,TH,1.3); thud(t,1.3,38.); bells(t,(60,64,67,72,76,79,84,88),.44,.05); fx(t+.05,YE[2],.19); fx(t+1.2,YE[1],.12); fx(t+.25,boing_(.5),.10); [fx(t+1.12+.60*j,boing_(.3),.05,.1) for j in range(4)]; t=W("h1","One out",-.05); bells(t,(72,79),.28,.07)
        t=AT["h2"]-.05; thud(t,1.1,34.); t=W("h2","He ate",-.05); fx(t,whoosh_(.5,250.,800.,15),.12); fx(t+.3,burp_(56.,.7),.20); t=W("h2","Now he",-.05); [(fx(t+.52*j,creak_(.45,85.+8*j,20+j),.20),thud(t+.52*j,1.,44.)) for j in range(4)]; [add(t+.05*j+.2,"clack",1500+170*(j%5),.34,(-.6,.6)[j%2]) for j in range(10)]; fx(W("h3","massive",-.1),TH,1.2); thud(W("h3","massive",-.1),1.3,30.)
        # the same race again
        t=AT["i1"]-.05; bells(t,(67,72,76,79),.30,.06); fx(t+.1,YE[0],.07); t=AT["i2"]-.05; buzz(t,.35); t=W("i2","All the",-.05); [add(t+.07*j,"wood",330*2**(j/8),.42,j/2-1) for j in range(5)]; [add(t+.75+.1*j,"bell",note(t,72+2*j),.24,j/2-1) for j in range(5)]; t=AT["i3"]-.05; fx(t,whoosh_(.6,1400.,350.,16),.10); t=W("i3","I only",-.05); add(t+.35,"bell",note(t,84),.3,-.4); fx(t+.35,whoosh_(.5,600.,1800.,17),.07,.4); t=W("i3","by less",-.05); add(t,"tick",2200.,.5,.5); add(t+.1,"bell",note(t,91),.22,.5)
        g=GO["x"]; fx(g,WH,.05); thud(g,1.,44.); t=W("i4","goes left",-.05); bells(t,(64,71),.28,.08); t=W("i4","It bumps",-.05); add(t,"clack",1700.,.6,0.); t=W("i4","everything",-.05); thud(t,1.,38.)
        t=AT["i5"]+.35; buzz(t,.5); t=W("i5","And Burundi",-.05); bells(t,(60,64,67,72,76,79),.34,.05); fx(t,YE[1],.12); t=AT["i6"]-.05; thud(t,1.2,34.); fx(t,gong_(),.17); [add(t+.25+.018*j,"tick",800+25*j,.22,(j%10)/5-1) for j in range(30)]
        # ten thousand races
        t=W("j1","One hundred",-.05); bells(t,(67,72),.26,.06); t=W("j1","one hundred",-.05); bells(t,(71,76),.26,.06); pick("j1",("A: none","B: about","Or C")); t=AT["j2"]-.05; bells(t,(60,64,67,72,76,79),.36,.05); fx(t,AW,.09); a=st("first195")[0]; [add(a+.3+.011*j,"mar",note(a,52+30*(j%60)/60),.20,(j%11)/5.5-1) for j in range(110)]; t=AT["j3"]-.05; bells(t,(76,81,84),.30,.06); fx(t+.1,boing_(.4),.06,-.3); t=AT["j4"]-.05; thud(t,.9,44.)
        a,_=st("tenk"); b=W("k1","Now everybody",.1); n=int((b-a)/.05); [add(a+.15+.05*j,"clack",700*2**(1.8*j/n),.26,(j%5)/2.5-1) for j in range(n)]; thud(b,1.1,38.); bells(b,(60,64,67,72,76,79,84),.38,.05); fx(b+.1,YE[1],.12); t=W("k1","About",-.05); bells(t,(72,79),.26,.07)
        a,_=st("curve"); [add(a+.5+.014*j,"mar",note(a,50+34*(j%80)/80),.17,(j%13)/6.5-1) for j in range(190)]; t=W("k2","it's the bell",-.05); bells(t,(60,67,72,76,79),.32,.10); fx(t,ding_(1),.10); t=AT["k3"]-.05; bells(t,(60,64,67,72,76,79,84),.38,.05); fx(t+.1,YE[1],.12); t=AT["k4"]-.05; fx(t,boing_(.35),.05,-.3); t=W("k5","After",-.05); bells(t,(67,74),.28,.07); t=W("k5","And in",-.05); buzz(t,.35); t=W("k5","came in",-.05); buzz(t,.55); fx(t,AW,.08); t=AT["k6"]-.3; fx(t,whoosh_(.5,1200.,300.,18),.09,.4); thud(t+.3,1.,36.); t=W("k7","That's",-.05); bells(t,(64,71,76),.30,.06)
        a,b=st("table"); [[add(a+(b-a)/3*p+.006*j,"tick",800+14*j,.13,(j%17)/8.5-1) for j in range(0,65,2)] for p in range(3)]; [bells(a+(b-a)/3*p,(67+2*p,72+2*p,79+2*p),.28,.06) for p in range(3)]; q=Z_("l1")+.6; [add(q+.5*j,"tick",1000.,.20,0.) for j in range(int((b-q-.3)/.5))]
        a,_=st("last"); [add(a+.35+.06*j,"clack",1900+90*(j%4),.24,-.3) for j in range(13)]; [add(a+1.2+.22*j,"bell",note(a,72+2*j),.24,j/2-1) for j in range(5)]; t=AT["l3"]-.05; [bells(t+.25+.28*j,(64+3*j,71+3*j),.28,.06) for j in range(3)]; t=AT["l4"]-.05; thud(t,1.2,34.); fx(t,TH,1.); fx(Z_("l4")+.02,burp_(78.,.4),.13); t=W("l5","Subscribe",-.05); thud(t,1.,46.); bells(t,(60,67,72,76,79,84),.36,.06); bells(W("l5","We need",-.05),(72,76,79),.28,.07)
        # a bite for everybody Bob catches on the way
        for te,i in EAT_:
            n=next((n for n in(3,5,6,7) if TS[SCN[n]]<=te<TE[SCN[n]]),None)
            if n: big_=n!=3 or i in LOUD; fx(te-.10,SL[i%4],.20 if big_ else .10); fx(te+.02,CR[i%6],.34 if big_ else .17); n!=3 and thud(te,.7,52.)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(TS[SCN[n]]-.20,"whoosh") for n in SCN]+[(st(k)[0]-.1,"whoosh") for k in("win","same","split","chaos","quizl","first195","tenk","curve","table","last")]; return super().track(out)
    def clinks(s,n):
        """what the physics hits"""
        x=np.zeros((n+SR_,2),np.float32); C={}
        for tr,clk,a,b,G,side in PLAY:
            tt=np.arange(a,b,1/120.); S_=np.array([clk(float(t)) for t in tt]); S_=np.maximum.accumulate(S_)+np.arange(len(tt))*1e-9; H=np.asarray(tr.ht); H=H[(H[:,0]>S_[0])&(H[:,0]<S_[-1]-.02)]; T=np.interp(H[:,0],S_,tt); D_=np.histogram(T,np.arange(a,b+.1,.1))[0]; r=float(tr.r[0]); O=np.argsort(T)
            for j in O:
                t,v,kd=float(T[j]),abs(float(H[j,3])),int(H[j,4]); pin_=kd==2 and r<20; kd=1 if pin_ else kd; c=C.setdefault((round(r),kd,int(j)%4),None)
                if c is None: c=C[(round(r),kd,int(j)%4)]=click(r,kd,int(j)%4)
                q=max(1.,float(D_[min(len(D_)-1,int((t-a)/.1))])); g=.34*G*min(1.3,v/900.)**.9/q**.40*(1.35 if kd==2 else 1.); i=int(t*SR_); p=side if side else max(-.7,min(.7,(float(H[j,1])-660)/660*.7)); e=min(len(c),len(x)-i)
                if e>0: x[i:i+e,0]+=c[:e]*g*math.sqrt((1-p)/2); x[i:i+e,1]+=c[:e]*g*math.sqrt((1+p)/2)
        return x[:n]
    def noises(s,n):
        x=np.zeros((n+4*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.55; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.55
        return x[:n]+s.clinks(n)
    def bed(s,n):
        LY=("kick","hat","fast","bass","pad","pluck"); lay={k:[] for k in LY}; hits=[]; rise=[]; drone=[]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        GAME=(1.,.8,.55,1.,.45,.85); INFO=(.6,.4,.15,.85,.6,.85); SOFT=(.3,.25,0.,.7,.7,.7); FULL=(1.,.95,.95,1.,.45,1.); HUSH=(0,.1,0,.3,.9,.25); OFF=(0,0,0,.25,.7,.1); BOB_=(.35,.2,0,.8,.5,.7); at(0.,*GAME); Gx=GO
        for N,sc,a,b in STG:
            if N=="rain": th=W("o1","And one",-.05); hits.append((th,1.2)); at(th,*BOB_)
            elif N=="tower": at(a,*FULL); t=W("o2","Only one",-.05); rise.append((a,t,.35)); hits.append((t,1.))
            elif N=="boss": at(a,*HUSH); hits.append((a+.05,1.1))
            elif N=="find": at(a,*INFO); t=W("o5","don't leave",-.05); hits.append((t,1.)); at(t,*GAME)
            elif N=="bell": at(a,*INFO); q0,q1=ask(sc); at(q0,0.,0.,0.,.25,.5,.45); at(q1,0,.5,.3,.4,.6,.3); rise.append((q1,Gx["1"],.4)); hits.append((Gx["1"],1.3)); at(Gx["1"],*GAME); at(AT["a6"]-.1,*FULL); t=AT["a7"]-.05; rise.append((AT["a6"],t,.4)); hits.append((t,1.2)); at(t,*INFO)
            elif N in("belleat","drumeat","scaleeat"): at(a,*HUSH); V=VAC[{"belleat":1,"drumeat":2,"scaleeat":4}[N]]; rise.append((V["t0"]-.2,V["t1"],.45)); hits.append((V["t1"],1.3)); at(V["t1"],*BOB_)
            elif N=="ways": at(a,*SOFT); t=W("a11","But there",-.05); at(t,*GAME)
            elif N=="drum": at(a,*INFO); g=Gx["2"]; rise.append((g-1.2,g,.35)); hits.append((g,1.3)); at(g,*FULL); t=AT["b6"]-.1; rise.append((t,STOP[2],.5)); hits.append((STOP[2],1.4)); at(STOP[2],*OFF)
            elif N=="belts": at(a,*INFO); at(AT["c2"]-.05,*HUSH); t=AT["c3"]-.05; hits.append((t,1.4)); at(t,*OFF); g=Gx["3"]; drone+=[(t-.05,0.),(t,.5),(g-.1,.5),(g,0.)]; hits.append((g,1.2)); at(g,*FULL); t=film(3,14.); rise.append((t-2.,t,.4)); hits.append((t,1.2)); t=film(3,28.4); rise.append((t-2.5,t,.45)); hits.append((t,1.2))
            elif N=="beltseat": at(a,*BOB_)
            elif N=="scale": at(a,*INFO); g=Gx["4"]; rise.append((g-1.,g,.35)); hits.append((g,1.2)); at(g,*GAME); at(AT["d3b"]-.1,*INFO); at(AT["d4"]-.1,*GAME); at(AT["d6"]-.15,*HUSH); t=AT["d7"]-.1; at(t,0,.9,.9,.5,.5,.3); rise.append((t,AT["d8"],.5)); hits.append((AT["d8"]-.05,1.3))
            elif N=="pin": at(a,*INFO); at(AT["e2"]-.1,*HUSH); g=Gx["5"]; rise.append((g-1.,g,.35)); hits.append((g,1.3)); at(g,*FULL); t=AT["e6"]-.1; rise.append((t,st("sixteen")[0],.45)); hits.append((st("sixteen")[0],1.3))
            elif N=="sixteen": at(a,*INFO); at(AT["e10"]-.1,*BOB_)
            elif N=="cups": at(a,*SOFT); g=Gx["6"]; rise.append((g-1.,g,.35)); hits.append((g,1.)); at(g,0,.5,.0,.6,.8,.9); at(AT["f6"]-.1,*OFF); hits.append((AT["f7"]-.05,1.1))
            elif N=="cupseat": at(a,*GAME)
            elif N=="final": at(a,*INFO); t=W("g1","and Bob",-.05); hits.append((t+.25,1.2)); g=Gx["7"]; rise.append((g-1.2,g,.45)); hits.append((g,1.4)); at(g,*FULL); t=AT["g8"]-.1; hits.append((t,1.2)); t=AT["g10"]-.1; rise.append((t,AT["g11"]-.05,.4)); hits.append((AT["g11"]-.05,1.3)); t=film(7,27.5); at(t,*OFF); rise.append((t,AT["h1"]-.15,.5))
            elif N=="win": t=AT["h1"]-.15; hits.append((t,1.5)); at(t,*FULL); at(AT["h2"]-.1,*BOB_); at(AT["h3"]-.1,*OFF); hits.append((W("h3","massive",-.1),1.2))
            elif N=="same": at(a,*INFO); at(AT["i2"]-.1,*SOFT); at(AT["i3"]-.1,*HUSH)
            elif N=="split": at(a,*HUSH); g=Gx["x"]; hits.append((g,1.)); at(g,0,.5,0,.5,.8,.6); t=W("i4","And a few",-.1); rise.append((t,t+1.6,.4)); at(t+.8,*FULL)
            elif N=="chaos": at(a,*INFO); t=AT["i6"]-.05; hits.append((t,1.2)); at(t,*SOFT)
            elif N=="quizl": q0,q1=ask(sc); at(a,*INFO); at(q0,0.,0.,0.,.25,.5,.45); at(q1,*INFO)
            elif N=="first195": at(a,*GAME); at(AT["j4"]-.1,*HUSH)
            elif N=="tenk": t=W("k1","Now everybody",.1); at(a,0,.9,.9,.4,.5,.3); rise.append((a+.2,t,.5)); hits.append((t,1.4)); at(t,*FULL)
            elif N=="curve": at(a,*INFO); t=AT["k3"]-.05; hits.append((t,1.1)); at(t,*GAME); at(W("k5","Is it",-.1),*INFO); at(AT["k6"]-.3,*BOB_)
            elif N=="table": at(a,.7,.5,.3,.9,.6,.95)
            elif N=="last": at(a,*GAME); at(AT["l4"]-.1,*HUSH); hits.append((AT["l4"]-.05,1.2)); at(W("l5","Subscribe",-.05),.6,.4,0.,.9,.5,.9); at(Z_("l5")+1.1,0,0,0,0,.0,0)
        for k in LY: z=sorted(lay[k],key=lambda q:q[0]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,BAR,dict(lay,rise=rise,drone=sorted(drone) or [(0,0)]),hits,key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g_=.060/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g_*2.6)/2.6+s.noises(n)
