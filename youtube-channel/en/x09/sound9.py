"""x09, sound: the laser hums as long as it runs (deeper when it is fat), every country that is hit is one note of a run that climbs plus a sizzle, the rubber band twangs; music in 1.8-second bars that is quiet while people think"""
from scenes9c import *
import tune,ast
BAR=words.BAR; SR_=48000; KEYS={"open":0,"rules":0,"l1":0,"q1":2,"l2":2,"l3":4,"q2":-3,"l4":-3,"l5":-1,"q3":-5,"l6":0,"fast":2,"q4":-3,"turbo":4,"five":-5,"duel":0,"cta":0}; KT=sorted((TS[k],v) for k,v in KEYS.items())
def _take(names):
    f=open(os.path.join(H9,"..","x07","sound7.py")).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI)
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"x07","exec"),ns)
    return [ns[n] for n in names]
boing_,squeak_=_take(["boing_","squeak_"])
def key(t): return [v for a,v in KT if a<=t+.05][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/BAR)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
_rg=np.random.default_rng(7)
def zap_(d=.30,f0=2600.,f1=240.):
    """the shot at the beginning of a beam"""
    t=np.arange(int(d*SR_))/SR_; f=f1+(f0-f1)*np.exp(-t/.055); p=math.tau*np.cumsum(f)/SR_; return ((np.sin(p)+.4*np.sin(2*p)+.2*np.sign(np.sin(p)))*np.exp(-t/.11)*.6).astype(np.float32)
def sizzle_(d=.34,seed=1,dark=3):
    """something burns"""
    rg=np.random.default_rng(seed); n=int(d*SR_); t=np.arange(n)/SR_; w=rg.normal(size=n); w=w-np.convolve(w,np.ones(5)/5,"same"); w=np.convolve(w,np.ones(dark)/dark,"same"); cr=(rg.random(n)<.0022)*rg.uniform(.5,2.5,n); cr=np.convolve(cr,np.exp(-np.arange(60)/12.),"same"); return ((w*np.exp(-t/(d*.35))+cr*w*3*np.exp(-t/(d*.6)))*np.minimum(1,t/.004)).astype(np.float32)
def hum_(d,f=98.,fat=0.,seed=0):
    """the beam itself"""
    n=int(d*SR_); t=np.arange(n)/SR_; rg=np.random.default_rng(seed); w=np.interp(t,np.linspace(0,d,int(d*30)+2),rg.normal(size=int(d*30)+2)); f=f*(1-.42*fat); p=math.tau*np.cumsum(f*(1+.006*w))/SR_; y=sum(np.sin(p*k+k)/k**(.9 if k<7 else 1.3) for k in range(1,13)); y=np.tanh(y*(.7+.5*fat))*(.82+.18*np.sin(math.tau*31*t)); z=rg.normal(size=n); z=z-np.convolve(z,np.ones(7)/7,"same"); y=y*.5+z*.13*(1+.6*w); e=np.minimum(1,t/.05)*np.minimum(1,(d-t)/.10); return (y*e).astype(np.float32)
def whoosh_(d=.8,f0=200.,f1=1400.,seed=3):
    n=int(d*SR_); u=np.arange(n)/n; w=np.random.default_rng(seed).normal(size=n); a=np.convolve(w,np.ones(40)/40,"same")*2.6; b=w-np.convolve(w,np.ones(9)/9,"same"); return ((a*(1-u*.5)+b*.35*u)*np.sin(PI*u)**1.5).astype(np.float32)
def twang_(f=196.,d=.9):
    t=np.arange(int(d*SR_))/SR_; f_=f*(1+.05*np.exp(-t/.05)+.012*np.sin(math.tau*13*t)*np.exp(-t/.3)); p=math.tau*np.cumsum(f_)/SR_; return (sum(np.sin(p*k)*np.exp(-t*(2.5+1.8*k))/k**.7 for k in range(1,9))*np.minimum(1,t/.002)*.5).astype(np.float32)
