"""x18, sound: every bite crunches on a note of the song (small countries are crisps, big ones are apples); the blow on a country that is too big, stamps, a loudspeaker, a train, ice, jungle birds, and the quiet when nobody is left. The game console band is chip18.py"""
from scenes18c import *
import ast,chip18 as CP,words
from scipy.signal import butter,sosfilt
HX=os.path.dirname(os.path.abspath(__file__)); SR_=48000; BAR=CP.BAR; BT=BAR/4
bpf=lambda y,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),y)
def _take(f,names,more={}):
    f=open(os.path.join(HX,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt,bpf=bpf,**more); ns["bandp"]=lambda x,a,b: bpf(x,a,b); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,boing_,squeak_,burp_,slurp_,honk_=_take("x07/sound7.py",["res","boing_","squeak_","burp_","slurp_","horn_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); crowd_,thump_=_take("x12/sound12.py",["crowd_","thump_"]); crunch_,=_take("x07/sound7.py",["crunch_"],dict(res=res)); tt_,stamp_,clink_=_take("x14/sound14.py",["tt_","stamp_","clink_"],dict(res=res)); moo_,splash_,gulp_,shimmer_=_take("x17/sound17.py",["moo_","splash_","gulp_","shimmer_"],dict(tt_=tt_))
PLACE=dict(hook="menu",title="menu",line="menu",quiz="quiz",vote="vote",hello="space",myth="space",vote2="vote",peel="space",duel="c13",zero="space",table="end",bye="end"); PLACE.update({f"c{i}":f"c{i}" for i in range(1,14)})
def place(t): N=[n for n,_,a,b in STG if a<=t+.02]; return PLACE[N[-1] if N else "hook"]
def note(t,m): return CP.note(t,m,place)
def env(u,d,a=.01,r=.05): return np.minimum(1,u/a)*np.minimum(1,np.maximum(0,d-u)/r)
def nz(n,s=0): return np.random.default_rng(s).normal(size=n)
def nom_(f=300.,s=1.): u=tt_(.11); g=f*(.42+.58*np.exp(-u/.028)); return (np.sin(math.tau*np.cumsum(g)/SR_)*np.exp(-u/.035)*s*env(u,.11,.002,.02)).astype(np.float32)
def bonk_():
    u=tt_(.9); y=sum(a*np.sin(math.tau*f*u+k)*np.exp(-u/t) for k,(f,a,t) in enumerate(((196,1.,.16),(523,.55,.22),(811,.38,.30),(1290,.22,.20),(2130,.12,.10)))); y+=np.sin(math.tau*(70*u+90*.03*(1-np.exp(-u/.03))))*np.exp(-u/.10)*1.1+bpf(nz(len(u),3),500,5200)*np.exp(-u/.008)*.9; return (y*.55).astype(np.float32)
def slide_(a,b,d,v=6.): u=tt_(d); f=a*(b/a)**(u/d)*(1+.012*np.sin(math.tau*v*u)); p=math.tau*np.cumsum(f)/SR_; return ((np.sin(p)+.18*np.sin(2*p))*env(u,d,.03,.05)*.7).astype(np.float32)
def zip_(j=0): u=tt_(.38); f=(700+160*j)*3.2**(u/.38); p=np.cumsum(f)/SR_; n=nz(len(u),40+j); y=bpf(n,1400,8000)*(.5+.5*np.sign(np.sin(math.tau*70*(1+u)*u)))*.7+np.sin(math.tau*p)*.22; return (y*env(u,.38,.01,.04)).astype(np.float32)
def drip_(f=900.): u=tt_(.10); return (np.sin(math.tau*(f*u+f*3.2*u*u))*np.sin(np.pi*u/.10)**1.3).astype(np.float32)
def wind_(d,s=0,lo=300.,hi=900.): u=tt_(d); n=nz(len(u),70+s); g=.55+.45*np.sin(math.tau*(.31*u+.11*np.sin(1.7*u))+s); return ((bpf(n,lo,hi)*g+bpf(n,hi,hi*2.2)*.25*g*g)*env(u,d,.5,.6)).astype(np.float32)
def jet_(d=2.2): u=tt_(d); n=nz(len(u),9); w=u/d; y=bpf(n,180,900)*np.sin(np.pi*w)**2+bpf(n,1800,5200)*np.sin(np.pi*np.minimum(1,w*1.25))**4*.5; f=1300*(1-.35*w); return ((y+np.sin(math.tau*np.cumsum(f)/SR_)*.05*np.sin(np.pi*w)**2)*env(u,d,.1,.3)).astype(np.float32)
def train_(d=.9): u=tt_(d); return (sum(np.sin(k*math.tau*f*u+i+.01*np.sin(37*u))/k**1.1 for i,f in enumerate((311.1,370.,466.2,554.4)) for k in range(1,7))*env(u,d,.06,.18)*.22).astype(np.float32)
def rail_(): u=tt_(.24); y=np.zeros(len(u)); [y.__iadd__(np.where(u>=a,(bpf(nz(len(u),5),200,1800)*1.2+np.sin(math.tau*130*u))*np.exp(-np.maximum(0,u-a)/.016),0)*g) for a,g in((0,1.),(.10,.7))]; return y.astype(np.float32)
def tweet_(s=0):
    rg=np.random.default_rng(200+s); d=.55; u=tt_(d); y=np.zeros(len(u)); t=0.
    for k in range(rg.integers(3,6)): L=rg.uniform(.05,.10); f=rg.uniform(2100,3600); w=np.clip((u-t)/L,0,1); y+=np.sin(math.tau*(f*(u-t)+f*rg.uniform(-3,3)*(u-t)**2))*np.sin(np.pi*w)**1.2*((u>=t)&(u<t+L)); t+=L+rg.uniform(.01,.04)
    return (y*.8).astype(np.float32)
def parrot_(s=0): d=.34; u=tt_(d); f=(880+120*s)*(1+.5*np.sin(np.pi*u/d))*(1+.05*np.sin(math.tau*47*u)); p=math.tau*np.cumsum(f)/SR_; y=sum(np.sin(k*p)/k**.5 for k in range(1,9)); return (bpf(y,900,5200)*env(u,d,.015,.06)*.55).astype(np.float32)
def scratch_(): d=.42; u=tt_(d); v=np.interp(u,(0,.05,.11,.17,.26,.42),(.3,2.6,.15,3.2,.5,.05)); p=np.cumsum(v)/SR_; y=(2*((p*230)%1)-1)*.6+np.interp(p%.35,np.arange(0,.35,1/9000.),nz(len(np.arange(0,.35,1/9000.)),8))*.5; return (bpf(y,350,4200)*np.minimum(1,v)*env(u,d,.004,.06)*1.3).astype(np.float32)
def cricket_(d=1.6): u=tt_(d); g=(np.sin(math.tau*31*u)>0)*((u%.55)<.20); return (np.sin(math.tau*4300*u)*np.convolve(g.astype(float),np.ones(90)/90,"same")*env(u,d,.05,.2)).astype(np.float32)
def crack_(s=0):
    d=.9; u=tt_(d); rg=np.random.default_rng(60+s); y=np.zeros(len(u))
    for a in np.sort(rg.uniform(0,.45,9)): y+=np.where(u>=a,bpf(nz(len(u),int(a*999)),900,7000)*np.exp(-np.maximum(0,u-a)/rg.uniform(.004,.02)),0)*rg.uniform(.3,1.)
    return (y+np.sin(math.tau*(48*u+30*.1*(1-np.exp(-u/.1))))*np.exp(-u/.25)*.8).astype(np.float32)
def sizzle_(d=1.): u=tt_(d); n=nz(len(u),12); return (bpf(n,4200,11000)*(.5+.5*np.abs(bpf(nz(len(u),13),8,40))*2)*env(u,d,.05,.3)*.5).astype(np.float32)
def beep_(f=1480.,d=.10): u=tt_(d); return (np.sin(math.tau*f*u)*env(u,d,.004,.02)*.8).astype(np.float32)
def twang_(f=196.,d=.9): u=tt_(d); g=f*(1+.06*np.exp(-u/.05)); p=math.tau*np.cumsum(g)/SR_; return (sum(np.sin(k*p)/k*np.exp(-u*(1.6+.9*k)) for k in range(1,12))*env(u,d,.002,.05)*.8).astype(np.float32)
def sub_(d=1.3): u=tt_(d); return (np.sin(math.tau*(36*u+85*.10*(1-np.exp(-u/.10))))*np.exp(-u/.42)).astype(np.float32)
TUNEN={k:[m for _,m in words.notes(k)[0]] for k in words.TUNE}
LINE={e[0]:e[3] for e in words.lines()}
class Sound:
    VG={}
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); YE=[crowd_(2.0+.5*j,"yeah",30+8*j,j+1) for j in range(3)]; AW=crowd_(1.6,"aww",26,9); OH=crowd_(1.3,"ooh",28,7); ST_=stamp_(); TH=thump_(); BO_=bonk_(); SC_=scratch_(); SUB=sub_()
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        pops=lambda k,ws,m=67,g=.26: [(add(W(k,w,-.05),"wood",392.*2**(i/7),.42,(i%3-1)*.4),bells(W(k,w,-.03),(m+2*i,m+5+2*i),g,.05)) for i,w in enumerate(ws)]
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.30,.07)
        # --- every bite
        def bite(a,rel,gap,j,g=1.):
            z=min(1.,max(.1,rel)); q=g*min(1.,(gap/.30)**.5); fx(a-.02,crunch_(.30+.70*z,np.random.default_rng(j+3)),(.24+.20*z)*q,(.14,-.06)[j%2]); fx(a-.005,nom_(420-230*z),(.16+.16*z)*q,.05); z>.5 and thud(a,.55*z*q,60-16*z)
        for r in s.RUN+[s.R14]:
            for j,(a,q) in enumerate(r.ch): bite(a,r.r[q]/r.R,min(a-r.ch[j-1][0] if j else 9.,9.),j)
            if r.tc: fx(r.tc-.30,whoosh_(.34,420.,1500.,r.n),.10,-.3); fx(r.tc-.02,crunch_(1.,np.random.default_rng(r.n+90)),.40,-.05); fx(r.tc,nom_(190.),.30); thud(r.tc,1.,44.); fx(r.tc+.16,gulp_(.9),.24); fx(r.t0-.04,whoosh_(.62,240.,1300.,r.n),.20); [fx(r.tc+.02+.10*j,nom_(240+50*j,.6),.08,.4) for j in range(3)]
            a=r.bonk
            if not r.soft: fx(a-.34,whoosh_(.34,300.,1100.,3),.12,-.1); fx(a,BO_,.52,.05); thud(a,1.2,52.); fx(a+.05,boing_(.5),.13,-.1); [add(a+.14+.11*i,"bell",1568*2**(((0,4,7,4,7)[i])/12),.13,.3*math.sin(i*2)) for i in range(5)]; fx(a+.30,ST_,.34,.1); bells(a+.32,(67,72,76,79),.34,.055); fx(a+.36,YE[0],.11)
            elif r.nx: thud(a,.5,60.); fx(a,nom_(150.),.16)
        for j,a in enumerate(HT): bite(a,s.H.r[HK_[j]]/s.H.R,a-HT[j-1] if j else 9.,j,.62)
        # --- the hook and the rule
        t=W("a1","twenty",-.05); fx(t,ST_,.22); a=st("title")[0]; fx(a-.30,whoosh_(.5,300.,1500.,2),.14); fx(a+.02,TH,.5); u_=a
        while u_+1.7<W("a4","Fourteen",-.15): fx(u_+.52*1.7,crunch_(.6,np.random.default_rng(int(u_*9))),.10,-.45); fx(u_+.48*1.7,BO_,.075,.45); u_+=1.7
        a=W("a4","Fourteen",-.12); [(fx(a+.33+.09*i,nom_(520*2**(-i/8),1.),.16,i/7-1),add(a+.33+.09*i,"mar",note(a,80-2*i),.22,i/7-1)) for i in range(14)]; bells(W("a4","Who",-.05),(67,74,79,83),.30,.07); [fx(W("a4","Who")+.25+.45*j,TH,.20) for j in range(4)]
        # --- the row
        a=st("line")[0]; [(fx(a+1.25+.42*j,whoosh_(.5,500-90*j,1500-200*j,j),.13,j*.5-.5),fx(a+2.0+.42*j,nom_(330-80*j),.30,j*.5-.5),thud(a+2.0+.42*j,.5+.2*j,62-8*j)) for j in range(3)]; bells(W("b1","More",-.05),(67,72,76),.28,.06); bells(W("b2","pea",-.3),(88,91),.26,.06); t=W("b2","Russia",-.45); fx(t,whoosh_(1.9,200.,1500.,6),.22); [add(t+.09*j,"mar",note(t,86-2*j),.18,(j%3-1)*.4) for j in range(18)]; t=W("b2","sixteen",-.30); thud(t+.28,1.2,38.); [add(t+.03*j,"wood",300+26*j,.20,.5) for j in range(16)]
        a=W("b3","Find",-.15); [add(a+.02*j,"tick",900+1000*((j*37)%50)/50,.11,(j%10)/5-1) for j in range(60)]; bells(W("b3","Malta",-.05),(72,79),.34,.07)
        # --- 1 the park, 2 the theme park, 3 the plant
        r=s.RUN[0]; fx(r.drop-.55,slide_(1500.,420.,.50),.05); fx(r.drop,TH,.9); thud(r.drop,1.2,40.); fx(r.drop+.05,ST_,.20); [fx(W("c1","New")+.15*j,honk_(.12),.07,.5-j*.3) for j in(0,1,3)]; [fx(AT["c1"]+.35*j,tweet_(j),.045,(.5,-.4,.2)[j%3]) for j in range(1,8)]; t=W("c3","together",-.05); bells(t,(67,72,76),.28,.06); bells(W("c4","safe",-.05),(72,76),.24,.06); buzz(W("c4","For",-.03),.40)
        t=W("d1","One theme",-.05); [add(t+.05*j,"bell",note(t,67+2*j),.16,(j%5)/2.5-1) for j in range(12)]; fx(W("d1","Walt",-.1),whoosh_(1.5,300.,1900.,4),.10,.3); fx(W("d1","Walt",.35),YE[0],.06,.4); bells(AT["d2"]-.28,(79,76),.22,.13); bells(W("d3","San",-.05),(64,71),.24,.07); buzz(W("d3","Eaten",-.05),.45)
        t=W("e1","One plant",-.05); [fx(t+.11*j,drip_(480+70*j),.10,(j%3-1)*.4) for j in range(8)]; fx(AT["e2"]-.05,squeak_(.2,800.),.05,-.5); t=W("e3","This",-.05); bells(t,(67,74),.28,.06); t=W("e3","copying",-.05); [(fx(t+.17*j,nom_(560+30*j),.15,(j%5)/2.5-1),add(t+.17*j,"mar",note(t,67+j),.16,(j%5)/2.5-1)) for j in range(14)]; [fx(s.RUN[2].t0+1.4+.45*j,drip_(380+90*(j*5%7)),.06,(j%3-1)*.6) for j in range(28)]; fx(AT["e4"]-.05,AW,.05)
        # --- 4 the airport
        fx(s.RUN[3].t0+.9,jet_(2.6),.16,-.3); t=AT["f2"]; [add(t-.52+.24*j,"bell",f,.42,0.) for j,f in enumerate((783.99,659.25))]; fx(AT["f3"]-.02,AW,.05); t=W("f4","builds",-.05); [fx(t+.16*j,nom_(260+20*j),.14,.4) for j in range(9)]; bells(W("f4","seven",-.05),(67,71),.26,.07); bells(W("f4","The airport",-.05),(67,72,76),.28,.06); buzz(AT["f5"]-.03,.5); bells(W("f6","By",-.05),(72,76,79),.28,.06); t=W("f7","Sixty",-.1); fx(t,slide_(900.,300.,.6,3.),.07); fx(W("f7","eaten",-.05),crunch_(.5,np.random.default_rng(12)),.14); bells(W("f8","Jamaica",-.05),(72,79),.34,.07)
        # --- 5 the farm, 6 the ice
        r=s.RUN[4]; fx(W("g1","One farm",.05),moo_(104.,1.2,3),.17,.3); [fx(AT["g2"]-.20+.14*j,twang_(f),.13,.2) for j,f in enumerate((196.,246.9,293.7))]; fx(r.ch[-1][0]+.35,moo_(128.,.8,5),.10,-.3); buzz(W("g3","You",-.05),.45)
        r=s.RUN[5]; fx(r.t0+.5,wind_(6.5,1),.07,-.2); t=W("h1","broke",-.1); fx(t,crack_(1),.40,.2); fx(t+.18,splash_(4),.18,.2); [add(AT["h2"]-.25+.06*j,"bell",note(AT["h2"],84+2*j),.13,(j%3-1)*.5) for j in range(6)]; fx(W("h3","hot",-.1),sizzle_(1.3),.14,.4); t=W("h4","melt",-.2); [fx(t+.14*j,drip_(700+110*((j*5)%8)),.13,(j%5)/2.5-1) for j in range(18)]; fx(t,slide_(620.,240.,1.1,4.),.06); bells(W("h5","Denmark",-.05),(72,79),.34,.07)
        # --- 7 the city
        pops("i1",("A: six","B: sixteen","Or C"),67); t=AT["j1"]-.05; bells(t,(60,64,67,72,76,79),.36,.05); fx(t,YE[1],.10); r=s.RUN[6]; t=AT["j2"]; fx(t-.52,train_(.50),.16,-.2); [fx(t-.10+.42*j,rail_(),.11,-.1+.05*j) for j in range(int((r.ch[0][0]-t)/.42))]; [add(t+x,"bell",f,.24,0.) for x,f in((1.25,880.),(1.40,659.3))]; fx(r.ch[-1][0]+.30,burp_(78.,.5),.24); bells(W("j4","Germany",-.05),(72,79),.34,.07)
        # --- 8 Texas
        r=s.RUN[7]; t=AT["k1"]; [fx(t-.34+.16*j,twang_(f),.15,.2) for j,f in enumerate((146.8,196.,246.9,293.7))]; fx(W("k1","rest",-.1),ST_,.30); thud(W("k1","Texas",-.05),1.1,42.); fx(W("k2","Hold",-.05),wind_(1.6,5,400.,1500.),.14); t=r.ch[-1][0]; fx(t+.10,ST_,.30); fx(t+.18,YE[1],.10); [buzz(W("k3",w,-.05),.34) for w in("Germany","France","Japan")]; t=W("k4","Seventy",-.05); [add(t+.022*j,"tick",800+14*j,.14,(j%10)/5-1) for j in range(40)]; bells(W("k4","No",-.05),(67,72),.26,.06); bells(W("k5","Nigeria",-.05),(72,79),.34,.07)
        # --- 9 the white park, 10 the island
        r=s.RUN[8]; fx(r.t0+.5,wind_(9.,2),.07,.2); fx(W("l1","Ice",-.1),crack_(4),.12,-.3); fx(W("l1","polar",-.05),moo_(62.,.7,8),.16,.4); [add(AT["l1"]+.9+.19*j,"bell",note(AT["l1"],84+(j*5)%14),.06,(j%5)/2.5-1) for j in range(30)]; t=W("l2","Nigeria",-.05); [add(t+.03*j,"tick",900+22*j,.14,(j%8)/4-1) for j in range(44)]; buzz(W("l2","Eaten",-.05),.5); bells(W("l4","Mexico",-.05),(72,79),.34,.07)
        r=s.RUN[9]; fx(r.tc+.2,crack_(7),.22,0.); thud(AT["m1"]-.05,1.,36.); fx(W("m3","No",-.05),OH,.05); t=W("m4","Most",-.05); [fx(t+.14*j,nom_(700+40*j),.10,(j%3-1)*.5) for j in range(5)]; bells(W("m4","the United",-.05),(67,72,76,79),.32,.06); fx(AT["m5"]-.05,YE[0],.09)
        # --- twelve left
        a=st("vote")[0]; fx(a-.05,whoosh_(.6,260.,1200.,9),.18); [(fx(a+.25+.07*j,nom_(480-26*j),.20,j/6-1),add(a+.25+.07*j,"mar",note(a,79-2*j),.20,j/6-1)) for j in range(12)]; bells(W("v1","Which",-.05),(67,74),.26,.07); bells(W("v2","India",-.05),(72,79),.34,.07)
        # --- 11 the forest, 12 the desert, 13 the ice continent
        r=s.RUN[10]; [fx(r.t0+.8+.62*j,tweet_(j),.07,(.6,-.5,.1,-.2)[j%4]) for j in range(25)]; [fx(AT["n2"]-.30+.24*j,parrot_(j),.11,.4) for j in(0,1)]; fx(Z_("n2")+.06,parrot_(2),.09,.4); fx(AT["n3"]-.05,OH,.05); t=W("n3","one and",-.05); [add(t+.03*j,"tick",900+26*j,.13,(j%8)/4-1) for j in range(34)]; bells(W("n4","Brazil",-.05),(72,79),.34,.07); t=W("n4","in Brazil",-.05); bells(t,(67,72),.24,.06)
        r=s.RUN[11]; fx(r.t0+.4,wind_(11.,6,260.,700.),.085,-.1); fx(AT["o1"]-.25,slide_(520.,300.,.3),.05,-.2); fx(AT["o3"]-.02,AW,.06); t=W("o4","four",-.08); [(add(t+.18*j,"wood",300*2**(j/7),.34,(j%3-1)*.4),add(t+.18*j,"mar",note(t,67+3*j),.24,0.)) for j in range(4)]; bells(W("o5","Canada",-.05),(72,79),.34,.07)
        r=s.RUN[12]; fx(r.t0+.5,wind_(9.,8),.08,.1); thud(W("p1","One",-.05),1.,38.); fx(AT["p2"]-.02,AW,.05); bells(W("p2","Russia",-.05),(67,72,76),.3,.07); t=W("p2","wins",-.1); fx(t,YE[2],.24); fx(t+.8,YE[1],.13); bells(t,(60,64,67,72,76,79,84,88),.34,.05); fx(t,ST_,.3); t=AT["p3"]-.08; fx(t-.30,SC_,.42); fx(Z_("p3")+.10,cricket_(1.35),.20,.45); thud(W("p3","fourteen",-.05),1.1,36.)
        # --- 14 Pluto
        a=st("hello")[0]; fx(a+.05,slide_(2100.,520.,1.18,7.),.11,-.4); fx(a+1.25,boing_(.45),.18,-.2); thud(a+1.25,.8,60.); bells(a+1.27,(84,88,91),.20,.05); [fx(a+1.25+.60*j,nom_(420.),.10/(1+j),-.2) for j in(1,2)]; fx(W("q2","cute",-.1),AW,.07); add(W("q2","small",-.05),"bell",2093.,.22,0.)
        t=W("q3","You")+.25; [(fx(t+w,nom_(620+80*j),.24,(-.5,0.,.2)[j]),add(t+w,"wood",520*2**(j/7),.34,(-.5,0.,.2)[j])) for j,w in enumerate((0.,.55,1.1))]; z=W("q3","until",-.1); fx(z-.05,SC_,.16); fx(z+.1,whoosh_(2.9,160.,950.,7),.17); [fx(z+.5+.21*j,beep_(1480. if j%4 else 1975.,.07),.07,-.8+.15*j) for j in range(11)]; t=W("q3","measured",-.12); fx(t,zip_(2),.10,-.3); bells(t+.1,(72,79,84),.28,.06)
        pops("q4",("Russia","or Pluto"),67); a=st("peel")[0]; bells(a+.05,(67,72),.24,.06); t1=W("q5","like",-.15); T4=[t1+.25+.42*i for i in range(4)]; t2=W("q5","exactly",-.35); [(fx(x-.04,zip_(i),.22,-.5),fx(x+.42,nom_(360+50*i),.26,-.2+.28*i),thud(x+.42,.35,70.)) for i,x in enumerate(T4)]; [(add(max(t2+.2+.17*i,T4[i]+.5),"mar",note(t2,67+4*i),.34,-.2+.28*i),add(max(t2+.2+.17*i,T4[i]+.5),"wood",420*2**(i/6),.34,-.2+.28*i)) for i in range(4)]; fx(T4[3]+.25,squeak_(.5,1250.),.055,-.6); bells(W("q5","four",-.05),(72,76,79,84),.32,.06)
        a=st("duel")[0]; fx(a+.10,whoosh_(.8,220.,1200.,5),.20); fx(a+.90,TH,.8); thud(a+.90,1.1,40.); bells(W("q6","seventeen",-.05),(67,72,76),.30,.07); bells(W("q6","Russia",-.05),(64,71),.28,.07); t=s.R14.ch[0][0]; fx(t-.48,slide_(260.,760.,.44,0.),.10); fx(t,SUB,.62); fx(t,crunch_(1.,np.random.default_rng(401)),.40); fx(t+.55,gulp_(1.),.50); fx(t+.95,burp_(70.,.55),.22)
        fx(W("q7","Nobody",-.05),OH,.10); t=W("q7","Nobody",-.05); [add(t+.10*j,"wood",360*2**(-j/5),.34,0.) for j in range(5)]; fx(W("q8","You",-.1),SC_,.0); w=W("q8","Now",-.05); fx(w,slide_(1900.,500.,.52,0.),.08); fx(w+.55,SUB,.85); fx(w+.55,CP.clap_(2),.45); bells(w+.58,(84,88,91,96),.20,.05); fx(w+.62,YE[2],.12)
        # --- the table and good-bye
        a=st("table")[0]; fx(a-.05,whoosh_(.6,260.,1200.,11),.18); [add(a+.05+.012*j,"tick",800+9*j,.13,(j%13)/6.5-1) for j in range(85)]; bells(W("s1","Find",-.05),(67,72,76,79),.30,.06); t=Z_("s1")+.34; [(fx(t+.03*n,nom_(620-34*n),.14,(n%7)/3.5-1),add(t+.03*n,"mar",note(t,84-2*n),.14,(n%7)/3.5-1)) for n in range(14)]
        bells(AT["s2"]-.05,(67,74),.26,.07); t=W("s2","And",.2); [(add(t+.15*j,"wood",420*2**(j/6),.30,(.7,.9,-.9,-.7)[j]),fx(t+.15*j,nom_(500+60*j),.14,(.7,.9,-.9,-.7)[j])) for j in range(4)]; bells(W("s2","Tell",-.05),(72,76,79),.30,.06); z=W("s3","Next",-.05); fx(z,squeak_(.25,700.),.07,-.2); [add(z+.25+.14*j,"bell",note(z,79+(0,4,7,12)[j%4]),.20,(j%2)*.6-.3) for j in range(6)]
        return E
    def track(s,out):
        s.fx=[]; s.UI=[]; s.VG={k:g for k,g in json.load(open(HX+"/gain.json")).items()} if os.path.exists(HX+"/gain.json") else {}; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+14*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.62; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.62
        return x[:n]
    def bed(s,n):
        LY=("drums","bass","arp","lead","pad","think","pulse","open"); lay={k:[] for k in LY}; hits=[]; rise=[]; roll=[]; fan=[]; M_=[]; at=lambda t,v: M_.append((t,v))
        GAME=(.95,.95,.90,.95,.55,0.,0.,1.); INFO=(.50,.75,.45,0.,.45,0.,0.,.32); ROOM=(.80,.9,.80,.70,.6,0.,0.,.85); QUIZ=(.6,0.,0.,0.,0.,.85,0.,.42); ASK_=(.9,0.,0.,0.,0.,1.,.55,.95); STOP=(0.,)*7+(1.,); SOFT=(0.,.45,.60,0.,.65,0.,0.,.5); EAT=T_["EAT"]
        at(0.,STOP); hk=HT[-1]+.30; at(hk,INFO)
        for e in words.SEQ:
            if e[0] in AT: at(max(AT[e[0]]-.08,hk),INFO); at(max(Z_(e[0])+.06,hk),ROOM)
        for k,(a,b,_) in EAT.items(): at(a+.05,STOP); at(b+.02,ROOM); roll.append((_[0]-.42,_[0]-.03,.35))
        for N,sc,a,b in STG:
            if N[0]=="c" and N[1:].isdigit(): r=s.RUN[int(N[1:])-1]; a=r.t0; at(a-.18,STOP); at(a+.01,GAME); hits.append((a+.02,.55)); hits.append((r.tc if r.tc else r.drop,.75))
            elif N=="title": hits.append((a+.02,.5))
            elif N=="line": hits.append((a+.02,.6))
            elif N in("quiz","vote","vote2"):
                k=dict(quiz="i1",vote="v1",vote2="q4")[N]; at(a-.16,STOP); at(a+.01,QUIZ); at(AT[k]-.07,QUIZ); at(Z_(k)+.061,QUIZ); q0,q1=ask(sc); at(q0,ASK_); rise.append((q1-1.2,q1,.11)); at(q1,STOP if N=="vote2" else INFO); hits.append((q1+.02,.6)) if N!="vote2" else None
            elif N=="hello": at(W("p3","fourteen",-.3),STOP); at(Z_("p3")+.061,STOP); at(a+1.30,SOFT); at(AT["q1"]-.079,SOFT); at(Z_("q1")+.061,SOFT); at(AT["q2"]-.079,SOFT); at(Z_("q2")+.061,SOFT)
            elif N=="myth": z=W("q3","until",-.1); at(a,SOFT); at(AT["q3"]-.079,SOFT); at(z-.05,STOP); at(z+.15,(.5,.7,.6,0.,.7,0.,0.,.5))
            elif N=="peel": at(AT["q5"]-.079,(.35,.7,.8,0.,.5,0.,0.,.5)); at(Z_("q5")+.061,SOFT)
            elif N=="duel": at(a-.02,STOP); at(a+.90,(.9,.9,.6,0.,.7,0.,0.,.5)); at(AT["q6"]-.079,(.7,.9,.4,0.,.7,0.,0.,.34)); hits.append((a+.90,.9)); at(EAT["r14"][0]+.05,STOP); roll.append((s.R14.ch[0][0]-.7,s.R14.ch[0][0]-.03,.8)); at(EAT["r14"][1]+.02,STOP)
            elif N=="zero": at(AT["q7"]-.079,STOP); at(Z_("q7")+.061,STOP); at(AT["q8"]-.079,STOP); at(Z_("q8")+.061,STOP)
            elif N=="table": at(a-.1,STOP); at(a+.01,GAME); hits.append((a+.02,.8)); at(Z_("s1")+.07,GAME)
            elif N=="bye": at(Z_("s2")+.061,ROOM); at(Z_("s3")+.061,GAME); z=math.ceil((Z_("s3")+.35)/BT)*BT; at(z,STOP); fan.append((z,1.,((0.,(7,12,16),.19),(.2,(7,12,16),.19),(.4,(12,16,19),.75))))
        at(W("p2","wins",-.1),STOP); fan.append((W("p2","wins",-.1),.9,((0.,(4,7,12),.18),(.2,(4,7,12),.18),(.4,(7,12,16),.35),(.8,(9,14,17),.20),(1.,(12,16,19),.9)))); at(Z_("p2")+.061,STOP); at(AT["p3"]-.079,STOP)
        for t,v in sorted(M_,key=lambda z:z[0]): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        L={}
        for k,v in lay.items():
            o=[]; p=v[0][1]
            for t,g in v: o+=[(t-.02,p),(t+.01,g)]; p=g
            L[k]=o
        eats=[("hook",HT[0],.62)]+[(k,v[2][0]) for k,v in EAT.items()]; x=CP.band(s.total,L,place,eats,[h for h in hits if h[0]<s.total-.05],rise,roll,fan)[:n]; x=np.pad(x,((0,max(0,n-len(x))),(0,0)))
        # a music box for Pluto: Twinkle, Twinkle, Little Star
        z=s.R14.ch[0][0]+1.45; q=.40; TW=((0,0,7,7,9,9,7),(5,5,4,4,2,2,0),(7,7,5,5,4,4,2),(7,7,5,5,4,4,2))
        for l,P7 in enumerate(TW):
            for i,m in enumerate(P7):
                t=z+(l*8+i)*q
                if t>W("q8","Now",.35): break
                for y,g in((CP.bell_(84+m,1.6 if i==6 else .9),.17),(CP.bell_(72+(0,0,0,0,5,5,0)[i]+(0 if i%2==0 else 7),.8),.06)): k=int(t*SR_); w=min(len(y),n-k); x[k:k+w]+=(y[:w]*g)[:,None]
        def put(t,y,g): k=int(t*SR_); w=min(len(y),n-k); x[k:k+w]+=(y[:w]*g)[:,None]
        w0=W("q8","Now",-.05)+.55; gr=(st("table")[0]-.06-w0)/8
        for j,m in enumerate((36,None,36,39,None,41,42,43)):
            if m: put(w0+j*gr,CP.tri_(m,gr*.85),.62); put(w0+j*gr,CP.pulse_(m+24,gr*.6,.25,.06,.3),.16*3)
            put(w0+j*gr,CP.hat_(),.3); j%4==2 and put(w0+j*gr,CP.clap_(1),.35); j in(0,3,5) and put(w0+j*gr,CP.kick_(),.5)
        u=np.sqrt(np.array([(x[i:i+4800]**2).mean() for i in range(0,len(x),4800)])); g_=.070/max(1e-6,float(np.sqrt((u[u>.02]**2).mean()))); return np.tanh(x*g_*2.2)/2.2+s.noises(n)
    def extra_sound(s): return s.sounds()
