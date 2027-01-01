"""x07, sound: the meal is a melody (every planet one note, higher and higher), slurp and chomp for every bite, a burp after every meal (the heavier Bob, the deeper); music in 1.8-second bars that is quiet for the rule, ticks for the question and runs for the meal"""
from scenes7 import *
import tune
BAR=words.BAR; SR_=48000; KEYS={"open":0,"r1":0,"r2":2,"r3":-3,"r4":3,"r5":5,"r6":0,"r7":2,"r8":-2,"r9":5,"end":0}; KT=sorted((TS[k],v) for k,v in KEYS.items())
def key(t): return [v for a,v in KT if a<=t+.05][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/BAR)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
def crunch_(u,rg=np.random.default_rng(2)):
    """three bursts of noise and a low gulp; u 0…1 = how big the bite is"""
    k=u*10; L=int(.42*SR_); t=np.arange(L)/SR_; w=rg.normal(size=L); m=4+int(k); w=np.convolve(w,np.ones(m)/m,"same"); w=np.diff(w,prepend=0)*(2.2+k*.28); e=sum(np.where(t>=a,np.exp(-(t-a)/d),0)*g for a,d,g in((0,.018,1.),(.055,.022,.8),(.115,.03,.55))); f=190-9*k; return (w*e*.55+np.sin(math.tau*np.cumsum(f*np.exp(-t/.10)+42)/SR_)*np.exp(-t/.11)*(.35+.05*k)).astype(np.float32)
def res(y,f,q):
    """a band that moves: y filtered around the frequencies f (one for every sample)"""
    o=np.zeros_like(y); lo=bp=0.; d=1/q; g=2*np.sin(np.pi*np.minimum(f,SR_/7)/SR_)
    for i in range(len(y)): lo+=g[i]*bp; hp=y[i]-lo-d*bp; bp+=g[i]*hp; o[i]=bp
    return o
def slurp_(d=.34,f0=420.,f1=2300.,seed=1):
    n=int(d*SR_); t=np.arange(n)/n; y=np.random.default_rng(seed).normal(size=n); f=f0*(f1/f0)**(t**1.4)*(1+.10*np.sin(math.tau*23*t*d)); z=res(y,f,5.)+.5*res(y,f*1.9,6.); z*=t**1.3*(1-np.exp(-(1-t)*40)); return (z/np.abs(z).max()).astype(np.float32)
def burp_(f0=95.,d=.5,seed=4):
    """a row of rough pulses through a throat"""
    n=int(d*SR_); t=np.arange(n)/SR_; rg=np.random.default_rng(seed); w=np.interp(t,np.linspace(0,d,int(d*34)+2),rg.normal(size=int(d*34)+2)); f=f0*(1+.45*np.exp(-t/.05)-.30*t/d)*(1+.10*w); ph=np.cumsum(f)/SR_; k=ph.astype(int); fr=ph-k; am=rg.uniform(.35,1.,k.max()+2)[k]; y=(np.where(fr<.35,np.sin(np.pi*fr/.35)**2,0)-.16)*am; y=np.diff(y,prepend=0)*9+.10*rg.normal(size=n)*am; z=np.fft.rfft(y); q=np.fft.rfftfreq(n,1/SR_); sh=f0/95.; h=sum(a/(1+((q-c*sh**.4)/b)**2) for c,b,a in((430,110,1.),(860,150,.75),(2250,300,.22),(3300,500,.08)))+.04; y=np.fft.irfft(z*h,n); e=np.minimum(1,t/.018)*np.minimum(1,(d-t)/.10)*(.75+.25*np.sin(math.tau*t/d*1.5)); y=y*e; return (np.tanh(y/np.abs(y).max()*1.6)).astype(np.float32)
