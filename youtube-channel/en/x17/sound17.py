"""x17, sound: every cookie crunches when the teeth close (big states crunch lower), cows moo, chocolate pours, cookies are dunked; a wood block for every badge; the barn band (hoedown17.py) changes its song with the rules and holds back while somebody talks"""
from scenes17c import *
import ast,hoedown17 as HD,words
from scipy.signal import butter,sosfilt
HX=os.path.dirname(os.path.abspath(__file__)); SR_=48000; BAR=HD.BAR; BEAT=HD.B
def _take(f,names,more={}):
    f=open(os.path.join(HX,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt,**more); ns["bandp"]=lambda x,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),x); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,boing_,squeak_,burp_,slurp_,honk_=_take("x07/sound7.py",["res","boing_","squeak_","burp_","slurp_","horn_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); crowd_,thump_=_take("x12/sound12.py",["crowd_","thump_"]); crunch_,=_take("x07/sound7.py",["crunch_"],dict(res=res)); tt_,stamp_,clink_=_take("x14/sound14.py",["tt_","stamp_","clink_"],dict(res=res))
bpf=lambda y,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),y)
STY=[(0.,"hoe"),(54.,"waltz"),(70.,"hoe"),(178.,"fife"),(194.,"hoe"),(246.,"road"),(266.,"hoe"),(278.,"tense"),(st("win")[0]-.02,"hoe")]
def style(t): return [s for a,s in STY if a<=t+.011][-1]
def start(t): return float([a for a,s in STY if a<=t+.011][-1])
KEYS=((0.,0),(120.,2),(178.,0),(246.,0),(st("win")[0]-.05,2))
def key(t): return [v for a,v in KEYS if a<=t+.05][-1]
def note(t,m): return HD.note(t,m,style,key,start)
def moo_(f=118.,d=1.1,seed=0):
    """a cow"""
    u=tt_(d); v=u/d; f0=f*(.80+.34*np.sin(np.pi*np.minimum(1,v*1.05))**.8-.12*v)*(1+.012*np.sin(math.tau*6.3*u)); p=math.tau*np.cumsum(f0)/SR_; s=sum(np.sin(k*p+k*.7)/k**.8 for k in range(1,26)); op=np.clip((v-.16)/.20,0,1)*np.clip((1-v)/.18,0,1); y=bpf(s,110,330)*.9+bpf(s,420,760)*op*1.3+bpf(s,980,1500)*op*.55+bpf(s,2200,3000)*op*.14; y+=bpf(np.random.default_rng(seed).normal(size=len(u)),300,1800)*.05*op; e=np.minimum(1,u/.09)*np.minimum(1,(d-u)/.16); return (y*e/max(1e-6,np.abs(y*e).max())).astype(np.float32)
def pour_(d=2.,seed=3):
    """something thick runs into something else"""
    n=int(d*SR_); u=np.arange(n)/SR_; rg=np.random.default_rng(seed); y=bpf(rg.normal(size=n),260,900)*.10*(.7+.3*np.sin(math.tau*3.1*u))
    for t in np.sort(rg.uniform(0,d-.09,int(26*d))): L=int(rg.uniform(.035,.085)*SR_); w=np.arange(L)/SR_; f=rg.uniform(260,780); z=np.sin(math.tau*(f*w+f*rg.uniform(1.5,4.)*w*w))*np.sin(np.pi*np.arange(L)/L)**1.4; i=int(t*SR_); y[i:i+L]+=z*rg.uniform(.15,.55)
    return (y*np.minimum(1,u/.15)*np.minimum(1,(d-u)/.25)).astype(np.float32)
def splash_(seed=5):
    n=int(.9*SR_); u=np.arange(n)/SR_; rg=np.random.default_rng(seed); y=bpf(rg.normal(size=n),420,2600)*np.exp(-u/.09)*1.1+bpf(rg.normal(size=n),2600,9000)*np.exp(-np.maximum(0,u-.02)/.16)*.35+np.sin(math.tau*(150*u+55*.05*(1-np.exp(-u/.05))))*np.exp(-u/.07)*.7
    for j in range(9): t=.14+.07*j+rg.uniform(0,.03); L=int(.05*SR_); w=np.arange(L)/SR_; f=rg.uniform(500,1500); i=int(t*SR_); L=min(L,n-i); y[i:i+L]+=(np.sin(math.tau*(f*w+f*5*w*w))*np.sin(np.pi*w/.05))[:L]*.28*(1-j/10)
    return y.astype(np.float32)
