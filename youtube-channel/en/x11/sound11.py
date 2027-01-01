"""x11, sound: everything is water: a bed of sea noise that swells while the level rises, a bubble and a note for every country that goes (the notes climb with the sea), a crunch when it arrives in Bob's mouth; music in 1.8-second bars that is quiet while people think"""
from scenes11c import *
import tune,ast
from base11 import _w0,_w1
BAR=words.BAR; SR_=48000; KEYS={"open":0,"rules":0,"low":2,"moon":-3,"tower":4,"burj":5,"top":2,"six":-3,"tip":0,"end":2}; KT=sorted((TS[k],v) for k,v in KEYS.items())
def _take(f,names):
    f=open(os.path.join(H11,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI)
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,slurp_,crunch_,burp_,boing_,squeak_,horn_=_take("x07/sound7.py",["res","slurp_","crunch_","burp_","boing_","squeak_","horn_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"])
def key(t): return [v for a,v in KT if a<=t+.05][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/BAR)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
def lowp(x,f):
    """one-pole low pass, twice"""
    from scipy.signal import butter,sosfilt; return sosfilt(butter(2,f/(SR_/2),output="sos"),x)
def bandp(x,a,b):
    from scipy.signal import butter,sosfilt; return sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),x)
def bloop_(f=420.,d=.16):
    """one bubble: the pitch climbs while it fades"""
    t=np.arange(int(d*SR_))/SR_; return (np.sin(math.tau*np.cumsum(f*(1+1.5*(t/d)**2))/SR_)*np.exp(-t/(d*.34))*np.minimum(1,t/.003)).astype(np.float32)
def gulp_(): a=bloop_(330.,.12)[::-1]; b=bloop_(170.,.22); x=np.zeros(int(.42*SR_),np.float32); x[:len(a)]+=a*.5; x[int(.13*SR_):int(.13*SR_)+len(b)]+=b; return x
def splash_(d=.7,seed=1,low=1.):
    """something falls into the water"""
    n=int(d*SR_); t=np.arange(n)/SR_; rg=np.random.default_rng(seed); w=rg.normal(size=n); x=bandp(w,700,6500)*np.exp(-t/(d*.22))*np.minimum(1,t/.004)+.55*bandp(rg.normal(size=n),300,1800)*np.exp(-np.maximum(0,t-.05)/(d*.30))*np.minimum(1,t/.03); x/=np.abs(x).max(); x+=low*.6*np.sin(math.tau*np.cumsum(120*np.exp(-t/.06)+55)/SR_)*np.exp(-t/.09)
    for _ in range(int(9*d)):
        a=rg.uniform(.10,d*.75); b=bloop_(rg.uniform(500,1500),rg.uniform(.05,.11))*rg.uniform(.05,.16); i=int(a*SR_); m=min(len(b),n-i); x[i:i+m]+=b[:m]
    return x.astype(np.float32)
def pour_(d=2.,seed=7,f=1100.):
    """water from a tap"""
    n=int(d*SR_); t=np.arange(n)/SR_; rg=np.random.default_rng(seed); x=.7*bandp(rg.normal(size=n),f*.5,f*3.2)+.5*lowp(rg.normal(size=n),420); x/=np.abs(x).max(); k=int(d*26)
    for a in np.sort(rg.uniform(0,d-.12,k)): b=bloop_(rg.uniform(350,1300),rg.uniform(.04,.10))*rg.uniform(.05,.22); i=int(a*SR_); m=min(len(b),n-i); x[i:i+m]+=b[:m]
    return (x*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.25)).astype(np.float32)
def boil_(d=5.,seed=3,rate=16):
    """soup: fat bubbles"""
    n=int(d*SR_); x=np.zeros(n); rg=np.random.default_rng(seed)
    for a in np.sort(rg.uniform(0,d-.2,int(d*rate))): b=bloop_(rg.uniform(110,420),rg.uniform(.07,.18))*rg.uniform(.15,.8); i=int(a*SR_); m=min(len(b),n-i); x[i:i+m]+=b[:m]
    t=np.arange(n)/SR_; return (x/np.abs(x).max()*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.4)).astype(np.float32)
