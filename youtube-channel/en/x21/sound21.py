"""x21, sound: every country that lands is a soft note of the tune that is playing, big ones make a thud; the boxes are shaken, countries without room bounce off, the floor opens; snowballs, waves, a rocket, the peel of the Moon, a robot, Bob. The music (music21.py) follows the clock of the boxes: the last note of every tune is the moment when nothing fits any more."""
from scenes21b import *
import ast,music21 as MU,words
from noir20 import near,noir
from scipy.signal import butter,sosfilt
HX=os.path.dirname(os.path.abspath(__file__)); SR_=48000
bpf=lambda y,a,b: sosfilt(butter(2,(a/(SR_/2),b/(SR_/2)),"band",output="sos"),y)
def _take(f,names,more={}):
    f=open(os.path.join(HX,"..",f)).read(); ns=dict(np=np,math=math,SR_=SR_,PI=PI,butter=butter,sosfilt=sosfilt,bpf=bpf,**more); ns["bandp"]=lambda x,a,b: bpf(x,a,b); ns["VOW"]={"yeah":((560,.9),(1750,.7),(2500,.35)),"ooh":((340,1.),(820,.45),(2300,.08)),"aww":((620,1.),(980,.6),(2400,.15))}
    for n in ast.parse(f).body:
        if isinstance(n,ast.FunctionDef) and n.name in names: exec(compile(ast.Module([n],[]),"old","exec"),ns)
    return [ns[n] for n in names]
res,boing_,squeak_,burp_=_take("x07/sound7.py",["res","boing_","squeak_","burp_"]); whoosh_,=_take("x09/sound9.py",["whoosh_"]); crowd_,thump_=_take("x12/sound12.py",["crowd_","thump_"]); tt_,stamp_,clink_=_take("x14/sound14.py",["tt_","stamp_","clink_"],dict(res=res)); splash_,gulp_,shimmer_=_take("x17/sound17.py",["splash_","gulp_","shimmer_"],dict(tt_=tt_))
def env(u,d,a=.01,r=.05): return np.minimum(1,u/a)*np.minimum(1,np.maximum(0,d-u)/r)
def nz(n,s=0): return np.random.default_rng(s).normal(size=n)
bonk_,slide_,zip_,drip_,wind_,scratch_,sub_=_take("x18/sound18.py",["bonk_","slide_","zip_","drip_","wind_","scratch_","sub_"],dict(tt_=tt_,env=env,nz=nz)); paper_,rewind_=_take("x20/sound20.py",["paper_","rewind_"],dict(tt_=tt_,env=env,nz=nz))
# --- new noises ------------------------------------------------------------------------------------------------------------------------------
def rattle_(d=.95,s=0):
    """two hundred countries in a box that somebody shakes"""
    u=tt_(d); g=np.random.default_rng(s); y=np.zeros(len(u)); sh=np.abs(np.sin(math.tau*4.6*u))**1.5
    for a in np.sort(g.uniform(0,d-.05,150)): i=int(a*SR_); m=min(len(y)-i,int(.035*SR_)); v=np.arange(m)/SR_; f=g.uniform(500,2600); y[i:i+m]+=np.sin(math.tau*f*v)*np.exp(-v/.007)*g.uniform(.2,1.)*(.25+sh[i])
    return (y*.33+bpf(nz(len(u),s+3),300,2400)*sh*.22).astype(np.float32)*env(u,d,.02,.10).astype(np.float32)
def tumble_(d=.95,s=0):
    """the floor opens and everything falls out"""
    u=tt_(d); g=np.random.default_rng(50+s); y=np.zeros(len(u))
    for a in np.sort(d*.75*g.beta(1.2,2.2,170)): i=int(a*SR_); m=min(len(y)-i,int(.05*SR_)); v=np.arange(m)/SR_; f=2100*math.exp(-1.7*a/d)*g.uniform(.7,1.3); y[i:i+m]+=np.sin(math.tau*f*v)*np.exp(-v/.011)*g.uniform(.3,1.)
    return (y*.30+bpf(nz(len(u),s+9),140,900)*np.exp(-u/.35)*.5).astype(np.float32)*env(u,d,.01,.15).astype(np.float32)