def duck_(x): return x
ONS=[]      # when the laser runs: (from, to, pitch, fat)
for k,c_ in CUT.items(): f=1. if c_.thick else 0.; ONS.append((c_.a,c_.b,92. if f else 104.,f))
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v)
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); Z3=[sizzle_(.34,j) for j in range(6)]
        # every country that is hit: one note higher and a sizzle
        for name,cut,who in [("worst",CUT["worst"],lambda i:True)]+[(k,CUT[k],lambda i,j=j: FIRST[i]==j) for j,k in enumerate(CUTS)]+[("empty",CUT["empty"],lambda i:True)]:
            L=sorted((v,i) for i,v in cut.hit.items() if who(i)); n=len(L); fx(cut.a-.02,zap_(),.16,.3)
            for j,(t,i) in enumerate(L): u=j/max(1,n-1); add(t,"mar",note(t,60+26*u),.42,-.15+.3*(j%2)); add(t,"thud",86.,.34,0.); fx(t,Z3[j%6],.085,-.2+.4*(j%2))
        # countdowns
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.34,.07)
        for k,ws in(("b1",("A: three","B: thirteen","Or C")),("e1",("A: Chile","B: Tür","Or C")),("h1",("A: Indonesia","B: Vietnam","Or C")),("k1",("A: fifty","B: five","Or C"))): [add(W(k,w,-.03),"wood",392.*2**(i/6),.55,i/1.5-.66) for i,w in enumerate(ws)]; a=AT[k]-.05; bells(a,(67,72),.26,.06)
        # the calls of Bob
        for k in("a1","c1","d1","f1","g1","i1","j1","j2","j3","j4"): add(AT[k]-.05,"thud",46.,1.,0.); add(AT[k]-.05,"bell",note(AT[k],60),.30,0.)
        for k,w in(("c6","One hundred"),("a7","Twenty"),("a7","With")): t=W(k,w,-.05); add(t,"thud",46.,1.,0.); bells(t,(60,67,72),.32,.04)
        # opening
        t=AT["o3"]-.05; add(t,"thud",38.,1.1,0.); bells(t,(60,67,72,76),.36,.05); t2=W("o3","With",-.05); add(t2,"thud",44.,.9,0.); a=st("find")[0]; fx(a-.05,whoosh_(.9),.10); [add(a+.15+.6*i/18,"mar",note(a,80-1.2*i),.20,1-i/9) for i in range(18)]; t2=W("o4","the lines",-.05); [fx(t2+.16*j,zap_(.22,2000+170*((j*5)%7),300),.075,math.sin(j*2.1)*.7) for j in range(10)]; t3=W("o4","only",-.1); add(t3,"thud",46.,.9,0.); bells(t3,(72,76,79),.34,.07); t4=W("o5","find",-.1); bells(t4,(79,84),.36,.08); [add(t4+.3+k/12,"mar",note(t4,66+(k*5)%19),.16,math.sin(k*.4)*.7) for k in range(int((st("find")[1]-t4-.3)*12))]
        # rules
        t=W("r1","So I",-.05); add(t,"thud",52.,.9,0.); fx(t,boing_(.5),.10); bells(t+.12,(72,79),.30,.06); ts=W("r3","on sale",-.05); [add(ts+.06*j,"bell",note(ts,84+(j%2)*7),.30,0.) for j in range(3)]; add(ts+.2,"clack",1400.,.5,.3)
        k="r4"; t1=W(k,"Every",-.05); [fx(t1+.20+.155*j,zap_(.2,1900+230*((j*4)%7),300),.085,math.sin(j*2.1)*.7) for j in range(9)]; [bells(W(k,w,-.05),(67+4*j,74+4*j),.28,.06) for j,w in enumerate(("Every","It goes","And one"))]; t2=W(k,"It goes",.20); t3=W(k,"And one",-.3); [add(t2+(t3-t2)*i/30,"mar",note(t2,60+.9*i),.20,math.sin(i/30*2*PI)) for i in range(30)]; es=s.demo_hit(); add(es,"thud",50.,1.,0.); fx(es,sizzle_(.5,9),.14); bells(es,(76,72,67),.30,.08); fx(W(k,"Even",.15),zap_(),.14)
        ki=W("r5","Kiribati",-.05); [add(ki+.012*j*1.6,"bell",note(ki,72+(j*5)%17),.14,j/17-1) for j in range(33)]; buzz(W("r5","Nobody",-.05),.2); t=W("r6","Vatican",-.05); fx(AT["r6"]-.15,whoosh_(1.2,seed=5),.10); bells(t,(72,76,79,84),.32,.06)
        for PK in(PICKG,PICKM): [bells(p[1]-.02,(76,81),.24,.09) for p in PK]
        t=AT["a5"]-.05; bells(t,(79,76),.26); t=W("a6","One touch",-.05); buzz(t,.55); add(t,"thud",52.,.8,0.)
        # the empty line, the boat
        a,b=st("empty"); t2=W("b3","Not a",-.05); [add(a+.25+(t2-a-.3)*i/34,"tick",700+22*i,.20,(i%7)/3.5-1) for i in range(34)]; add(t2,"thud",40.,1.,0.); bells(t2,(60,67,72),.30,.05); t=AT["b4"]-.1; [add(t+.28*i,"bell",note(t,88-5*(i%2)),.24,.2) for i in range(4)]; fx(t+.1,whoosh_(1.2,seed=8)*.8,.07,-.2)
        # France in South America
        h=CUT["l2"].hit[IX9["fr"]]; add(h+.35,"bell",note(h,79),.30,-.5); t=AT["c4"]; bells(t,(67,74),.28,.08); t=W("c4","They",-.05); [add(t+.15*i,"bell",note(t,88+(i%2)*5),.30,(-.4,.3)[i%2]) for i in range(3)]; t=W("c4","rockets",-.25); fx(t-.1,whoosh_(2.2,seed=11),.20,0.); add(t,"thud",44.,1.,0.)
        t=AT["d3"]+.45; bells(t,(76,83),.28,.07); t=W("d4","one in",-.05); add(t,"thud",46.,.9,0.); bells(t,(72,76,79),.30,.06); buzz(W("d4","Bad",-.05),.45)
        for n in range(2): a=st("wall",None,n)[0]; [add(a+.05+.9*i/40,"mar",note(a,64+(i*7)%19),.15,(i%9)/4.5-1) for i in range(40)]
        # the rubber band
        a=st("band")[0]; te=W("e4","rubber",.05); fx(te+.02,twang_(147.),.24,-.3); fx(te+.27,twang_(220.),.20,.2); add(te,"thud",70.,.6,-.2); t=W("e4","The laser",-.05); buzz(t,.35); tl=W("e4","The longer",-.05); [fx(tl+.45*j,twang_(147*2**(j/6),.5),.11,0.) for j in range(3)]
        t1=W("e5","Divide",-.1); fx(t1+.45,twang_(165.,.8),.16,-.2); fx(t1+.62,twang_(110.,.8),.16,-.2); [add(t1+.45+.8*i/14,"soft",500+70*i,.22,i/7-1) for i in range(14)]; qe=W("e5","by the",-.2); run_(qe,.6,55,79,.30,10)
        for w,n in(("Türkiye",10),("Chile",5)): t=W("e5",w,-.1); [(add(t+j*.9/n,"wood",330+30*j,.5,j/n*1.4-.7),add(t+j*.9/n,"bell",note(t,67+2*j),.24,j/n*1.4-.7)) for j in range(n)]; add(t+.95,"thud",50.,.8,0.)
        h=CUT["l4"].hit[IX9["cl"]]+.15; fx(h,twang_(147.),.20,0.)
        # Kiribati
        h=CUT["l5"].hit[IX9["ki"]]; add(h,"thud",38.,1.2,0.); fx(h,sizzle_(.7,4),.18); buzz(h+.08,.6); t=W("g5","It's",-.05); [add(t+.03*j,"bell",note(t,72+(j*5)%17),.15,j/17-1) for j in range(33)]; t=W("g5","fifty",-.05); bells(t,(67,72,76),.28,.06); t=W("g5","But",-.05); bells(t,(72,79,84),.30,.06); t=W("g6","The Phil",-.05); bells(t,(72,76,79),.28,.07); t=W("g7","The Phil",-.05); q=Z_("g7"); [add(t+(q-t)*i/40,"tick",600+45*i,.20,(i%9)/4.5-1) for i in range(40)]; add(q,"thud",44.,.9,0.); buzz(q+.05,.45)
        # through the Earth
        t1=W("h4","Look",-.05); fx(t1-.1,whoosh_(1.3,seed=13),.11); run_(t1+.55,.5,76,48,.36,9); t=W("h4","Brazil is",-.05); bells(t,(60,67,72,79),.32,.05); t3=W("h4","And a",-.05); [(add(t3+.45*j,"bell",note(t3,64+4*j),.28,j/2-.7),add(t3+.45*j+.9,"bell",note(t3,71+4*j),.24,.7-j/2)) for j in range(4)]; t=AT["h5"]-.05; add(t,"thud",46.,.9,0.); buzz(t+.1,.5); a=st("never")[0]; [add(a+.15+.05*j,"clack",800+45*((j*5)%9),.30,(j//6)*.7-.7) for j in range(17)]; buzz(W("h6","Italy",-.05),.5)
        h=CUT["l6"].hit[IX9["ph"]]; add(h,"thud",40.,1.1,0.); buzz(h+.08,.55); h=CUT["l6"].hit[IX9["br"]]; add(h,"thud",40.,1.,0.); bells(h,(60,67,72),.3,.05); t=W("i6","Nauru",-.05); bells(t,(72,76,79,84),.32,.06); bells(AT["i7"],(67,72,76),.26,.08)
        t=AT["j6"]-.02; [add(t+.05*i,"mar",note(t,80-1.5*i),.18,i/8-1) for i in range(14)]
        # turbo
        for a,j0,j1,st_ in((TB["a1"],10,100,2),(TB["a2"],100,1000,13)): [fx(float(TLINE[j]),zap_(.16,1500+190*((j*7)%9),260),.060,math.sin(j*2.1)*.75) for j in range(j0,j1,st_)]
        L=sorted(float(DG[i]) for i in range(N9) if 10<=FIRST[i]<1000); [add(t,"mar",note(t,62+24*j/len(L)),.26,(j%9)/4.5-1) for j,t in enumerate(L)]; a=st("turbo1")[0]; add(a+.02,"thud",40.,1.1,0.); bells(a+.02,(60,67,72,79),.34,.04)
        for k,w in(("l1","Only"),("l2","And")): t=AT[k]-.03; add(t,"thud",42.,1.1,0.); bells(t,(60,67,72),.34,.04); t=W(k,w,-.05); bells(t,(72,79,84),.32,.07)
        # the last five
        [bells(W("m1",FNAME[k],-.08),(67+3*j,74+3*j),.34,.06) for j,k in enumerate(FIVE)]; bells(AT["m2"],(76,79,84),.28,.07); tb=W("m3","rubber",-.1); [fx(tb+.10*j,twang_(f,.5),.10,j/2-1) for j,f in enumerate((110,165,262,196,392))]; t=W("m3","A line",-.05); [add(t+.25+.1*j,"wood",440+60*j,.42,j/2-1) for j in range(5)]; t=W("m4","the Vat",-.1); run_(t,.7,55,79,.34,10); bells(t+.7,(72,76,79),.3,.05); t=W("m4","One in",-.05); bells(t,(64,60),.3,.12); bells(AT["m5"],(72,76,79,84),.28,.07)
        t8=AT["m8"]; [add(t8+1.5*(i/27)**.8,"clack",700+38*i,.50,0.) for i in range(28)]; fx(t8+1.0,whoosh_(1.3,seed=17),.16); t9=AT["m9"]-.25; add(t9,"thud",34.,1.3,0.); fx(t9,zap_(.6,1500,70),.24); t=W("m9","Now",-.05); [add(t+.12*j,"bell",note(t,67+3*j),.26,j/2-1) for j in range(5)]; t=W("m9","The laser",-.05); add(t,"thud",40.,1.,0.); t=W("m9","Suddenly",-.05); [add(t+.10*j,"bell",note(t,72+(j%2)*4),.30,j/2-1) for j in range(5)]
        # the duel
        for k in("sg","sm","mc"): t=DUEL[k]; add(t,"thud",38.,1.1,0.); fx(t,sizzle_(.5,3),.15); buzz(t+.05,.45); add(t-.35,"bell",note(t,72),.26,0.)
        a=st("split")[0]; add(a,"thud",44.,1.,0.); [add(W("n2",w,-.03),"thud",42.,1.,(-.5,0.,.5)[i]) for i,w in enumerate(("Gut","versus","Math"))]
        for k,p in(("va",.5),("nr",-.5)): t=MISS[k]; fx(t-.5,whoosh_(1.1,seed=21),.22,p); add(t,"thud",36.,1.2,p); bells(t+.25,(79,76,72),.28,.07)
        t=AT["n6"]; d_=DUEL["va"]
        while t<d_-.25: add(t,"thud",46.,.75,0.); add(t+.15,"thud",42.,.5,0.); t+=.52
        add(d_,"thud",32.,1.4,0.); fx(d_,sizzle_(.9,6),.26,.4); fx(d_,zap_(.7,1200,50),.22,.3); [add(d_+.5+.16*i,"bell",note(d_,72-3*i),.28,.4) for i in range(3)]
        t=AT["n8"]-.05; add(t,"thud",44.,1.1,0.); bells(t,(60,64,67,72,76,79,84,88),.40,.07); [add(t+.7+.05*i,"mar",note(t,84+(i*5)%14),.15,(i%5)/2.5-1) for i in range(34)]; t=AT["n9"]-.05; add(t,"thud",46.,1.,0.); bells(t,(67,72,76,79,84),.36,.07)
        t=W("n10","But with",-.05); run_(t+.1,.6,55,79,.30,9); bells(W("n10","I win",-.05),(72,79),.28); t=AT["n11"]; run_(t+.05,.5,55,67,.30,7); t=W("n12","Even",-.1); [(add(q,"thud",46.,1.,0.),bells(q,(60,67,72),.3,.05)) for q in(t,W("n12","as long",-.05),W("n12","nobody"))]
        # your turn
        a=st("table")[0]; [add(a+.05+.016*j,"tick",800+14*j,.16,(j%17)/8.5-1) for j in range(60)]; bells(a,(67,72,79),.3,.07); tc=W("p2","write",-.1); bells(tc,(72,76,79),.34,.07); tw2=W("p2","I'll tell",-.05); [add(tw2+.2*j,"bell",note(tw2,72+4*j),.28,.3) for j in range(4)]; t=AT["p3"]; add(t,"thud",48.,.9,0.); bells(t,(67,74,79,86),.34,.05)
        # the beam around the hole
        t1=Z_("q1")+.35; t2=AT["q2"]-.03; add(AT["q1"]-.05,"thud",44.,1.,0.); fx(t1-.02,zap_(.35),.18,-.6); [add(t1+(t2-t1)*i/16,"soft",500+110*i,.26,math.sin(i/16*2.6*PI-PI/2)) for i in range(16)]; add(t2,"thud",36.,1.3,0.); fx(t2,sizzle_(.8,12),.24); fx(t2+.02,boing_(.6),.14); [add(t2+.15+.08*i,"bell",note(t2,(88,91)[i%2]),.16,(i%3)/1.5-.7) for i in range(7)]; bells(AT["q3"],(72,79),.24,.08); t=AT["q4"]; bells(t+.1,(79,76),.26,.1); q=Z_("q4")+.25; add(q,"wood",392.,.6,0.); add(q+.14,"wood",392.,.6,0.); add(q+.42,"thud",50.,.9,0.); add(q+.42,"bell",note(q,72),.34,0.)
        return E
    def demo_hit(s):
        """second at which the laser touches the Canary Islands in the rules"""
        k="r4"; t5=W(k,"smallest",.0); es=Cut(thru(-15.55,27.95,194),(-11.,46.),[(W(k,"Even",-.05)+.2,0.),(t5+.25,18.3),(st("how")[1]+.3,46.)],[(0.,640)],sig=.4); return es.hit.get(IX9["es"],t5)
    def track(s,out):
        s.fx=[]; s.UI=[(TS[k]-.14,"whoosh") for k in TS if k!="open"]+[(st(n,c_)[0]-.1,"whoosh") for n,c_ in(("find","open"),("how","rules"),("picks","rules"),("empty","q1"),("wall","l3"),("band","q2"),("ruler","q2"),("dots","l5"),("through","q3"),("never","q3"),("newpick","l6"),("cut8","fast"),("cut9","fast"),("cut10","fast"),("wall","fast"),("turbo2","turbo"),("knob","five"),("split","duel"),("win","duel"),("lesson","duel"),("cta","cta"),("gag","cta"))]
        return super().track(out)
    def noises(s,n):
        """the laser and the few sounds that are not notes"""
        x=np.zeros((n+3*SR_,2),np.float32)
        def put(t,y,g,p):
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414
        R_=ONS+[(TB["a1"],TB["b1"],118.,0.),(TB["a2"],TB["b2"],132.,0.),(AT["m9"]-.25,st("knob")[1],80.,1.),(Z_("q1")+.35,AT["q2"]+.06,100.,1.)]; k="r4"; R_.append((W(k,"Even",.15),st("how")[1],104.,0.)); R_.append((W(k,"Every",.15),W(k,"It goes",-.1),118.,0.))
        V=[(AT[q]-.05,Z_(q)+.05) for q in AT]
        for j,(a,b,f,fat) in enumerate(R_):
            if b-a<.05: continue
            y=hum_(b-a,f,fat,j); t=a+np.arange(len(y))/SR_; d=np.ones(len(y),np.float32)      # quieter while somebody speaks
            for u,v in V:
                if v>a and u<b: d=np.minimum(d,1-.62*np.clip(np.minimum((t-u)/.12+1,(v-t)/.2+1),0,1)).astype(np.float32)
            put(a,y*d,.040+.022*fat,.15)
        for t,y,g,p in s.fx: put(t,y,g,p)
        return x[:n]
    def bed(s,n):
        LY=("kick","hat","fast","bass","pad","pluck"); lay={k:[] for k in LY}; hits=[(.02,.9)]; rise=[]; drone=[]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        GAME=(1.,.8,.55,1.,.45,.85); INFO=(.6,.4,.15,.85,.6,.85); Q_=(.35,.25,0.,.7,.55,.6); FULL=(1.,.95,.95,1.,.45,1.)
        for N,sc,a,b in STG:
            if N=="worst": at(a,*GAME); t=AT["o3"]-.05; rise.append((AT["o2"]+1.5,t,.35)); hits.append((t,1.2)); at(t,0,.1,0,.3,.8,.2); at(W("o3","With",-.05),.6,.4,.2,.8,.5,.5)
            elif N=="find": at(a,.3,.3,.1,.7,.7,.7); t=W("o4","only",-.1); hits.append((t,.9)); at(AT["o5"]-.1,*FULL)
            elif N=="gun": at(a,.35,.2,0,.8,.5,.7)
            elif N in("how","picks"): at(a,*INFO)
            elif N=="cut": at(a,0,.2,0,.5,.7,.3); k={"l1":"a2","l2":"c2","l3":"d2","l4":"f2","l5":"g2","l6":"i3"}[sc]; at(AT[k]-.1,*GAME); sc=="l1" and at(AT["a5"]-.05,.4,.3,.0,.7,.6,.6); sc=="l2" and (at(AT["c3"],*INFO),at(AT["c6"]-.1,*GAME)); sc=="l3" and at(AT["d3"],*INFO)
            elif N=="gone": hits.append((a+.1,1.)); at(a,.5,.4,.1,.8,.7,.7)
            elif N=="quiz": q0,q1=ask(sc); at(a,*INFO); at(q0,0.,0.,0.,.25,.5,.45); at(q1,*INFO)
            elif N=="empty": at(a,.3,.3,0.,.7,.7,.6); at(W("b3","And this",-.05),.7,.5,.25,.9,.6,.8)
            elif N=="wall": at(a,.5,.4,.2,.9,.6,.95)
            elif N=="band": at(a,*INFO)
            elif N=="ruler": at(a,0,.2,0,.4,.8,.4); at(W("e5","Divide",-.1),*INFO); at(W("e5","Türkiye",-.1),.9,.7,.5,1.,.5,.9)
            elif N=="dots": at(a,.0,.1,0.,.4,.9,.4); at(W("g5","Switz",-.05),*INFO)
            elif N=="through": at(a,.0,.15,0.,.3,.9,.4); at(W("h4","And a",-.05),.5,.35,.15,.8,.7,.7); drone+=[(W("h4","Look",-.1),0.),(W("h4","Look",.4),.45),(W("h4","And a",-.1),.45),(W("h4","And a",.3),0.)]
            elif N=="never": at(a,.5,.35,.1,.85,.6,.8); hits.append((a,.8))
            elif N=="newpick": at(a,.3,.25,0.,.8,.6,.8)
            elif N.startswith("cut"): at(a,*FULL); hits.append((a+.05,.6))
            elif N=="turbo1": rise.append((max(0,a-1.2),a,.35)); hits.append((a,1.1)); at(a,1.,1.,1.,1.,.3,1.); t=AT["l1"]-.05; rise.append((a+1.,t,.45)); hits.append((t,1.1)); at(t,0,.1,0,.3,.9,.3)
            elif N=="turbo2": hits.append((a,1.)); at(a,1.,1.,1.,1.,.3,1.); t=AT["l2"]-.05; rise.append((a+1.,t,.5)); hits.append((t,1.2)); at(t,0,.1,0,.3,.9,.3)
            elif N=="five": at(a,.0,.2,0.,.5,.9,.6); at(AT["m3"]-.05,*INFO)
            elif N=="knob": at(a,.0,.1,0.,.35,.8,.3); t=AT["m9"]-.25; rise.append((AT["m8"],t,.55)); hits.append((t,1.4)); at(t,.9,.6,.3,1.,.5,.7); drone+=[(t-.05,0.),(t,.5),(b-.1,.5),(b,0.)]
            elif N=="three": at(a,*FULL)
            elif N=="split": at(a,0,0,0,.3,.8,.1); drone+=[(a-.05,0.),(a+.1,.7),(AT["n6"],.8),(DUEL["va"]-.02,1.),(DUEL["va"]+.1,0.)]; rise.append((AT["n6"]+.3,DUEL["va"],.55)); hits+=[(MISS["va"],.8),(MISS["nr"],.8),(DUEL["va"],1.4)]; at(DUEL["va"],0,0,0,0,.3,0)
            elif N=="win": hits.append((a+.1,1.2)); at(a,*FULL)
            elif N=="lesson": at(a,*INFO); t=W("n12","Even",-.1); hits.append((t,.9)); at(t,.3,.2,0.,.8,.8,.6)
            elif N=="table": at(a,.7,.5,.3,.9,.6,.95)
            elif N=="cta": at(a,.9,.7,.5,1.,.6,1.)
            elif N=="gag": at(a,.0,.1,0,.3,.7,.3); t1=Z_("q1")+.35; t2=AT["q2"]-.03; rise.append((t1,t2,.4)); hits.append((t2,1.2)); at(t2,0,0,0,0,.5,0); at(AT["q3"],.4,.3,0.,.8,.5,.8); at(Z_("q4")+.67,0,0,0,0,.0,0)
            else: at(a,*INFO)
        for k in LY: z=sorted(lay[k],key=lambda q:q[0]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,BAR,dict(lay,rise=rise,drone=sorted(drone) or [(0,0)]),hits,key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.060/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6+s.noises(n)
