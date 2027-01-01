"""x15, sound: the record scratches when two guests wear the same flag, lights tick while the dots are compared, trapdoors, falling whistles, stamps, a cheering crowd; the music (disco15.py) has the same beat as the dance floor, is half muffled while somebody talks, stops for the test and ends in a slow dance"""
from scenes15c import *
import ast,disco15 as DSC
from scipy.signal import butter,sosfilt
BAR=words.BAR; SR_=48000; assert abs(BAR-DSC.BAR)<1e-9 and abs(BEAT-DSC.B)<1e-9
def _take(f,names,more={}):
    f=open(os.path.join(H15,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt,**more); ns["bandp"]=lambda x,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),x); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,boing_,squeak_,burp_=_take("x07/sound7.py",["res","boing_","squeak_","burp_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); crowd_,creak_,thump_=_take("x12/sound12.py",["crowd_","creak_","thump_"]); tt_,scratch_,stamp_,clink_=_take("x14/sound14.py",["tt_","scratch_","stamp_","clink_"],dict(res=res))
SLOWT=(Z_("j2")+.1,st("nep2")[0]-.05); SL0=math.ceil(SLOWT[0]/BAR-.55)*BAR
def slow(t): return SL0-.02<=t<SLOWT[1]
def note(t,m): return DSC.note(t,m,slow)
def fall_(f0=1500.,f1=260.,d=.62): u=tt_(d); f=f0*(f1/f0)**(u/d)*(1+.025*np.sin(math.tau*13*u)); p=math.tau*np.cumsum(f)/SR_; return ((np.sin(p)+.18*np.sin(2*p))*np.minimum(1,u/.02)*np.minimum(1,(d-u)/.14)**1.2*(1-.45*u/d)*.55).astype(np.float32)
def door_(): u=tt_(.30); rg=np.random.default_rng(31); y=sosfilt(butter(2,(500/24000,3200/24000),"band",output="sos"),rg.normal(size=len(u)))*(np.exp(-u/.012)+.7*np.where(u>.07,np.exp(-(u-.07)/.02),0))*1.5+np.sin(math.tau*(88*u+50*.03*(1-np.exp(-u/.03))))*np.exp(-u/.07)*.9; return y.astype(np.float32)
def shoe_(d=.16,f=1900.): u=tt_(d); g=f*(1+.35*np.sin(np.pi*u/d)); p=math.tau*np.cumsum(g)/SR_; return ((np.sin(p)+.4*np.sin(2.01*p))*np.sin(np.pi*u/d)**2*.35).astype(np.float32)
# when flags are compared on the wall of lights: (from, seconds, percent)
SCANS=[(W("t2","all lights",-.1)-.9,1.2,100),(W("a3","One hundred",-.55),.55,100),(W("a3","Singapore",.25),.5,97),(AT["a6"]-.75,.65,95.4)]+[(max(a_,st("mont")[0])+.22+.6*j,.35,97) for g_,a_,b_ in MONT[:3] for j in range(len(g_)-1)]+[(MONT[3][1]+.22,.5,96.6),(W("b5","From behind",.1),.9,100),(W("b8","Guinea",.12),.55,100),(W("c5","Poland",-.1),.75,100),(W("d3","France",-.05),.55,100),(st("peru")[0]+.30,.45,100),(W("d4","Hungary")+.18,.45,100),(AT["d6"]+.25,.9,97.5),(W("f7","Red, white",-.1),1.5,84.7),(W("f10","Three",-.2),.9,75),(W("h4","So red",-.1)+.25,1.9,46.8),(st("samoa")[0]+.55,1.1,57.5)]+[(W(k,w,o)+.05,d,46) for k,w,o,d in(("i5","Uganda",-.1,.35),("i5","Zimbabwe",-.1,.35),("i5","Central",-.1,.55),("i7","Forty",-.25,.8),("i8","Forty",-.25,.8))]
FRONT=("hook","test","monaco","aus","mont","ire","runner","guinea","poland","france","peru","india","final","win")      # pictures in which large guests fall
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); YE=[crowd_(2.4+.5*j,"yeah",34+6*j,j+1) for j in range(3)]; OH=crowd_(1.3,"ooh",30,7); AW=crowd_(1.7,"aww",30,9); TH=thump_(); ST_=stamp_(); DO=door_(); FA=[fall_(1500+170*j,250,.60+.04*j) for j in range(4)]; CL=[clink_(3500+420*j,j) for j in range(5)]; SCR=scratch_()
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        pops=lambda k,ws,m=67,g=.26: [(add(W(k,w,-.05),"wood",392.*2**(i/7),.42,(i%3-1)*.4),bells(W(k,w,-.03),(m+2*i,m+5+2*i),g,.05)) for i,w in enumerate(ws)]
        stamp=lambda t,y=OH,g=.09: (fx(t,ST_,.55),thud(t,1.1,40.),fx(t+.05,y,g))
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.30,.07)
        # the lights: one tick for every column, higher and higher; then the result
        for t0,d,p in SCANS:
            n=max(7,int(d*26)); [add(t0+d*i/n,"tick",900+1500*i/n,.20,i/n*1.4-.7) for i in range(n)]; t=t0+d
            if p>99.9: bells(t,(67,72,76,79,84),.34,.04)
            elif p>=95: bells(t,(67,72,76),.28,.05)
            elif p>60: add(t,"wood",330.,.45,0.); bells(t,(64,69),.24,.06)
            else: buzz(t,.35)
        # large guests fall: door, whistle, a deep thud
        for j,t in enumerate(sorted({round(float(DIE[i]),2) for i in range(N9) if DIE[i]<1e8 and any(a<=DIE[i]+.03<b for n,_,a,b in STG if n in FRONT)})): fx(t,DO,.42); fx(t+.07,FA[j%4],.11,(-.3,.3)[j%2]); thud(t+.02,.9,48.); fx(t+.62,TH,.45)
        t=W("o3","Out")+.10; fx(t,DO,.45); fx(t+.07,FA[0],.13,-.4); fx(t+.13,FA[2],.13,.4); thud(t+.02,1.,46.); fx(t+.66,TH,.5)
        # the dance floor from above: one note for every flag that falls, always lower
        for k,(a,b) in OUT.items():
            T=sorted(float(DIE[i]) for i in range(N9) if a-.05<=DIE[i]<=b+.05); l=-9.; m=len(T); thud(a-.02,1.,44.)
            for q,t in enumerate(T):
                if t-l>=.032: add(t+.06,"mar",note(t,91-30*q/max(1,m-1)),.27,(q%7)/3.5-1); q%3==0 and fx(t,DO,.13,(q%5)/2.5-1); l=t
            fx(a+.1,FA[1],.05,-.5); fx((a+b)/2,FA[3],.05,.5); fx(b+.1,TH,.9)
        # the beginning
        fx(1.27,SCR,.42); thud(1.32,1.1,36.); fx(1.5,OH,.07); t=W("o2","same",-.05); thud(t,1.,40.); fx(t,OH,.10); stamp(W("o3","Out"),AW,.10)
        t=AT["o4"]-.05; fx(t,YE[1],.16); t=W("o4","only one",-.05); bells(t,(67,74),.30,.07); thud(t,.9,44.); t=W("o4","twin",-.05); bells(t,(72,72),.28,.13); stamp(W("o4","out",-.02),OH,.06)
        a=st("wall")[0]; [add(a+.02+.0045*j,"tick",800+900*((j*37)%195)/195,.11,(j%15)/7.5-1) for j in range(0,195,3)]; t=W("o5","only one",-.05); bells(t,(72,79,84,88),.30,.06); fx(t,whoosh_(1.1,300.,2600.,3),.08); t=AT["o6"]-.05; fx(t,whoosh_(.4,500.,1600.,4),.09); [add(Z_("o6")+.1+.5*j,"tick",1100.,.28,0.) for j in range(5)]
        # Nepal
        t=W("n1","Nepal",-.05); bells(t,(69,76,81),.30,.06); fx(W("n1","rectangle",-.05),boing_(.35),.07); t=W("n2","tablecloth",-.25); fx(t-.1,whoosh_(.6,1900.,350.,5),.16); thud(t+.42,.9,50.); fx(t+.55,squeak_(.2,1300.),.05); t=AT["n3"]-.05; bells(t,(72,76,79,84),.28,.05); fx(t+.2,AW,.03)
        # the test
        for w,o in(("We put",.15),("on top",-.1)): t=W("t1",w,o); fx(t,whoosh_(.35,500.,1700.,6),.10); fx(t+.40,CL[1],.30)
        t=W("t1","fourteen",-.05); [add(t+.016*j,"tick",1500+30*(j%20),.15,(j%9)/4.5-1) for j in range(40)]; t=W("t1","Same color",-.05); [add(t+.25+.11*j,"bell",note(t,72+2*j),.20,j/4-1) for j in range(8)]; t=AT["t3"]-.05; bells(t,(67,72),.26,.07); stamp(W("t3","twins",-.03),OH,.10)
        # titles of the rounds
        for j,k in enumerate(("r1","r2","r3","r4")): a=st(k)[0]; fx(a+.05,YE[j%3],.13); thud(a+.05,1.2,38.); bells(a+.25,(60,67,72,76+j),.32,.06)
        t=st("r2")[0]+.75; fx(t,whoosh_(.35,500.,1900.,8),.12); fx(t+.5,whoosh_(.35,1900.,500.,9),.12); t=st("r3")[0]+.85; fx(t,whoosh_(.45,400.,1700.,10),.13); fx(t+.4,boing_(.4),.08); t=W("d1","lie down",.1); fx(t,whoosh_(.4,1700.,350.,11),.13); [fx(t+.36+.05*j,TH,.45,(j-1)*.5) for j in range(3)]
        # Monaco, Australia, the families
        m1=AT["a3"]-1.10; [(fx(m1-.25+.70*j,squeak_(.13,1100.+260*j),.07,(-.5,.5)[j]),bells(m1-.25+.70*j,(72+4*j,79+4*j),.26,.05)) for j in(0,1)]; t=W("a3","And Singapore",-.1); fx(t,whoosh_(.35,400.,1500.,12),.10); stamp(DIE[IX9["mc"]],AW,.10)
        t=W("a5","we look",-.05); bells(t,(67,71),.24,.07); fx(AT["a6"]-.1,OH,.05); stamp(DIE[IX9["au"]],AW,.09)
        for j,(g,x,y) in enumerate(MONT): t=max(x,st("mont")[0]); fx(t,whoosh_(.28,500.,1700.,13+j),.09); thud(t+.02,.7,54.)
        t=AT["a9"]-.05; fx(t,boing_(.3),.05,-.3); t=W("a10","three",-.05); bells(t,(74,79),.30,.06)
        # Ireland turns around, the runner
        for q,M in((W("b2","Green",-.05),(67,71,74)),(W("b2","orange, white",-.05),(74,71,67))): [add(q+.42*j,"bell",note(q,m),.26,j-1.) for j,m in enumerate(M)]
        t=AT["b4"]-.35; fx(t,whoosh_(.55,400.,1800.,14),.15); [fx(t+.12*j,shoe_(.12,1700+200*j),.10,-.4) for j in range(3)]; fx(AT["b4"]+.1,OH,.09); t=W("b5","two sides",-.05); bells(t,(72,79),.28,.10)
        t=W("b6","won gold",-.05); fx(t,YE[2],.14); bells(t,(60,64,67,72,76,79),.34,.06); t=W("b6","no flag",-.05); buzz(t,.35); fx(t,AW,.07); t=W("b6","borrowed",-.1); bells(t,(69,74),.26,.06); t=W("b6","just turned",.05); fx(t,whoosh_(.6,400.,1900.,15),.16); bells(t+.5,(72,76,79,84),.34,.05); fx(t+.6,YE[0],.12); stamp(DIE[IX9["ie"]],AW,.08)
        # Poland's handstand
        t=AT["c3"]-.05; fx(t,creak_(.3,92.,4),.08); t=AT["c4"]-.05; thud(t,.9,44.); fx(t,OH,.08); t=AT["c5"]-.35; fx(t,whoosh_(.5,350.,1900.,16),.16); fx(t+.42,boing_(.5),.09,-.3); [fx(t+.55+.2*j,shoe_(.10,1500+150*j),.08,-.4) for j in range(3)]; stamp(DIE[IX9["pl"]],AW,.10)
        # lying down
        for t,sg in((AT["d3"]-.15,-.4),(st("peru")[0]+.02,-.4),(W("d4","Hungary")-.08,-.4),(AT["d6"]-.10,-.4)): fx(t,whoosh_(.4,1500.,350.,17),.12,sg); fx(t+.38,TH,.9,sg); thud(t+.38,.8,52.)
        t=AT["d5"]-.05; fx(t,boing_(.3),.05,-.3); t=W("d6","two and",-.05); bells(t,(74,79),.30,.06); t=W("d7","forty",-.05); thud(t,1.2,38.); fx(t,TH,1.2); bells(t,(60,67,72,76,79),.34,.05)
        # three stripes: 147 flags, fifteen countries
        a=st("copy")[0]; [add(a+.15+.022*i,"mar",note(a,60+(i*7)%27),.16,(i%9)/4.5-1) for i in range(51)]; q=W("e2","Fifty",-.1); thud(q,.9,44.); [add(q+.35+.018*i,"wood",330+9*i,.20,(i%9)/4.5-1) for i in range(51)]; a=st("quiz1")[0]; e=W("e3","How many",-.15); [add(a+.30*j,"wood",294*2**((j*5%7)/12),.28,0.) for j in range(int((e-a)/.30))]; bells(e,(64,71),.28,.07); pops("e3",("A: one","B: two","Or C"),67)
        t=AT["e4"]-.05; bells(t,(60,64,67,72,76,79),.36,.05); fx(t,YE[0],.06); a=st("all147")[0]; [add(a+.10+.010*i,"tick",900+8*i,.13,(i%14)/7-1) for i in range(0,147,2)]; rn=W("e5","Now",-.05); end=W("e5","probably",-.1); [(add(rn+.15+(end-rn-.15)*j/14.999,"mar",note(rn,62+2*j),.34,(j%5)/2.5-1),add(rn+.15+(end-rn-.15)*j/14.999,"tick",1300.,.2,0.)) for j in range(14)]; stamp(end,OH,.10); bells(end+.02,(79,79),.34,.13); fx(AT["e6"]-.05,AW,.04)
        # the limit
        t=AT["f1"]-.05; thud(t,1.1,36.); fx(t,OH,.05); [fx(AT[k]-.05,whoosh_(.7,1900.,300.,18+j),.11) for j,k in enumerate(("f2","f4","f8","f12","h6","h7"))]; pops("f3",("China","Vietnam","Morocco","Türkiye"),64)
        # Canada and Lebanon, Ukraine, Haiti
        t=AT["f5"]-.05; bells(t,(67,72,76),.26,.06); pops("f6",("A: Den","B: Per","Or C"),67); t=AT["f7"]-.05; bells(t,(60,64,67,72,76,79),.34,.05); t=W("f7","Lebanon",.25); fx(t,whoosh_(.4,1500.,350.,19),.12,.4); fx(t+.38,TH,.9,.4); t=W("f7","plant",-.05); bells(t,(74,81),.28,.06); fx(W("f7","almost",-.05),OH,.08)
        t=W("f10","upside",-.2); fx(t,whoosh_(.5,350.,1900.,20),.14,.4); fx(t+.42,boing_(.4),.07,.4); t=AT["f10c"]-.05; bells(t,(72,72),.32,.14); thud(t,.9,42.)
        t=W("f11","Haiti",-.05); bells(t,(65,72),.28,.06); t=W("f11","Liechtenstein",-.05); bells(t,(65,72),.28,.06); t=W("f11","exactly",-.05); thud(t,1.,42.); fx(t,OH,.10); t=W("f11","added",.1); bells(t,(76,79,84,88),.34,.05); fx(t,CL[3],.35); t=W("f13","seventy",-.05); bells(t,(60,67,72,79),.34,.06); thud(t,1.,42.)
        # the USA
        t=AT["h1"]-.05; fx(t,YE[1],.06); bells(t,(67,72,76),.26,.06); pops("h2",("A: Lib","B: Sam","Or C"),67); fx(AT["h3"]-.05,YE[0],.04,.3); buzz(W("h4","No",-.05),.6); [[add(W("h4",w,-.1)+.055*j,"wood",330*2**(j/12),.30,p) for j in range(n)] for w,n,p in(("thirteen",13,-.4),("eleven",11,.4))]; t=W("h4","Not even",-.1); thud(t,1.1,40.); fx(t,OH,.09); t=AT["h5"]-.05; bells(t,(64,69,72,76),.30,.05); t=W("h7","Goodbye",-.05); fx(t,AW,.10)
        # the last seven
        a=st("seven")[0]; [(add(a+.05+.10*j,"mar",note(a,64+3*j),.34,j/3-1),thud(a+.20+.10*j,.5,60.)) for j in range(7)]; t=W("i1","No other",-.05); thud(t,.9,42.); [(fx(W("i2",NAME7[q],-.10),whoosh_(.3,500.,1700.,21+j),.07),bells(W("i2",NAME7[q],-.03),(62+2*j,69+2*j),.28,.05)) for j,q in enumerate(LAST)]; t=AT["i3"]-.05; bells(t,(60,67,72),.30,.07); t=W("i4","Jamaica",-.05); fx(t,YE[0],.06,-.3); [add(W("i4",w,-.05),"wood",392*2**(-j/8),.5,j*.4-.4) for j,w in enumerate(("red","white","blue"))]
        [stamp(float(DIE[IX9[q]]),OH if j%2 else AW,.08) for j,q in enumerate(LAST[:5])]; t=W("i6","six",-.05); [add(t+.07*j,"bell",note(t,67+3*j),.28,j/2.5-1) for j in range(6)]; fx(AT["i9"]-.05,AW,.10)
        # photo finish: two numbers run
        a=st("photo")[0]; thud(a+.1,1.,38.); f0=W("i10","And out",0); df=W("i10","the difference",-.1); n=int((df-f0)/.055); [add(f0+.055*j,"clack",500*2**(2.2*j/n),.24,(-.5,.5)[j%2]) for j in range(n)]; t=W("i10","sixty",-.1); thud(t,1.2,34.); fx(t,OH,.12); bells(t,(67,74),.28,.08)
        t=W("i11","Brunei",-.06); thud(t,1.4,36.); fx(t,TH,1.3); bells(t,(60,64,67,72,76,79,84,88),.44,.05); fx(t,YE[2],.24); fx(t+1.0,YE[1],.14); fx(t+2.2,YE[0],.08); t=AT["i12"]-.05; bells(t,(67,72,76,79),.28,.06)
        # alone; the dance
        a=st("alone")[0]; [fx(a+.5+.9*j,shoe_(.14,1500-120*j),.05,.3) for j in range(3)]; fx(W("j1","all alone",-.1),AW,.10); t=AT["j2"]-.45; fx(t,whoosh_(.9,260.,900.,27),.10,-.4); fx(Z_("j2")+.15,AW,.10); [add(SLOWT[0]+.3+.25*i,"bell",DSC.note(SLOWT[0]+.3+.25*i,88+(i*5)%9,slow),.10,(i%5)/2.5-1) for i in range(12)]
        t=W("j4","without",.0); fx(t,whoosh_(.7,400.,2000.,28),.16); t=W("j4","would have",-.05); bells(t,(60,64,67,72,76,79,84),.36,.05); fx(t,YE[1],.14); t=W("j4","twenty",-.1); bells(t,(74,79),.30,.06)
        a,b=st("table"); [[add(a+(b-a)/4*p+.007*j,"tick",800+16*j,.13,(j%13)/6.5-1) for j in range(0,52,2)] for p in range(4)]; [bells(a+(b-a)/4*p+.02,(65+2*p,72+2*p,77+2*p),.28,.06) for p in range(4)]
        t=W("k2","Tell us",-.05); bells(t,(72,76,79,84),.30,.06); t=AT["k3"]-.05; thud(t,1.,40.); t=Z_("k3")+.1; fx(t,YE[2],.16); bells(t,(60,64,67,72,76,79),.36,.05)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(st(k)[0]-.1,"whoosh") for k in("cloth","test","monaco","aus","ire","runner","guinea","poland","france","india","copy","all147","quiz2","lebanon","ukraine","haiti","quiz3","liberia","samoa","photo","nep2","bye")]; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+4*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.55; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.55
        return x[:n]
    def bed(s,n):
        LY=("kick","clap","hat","bass","strings","chank","lead","arp","open"); lay={k:[] for k in LY}; hits=[]; rise=[]; roll=[]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        GAME=(1.,1.,1.,1.,1.,1.,1.,0.,1.); ROOM=(.9,.7,.8,1.,.7,.7,0.,0.,.55); INFO=(.8,.45,.6,.95,.5,.5,0.,0.,.30); TEST=(0.,0.,.5,.8,.25,0.,0.,.7,.40); QUIZ=(.7,.3,.5,.9,.35,.35,0.,.2,.26); ASK_=(0.,0.,.6,.8,0.,0.,0.,.9,.50); STOP=(0.,)*8+(1.,); SOFT=(0.,0.,.3,.7,.8,.0,0.,.0,.45); at(0.,*GAME); o4=AT["o4"]-.05; talk=lambda k: at(AT[k]-.08,*INFO)
        for N,sc,a,b in STG:
            if N=="hook": at(1.28,*STOP); hits.append((W("o3","Out"),.8))
            elif N=="rule": hits.append((o4,1.1)); at(o4,*INFO); t=W("o4","only one",-.05); at(t,*SOFT); t=W("o4","out",-.02); at(t,*STOP); hits.append((t,.7))
            elif N=="wall": hits.append((a+.02,.9)); at(a,*INFO); at(AT["o6"]-.05,*GAME)
            elif N=="cloth": at(a,*INFO); at(W("n2","tablecloth",-.25),*STOP); at(AT["n3"]-.05,*ROOM)
            elif N=="test": at(a,*TEST); t=W("t2","One hundred",-.05); hits.append((t,.8)); at(t,*INFO); t=W("t3","twins",-.03); hits.append((t,.9)); at(t,*STOP)
            elif N in("r1","r2","r3","r4"): hits.append((a+.03,1.2)); at(a,*GAME); rise.append((a-1.,a,.26))
            elif N=="monaco": at(a,*INFO); t=AT["a3"]-1.2; at(t,*ROOM); talk("a3"); t=AT["a4"]-.1; at(t,*STOP); hits.append((float(DIE[IX9["mc"]]),.9))
            elif N=="aus": at(a,*INFO); at(AT["a6"]-.75,*TEST); hits.append((float(DIE[IX9["au"]]),.9)); at(float(DIE[IX9["au"]]),*ROOM)
            elif N=="mont": at(a,*ROOM); talk("a8"); [hits.append((x,.45)) for g,x,y in MONT[1:]]; at(Z_("a10"),*ROOM)
            elif N in("g1","g4","g90","g85","g80","g70","g60"):
                at(a,*INFO)
                for k in {"g1":("face",),"g4":("lie",),"g90":("90",),"g85":("85",),"g80":("80",),"g70":("70",),"g60":("60","50")}[N]: t0,t1=OUT[k]; rise.append((max(a-.3,t0-.9),t0,.28)); hits.append((t0,1.)); at(t0,*GAME); at(t1+.55,*(INFO if k!="face" else ROOM))
            elif N=="ire": at(a,*INFO); t=AT["b3"]-.1; at(t,*STOP); t=AT["b5"]-.05; hits.append((t,.6)); at(t,*INFO)
            elif N=="runner": at(a,*SOFT); t=W("b6","won gold",-.05); at(t,*INFO); t=W("b6","no flag",-.05); at(t,*STOP); t=W("b6","borrowed",-.1); at(t,*SOFT); t=W("b6","just turned",.5); hits.append((t,.8)); at(t,*ROOM); at(AT["b7"]-.05,*INFO)
            elif N=="guinea": at(a,*INFO); at(Z_("b8"),*ROOM)
            elif N=="poland": at(a,*INFO); t=AT["c4"]-.05; at(t,*STOP); roll.append((t+.2,AT["c5"]-.35,.55)); t=AT["c5"]+.05; hits.append((t,.9)); at(t,*INFO); at(Z_("c5"),*ROOM)
            elif N in("france","peru","india"): at(a,*INFO); N=="india" and at(Z_("d6"),*ROOM)
            elif N=="copy": at(a,*INFO)
            elif N in("quiz1","quiz2","quiz3"): at(a,*(GAME if N=="quiz3" else INFO)); k={"quiz1":"e3","quiz2":"f6","quiz3":"h2"}[N]; N=="quiz3" and at(AT["h1"]-.05,*ROOM); at(AT[k]-.05,*QUIZ); q0,q1=ask(sc); at(q0,*ASK_); rise.append((q1-1.2,q1,.2)); at(q1,*INFO)
            elif N=="all147": hits.append((a+.05,.9)); at(a,*INFO); t=W("e5","Now",-.05); at(t,*TEST); t=W("e5","probably",-.1); hits.append((t,.9)); at(t,*INFO)
            elif N=="lebanon": at(a,*INFO); t=W("f7","Red, white",-.1); at(t,*TEST); t=W("f7","almost",-.05); at(t,*ROOM)
            elif N=="ukraine": at(a,*INFO); t=W("f10","Three",-.2); at(t,*TEST); t=AT["f10c"]-.05; at(t,*ROOM)
            elif N=="haiti": at(a,*INFO)
            elif N=="liberia": at(a,*INFO); t=W("h4","So red",-.1); at(t,*TEST); t=W("h4","Not even",-.1); hits.append((t,.6)); at(t,*INFO)
            elif N=="samoa": at(a,*INFO)
            elif N=="seven": hits.append((a+.03,1.1)); at(a,*ROOM); talk("i1"); t=AT["i3"]-.05; at(t,*QUIZ); q0,q1=ask(sc); at(q0,*ASK_); rise.append((q1-1.4,q1,.28)); at(q1,*INFO)
            elif N=="final": at(a,*TEST); [hits.append((float(DIE[IX9[q]]),.8)) for q in LAST[:5]]; at(AT["i6"]-.05,*INFO); at(W("i7","Forty",-.3),*TEST)
            elif N=="photo": at(a,*STOP); hits.append((a+.1,.7)); t=W("i10","And out",0.); roll.append((t,W("i11","Brunei",-.12),.95))
            elif N=="win": at(a,*STOP); t=W("i11","Brunei",-.06); hits.append((t,1.5)); at(t,*GAME)
            elif N=="alone": at(a-.12,*STOP)
            elif N=="nep2": at(a,*INFO); t=W("j4","would have",-.05); hits.append((t,.9)); at(t,*ROOM)
            elif N=="table": at(a,*INFO); at(Z_("k1")+.1,*(.9,.8,.8,.95,.9,.9,.85,0.,.95))
            elif N=="bye": at(a,*INFO); t=Z_("k3")+.05; hits.append((t,1.2)); at(t,*GAME)
        L={}
        for k,v in lay.items():
            v=sorted(v); o=[]; p=0.
            for t,g in v: o+=[(t-.02,p),(t+.01,g)]; p=g
            L[k]=o
        L["slow"]=[(SL0-.02,0.),(SL0,1.),(SLOWT[1]-.5,1.),(SLOWT[1],0.)]; x=DSC.disco(s.total,L,[h for h in hits if h[0]<s.total-.05],rise,roll,slow)[:n]; x=np.pad(x,((0,max(0,n-len(x))),(0,0))); q=np.sqrt((x[:len(x)//4800*4800].reshape(-1,9600)**2).mean(1)) if len(x)%4800==0 else np.sqrt(np.array([(x[i:i+4800]**2).mean() for i in range(0,len(x),4800)])); g_=.068/max(1e-6,float(np.sqrt((q[q>.02]**2).mean()))); return np.tanh(x*g_*2.2)/2.2+s.noises(n)
    def extra_sound(s): return s.sounds()