def puff_(s=0): u=tt_(.20); return (bpf(nz(len(u),s+20),350,3400)*np.exp(-u/.030)*.8+np.sin(math.tau*(130*u+50*.02*(1-np.exp(-u/.02))))*np.exp(-u/.035)*.6).astype(np.float32)
def sea_(d,s=0,hi=1400.): u=tt_(d); n=nz(len(u),s+31); g=(.5+.5*np.sin(math.tau*.19*u+s))**1.5; return ((bpf(n,120,520)*(.5+.5*g)+bpf(n,500,hi)*.55*g)*env(u,d,.5,.6)).astype(np.float32)
def flood_(d=1.5): u=tt_(d); w=np.sin(PI*u/d)**1.1; n=nz(len(u),77); return ((bpf(n,90,500)*1.2+bpf(n,500,2600)*w*1.1+bpf(n,2600,9000)*w**2*.9)*w).astype(np.float32)
def roar_(d=3.1):
    u=tt_(d); n=nz(len(u),55); w=np.minimum(1,u/.35)*np.exp(-np.maximum(0,u-d*.45)/1.0)*np.minimum(1,(d-u)/.3).clip(0); return ((bpf(n,40,220)*1.7+bpf(n,220,1400)*.55*(1+.4*np.sin(math.tau*23*u))+np.sin(math.tau*(44*u+10*u*u))*.25)*w).astype(np.float32)
def rip_(d=1.0):
    """the skin of the Moon comes off"""
    u=tt_(d); g=np.random.default_rng(12); k=np.cumsum(70+190*(u/d))/SR_; p=np.exp(-(k%1)*6); return (bpf(nz(len(u),13),700,6800)*p*(.5+.5*u/d)*env(u,d,.03,.08)*1.3).astype(np.float32)
def servo_(d=.5,f0=420.,f1=760.): u=tt_(d); f=f0+(f1-f0)*np.sin(PI*u/d); p=np.cumsum(f)/SR_; return (bpf(np.where(p%1<.5,1.,-1.)*.6+np.sin(math.tau*3*p)*.25,300,4200)*env(u,d,.02,.05)*.55).astype(np.float32)
def chirp_(a=1400.,b=2100.,d=.09): u=tt_(d); f=a+(b-a)*u/d; return (np.sin(math.tau*np.cumsum(f)/SR_)*np.sin(PI*u/d)).astype(np.float32)
def suck2_(d=2.4):
    u=tt_(d); n=nz(len(u),71); y=np.zeros(len(u),np.float64); K=24; h=len(u)//K
    for i in range(K+1): a=max(0,(i-1)*h); b=min(len(u),(i+1)*h); q=i/K; f=170*(9.**q); w=np.sin(PI*np.arange(b-a)/max(1,(b-a)))**2; y[a:b]+=bpf(n[a:b],f*.8,f*1.5)*w*(.35+.9*q)
    return (y*env(u,d,.2,.10)).astype(np.float32)
def rumble_(d=1.2): u=tt_(d); n=nz(len(u),66); return ((bpf(n,28,120)*2.4+np.sin(math.tau*41*u)*.3)*(.6+.4*np.sin(math.tau*7.3*u))*env(u,d,.05,.35)).astype(np.float32)
# --- the harmony: box → (beats, faster by, chords, beats per chord) --------------------------------------------------------------------------
TUNE=dict(italy=(28,1.5,MU.FUNH,2.),texas=(30,1.35,MU.YELH,2.),greenland=(16,1.45,"Em Am Em Em C B7 Em B7",2.),race=(28,1.35,MU.TELH,2.),russia=(30,1.8,MU.KORH,2.),africa=(24,1.25,MU.AFH,4.),atlantic=(30,1.5,MU.SAIH,4.),mars=(35,1.25,"Gm",5.),pacific=(48,2.6," ".join([MU.KAH,MU.KFH,MU.KAH]),4.))
HIT=dict(italy=("G",79),texas=("D",74),greenland=("Em",76),race=("C",72),russia=("Am",69),africa=("G",79),moon=("E",76),atlantic=("Em",76),mars=("Gm",67),pacific=("Bm",71))
def span(n): c=CL[n]; F=T_["PHYS"][n]; return float(c.a[0]),c.film(F["full"]),c.film(F["open"])      # pour, full, floor opens
def tfast(): return Z_("h6")-.35
_WA={}
def chordat(t):
    for n in RO21:
        t0,tf,op=span(n)
        if not t0-.3<=t<op: continue
        if t>=tf-.02: return HIT[n][0]
        if n=="moon": return "C#m" if t<tfast() else "E"
        B,acc,H,st_=TUNE[n]
        if n not in _WA: w=MU.warp(B,tf-t0,acc); X=np.linspace(0,B,1201); _WA[n]=(np.array([w(x) for x in X]),X)
        b=float(np.interp(t-t0,*_WA[n])); return H.split()[min(len(H.split())-1,int(b/st_+1e-6)) if len(H.split())>1 else 0]
    return "D"
