"""x14, sound: an order bell for every dish, a note of a climbing run and a crunch for every flag that is eaten, stamps, a cash register, a record scratch; the band in the diner (swing14.py) goes quiet for the rule, sneaks when somebody is cheating and plays two bars of reggae for Jamaica"""
from scenes14c import *
import ast,swing14 as SWG
from scipy.signal import butter,sosfilt
BAR=words.BAR; SR_=48000; assert abs(BAR-SWG.BAR)<1e-9
def _take(f,names):
    f=open(os.path.join(H14,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt); ns["bandp"]=lambda x,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),x); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,slurp_,crunch_,burp_,boing_,squeak_=_take("x07/sound7.py",["res","slurp_","crunch_","burp_","boing_","squeak_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); gong_,crowd_,creak_,thump_=_take("x12/sound12.py",["gong_","crowd_","creak_","thump_"])
KEY=[(0.,0),(TS["salad"],-2),(TS["moon"],3),(TS["star"],0),(TS["milk"],-2),(TS["ketchup"],0),(st("three")[0],3),(TS["eightw"],0),(st("why")[0],-2),(st("table")[0],0)]
def key(t): return [v for a,v in KEY if a<=t+.05][-1]
SNK=[(W("o5","And watch",-.1),TS["menu"]-.05),(AT["a7"]-.1,AT["a8"]-.1),(AT["g5"]-.1,AT["h1"]-.1),(AT["k1"]-.05,AT["k4"]-.05),(AT["l4"]-.1,AT["l8"]-.1)]
def mode(t): return "sneak" if any(a<=t<b for a,b in SNK) else "blues"
def note(t,m): return SWG.note(t,m,mode,key)
def tt_(d): return np.arange(int(d*SR_))/SR_
def obell_(f=2280.,d=1.3):
    """the bell on the counter"""
    u=tt_(d); y=sum(a*np.sin(math.tau*f*k*u+k)*np.exp(-u/c) for k,a,c in((1,1.,.42),(1.006,.5,.40),(2.74,.55,.20),(5.18,.30,.09),(8.2,.14,.05))); y+=np.random.default_rng(4).normal(size=len(u))*np.exp(-u/.0018)*.6; return (y*np.minimum(1,(d-u)/.1)*.5).astype(np.float32)
def till_():
    """lever, ching, drawer, coins"""
    u=tt_(1.7); rg=np.random.default_rng(6); n=rg.normal(size=len(u)); y=sosfilt(butter(2,(600/24000,3000/24000),"band",output="sos"),n)*(np.exp(-u/.012)+.8*np.where(u>.09,np.exp(-(u-.09)/.016),0))*1.6+np.sin(math.tau*150*u)*np.exp(-u/.03)*.7
    for a,f in((.13,2790.),(.21,3520.)): v=np.maximum(0,u-a); y+=np.where(u>=a,sum(g*np.sin(math.tau*f*k*v)*np.exp(-v/c) for k,g,c in((1,.8,.35),(2.76,.35,.14),(5.4,.15,.06))),0)
    for j in range(13): a=.42+.06*j+.02*rg.random(); f=rg.uniform(4300,7600); v=np.maximum(0,u-a); y+=np.where(u>=a,(np.sin(math.tau*f*v)+.6*np.sin(math.tau*f*1.53*v))*np.exp(-v/.035)*.28*(1-j/18),0)
    return (y*.5).astype(np.float32)
def scratch_():
    """a needle that is pushed back and forth over a record"""
    u=tt_(.62); v=np.where(u<.15,np.sin(np.pi*u/.15)*1.,np.where(u<.34,-np.sin(np.pi*(u-.15)/.19)*1.5,np.where(u<.56,np.sin(np.pi*(u-.34)/.22)*.9,0))); p=np.cumsum(v)/SR_; y=sum(np.sin(math.tau*f*p+j)*a for j,(f,a) in enumerate(((430,.8),(655,.7),(980,.6),(1470,.45),(2210,.35),(3300,.22)))); w=np.random.default_rng(3).normal(size=len(u)); y=y*np.minimum(1,abs(v)*3)+sosfilt(butter(2,(1200/24000,6500/24000),"band",output="sos"),w)*abs(v)*.9; return (np.tanh(y*.9)*np.minimum(1,(.62-u)/.03)).astype(np.float32)
def stamp_(): u=tt_(.22); rg=np.random.default_rng(9); return (np.sin(math.tau*(95*u+70*.03*(1-np.exp(-u/.03))))*np.exp(-u/.045)+sosfilt(butter(2,(700/24000,4200/24000),"band",output="sos"),rg.normal(size=len(u)))*np.exp(-u/.012)*1.2).astype(np.float32)
def glug_(n=7):
    u=tt_(.13*n+.15); y=np.zeros(len(u))
    for j in range(n): a=.13*j; v=np.maximum(0,u-a); f=260+38*j; y+=np.where((u>=a)&(v<.11),np.sin(math.tau*np.cumsum(np.where(u>=a,f*(1+1.1*v/.11),0))/SR_)*np.sin(np.pi*np.minimum(1,v/.11)),0)
    return (y*.8).astype(np.float32)
def squirt_(d=.55): u=tt_(d); y=np.random.default_rng(12).normal(size=len(u)); z=res(y,1100*np.exp(-u/.5)+300,2.5)*(.55+.45*np.sign(np.sin(math.tau*(34*u-9*u*u))))*np.minimum(1,u/.02)*np.minimum(1,(d-u)/.05); return (z/np.abs(z).max()).astype(np.float32)
def sizzle_(d=1.3): u=tt_(d); rg=np.random.default_rng(15); y=sosfilt(butter(2,(3000/24000,10500/24000),"band",output="sos"),rg.normal(size=len(u)))*.35; k=rg.random(len(u))<.0016; y+=sosfilt(butter(2,(1800/24000,9000/24000),"band",output="sos"),k*rg.uniform(2,9,len(u))); return (y*np.minimum(1,u/.03)*np.exp(-u/.6)*np.minimum(1,(d-u)/.1)).astype(np.float32)
def clink_(f=3900.,seed=1): u=tt_(.35); rg=np.random.default_rng(seed); return (sum(np.sin(math.tau*f*k*u+rg.uniform(0,6))*a*np.exp(-u/c) for k,a,c in((1,.7,.09),(1.47,.5,.07),(2.09,.5,.05),(2.9,.3,.03)))*.6).astype(np.float32)
def chomp_(): a=crunch_(1.); b=thump_(.34,46.); y=np.zeros(max(len(a),len(b)),np.float32); y[:len(a)]+=a; y[:len(b)]+=b*1.2; return y
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); CR=[crunch_(.18+.05*j,np.random.default_rng(j)) for j in range(6)]; SL=[slurp_(.30,420.+90*j,1900.,j) for j in range(4)]; YE=[crowd_(2.4+.5*j,"yeah",34+6*j,j+1) for j in range(3)]; OH=crowd_(1.3,"ooh",30,7); AW=crowd_(1.5,"aww",30,9); TH=thump_(); OB=obell_(); ST_=stamp_(); CL=[clink_(3500+420*j,j) for j in range(5)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        pops=lambda k,ws,m=67,g=.26: [(add(W(k,w,-.05),"wood",392.*2**(i/7),.42,(i%3-1)*.4),bells(W(k,w,-.03),(m+2*i,m+5+2*i),g,.05)) for i,w in enumerate(ws)]
        # countdowns
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.30,.07)
        # every order: the bell on the counter, the card, its meaning, the light that runs over the table; then the slip goes up
        own=dict(meat=(CR[1],.20),salad=(CR[4],.22),knife=(CL[2],.35),moon=(CR[2],.18),sun=(sizzle_(),.30),star=(None,0),orange=(squeak_(.2,900.),.10),milk=(glug_(),.18),blueberries=(boing_(.3),.06),ketchup=(squirt_(),.16))
        for j,d in enumerate(ORDER):
            a,b,l=CARD[d]; fx(a-.05,OB,.13); fx(a+.14,OB,.07); thud(a,.8,52.); y,g=own[d]; y is not None and fx(a+.22,y,g); bells(b,(67,72,79),.28,.05); thud(b,.6,60.); t=SCAN[j]; n=34; [add(t+.9*i/n,"tick",1300+36*i,.15,i/n*1.6-.8) for i in range(n)]; fx(t-.02,whoosh_(.8,500.,2600.,30+j),.07); fx(l-.1,whoosh_(.35,1800.,700.,50+j),.05)
            if d=="star": [add(a+.25+.045*i,"bell",note(a,84+(i*5)%12),.15,(i%5)/2.5-1) for i in range(14)]
            if d=="knife": fx(a+.36,CL[0],.30,.3)
        # every flag on its way: a whoosh is too much, a note is enough; a crunch when it arrives
        for j,(a,b) in enumerate(zip(EA,EB)):
            T=sorted((t+FLY*.92,i) for i,t in MAIN.die.items() if a-.2<=t<=b+.3); l=-9.; m=len(T); thud(a-.02,.9,44.); m>11 and fx(a-.25,slurp_(min(2.6,b-a+.4),300.,1900.,j),.15)
            for q,(t,i) in enumerate(T):
                u=q/max(1,m-1); q==0 or t-T[q-1][0]>.018 or q%2==0; add(t,"mar",note(t,60+27*u),.34 if m<30 else .24,.5)
                if t-l>=(.085 if m>20 else .05): fx(t,CR[(q*5)%6],.24 if m>20 else .30,.45); l=t
        for t,f,g in((Z_("a11")+.03,84.,.15),(EB[5]+.95,66.,.24),(EB[7]+.75,58.,.26)): fx(t,burp_(f,.5 if f<70 else .34),g,.4)
        # the beginning
        t=AT["o1"]-.25; fx(t+.0,slurp_(.5,330.,1900.,2),.14,.3); [fx(.55+.42*j,CR[j%6],.30,.4) for j in range(4)]; fx(AT["o2"]-.1,creak_(.5,74.,3),.10,.4); t=W("o3","He orders",-.05); fx(t,OB,.14); t=W("o3","even if",-.05); fx(t,squeak_(.16,1700.),.07); t=W("o3","your flag gets",.35); fx(t,chomp_(),.36,.3)
        a=st("wall")[0]; [add(a+.03+.0062*j,"tick",800+900*((j*37)%195)/195,.11,(j%15)/7.5-1) for j in range(0,195,3)]; bells(a+.05,(60,67,72,76),.30,.06); t=W("o5","Only one",-.05); thud(t,1.1,40.); bells(t,(72,79,84),.28,.06); t=W("o5","somebody",-.05); thud(t,1.,36.); fx(t,whoosh_(.9,260.,900.,7),.12); [add(W("o5","cheating",-.05)+.16*j,"wood",220-22*j,.4,0.) for j in range(3)]
        # the menu: fourteen dishes, four stamps
        a=st("menu")[0]; fx(a+.05,whoosh_(.45,400.,1500.,8),.10); bells(a+.45,(65,69,72,77),.28,.07); t=W("m1","Sorry",-.05); buzz(t,.5); [(fx(W("m1",w,.18),ST_,.42,(i-1.5)*.35),thud(W("m1",w,.18),.5,70.)) for i,w in enumerate(NO_.values())]; t=AT["m2"]-.05; fx(t,boing_(.3),.05)
        # animals
        pops("a3",("Mexico","an eagle"),67); pops("a5",("Sri Lanka","a lion","Bhutan","a dragon","Andorra","two cows"),65); t=W("a4","Hey",-.05); fx(t,creak_(.3,92.,4),.09,.4); t=W("a7","twenty-two",-.05); bells(t,(67,72),.28,.07); t=W("a7","But two",-.05); fx(t,whoosh_(.8,260.,800.,9),.10); thud(t,.9,38.); t=W("a8","Malta",-.2); bells(t,(72,76),.28,.06); fx(W("a8","Zoom",.0),whoosh_(1.1,300.,2400.,10),.12); [(bells(W("a8",w,-.05),(76+3*j,81+3*j,84+3*j),.34,.05),thud(W("a8",w,-.05),.7,50.)) for j,w in enumerate(("A horse","a dragon"))]; t=W("a9","Paraguay",-.25); bells(t,(69,72),.28,.06); t=W("a9","Turn",.0); fx(t,whoosh_(.6,1600.,350.,11),.12); t=W("a9","there's a lion",-.05); bells(t,(74,79,84),.34,.05); thud(t,.8,48.); fx(AT["a10"]-.05,AW,.07)
        # plants
        t=W("b3","Canada",-.05); fx(t,OH,.09); thud(t,1.,44.); pops("b4",("Lebanon","Cyprus","And on","nutmeg"),67); t=AT["b5"]-.05; fx(t+.5,boing_(.35),.06,.4); pops("b6",("Look at","that's only"),69); buzz(W("b6","that's only",.1),.35); t=W("b6","But inside",-.1); fx(t,whoosh_(.9,300.,2200.,12),.10); bells(W("b6","two leaves",-.05),(76,81,84),.34,.05)
        # knives, a fork and a rifle
        fx(W("c1","knife",-.05),CL[1],.30,.4); fx(W("c1","fork",-.05),CL[3],.30,.4); t=W("c2","a fork",-.05); bells(t,(72,79),.30,.06); fx(t,CL[4],.4); [(fx(W("c3",w,-.05),CL[j],.34),bells(W("c3",w,-.05),(65+3*j,72+3*j),.24,.05)) for j,w in enumerate(("a machete","two spears","a dagger"))]; t=W("c4","a rifle",-.05); thud(t,1.1,40.); fx(t,TH,.9); fx(W("c5","soup",-.05),slurp_(.4,300.,1300.,6),.10,.4)
        # moons, suns
        t=AT["d2"]-.05; buzz(t+.1,.35); pops("d3",("Türkiye","Tunisia","Pakistan","Malaysia","Algeria"),65); t=AT["d4"]-.05; fx(t,YE[0],.05,.3); bells(t,(72,76,79),.28,.06); t=AT["d5"]-.04; buzz(t,.55); t=W("d5","full moon",-.05); bells(t,(60,67,72,79,84),.34,.06); thud(t,.9,40.); fx(t+.3,AW,.05,.3); t=W("d7","Nepal",-.1); bells(t,(69,76),.28,.06); t=W("d7","five corners",-.35); [(add(t+.13*j,"wood",392*2**(j/6),.55,j/2.5-1),add(t+.13*j,"bell",note(t,69+3*j),.28,j/2.5-1)) for j in range(5)]; [bells(W("d7",w,-.05),(74+4*j,79+4*j),.30,.05) for j,w in enumerate(("a moon","a sun"))]
        t=W("e2","Japan",-.1); bells(t,(65,72,77),.30,.06); fx(W("e2","like an",-.05),sizzle_(.9),.24); pops("e3",("Eleven","North","Bangladesh","The Phil"),65); t=W("e4","And on",-.1); bells(t,(69,72),.24,.06); t=W("e4","a face",-.1); fx(t,whoosh_(.4,500.,1800.,13),.09); bells(t+.1,(76,81),.32,.06); fx(AT["e5"]-.1,creak_(.5,82.,6),.09,.4)
        # stars: 27 of them are counted
        t=W("f2","very",-.05) if "very" in "" else W("f2","big bite",-.05); thud(t,1.,38.); t=W("f3","The USA",-.1); bells(t,(65,69,72),.28,.06); t=W("f3","fifty",-.08); [add(t+.011*j,"bell",note(t,80+(j*5)%14),.10,(j%9)/4.5-1) for j in range(50)]; pops("f3",("A: China","B: Brazil","Or C"),67); t=AT["f4"]-.05; bells(t,(60,64,67,72,76,79),.34,.05); t0=W("f4","twenty-seven",-.10); [add(t0+.040*j,"mar",note(t0,62+.95*j),.30,j/13.5-1) for j in range(27)]; t=W("f4","and one",-.05); add(t,"bell",note(t,88),.34,0.); t=AT["f5"]-.05; fx(t,OH,.08); buzz(t,.35); t=W("f6","Forty",-.05); fx(t,TH,1.3); thud(t,1.2,34.); fx(t+.15,gong_(),.10)
        # orange, cheese, milk
        pops("g2",("Ireland","Ivory","Armenia"),67); t=W("g3","India",-.1); bells(t,(76,81),.30,.06); fx(t,AW,.05,.3); t=W("g4","cheese",-.05); fx(t-.08,OB,.13); fx(t+.06,OB,.07); thud(t,.8,52.); t=W("g5","no cheese",-.05); fx(t,ST_,.50); thud(t,1.,60.); fx(t+.25,squeak_(.22,1250.),.05,.2); t=AT["g6"]-.05; [add(t+.28*j,"wood",262-26*j,.34,.5) for j in range(3)]
        t=W("h2","white",-.05); thud(t,1.1,38.); fx(t,OH,.08); pops("h3",("The UK","France","Italy","Russia","Indonesia","South"),64); t=W("h4","almost",-.05); thud(t,1.2,34.); fx(t,TH,1.2); fx(t,OH,.11)
        # the guess; blueberries
        t=AT["i1"]-.05; bells(t,(60,67,72),.28,.07); t=W("i1","Which",-.05); bells(t,(64,71),.28,.07); t=W("i1","Make",-.05); thud(t,.9,44.); bells(t,(72,76,79),.30,.06); pops("i3",("Ukraine","Sweden","Colombia","Romania","Chad"),65); bells(W("i3","Chad",.05),(84,88),.26,.06)
        # eight, ketchup, the winner
        pops("j1",("Belgium","Germany","Lithuania","Guinea","Mali","Benin","the Republic","Jamaica"),62,.28); t=AT["j3"]-.05; thud(t,1.2,36.); fx(t,TH,1.1); t=W("j4","the last",-.05); bells(t,(60,67),.28,.08); t=W("j4","Jamaica",-.08); thud(t,1.3,38.); bells(t,(60,64,67,72,76,79,84,88),.44,.05); fx(t,YE[2],.20); fx(t+1.1,YE[1],.10); fx(t+.2,boing_(.5),.06,.3)
        a=st("bill")[0]; fx(a+.10,whoosh_(.4,400.,1500.,14),.09); [add(a+.35+.07*j,"tick",1500+60*j,.34,-.2) for j in range(10)]; fx(a+1.08,till_(),.24); fx(AT["j5"]-.55,burp_(50.,.6,7),.16,.4)
        # not so fast
        t=AT["k1"]-.36; fx(t,scratch_(),.34); thud(AT["k1"]-.02,1.2,36.); t=W("k1","somebody",-.05); thud(t,.8,44.); t=W("k1","cheating",-.05); thud(t,1.1,34.); fx(t,OH,.10); fx(W("k1","Look at",-.1),whoosh_(.45,400.,1500.,15),.10)
        for i,w in enumerate(("no cheese","no broccoli","no licorice","no hot")): t=W("k1",w,-.06); add(t,"wood",330*2**(-i/8),.45,(i-1.5)*.4); fx(t+.16,ST_,.50,(i-1.5)*.35); thud(t+.16,.7,64.)
        for i,w in enumerate(("Yellow","green","black","and a cross")): bells(W("k2",w,-.05),(62+3*i,69+3*i),.30,.05)
        t=W("k2","That's",-.1); bells(t,(60,64,67,72),.34,.06); [add(t+.25+.12*j+.25,"mar",note(t,72+4*j),.4,(j-1.5)*.4) for j in range(4)]; t=W("k2","Jamaica",-.05); thud(t,1.2,36.); fx(t,OH,.12); t=AT["k3"]-.05; thud(t,1.1,40.); fx(t-.05,whoosh_(.25,2400.,600.,16),.10); [add(W("k3","Who",-.05)+.24*j,"wood",294-20*j,.4,0.) for j in range(4)]
        t=AT["k4"]-.06; fx(t,YE[0],.06); t=W("k5","the secret",-.05); bells(t,(67,74),.28,.08); t=W("k5","picks",-.05); thud(t,1.,40.); t=W("k5","the winner",-.05); thud(t,1.1,36.); bells(t,(60,64,67,72,76),.34,.06)
        # three dishes
        t=W("k6","ten dishes",-.05); buzz(t,.35); t=W("k6","Three",-.05); bells(t,(67,72,79),.32,.06); thud(t,1.,42.)
        for j,t in enumerate(T3): thud(t,1.3,38.-3*j); fx(t,TH,1.3); fx(t+.12,CR[5],.46,.3); [add(t+.02+.012*i,"mar",note(t,(84 if j<2 else 88)-i*.9),.16,(i%7)/3.5-1) for i in range((40,27,10)[j])]
        t=W("k6","Jamaica",-.1); bells(t,(60,64,67,72,76,79,84),.38,.05); thud(t,1.,44.); [add(W("k6","without",-.05)+.16*j,"bell",note(t,76+4*j),.28,j-1.) for j in range(3)]
        # only eight
        t=W("l1","any",-.05); bells(t,(72,76,79),.30,.05); t=AT["l2"]; [add(t+.2+.05*j,"wood",330*2**(j/10),.34,(j%7)/3.5-1) for j in range(14)]; pops("l2",("A: all","B: about","Or C"),67); t=AT["l3"]-.05; bells(t,(60,64,67,72,76,79),.36,.05)
        t1=W("l3","I tried",-.05); t2=W("l3","Only eight",-.08); n=int((t2-t1-.45)/.05); [add(t1+.05*j,"clack",600*2**(2.*j/n),.24,(j%5)/2.5-1) for j in range(n)]; thud(t2,1.2,38.); fx(t2,OH,.10); bells(t2,(60,67,72,79),.34,.06); pops("l3",("Jamaica","Ukraine","Nigeria","Morocco","Bangladesh","Albania","Armenia","Bhutan"),60,.28)
        t=W("l3b","Albania",-.05); bells(t,(72,76),.28,.06)
        for j,t in enumerate(TA):
            fx(t-.05,OB,.13,-.2); D_=sorted(q+FLY*.92 for i,q in WALA.die.items() if EA2[j][0]-.2<=q<=EA2[j][1]+.2); l=-9.; len(D_)>20 and fx(EA2[j][0]-.2,slurp_(1.4,300.,2000.,j+5),.15)
            for q,z in enumerate(D_):
                if z-l>=.04: add(z,"mar",note(z,62+24*q/max(1,len(D_)-1)),.24,.4); q%2==0 and fx(z,CR[(q*5)%6],.26,.45); l=z
        t=W("l3c","Done",-.1); thud(t,1.2,40.); bells(t,(60,64,67,72,76,79,84),.40,.05); fx(t,YE[1],.12)
        # the USA and Poland
        a=st("why")[0]; bells(a+.05,(65,69),.26,.06); t=W("l5","Poland",-.08); bells(t,(62,69),.30,.07); thud(t,.9,44.)
        for w,n_ in(("red and",0),("white, and",0),("red and",1),("white, too",0),("blue",0),("stars",0)): t=W("l7",w,-.05,n_); add(t,"wood",392.,.45,.4 if n_==0 and w!="blue" and w!="stars" else -.4); bells(t,(72,76),.20,.05)
        t3=W("l7","So every",-.05); t4=W("l7","As long",-.05)
        for q,both in((t3+.55,1),(t3+1.75,1),(t4-.05,0)): fx(q+.06,chomp_(),.40 if both else .30,0. if both else -.4); thud(q+.08,.9,46.)
        bells(W("l7","Poland is",-.05),(67,72,79),.32,.06); t=AT["l8"]-.05; bells(t,(72,76,79),.30,.05); fx(t,YE[0],.05,.3); t=AT["l9"]-.05; buzz(t,.55); pops("l9",("Indonesia","Monaco","Austria","Peru"),64); t=W("l9","They all",-.05); [bells(t+.15*j,(74+3*j,79+3*j),.24,.05) for j in range(3)]; t=W("l10","some flags",-.05); bells(t,(65,72,77),.30,.08); fx(t,slurp_(.35,420.,900.,8),.06,.4)
        for p,q in(("Finland","Greece"),("Estonia","Botswana"),("The USA","North Korea")): add(W("l10",p,-.05),"wood",349.,.5,-.5); add(W("l10",q,-.05),"wood",440.,.5,.5); bells(W("l10",q,.05),(72,76,79),.26,.08)
        # the table, the end
        a,b=st("table"); [[add(a+(b-a)/3*p+.006*j,"tick",800+14*j,.13,(j%17)/8.5-1) for j in range(0,65,2)] for p in range(3)]; [bells(a+(b-a)/3*p+.02,(65+2*p,72+2*p,77+2*p),.28,.06) for p in range(3)]; q=Z_("n1")+.6; [add(q+.45*j,"tick",1000.,.16,0.) for j in range(int((b-q-.3)/.45))]
        a=st("save")[0]; fx(a,whoosh_(.4,400.,1500.,17),.09); t=W("n2","Invent",-.08); [(add(t+.35+.45*j,"wood",392*2**(j/5),.5,-.4),bells(t+.38+.45*j,(69+3*j,76+3*j),.28,.05)) for j in range(3)]; t=W("n2","write it",-.05); bells(t,(72,79),.28,.06); t=AT["n4"]-.05; thud(t,1.,46.); bells(t,(60,67,72,76,79,84),.36,.06); t=W("n4","Or he",-.05); [(thud(t+.50*j,1.2,44.-3*j),fx(t+.50*j,TH,.9)) for j in range(4)]; fx(t+.3,slurp_(1.5,200.,1500.,9),.16); fx(JAW,chomp_(),.55); fx(JAW+.02,TH,1.5)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(st(k)[0]-.1,"whoosh") for k in("quiz1","match","guilty","three","quiz2","winners","albania","why","same","table")]; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+4*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.55; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.55
        return x[:n]
    def bed(s,n):
        LY=("bass","ride","snap","keys","vibes","drums"); lay={k:[] for k in LY}; hits=[]; rise=[]; roll=[]; skank=[(0.,0.)]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        GAME=(1.,1.,.7,1.,1.,1.); INFO=(.9,.7,.6,.75,.45,.35); SOFT=(.8,.45,0.,.6,.6,.1); SNEAK=(1.,0.,1.,.55,.8,0.); STOP=(0,0,0,0,0,0); HUSH=(.55,0,.35,.0,.0,.0); ASK_=(.85,.0,.8,.0,.0,.0); at(0.,*GAME); bar=lambda t: BAR*math.ceil(t/BAR-.02)
        for N,sc,a,b in STG:
            if N=="wall": hits.append((a+.02,.9)); at(a,*INFO); t=W("o5","And watch",-.1); at(t,*STOP); hits.append((W("o5","somebody",-.05),.7)); at(W("o5","somebody",-.05),*SNEAK)
            elif N=="menu": at(a,*INFO); at(W("m1","Sorry",-.05),*HUSH); at(AT["m2"]-.1,*SOFT)
            elif N.startswith("r_"): k=N[2:]; at(a,*HUSH); at(CARD[k][1]-.03,*INFO)
            elif N=="g_meat": at(a,*INFO)
            elif N=="hide": at(a,*INFO); at(AT["a7"]-.1,*SNEAK); q0,q1=ask("meat"); at(q0,*ASK_); at(q1,*SOFT)
            elif N=="malta": at(a,*SOFT); t=W("a8","a dragon",-.05); hits.append((t,.7)); at(t,*INFO)
            elif N=="para": at(a,*INFO)
            elif N.startswith("e_"):
                k=N[2:]; j=ORDER.index(k); t0,t1=EA[j],EB[j]
                if k=="ketchup": at(a,*STOP); roll.append((t0+.3,AT["j4"]-.1,1.25))
                else: d=min(1.1,t0-a+.2); rise.append((max(a-.2,t0-1.),t0,.28)); hits.append((t0,1.)); at(t0,*GAME); at(t1+.75,*(SOFT if k in("meat","star","milk") else INFO))
            elif N=="palau": at(a,*INFO); t=AT["d5"]-.04; at(t,*HUSH); t=W("d5","full moon",-.05); hits.append((t,.8)); at(t,*INFO)
            elif N=="quiz1": at(a,*INFO); q0,q1=ask(sc); at(q0,*ASK_); at(q1,*INFO); at(AT["f5"]-.1,*HUSH)
            elif N=="cheese": at(a,*HUSH); t=AT["g5"]-.1; at(t,*STOP); at(AT["g6"]-.1,*SNEAK)
            elif N=="guess": at(a,*SOFT); at(W("i1","Which",-.05),*SNEAK); q0,q1=ask(sc); at(q0,*ASK_); rise.append((q1-1.5,q1,.3))
            elif N=="eight": at(a,*INFO); at(W("j1","Jamaica",-.05),*GAME)
            elif N=="win": t=a+.02; hits.append((t,1.1)); at(a,*STOP); t=W("j4","Jamaica",-.08); hits.append((t,1.4)); at(t,*GAME)
            elif N=="bill": at(a,*SOFT)
            elif N=="stop": at(AT["k1"]-.36,*STOP); at(AT["k1"]+1.,*HUSH); at(W("k1","Look at",-.1),*SNEAK)
            elif N=="match": at(a,*SNEAK); t=W("k2","That's",-.1); rise.append((t,W("k2","Jamaica",-.05),.4)); hits.append((W("k2","Jamaica",-.05),1.2)); at(W("k2","Jamaica",-.05),*STOP)
            elif N=="guilty": at(a,*STOP); t=bar(AT["k4"]-.3); skank+=[(AT["k4"]-.07,0.),(AT["k4"]-.06,1.)]; z=W("k5","whoever",-.1); skank+=[(z-.01,1.),(z,0.)]; at(z,*HUSH); t=W("k5","the winner",-.05); hits.append((t,1.1)); at(t,*GAME)
            elif N=="three": at(a,*INFO); t=T3[0]; at(t-.3,*STOP); rise.append((t-1.,t,.3)); [hits.append((q,1.1)) for q in T3]; t=W("k6","Jamaica",-.1); at(t,*INFO); hits.append((t,.9))
            elif N=="quiz2": at(a,*GAME); at(AT["l2"]-.05,*INFO); q0,q1=ask(sc); at(q0,*ASK_); at(q1,*INFO)
            elif N=="winners": t1=W("l3","I tried",-.05); t2=W("l3","Only eight",-.08); at(a,*INFO); at(t1,.9,1.,.6,0.,0.,.9); rise.append((t1+.5,t2,.4)); hits.append((t2,1.2)); at(t2,*INFO)
            elif N=="albania": at(a,*INFO); at(AT["l3c"]-.1,.9,.6,.5,.4,0.,.6); at(TA[1],*GAME); t=W("l3c","Done",-.1); hits.append((t,1.2))
            elif N=="why": at(a,*SNEAK); at(W("l7","So every",-.05),*HUSH); [hits.append((W("l7","So every",-.05)+q,.55)) for q in(.63,1.83)]; at(W("l7","Poland is",-.05),*INFO)
            elif N=="same": at(a,*GAME); at(AT["l9"]-.05,*INFO)
            elif N=="taste": at(a,*SOFT)
            elif N=="table": hits.append((a+.02,.8)); at(a,.9,.8,.6,.9,1.,.5)
            elif N=="save": at(a,*GAME); t=W("n4","Or he",-.05); at(t,*STOP); rise.append((t,JAW,.5)); hits.append((JAW,1.3))
            else: at(a,*INFO)
        for k in LY: z=sorted(lay[k],key=lambda q:q[0]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=SWG.band(s.total,dict(lay,skank=skank),[h for h in hits if h[0]<s.total-.05],mode,key,rise,roll)[:n]; x=np.pad(x,((0,max(0,n-len(x))),(0,0))); g_=.056/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g_*2.2)/2.2+s.noises(n)