def motor_(d=5.,seed=6): u=tt_(d); f=54+22*np.minimum(1,u/1.2)+5*np.sin(math.tau*.5*u); p=np.cumsum(f)/SR_; fr=p%1; y=np.exp(-fr*6.)*np.sin(math.tau*fr*3.)+.5*np.exp(-((p*.5)%1)*7.); n=np.random.default_rng(seed).normal(size=len(u)); return ((bpf(y,45,700)*.9+bpf(n,200,1200)*.05)*np.minimum(1,u/.25)*np.minimum(1,(d-u)/.5)).astype(np.float32)
def gulp_(s=1.): d=.20+.22*s; u=tt_(d); f=(330-190*s)*(1+1.1*np.exp(-((u-d*.55)/(.05+.03*s))**2)); p=math.tau*np.cumsum(f)/SR_; return ((np.sin(p)+.35*np.sin(2*p))*np.sin(np.pi*u/d)**.8*(.45+.55*s)).astype(np.float32)
def shimmer_(d=1.2): u=tt_(d); y=np.zeros(len(u)); rg=np.random.default_rng(8); [y.__iadd__(np.where(u>=a,np.sin(math.tau*f*(u-a))*np.exp(-np.maximum(0,u-a)/.16),0)*.20) for a,f in zip(np.linspace(0,d*.6,16),2093*2**(rg.integers(0,24,16)/12.))]; return y.astype(np.float32)
def _ar(z): z=np.array(z); return abs(float(np.dot(z[:,0],np.roll(z[:,1],-1))-np.dot(z[:,1],np.roll(z[:,0],-1))))/2
AREA={q:sum(_ar(z) for z in G17[q]["rings"]) for q in G17}; AMX=max(AREA.values()); WHO={e[0]:e[1] for e in words.lines()}; LINE={e[0]:e[3] for e in words.lines()}
class Sound:
    VG={k:1.04 if len(LINE[k])<36 else 1.02 for k in WHO if WHO[k]=="B"}
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); YE=[crowd_(2.2+.5*j,"yeah",32+6*j,j+1) for j in range(3)]; AW=crowd_(1.6,"aww",26,9); OH=crowd_(1.2,"ooh",26,7); ST_=stamp_(); TH=thump_(); MO=[moo_(112*2**(j/9),1.0+.12*(j%3),j) for j in range(5)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        pops=lambda k,ws,m=67,g=.26: [(add(W(k,w,-.05),"wood",392.*2**(i/7),.42,(i%3-1)*.4),bells(W(k,w,-.03),(m+2*i,m+5+2*i),g,.05)) for i,w in enumerate(ws)]
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.30,.07)
        # every bite; Florida goes first and comes back
        for j,(a,q,p) in enumerate(s.bites(0.)): z=min(1.,(AREA[q]/AMX)**.33); fx(a-.03,crunch_(.35+.65*z if q not in BITES else 1.,np.random.default_rng(j+3)),.50+.16*z,(.12,-.05)[j%2]); thud(a,.40+.6*z,58-16*z); p>=1. and add(a+.05,"mar",note(a,79-(j*5)%13),.22,.3)
        for r,(q0,q1) in EAT.items(): L=sorted(ARR[q] for q in G17 if q in DEP and q0-.01<=DEP[q][0]<q1); [fx(a-.42,whoosh_(.40,420.,1500.,int(a*7)%9),.07,-.2) for a in(L if len(L)<14 else L[::2])]; L and fx(L[-1]+.16,gulp_(.9),.20)
        fx(.62,crunch_(1.,np.random.default_rng(1)),.42); thud(.62,1.2,42.); fx(0.,whoosh_(.55,500.,1900.,2),.16); t=W("o3","Florida",-.02); fx(t-.10,burp_(80.,.45),.36); fx(t+.06,whoosh_(.5,1700.,420.,4),.16); fx(t+.62,TH,.8,.2); fx(t+.62,ST_,.3)
        for j,w in enumerate(("The United","Plates","of Amer")): t=W("o2",w,-.05); thud(t,.6+.3*(j==1),48.); bells(t,(60+5*j,67+5*j),.24,.05)
        t=W("o3","States",-.05); fx(t,ST_,.55); thud(t,1.,42.); t=AT["o4"]; fx(t+1.2,AW,.03); bells(W("o5","Fifty",-.05),(67,72),.28,.05); [(add(W("o5","Nine",.05)+.07*i,"wood",330*2**(i/9),.36,i/4-1),add(W("o5","Nine",.05)+.07*i,"mar",note(12.,62+2*i),.22,i/4-1)) for i in range(9)]; [add(W("o5","If a")+.10*i+.12,"tick",1200+60*i,.22,i/4-1) for i in range(9)]; t=W("o5","it gets",-.02); fx(t+.15,gulp_(.8),.22); t=W("o5","only one",-.05); bells(t,(67,72,76,79),.34,.06); thud(t,1.,44.); fx(t+.15,shimmer_(1.1),.20)
        a=st("wall")[0]; [add(a+.06+.014*j,"tick",800+900*((j*37)%50)/50,.12,(j%10)/5-1) for j in range(50)]; t=W("o6","Texas",-.05); fx(t+.18,ST_,.45,-.2); bells(t+.2,(74,79),.26,.06); [add(Z_("o6")+.35+.5*j,"tick",1100.,.22,0.) for j in range(4)]
        # the nine calls
        for n in range(1,10): a=st("r%d"%n)[0]; fx(a+.02,whoosh_(.55,260.,1300.,n),.14); [add(a+.22+.05*j,"wood",300*2**(j/max(3,n)),.26,(j%3-1)*.4) for j in range(n)]; bells(a+.28+.05*n,(67,74,79),.24,.05)
        # rule 1
        [(fx(W("a2",w,-.10),whoosh_(.3,500.,1500.,j),.08,-.4),bells(W("a2",w,-.04),(64+5*j,71+5*j),.26,.06)) for j,w in enumerate(("Alaska","Hawaii"))]; t=AT["a3b"]; fx(t-.05,whoosh_(.7,240.,1100.,5),.16,-.2); [(fx(W("a3b",w,-.06),ST_,.30,.3),thud(W("a3b",w,-.06),.7,50-5*j)) for j,w in enumerate(("Texas","California","Montana"))]; t=W("a5","New",-.05); bells(t,(72,79),.28,.07); fx(t,squeak_(.2,900.),.06,.3); t=W("a5","one is",-.05); bells(t,(67,72,76),.28,.06)
        # rule 2: cows
        t=AT["b1"]; fx(W("b1","cows",.45),MO[0],.17,.2); t=W("b2","Twelve",-.05); [add(t+.055*j,"wood",260*2**(j/14),.26,(j%6)/3-1) for j in range(13)]; fx(t+.35,MO[2],.13,-.3); fx(t+.75,MO[3],.10,.3); t=W("b3","thirty",-.10); [add(t+.022*j,"tick",1300-14*j,.13,(j%8)/4-1) for j in range(32)]; t=W("b3","Texas",-.05); bells(t,(67,71,74,79),.32,.06)
        t=W("b4","almost",-.05); [(add(t+.16*j,"wood",290*2**(j/7),.34,(j%3)-1),) for j in range(4)]; fx(t+.5,MO[1],.15,.2); t=W("b4","every",-.05); add(t,"mar",note(t,79),.34,0.); t=AT["b5"]; [fx(t+.05+.13*j,MO[j%5],.045,(j%5)/2-1) for j in range(7)]; bells(W("b5","Nine",-.05),(64,71),.26,.06); t=W("b5","over",.20); fx(t,MO[4],.10,-.2); fx(AT["b7"]-.05,boing_(.5),.13); bells(W("b7","donut",-.05),(72,76,79,84),.28,.05)
        # rule 3: one lake
        t=AT["c2"]; fx(t,splash_(2),.11,-.1); bells(W("c2","Lake",-.05),(60,67,72),.28,.07); t=W("c3","twenty",-.45); [add(t+.045*j,"mar",note(t,60+j),.28,(j%5)/2.5-1) for j in range(20)]; bells(W("c3","twenty",.0),(79,84),.30,.05); t=AT["c4"]; fx(t+.1,whoosh_(.5,300.,1000.,7),.10); thud(W("c4","smaller",-.05),.7,50.); t=W("c5","South",-.1); fx(t,whoosh_(.5,900.,300.,8),.10); t=W("c5","one",-.05); bells(t,(72,76,79),.34,.06); fx(t,OH,.05)
        # four colors
        [(add(W("d1","two neighbors",-.05)+.16*j,"mar",note(t,67+2*j),.26,(j%4)/2-.8),) for j in range(8)]; pops("d1",("A: four","B: seven","Or C"),67); t=AT["d2"]-.05; bells(t,(60,64,67,72,76,79),.36,.05); fx(t,YE[0],.06); t=W("d2","And that",-.05); [add(t+.10+.0125*j,"tick" if j%3 else "mar",900+6*j if j%3 else note(t,60+(j*7)%26),.13,(j%15)/7.5-1) for j in range(110)]; t=W("d2","one hundred",-.05); fx(t,ST_,.5); thud(t,1.1,40.); fx(t,OH,.07)
        q=np.sort(s.pieces())+.48; [add(float(x),"wood" if j%2 else "mar",(300+5*(j%23)) if j%2 else note(float(x),84-(j*3)%20),.15,.3) for j,x in enumerate(q)]; fx(q[0]-.5,whoosh_(q[-1]-q[0]+.8,240.,900.,12),.20,.2); [fx(float(q[0]+.35*j),crunch_(.5,np.random.default_rng(50+j)),.22,.2) for j in range(8)]; fx(q[-1]+.10,gulp_(1.),.32)
        # rule 4: chocolate
        t=W("e2","pours",-.1); fx(t,pour_(W("e2","Then it")-t+.1,3),.30,-.1); a,b=W("e2","Then it"),E_("e2","sea"); fx(a-.05,pour_(b-a+.4,4),.34,.1); [add(a+(b-a)*(j/12)**.9,"mar",note(a,86-2*j),.20,-.3+.05*j) for j in range(13)]; [add(W("e2","so small",-.35)+.45*i+.36*j,"tick",1400.-200*(j%2),.15,-.1) for i in range(3) for j in range(4)]; t=b; fx(t,splash_(6),.10,.1); t=AT["e3"]; [add(t+.10+.08*j,"wood",230*2**(j/8),.28,(j%3)-1) for j in range(10)]; buzz(W("e3","Iowa",.1),.4); t=W("e4","Missouri"); [add(t+.05*j,"mar",note(t,64+2*j),.22,(j%3)-1) for j in range(8)]; t=W("e4","Tennessee"); [add(t+.05*j,"mar",note(t,66+2*j),.22,(j%3)-1) for j in range(8)]; fx(AT["e5"]-.1,AW,.05)
        # rule 5: one tower
        a=AT["f2"]; [add(a+.05*j,"mar",note(a,55+2*j),.22,-.6) for j in range(15)]; t=W("f2","two thousand",-.1); bells(t,(79,83),.28,.06); fx(t,whoosh_(.5,500.,1900.,3),.08,.2); t=AT["f3"]; fx(t,whoosh_(.6,160.,500.,5),.20,.2); thud(t+.35,.9,40.); t=AT["f4"]; fx(t,boing_(.35),.10); fx(t+.02,squeak_(.18,1100.),.06); t=W("f4","three",-.05); bells(t,(64,60),.28,.10); [(add(AT["f6"]+.05+.07*j,"wood",250*2**(j/10),.28,j/8-1),add(AT["f6"]+.05+.07*j,"mar",note(AT["f6"],58+2*j),.16,j/8-1)) for j in range(16)]; t=W("f6","Five",-.05); thud(t,.8,46.); bells(t,(67,71,74),.28,.06); fx(AT["f7"]-.05,OH,.04)
        # rule 6: thirteen stars
        t=W("g2","these",-.05); [add(t+.06*j,"bell",note(t,67+2*j),.17,(j%5)/2.5-1) for j in range(13)]; t=W("g2","Seven",-.05); [add(t+.05*j,"wood",300-16*j,.26,(j%3)-1) for j in range(7)]; t=AT["g3"]; fx(t+.35,boing_(.4),.10,.3); t=W("g4","Apple",-.12); fx(t,shimmer_(.8),.22,.2); bells(t,(72,76,79),.28,.05)
        # ten are left, the letter Q
        a=st("ten")[0]; fx(a+.05,whoosh_(.7,260.,900.,4),.14); [add(a+.55+.05*j,"mar",note(a,60+2*j),.26,j/5-1) for j in range(10)]; t=W("h1","Which",-.05); thud(t,.9,44.); pops("p1",("A: J","B: Q","Or C"),67); t=AT["p2"]-.05; bells(t,(60,64,67,72,76,79),.36,.05); fx(t,YE[0],.06); t=W("p2","with",-.05); [add(t+.015*j,"tick",800+30*j,.16,(j%10)/5-1) for j in range(26)]; t=W("p3","Quebec",-.05); bells(t,(74,70),.22,.12); t=W("p4","Canada",-.1); fx(t,ST_,.45); thud(t,.9,44.); buzz(t+.1,.35)
        # rule 7: three times ah
        t=AT["i2"]; fx(t,whoosh_(1.0,160.,420.,6),.16); [(bells(W("i4",w,-.05),(67+2*j,74+2*j),.26,.06),) for j,w in enumerate(("Arizona","Nevada","California"))]; t=W("i5","Twenty",-.05); [add(t+.10+.03*j,"wood",280*2**(j/12),.20,(j//7)-1.) for j in range(21)]; t=W("i5","That's",-.05); [add(t+.20+.045*j,"mar",note(t,84-j),.18,.3) for j in range(21)]; fx(t+1.5,gulp_(.8),.26)
        # rule 8: the road
        t=AT["j2"]-.05; bells(t,(60,67,72),.28,.07); t=W("j2","one hundred",-.05); fx(t,YE[1],.12); [fx(t+.05+.11*j,ST_,.15,(-.5,.5)[j%2]) for j in range(4)]; a=W("j2","It goes",-.1); b=E_("j2","states",.05); fx(a,motor_(b-a+.5,6),.36,.2); fx(a+.12,honk_(.16),.10,.3); fx(a+.34,honk_(.28),.10,.3); [add(a+(b-a)*p,"bell",note(a,67+3*j),.24,.6-.17*j) for j,p in enumerate((0.,.17,.33,.36,.52,.60,.75,.91))]; t=W("j3","New Mexico",-.05); thud(t,.8,48.); bells(t,(64,71),.26,.06); t=W("j3","and",-.05); buzz(t+.15,.4); fx(AT["j4"]-.05,AW,.05,-.3); fx(AT["j5"]-.35,burp_(70.,.8),.42)
        # rule 9: milk
        t=W("k2","ocean",-.35); fx(t,whoosh_(.45,300.,900.,8),.14); fx(t+.25,clink_(3100,2),.20); fx(W("k2","dunked",-.05),splash_(7),.16); [fx(DEP[q][0]+.36*DEP[q][1],splash_(10+j),.34) for j,q in enumerate(("OR","WA","ME"))]; t=AT["k3"]-.05; thud(t,1.1,40.); bells(t,(60,67,72),.32,.07); fx(t,OH,.06)
        # the last two
        [(fx(t,ST_,.45),thud(t,1.1,40.)) for t in(W("l1","Colorado",-.05),W("l1","Utah",-.05))]; t=W("l1","They meet",-.05); bells(t+.1,(71,76),.26,.1); [add(W("l1","four states",-.05)+.12*j,"mar",note(t,64+3*j),.28,(j%2)-.5) for j in range(4)]; a=st("norule")[0]; [add(a+.03*j,"wood",300+30*j,.22,j/4-1) for j in range(9)]; [add(W("l1b","no more",-.05)+.03*j,"wood",500-34*j,.24,j/4-1) for j in range(9)]; t=W("l1b","who",-.05); thud(t,1.2,38.)
        t=W("l2","bite",-.3); bells(t,(69,75),.24,.12); t=W("l3","Wyoming",-.05); fx(t,whoosh_(.5,300.,1000.,9),.12); bells(t+.1,(62,69),.28,.07); fx(W("l3","corner",-.1),crunch_(.6,np.random.default_rng(31)),.26); t=W("l3","eighteen",-.05); thud(t,.9,44.); fx(AT["l4"]-.05,squeak_(.28,420.),.10,.3); buzz(AT["l4"]-.02,.45)
        t=st("win")[0]; fx(t,YE[2],.28); fx(t+.9,YE[1],.18); fx(t+2.,YE[0],.09); bells(t+.05,(60,64,67,72,76,79,84,88),.38,.05); fx(AT["l5"]-.1,shimmer_(1.3),.26); [fx(t+.05+.16*j,ST_,.14,(-.6,.6,-.2,.3)[j%4]) for j in range(6)]; bells(W("l6","somebody",-.05),(67,74),.24,.07)
        # every order
        a=st("again")[0]; fx(a,TH,.7); bells(W("q1","rematch",-.05),(67,71,74),.28,.06); t=W("q1","change",-.05); [(fx(t+.34*j,whoosh_(.28,500.,1500.,j%5),.055,(-.4,.4)[j%2]),[add(t+.34*j+.05*i,"wood",380+44*((i*5+j)%9),.16,i/4-1) for i in range(5)]) for j in range(int((st("orders")[0]-t)/.34))]; bells(W("q1","Texas",-.05),(72,79),.28,.06); t=W("q2","three",-.05); fx(t,ST_,.55); thud(t,1.2,38.); fx(t,OH,.07)
        a=st("orders")[0]; z=AT["q3"]-.05; n=int((z-a)/.035); [add(a+.035*j,"tick",800+900*j/n,.17,(j%8)/4-1) for j in range(n)]; [add(a+.14*j,"mar",note(a,60+(j*5)%24),.17,(j%4)/2-.8) for j in range(int((z-a)/.14))]; bells(z,(67,72,76,79,84),.36,.05); thud(z,1.1,40.); [thud(W("q3",w,-.04),.7,48.) for w in("Every","single","time")]; buzz(AT["q4"]-.05,.3); a=st("why")[0]; [add(t_+.025*j,"tick",1100.+50*j,.16,j/4-1) for t_ in(a+.08,W("q5","no rule",-.05),W("q5","no rule",.2)) for j in range(9)]; bells(W("q5","no rule",-.05),(67,74,79),.28,.06)
        # the six and the table
        t=W("m1","These",-.05); [add(t+.10*j,"wood",300*2**(-j/9),.30,(j%3)-1.) for j in range(6)]; t=W("m1","four",-.05); [add(t+.05*j+.04*i,"wood",240+40*j,.15,(i%3)-1.) for i in range(6) for j in range(4)]; a=st("table")[0]; [add(a+.07+.012*j,"tick",800+12*j,.15,(j//10)/2.5-1) for j in range(50)]; bells(W("m2","Find",-.05),(67,72,76),.28,.06); t=AT["n1"]-.05; bells(t,(67,74),.24,.07); bells(W("n1","comments",-.3),(72,76,79),.30,.06); m=AT["n2"]; fx(Z_("n2")+.15,burp_(76.,.5),.16); [add(m+o,"mar",note(m,67+4*j),.30,j-1.) for j,o in enumerate((.4,.8,1.2))]
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(st(k)[0]-.1,"whoosh") for k in("rule","wall","bigak","dakota","quiz1","ten","quiz2","noq","aah","duel","bite","again","orders","why","unlucky","table","bye")]; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+4*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.62; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.62
        return x[:n]
    def bed(s,n):
        LY=("drums","bass","banjo","lead","fiddle","chop","think","pulse","open"); lay={k:[] for k in LY}; hits=[]; rise=[]; roll=[]; fan=[]; M_=[]
        at=lambda t,v: M_.append((t,v)); GAME=(1.,1.,1.,1.,1.,1.,0.,0.,1.); EATS=(.9,.9,.75,.60,.60,.75,0.,0.,.9); ROOM=(.85,.9,.85,.75,.55,.85,0.,0.,.70); INFO=(.55,.8,.62,.30,.25,.55,0.,0.,.34); QUIZ=(.2,.5,0.,0.,0.,.3,.8,0.,.42); ASK_=(0.,.2,0.,0.,0.,0.,1.,.5,.85); STOP=(0.,)*8+(1.,)
        at(0.,STOP); at(.60,GAME); hits.append((.62,.7))
        for e in words.SEQ:      # everybody who talks gets a quiet band
            if e[0] in AT: at(AT[e[0]]-.08,INFO); at(Z_(e[0])+.06,ROOM)
        for r,(a,b) in EAT.items(): at(a-.02,EATS); at(b+.02,GAME)
        for N,sc,a,b in STG:
            if N[0]=="r" and N[1:].isdigit(): at(a-.20,STOP); at(a+.02,ROOM); hits.append((a+.02,.9)); roll.append((a-.50,a-.02,.35))
            elif N in("quiz1","quiz2"): k=dict(quiz1="d1",quiz2="p1")[N]; at(a,QUIZ); at(AT[k]-.07,QUIZ); at(Z_(k)+.061,QUIZ); q0,q1=ask(sc); at(q0,ASK_); rise.append((q1-1.2,q1,.16)); at(q1,INFO); hits.append((q1+.02,.5))
            elif N=="ten": hits.append((a+.02,.8)); at(W("h1","Choose",-.06),QUIZ); at(Z_("h1")+.061,QUIZ); q0,q1=ask(sc); at(q0,ASK_); rise.append((q1-1.2,q1,.18)); at(q1,INFO)
            elif N=="duel": at(a-.22,STOP); at(a+.02,INFO); hits.append((a+.02,1.))
            elif N=="norule": at(a,STOP); at(AT["l1b"]-.079,STOP); at(W("l1b","So who",-.02) if "So who" in LINE["l1b"] else W("l1b","who",-.1),INFO); q0,q1=ask(sc); at(q0,(.7,.8,1.,0.,1.,0.,0.,.5,1.)); rise.append((q1-1.6,q1,.24)); roll.append((q1-1.3,q1-.03,.7)); at(q1,STOP)
            elif N=="bite": at(AT["l2"]-.079,STOP); at(Z_("l2")-.35,INFO); at(Z_("l2")+.061,INFO); at(AT["l3"]-.079,INFO); at(AT["l4"]-.079,STOP); at(Z_("l4")-.30,(0.,0.,0.,0.,.9,0.,0.,1.,1.)); at(Z_("l4")+.061,(0.,0.,0.,0.,.9,0.,0.,1.,1.))
            elif N=="eat10": roll.append((a+.05,b-.05,.9)); at(a+.02,(0.,0.,0.,0.,.9,0.,0.,1.,1.)); at(b-.03,STOP)
            elif N=="win": fan.append((math.ceil(a/BEAT-1e-6)*BEAT,1.)); at(a,STOP); at(AT["l5"]-.079,STOP); at(Z_("l5")+.061,STOP); at(math.ceil((a+3.6)/BEAT)*BEAT,GAME); at(AT["l6"]-.079,INFO); at(Z_("l6")+.061,GAME)
            elif N=="again": hits.append((a+.02,.6))
            elif N=="orders": at(a+.01,GAME); roll.append((AT["q3"]-1.3,AT["q3"]-.08,.55)); rise.append((AT["q3"]-1.6,AT["q3"]-.05,.18)); hits.append((AT["q3"]-.05,.8))
            elif N=="table": hits.append((Z_("m2")+.1,.5)); at(Z_("m2")+.07,GAME)
            elif N=="bye": at(AT["n2"]-.079,ROOM); at(Z_("n2")+.061,STOP); hits.append((math.ceil(Z_("n2")/BEAT)*BEAT+.5,1.,.5))
        for t,v in sorted(M_,key=lambda z:z[0]): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        L={}
        for k,v in lay.items():
            o=[]; p=v[0][1]
            for t,g in v: o+=[(t-.02,p),(t+.01,g)]; p=g
            L[k]=o
        x=HD.band(s.total,L,[h for h in hits if h[0]<s.total-.05],rise,roll,style,key,fan,start)[:n]; x=np.pad(x,((0,max(0,n-len(x))),(0,0))); q=np.sqrt(np.array([(x[i:i+4800]**2).mean() for i in range(0,len(x),4800)])); g_=.076/max(1e-6,float(np.sqrt((q[q>.02]**2).mean()))); return np.tanh(x*g_*2.2)/2.2+s.noises(n)
    def extra_sound(s): return s.sounds()
