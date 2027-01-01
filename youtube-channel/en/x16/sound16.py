"""x16, sound: the coin is flicked, sings while it turns and lands on the beat; the crowd shuffles from one half to the other, one half cheers, the other half is swallowed (the smaller the portion, the smaller the gulp); marimba notes for every country that is out; the band of the quiz show (quiz16.py) stops when the coin flies"""
from scenes16c import *
import ast,quiz16 as QZ
from scipy.signal import butter,sosfilt
BAR=words.BAR; SR_=48000; assert abs(BAR-QZ.BAR)<1e-9 and abs(BEAT-QZ.B)<1e-9
def _take(f,names,more={}):
    f=open(os.path.join(H16,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt,**more); ns["bandp"]=lambda x,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),x); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,boing_,squeak_,burp_,slurp_=_take("x07/sound7.py",["res","boing_","squeak_","burp_","slurp_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); crowd_,thump_=_take("x12/sound12.py",["crowd_","thump_"]); crunch_,=_take("x07/sound7.py",["crunch_"],dict(res=res)); tt_,stamp_,clink_=_take("x14/sound14.py",["tt_","stamp_","clink_"],dict(res=res))
KEY16=((0.,0),(SB,2),(SC_,3),(st("win")[0]-.05,5),(TS["end"],0))
def key(t): return [v for a,v in KEY16 if a<=t+.05][-1]
TN=((TS["last"],st("win")[0]-.05),)
def mode(t): return "tense" if any(a<=t+.01<b for a,b in TN) else "show"
def note(t,m): return QZ.note(t,m,mode,key)
def flick_():
    """a thumb and a coin"""
    u=tt_(1.1); y=sum(np.sin(math.tau*f*u+p)*a*np.exp(-u/d) for f,a,d,p in((4870,.9,.34,0),(7310,.55,.20,1),(9230,.35,.14,2),(11900,.2,.08,3),(2440,.35,.10,0))); y+=sosfilt(butter(2,(1500/24000,7000/24000),"band",output="sos"),np.random.default_rng(1).normal(size=len(u)))*np.exp(-u/.004)*1.2; return (y*.5).astype(np.float32)
def spin_(d,turns):
    """it sings while it turns"""
    u=tt_(d); w=np.abs(np.cos(math.pi*(2*turns)*u/d/1.))**3; f=4870*(1+.006*np.sin(math.tau*3*u)); p=math.tau*np.cumsum(f)/SR_; n=sosfilt(butter(2,(900/24000,3800/24000),"band",output="sos"),np.random.default_rng(2).normal(size=len(u))); return ((np.sin(p)*.5+np.sin(1.5*p)*.25+.55*n)*w*np.sin(np.pi*np.minimum(1,u/d))**.6*.5).astype(np.float32)
def land_():
    """it falls on the table and rattles"""
    y=np.zeros(int(.9*SR_),np.float32)
    for t,g,f in((0,1.,3300),(.11,.42,3600),(.185,.25,3850),(.235,.16,4050),(.268,.10,4200)):
        u=tt_(.5); z=(np.sin(math.tau*f*u)*np.exp(-u/.10)+.6*np.sin(math.tau*f*1.62*u)*np.exp(-u/.07)+.4*np.sin(math.tau*f*2.41*u)*np.exp(-u/.04))*.5+np.sin(math.tau*(210*u+8*np.exp(-u/.02)))*np.exp(-u/.03)*.9; i=int(t*SR_); m=min(len(z),len(y)-i); y[i:i+m]+=(z[:m]*g).astype(np.float32)
    return y
def steps_(d=.55,n=90,seed=1):
    """many feet"""
    rg=np.random.default_rng(seed); L=int((d+.1)*SR_); y=np.zeros(L,np.float32)
    for t in np.sort(rg.uniform(0,d,n)): u=tt_(.05); z=sosfilt(butter(2,(rg.uniform(300,900)/24000,rg.uniform(1800,4200)/24000),"band",output="sos"),rg.normal(size=len(u)))*np.exp(-u/.007); i=int(t*SR_); m=min(len(z),L-i); y[i:i+m]+=(z[:m]*rg.uniform(.3,1)).astype(np.float32)
    return y*np.sin(np.pi*np.arange(L)/L)**.4
def storm_(d=1.05,s=1.):
    """a great many flags fly into a mouth"""
    u=tt_(d); n=np.random.default_rng(6).normal(size=len(u)); v=u/d; a=res(n,320+1500*v**1.6,2.2); b=sosfilt(butter(2,(2200/24000,7500/24000),"band",output="sos"),np.random.default_rng(7).normal(size=len(u)))*(.5+.5*np.sin(math.tau*(17*u+9*u*u))); y=a/max(1e-6,np.abs(a).max())*.9+b*.10*s; return (y*np.sin(np.pi*np.minimum(1,v))**.8*(.35+.65*v)).astype(np.float32)
def gulp_(s=1.):
    """he swallows: s = size of the portion"""
    d=.20+.22*s; u=tt_(d); f=(330-190*s)*(1+1.1*np.exp(-((u-d*.55)/(.05+.03*s))**2)); p=math.tau*np.cumsum(f)/SR_; return ((np.sin(p)+.35*np.sin(2*p))*np.sin(np.pi*u/d)**.8*(.45+.55*s)).astype(np.float32)
def jet_(d=2.4): u=tt_(d); n=np.random.default_rng(8).normal(size=len(u)); v=u/d; y=res(n,500+900*np.sin(np.pi*v),1.2); return (y/np.abs(y).max()*np.sin(np.pi*v)**1.3).astype(np.float32)
def school_(d=1.1): u=tt_(d); y=sum(np.sin(math.tau*f*u)*a for f,a in((1870,1.),(2810,.7),(4420,.45),(5650,.3)))*(.55+.45*np.sign(np.sin(math.tau*19*u))); return (y*np.minimum(1,u/.01)*np.minimum(1,(d-u)/.25).clip(0)*.35).astype(np.float32)
class Sound:
    VG={k:1.28 if k in("f1","f3","f4","f5","f7","f9","f10","f11","f14","f15","f18","f19","f23","f28","f29","f30","f33","f37") else 1.55 for k in AT if k.startswith("f")}      # the calls are a little louder
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); OH=crowd_(1.3,"ooh",30,7); AW=crowd_(1.7,"aww",30,9); YE=[crowd_(2.4+.5*j,"yeah",34+6*j,j+1) for j in range(3)]; TH=thump_(); ST_=stamp_(); FK,LD=flick_(),land_(); CL=[clink_(3500+420*j,j) for j in range(5)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        pops=lambda k,ws,m=67,g=.26: [(add(W(k,w,-.05),"wood",392.*2**(i/7),.42,(i%3-1)*.4),bells(W(k,w,-.03),(m+2*i,m+5+2*i),g,.05)) for i,w in enumerate(ws)]
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.30,.07)
        # every round: feet, the coin, one half cheers, the other half is swallowed
        for r,(sp,up,ld) in FL.items():
            n0,n1=int(TOT[r-1]),int(TOT[r]); lost=n0-n1; X=s.CR["A" if r<=10 else "B" if r<=20 else "C"]; nf=len(X.P[r]["ids"]); z=min(1.,math.log10(max(1,lost))/9.6); wl=.5 if COIN[r]=="H" else -.5      # the losers stand on this side
            r>1 and fx(sp,steps_(.52,max(4,min(110,nf)),r),.10+.10*min(1.,nf/200)); fx(up,FK,.16); N=max(2,round((ld-up)*2.2)); fx(up+.06,spin_(ld-up-.06,N),.055); fx(ld,LD,.30); fx(ld-.01,TH,.28)
            v=max(2,min(34,n1 if r>20 else 34)); k=min(.16,.05+.11*min(1.,nf/60)); n1>0 and fx(ld+.46,crowd_(1.25,"yeah",v,40+r),k,-wl); lost and fx(ld+.50,crowd_(.95,"aww" if r%2 else "ooh",max(2,min(30,lost if r>20 else 30)),60+r),k*.75,wl)
            if lost and r<37:
                fx(ld+B0-.05,storm_(B1-B0+.10,min(1.,nf/400)),.05+.15*min(1.,nf/300),wl*.5); ids=X.P[r]["ids"]; q=ids[X.d[ids]==r]; A=np.sort(ld+B1-.52*(1-X.P[r]["rk"][q])); m=len(A); A=A if m<=26 else A[np.linspace(0,m-1,26).astype(int)]; [add(float(t_)-.03,"wood" if m<=26 else "tick",(520 if m<=26 else 900)*2**(-j/len(A)*.9),.26 if m<=26 else .16,wl*.3) for j,t_ in enumerate(A)]; fx(ld+B1-.02,gulp_(z),.20+.16*z); fx(ld+B1+.02,crunch_(.6+.4*z),.12+.16*z); thud(ld+B1,.45+.75*z,58-18*z)
        t=FL[37][2]; fx(t+B0-.05,storm_(.95,.3),.10,-.3); fx(t+B1-.02,gulp_(1.),.42); fx(t+B1+.02,crunch_(1.),.26); thud(t+B1,1.2,40.)
        # boards: one note for every country that is out, always lower
        for a,b,f,side,kw in s.BD:
            if f is b_out: L=OUTR[kw["r"]]; n=len(L); d=min(.06,.7/max(1,n)); [(add(a+.10+j*d,"mar",note(a,84-26*j/max(1,n-1)),.26,(j%5)/2.5-1),n<8 and fx(a+.12+j*d,ST_,.16)) for j in range(n)]; thud(a,.5,52.)
        # the beginning
        bells(W("o1","Heads",-.05),(72,),.3); bells(W("o1","tails",-.05),(79,),.3); [thud(t,.7,48.) for t in(W("o1","Heads",-.05),W("o1","tails",-.05))]; t=W("o3","Then this",-.05); fx(t,ST_,.5); thud(t,1.1,40.); fx(t+.05,OH,.09); t=AT["o4"]-.05; bells(t,(64,71),.24,.06)
        for j,w in enumerate(("Everybody","If you","And we go")): t=W("o5",w,-.06); fx(t-.1,whoosh_(.35,500.,1800.,3+j),.10); thud(t+.03,.8,52.); bells(t+.05,(64+3*j,71+3*j),.28,.06)
        fx(W("o5","get eaten",-.02),gulp_(.8),.25); fx(W("o5","get eaten",.15),crunch_(.8),.18); fx(W("o5","one person",-.05),YE[0],.06); pops("o6",("A: thirty","B: one","Or C"),67); a=st("wall")[0]; [add(a+.05+.0034*j,"tick",800+900*((j*37)%195)/195,.11,(j%15)/7.5-1) for j in range(0,195,3)]; t=W("o8","Which of",-.05); bells(t,(67,72,79),.28,.07); [add(Z_("o8")+.1+.5*j,"tick",1100.,.26,0.) for j in range(5)]
        # act 1
        bells(AT["a1"]-.03,(67,74),.24,.07); t=W("a2","the year",-.10); thud(t,.8,50.); [add(t+.05+.055*j,"clack",620.,.24,.3) for j in range(6)]; bells(t+.35,(69,76),.24,.07); t=W("a4","Like",-.1); fx(t,whoosh_(.3,400.,1500.,7),.10,-.4); [fx(t+.24+q*.5,QZ.horn_(m,d,False,j),.16,-.3) for j,(q,m,d) in enumerate(((0,65,.14),(.333,65,.12),(.667,65,.12),(1,70,.5)))]; fx(t+.24,QZ.snare_(0),.16,-.3)
        t=AT["a5"]; [add(t+.10+.05*j,"wood",300+40*j,.34,-.4) for j in range(3)]; fx(AT["a6"]-.1,YE[0],.05,-.5); t=W("a7","A coin",-.1); fx(t,boing_(.45),.09,.4); bells(t+.35,(74,70),.22,.14); t=AT["a9"]-.05; fx(t,AW,.07); t=W("a10","one in",-.05); bells(t,(67,72,76,79),.34,.05); thud(t,1.,42.); t=W("a12","one million",-.05); thud(t,1.1,38.); fx(t,ST_,.35); t=AT["a13"]-.1; buzz(t,.35)
        # the last flags burst
        for a in(SB,SC_): t=a+.02; [add(t+.03*j,"wood",300+22*j,.22,(j%2)-.5) for j in range(14)]; fx(t+.42,ST_,.45); thud(t+.42,1.3,38.); fx(t+.42,whoosh_(1.0,2600.,420.,9),.22); [add(t+.44+.022*j,"bell",note(t+.5,96-(j*5)%24),.10,(j%7)/3.5-1) for j in range(34)]; fx(t+1.0,steps_(.5,110,77),.16)
        # act 2
        t=W("b2","Less",-.05); thud(t,1.,40.); bells(t,(60,67,72),.28,.06); 
        for k,n in(("b4",4),("b5",5),("b7",6),("b9",8)): t=AT[k]; [add(t+.10+.05*j,"wood",330*2**(j/12),.30,(j%2)*.6-.3) for j in range(n)]; bells(t+.16+.05*n,(72,79),.26,.08)
        t=W("b6","fits",-.12); fx(t,YE[2],.16,.3); thud(t,.9,46.); bells(W("b6","one stadium",-.05),(69,76,81),.26,.06); fx(W("b9","cracked",-.05),YE[0],.05,-.5); a=st("wall2")[0]; [add(a+.05+.0026*j,"tick",800+900*((j*37)%195)/195,.10,(j%15)/7.5-1) for j in range(0,195,3)]; [add(a+1.2+.0048*j,"mar",note(a+1.2,60+(j*7)%29),.13,(j%15)/7.5-1) for j in range(0,195,4)]
        # act 3: Gut is eaten and comes back
        t=W("c2","genius",-.05); fx(t,YE[0],.05,-.5); bells(t,(72,76,79,84),.28,.05); t=AT["c4"]-.05; buzz(t,.45); fx(GE0-.05,whoosh_(.85,350.,2100.,11),.24,-.3); fx(GE0+.05,squeak_(.55,700.),.08,-.4); fx(GE1-.03,gulp_(1.),.44); fx(GE1+.05,crunch_(1.),.30); thud(GE1,1.3,38.); [fx(GE1+.35+.24*j,crunch_(.7,np.random.default_rng(j)),.14) for j in range(3)]
        t=AT["c6"]-.05; [add(t+.10+.04*j,"wood",330.,.20,(j%2)*.6-.3) for j in range(11)]; fx(t+.28,ST_,.4); buzz(t+.28,.4); bells(W("c6","Flip a",-.05),(67,72),.26,.07); t=W("c7","Twenty-two",-.05); thud(t,1.1,40.); fx(t,OH,.07); t=GB0; fx(W("c8","Excuse",-.55),burp_(92.,.5),.34); fx(t-.12,burp_(70.,.75),.50); fx(t+.02,boing_(.5),.10); fx(t+.08,whoosh_(.5,1800.,420.,12),.20,-.2); fx(GB1-.02,TH,1.0,-.5); bells(GB1+.05,(67,72,76),.30,.06); fx(GB1+.1,YE[0],.07,-.4)
        t=W("c10","fits",-.35); fx(t,jet_(2.4),.16,.3); bells(W("c10","one jumbo",-.05),(69,76,81),.26,.06); fx(W("c10","But South",-.05),AW,.04); t=W("c11","But one",-.05); bells(t,(72,76,79,84),.34,.06); fx(t+.1,YE[1],.10,.3); fx(AT["c12"]-.05,YE[0],.05,-.4); t=W("c13","one hundred",-.05); thud(t,1.2,38.); bells(t,(60,64,67,72,76),.34,.05); fx(AT["c14"]-.05,YE[0],.07,.3)
        t=AT["c15"]-.05; fx(t,AW,.14); buzz(t,.4); t=AT["c16"]-.05; [add(t+.10+.055*j,"mar",note(t,60+j),.26,(j%9)/4.5-1) for j in range(26)]; t=W("c16","one in",-.05); thud(t,1.1,40.); bells(t,(67,72,76,79,84),.34,.05); fx(t,OH,.06); t=W("c17","One",-.1); fx(t,school_(1.1),.09,-.3); [add(t+.13+.03*j,"wood",280+20*j,.22,(j%5)/2.5-1) for j in range(10)]
        # the last thirteen, the duel
        a=st("nine")[0]; [(add(a+.05+.045*j,"mar",note(a,60+2*j),.30,j/6-1),thud(a+.05+.045*j,.25,70.)) for j in range(13)]; t=W("d1","Now pick",-.05); bells(t,(67,74),.28,.07); t=W("d1","Who will",-.05); thud(t,1.,42.); bells(t,(65,69,74,77),.30,.06); fx(AT["d2"]-.1,YE[0],.06,-.3)
        for w,m in(("India",62),("Indonesia",65)): t=W("d4",w,-.05); thud(t,1.1,42.); bells(t,(m,m+7),.30,.05)
        t=AT["d5"]-.05; bells(t,(72,76,79),.34,.06); fx(t,YE[1],.10,-.3); t=AT["d6"]-.1; fx(t,CL[1],.35,.4); fx(t+.12,CL[3],.3,.4); fx(Z_("d6"),crowd_(.9,"ooh",6,3),.05)
        sp,up,ld=FL[33]; q=up
        while q<ld-.3: u=(q-up)/(ld-up); thud(q,.9+.5*u,40.); fx(q,TH,.8+.5*u); thud(q+.26,.6+.4*u,46.); fx(q+.26,TH,.5+.3*u); q+=1.
        # the winner
        t=st("win")[0]; fx(t,YE[2],.26); fx(t+.9,YE[1],.18); fx(t+2.,YE[0],.10); [fx(t+.05+.16*j,ST_,.16,(-.6,.6,-.2,.3)[j%4]) for j in range(6)]; bells(t+.05,(60,64,67,72,76,79,84,88),.40,.05)
        t=st("half")[0]; bells(t+.05,(60,64,67,72,76,79),.34,.05); e=W("d8","Because",-.1); z=W("d8","only one",-.05); [add(e+(z-e)*(1-(1-r/33)**1.25),"mar",note(e,91-1.25*r),.26,(r%5)/2.5-1) for r in range(33)]; thud(z,1.3,36.); fx(z,ST_,.45); bells(z,(67,72,79),.38,.06)
        # the genius
        t=W("e1","What a",-.05); fx(t,YE[0],.07,-.4); t=W("e2","one of",-.1); fx(t,whoosh_(.4,500.,1900.,14),.10,-.3); bells(t+.3,(72,76,79,84),.32,.05); [bells(AT[k]-.03,(67+2*j,74+2*j,79+2*j),.28,.05) for j,k in enumerate(("e4","e5"))]; t=W("e6","lottery",-.1); [add(t+.08*j,"mar",note(t,67+3*j),.30,(j%3)-1.) for j in range(6)]; t=W("e7","fifty",-.06); thud(t,1.,42.); [add(t+.16+.13*j,"bell",note(t,m),.34,(-.4,.4)[j]) for j,m in enumerate((72,65))]; fx(t+.2,CL[2],.25)
        # the second quiz and the rest
        pops("g1",("A: two","B: eight","Or C"),67); t=AT["g2"]-.05; bells(t,(60,64,67,72,76,79),.36,.05); fx(t,YE[0],.06); e=W("g2","Half",-.05); fx(e-.2,whoosh_(.45,400.,1700.,15),.14); q=W("g2","out",-.1); [(add(q-.7+.16*j,"wood",300*2**(j/9),.32*(.9**j),j/5-1.),add(q-.7+.16*j,"mar",note(q,62+2*j),.24*(.93**j),j/5-1.)) for j in range(14)]; t=AT["g3"]; [add(t+.045*j,"clack",500*2**(1.9*j/33),.20,(-.5,.5)[j%2]) for j in range(33)]; thud(t+1.5,1.1,38.); bells(t+1.5,(67,72,76,79),.34,.05); t=W("g3","less than",-.05); fx(t,whoosh_(.3,900.,3000.,16),.14); thud(t,.9,44.)
        a=st("again")[0]; [add(a+.15+.019*j,"tick",900+7*j,.14,(j%10)/5-1) for j in range(100)]; [(thud(W("g4",w,-.05),.8,50.),bells(W("g4",w,-.05),(62+3*j,69+3*j),.28,.06)) for j,w in enumerate(("China","India","Singapore"))]; fx(W("g4","Singapore",.1),YE[1],.08); t=W("g4","nobody",-.05); buzz(t,.5); fx(t,AW,.08)
        a,b=st("table"); cut=a+(b-a)*.52; [[add(x+.01*j,"tick",800+12*j,.11,(j%13)/6.5-1) for j in range(0,49,2)] for x in(a,cut)]; bells(cut,(65,72,77),.26,.06); t=AT["h1"]-.05; bells(t,(67,74),.24,.07); t=W("h2","round one",-.05); bells(t,(72,76,79),.28,.06); t=AT["h3"]-.02; [thud(x,.8,48.) for x in(W("h3","Heads",-.05),W("h3","tails",-.05))]; fx(t+.22,FK,.16); fx(t+.3,spin_(1.6,4),.07)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(st(k)[0]-.1,"whoosh") for k in("quiz1","wall","wall2","nine","win","half","quiz2","two","again","table","bye")]; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+4*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.55; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.55
        return x[:n]
    def bed(s,n):
        LY=("drums","hat","bass","organ","brass","xylo","think","pulse","open"); lay={k:[] for k in LY}; hits=[]; rise=[]; roll=[]; fan=[]; M_=[]
        at=lambda t,v: M_.append((t,v)); GAME=(1.,1.,1.,1.,1.,1.,0.,0.,1.); ROOM=(.85,.8,.95,.8,.55,.35,0.,0.,.62); INFO=(.55,.5,.85,.55,0.,0.,0.,0.,.28); QUIZ=(.2,.5,.6,.3,0.,0.,.7,0.,.34); ASK_=(0.,.7,.5,0.,0.,0.,1.,0.,.75); STOP=(0.,)*8+(1.,); FLY=(0.,.5,0.,0.,0.,0.,0.,.9,.85); SOFT=(0.,.35,.7,.8,0.,0.,.5,0.,.40)
        at(0.,GAME); at(AT["o2"]-.02,ROOM)
        for e in words.SEQ:      # everybody who talks gets a quiet band
            if len(e)==4 and not e[0].startswith("f"): at(AT[e[0]]-.08,INFO); at(Z_(e[0])+.06,ROOM)
        for r,(sp,up,ld) in FL.items():
            d=ld-up; at(up,FLY); q=.45+.35*min(1.,r/20); r!=33 and roll.append((max(up,ld-2.2),ld-.03,q)); hits.append((ld,.34+.20*min(1.,r/16)+.22*(r in(10,22,26,30,33,37)),.38)); at(ld,GAME); r in(10,20,26) and rise.append((up+.1,ld,.16))
        for N,sc,a,b in STG:
            if N=="rule": at(a,INFO); hits.append((a+.06,.6))
            elif N in("quiz1","quiz2"): at(a,QUIZ); k=dict(quiz1="o6",quiz2="g1")[N]; at(AT[k]-.05,QUIZ); q0,q1=ask(sc); at(q0,ASK_); rise.append((q1-1.2,q1,.18)); at(q1,INFO)
            elif N in("wall","wall2"): hits.append((a+.03,.6)); at(Z_("o8" if N=="wall" else "b10")+.05,GAME)
            elif N=="ten": at(Z_("a12")+.05,STOP); at(AT["a13"]-.08,STOP); at(Z_("a13")+.06,STOP)
            elif N=="r11": at(a,STOP); rise.append((a+.02,a+.44,.25)); hits.append((a+.44,1.)); at(a+.44,INFO)
            elif N=="r21": at(a,STOP); rise.append((a+.02,a+.44,.25)); hits.append((a+.44,1.)); at(a+.44,INFO)
            elif N=="r22": at(AT["c4"]-.08,STOP); at(Z_("c4")+.06,STOP); at(AT["c5"]-.08,STOP); at(Z_("c5")+.06,STOP)
            elif N=="back": at(a,STOP); at(AT["c8"]-.08,STOP); at(Z_("c8")+.06,STOP); hits.append((GB1,.7)); at(AT["c9"]-.08,ROOM)
            elif N=="nine": hits.append((a+.02,1.)); at(W("d1","Now pick",-.06),QUIZ); at(Z_("d1")+.06,QUIZ); q0,q1=ask(sc); at(q0,ASK_); rise.append((q1-1.4,q1,.25)); at(q1,INFO)
            elif N=="r32": at(AT["d6"]-.1,STOP); at(AT["d6"]-.08,STOP); at(Z_("d6")+.06,STOP)
            elif N=="r33": sp,up,ld=FL[33]; at(up,(0.,0.,0.,0.,0.,0.,0.,0.,1.)); roll.append((ld-1.3,ld-.03,.85)); rise.append((ld-1.6,ld,.30))
            elif N=="win": fan.append((math.ceil(a/BEAT-1e-6)*BEAT,1.)); at(a,STOP); at(AT["d7"]-.08,STOP); at(Z_("d7")+.06,STOP); at(math.ceil((a+3.1)/BEAT)*BEAT,ROOM)
            elif N=="half": at(a,INFO); z=W("d8","only one",-.05); hits.append((z,.8))
            elif N=="genius": at(a,ROOM); at(FL[37][2]+B1,STOP); at(AT["e7"]-.08,SOFT); at(Z_("e7")+.06,SOFT)
            elif N in("two","again"): hits.append((a+.05,.6))
            elif N=="table": hits.append((Z_("g5")+.1,.5)); at(Z_("g5")+.07,GAME)
            elif N=="bye": at(a,INFO); at(AT["h3"]-.08,ROOM); rise.append((AT["h3"]+.2,END-.05,.22))
        for t,v in sorted(M_,key=lambda z:z[0]): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        L={}
        for k,v in lay.items():
            o=[]; p=v[0][1]
            for t,g in v: o+=[(t-.02,p),(t+.01,g)]; p=g
            L[k]=o
        x=QZ.band(s.total,L,[h for h in hits if h[0]<s.total-.05],rise,roll,mode,key,fan)[:n]; x=np.pad(x,((0,max(0,n-len(x))),(0,0))); q=np.sqrt(np.array([(x[i:i+4800]**2).mean() for i in range(0,len(x),4800)])); g_=.076/max(1e-6,float(np.sqrt((q[q>.02]**2).mean()))); return np.tanh(x*g_*2.2)/2.2+s.noises(n)
    def extra_sound(s): return s.sounds()
