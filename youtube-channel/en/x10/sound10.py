"""x10, sound: every country that goes is one note of a run that climbs and a plop, and a crunch when it arrives in Bob's mouth; every lost neighbor ticks; music in 1.8-second bars that is quiet while people think"""
from scenes10c import *
import tune,ast
BAR=words.BAR; SR_=48000; KEYS={"open":0,"rules":0,"r1":2,"r2":4,"r3":-3,"q":-1,"sam":0,"asia":2,"europe":4,"africa":5,"core":-3,"r5":0,"law":2}; KT=sorted((TS[k],v) for k,v in KEYS.items())
def _take(f,names):
    f=open(os.path.join(H10,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI)
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,slurp_,crunch_,burp_,boing_,squeak_=_take("x07/sound7.py",["res","slurp_","crunch_","burp_","boing_","squeak_"]); whoosh_,zap_,sizzle_=_take("x09/sound9.py",["whoosh_","zap_","sizzle_"])
def key(t): return [v for a,v in KT if a<=t+.05][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/BAR)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
def plop_(f=300.,d=.13):
    """a cork: something jumps out of its place"""
    t=np.arange(int(d*SR_))/SR_; return (np.sin(math.tau*np.cumsum(f*(1+2.2*t/d))/SR_)*np.exp(-t/.030)*np.minimum(1,t/.002)).astype(np.float32)
def wind_(d=3.,seed=5):
    n=int(d*SR_); t=np.arange(n)/SR_; w=np.random.default_rng(seed).normal(size=n); f=420+220*np.sin(math.tau*.33*t)+90*np.sin(math.tau*.81*t+1); z=res(w.astype(np.float64),f,7.); z/=np.abs(z).max(); return (z*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5)).astype(np.float32)