def note(t,m): r,q=MU.cho(chordat(t)); return MU.hz(min((near((r+v)%12,m) for v in q[:3]),key=lambda z:abs(z-m)))
class Sound:
    VG={}
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); fx=lambda t,y,g,p=0.: s.fx.append((t,y,g,p)); TH=thump_(); ST_=stamp_(); SUB=sub_(); YE=[crowd_(1.9+.5*j,"yeah",28+8*j,j+1) for j in range(2)]; OH=crowd_(1.2,"ooh",24,7); AW=crowd_(1.3,"aww",22,9); CLI=clink_()
        def bells(t,M=(72,76,79),g=.3,d=.08): [add(t+d*i,"bell",note(t,m),g,(-.3,.3)[i%2]) for i,m in enumerate(M)]
        buzz=lambda t,g=.45: (add(t,"wood",196.,g,0.),add(t+.09,"wood",147.,g,0.)); thud=lambda t,g=1.,f=46.: add(t,"thud",f,g,0.); popw=lambda t,k=0,g=.34,p=0.: add(t,"wood",392.*2**(k/12),g,p)
        def drops(B,film,lo=-1e9,hi=1e9,g=1.):
            """every country that lands; the gain sinks when many of them fall at once"""
            TT=[(film(T),i) for i,T in enumerate(B.T)]; TT=[(t,i) for t,i in TT if lo<=t<hi]; tt__=np.array([t for t,_ in TT])
            for t,i in TT:
                r=math.sqrt(TL.load([B.code[i]])[B.code[i]]["km2"])*B.k0*B.q; x=max(-.8,min(.8,(B.off[0]+float(B.P0[i][0])*B.q-960)/700)); m=int(((tt__>t-.15)&(tt__<t+.15)).sum()); v=1/math.sqrt(max(1.,m/2.5)); add(t+.02,"mar",note(t,58+34*i/max(1,B.N-1)),g*v*min(.36,.15+.0042*r),.7*x); r>34 and add(t+.10,"thud",130-.45*min(r,130),g*v*min(.75,.18+r/210),.5*x)
        def shook(a,d=1.,g=1.,j=0): fx(a+.04,rattle_(.95*d,j),.30*g); [add(a+.06*d+i/9.2*d,"thud",70.,.62*g,(-.4,.4)[i%2]) for i in range(9)]
        # ------------------------------------------------ the opening
        B=s.box("moon",(960.,600.),(868.,868.)); a,b=st("rain"); drops(B,lambda T: a+(T-2.5)/.97,a,b,.9); fx(a-.02,whoosh_(.5,1500.,260.,1),.16); thud(.03,1.2,44.); fx(.02,TH,.5)
        for t,m in((W("a1","onto",-.08),72),(W("a2","Real shapes",-.05),69),(W("a2","Real size",-.05),72),(W("a2","Nobody",-.05),76)): thud(t,1.,48.); fx(t,TH,.35); bells(t,(m,m+4,m+7),.26,.05)
        a,b=st("flash"); K=[("texas",a,W("a3","And into Africa",-.05),4.2),("africa",W("a3","And into Africa",-.05),W("a3","And onto Mars",-.05),3.6),("mars",W("a3","And onto Mars",-.05),b,4.6)]
        for j,(n,q0,q1,x0) in enumerate(K): B=s.box(n,(960.,600.),(1500.,868.)); drops(B,lambda T: q0+(T-x0)/1.5,q0,q1,.75); fx(q0-.14,whoosh_(.34,500.,2600.,j+2),.20,(-.4,.4,0.)[j]); thud(q0,1.35,44.); fx(q0,TH,.6); fx(q0+.01,ST_,.16)
        a,b=st("row"); t0=W("a4","Ten",-.1); tq=W("a4","Which",-.05); L=[q for k in RO21 for q in(("aus","usa") if k=="race" else (k,))]; T=[t0+(tq-.35-t0)*(i/len(L))**.92 for i in range(len(L))]; fx(a-.05,whoosh_(.5,300.,1300.,6),.15); [(popw(t,-5+2*i,.40,(i%3-1)*.4),add(t,"mar",note(t,57+3*i),.34,(i%3-1)*.4),thud(t,.20+.07*i,95.-4*i)) for i,t in enumerate(T)]; t=W("a4","Every",-.05); thud(t,.8); bells(tq,(69,74,78,81),.28,.06); thud(tq,1.1,45.)
        a,b=st("pick"); fx(a-.04,whoosh_(.45,300.,1500.,7),.14); [add(a+.10+.0035*6*i,"tick",900.+55*i,.20,i/16-1) for i in range(33)]; thud(a+.02,.9); tj=W("a6","Jamaica",-.12); tm=W("a7","Mexico",-.12); [(popw(t,k,.5,p),bells(t+.05,(69+k,74+k,78+k),.26,.06),fx(t-.1,whoosh_(.3,400.,1500.,8+k),.12,p)) for t,k,p in((tj,0,-.4),(tm,2,.4))]
        t=AT["a5"]+.2
        while t<b-.1: add(t,"tick",1500. if int(round((t-AT["a5"]-.2)/.5))%2==0 else 1180.,.24,.5); t+=.5
        # ------------------------------------------------ the ten rounds
        NT=dict(italy=W("b1","Italy",-.06),texas=W("c1","Texas",-.06),greenland=st("greenland")[0]+.15,race=W("e1","Round four",-.02),russia=W("f1","Russia",-.06),africa=st("africa")[0]+.15,moon=st("fly")[0]+.35,atlantic=W("i1","Atlantic",-.06),mars=W("j1","Mars",-.06),pacific=st("pacific")[0]+.15)
        for i,n in enumerate(RO21):
            c=CL[n]; t0,tf,op=span(n); BB=[s.box(n)] if n!="race" else [s.box("aus",*RA_),s.box("usa",*RU_)]; a=st({"race":"race"}.get(n,n))[0]; n!="moon" and (fx(a-.04,whoosh_(.5,240.,1150.,10+i),.17)); thud(NT[n],1.05,45.); bells(NT[n],(69,74,79),.26,.055)
            for who,tx,t in s.BET[n]: popw(t,3 if who=="G" else -2,.38,-.7 if who=="G" else -.4)
            for B in BB: drops(B,c.film,t0,tf+.1,1. if n!="race" else .72)
            SH=sorted({round(c.film(x),2) for B in BB for x in B.shk}); [shook(t,1. if n!="moon" else .67,1. if k==0 else .55,i+k) for k,t in enumerate(SH) if k==0 or t>SH[0]+.6]
            fx(tf+.10,YE[i%2],.14+.01*i); bells(tf+.06,(67,71,74,79,83),.30,.06); thud(tf,1.4,42.); fx(tf,TH,.55); fx(tf+.1,zip_(i%3),.05)
            for j,(q,t) in enumerate(s.REJ.get(n,())): p=(.5,-.5)[j%2] if len(s.REJ[n])>1 else .5; fx(t-.28,slide_(1300.,520.,.27,0.),.05); thud(t,.9,70.); fx(t,boing_(.45),.17,p*.3); add(t+.01,"wood",230.,.34,0.); fx(t+.05,slide_(500.,1700.,.6,6.),.045,p)
            for codes,TT,t1 in s.LIFT.get(n,()):
                for j,t in enumerate(TT): popw(t-.02,2*j+2,.36,(j-(len(TT)-1)/2)*.5); add(t,"bell",note(t,76+3*j),.28,(j-(len(TT)-1)/2)*.5); fx(t-.10,whoosh_(.25,500.,1700.,30+j),.07)
            fx(op,tumble_(.95,i),.34); fx(op,whoosh_(.75,1500.,170.,40+i),.22); [add(op+.03+.021*k,"mar",MU.hz(92-.9*k),.10,(-.5,.5)[k%2]) for k in range(36)]
        # ------------------------------------------------ what is special in the rounds
        t=AT["b2"]; popw(t,-4,.3); t=AT["c5"]; fx(t+.1,whoosh_(.35,700.,2200.,51),.10)
        a=st("map")[0]; fx(a-.04,whoosh_(.5,240.,1150.,61),.17); thud(a+.05,1.05,45.); t=W("d1","Africa",-.1); popw(t,0,.45); thud(t,.8); t=W("d2","Your",.0); fx(t,scratch_(),.20); buzz(t+.1,.42); u0=W("d2","blow",-.1); u1=W("d2","Africa",-.05); fx(u0,slide_(1250.,330.,max(.4,u1-u0),4.),.055); thud(u1,1.1,44.); bells(u1,(69,74,77,81),.28,.06)
        a,b=st("greenland"); fx(a-.1,wind_(b-a+.2,3,300.,1000.),.075); t=AT["d4"]-.05
        for j in range(16): q=t+.085*j; fx(q,whoosh_(.22,600.,1700.,70+j),.055,-.6); fx(q+.42,puff_(j),.20,rnk(70+j)[0]-.5)
        for k,w,m in(("e1","Australia",69),("e1","the USA",74),("e2","Australia",69),("e3","the USA",74)): t=W(k,w,-.05); popw(t,0 if m==69 else 5,.42,-.1 if m==69 else .5)
        t=W("e5","It's",-.05); thud(t,1.3,43.); fx(t,TH,.6); bells(t,(72,76,79,84),.32,.06); fx(t+.15,OH,.10); fx(AT["e6"]-.02,boing_(.4),.08,-.4)
        for j in range(3): t=W("f4","Push",0.,j); thud(t,.8,60.); fx(t,TH,.30)
        a=st("who")[0]; fx(a-.04,whoosh_(.5,240.,1150.,62),.17); thud(a+.12,.9); popw(a+.4,5,.4); t=AT["g2"]-.05; fx(t,boing_(.5),.13); bells(t,(67,71,74,79),.28,.07); t=W("g3","Africa",-.05); thud(t,1.05,45.); t=W("g3","On many",-.05); popw(t,-3,.36); t=W("g3","But",-.05); buzz(t,.36); fx(t,slide_(1150.,300.,1.25,4.),.055); thud(t+1.25,1.1,44.); bells(t+1.25,(67,71,74,79),.26,.06)
        a,b=st("fly"); fx(a,roar_(b-a+.2),.34,-.2); fx(b-.5,whoosh_(.6,300.,1600.,63),.14)
        tp=W("h2","peel",-.1); tl=W("h2","and lay",-.1); td=W("h2","That",-.1); tw_2=W("h2","twice",-.1); fx(tp,rip_(max(.5,tl-tp)),.17); fx(tl,whoosh_(.7,900.,240.,64),.14); fx(tl,slide_(420.,820.,.5,3.),.045); thud(td+.3,.9); bells(td+.25,(64,68,71,76),.26,.07); popw(tw_2,0,.4,-.5); popw(tw_2+.16,4,.4,.5)
        ts=AT["h4"]-.1; popw(ts,-5,.40,.6); fx(AT["h3"]-.1,shimmer_(1.),.08); t=tfast(); fx(t-.05,rewind_(.5),.15); fx(t,slide_(400.,1900.,.5,0.),.05); fx(AT["h7"]-.05,rumble_(1.5),.34)
        a,b=st("atlantic"); fx(a,sea_(b-a,1),.085); fx(W("i2","into",.1),splash_(5),.20,-.3); fx(W("i2","water",.05),splash_(6),.16,.3); fx(AT["i3"]-.12,flood_(1.45),.30)
        a,b=st("mars"); fx(a,wind_(b-a,5,160.,480.),.075); t=AT["j2"]-.1; fx(t,servo_(.45),.045); [fx(t+.05+.13*k,chirp_(1300.+250*(k%3),1900.+300*((k+1)%3)),.05,.1) for k in range(3)]; fx(Z_("j2")+.02,servo_(.35,760.,480.),.04); fx(AT["j4"]-.05,rumble_(1.5),.36)
        a,b=st("pacific"); fx(a,sea_(b-a,2),.085); fx(AT["k2"]-.15,splash_(7),.12); fx(AT["k3"]-.12,flood_(1.55),.30)
        a,b=st("bob"); tn=AT["k7"]-.05; fx(a,suck2_(max(.8,tn-a)),.26); popw(a+.06,-9,.45); fx(a+.05,SUB,.35); thud(tn,1.2,43.); buzz(tn,.5); fx(tn,whoosh_(.6,1500.,300.,65),.22); fx(tn+.45,gulp_(1.),.20)
        # ------------------------------------------------ the last box
        a,b=st("wait"); t=W("l1","There",-.1); popw(t,0,.42); fx(t,shimmer_(1.2),.10); bells(t,(69,74,78),.28,.08); t=W("l1","And",-.1); popw(t,-5,.42,.4); thud(t,.8); popw(W("l2","ten",-.1),3,.4,-.6); t=W("l3","Watch",-.1); thud(t,1.1,44.); R=np.random.default_rng(5); L=b-t
        for k in range(int(L/.045)): fx(t+.045*k,TH,.035+.10*(k*.045/L)**2,(-.15,.15)[k%2])      # a soft roll
        PL=s.plan_home(); n=len(PL); a,b=st("fly_home"); bells(a+.02,(62,69,74),.24,.07)
        for j,(q,T) in enumerate(PL):
            r=math.sqrt(s.pieces()[q].km2)/4100.; x=max(-.8,min(.8,s.pieces()[q].at[0]/800)); d=s.fd(j)
            if j<5: fx(T-d+.05,whoosh_(.85,260.,1300.,80+j),.15,x*.5); thud(T,1.25,44.); fx(T,ST_,.30,x*.5); fx(T,TH,.45,x*.5); bells(T+.03,(62+2*j,66+2*j,69+2*j),.28,.05)
            elif j<n-2: m=sum(abs(T-v)<.12 for _,v in PL); v=1/math.sqrt(max(1.,m/2)); E.append((T,"mar",s.home_note(T,57+30*(j-5)/(n-7)),.32*v*(1+.3*min(1,r*3)),x)); E.append((T,"wood",300.+5.*j,.20*v,x)); j<50 and fx(T-.20,whoosh_(.2,700.,1800.,90+j%7),.030,x)
            else: popw(T,7+5*(j-n+2),.5,x); thud(T,.9,60.); [E.append((T+.06*k,"bell",s.home_note(T,(74,78,81,86)[k]),.34,x)) for k in range(4)]
        t=PL[-1][1]; fx(t+.24,YE[1],.34); fx(t+.24,YE[0],.26,.3); thud(t+.25,1.5,42.); fx(t+.25,SUB,.45); fx(t+.3,shimmer_(1.3),.12)
        a=st("earth")[0]; t=W("l5","because",-.05); popw(t,0,.34); t=AT["l6"]-.1; bells(t,(69,74,78,81),.26,.07); t=AT["l7"]-.25; fx(t,whoosh_(.75,300.,1500.,66),.14); popw(t+.28,7,.42,.2); fx(t+.35,squeak_(.14,900.),.06,.2); fx(t+.62,squeak_(.11,1150.),.05,.2)
        # ------------------------------------------------ the end
        a=st("table")[0]; fx(a-.04,whoosh_(.45,300.,1500.,67),.14); [add(a+.15+.09*j,"mar",note(a,60+3*j),.34,(j%3-1)*.5) for j in range(11)]; t=W("m1","Tell us",-.05); bells(t,(74,78),.24,.07); popw(W("m1","yours",-.05),4,.30)
        a,b=st("bye"); t1=W("m3","One",-.02); fx(a-.04,whoosh_(.45,300.,1300.,68),.14); popw(W("m2","inside",-.05),0,.4); fx(t1-.34,slide_(1500.,420.,.32,0.),.06); thud(t1,1.5,42.); fx(t1,ST_,.40); fx(t1,CLI,.10); bells(t1+.03,(69,74,78,81,86),.30,.06); fx(t1+.05,zip_(2),.05); popw(W("m3","One",-.02,1),5,.46); fx(AT["m4"]-.05,OH,.07,-.3); return E
    def home_note(s,t,m):
        a,b=s.home_span(); H=MU.ODH.split(); q=float(np.interp(t-a,*s.places(("hw",),lambda: (lambda w,X: (np.array([w(x) for x in X]),X))(MU.warp(30,b-a,1.9),np.linspace(0,30,601))))); r,c=MU.cho(H[min(7,int(q/4))] if t<b-.03 else "D"); return MU.hz(min((near((r+v)%12,m) for v in c[:3]),key=lambda z:abs(z-m)))
    def home_span(s): PL=s.plan_home(); return PL[0][1]-.02,PL[-1][1]
    def track(s,out): s.fx=[]; s.UI=[]; s.VG={k:g for k,g in json.load(open(HX+"/gain.json")).items()} if os.path.exists(HX+"/gain.json") else {}; return super().track(out)
    def noises(s,n):
        x=np.zeros((n+14*SR_,2),np.float32)
        for t,y,g,p in s.fx:
            i=int(t*SR_); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),len(x)-i)
            if m>0: x[i:i+m,0]+=y[:m]*g*math.sqrt((1-p)/2)*1.414*.62; x[i:i+m,1]+=y[:m]*g*math.sqrt((1+p)/2)*1.414*.62
        return x[:n]
    def tunes(s):
        """(start, events, length, loudness, [(second of the film, share)…])"""
        O=[]; put=lambda a,E,L,g=1.,V=None: L>.15 and O.append((a,[z for z in E if z[0]<L-.02 or z[0]<=0],L,g,V or [(a,1.)])); sh=lambda E,d: [(d+t,*z) for t,*z in E]
        a=st("row")[0]; put(0.,MU.cancan(a),a+.0,1.10); b=st("pick")[0]; put(a,MU.cancan(b-a,soft=True,B=max(4,2*round((b-a)/.36/2))),b-a,.80); c=st("italy")[0]; put(b,MU.vamp("king","D Bm G A7",c-b,.44),c-b,.66)
        IN=dict(italy=lambda T: MU.tarantella(T),texas=lambda T: MU.rose(T,soft=True),greenland=lambda T: MU.plum(T,intro=True),russia=MU.volga,africa=lambda T: MU.savanna(T,soft=True),atlantic=lambda T: MU.sailor(T,soft=True),mars=lambda T: MU.mars(T,soft=True),pacific=lambda T: MU.king(T,soft=True))
        PO_=dict(italy=MU.funiculi,texas=MU.rose,greenland=MU.plum,race=MU.tell,russia=MU.tetra,africa=MU.savanna,atlantic=MU.sailor,mars=MU.mars,pacific=MU.king); VA=dict(italy=("italy","G G D7 G",.42),texas=("texas","D D A7 D",.42),greenland=("plum","Em Am Em B7",.60),race=("race","C C G7 C",.40),russia=("russia","Am E7",.48),moon=("moon","E C#m A B7",.52),atlantic=("atlantic","Em D Em D",.50),mars=None,africa=None,pacific=("king","Bm Bm F# Bm",.46))
        for n in RO21:
            t0,tf,op=span(n); a=st(n)[0]
            if n=="africa": a=AT["g2"]-.05
            if n in IN: put(a+.02,IN[n](t0-a-.02),t0-a-.02,.72 if n!="africa" else .80)
            ch,top=HIT[n]; ins=("choir","mrb") if n=="africa" else ("tpt","str"); H=sh(MU.hit(ch,top,.9 if n!="greenland" else .7,1.1,ins),tf-t0)
            if n=="moon":
                a=st("peel")[0]; q=(tfast()-a)/20.; put(a,MU.moonlight(tfast()-a,q,1),tfast()-a+1.0,.92,[(a,1.),(tfast(),1.),(tfast()+.12,0.)]); L=tf-tfast(); put(tfast(),MU.moonlight(L,L/16.,5,1.15,True)+sh(MU.hit(ch,top,1.,1.1,ins),L),L+1.1,1.30)
            else: L=tf-t0; put(t0,PO_[n](L)+H,L+1.1,1.25,[(t0,.9),(t0+.4,1.),(tf+1.1,1.05)])
            a=tf+1.05; v=VA[n]; E=MU.vamp(v[0],v[1],op-a,v[2]) if v else MU.savanna(op-a,soft=True) if n=="africa" else MU.mars(op-a,soft=True); put(a,E,op-a,.60,[(a,.0),(a+.3,1.),(op-.05,1.),(op,.0)])
        # the map that lies, the biggest country: the detective's trio
        for a,b,k in((st("map")[0],st("greenland")[0],0),(st("who")[0],AT["g2"]-.1,2)): E,_=noir(b-a,.50,k); put(a,E,b-a,.80)
        # the race before it starts: two songs take turns
        t0=span("race")[0]; L=[(st("race")[0],None),(W("e1","Australia",-.1),"m"),(W("e1","the USA",-.1),"y"),(AT["e2"]-.05,"m"),(AT["e3"]-.05,"y"),(t0,None)]
        for (a,k),(b,_) in zip(L,L[1:]): bars=max(1,min(4,int((b-a)/(4*.27)+.35))); E=MU.arr([],8,MU.har("C"),b-a,1.,2,[],lambda i,u: MU.gallop(i,u,.8)) if not k else MU.cut((MU.matilda if k=="m" else MU.yankee)(.27,bars),0.,b-a); put(a,E,b-a+.3 if k else b-a,.95 if k else .55)
        a=W("e5","It's",.9); b=min(span("race")[2],a+4*.27*4+.2); put(a,MU.matilda(.27,4)+MU.yankee(.27,4),b-a,.85)
        a,b=st("fly"); put(a,MU.zara(b-a),b-a+.5,1.35,[(a,1.),(b,1.),(b+.4,0.)])
        a,b=st("bob"); put(a+.02,MU.toccata(b-a),b-a,1.10)
        a,b=st("wait"); K=[(1.0+.62*i,m) for i,m in enumerate((78,78,79,81,81,79,78,76)) if 1.0+.62*i<b-a-.6]; put(a,MU.wonder(b-a,K),b-a,.90)
        h0,h1=s.home_span(); put(b,MU.wonder(h0-b,()),h0-b,.55); e=st("earth")[0]; put(h0,MU.joy_up(h1-h0,1.9,30)+sh(MU.hit("D",74,1.1,1.5),h1-h0),e-h0+.2,1.25,[(h0,.75),(h0+(h1-h0)*.6,1.),(h1,1.12),(e,1.12),(e+.2,0.)])
        t7=AT["l7"]-.30; q=.50; B=int(round((t7-e)/q/4)*4); q=(t7-e)/B; put(e,MU.joy_big(B*q,q,B),B*q+.25,1.15); f=st("table")[0]; put(t7+.3,MU.vamp("king","D A7",f-t7-.3,.40),f-t7-.3,.60)
        g=st("bye")[0]; put(f,MU.cancan(g-f,soft=True,B=min(32,2*round((g-f)/.42/2))),g-f,.85); t1=W("m3","One",-.02); put(g,MU.bells_(t1-g-.05),t1-g,.72); put(t1,MU.hit("D",74,1.,1.3),2.2,1.05); e=s.total; put(e-1.15,[(0.,"stac",(69,.14),.06,-.2),(0.,"bass",(45,.2),.10,0.),(.20,"stac",(74,.5),.07,.2),(.20,"cel",(86,.9),.07,0.),(.20,"bass",(38,.7),.13,0.),(.20,"timp",(38,),.08,0.),(.20,"tri",(),.02,.4)],1.15,1.0); return O
    def bed(s,n):
        X=np.zeros((n,2),np.float32); tk=lambda V,m,i0: np.interp((np.arange(m)+i0)/SR_,[a for a,_ in V],[v for _,v in V]).astype(np.float32)[:,None]
        for a,E,L,g,V in s.tunes():
            y=MU.render(L+1.2,[(E,[(0.,1.)])]); q=np.array([(y[i:i+4800]**2).mean() for i in range(0,max(4800,int(L*SR_)-4799),4800)]); q=q[q>1e-9] if (q>1e-9).any() else q+1e-6; r=math.sqrt(float(np.sort(q)[len(q)//3:].mean())); i=int(round(a*SR_)); y=y[-i:] if i<0 else y; i=max(0,i); m=min(len(y),n-i); m>0 and X.__setitem__(slice(i,i+m),X[i:i+m]+y[:m]*(.072*g/r)*tk(V,m,i))
        f=int(.20*SR_); X[-f:]*=np.linspace(1,0,f,dtype=np.float32)[:,None]; rg=np.random.default_rng(1); air=np.stack([np.tile(bpf(rg.normal(size=12*SR_),90,480),n//(12*SR_)+1)[:n] for _ in(0,1)],1); u=np.arange(n)/SR_; air=(air*(.0085+.0025*np.sin(math.tau*.07*u))[:,None]*np.minimum(1,np.minimum(u/.3,(s.total-u)/.4)).clip(0)[:,None]).astype(np.float32); return np.tanh(X*2.2)/2.2+air+s.noises(n)
    def extra_sound(s): return s.sounds()