def boing_(d=.5): t=np.arange(int(d*SR_))/SR_; return (np.sin(math.tau*np.cumsum(180+170*np.sin(math.tau*9*t)*np.exp(-t/.16)+120*t)/SR_)*np.exp(-t/.15)).astype(np.float32)
def squeak_(d=.16,f=1500.): t=np.arange(int(d*SR_))/SR_; q=f*(1+.35*np.sin(np.pi*t/d)); return (sum(np.sin(math.tau*np.cumsum(q*k)/SR_)/k**1.4 for k in(1,2,3))*np.sin(np.pi*t/d)**.7*.5).astype(np.float32)
def horn_(d=.28): t=np.arange(int(d*SR_))/SR_; return (sum(np.sign(np.sin(math.tau*f*t))*.25+np.sin(math.tau*f*t)*.5 for f in(415.,523.))*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.03)*.5).astype(np.float32)
GO={n:float(b.T[0]) for n,b in BELT.items()}; LASTB={n:float(b.T[-1]) for n,b in BELT.items()}
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v)
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.))
        # every planet that is eaten is one note of a run that climbs
        for n,b in BELT.items():
            m=len(b.T)
            for j,t in enumerate(b.T): u=j/max(1,m-1); add(float(t),"mar",note(t,62+26*u),.42,.45); m<10 and add(float(t)+.02,"thud",70.,.7,.2)
            a=b.a; [add(a+.02+.05*i,"soft",300+40*((i*5)%7),.16,-.5+i/9) for i in range(10)]      # everybody trembles
        # the countdowns, the answers
        for sc,a,b in T_["ASK"]:
            d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.34,.07)
        for n in range(1,10): a=st("rule",f"r{n}")[0]; add(a+.02,"thud",44.,1.,0.); add(a+.02,"clack",600.,.5,0.); add(a+.55,"bell",note(a,55),.35,0.); add(a+.55,"thud",60.,.5,0.)
        for n in range(1,9): a=RG[n-1]; m=len(SURV[n]); k=min(40,m); [add(a+.10+.9*i/k,"mar",note(a,68+(i*7)%19),.15,(i%9)/4.5-1) for i in range(k)]
        for _,t in PICK: bells(t-.02,(76,81),.24,.09)
        for n,(k,_) in enumerate(PICK): t=float(DEAD[IX[k]]); buzz(t+.30,.34)
        # opening
        add(.02,"thud",40.,1.,0.); t=W("o2","nine"); add(t,"thud",55.,.8,0.); bells(t,(60,67,72),.3,.06)
        for q in s.t3: add(q[0]+.02,"soft",500.,.3,-.4); add(q[1],"thud",52.,1.,.1); add(q[1],"mar",note(q[1],60),.5,.1)
        a,b=st("tour","open"); t1=W("o3","So find",-.15); [add(a+(t1-a)*i/64,"mar",note(a+(t1-a)*i/64,64+(i*5)%21),.17,math.sin(i*.4)*.7) for i in range(64)]; t=W("o3","Now"); bells(t,(79,84),.4,.08); [add(t+.45+.42*i,"tick",1500.,.45,0.) for i in range(4)]; t=W("o5","The name",-.1); add(t,"bell",note(t,83),.4,.7); add(t+.1,"bell",note(t,88),.3,.7)
        # maps
        for n,H in s.hot.items(): L=sorted(H.values()); [add(q,"mar",note(q,62+24*i/len(L)),.26,(i/len(L))*1.4-.7) for i,q in enumerate(L)]
        t=W("a4","Kazakhstan"); bells(t,(72,79),.26); t=W("a4","doesn't count"); buzz(t); t=W("a5","navy",-.1); [s.fx.append((t+.05+.30*i,horn_(.24)*.5,.10,-.2)) for i in range(2)]; [add(W("b4",w),"bell",note(W("b4",w),72+2*i),.28,i/2.5-.8) for i,w in enumerate(("India","Pakistan","Indonesia","the United","Japan"))]
        for t,(d1,d2) in((W("b6","switched",-.1),(0,.9)),(W("b8","everybody",.15),(0,.9))): [add(t+.15*i,"bell",note(t,(84,79)[i%2]),.34,0.) for i in range(4)]; s.fx+=[(t+.12,horn_(.22),.11,-.5),(t+.46,horn_(.30)*.9,.09,.5)]
        t=W("b6","cheaper",-.2); bells(t,(79,83,86),.28,.06); bells(W("b8","survives"),(72,76,79,84),.32,.07)
        # crowns, 107 Earths, the bathroom
        t=W("c3","Charles"); bells(t,(67,72,76,79),.34,.08); K="gb au jm nz ag bs bz gd pg kn lc vc sb tv".split(); tk=[W("c3","the United"),W("c3","Australia"),W("c3","Jamaica")]+[W("c3","eleven")+.09*j for j in range(11)]; [add(q,"bell",note(q,72+j),.26,(j%7)/3.5-1) for j,q in enumerate(tk)]; t=W("c5","king",-.1); add(t+.28,"clack",900.,.6,0.); bells(t+.28,(72,79),.34,.05); buzz(t+.75,.5)
        a=st("size","r3")[0]; [add(a+.10+j*.012*1.,"mar",note(a,60+j*.28),.15,(j%14)/7-1) for j in range(107)]; tq=W("c9","all of them"); tb=W("c9","black hole",-.1); [add(tq+(tb+.25-tq)*(1-(1-i/26)**2),"soft",1400*.90**i,.24,0.) for i in range(26)]; add(tb+.25,"thud",36.,1.,0.); bells(W("c9","two",-.05),(76,83),.32); t=AT["c11"]-.05; [add(t+.06*((i*7)%19),"soft",900+190*((i*5)%9),.17,(i%5)/2.5-1) for i in range(26)]; s.fx+=[(t+1.0,squeak_(),.13,.3),(t+1.22,squeak_(.13,1750.),.11,.3)]; add(t+.32,"thud",64.,.9,0.)
        # equator, euro, stars
        t=W("d3","misses"); add(t,"wood",880.,.5,0.); bells(t+.05,(74,81),.3); bells(W("d3","survives"),(72,76,79,84),.30,.07); t=W("d4","Ecuador is"); bells(t,(72,76),.28); t=W("d6","mouth"); bells(t,(69,76),.28); t=AT["d7"]; buzz(t-.02,.3); t=W("e5","Bulgaria"); bells(t,(76,72,67),.28)
        t=W("e8","two",-.1); [add(W("e8","Twenty")+.02*i,"tick",900+40*i,.2,0.) for i in range(27)]; bells(t,(79,84),.36,.09); t=W("f3","Fifty"); [add(t-.25+.016*i,"bell",note(t,84+(i*5)%12),.10,(i%9)/4.5-1) for i in range(50)]; a=AT["f6"]+1.15*0+st("stars","r6")[0]; a=st("stars","r6")[0]; [add(a+.05+j*.014*1.,"mar",note(a,70+(j*7)%20),.16,(j%10)/5-1) for j in range(69)]; t=AT["f9"]+.25; add(t,"thud",50.,.8,0.); bells(t,(72,79,84,88),.36,.09); buzz(W("f10","gone"),.5)
        # names
        a=st("names","r7")[0]; [add(a+.05+j*.02,"tick",700+40*j,.25,(j%3)-1.) for j in range(30)]; X,T0,_=al("g4"); p0=X.index("S, O"); [add(AT["g4"]+T0[p0+j],"wood",520.,.45,0.) for j,ch in enumerate(X[p0:]) if ch.isalpha()]; t=AT["g5"]; buzz(t+.05,.8); add(t+.05,"thud",60.,.9,0.); buzz(st("names","r7")[0] and AT["g7"]+.35,.35); bells(W("g7","No A"),(76,79,84),.32,.07); buzz(W("g7","But Bob"),.5); t=W("g9","gone"); buzz(t); buzz(W("g9","gone",0.,1)); t=W("g10","Mexico"); [add(W("g10",w),"bell",note(t,69+3*i),.32,i/2.-1) for i,w in enumerate(("Mexico","Egypt","Yemen","Peru","Benin"))]
        # five flags, the eagles
        a=st("five","r8")[0]; [add(a+.05+.09*j,"mar",note(a,67+3*j),.4,j/2.-1) for j in range(5)]
        for w in("Yemen","Benin","Peru"): buzz(W("h3",w,.35),.6)
        t=Z_("h3")-.25; bells(t,(76,81,84),.34,.07); a=st("eagles","r8")[0]; bells(a+.1,(72,79,83),.3,.09); [add(W("h6",w),"mar",note(a,74+4*i),.45,0.) for i,w in enumerate(("eagle on","cactus","snake"))]; t=AT["h8"]; bells(t,(60,67,71,76),.24,.16); t=W("h8","Mexico City"); bells(t,(72,76,79,84),.34,.08); add(t,"thud",52.,.8,0.)
        # pyramids, the winner
        a=st("pyramids","r9")[0]; add(a+.35,"thud",48.,1.,-.4); run_(a+.3,.45,55,79,.28); add(W("i4","the pyramid of"),"thud",58.,.8,.4); t=W("i6","But it's"); run_(t,.5,60,76,.28); t=W("i6","Egypt:"); run_(t,.9,57,67,.26); t=W("i6","Mexico: almost"); run_(t,1.0,57,81,.28); t=W("i6","biggest"); add(t,"thud",46.,1.,0.); bells(t,(72,76,79,84,88),.36,.08); t=W("i8","looks"); [add(t+.05*i,"soft",700+60*((i*5)%8),.2,(i%6)/3-1) for i in range(14)]; bells(W("i8","church"),(84,79,76),.30,.16); buzz(AT["i9"]+.5,.3); a=st("winner","r9")[0]; add(a,"thud",48.,1.,0.); bells(a+.05,(60,64,67,72,76,79,84),.40,.09); [add(a+.7+.05*i,"mar",note(a,84+(i*5)%14),.16,(i%5)/2.5-1) for i in range(40)]
        # the envelope, the shuffled rules
        a=st("envelope","end")[0]; [add(AT["k2"]-.55+.03*i,"soft",1700-60*i,.2,0.) for i in range(14)]; t=AT["k2"]; add(t,"thud",50.,.9,0.); bells(t,(67,72,76,79),.36,.07); t=AT["k3"]; bells(t,(79,73),.24)
        k="k4"; e=W(k,"Every",-.05); R=[(W(k,"I shuffle",-.15),W(k,"Mexico and Egypt",-.02)),(W(k,"I shuffle again",-.15),W(k,"Mexico and Egypt",-.02,1))]+[(e+.52*j,e+.52*j+.40) for j in range(3)]
        for ta,tb in R: sh=min(.55,(tb-ta)*.35); [add(ta+sh*i/12,"clack",1100+90*((i*5)%7),.22,(i%5)/2.5-1) for i in range(12)]; [add(ta+sh+(tb-ta-sh)*j/8,"mar",note(ta,64+2.6*j),.30,j/4-1) for j in range(8)]; bells(tb,(79,84),.34,.05)
        t=W(k,"So Mexico"); add(t,"thud",46.,1.,0.); bells(t,(60,67,72),.34,.05)
        # who picks the rules; eight questions
        for w in("the most","important"): add(W("k5",w),"thud",60.,.6,0.)
        t=W("k5","I picked",-.05); add(t,"thud",42.,1.,0.); add(t+.35,"thud",42.,1.,0.); q=W("k5","you can make",-.05)
        d=0.; last=-1
        while q+d<AT["k6"]-.1:
            j=int(13*(1-math.exp(-d*1.1))*2.2)
            if j!=last: add(q+d,"mar",note(q,70+(j*5)%17),.34,(j%3)-1.); last=j
            d+=1/60
        for m,w in((0,0),(1,1)): t=W("k6","Eaten",-.02,w); bells(t+.12,(72,76,79,84),.34,.07); add(t,"thud",44.,1.,0.)
        t=W("k7","eight"); bells(t,(72,79),.3); [(add(q,"clack",900.,.45,0.),add(q,"bell",note(q,64+3*j),.36,j/3.5-1),run_(q+.05,.28,76-3*j,58-2*j,.16,8)) for j,q in enumerate(s.ht)]; t=s.ht[-1]+.35; bells(t,(72,76,79,84),.36,.08)
        # Gut's nine picks; the end
        a=st("gut","end")[0]; [add(a+.06*j,"mar",note(a,67+2*j),.3,j/4-1) for j in range(9)]; [(add(a+.55+.07*j,"wood",230.,.45,j/4-1)) for j in range(9)]; t=W("k9","With"); add(t,"thud",50.,.7,0.); bells(AT["k10"],(76,79,84,88),.34,.08); t=AT["k11"]-.3; [add(t+.05*i,"mar",note(t,84+(i*5)%14),.13,(i%5)/2.5-1) for i in range(24)]; bells(W("k12","how many"),(72,79),.28); t=W("k12","which rules"); bells(t,(74,79),.28); t=W("k12","Write"); bells(t,(76,83),.3); add(AT["k13"]-.25,"thud",40.,.9,0.)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(TS[k]-.14,"whoosh") for k in TS if k!="open"]+[(x,"whoosh") for x in(st("tour","open")[0]-.1,st("road","r2")[0]-.1,AT["b8"]-.3,AT["a4"]-.1,AT["a5"]-.1,AT["d4"]-.25,AT["f7"]-.2,AT["f8"]-.15,AT["f10"]-.2,AT["g7"]-.2,W("h6","And Mexico",-.2),AT["h8"]-.25,W("i6","So let's",-.15),st("power","end")[0]-.1,st("half","end")[0]-.1,st("gut","end")[0]-.1,AT["k13"]-.35)]
        return super().track(out)
    def eats(s,n):
        """slurps, chomps and burps, and the few sounds that are not notes"""
        x=np.zeros((n+2*SR_,2),np.float32); Sl=[slurp_(.34,380+60*k,2000+240*k,k) for k in range(5)]; Cr=[crunch_(.35+.13*k) for k in range(5)]
        def put(t,y,g,p): i=int(max(0,t)*SR_); m=min(len(y),len(x)-i); x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414
        for k,(t,i,r) in enumerate(BITES): few=len(GONE[r-1])<9; y=Sl[k%5]; put(t-len(y)/SR_+.02,y,.085 if few else .045,.35); put(t,Cr[(k*3)%5] if not few else Cr[4],.20 if few else .12,.35)
        for q in s.t3: y=slurp_(.45,300,2100,9); put(q[1]-.43,y,.10,.15); put(q[1],Cr[4],.24,.1)
        for a,d,r in BURP: put(a,burp_(118-7.5*r,d,r),.17,.35)
        for m in(0,1): put(W("k6","Eaten",-.02,m),crunch_(.9),.22,0.)
        ts=Z_("k14")+.30; put(ts+.10,slurp_(.85,220,2400,3),.16,-.1); put(ts+.95,crunch_(1.),.30,-.1); put(ts+1.18,burp_(52.,.72,11),.24,-.1)
        for t,y,g,p in s.fx: put(t,y,g,p)
        return x[:n]
    def bed(s,n):
        LY=("kick","hat","fast","bass","pad","pluck"); lay={k:[] for k in LY}; hits=[(.02,.8)]; rise=[]; drone=[(0,.9)]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        INFO=(.8,.5,.3,.9,.55,.85)
        for N,sc,a,b in STG:
            if N=="hungry": at(a,0,0,0,.3,.7,.0)
            elif N=="bites": at(a,.35,.0,.0,.7,.5,.45); at(W("o2","nine"),.8,.4,.0,.9,.4,.8); [hits.append((q[1],.7)) for q in s.t3]; drone+=[(a,.9),(a+.5,0.)]
            elif N=="tour": at(a,.95,.7,.6,1.,.5,1.); hits.append((a,.7)); t=W("o3","Now"); at(t+.25,.35,.3,0.,.6,.4,.9)
            elif N=="grid": at(a,.5,.3,0.,.75,.6,.7)
            elif N=="rule": at(a,0,0,0,.35,1.,.12); hits.append((a+.02,.9)); drone+=[(a-.05,0.),(a+.1,.55),(b-.3,.5),(b,.0)]
            elif N=="ask": q0,q1=ask(sc); at(a,.35,.25,0.,.7,.55,.6); at(q0,0.,0.,0.,.25,.5,.45); at(q1,*INFO)
            elif N=="belt": g=GO[int(sc[1])]; l=LASTB[int(sc[1])]; rise.append((max(a,g-1.5),g-.02,.38)); at(a,.0,.2,.0,.4,.5,.3); at(g,1.,.9,.9,1.,.35,.9); at(l+.02,0.,0.,0.,.15,.8,.1)
            elif N=="regroup": at(a,.55,.4,.25,.9,.6,.95)
            elif N=="size": at(a,.5,.3,.3,.8,.7,.7); q=W("c9","all of them"); tb=W("c9","black hole"); at(q,0,0,0,.1,1.,.1); rise.append((q,tb+.1,.35)); hits.append((tb+.15,1.)); at(tb+.15,.35,.25,0.,.7,.6,.6)
            elif N=="stars": at(a,*INFO); at(AT["f8"]-.05,0,0,0,.1,1.1,.1); t=AT["f9"]+.25; hits.append((t,.8)); at(t,.7,.5,.2,.9,.6,.9)
            elif N=="five": q0,q1=ask(sc); at(a,.35,.25,0.,.7,.5,.6); at(q0,0,0,0,.25,.5,.45); at(q1,.5,.3,0.,.8,.5,.6)
            elif N=="eagles": at(a,.6,.4,.15,.8,.7,.8); at(AT["h8"]-.1,.2,.0,0.,.6,1.1,.5); at(W("h8","Today"),.7,.5,.3,.9,.6,.9)
            elif N=="pyramids": at(a,.5,.3,.0,.8,.7,.65); at(W("i6","So let's"),.7,.5,.4,.9,.6,.8); t=W("i6","biggest"); hits.append((t,1.)); at(t,.9,.7,.5,1.,.5,1.)
            elif N=="winner": hits.append((a,1.1)); at(a,1.,.9,.8,1.,.6,1.)
            elif N=="envelope": at(a,0,0,0,.1,.8,.15); hits.append((AT["k2"],.9)); at(AT["k2"],.0,.2,0.,.6,.7,.7)
            elif N=="shuffle": at(a,.85,.8,.7,1.,.4,.9)
            elif N=="power": t=W("k5","I picked"); at(a,.0,0,0,.3,1.,.2); hits+=[(t,1.),(t+.35,1.)]; at(W("k5","you can make"),.9,.6,.5,1.,.5,1.)
            elif N=="half": at(a,.5,.4,.3,.8,.6,.8); at(s.ht[0],.95,.8,.9,1.,.4,1.); at(s.ht[-1]+.4,.6,.4,.2,.9,.6,.9)
            elif N=="gut": at(a,.25,.1,0.,.5,.9,.4); at(AT["k10"],.9,.7,.5,1.,.5,1.)
            elif N=="cta": at(a,.6,.4,.2,.9,.6,.8); at(W("k12","which rules"),.9,.6,.5,1.,.5,1.); t=AT["k13"]-.3; at(t,0,0,0,.0,.6,.0); drone+=[(t-.05,0.),(t+.2,1.),(END-.9,1.1),(END-.5,0.)]; rise.append((Z_("k14"),Z_("k14")+1.24,.5)); hits.append((Z_("k14")+1.25,1.3)); at(Z_("k14")+1.25,0,0,0,0,0,0)
            else: at(a,*INFO)
        for k in LY: z=sorted(lay[k],key=lambda q:q[0]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,BAR,dict(lay,rise=rise,drone=sorted(drone)),hits,key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.060/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6+s.eats(n)
