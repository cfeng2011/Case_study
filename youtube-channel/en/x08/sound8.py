"""x08, sound: the balls of the machine click when they really hit something (taken from the simulation), every country that is eaten is one note of a run that climbs, slurp and chomp, a burp after every big meal; music in 1.8-second bars that is quiet while a ball is on its way"""
from scenes8c import *
import tune,importlib.util as _u
_s=_u.spec_from_file_location("sound7",os.path.join(H8,"..","x07","sound7.py"))
BAR=words.BAR; SR_=48000; KEYS={"open":0,"rules":0,"x":2,"y":2,"b":4,"j":5,"a":0,"s":-3,"v":-3,"t":2,"n":4,"g":5,"fin":0,"odds":2,"never":-3,"up":-5,"four":5,"cta":0}; KT=sorted((TS[k],v) for k,v in KEYS.items())
# the noises of Bob (slurp, chomp, burp) are those of x07: only the functions, not the film
def _take(names):
    import ast; f=open(os.path.join(H8,"..","x07","sound7.py")).read(); T=ast.parse(f); ns=dict(np=np,math=math,SR_=SR_,PI=PI)
    for n in T.body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"x07","exec"),ns)
    return [ns[n] for n in names]
crunch_,res,slurp_,burp_,boing_,squeak_=_take(["crunch_","res","slurp_","burp_","boing_","squeak_"])
def key(t): return [v for a,v in KT if a<=t+.05][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/BAR)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
def hits_(sim,tc,a,b,most=15):
    """the seconds between a and b at which balls hit each other or the glass: (second, how hard 0…1, side)"""
    A,w,ts=sim; f0,f1=[int(max(0,min(len(A)-4,(ts+t-tc)*60))) for t in(a,b)]; P_=A[f0:f1+3,:,:3]; V=np.diff(P_,axis=0)*60; D=np.linalg.norm(np.diff(V,axis=0),axis=2); D[:,w]*=(P_[2:,w,2]<1.); o=[]
    for f in range(len(D)):
        for j in np.where(D[f]>1.0)[0]: o.append((tc-ts+(f0+f+1)/60,min(1.,D[f,j]/5),float(P_[f+1,j,0])))
    o.sort(key=lambda q:-q[1]); return o[:int(most*(b-a))]