def wind_(d=3.,seed=5):
    n=int(d*SR_); t=np.arange(n)/SR_; w=np.random.default_rng(seed).normal(size=n); f=420+220*np.sin(math.tau*.33*t)+90*np.sin(math.tau*.81*t+1); z=res(w.astype(np.float64),f,7.); z/=np.abs(z).max(); return (z*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5)).astype(np.float32)
LOUD={"mv","tv","ki","mh","bs","nl","bd","sg","qa","dk","va","ee","cu","ie","be","id","gb","pl","ua","fr","de","ru","au","br","eg","jp","ar","bo","it","ca","us","pe","no","es","mx","za","ch","zm","cn","np","bi","af","rw","am","ad","ls","kg","bt"}
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); CR=[crunch_(.25+.07*j,np.random.default_rng(j)) for j in range(6)]; BL=[bloop_(250+52*j,.15) for j in range(10)]; SP_=[splash_(.55+.05*j,20+j) for j in range(5)]
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        def fall_(L,g=1.,m0=55,m1=86,loud=LOUD):
            """L = [(second, country)]: bubble, note, crunch"""
            n=len(L); lp=lc=-9.
            for j,(t,i) in enumerate(L):
                b=CC9[i] in loud; u=j/max(1,n-1)
                if b or t-lp>.07: fx(t,BL[j%10],(.50 if b else .26)*g,-.25+.5*(j%2)); lp=t
                add(t,"mar",note(t,m0+(m1-m0)*u),(.44 if b else .22)*g,-.2+.4*(j%2)); b and (fx(t,SP_[j%5],.26*g,-.1),thud(t,.45*g,62.)); a=t+FT
                if b or a-lc>.13: fx(a-.03,CR[(j*3)%6],(.34 if b else .17)*g,.45); lc=a
        for N,sc,a,b in STG: L=[(float(DG[i]),i) for i in ORD if a<=DG[i]<b]; L and fall_(L,1.,*((62,72) if len(L)<4 else (55,86)))
        # countdowns and questions
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.34,.07)
        for k,ws in(("a5",("A: six","B: sixty","Or C")),("c7",("A: Italy","B: Canada","Or C")),("d6",("A: Switz","B: Mexico","Or C")),("g6",("A: as","B: three","Or C"))): [add(W(k,w,-.03),"wood",392.*2**(i/6),.55,i/1.5-.66) for i,w in enumerate(ws)]; a=AT[k]-.05; bells(a,(67,72),.26,.06)
        # opening
        thud(.05,.8); fx(W("o1","underwater",-.05),SP_[3],.34); t=W("o1","deleted",-.03); thud(t,1.,44.); buzz(t+.05,.35)
        for c_,k in(("nl",0),("dk",1),("de",2)): fall_([(float(DO[IX9[c_]]),IX9[c_])],1.25,62+4*k,62+4*k); thud(float(DO[IX9[c_]]),.8,50.-3*k)
        a=AT["o3"]-.35; fx(a,pour_(AT["o5"]-a+.2,7),.13,.4); thud(AT["o4"],1.,42.); [add(AT["o4"]+.45+.10*j,"clack",1500-250*j,.4,.4) for j in range(3)]
        L=[(float(DO[i]),i) for i in ORD if _w0-.3<DO[i]<1e8]; fall_(L,.62,52,90,()); t=W("o5","only one",-.05); thud(t,1.,40.); bells(t,(60,67,72,76),.34,.05); t=W("o5","So find",-.15); fx(t,pour_(1.5,9,700.)[::-1].copy(),.15); run_(t,1.,86,60,.22,16); bells(W("o5","find",-.05),(79,84),.34,.08)
        # rules
        a=st("soup")[0]; fx(a,boil_(st("how")[0]-a+.3),.15); fx(W("r1","Just",-.1),pour_(1.5,11),.13,.2); bells(W("r1","World",-.05),(60,64,67),.28,.06); fx(AT["r2"]-.05,boing_(.45),.10,-.4)
        k="r3"; bells(AT[k]-.05,(72,76),.26,.08); t0=W(k,"More than",-.05); [add(t0+.035*j,"tick",900+23*(j*7%40),.16,(j%17)/8.5-1) for j in range(44)]; t1=W(k,"We let",-.05); t2=W(k,"half of",.1); fx(t1,pour_(t2-t1+.4,13,600.),.10); [add(t1+(t2-t1)*j/22,"soft",360+22*j,.24,(j%7)/3.5-1) for j in range(22)]; bells(t2,(67,74),.28,.07); t=W(k,"you're out",-.05); buzz(t,.6); thud(t,.8,48.)
        t=AT["r4"]-.05; thud(t,.7,60.); fx(W("r4","walls",.1),SP_[4],.34); [(bells(W(k,w,-.05),(67+4*j,72+4*j),.28,.07)) for j,(k,w) in enumerate((("r5","Nepal"),("r6","Bhutan")))]; thud(AT["r7"]-.05,.9,40.); bells(AT["r7"],(55,60),.3,.1); fx(AT["r8"]-.05,boing_(.4),.07,-.3); [fx(W("r9","crunchy",.05+.13*j),CR[j%6],.34,.3) for j in range(4)]
        # the low countries
        bells(W("a3","The Caspian",-.05),(72,76,79),.28,.07); add(W("a3","lower",-.05),"wood",196.,.5,0.); t=W("a3","finds",-.05); fx(t,splash_(1.1,31),.34); fx(t+.2,pour_(3.4,15,500.),.15); run_(t,1.2,55,76,.24,14); t=AT["a4"]; [fx(t+.45+.22*j,squeak_(.13,1250+150*j),.12,.2) for j in range(2)]
        t=W("a5","All the ice",-.05); [add(t+.11*j,"bell",note(t,88-2*j),.16,(j%5)/2.5-1) for j in range(14)]; fx(t+.1,CR[2],.16,-.3); fx(t+.9,pour_(2.2,17),.07)
        bells(W("a7","Twenty",-.05),(67,71),.26,.07); bells(W("a7","One hundred",-.05),(72,76,79),.30,.06); fx(AT["a8"]-.05,boing_(.35),.06,-.4); [add(W("a9","About",-.05)+.13*j,"wood",330*2**(j/10),.5,j/1.5-.66) for j in range(3)]; t=W("a9","So this",-.05); bells(t,(76,72,67),.26,.12); thud(AT["a10"]-.03,1.2,38.); add(AT["a10"]+.05,"bell",note(t,55),.3,0.)
        # Europa
        a=TS["moon"]; fx(a,whoosh_(1.1,seed=7),.14); bells(W("b1","Europa",-.05),(67,72,76,79),.30,.06); fx(W("b1","It's covered",-.05),CR[1],.14,-.2); t=W("b1","And under",-.05); fx(t,bloop_(160.,.3),.4); t=W("b1","twice",-.05); bells(t,(60,72),.32,.28); [fx(t+.28*j,bloop_(300-90*j,.24),.4) for j in range(2)]; t=AT["b2"]-.2; [add(t+.13*j,"clack",2300-300*j,.6,.3) for j in range(2)]; fx(t,whoosh_(.7,300.,900.,5),.08,.3); fx(AT["b3"]-.1,boing_(.5),.10,-.5); ts=Z_("b3")+.02; fx(ts,whoosh_(.55,1600.,240.,8),.20); fx(ts+.50,splash_(1.9,41,1.6),.95); thud(ts+.50,1.5,34.); thud(ts+.56,1.,52.)
        # the Eiffel Tower
        t=AT["c1"]-.05; thud(t,1.,42.); t=W("c1","the Eiffel",-.15); [(add(t+.055*j,"clack",620*2**(j/9),.34,.4),add(t+.055*j,"wood",262*2**(j/9),.30,.4)) for j in range(14)]; bells(W("c1","Three hundred",-.05),(72,79,84),.30,.07); t=W("c2","Big Ben",-.10); [add(t+.20*j,"bell",440*2**((m+key(t)-69)/12),.42,.4) for j,m in enumerate((68,66,64,59))]
        bells(W("c3","Mont",-.05),(67,72,79),.28,.07); t=W("c4","That's only",-.05); add(t,"wood",220.,.6,.4); bells(t,(64,60),.3,.12); thud(float(DG[IX9["fr"]]),.9,44.); thud(float(DG[IX9["ru"]]),1.1,38.); bells(W("c5","the biggest",-.05),(60,64,67,72),.28,.05)
        t=AT["c6"]-.03; thud(t,1.4,36.); fx(t,squeak_(.20,900.),.08); t=W("c6","number",-.05); thud(t,1.1,42.); bells(t,(60,67),.34,.06); t=W("c6","Half",-.05); thud(t,.8,48.); bells(t,(64,72),.30,.06); bells(W("c6","And the top",-.05),(79,84,88),.26,.07)
        bells(AT["c8"]-.05,(72,76,79,84),.30,.07); fx(AT["c9"]-.05,boing_(.4),.08,-.4); t=W("c10","Its",-.05); add(t,"wood",392.,.5,0.); bells(t,(72,79),.28,.07); t=W("c10","lowland",-.05); [fx(t+.12*j,BL[3+j],.25,-.2+.2*j) for j in range(3)]; thud(float(DG[IX9["bo"]]),.9,44.)
        # the Burj Khalifa
        t=AT["d1"]-.05; bells(t,(79,76,72,67),.28,.11); [fx(t+.25*j,BL[6-j],.3,.4) for j in range(4)]; t=W("d1","Next one",-.05); fx(t,whoosh_(1.0,300.,1500.,11),.16,.3); [add(t+.05*j,"wood",196*2**(j/12),.34,.4) for j in range(24)]; t=W("d1","Eight",-.05); thud(t,1.,44.); bells(t,(67,72,79,84),.32,.06); fx(AT["d3"]-.05,boing_(.45),.09,-.4); thud(AT["d4"]-.03,.7,56.); thud(float(DG[IX9["es"]]),.9,48.); t=W("d5","Khalifa",.25); fx(t,splash_(1.3,43,1.2),.5,.3); thud(t,1.,40.); bells(W("d5","Only",-.05),(60,67,72,76),.32,.06)
        bells(AT["d7"]-.05,(72,76,79,84),.30,.07); fx(AT["d8"]-.05,boing_(.35),.07,.4); [fx(AT["d10"]+.05+.16*j,CR[j%3],.20,.4) for j in range(4)]
        k="d11"; a=st("blob")[0]; fx(a,whoosh_(.9,500.,120.,13),.14); t=W(k,"there's a giant",-.05); fx(t,boil_(st("blob")[1]-t,5,10),.26); thud(t,1.1,34.); t=W(k,"and it pushes",-.05); run_(t,1.2,48,72,.30,14); thud(t,.9,40.); bells(W(k,"one huge",-.05),(60,64,67),.28,.07); t=W("d12","Only",-.05); thud(t,.9,42.); bells(t,(64,67,72,79),.32,.06)
        # Lesotho, Nepal
        fx(TS["top"]-.1,whoosh_(1.1,seed=15),.12); bells(W("e1","Lesotho",-.05),(72,76,79),.28,.07); bells(W("e1","and it",-.05),(67,72),.26,.08); t=W("e1","No other",-.05); thud(t,.8,48.); bells(t,(60,67,72,79),.30,.06); [(thud(W("e2","Nepal!",-.04,n),.9,50.),bells(W("e2","Nepal!",-.04,n),(60+5*n,67+5*n,72+5*n),.32,.03),[add(W("e2","Nepal!",.12+.09*q,n),"clack",1700,.35,-.5+.5*q) for q in range(2)]) for n in range(3)]
        thud(float(DG[IX9["np"]]),1.1,38.); t=W("e4","Mount",-.05); bells(t,(79,84,88),.30,.08)
        k="e5"; a=st("sort")[0]; fx(a,whoosh_(.5,seed=16),.08); t0=W(k,"sort",.05); t1=W(k,"The lowest",.25); rg=np.random.default_rng(4); n=40
        for j in range(n): u=j/n; m=52+36*(u if rg.random()<u**.5 else rg.random()); add(t0+(t1-t0)*u,"mar",note(t0,m),.20,2*u-1)
        run_(t1,.55,52,91,.30,16); add(W(k,"The lowest",-.05),"wood",165.,.5,-.7); add(W(k,"the highest",-.05),"bell",note(t0,86),.3,.7); t=W(k,"Up here",-.05); bells(t,(84,91),.30,.08); t=W(k,"But down",-.05); fx(t,pour_(1.3,19,520.),.16); thud(t,.9,46.); add(W(k,"the middle",-.05),"wood",262.,.6,0.); t=W(k,"And only",-.05); thud(t,1.,42.); bells(t,(60,67,72,79),.34,.06)
        a=st("bus")[0]; fx(a+.1,horn_(.16),.10,-.3); fx(a+.32,horn_(.26),.10,-.2); t=W("e6","On average",-.05); [(add(t+.035*j,"bell",note(t,72+(j*5)%24),.16,(j%9)/4.5-1),add(t+.07*j,"clack",3000+90*j,.16,(j%5)/2.5-1)) for j in range(22)]; t=W("e6","But the person",-.05); buzz(t,.6); thud(t,.8,48.); t=AT["e7"]-.08; fx(t,whoosh_(.5,seed=17),.10); bells(t+.05,(60,64,67,72),.30,.06); bells(AT["e8"]-.03,(72,76,79,84,88),.36,.045); thud(AT["e8"]-.03,.8,50.)
        # the last six
        t=W("f1","the land",-.05); [add(t+.05*j,"wood",262*2**(((j*5)%12)/12),.25,(j%9)/4.5-1) for j in range(18)]; t=W("f1","It lasted",-.05); thud(t,.8,46.); bells(t,(64,72),.3,.1)
        k="f2"; t=AT[k]-.05; thud(t,1.,42.); bells(t,(60,67),.3,.06); [(add(W(k,w,-.05),"wood",262*2**(j*2/12),.6,j%3/1.5-.66),add(W(k,w,-.05),"bell",note(AT[k],60+3*j),.26,j%3/1.5-.66)) for j,w in enumerate(("Armenia","Andorra","Lesotho","Kyrgyz","Bhutan","Tajik"))]; t=W(k,"Who wins",-.05); thud(t,1.,40.); bells(t,(67,72,76,79),.34,.06); bells(AT["f3"]-.05,(72,79),.28,.06)
        for q in("am","ad","ls","kg","bt"): thud(float(DG[IX9[q]]),1.,42.)
        t=AT["f5"]-.05; buzz(t,.5); fx(t,boing_(.5),.08,-.5); [add(W("f6",w,-.05),"wood",330*2**(j*3/12),.6,j-1) for j,w in enumerate(("Bob's","My Bhutan","And Kyrgyz"))]; t=W("f6","And only",-.05); [add(t+.14*j,"tick",1500-500*(j%2),.5,0.) for j in range(int((W("f6","Bhutan",-.1,1)-t)/.14))]; t=W("f6","Oh no",-.05); bells(t,(67,64,60),.30,.14)
        [fx(AT["f7"]-.62+.12*j,CR[(j*2)%6],.34,.45) for j in range(5)]; fx(Z_("f7")+.02,CR[1],.30,.45); t=AT["f8"]-.05; bells(t,(60,64,67,72,76,79,84),.42,.055); thud(t,1.2,42.); [add(t+.5+.14*j,"bell",note(t,72+(0,4,7,12,7,12)[j]),.26,(j%3)/1.5-.66) for j in range(6)]; bells(W("f8","three thousand",-.05),(67,72,79),.28,.06); fx(AT["f9"]-.15,whoosh_(.5,seed=21),.10,.3); fx(AT["f9"],boing_(.5),.09,-.4); t=AT["f10"]-.05; thud(t,.9,38.); t=W("f10","the roof",-.05); thud(t,1.,44.); bells(t,(60,67,72,76),.32,.05)
        # to the very top
        a=TS["tip"]; fx(a,pour_(st("quiz","tip")[0]-a-.1,23,420.),.055); t=W("g2","La Rinc",-.05); bells(t,(72,76,79),.28,.07); t=W("g2","five",-.05); run_(t-.2,1.1,55,84,.24,14); t=W("g2","there's only",-.05); thud(t,.9,42.); bells(t,(67,72),.28,.1)
        a=st("tip")[0]; fx(a-.3,whoosh_(1.0,seed=23),.12); fx(a,wind_(st("tip")[1]-a),.07); t=W("g3","Eight",-.05); bells(t,(60,67,72,79,84),.34,.06); thud(t,.9,44.); t=AT["g4"]-.05; bells(t,(72,76,79,84),.32,.05); [add(t+.10+.09*q,"clack",1700,.4,-.5+.5*(q%2)) for q in range(6)]; t=AT["g5"]-.03; buzz(t,.6); thud(t,.9,44.); t=W("g5","The border",-.05); [add(t+.08*j,"tick",1900-60*j,.35,0.) for j in range(8)]; t=W("g5","The other",-.05); bells(t,(64,71),.28,.07); t=W("g5","So they",-.05); fx(t+.1,CR[4],.4); thud(t+.1,.8,50.); bells(t+.15,(67,67),.26,.12)
        bells(AT["g7"]-.05,(72,76,79,84),.30,.07); t=W("g7","three",-.05); [fx(t+.16*j,bloop_(330-60*j,.2),.4,j-1) for j in range(3)]
        # the table, the straw
        a=st("table")[0]; [add(a+.05+.016*j,"tick",800+14*j,.16,(j%17)/8.5-1) for j in range(60)]; bells(a,(67,72,79),.3,.07); bells(W("h1","Then",-.1),(72,76,79),.32,.07)
        a=TS["end"]; t=st("slurp")[0]; fx(t,whoosh_(.6,seed=25),.10); thud(AT["h2"]-.03,1.,40.); t0=Z_("h2")+.05; t1=AT["h3"]-.12; fx(t0,slurp_(t1-t0,300.,2600.,3),.42,.35); fx(t0,pour_(t1-t0,27,1300.),.16,.1); run_(t0,t1-t0-.1,91,43,.26,26); fx(t1-.34,gulp_(),.7,.4); thud(t1-.10,1.1,36.); t=AT["h3"]; fx(Z_("h3")-.02,burp_(84.,.32),.16,.4); [fx(Z_("h3")+.10+.30*j,bloop_(700+120*j,.09),.16,-.2) for j in range(2)]; fx(AT["h4"]-.06,boing_(.5),.09,-.5); t=W("h5","Subscribe",-.05); thud(t,1.,46.); bells(t,(60,67,72,76,79,84),.36,.06); t=W("h5","dessert",-.05); bells(t,(84,88,91),.30,.07); q=Z_("h5")+.45; add(q,"wood",392.,.6,0.); add(q+.14,"wood",392.,.6,0.); thud(q+.42,.9,50.); add(q+.42,"bell",note(q,72),.34,0.)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(TS[k]-.14,"whoosh") for k in TS if k not in("open","moon","tower")]+[(st(n,c_)[0]-.1,"whoosh") for n,c_ in(("world","open"),("how","rules"),("picks","rules"),("caspian","low"),("quiz","low"),("ice","low"),("half","tower"),("quiz","tower"),("quiz","burj"),("high","burj"),("china","burj"),("nepal","top"),("bus","top"),("six","six"),("three","six"),("win","six"),("quiz","tip"))]; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+4*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.55; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.55
        return x[:n]+s.sea(n)
    def sea(s,n):
        """the sea itself: louder while it rises"""
        q=np.arange(0,n/SR_+.1,.02); L=np.array([math.log(level(t)+8) for t in q]); v=np.clip(np.gradient(L,q),0,1.2); k=np.exp(-.5*(np.arange(-40,41)/16)**2); v=np.convolve(v,k/k.sum(),"same"); g=.010+.052*np.sqrt(v/1.2)
        for N,sc,a,b in STG:
            if N in("moon","soup","sort","bus","blob","quiz","table","slurp"): w=1/(1+np.exp(-(q-a)/.12))/(1+np.exp((q-b)/.12)); g=g*(1-.85*w)
        t=np.arange(n)/SR_; G=np.interp(t,q,g); o=[]
        for c_ in(1,2): rg=np.random.default_rng(c_); w=lowp(rg.normal(size=n),520)+.22*bandp(rg.normal(size=n),900,3800); w/=w.std(); o.append(w*G*(.72+.28*np.sin(math.tau*t/5.2+c_*1.1)))
        return np.stack(o,1).astype(np.float32)
    def bed(s,n):
        LY=("kick","hat","fast","bass","pad","pluck"); lay={k:[] for k in LY}; hits=[(.02,.9)]; rise=[]; drone=[]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        GAME=(1.,.8,.55,1.,.45,.85); INFO=(.6,.4,.15,.85,.6,.85); SOFT=(.3,.25,0.,.7,.7,.7); FULL=(1.,.95,.95,1.,.45,1.); HUSH=(0,.1,0,.3,.9,.25); OFF=(0,0,0,.25,.7,.1); g=lambda c_,D=DG: float(D[IX9[c_]])
        for N,sc,a,b in STG:
            if N=="nl": at(a,*GAME); [hits.append((g(c_,DO),1.)) for c_ in("nl","dk","de")]; rise.append((AT["o2"]+4.5,g("de",DO),.35)); at(AT["o3"]-.15,0,.2,0,.5,.8,.3); at(AT["o4"]-.05,*OFF)
            elif N=="world": at(a,*FULL); t=W("o5","only one",-.05); rise.append((W("o5","keeps",.1),t,.45)); hits.append((t,1.2)); at(t,*HUSH); at(W("o5","So find",-.1),*INFO)
            elif N=="soup": at(a,.35,.2,0,.8,.5,.7)
            elif N in("how","picks"): at(a,*INFO); N=="how" and at(W("r3","you're out",-.05),.0,.2,0,.5,.8,.4); N=="how" and at(AT["r4"]-.1,*INFO); N=="picks" and at(AT["r7"]-.1,.35,.2,0,.8,.5,.7)
            elif N=="quiz": q0,q1=ask(sc); at(a,*INFO); at(q0,0.,0.,0.,.25,.5,.45); at(q1,*INFO)
            elif N=="islands": at(a,*GAME)
            elif N=="caspian": at(a,*SOFT); t=W("a3","At twenty",-.1); rise.append((t,W("a3","finds"),.4)); hits.append((W("a3","finds",-.05),1.1)); at(W("a3","finds",-.05),*GAME); at(AT["a4"]-.05,*SOFT)
            elif N=="ice": at(a,*GAME); at(W("a7","Twenty",-.05),*INFO); at(AT["a9"]-.1,*SOFT); t=AT["a10"]-.05; at(t,*OFF); hits.append((t,1.1)); drone+=[(t-.05,0.),(t,.45),(TS["moon"]+5,.3),(TS["moon"]+6,0.)]
            elif N=="moon": at(a,*HUSH); at(AT["b2"]-.2,.35,.2,0,.8,.5,.7); t=Z_("b3")+.52; rise.append((AT["b3"],t,.5)); hits.append((t,1.4)); at(t,0,0,0,.2,.6,0)
            elif N=="tower": at(a,.3,.2,0,.8,.6,.5); t=W("c1","So let",-.1); at(t,*INFO); at(AT["c2"]-.1,*GAME)
            elif N=="france": at(a,*INFO); rise.append((AT["c4"],g("fr"),.35)); hits.append((g("fr"),1.1)); at(g("fr"),*HUSH)
            elif N=="big": at(a,*GAME); at(W("c5","Russia",-.2),*FULL); hits.append((g("ru"),1.1)); rise.append((g("eg"),AT["c6"]-.05,.4))
            elif N=="half": hits.append((a+.1,1.4)); at(a,*OFF); at(W("c6","Two hundred",-.05),*HUSH); at(W("c6","Half",-.05),*INFO)
            elif N=="bolivia": at(a,*SOFT); t=g("bo"); rise.append((t-1.8,t,.35)); hits.append((t,1.)); at(t,*HUSH)
            elif N=="burj": at(a,*SOFT); t=W("d1","Next one",-.05); at(t,*GAME); hits.append((t,.9)); at(AT["d2"]-.1,*FULL); at(AT["d3"]-.05,0,.2,0,.5,.8,.3)
            elif N=="spain": at(a,*GAME); hits.append((g("es"),.9))
            elif N=="burj2": at(a,*GAME); t=W("d5","Khalifa",.25); rise.append((a,t,.35)); hits.append((t,1.1)); at(t,*INFO)
            elif N=="high": at(a,*GAME); at(AT["d10"]-.1,0,.1,0,.4,.8,.2)
            elif N=="blob": at(a,0,.15,0,.6,.95,.5); at(W("d11","and it pushes",-.05),*INFO)
            elif N=="china": at(a,*INFO); at(W("d12","longer",-.2),*FULL); hits.append((g("cn"),1.)); at(W("d12","Only",-.1),*HUSH)
            elif N=="lesotho": at(a,*INFO)
            elif N=="nepal": at(a,*FULL); t=g("np"); at(AT["e3"]-.05,*HUSH); rise.append((AT["e3"],t,.4)); hits.append((t,1.2)); at(t,*OFF); at(AT["e4"]-.05,*SOFT)
            elif N=="sort": at(a,*INFO); at(W("e5","And only",-.05),*GAME)
            elif N=="bus": at(a,.7,.6,.2,1.,.35,1.); at(W("e6","But the person",-.05),*HUSH); at(AT["e7"]-.1,*INFO)
            elif N=="rwanda": at(a,*GAME)
            elif N=="six": at(a,*INFO); at(ask("six")[0],0.,0.,0.,.25,.5,.45); at(ask("six")[1],*INFO)
            elif N=="climb": at(a,*GAME); [hits.append((g(c_),.9)) for c_ in("am","ad","ls")]; at(AT["f5"]-.05,*HUSH)
            elif N=="three": at(a,*INFO); at(W("f6","Two thousand five",-.1),*FULL); rise.append((W("f6","Two thousand seven"),g("kg"),.45)); hits.append((g("kg"),1.1)); at(W("f6","And only",-.05),0,.4,0,.3,.9,.2); rise.append((W("f6","And only"),g("bt"),.45)); hits.append((g("bt"),1.2)); at(g("bt"),*OFF)
            elif N=="win": at(a,0,0,0,.2,.6,0); t=AT["f8"]-.05; at(t,*FULL); hits.append((t,1.3)); at(AT["f9"]-.1,*HUSH); at(AT["f10"]-.05,.35,.2,0,.8,.5,.7)
            elif N=="town": at(a,*SOFT); at(AT["g2"]-.05,*INFO); rise.append((W("g2","And after"),st("tip")[0],.4))
            elif N=="tip": hits.append((a,1.)); at(a,*HUSH); at(AT["g4"]-.05,*FULL); at(AT["g5"]-.05,*HUSH); at(W("g5","The border",-.05),*INFO)
            elif N=="table": at(a,.7,.5,.3,.9,.6,.95)
            elif N=="slurp": at(a,*HUSH); t0,t1=Z_("h2")+.05,AT["h3"]-.12; rise.append((t0,t1,.5)); hits.append((t1,1.3)); at(t1,*OFF); at(AT["h4"]-.05,*SOFT); at(AT["h5"]-.05,.6,.4,0.,.9,.5,.9); at(Z_("h5")+.67,0,0,0,0,.0,0)
            else: at(a,*INFO)
        for k in LY: z=sorted(lay[k],key=lambda q:q[0]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,BAR,dict(lay,rise=rise,drone=sorted(drone) or [(0,0)]),hits,key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g_=.060/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g_*2.6)/2.6+s.noises(n)