def thump_(d=.22): t=np.arange(int(d*SR_))/SR_; return (np.sin(math.tau*np.cumsum(150*np.exp(-t/.05)+60)/SR_)*np.exp(-t/.06)+.25*np.random.default_rng(3).normal(size=len(t))*np.exp(-t/.008)).astype(np.float32)
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); CR=[crunch_(.25+.07*j,np.random.default_rng(j)) for j in range(6)]; PL=[plop_(260+36*j) for j in range(8)]
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.))
        def fall_(T,loud=(),g=1.,m0=58,m1=84,fly=FT,wait=None):
            """T = {number: second}: plop, note, crunch"""
            L=sorted((v,i) for i,v in T.items()); n=len(L); lp=lc=-9.
            for j,(t,i) in enumerate(L):
                b=i in loud; u=j/max(1,n-1); t-lp>.03 and (fx(t,PL[j%8],(.30 if b else .17)*g,-.25+.5*(j%2))); lp=max(lp,t); add(t,"mar",note(t,m0+(m1-m0)*u),(.44 if b else .24)*g,-.2+.4*(j%2)); b and add(t,"thud",62.,.55*g,0.); a=t+fly
                if a-lc>(.10 if n>12 else .0) or b: fx(a-.03,CR[(j*3)%6],(.34 if b else .17)*g,.45); lc=a
        # the chain reaction itself
        W_=[(("isles",),wave(1,1),[x[1] for x in NAMED]+["au"]),(("r2",),wave(2,1)+wave(2,2)+wave(2,3),("pt","dk","ie","gb","va","ls","ca","us","id","my","pg","tl")),(("r32",),wave(3,2)+wave(3,3),("es","sa")),(("sam",),SA_,("cl","co","ve","py","ar","pe","bo","br")),(("as",),AS_,("in","vn","th","la","iq")),(("eu",),EU_,("be","lv","gr","bg","hr","fr","it","ch","hu","at","ua","de","pl","cz","sk")),(("af",),list(AF),[x[1] for x in HW_]+["bw"]),(("r5",),wave(5,1),wave(5,1)),(("r52",),wave(5,2),wave(5,2))]
        for _,cs,ld in W_: fall_({IX9[q]:float(DG[IX9[q]]) for q in cs},{IX9[q] for q in ld})
        # countdowns
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.34,.07)
        for k,ws in(("a2",("A: Japan","B: Cuba","Or C")),("d2",("A: sev","B: forty","Or C")),("e3",("A: Ecuador","B: France","Or C")),("k6",("A: a big","B: one","Or C"))): [add(W(k,w,-.03),"wood",392.*2**(i/6),.55,i/1.5-.66) for i,w in enumerate(ws)]; a=AT[k]-.05; bells(a,(67,72),.26,.06)
        for k in("a1","b1","c1","e1","j2"): t=AT[k]-.10; add(t,"thud",44.,1.1,0.); add(t,"bell",note(t,60),.34,0.); add(t+.06,"bell",note(t,72),.26,0.); add(W(k,"You need",-.05),"thud",52.,.8,0.); bells(W(k,"You need",-.05),(67,76),.24,.06)
        for k,w in(("a7","One"),("b10","One"),("c7","Ninety"),("g10","From")): t=W(k,w,-.05); add(t,"thud",46.,1.,0.); bells(t,(60,67,72),.32,.04)
        # opening
        t=W("o1","deleted",-.03); add(t,"thud",44.,1.,0.); fall_({i:float(DO[i]) for i in range(N9) if DO[i]<AT["o2"]+.5 and N0[i]<2 and CC9[i]!="ca"},(),.55,60,76); [bells(W(k,w,-.05),(64,60),.3,.1) for k,w in(("o2","only"),("o3","only"))]; fall_({1:float(DO[IX9["ca"]])},{1},1.5,62,62); fall_({1:float(DO[IX9["us"]])},{1},1.6,72,72); fx(AT["o4"]-.25,boing_(.5),.10,-.5)
        t=W("o5","chain",-.05); add(t,"thud",40.,1.1,0.); bells(t,(60,67,72,76),.36,.05); L=np.sort(DW); [(add(float(x),"mar",note(x,54+34*j/194),.20,(j%9)/4.5-1),j%3==0 and fx(float(x),PL[j%8],.10,(j%7)/3.5-1),j%7==0 and fx(float(x)+FT,CR[j%6],.13,.45)) for j,x in enumerate(L) if j%2==0]; t=float(L[-1])+.1; add(t,"thud",36.,1.2,0.)
        t=W("o6","One hundred",-.2); [add(t+.1+.5*i/22,"mar",note(t,82-1.1*i),.18,1-i/11) for i in range(22)]; t=W("o6","find",-.1); bells(t,(79,84),.36,.08); t=W("o7","a very",-.05); [add(t+.16*j,"bell",note(t,(72,77,71,76)[j%4]+12*(j//4)),.24,j/3-.9) for j in range(6)]; bells(W("o7","where",-.05),(72,76,79,84),.32,.07)
        # rules
        bells(W("r1","zero",-.05),(64,60),.3,.1); fx(AT["r1"]-.05,boing_(.4),.07); add(AT["r3"]-.05,"thud",52.,.8,0.); [add(AT["r3"]+.05+.09*j,"clack",1900+300*j,.5,(-.4,.4)[j]) for j in range(2)]; t=W("r3","Too few",-.05); buzz(t,.5); fx(Z_("r3")+.10,CR[5],.5,.1)
        n0=W("r4","the countries",-.05); n1=W("r4","on land",.15); [(add(n0+(n1-n0)*j/4,"wood",392*2**(j/7),.55,j/2.5-.8),add(n0+(n1-n0)*j/4,"bell",note(n0,67+3*j),.24,j/2.5-.8)) for j in range(5)]; t=W("r4","Bridges",-.1); fx(t,whoosh_(.5,seed=6),.09); buzz(W("r4","don't",-.05),.6); t2=W("r4","In round one",-.12); T=[t2+.10,W("r4","In round two",-.05),W("r4","And so",-.05),W("r4","And so",.16),W("r4","And so",.38)]; [bells(x,(60+4*j,67+4*j),.28,.05) for j,x in enumerate(T)]
        fall_({1:float(DH[ZH])},{1},1.2,60,60); t=W("r5","all its",-.05); [add(t+.07*j,"wood",330-24*j,.5,j/2-1) for j in range(5)]; buzz(W("r5","they might",-.05),.5)
        for a,b,n in((W("r6","It has",-.1),Z_("r6")-.15,9),(W("r8","That",-.1),Z_("r8")-.1,5)): [add(a+(b-a)*j/(n-1),"wood",392*2**(j/12),.45,.4) for j in range(n)]
        bells(W("r6","Germany",-.05),(72,76,79),.28,.07); bells(W("r7","Uzbek",-.05),(67,72,76),.28,.07); bells(AT["r9"]-.05,(76,72),.24,.12)
        t=W("a3","Northern",-.1); fx(t,whoosh_(.7,seed=4),.10); bells(W("a3","touches",-.05),(72,79,84),.30,.06); t=AT["a5"]-.05
        # Hans Island
        a=st("hans")[0]; fx(a,whoosh_(2.2,seed=9),.16); fx(a+1.7,wind_(Z_("b6")-a-1.2),.10); bells(W("b6","Hans",-.05),(72,76,79),.28,.07); [(add(W("b6",w,-.05),"thud",60.,.7,p),bells(W("b6",w,-.02),(67,74),.24,.06)) for w,p in(("One part",-.4),("the other",.4))]; [add(W("b6","the other",.38)+.13*j,"clack",2300+500*j,.6,(-.2,.25)[j]) for j in range(2)]; run_(W("b6","That's a real",-.2),.5,60,79,.30,10); buzz(W("b7","doesn't",-.05),.6); [bells(W("b7",w,-.05),(67+4*j,74+4*j,79+4*j),.30,.06) for j,w in enumerate(("save Canada","even the USA"))]; t=W("b7","For exactly",-.05); [add(t+.16*j,"tick",1500-500*(j%2),.5,0.) for j in range(6)]; buzz(Z_("b7")-.1,.5)
        # sandwiches
        for L in(SW1,SW2): [(add(T,"wood",330*2**(j/9),.6,j%3/1.5-.66),fx(T,PL[j],.22,j%3/1.5-.66),add(T,"bell",note(T,64+3*j),.20,j%3/1.5-.66)) for j,(q,T) in enumerate(L)]
        o=AT["c3"]-.12-.55; [fx(o+.05*j+.30,CR[j%6],.24,.4) for j in range(6)]; add(BITE,"thud",40.,1.2,0.); fx(BITE-.05,slurp_(1.2),.16,.3); [fx(BITE+.34+.13*j,CR[(j*3)%6],.34,.4) for j in range(10)]; fx(BITE+1.85,burp_(88.,.55),.20,.4)
        for D,cs in((DSP,("pt","ad","ma")),(DSA,("kw","qa","ae","ye","om"))): [(add(float(D[IX9[q]]),"wood",262-16*j,.6,.5),add(float(D[IX9[q]]),"bell",note(D[IX9[q]],72-3*j),.22,.5)) for j,q in enumerate(cs)]
        # the question, Brazil, France
        t=W("d5","slow",-.05); fx(t,whoosh_(1.0,300.,90.),.16); add(t,"thud",34.,1.2,0.); a=W("e5","That's",-.1); run_(a,.7,55,79,.26,12); fx(a,whoosh_(.9,seed=12),.08); t=W("e6","right next",-.1); fx(t-.2,whoosh_(1.,seed=14),.12); [(run_(W("e6",w,-.05),.45,55+5*j,72+7*j,.30,9)) for j,w in enumerate(("with Spain","with Brazil"))]; bells(W("e6","with Brazil",.42),(72,76,79,84),.30,.06); bells(W("e7","Except",-.05),(79,84),.22,.08); t=W("g4","Brazil",-.1); buzz(t,.6); add(t,"thud",46.,.9,0.); t=DG[IX9["de"]]; fx(float(t)+.05,sizzle_(.5,3),.10); [add(AT["g9"]-.05+.09*i,"mar",note(t,67-3*i),.26,-.5) for i in range(5)]
        t=AT["h3"]-.05; bells(t,(72,76,79,84),.30,.07); t=W("h4","zero",-.05); add(t,"thud",46.,.9,0.); bells(t,(64,60),.3,.12)
        # the thirteen, people, table
        t0=W("i1","And these",-.05); t1=Z_("i1"); add(W("i1","Eighty",-.05),"thud",42.,1.,0.); [(add(t0+(t1-t0)*n/13,"bell",note(t0,64+1.6*n),.30,n/6.5-1),add(t0+(t1-t0)*n/13,"wood",330+22*n,.4,n/6.5-1)) for n in range(13)]; bells(W("i3","Kyrgyz",-.05),(67,72,76),.28,.06); bells(W("i3","But all",-.05),(72,76,79,84),.32,.06); [(add(W("i4",w,-.05),"thud",46.,.9,0.),bells(W("i4",w,-.05),(60+5*j,67+5*j,72+5*j),.3,.05)) for j,w in enumerate(("So it","It's about"))]
        k="i5"; t0=W(k,"They take",-.05); t1=W(k,"again",.55); n=len(NET["peel"]); [[add(t0+.35+(t1-t0)*j/max(1,n-1)+.03*q,"soft",700-50*j+30*q,.22,(q%5)/2.5-1) for q in range(min(8,len(x[1])))] for j,x in enumerate(NET["peel"])]; bells(W(k,"And the ones",-.05),(60,67,72,79),.32,.06); ta=W(k,"can spread",-.1); [add(ta+.35+.28*v+.012*(i%9),"bell",note(ta,67+2*v+(i%3)*5),.13,(i%7)/3.5-1) for i,v in enumerate(NET["rc"].values())]; buzz(W(k,"the most",-.05),.4)
        a=st("table")[0]; [add(a+.05+.016*j,"tick",800+14*j,.16,(j%17)/8.5-1) for j in range(60)]; bells(a,(67,72,79),.3,.07); bells(W("i6","Then",-.1),(72,76,79),.32,.07)
        # round 5
        bells(W("j1","China",-.05),(72,76,79),.30,.07); bells(AT["j4"]-.05,(72,79),.28,.08); [(add(W("j6",w,-.05),"wood",440*2**(j/6),.6,0.),bells(W("j6",w,-.05),(67+5*j,72+5*j),.28,.06)) for j,w in enumerate(("One","Two"))]; t=AT["j7"]-.05; add(t,"thud",32.,1.4,0.); t=W("j7","Nobody",-.05); add(t,"thud",40.,1.,0.); [add(t+.13*i,"bell",note(t,72-3*i),.28,0.) for i in range(4)]; t=W("j8","it's a tie",-.05); bells(t,(60,67,72,76,79),.36,.06); add(t,"thud",48.,.9,0.)
        # the law
        t0=W("k2","A soccer",-.10); [fx(t0+x,thump_(),g,0.) for x,g in((.50,.50),(.86,.30),(1.10,.18))]; t=W("k2","Thirty",-.05); [add(t+.03*j,"bell",note(t,67+(j*5)%19),.15,(j%7)/3.5-1) for j in range(24)]; t=W("k2","five or",-.05); bells(t,(67,74),.3,.1); t=W("k2","This planet",-.05); bells(t,(60,64,67,72,76,79),.36,.06); t=W("k3","round six",-.05); add(t,"thud",46.,1.,0.); fall_({i:float(DS6[i]) for i in range(32)},(),1.1,56,88); t=W("k4","And not",-.1); add(t,"thud",44.,.9,0.); fx(t,whoosh_(.6),.1); t=W("k4","or a billion",-.1); run_(t,.8,55,91,.24,24); bells(W("k4","With",-.05),(67,72),.26,.07)
        t0=W("k5","the average",-.05); [(add(t0+.25+.42*j,"wood",392*2**(j/8),.5,.5),bells(t0+.25+.42*j,(67+3*j,72+3*j),.24,.05)) for j in range(4)]; buzz(W("k5","always less",-.05),.5); buzz(W("k5","So some",-.05),.45); fall_({i:float(DH6[i]) for i in range(100)},(),.75,54,90); t=float(DH6.max())+.1; add(t,"thud",34.,1.2,0.)
        t=AT["k8"]-.1; [add(t+.07*i,"bell",note(t,64+3*i),.22,i/4.5-1) for i in range(9)]; t1=W("k8","And every",-.05); w=(W("k8","Round six",-.05)-t1-.25)/7; [(add(t1+w*j,"wood",330*2**(j/10),.45,.5),[add(t1+w*j+.05+.045*q,"soft",620+70*q+40*j,.20,.5) for q in range(6)]) for j in range(7)]; t=W("k8","Round six",-.05); bells(t,(60,64,67,72,76,79,84),.40,.06); add(t,"thud",46.,1.,0.); fx(AT["k9"]-.2,boing_(.7),.14,-.1); add(AT["k9"]+.33,"thud",60.,.8,0.)
        a=AT["l1"]-.1; add(a,"thud",40.,1.1,0.); fx(a,whoosh_(1.2,seed=18),.14,.4); bells(W("l1","donut",-.05),(72,79,84,88),.26,.06); [(fx(q-.04,crunch_(.95,np.random.default_rng(30+j)),.62,.1),add(q,"thud",52.,1.,0.),[fx(q+.13+.12*i,CR[i%6],.15,.2) for i in range(3)]) for j,(q,_) in enumerate(BT)]; t=W("l3","Tastes",-.05); bells(t,(67,72,76),.28,.08); t=AT["l4"]-.30; fx(t-.05,burp_(80.,.5),.22,.1); t=W("l4","Subscribe",-.05); add(t,"thud",46.,1.,0.); bells(t,(60,67,72,76,79,84),.36,.06); q=Z_("l4")+.45; add(q,"wood",392.,.6,0.); add(q+.14,"wood",392.,.6,0.); add(q+.42,"thud",50.,.9,0.); add(q+.42,"bell",note(q,72),.34,0.)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(TS[k]-.14,"whoosh") for k in TS if k!="open"]+[(st(n,c_)[0]-.1,"whoosh") for n,c_ in(("find","open"),("tease","open"),("how","rules"),("picks","rules"),("isles","r1"),("canada","r2"),("spain","r3"),("saudi","r3"),("quiz","sam"),("guiana","sam"),("people","core"),("table","core"),("zero","r5"),("soccer","law"),("why","law"),("quiz","law"))]; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+3*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.55; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.55
        return x[:n]
    def bed(s,n):
        LY=("kick","hat","fast","bass","pad","pluck"); lay={k:[] for k in LY}; hits=[(.02,.9)]; rise=[]; drone=[]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        GAME=(1.,.8,.55,1.,.45,.85); INFO=(.6,.4,.15,.85,.6,.85); SOFT=(.3,.25,0.,.7,.7,.7); FULL=(1.,.95,.95,1.,.45,1.); OFF=(0,.1,0,.3,.8,.2)
        for N,sc,a,b in STG:
            if N=="usa": at(a,*GAME); t=float(DO[IX9["us"]])+FT; rise.append((AT["o3"]-.3,t,.3)); hits.append((t,1.1)); at(t,0,.1,0,.3,.8,.2)
            elif N=="find": t=W("o5","chain",-.05); hits.append((t,1.)); at(a,0,.2,0,.4,.8,.3); at(t,*FULL); t=float(DW.max())+.1; rise.append((W("o5","chain",.6),t,.45)); hits.append((t,1.1)); at(t,0,.1,0,.3,.9,.3); at(W("o6","Every",-.05),*INFO)
            elif N=="tease": at(a,0,.15,0,.35,.95,.55)
            elif N=="bob": at(a,.35,.2,0,.8,.5,.7)
            elif N in("how","picks"): at(a,*INFO)
            elif N=="quiz": q0,q1=ask(sc); at(a,*(INFO if sc!="q" else SOFT)); sc=="r1" and (at(a,0,0,0,.3,.8,.2),at(AT["a2"]-.1,*INFO)); at(q0,0.,0.,0.,.25,.5,.45); at(q1,*INFO); sc=="q" and at(AT["d4"]-.05,0,.1,0,.3,.9,.2)
            elif N=="isles": at(a,*GAME); at(AT["a5"]-.05,.4,.3,0.,.7,.7,.6); at(AT["a7"]-.1,*INFO)
            elif N=="ones": at(a,0,0,0,.3,.8,.2); at(AT["b2"]-.1,*GAME)
            elif N=="canada": at(a,.3,.3,0,.7,.7,.6)
            elif N=="hans": at(a,0,.1,0,.3,.95,.35); at(W("b7","If it did",-.1),*INFO)
            elif N=="chain": at(a,0,.1,0,.3,.9,.2); t=float(DG[IX9["ca"]]); hits.append((t,1.)); rise.append((t+.2,float(DG[IX9["us"]]),.35)); hits.append((float(DG[IX9["us"]]),1.1)); at(W("b9","And it goes",-.1),*GAME)
            elif N=="two": at(a,0,0,0,.3,.8,.2); at(AT["c2"]-.1,*GAME); rise.append((AT["c3"]+1.,BITE,.35)); hits.append((BITE,1.2)); at(BITE,.2,.3,0,.5,.7,.3)
            elif N=="spain": at(a,*INFO); at(AT["c5"]-.05,.9,.6,.3,1.,.5,.8)
            elif N=="saudi": at(a,*GAME); t=W("c7","Ninety",-.05); hits.append((t,1.)); at(t,*SOFT)
            elif N=="sam": at(a,0,0,0,.3,.8,.2); at(AT["e2"]-.1,*GAME)
            elif N=="guiana": at(a,*SOFT); at(W("e6","France's longest",-.05),*INFO); at(AT["e7"]-.05,*GAME)
            elif N=="asia": at(a,*GAME)
            elif N=="europe": at(a,*SOFT); at(AT["g2"]-.1,*GAME); at(AT["g4"]-.05,.5,.35,.1,.9,.7,.7); at(AT["g6"]-.05,*FULL); t=float(DG[IX9["de"]]); hits.append((t,1.1)); at(t,0,.1,0,.3,.9,.3); at(AT["g10"]-.05,*GAME)
            elif N=="africa": at(a,*FULL); rise.append((AT["h1"]+1.,Z_("h1"),.35)); t=AT["h2"]-.05; hits.append((t,1.)); at(t,0,.2,0,.5,.9,.4); at(AT["h5"],0,0,0,.2,.6,0)
            elif N=="core": at(a,.3,.3,0,.8,.8,.7); at(AT["i3"]-.1,*INFO)
            elif N=="people": at(a,.0,.25,.1,.6,.9,.7); at(W("i5","can spread",-.1),*INFO)
            elif N=="table": at(a,.7,.5,.3,.9,.6,.95)
            elif N=="r5": at(a,*INFO); at(AT["j2"]-.1,0,0,0,.3,.8,.2); at(AT["j3"]-.1,*FULL); at(AT["j5"]-.05,.0,.2,0,.5,.9,.4)
            elif N=="zero": at(a,0,0,0,.2,.8,0); t=AT["j7"]-.05; rise.append((max(0,t-1.5),t,.5)); hits.append((t,1.4)); drone+=[(t-.05,0.),(t,.5),(AT["j8"]-.4,.4),(AT["j8"]-.2,0.)]; at(AT["j8"]-.1,*INFO)
            elif N=="bad": at(a,.35,.2,0,.8,.5,.7)
            elif N=="soccer": at(a,*SOFT); at(W("k2","A soccer",-.1),*GAME); t=AT["k4"]-.1; at(t,0,.1,0,.4,.9,.3); hits.append((t,1.)); at(W("k4","And not",-.1),*INFO)
            elif N=="why": at(a,*INFO); at(H0-.05,*FULL); t=float(DH6.max())+.1; rise.append((H0,t,.4)); hits.append((t,1.2)); at(t,0,.1,0,.3,.8,.2)
            elif N=="donut": hits.append((a+.1,1.)); at(a,*FULL); t=W("k8","Round six",-.05); hits.append((t,1.))
            elif N=="gag": at(a,0,.1,0,.3,.7,.3); [hits.append((q,.7)) for q,_ in BT[:3]]; at(AT["l4"]-.05,.6,.4,0.,.9,.5,.9); at(Z_("l4")+.67,0,0,0,0,.0,0)
            else: at(a,*INFO)
        for k in LY: z=sorted(lay[k],key=lambda q:q[0]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,BAR,dict(lay,rise=rise,drone=sorted(drone) or [(0,0)]),hits,key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.060/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6+s.noises(n)