RED_=("x","y","b","j","a","s","v","t","n","g","fin","up")
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v)
        def run_(t,d,m0,m1,g=.3,n=None,kind="mar"): n=n or max(3,int(d*14)); [add(t+d*i/n,kind,note(t,m0+(m1-m0)*i/max(1,n-1)),g*(.65+.35*i/n),0.) for i in range(n)]
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.))
        def clicks(sim,tc,a,b,g=.16,most=15): [add(t,"clack" if h>.5 else "tick",1500.+700*((i*7)%5)/5-500*h,g*(.25+.75*h),x*.8) for i,(t,h,x) in enumerate(hits_(sim,tc,a,b,most))]
        # every country that is eaten: one note of a run that climbs; few countries: also a thud
        for k,m in MEAL.items():
            J=sorted(m["T"].values()); n=len(J)
            for j,t in enumerate(J): u=j/max(1,n-1); add(float(t),"mar",note(t,62+26*u),.40 if n<60 else .30,.45); n<10 and add(float(t)+.02,"thud",70.,.7,.3)
            if n<10: [[add(float(t)-FL_*.55+.030*q,"tick",1200+90*q,.10,-.2+.1*q) for q in range(6)] for t in J]
        # the countdowns
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.34,.07)
        # a ball is drawn: clicks, up the tube, the letter, its place in the alphabet
        for N,sc,a,b in STG:
            if N!="draw": continue
            l,k=DRAW[sc]; tb=AT[k]; p=pool(sc); sim=lotto(len(p),SEEDS[sc],7.); tc=tb-.80; clicks(sim,tc,a,min(b,tb+.5)); [add(tc+.03*i,"soft",500+70*i,.14,0.) for i in range(9)]; add(tb-.06,"thud",46.,1.,0.); add(tb-.06,"bell",note(tb,67),.42,0.); add(tb-.04,"bell",note(tb,79),.28,0.); s.fx.append((tc+.18,pop_(),.22,0.))
        for S_,L in DRAWN.items():
            for l,t in L: j=A8.ABC26.index(l); add(t+.62 if S_!="four" else t+.5,"bell",note(t,84),.24,(j/25)*1.2-.8); S_=="four" and (add(t,"thud",46.,1.,0.),add(t,"bell",note(t,72),.40,0.),s.fx.append((t-.28,pop_(),.18,0.)))
        # opening
        add(.02,"thud",40.,1.,0.); q=W("o1"," A ",-.10); [add(q+.55*i/30+.02,"mar",note(q,60+.9*i),.26,(i%9)/4.5-1) for i in range(30)]; t=W("o3","One letter",-.05); add(t,"thud",46.,1.,0.); bells(t,(72,79),.34,.05); t=W("o3","one hundred",-.05); add(t,"thud",40.,1.,0.); buzz(t+.05,.5)
        t0=W("o4","twenty",-.1); [add(t0+.03*j,"bell",note(t0,67+.8*j),.20,math.sin(j*.5)) for j in range(25)]; t1=W("o4","only one",-.05); q=AT["o5"]-.05; [add(t1+k/14,"mar",note(t1,64+(k*5)%21),.18,math.sin(k*.4)*.7) for k in range(int(max(0,(q-t1))*14))]; bells(AT["o5"],(79,84),.34,.08)
        # rules
        k="r2"; a,b=st("machine","rules"); tc=W(k,"They come",.55); clicks(lotto(26,7,16.),tc,a+.1,b,.12,11); s.fx.append((tc+.18,pop_(),.22,-.2)); add(tc+.74,"thud",50.,.9,.2); bells(tc+.74,(67,79),.34,.04); [bells(W(k,"If your",-.1)+.12*j,(72+3*j,),.3) for j in range(3)]; th=W(k,"has that",-.05); [add(th+.07*j,"wood",520.,.4,0.) for j in range(2)]; te=W(k,"Bob eats",.10); [(add(te+.50+.28*j,"mar",note(te,64+5*j),.5,.3),add(te+.52+.28*j,"thud",70.,.8,.3),s.fx.append((te+.50+.28*j,crunch_(.8),.22,.3)),s.fx.append((te+.18+.28*j,slurp_(.34,420,2400,j),.09,.3))) for j in range(2)]; bells(W(k,"The last",-.05),(72,76,79,84),.34,.08)
        F_=first("SAINT VINCENTAND THEGRENADINES"); th=W("r4","handle",-.10); tc=W("r5","twelve",-.1); t0=W("r3","Saint",-.05); [add(t0+.02*i,"tick",800+30*i,.22,i/15-1) for i in range(28)]; [add(th+.035*m+.05,"clack",900+60*m,.34,m/6-1) for m in range(len(F_))]; tg=W("r4","Bob needs",.25); s.fx+=[(tg-.05,slurp_(.24,300,1600,5),.10,.5),(tg+.16,boing_(.55),.14,0.)]; add(tg+.14,"thud",80.,.8,0.); [add(tc+.085*m,"bell",note(tc,64+1.6*m),.34,m/6-1) for m in range(len(F_))]
        t=W("r6","Fiji",-.05); bells(t,(72,79),.3); [(add(W("r6",w,-.05),"clack",1000.,.5,0.),add(W("r6",w,-.05),"bell",note(t,74+4*i),.38,0.)) for i,w in enumerate(("F, I","I, J","J."))]; bells(W("r6","No country",-.05),(79,84),.28)
        # the lottery: single moments
        t=W("x2","Only",-.05); bells(t,(67,72),.28); [add(W("x2","Do you",-.05)+.12*j,"wood",440.+110*j,.5,j-.5) for j in range(2)]; t=W("x4","Mexico",-.05); bells(t,(72,76,79),.26,.07); t=W("x4","gone",.3); buzz(t,.6); bells(AT["y3"],(79,76),.28); t=W("y5","only one",-.05); bells(t,(72,79,84),.28)
        for k_,w in(("b2","Forty-three"),("a3","One hundred")): t=W(k_,w,-.05); add(t,"thud",42.,1.,0.); bells(t,(60,67,72),.34,.04)
        for k_ in("b3","j4"): bells(AT[k_],(76,81),.24,.09)
        t=AT["j5"]; bells(W("j5","one in",-.05),(72,76,79,84),.30,.06); add(W("j5","one in",-.05),"thud",50.,.8,0.); buzz(AT["a2"]-.05,.5)
        for PK in(PICKG,PICKM):
            for p in PK: bells(p[1]-.02,(76,81),.24,.09); S_="up" if p[2]==TS["four"] else "g1"; d=float(DEAD[S_][IX[p[0]]]); d<1e8 and buzz(d+.30,.34)
        a=st("grid","a")[0]; [add(a+.05*i,"mar",note(a,62+1.7*i),.26,(i%6)/2.5-1) for i in range(14)]; bells(W("a5","Then pick",-.05),(72,76,79),.3,.07); q0=Z_("a5"); d=(AT["a6"]-q0)/3; [(add(q0+d*i,"wood",660.,.40,0.),add(q0+d*i,"tick",1500.,.35,0.)) for i in range(3)]
        a,b=st("none","v"); t=AT["v3"]-.05; [add(a+.55+.42*i,"tick",900.,.30,(i%2)*1.2-.6) for i in range(int((t-a-.55)/.42))]; buzz(t+.35,.7); s.fx.append((t+.2,boing_(.5),.10,.5)); bells(W("n2","four",-.05),(72,79,84),.3)
        # the last three
        a=st("three","fin")[0]; bells(a+.12,(60,67,72),.34,.10); te=[W("f2",w,-.15) for w in("share a C","share an E","share an R")]; [(run_(t,.35,60+4*i,74+4*i,.24,6),add(t+.25,"bell",note(t,76+3*i),.38,(-.5,.5,0.)[i])) for i,t in enumerate(te)]; [bells(W("f3",w,-.05),(67+3*i,74+3*i,79+3*i),.34,.06) for i,w in enumerate(("C: ","E: ","R: "))]; [add(W("f3",w,.05),"thud",52.,.9,0.) for w in("C: ","E: ","R: ")]; t=W("f4","one in",-.05); bells(t,(76,72,67),.30,.10)
        a=st("draw","fin")[0]; tb=AT["f7"]-.9; d_=.45
        while a<tb: add(a,"thud",48.,.55,0.); add(a+.16,"thud",44.,.35,0.); a+=.62
        t1=AT["f9"]-.05; add(t1,"thud",44.,1.1,0.); bells(t1,(60,64,67,72,76,79,84,88),.40,.08); [add(t1+.7+.05*i,"mar",note(t1,84+(i*5)%14),.16,(i%5)/2.5-1) for i in range(36)]; buzz(AT["f8"],.6); bells(W("f9","Nobody"),(79,76),.26)
        # all games
        t=W("l1","gone",-.05); buzz(t,.5); t=W("l2","best",-.05); bells(t,(72,76,79,84),.34,.07); t=W("l2","can lose",-.05); add(t,"thud",48.,1.,0.); bells(t,(67,64,60),.34,.10); bells(W("l2","So you",-.05),(72,79),.28)
        a=st("orders","odds")[0]; t3=W("l3","There are",-.1); t5=W("l5","It doesn't",-.05); [add(a+k/9,"clack",1000+110*((k*5)%7),.22,(k%5)/2.5-1) for k in range(int((t5-.25-a)*9))]; [add(t3+1.5*i/27,"mar",note(t3,60+i),.34,i/13.5-1) for i in range(27)]; t=W("l3","septillion",-.1); add(t,"thud",40.,1.,0.); bells(t,(60,67,72,76),.34,.05)
        for t0 in(W("l5","which order",-.35),W("l5","letters came",-.15)): [add(t0+.09*j,"bell",note(t0,67+4*j),.32,j/3-.5) for j in range(4)]; add(t0+.45,"soft",900.,.3,.3)
        bells(W("l5","It only",-.05),(72,79),.3); t=W("l5","And that's",-.05); run_(t,.9,60,84,.34); add(t+.9,"thud",46.,.9,0.); a,b=st("orders","odds"); clicks(lotto(22,44,16.),0.,0.,0.01,.0)
        sh=[(W("l6","Fiji",-.05),84),(W("l6","Togo",-.05),82),(W("l6","Peru",-.05),74),(W("l6","Peru",.5),72),(W("l6","Peru",.7),71),(W("l6","Peru",.9),69),(W("l6","And Chile",-.05),64)]; [(run_(t,.40,57,m,.28,7),add(t+.42,"bell",note(t,m),.30,0.)) for t,m in sh]; t=AT["l8"]; run_(t,.5,50,88,.40,12); add(t+.5,"thud",42.,1.,0.)
        # never
        t0=W("z1","Eighty",-.05); [add(t0+.010*j*1.,"mar",note(t0,60+j*.3),.15,(j%14)/7-1) for j in range(84)]; t=W("z1","exactly",-.05); [add(t+.3*i/8,"mar",note(t,72-3*i),.30,0.) for i in range(8)]; t=W("z1","zero",-.08); add(t,"thud",38.,1.1,0.); buzz(t+.02,.7)
        a=AT["z3"]; [add(st("mali","never")[0]+.10+.04*j,"tick",800+40*j,.3,j/3-1) for j in range(7)]; t=W("z3","hiding",-.1); add(t+.2,"soft",700.,.35,0.); t=W("z3","Mali",-.10); bells(t,(72,76,79,84),.36,.05); HT=[W("z4","Every ball",q) for q in(.15,.62,1.09,1.56)]; [(add(t+.28,"wood",300.,.55,0.),add(t+.30,"wood",240.,.5,0.),add(t,"soft",900.,.25,.5)) for t in HT]; t=W("z4","never",-.05); buzz(t,.7)
        for k_,w,o in(("z5","Oman",0),("z5","Niger",1),("z6","Togo",0),("z6","Yemen",0),("z6","Spain",0),("z6","India",0),("z6","Sudan",0),("z6","Tunisia",0)): t=W(k_,w,0.,o); [add(t-.14+.035*j+.20,"bell",note(t,69+3*j),.24,j/3-.8) for j in range(5)]
        for k_,w in(("z5","Romania"),("z5","Inside Nig"),("z6","Portugal"),("z6","Germany"),("z6","Pakistan"),("z6","And inside"),("z7","Austr")): t=W(k_,w,-.1); [add(t+.02*j,"tick",800+40*j,.24,j/4-1) for j in range(8)]
        bells(AT["z8"]+.1,(72,76,79,84,88),.30,.05); buzz(AT["z10"]+.05,.7); t=W("z11","the Democratic",-.05); [add(t+.012*j,"tick",700+20*j,.22,(j%10)/5-1) for j in range(28)]; t=W("z11","Seventy",-.1); [add(t+.022*j,"mar",note(t,60+j*.36),.24,(j%14)/7-1) for j in range(74)]; add(t,"thud",46.,1.,0.); bells(t+1.68,(72,76,79,84),.34,.05); add(AT["z12"]+.5,"soft",300.,.3,0.); a=st("list","never")[0]; [add(a+.10+.016*j,"tick",900+12*j,.12,(j%17)/8.5-1) for j in range(84)]; t=Z_("z13"); bells(t,(76,83),.3)
        # upside down
        add(AT["u1"]-.08,"thud",48.,1.,0.); t=W("u1","Upside",-.05); s.fx.append((t,boing_(.7),.16,0.)); [add(t+.45*i/12,"soft",1500-90*i,.26,i/6-1) for i in range(12)]; [add(AT["u2"]-.15+.45*i/12,"soft",500+90*i,.26,1-i/6) for i in range(12)]; t2=W("u2","Now you",-.05); bells(t2,(67,79),.34,.04); bells(t2+.25,(72,76,79),.3,.06); buzz(W("u2","If you",.05),.5); bells(AT["u3"],(72,79),.28); buzz(W("u4","Not",-.05),.55); t5=W("u4","I'm taking",-.05)+.25; [(add(t5+.05*m,"bell",note(t5,60+1.5*m),.28,m/8-1),add(t5+.05*m,"clack",900+50*m,.25,m/8-1)) for m in range(17)]
        t=W("u7","One hundred",-.05); add(t,"thud",42.,1.,0.); [bells(W("u8",w,-.05),(72+3*i,79+3*i),.30,.06) for i,w in enumerate(("Iraq","Qatar","Mozam","And Equa"))]
        for k_ in("u9","u11"): t=AT[k_]; add(t-.05,"thud",46.,1.,0.); add(t-.05,"bell",note(t,70),.42,0.); s.fx.append((t-.5,pop_(),.20,.5)); buzz(t+.25,.4)
        t=AT["u12"]; add(t,"thud",46.,1.,0.); bells(t,(64,67,72,76,79,84),.36,.08); bells(W("u14","And I",-.05),(67,74,79),.3,.08)
        # four letters
        t=AT["q2"]-.1; add(t,"soft",500.,.4,0.); [bells(W("q2",w,-.05),(m,m+7),.28,.06) for w,m in(("You want",67),("one hundred",64),("only one",72),("How many",70))]; [add(W("q2",w,-.03),"wood",392.*2**(i/6),.55,i/1.5-.66) for i,w in enumerate(("A: four","B: nine","Or C"))]; bells(AT["q3"]+.1,(72,76,79,84,88),.36,.06)
        a=st("cyprus","four")[0]; add(a,"thud",44.,1.,0.); bells(a,(60,64,67,72,76,79,84),.38,.08); [add(W("q8",w,-.05),"bell",note(a,74+3*i),.28,i/1.5-1) for i,w in enumerate(("A, E","E, I","I, or","O."))]; t=W("q9","Y is",-.1); bells(t,(79,84),.34,.07); t=AT["q10"]-.05; [add(t+.028*i,"tick",900+(i*130)%900,.15,(i%7)/3.5-1) for i in range(60)]; buzz(t+1.75,.5)
        # your turn
        t=AT["k1"]-.05; add(t,"thud",48.,1.,0.); bells(t,(67,72,76,79),.36,.06); bells(W("k1","Which",-.05),(72,79),.28); tc=W("k1","Write",-.1); [[add(tc+.25+.28*j+.05*m,"mar",note(tc,67+2*m+j),.24,m/4-.6) for m in range((4,4,5,8)[j])] for j in range(4)]; bells(W("k1","The shortest",-.05),(76,83,88),.34,.07); bells(AT["k2"],(79,76),.26); add(st("burp","cta")[0]-.02,"thud",42.,.9,0.)
        return E
    def track(s,out):
        s.fx=[]; s.UI=[(TS[k]-.14,"whoosh") for k in TS if k!="open"]+[(st(n,c_)[0]-.1,"whoosh") for n,c_ in(("gulpa","open"),("wall","open"),("handles","rules"),("left","b"),("left","j"),("grid","a"),("win","fin"),("orders","odds"),("bars","odds"),("mali","never"),("hidden","never"),("aus","never"),("congo","never"),("list","never"),("qfour","up"),("cyprus","four"),("burp","cta"))]+[(W(k,w,-.2),"whoosh") for k,w in(("z5","Inside Nig"),("z6","Portugal"),("z6","Germany"),("z6","Pakistan"),("z6","And inside"),("l5","It doesn't"))]
        return super().track(out)
    def eats(s,n):
        """slurps, chomps and burps, and the few sounds that are not notes"""
        x=np.zeros((n+2*SR_,2),np.float32); Sl=[slurp_(.34,380+60*k,2000+240*k,k) for k in range(5)]; Cr=[crunch_(.35+.13*k) for k in range(5)]
        def put(t,y,g,p): i=int(max(0,t)*SR_); m=min(len(y),len(x)-i); x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414
        last=-1.
        for k,(t,i,m) in enumerate(BITES):
            few=len(MEAL[m]["T"])<9; y=Sl[k%5]
            if few or t-last>.10: put(t-len(y)/SR_+.02,y,.085 if few else .040,.35); put(t,Cr[(k*3)%5] if not few else Cr[4],.20 if few else .11,.35); last=t
        for a,d,z in BURP: put(a,burp_(108-9*min(4.,z),d,int(z*10)),.17,.35)
        tt=[W("k3",w,-.02) for w in("B.","U.","R.","P.")]; [put(q-.02,burp_(74-5*j,.34,20+j),.10,0.) for j,q in enumerate(tt)]
        ts=Z_("k4")+.55; put(ts-.10,slurp_(.85,220,2400,3),.16,-.1); put(ts+.95,crunch_(1.),.30,-.1); put(ts+1.18,burp_(52.,.72,11),.24,-.1)
        for t,y,g,p in s.fx: put(t,y,g,p)
        return x[:n]
    def bed(s,n):
        LY=("kick","hat","fast","bass","pad","pluck"); lay={k:[] for k in LY}; hits=[(.02,.8)]; rise=[]; drone=[(0,.5)]
        def at(t,*v): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        INFO=(.8,.5,.3,.9,.55,.85); EATS=(1.,.9,.9,1.,.35,.9); Q_=(.35,.25,0.,.7,.55,.6)
        for N,sc,a,b in STG:
            if N=="names": at(a,0,0,0,.4,.8,.2); at(W("o1"," A ",-.1),.4,.2,0,.8,.6,.5)
            elif N=="gulpa": rise.append((a,MEAL["open"]["a"],.3)); at(MEAL["open"]["a"]-.1,*EATS); drone+=[(a,.5),(a+.5,0.)]; t=W("o3","One letter",-.05); at(t,0,0,0,.3,.9,.2); hits.append((t,.9)); t=W("o3","one hundred",-.05); hits.append((t,1.1)); at(t+.6,.5,.3,0.,.8,.6,.6)
            elif N=="wall" and sc=="open": at(a,.8,.6,.4,1.,.5,.9)
            elif N=="machine": at(a,*INFO)
            elif N=="handles": at(a,.7,.4,.2,.9,.5,.8)
            elif N=="draw": tb=AT[DRAW[sc][1]]; big_=sc in("a","fin","up"); at(a,.0 if big_ else .5,.3,.0,.4,.7,.3); rise.append((max(a,tb-1.9),tb-.05,.42 if big_ else .30)); hits.append((tb-.04,1.1 if big_ else .7)); at(tb,0,.2,0,.35,.8,.25); big_ and drone.extend([(a-.05,0.),(a+.1,.7),(tb-.1,.7),(tb,.0)])
            elif N in("askx","look","quiz"): q0,q1=ask(sc); at(a,*(INFO if N=="quiz" else Q_)); at(q0,0.,0.,0.,.25,.5,.45); at(q1,*INFO)
            elif N=="hit": m=MEAL[sc]; (at(a,*EATS) if len(m["T"])>9 else at(a,*INFO)); len(m["T"])>9 and at(m["b"]+.1,.2,.2,0.,.5,.8,.4)
            elif N=="left": at(a,.5,.35,.1,.8,.7,.8)
            elif N=="grid": at(a,.55,.4,.25,.9,.6,.95)
            elif N=="none": at(a,0,.15,0,.15,.9,.15); at(AT["v3"],.5,.35,.1,.8,.6,.7)
            elif N=="eat": at(a,.8,.6,.5,.9,.5,.8)
            elif N=="three": at(a,.0,.1,0,.4,1.,.5); at(AT["f3"],.5,.3,.1,.8,.8,.7)
            elif N=="win": at(a,.0,0,0,.2,.8,.2); t=AT["f9"]-.05; hits.append((t,1.2)); at(t,1.,.9,.8,1.,.6,1.)
            elif N=="lesson": at(a,.45,.3,0.,.8,.6,.6); t=W("l2","can lose",-.05); hits.append((t,.9))
            elif N=="orders": at(a,.7,.6,.5,.9,.4,.8); t=W("l3","septillion",-.1); rise.append((W("l3","There are",-.1),t,.3)); hits.append((t,1.)); t=W("l5","There's",-.05); at(t,.5,.4,.2,.8,.6,.7); hits.append((W("l5","And that's",.85),.9))
            elif N=="bars": at(a,*INFO); t=AT["l7"]; at(t,0,.2,0,.3,.9,.2); rise.append((t,AT["l8"],.35)); hits.append((AT["l8"]+.5,1.)); at(AT["l8"]+.5,.9,.6,.5,1.,.5,.9)
            elif N=="zero": at(a,0,0,0,.35,1.,.15); drone+=[(a-.05,0.),(a+.1,.6),(W("z1","zero"),.6),(W("z1","zero",.8),0.)]; hits.append((W("z1","zero",-.08),1.1)); at(AT["z2"],.5,.3,0.,.8,.6,.6)
            elif N=="mali": at(a,.3,.2,0,.6,.8,.5); at(W("z3","Mali",-.1),.7,.5,.2,.9,.6,.8)
            elif N=="hidden": at(a,.75,.55,.35,.9,.6,.9)
            elif N=="aus": at(a,.3,.2,0.,.7,.6,.5); at(AT["z8"],.7,.5,.3,.9,.5,.8)
            elif N=="congo": at(a,.5,.3,.1,.8,.7,.6); t=W("z11","Seventy",-.1); hits.append((t,1.)); at(t,1.,.8,.8,1.,.5,1.)
            elif N=="list": at(a,.35,.3,0.,.7,.8,.7)
            elif N=="flip": at(a,.9,.6,.4,1.,.5,.9)
            elif N=="qgulp": at(a,*EATS)
            elif N=="qfour": at(a,.3,.2,0,.7,.6,.5); [hits.append((AT[k]-.05,.7)) for k in("u9","u11")]; t=AT["u12"]; hits.append((t,1.)); at(t,.9,.7,.5,1.,.6,1.)
            elif N=="four": at(a,1.,.9,.9,1.,.4,.9); [hits.append((v,.7)) for l,v in DRAWN["four"]]
            elif N=="cyprus": hits.append((a,1.1)); at(a,1.,.8,.6,1.,.6,1.); at(AT["q10"]-.1,.5,.4,.2,.8,.6,.7)
            elif N=="cta": hits.append((a+.4,.8)); at(a,.9,.7,.5,1.,.6,1.)
            elif N=="burp": at(a,.35,.2,0,.6,.7,.4); t=Z_("k4")+.35; at(t,0,0,0,.0,.6,.0); drone+=[(t-.05,0.),(t+.2,1.),(t+1.1,1.1),(t+1.5,0.)]; rise.append((t,t+1.34,.5)); hits.append((Z_("k4")+1.5,1.3)); at(Z_("k4")+1.5,0,0,0,0,0,0)
            else: at(a,*INFO)
        for k in LY: z=sorted(lay[k],key=lambda q:q[0]); lay[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,BAR,dict(lay,rise=rise,drone=sorted(drone)),hits,key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.060/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6+s.eats(n)
def pop_(d=.16):
    """a ball that is sucked out of the tube"""
    t=np.arange(int(d*SR_))/SR_; return (np.sin(math.tau*np.cumsum(260+900*(t/d)**2)/SR_)*np.sin(np.pi*np.minimum(1,t/d))**.6*np.exp(-t/.09)).astype(np.float32)
