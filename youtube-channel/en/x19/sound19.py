"""x19, sound: every bite crunches on a note of the song (small countries are crisps, big ones are apples); the horn of a ship, a school bell, a stadium, a beach concert, closing train doors, a game console, scooters, a playground, a water tap, bacteria that double, ten stomachs. The band of stamping, clapping and singing people is crowd19.py"""
from scenes19c import *
import ast,crowd19 as CP,words
from scipy.signal import butter,sosfilt
HX=os.path.dirname(os.path.abspath(__file__)); SR_=48000; BAR=CP.BAR; BT=BAR/4
bpf=lambda y,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),y)
def _take(f,names,more={}):
    f=open(os.path.join(HX,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt,bpf=bpf,**more); ns["bandp"]=lambda x,a,b: bpf(x,a,b); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,boing_,squeak_,burp_,honk_=_take("x07/sound7.py",["res","boing_","squeak_","burp_","horn_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); crowd_,thump_=_take("x12/sound12.py",["crowd_","thump_"]); crunch_,=_take("x07/sound7.py",["crunch_"],dict(res=res)); tt_,stamp_,clink_=_take("x14/sound14.py",["tt_","stamp_","clink_"],dict(res=res)); splash_,gulp_,shimmer_=_take("x17/sound17.py",["splash_","gulp_","shimmer_"],dict(tt_=tt_))
def env(u,d,a=.01,r=.05): return np.minimum(1,u/a)*np.minimum(1,np.maximum(0,d-u)/r)
def nz(n,s=0): return np.random.default_rng(s).normal(size=n)
nom_,bonk_,slide_,zip_,drip_,wind_,rail_,tweet_,scratch_,cricket_,beep_,twang_,sub_=_take("x18/sound18.py",["nom_","bonk_","slide_","zip_","drip_","wind_","rail_","tweet_","scratch_","cricket_","beep_","twang_","sub_"],dict(tt_=tt_,env=env,nz=nz))
PLACE=dict(hook="c10",title="menu",line="menu",quiz="quiz",vote="vote",hello="kit",germs="kit",duel="low",zero="low",dark="low",zoom="low",belly="low",bite="menu",table="end",bye="end"); PLACE.update({f"c{i}":f"c{i}" for i in range(1,11)})
def place(t): N=[n for n,_,a,b in STG if a<=t+.02]; return PLACE[N[-1] if N else "hook"]
def note(t,m): return CP.note(t,m,place)
# --- the places ---------------------------------------------------------------------------------------------------------------------
def toot_(d=.5,f=147.): u=tt_(d); return (sum(g*sum(np.sin(math.tau*k*f*r*u+k)/k**.9 for k in range(1,12)) for r,g in((1.,1.),(1.335,.8),(.5,.6)))*env(u,d,.05,.12)*.16).astype(np.float32)
def clang_(f=880.,d=1.1): u=tt_(d); return (sum(a*np.sin(math.tau*f*r*u+r)*np.exp(-u/t) for r,a,t in((1,1.,.42),(1.19,.5,.30),(2.0,.55,.22),(2.74,.4,.12),(3.76,.25,.07),(5.4,.15,.04)))*np.minimum(1,u/.001)*.4).astype(np.float32)
def ring_(d=.7): u=tt_(d); h=(u*23)%1; return (sum(np.sin(math.tau*f*u+f) for f in(1390.,1422.,2710.,3960.))*np.exp(-h*2.6)*env(u,d,.01,.10)*.28).astype(np.float32)
def sea_(d,s=0): u=tt_(d); n=nz(len(u),90+s); g=(.5+.5*np.sin(math.tau*(.21*u+s*.37)))**2; return ((bpf(n,180,900)*.7+bpf(n,900,4200)*.55*g)*(.25+.75*g)*env(u,d,.6,.6)).astype(np.float32)
def gull_(s=0):
    d=.62; u=tt_(d); y=np.zeros(len(u))
    for a,L,f in((0,.24,1750+90*s),(.28,.17,1600+90*s),(.47,.13,1500+90*s)): w=np.clip((u-a)/L,0,1); p=math.tau*np.cumsum(f*(1+.22*np.sin(np.pi*w))*(1-.18*w))/SR_; y+=(np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p))*np.sin(np.pi*w)**.8*((u>=a)&(u<a+L))
    return (y*.5).astype(np.float32)
def chime_(): u=tt_(1.5); y=np.zeros(len(u)); [y.__iadd__(np.where(u>=a,(np.sin(math.tau*f*(u-a))+.3*np.sin(math.tau*2*f*(u-a)))*np.exp(-np.maximum(0,u-a)/.34),0)) for a,f in((0,1174.7),(.20,932.3),(.40,1046.5))]; return (y*.5).astype(np.float32)
def hiss_(d=.7): u=tt_(d); return ((bpf(nz(len(u),21),1800,9000)*np.exp(-u/.20)+bpf(nz(len(u),22),90,500)*np.exp(-np.abs(u-.42)/.02)*2.2)*env(u,d,.02,.1)*.7).astype(np.float32)
def train_(d=2.): u=tt_(d); w=u/d; return ((bpf(nz(len(u),23),120,700)*(.6+.4*np.sin(math.tau*11*u))+bpf(nz(len(u),24),700,3000)*.35)*np.sin(np.pi*w)**1.4).astype(np.float32)
def scoot_(d=1.8,f0=62.,s=0): u=tt_(d); w=u/d; f=f0*(1+.55*np.sin(np.pi*np.minimum(1,w*1.3))**.8)*(1.06-.14*w); p=np.cumsum(f)/SR_; fr=p%1; y=np.exp(-fr*7)*np.sin(math.tau*fr*4)+.4*np.exp(-((p*2)%1)*6)*np.sin(math.tau*((p*2)%1)*3); return (bpf(y+nz(len(u),25+s)*.10,110,2600)*np.sin(np.pi*w)**1.1*1.3).astype(np.float32)
def coin_(k=0): u=tt_(.42); f=np.where(u<.07,987.8,1318.5)*2**(k/12); p=math.tau*np.cumsum(f)/SR_; return ((np.sign(np.sin(p))*.25+np.sin(p)*.5)*np.exp(-u/.12)*env(u,.42,.002,.05)).astype(np.float32)
def jump_(a=300.,b=760.,d=.17): u=tt_(d); f=a*(b/a)**(u/d); p=np.cumsum(f)/SR_; return ((np.where(p%1<.25,1,-1)*.35+np.sin(math.tau*p)*.3)*env(u,d,.004,.05)).astype(np.float32)
def down_(): u=tt_(.85); f=620*2**(-np.floor(u*14)/5.); p=np.cumsum(f)/SR_; return ((np.where(p%1<.5,1,-1)*.28+np.sin(math.tau*p)*.3)*env(u,.85,.005,.1)).astype(np.float32)
def camera_(s=0): u=tt_(.16); n=nz(len(u),30+s); return (bpf(n,2200,8500)*(np.exp(-u/.006)+.8*np.where(u>.07,np.exp(-np.maximum(0,u-.07)/.008),0))).astype(np.float32)
def click_(): u=tt_(.10); n=nz(len(u),33); return (bpf(n,1200,6500)*(np.exp(-u/.004)+.7*np.where(u>.055,np.exp(-np.maximum(0,u-.055)/.004),0))*1.3).astype(np.float32)
def kids_(d=1.6,s=1): y=crowd_(d*1.42,"yeah",16,50+s); i=np.arange(0,len(y)-1,1.42); return np.interp(i,np.arange(len(y)),y).astype(np.float32)
def ping_(f=1240.): u=tt_(1.3); return ((np.sin(math.tau*f*u)+.3*np.sin(math.tau*f*1.5*u))*np.exp(-u/.32)*np.minimum(1,u/.004)*(1+.3*np.sin(math.tau*7*u))*.6).astype(np.float32)
def growl_(d=1.1): u=tt_(d); f=74*(1+.35*np.sin(math.tau*2.3*u)+.15*np.sin(math.tau*6.1*u)); p=math.tau*np.cumsum(f)/SR_; return (bpf(sum(np.sin(k*p+k)/k**.5 for k in range(1,14)),90,900)*(.6+.4*np.sin(math.tau*17*u))*np.sin(np.pi*u/d)*.5).astype(np.float32)
NAME={9:("r10a",4),8:("r9",5),7:("r8",6),6:("r7",8),5:("r6",3),4:("r5",5),3:("r4",4),2:("r3",4),1:("r2",2)}
def zoomtimes():
    """when the next crowd fills the picture on the way through the ten stomachs (the same formula as do_zoom)"""
    a,b=st("zoom"); v=np.linspace(0,1,4001); u=9.72*np.clip(v-.45*np.sin(2*PI*v)/(2*PI),0,1); at=lambda q: float(a+(b-a)*np.interp(q,u,v)); return [at(j-.38) for j in range(1,10)],[at(k+.95) for k in range(0,9) if k+.95<9.7]
class Sound:
    VG={}
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); YE=[crowd_(2.0+.5*j,"yeah",30+8*j,j+1) for j in range(3)]; AW=crowd_(1.6,"aww",26,9); OH=crowd_(1.3,"ooh",28,7); ST_=stamp_(); TH=thump_(); BO_=bonk_(); SC_=scratch_(); SUB=sub_(); KI=[kids_(1.5,j) for j in range(2)]; BP=lambda t,m,g,p=0.,d=.20: fx(t,CP.INS("beep",m,d)*.25,g,p)
        def bells(t,M=(72,76,79),g=.3,d=.1): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.5: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.)
        pops=lambda k,ws,m=67,g=.26: [(add(W(k,w,-.05),"wood",392.*2**(i/7),.42,(i%3-1)*.4),bells(W(k,w,-.03),(m+2*i,m+5+2*i),g,.05)) for i,w in enumerate(ws)]
        facts=lambda *L: [bells(t,(67+2*i,71+2*i),.20,.06) for i,t in enumerate(L)]
        for sc,a,b in T_["ASK"]: d=(b-a)/3; [(add(a+d*i,"wood",660.,.50,0.),add(a+d*i,"tick",1500.,.45,0.),add(a+d*(i+.5),"tick",1000.,.22,0.)) for i in range(3)]; bells(b+.06,(67,74,79,83),.30,.07)
        # --- every bite
        def bite(a,rel,gap,j,g=1.):
            z=min(1.,max(.1,rel)); q=g*min(1.,(gap/.30)**.5); fx(a-.02,crunch_(.30+.70*z,np.random.default_rng(j+3)),(.24+.20*z)*q,(.14,-.06)[j%2]); fx(a-.005,nom_(420-230*z),(.16+.16*z)*q,.05); z>.5 and thud(a,.55*z*q,60-16*z)
        for r in s.RUN[1:]:
            for j,(a,q) in enumerate(r.ch): bite(a,r.r[q]/r.R,min(a-r.ch[j-1][0] if j else 9.,9.),j)
            if r.tc: fx(r.tc-.30,whoosh_(.34,420.,1500.,r.n),.10,-.3); fx(r.tc-.02,crunch_(1.,np.random.default_rng(r.n+90)),.40,-.05); fx(r.tc,nom_(190.),.30); thud(r.tc,1.,44.); fx(r.tc+.16,gulp_(.9),.24); fx(r.t0-.04,whoosh_(.62,240.,1300.,r.n),.20); [fx(r.tc+.02+.10*j,nom_(240+50*j,.6),.08,.4) for j in range(3)]
            a=r.bonk
            if not r.soft: fx(a-.34,whoosh_(.34,300.,1100.,3),.12,-.1); fx(a,BO_,.52,.05); thud(a,1.2,52.); fx(a+.05,boing_(.5),.13,-.1); [add(a+.14+.11*i,"bell",1568*2**(((0,4,7,4,7)[i])/12),.13,.3*math.sin(i*2)) for i in range(5)]; fx(a+.30,ST_,.34,.1); bells(a+.32,(67,72,76,79),.34,.055); fx(a+.36,YE[0],.11)
            elif r.nx: thud(a,.5,60.); fx(a,nom_(150.),.16)
        for j,a in enumerate(HT): bite(a,s.H.r[HK_[j]]/s.H.R,a-HT[j-1] if j else 9.,j,.62)
        # --- the hook and the rule
        fx(-.05,YE[1],.13); t=W("a2","United",-.05); fx(t,ST_,.26); fx(t,OH,.10); a=st("title")[0]; fx(a-.30,whoosh_(.5,300.,1500.,2),.14); fx(a+.02,TH,.5); u_=a; z=W("a4","Eleven",-.12)
        while u_+1.7<z: fx(u_+.52*1.7,crunch_(.6,np.random.default_rng(int(u_*9))),.10,-.45); fx(u_+.48*1.7,BO_,.075,.45); u_+=1.7
        [(fx(z+.33+.11*i,nom_(560*2**(-i/5),1.),.17,i/5-1),add(z+.33+.11*i,"mar",note(z,81-3*i),.22,i/5-1)) for i in range(11)]; bells(W("a4","Every",-.05),(67,71,74),.26,.07); bells(W("a4","Who",-.05),(67,74,79,83),.30,.07); [fx(W("a4","Who")+.22+.45*j,TH,.22) for j in range(4)]
        # --- the row: people run together, land shrinks and grows, the search
        a=st("line")[0]; rg=np.random.default_rng(3); [(add(x,"tick",float(rg.uniform(900,2300)),.05+.05*(x-a)/3.6,float(rg.uniform(-.8,.8)))) for x in a+.85+2.7*np.sort(rg.uniform(0,1,110))**.9]; [fx(a+.85+.14*j+2.6,nom_(330-80*j),.26,j*.5-.5) for j in range(3)]; fx(a+.5,train_(3.2),.07); bells(W("b1","More",-.05),(67,72,76),.28,.06)
        t=W("b2","Mongolia",-.1); fx(t,slide_(1500.,430.,.60),.075,-.5); fx(t+.62,drip_(1100.),.22,-.5); t=W("b2","Bangladesh",-.25); fx(t,slide_(320.,900.,.60),.065,.5); fx(t+.60,TH,.6,.5); thud(t+.60,1.,46.); t=W("b2","Russia",-.55); fx(t,slide_(1000.,380.,.55),.05,0.); fx(t+.55,nom_(260.),.26); bells(W("b2","Russia",-.05),(72,79),.28,.07)
        a=W("b3","Find",-.15); [add(a+.011*j,"tick",900+1000*((j*37)%50)/50,.09,(j%10)/5-1) for j in range(50)]; bells(W("b3","Iceland",-.05),(72,79),.34,.07)
        # --- 1 our own channel
        t=TS["r1"]; fx(t+.55,drip_(1300.),.24,-.2); add(t+.55,"bell",2093.,.20,-.2); [fx(t+1.1+.40*j,nom_(560.,.7),.05,-.2) for j in range(9)]; [fx(t+1.6+2.9*j,clang_(330.,2.4),.06,.3) for j in range(3)]; bells(W("c1","ours",-.05),(72,76),.24,.06); [add(W("c1","three",-.08)+.12*j,"bell",note(t,79+2*j),.24,(j-1)*.4) for j in range(3)]; bo=T_["BONK"]["va"]; fx(bo-1.30,whoosh_(.75,1500.,260.,5),.22); thud(bo-.58,.9,40.); fx(bo-.58,slide_(600.,1500.,.55),.05,-.1); add(bo,"bell",2637.,.34,.1); fx(bo,clink_(3100.,2),.22,.1); fx(bo+.04,boing_(.35),.13,0.); [add(bo+.20+.13*i,"bell",2093*2**(((0,4,7,4)[i])/12),.07,.3*math.sin(i*2)) for i in range(4)]; buzz(W("c3","can't",-.05),.36); facts(W("c4","The",-.05),W("c4","We",-.05))
        # --- 2 the ship, 3 the school, 4 the stadium
        r=s.RUN[1]; t=r.t0; fx(t-.10,toot_(.22),.34,-.2); fx(t+.16,toot_(.42),.40,-.2); fx(t+.3,sea_(16.,1),.075,.1); [fx(t+2.9+3.7*j,gull_(j%3),.045,(.6,-.5,.2,.7)[j%4]) for j in range(4)]; bells(W("d1","nine",-.05),(67,72,76),.26,.06); [fx(AT["d2"]-.30+.16*j,clang_(988.,.7),.13,.3) for j in(0,1)]; fx(AT["d3"]-.02,AW,.05); facts(W("d4","Everybody",-.05),W("d4","this",-.05),W("d4","five",-.05))
        r=s.RUN[2]; t=r.t0; fx(t-.12,ring_(.55),.13,.2); bells(W("e1","sixty",-.05),(67,72,76),.26,.06); fx(AT["e2"]-.10,clang_(1318.,.9),.10,.3); [add(W("e2","Who",-.05)+.25*j,"tick",1500. if j%2 else 1150.,.20,.2) for j in range(5)]; facts(W("e3","Monaco",-.05),W("e3","Liechtenstein",-.05)); buzz(W("e3","homework",-.05),.42); fx(W("e3","homework",.55),KI[0],.06,.3)
        r=s.RUN[3]; t=r.t0; fx(t+.25,YE[1],.12); fx(t+2.6,whoosh_(.4,900.,2600.,8),.05,.4); fx(t+2.95,CP.rim_()*.5,.5,.3); fx(t+3.05,OH,.09,.2); bells(W("f1","one hundred",-.05),(67,72,76),.26,.06); [add(AT["f2"]-.22+.17*j,"bell",f,.24,0.) for j,f in enumerate((659.25,880.))]; facts(*[W("f3",w,-.05) for w in("Andorra","Tonga","Grenada","this")]); facts(W("f4","The",-.05),W("f4","Three",-.05))
        # --- 5 the concert, 6 the station
        r=s.RUN[4]; t=r.t0; fx(t+.2,YE[2],.14); fx(t+.5,sea_(26.,2),.05,-.3); bells(W("g1","two point",-.05),(67,72,76),.28,.06); fx(Z_("g2")-.25,YE[1],.15,.2); fx(Z_("g2")+1.1,YE[0],.07,-.4); fx(AT["g3"]-.02,AW,.06); facts(W("g4","Iceland",-.05)); t=W("g4","five",-.05); [(fx(t+.13*j,nom_(420+50*j),.15,(j-2)*.3),add(t+.13*j,"mar",note(t,67+3*j),.18,(j-2)*.3)) for j in range(5)]; bells(W("g5","Slovenia",-.05),(72,76,79),.28,.06); [fx(W("g5","One",-.10)+.07*j,twang_(f),.09,.3) for j,f in enumerate((174.6,220.,261.6,349.2))]; bells(W("g6","Mongolia",-.05),(72,79),.34,.07)
        r=s.RUN[5]; t=r.t0; fx(t+.1,train_(2.6),.12,-.2); [fx(t+.5+.34*j,rail_(),.08,-.4+.1*j) for j in range(7)]; bells(W("h1","three point",-.05),(67,72,76),.26,.06); fx(Z_("h1")+.04,chime_(),.22,.1); fx(Z_("h2")-.05,hiss_(),.16,.1); fx(AT["h3"]-.02,OH,.09); facts(W("h4","huge",-.05),W("h4","empty",-.05)); fx(W("h4","empty",.25),cricket_(1.0),.06,.5); bells(W("h5","Australia",-.05),(72,79),.34,.07)
        # --- 7 the game
        pops("i1",("A: two","B: twenty","Or C"),67); t=AT["j1"]-.05; bells(t,(60,64,67,72,76,79),.30,.05); fx(t,YE[1],.06); r=s.RUN[6]; fx(r.t0+.02,jump_(260.,900.,.20),.11,-.2); [fx(W("j1","On one",-.05)+.16*j,coin_(j*2),.085,(.4,-.4,.1)[j]) for j in range(3)]; t=W("j1","At the",-.05); [fx(t+.13*j,jump_(300+60*j,760+120*j),.055,(j%3-1)*.5) for j in range(7)]; fx(AT["j2"]-.26,coin_(-5),.10,0.); [buzz(Z_("j2")-.30+.26*j,.34) for j in(0,1)]; facts(*[W("j3",w,-.05) for w in("Sweden","Portugal","Greece")]); fx(W("j3","Deleted",-.05),down_(),.10); facts(W("j4","Mali",-.05),W("j4","Sixty",-.05)); [fx(W("j4","Sixty",-.05)+.07*j,coin_(j),.030,(j%5)/2.5-1) for j in range(10)]
        # --- 8 the city, 9 the playground
        r=s.RUN[7]; t=r.t0; [fx(t+.1+1.3*j,scoot_(1.9,58+7*(j%3),j),.085,(-.6,.6,-.2,.5)[j%4]) for j in range(5)]; BP(t+.05,67,.22,-.4,.12); BP(t+.22,67,.24,-.3,.16); bells(W("k1","Forty",-.05),(67,72,76),.26,.06); [BP(Z_("k2")-.02+.20*j,72,.20,.3,.13) for j in(0,1)]; fx(AT["k3"]-.02,AW,.07); facts(W("k4","One",-.05),W("k4","Canada",-.05)); bells(W("k5","Russia",-.05),(72,79),.34,.07); buzz(W("k5","Nobody",-.05),.25)
        r=s.RUN[8]; t=r.t0; fx(t+.15,KI[1],.13,.2); [fx(t+.5+.52*j,boing_(.4),.075,(-.5,.5)[j%2]) for j in range(5)]; fx(t+3.0,slide_(1300.,420.,.8),.045,.5); bells(W("l1","one hundred",-.05),(67,72,76),.26,.06); fx(AT["l2"]-.15,jump_(340.,1020.,.18),.10,.2); fx(AT["l3"]-.02,OH,.12); fx(AT["l3"]-.02,SUB,.30); facts(W("l4","The biggest",-.05)); buzz(W("l4","But",-.05),.40)
        # --- eight left
        a=st("vote")[0]; fx(a-.05,whoosh_(.6,260.,1200.,9),.18); [(fx(a+.25+.08*j,nom_(480-34*j),.22,j/4-1),add(a+.25+.08*j,"mar",note(a,79-3*j),.22,j/4-1)) for j in range(8)]; bells(W("m1","Which",-.05),(67,74),.26,.07); bells(W("m2","United",-.05),(72,79),.34,.07)
        # --- 10 the channel
        r=s.RUN[9]; t=r.t0; fx(t+.15,YE[2],.15); [fx(t+.6+.31*((j*7)%9),camera_(j),.10,(j%5)/2.5-1) for j in range(14)]; bells(W("n1","MrBeast",-.05),(67,72,76,79),.30,.06); bells(W("n1","Five",-.05),(72,76),.26,.06); [fx(AT["n2"]-.14+.07*j,CP.INS("pizz",60+3*j,.2)*.2,.32,-.2) for j in(0,1)]; t=AT["n3"]-.06; fx(t,SC_,.30); fx(Z_("n3")-.10,OH,.10); fx(AT["n4"]-.10,AW,.07); w=W("n4","third",-.35); facts(*[w+.16*i for i in range(4)])
        t=W("n5","They",-.15); bells(W("n5","China",-.05),(67,71),.24,.06); fx(t,YE[2],.24); fx(t+.8,YE[1],.13); bells(t,(60,64,67,72,76,79,84,88),.34,.05); fx(t,ST_,.3); t=AT["n6"]-.08; fx(t-.30,SC_,.42); fx(Z_("n6")+.10,cricket_(1.0),.16,.45); thud(W("n6","eleven",-.05),1.1,36.); fx(W("n6","eleven",-.05),SUB,.30)
        # --- 11 the sponge
        a=st("hello")[0]; [fx(a+.10+.62*j,drip_(900+130*((j*2)%3)),.16,.5) for j in range(9)]; t=AT["o1"]-.85; fx(t,squeak_(.55,520.),.10,-.5); fx(t+.1,splash_(4),.14,-.5); fx(t+.62,squeak_(.20,900.),.08,-.3); [fx(t+.25+.09*j,drip_(1200+150*j),.08,-.6+.1*j) for j in range(6)]; fx(AT["o2"]-.05,squeak_(.15,1100.),.05,-.3); bells(W("o2","only",-.05),(67,64),.28,.10)
        z0=W("o3","Scientists",-.15); z1=W("o3","In a piece",-.1); z2=W("o3","fifty",-.1); z3=AT["o4"]-.15; zd=W("o3","But",-.1); fx(zd,slide_(240.,1300.,z0-zd,0.),.06); fx(zd,whoosh_(z0-zd+.25,260.,1900.,6),.24); fx(z0-.03,drip_(420.),.40); L=z2+.15-z0; rg=np.random.default_rng(5)
        [add(z0+L*(n/35.652)**.5,"mar",note(z0+L*(n/35.652)**.5,78+(n-10)*.9),.16,(n%3-1)*.4) for n in range(11,36)]; [fx(z0+L*(n/35.652)**.5,drip_(float(1500+40*n)),.07,(n%5)/2.5-1) for n in range(11,36)]
        for n in range(1,11): q=z0+L*(n/35.652)**.5; m=min(26,2**n); [fx(float(q-.02+.20*x),drip_(float(620*2**(n/8)*rg.uniform(.85,1.3))),.30/m**.55+.012,float(rg.uniform(-.8,.8))) for x in np.sort(rg.uniform(0,1,m))]; add(q,"mar",note(q,60+2*n),.20,0.)
        bells(z1,(72,79),.28,.06); fx(z2+.12,SUB,.50); fx(z2+.12,ST_,.30); bells(z2+.15,(67,72,76,79,84),.34,.05); zz=W("o4","six",-.25); [(fx(zz+.13*i,nom_(430-24*i),.22,i/3-1),add(zz+.13*i,"mar",note(zz,67+2*i),.24,i/3-1)) for i in range(7)]; fx(z3,whoosh_(.4,300.,1300.,4),.14); bells(W("o4","all",-.1),(67,72,76,79),.28,.06)
        a=st("duel")[0]; fx(a+.10,slide_(110.,330.,1.15,0.),.20); fx(a+.10,whoosh_(1.2,160.,1100.,5),.24); fx(a+1.22,TH,.9); thud(a+1.22,1.2,38.); fx(a+1.22,SUB,.35); fx(a+.45,OH,.09,.4); T1=s.R11.ch[0][0]; K,B=words.knock(); [(add(T1-B+q,"wood",280*2**((m-67)/12),.62,.1),fx(T1-B+q,TH,.45,.1)) for q,m in K]; t=s.R11.ch[1][0]
        for x in(T1,t): fx(x,SUB,.45); fx(x,crunch_(1.,np.random.default_rng(int(x*7))),.42); fx(x,nom_(150.),.34); thud(x,1.2,38.)
        fx(t+.35,gulp_(1.),.50); fx(AT["o6"]-.02,AW,.13); n_=W("o6","Nobody",-.1); [add(n_+.10*j,"wood",360*2**(-j/5),.34,0.) for j in range(5)]; fx(n_+1.15,burp_(64.,.75),.55); fx(n_+2.10,cricket_(1.3),.09,.45); fx(n_+2.45,drip_(1150.),.20,.5)
        # --- inside
        a=st("dark")[0]; fx(a,wind_(b_:=st("dark")[1]-a+.4,4,120.,420.),.10); [fx(a+.35+1.0*j,TH,.20) for j in range(7)]; fx(AT["p1"]-.42,nom_(300.),.16); fx(AT["p1"]-.20,nom_(300.),.16); fx(AT["p2"]-.10,jump_(300.,800.,.14),.05,.3); t=W("p3","Let's",-.15)+.25; fx(t,zip_(1),.14); fx(t+.15,ping_(),.16); bells(t+.2,(72,79),.24,.07)
        J,K_=zoomtimes(); a,b=st("zoom"); fx(a,slide_(880.,150.,b-a,1.5),.030); fx(a-.1,whoosh_(1.2,200.,1200.,7),.16); [(fx(x-.38,whoosh_(.62,1300.,260.,j),.17,(-.4,.4)[j%2]),fx(x,gulp_(.55),.13,(.3,-.3)[j%2]),thud(x,.6,50.-j)) for j,x in enumerate(K_)]; fx(b-.25,splash_(6),.26); fx(b-.1,TH,.6)
        a=st("belly")[0]; [fx(a+.45+.80*j,TH,.16) for j in range(6)]; [fx(a+.3+.43*j,drip_(380+90*((j*5)%7)),.09,(j%3-1)*.6) for j in range(11)]; fx(Z_("p4")-.35,YE[0],.10); g=AT["p5"]-.45; fx(g,zip_(3),.10,-.4); fx(Z_("p5")-.05,growl_(1.0),.28,-.3)
        z0=W("q1","it needs",-.1); z1=Z_("q1")-.15; U=np.linspace(0,1,2001); V=3+515*U**1.6; [add(z0+(z1-z0)*float(np.interp(v,V,U)),"tick",700+2.6*v,.13+.10*v/518,(j%7)/3.5-1) for j,v in enumerate(range(8,518,9))]; [add(z0+(z1-z0)*float(np.interp(v,V,U)),"mar",note(z0,62+v/25),.24,0.) for v in(100,200,300,400,500)]; fx(st("bite")[0]+.2,nom_(330.),.12); fx(z1,TH,.7); bells(z1,(67,72,76,79),.34,.05); [fx(z1+.25+.98*j,nom_(260.),.15,-.1) for j in range(7)]
        q=W("q2","Subscribe",-.12); fx(q,zip_(0),.07,-.4); fx(q+.48,click_(),.42,-.3); [add(q+.56+.10*j,"bell",f,.30,.2) for j,f in enumerate((1318.5,1760.,2637.))]; fx(Z_("q2")-.35,growl_(.7),.18,-.1); fx(AT["q3"]-.05,AW,.06)
        # --- the table and good-bye
        a=st("table")[0]; fx(a-.05,whoosh_(.6,260.,1200.,11),.18); [add(a+.05+.012*j,"tick",800+9*j,.13,(j%13)/6.5-1) for j in range(60)]; bells(W("s1","Find",-.05),(67,72,76,79),.30,.06); bells(AT["s2"]-.05,(67,74),.26,.07); t=W("s2","And",.15); [(add(t+.14*j,"wood",420*2**(j/6),.28,(.7,.9,-.9,-.7)[j]),fx(t+.14*j,nom_(500+60*j),.13,(.7,.9,-.9,-.7)[j])) for j in range(4)]; bells(W("s2","Tell",-.05),(72,76,79),.30,.06); z=W("s3","One",-.05); fx(z-.1,jump_(300.,900.,.16),.06,-.2); fx(W("s3","bite",-.05),crunch_(.5,np.random.default_rng(4)),.24); fx(W("s3","bite",-.05),nom_(420.),.24)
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
        LY=("drums","bass","arp","lead","pad","think","pulse","open"); lay={k:[] for k in LY}; hits=[]; rise=[]; roll=[]; fan=[]; extra=[]; M_=[]; at=lambda t,v: M_.append((t,v))
        GAME=(.95,.95,.90,.95,.55,0.,0.,1.); INFO=(.50,.75,.45,0.,.45,0.,0.,.32); ROOM=(.80,.9,.80,.70,.6,0.,0.,.85); QUIZ=(.6,0.,0.,0.,0.,.85,0.,.42); ASK_=(.9,0.,0.,0.,0.,1.,.55,.95); STOP=(0.,)*7+(1.,); SOFT=(0.,.45,.60,0.,.65,0.,0.,.5); EAT=T_["EAT"]
        at(0.,STOP); hk=HT[-1]+.30; at(hk,INFO)
        for e in words.SEQ:
            if e[0] in AT: at(max(AT[e[0]]-.08,hk),INFO); at(max(Z_(e[0])+.06,hk),ROOM)
        for k,(a,b,T) in EAT.items(): at(a+.05,STOP); at(b+.02,ROOM); k not in("r10a","r10b","r11") and roll.append((T[0]-.42,T[0]-.03,.9))
        for N,sc,a,b in STG:
            if N[0]=="c" and N[1:].isdigit():
                i=int(N[1:])-1; r=s.RUN[i]; a=r.t0 if r else a; at(a-.18,STOP); at(a+.01,(GAME if i!=6 else INFO) if i else SOFT); hits.append((a+.02,.9 if i else .35)); i and hits.append((r.tc,1.))
            elif N in("title","line"): hits.append((a+.02,.9))
            elif N in("quiz","vote"):
                k=dict(quiz="i1",vote="m1")[N]; at(a-.16,STOP); at(a+.01,QUIZ); at(AT[k]-.07,QUIZ); at(Z_(k)+.061,QUIZ); q0,q1=ask(sc); at(q0,ASK_); rise.append((q1-1.2,q1,.045)); at(q1,INFO); hits.append((q1+.02,.9))
            elif N=="hello": at(W("n6","eleven",-.3),STOP); at(Z_("n6")+.061,STOP); at(a+.35,(.7,.6,.7,0.,.3,0.,0.,.5))
            elif N=="germs": z2=W("o3","fifty",-.1); at(AT["o3"]-.079,(.6,.6,.6,0.,.4,0.,0.,.36)); at(z2+.10,STOP); at(Z_("o3")+.061,STOP); at(AT["o4"]-.079,(.6,.8,.5,0.,.6,0.,0.,.4))
            elif N=="duel": at(a-.02,STOP); at(AT["o5"]-.079,STOP); at(Z_("o5")+.061,STOP)
            elif N=="zero": at(a-.02,STOP); at(AT["o6"]-.079,STOP); at(Z_("o6")+.061,STOP)
            elif N in("dark","zoom"): at(a-.02,STOP); [(at(AT[k]-.079,STOP),at(Z_(k)+.061,STOP)) for k in(("p1","p2","p3") if N=="dark" else ())]
            elif N=="belly": at(a-.02,STOP); at(a+.05,(0.,.6,.5,0.,.7,0.,0.,.45)); [(at(AT[k]-.079,(0.,.6,.5,0.,.7,0.,0.,.38)),at(Z_(k)+.061,(0.,.6,.6,0.,.7,0.,0.,.6))) for k in("p4","p5")]
            elif N=="bite": z1=Z_("q1")-.15; at(AT["q1"]-.079,(.4,.7,.5,0.,.4,0.,0.,.32)); hits.append((a+.02,.6)); hits.append((z1,.9)); q=W("q2","Subscribe",-.12); hits.append((q+.50,.8))
            elif N=="table": at(a-.1,STOP); at(a+.01,GAME); hits.append((a+.02,1.1)); at(Z_("s1")+.07,GAME)
            elif N=="bye": at(Z_("s2")+.061,ROOM); at(Z_("s3")+.061,GAME); z=math.ceil((Z_("s3")+.35)/BT)*BT; at(z,STOP); fan.append((z,1.,((0.,(7,12,16),.19),(.2,(7,12,16),.19),(.4,(12,16,19),.75))))
        t=W("n5","They",-.15); at(t,STOP); fan.append((t,.95,((0.,(4,7,12),.18),(.2,(4,7,12),.18),(.4,(7,12,16),.35),(.8,(9,14,17),.20),(1.,(12,16,19),.9)))); at(Z_("n5")+.061,STOP); at(AT["n6"]-.079,STOP); at(AT["n3"]-.079,STOP); at(Z_("n3")+.061,STOP)
        # five knocks before the last two bites; the way back through all songs
        T1=s.R11.ch[0][0]; K,B=words.knock(); [extra.extend([(T1-B+q,"pizz",(m,.3),.16,0.),(T1-B+q,"tpt",(m-12,.2),.07,-.2),(T1-B+q,"acc",(m,.2),.05,.2)]) for q,m in K]
        J,_=zoomtimes(); J=J+[st("zoom")[1]]
        for j,(a,b) in enumerate(zip(J,J[1:])):
            nm,m=NAME[9-j]; N,B=words.run(words.TUNE[nm][1]); N=N[:m+1]; L=[(q-N[0][0],v) for q,v in N[:m]]; len_=(N[m][0] if len(N)>m else B)-N[0][0]; f=min(60/words.TUNE[nm][0],(b-a-.04)/len_)
            for i,(q,v) in enumerate(L): d=((L[i+1][0] if i+1<len(L) else len_)-q)*f*.92; [extra.append((a+q*f,"tpt" if ins=="tpt3" else ins,(int((CP.third(nm,v) if ins=="tpt3" else v)+up),round(min(1.2,max(.07,d)),2)),.105*k,(.05,-.25,.25,0.)[w])) for w,(ins,up,k) in enumerate(CP.LEAD[nm])]
        for t,v in sorted(M_,key=lambda z:z[0]): [lay[k].append((t,q)) for k,q in zip(LY,v)]
        L={}
        for k,v in lay.items():
            o=[]; p=v[0][1]
            for t,g in v: o+=[(t-.02,p),(t+.01,g)]; p=g
            L[k]=o
        eats=[("hook",HT[0],.70)]+[(k,v[2][0]) for k,v in EAT.items()]; x=CP.band(s.total,L,place,eats,[h for h in hits if h[0]<s.total-.05],rise,roll,fan,extra)[:n]; x=np.pad(x,((0,max(0,n-len(x))),(0,0)))
        u=np.sqrt(np.array([(x[i:i+4800]**2).mean() for i in range(0,len(x),4800)])); g_=.070/max(1e-6,float(np.sqrt((u[u>.02]**2).mean()))); return np.tanh(x*g_*2.2)/2.2+s.noises(n)
    def extra_sound(s): return s.sounds()
