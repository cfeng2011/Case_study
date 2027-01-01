"""x05, sound: every country that is called plays a note (the bigger, the deeper, always out of the chord of the moment); a falling scrabble when the air goes out, a rising run when it swells; music in 2-second bars"""
import numpy as np,math
import base as F, tune
W,E_,Z_,AT,TS=F.W,F.E_,F.Z_,F.AT,F.TS
KEYS=[(0,0),("sA",3),("sP",5),("is",0),("sr",2),("gw",3),("mn",-2),("sg",0),("by",2),("nl",3),("kz",5),("au",0),("ca",-2),("es",2),("fr",3),("jp",0),("ru",-3),("bd",0),("m1",2),("us",3),("c1",-3),("cn",-2),("in",3),("sZ",2),("z1",0),("z5",5)]
at=lambda k: k if isinstance(k,(int,float)) else AT[k] if k in AT else TS[k]
KT=[(at(k),v) for k,v in KEYS]
def key(t): return [v for a,v in KT if a<=t+.01][-1]
def note(t,m):
    C=[q+key(t)+12*o for q in tune.CH[int(t/2.)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v); rg=np.random.default_rng(4)
        def leak(t,d,g=.20,f0=1700,f1=300):      # the air goes out
            n=max(5,int(d*26)); [add(t+d*i/n,"soft",f0*(f1/f0)**(i/n)*rg.uniform(.92,1.08),g*(1-.5*i/n),0.) for i in range(n)]
        def swell(t,d,m0,m1,g=.24): n=max(4,int(d*13)); [add(t+d*i/n,"mar",note(t,m0+(m1-m0)*i/(n-1)),g*(.6+.4*i/n),0.) for i in range(n)]
        for q in s.p.I:
            if q.wake>1e8: continue
            u=(math.log(q.d)-math.log(2))/(math.log(2760)-math.log(2)); m=91-41*u; f=note(q.wake,m); add(q.wake+.01,"mar",f,.58,0.); q.kind=="moon" and add(q.wake+.03,"bell",note(q.wake,m+12),.20,.2); add(q.wake,"thud",150-80*u,.14+.20*u,0.)
            if q.kind!="flag": continue
            a,d=s.when(q); r=q.d/q.old; big=q.k in s.WHEN
            if r<.87: leak(a,d*(1. if big else .8),.24 if big else .11)
            elif r>1.15: swell(a,d,62,62+min(24,9*math.log(r)+6),.28 if big else .10)
        # opening
        t=W("q2","But India",.25); [add(t+1.9*i/35,"tick",900+28*i,.24,.35) for i in range(35)]; m0=Z_("q3")+.12; leak(m0,.95,.34,2000,220); swell(m0,.95,48,80,.30); add(0.01,"thud",70.,.6,-.3); add(W("q1","And this"),"thud",84.,.6,.3); a=AT["q5"]-.05; [add(a+.5*((i*73)%195)/195,"mar",note(a,72+(i*7)%24),.15,(i%20)/10-1) for i in range(0,195,4)]; t=W("q5","one hundred",.1); [add(t+.06*i,"wood",500+30*(i%7),.15,(i%9)/5-.9) for i in range(30)]
        for p in("In third","in ninth","twenty-fifth"): t=W("q6",p,-.05); add(t,"mar",note(t,72),.5,0.)
        def ticks(a,d): [add(a+d*i/3,"tick",1500.,.5,0.) for i in range(3)]
        ticks(Z_("q6")+.08,1.5); ticks(Z_("z2")+.05,1.5)
        t=W("a1","and share",.05); [add(t+1.25*i/40,"mar",note(t,74+(i*5)%19),.18,(i%7)/3.5-1) for i in range(40)]; [add(W("a1",p),"mar",note(W("a1",p),76+3*i),.45,0.) for i,p in enumerate(("for you","for your","for every"))]
        for a,k,ph in(("phobos","ag","Phobos"),("janus","s2","Janus"),("ch","by","The same"),("enceladus","es","Enceladus"),("tethys","br","Tethys"),("dione","ng","Dione"),("ariel","pk","Ariel"),("charon","id","Charon"),("triton","cn","Triton")): t=W(k,ph,.45); [add(t+d,"bell",note(t,m),.26,p) for d,m,p in((0,76,-.4),(.14,83,.4))]
        for i,p in enumerate(("Denmark","Finland","Norway","New Zealand")): t=W("sg",p,-.05); add(t,"mar",note(t,70+4*i),.42,.3)
        t=W("j1","traffic"); [add(t+.24*i,"wood",(880,660)[i%2],.34,0.) for i in range(6)]; t=W("gw","Before"); add(t,"bell",note(t,76),.3,-.3); t=W("gw","After"); add(t,"bell",note(t,76),.3,.3); t=W("gw","No"); add(t,"wood",300.,.4,0.)
        for p,k in(("nobody","mc"),("Nobody","mn"),("It's","ba"),("wins","fr"),("top","jp"),("ninth","r2")): t=W(k,p); [add(t+.10*i,"bell",note(t,74+4*i),.30,0.) for i in range(4)]
        for k,g in(("mn",.9),("is",.7),("kz",.7),("au",.9),("ca",.9),("ru",1.),("in",.5),("cn",.5)): add(s.N[k].wake,"thud",46.,g,0.)
        t=W("m1","everybody"); [add(t+.12*i,"bell",note(t,79+(i*5)%12),.18,(i%3)-1) for i in range(12)]; t=AT["m2"]; [add(W("m2","After",.02+.011*i),"tick",1100+9*i,.13,0.) for i in range(34)]
        # ending
        t0=TS["sZ"]; [add(t0+.05+.9*((i*37)%60)/60+.38,"wood",380+14*((i*11)%40),.13,.5) for i in range(60)]; [add(t0+.1+.9*((i*37)%7)/7+.38,"thud",150-10*i,.36,-.5) for i in range(7)]; t=W("m3","have more",-.1); add(t+.5,"thud",50.,1.,-.4); leak(t,.5,.16,500,160)
        t=W("z1","What if all",.05); [add(t+.9*i/50,"mar",note(t,72+(i*7)%22),.17,(i%9)/4.5-1) for i in range(50)]; [add(W("z2",p,-.03),"mar",note(AT["z2"],70+2*i),.5,0.) for i,p in enumerate(("As wide as Europe","as wide as France","as wide as London"))]; t=AT["z3"]; [add(t+.1*i,"bell",note(t,76+4*i),.34,0.) for i in range(4)]; [add(AT["z4"]+.9*i,"tick",700.,.2,0.) for i in range(4)]; a=AT["z5"]+.45; leak(a+.1,1.6,.16,1500,260); swell(a+.1,1.6,55,84,.20); return E
    def track(s,out):
        s.UI=[(x,"whoosh") for x in(AT["q5"]-.3,AT["q6"]-.1,W("a1","That makes",-.1),W("a1","for your",-.15),W("sg","Bigger",-.1),W("c1","Two"),AT["m2"]-.1,AT["z1"]-.05,AT["z2"]-.1,AT["z3"]-.05,AT["z5"]-.3)]+[(x,"pop") for x in(W("q2","three times"),W("q2","thirty-five"),W("q3","Is that"),E_("q4","Canada")+.15,W("q6","Guess"),W("a2","Please"),W("fr","A very"),W("z1","One more"),W("z5","Tell"))]+[(x,"ding") for x in(W("q3","exactly",-.1),W("r2","ninth"),AT["z3"])]; return super().track(out)
    def bed(s,n):
        b=lambda *v: sorted((at(k)+.01,q) for k,q in v); m0=Z_("q3")+.12; ru=s.N["ru"].wake; iw=s.N["in"].wake; h1=TS["sZ"]
        kick=b((0,.6),("q2",.35),("q3",0.),(m0,0.),("q5",.9),("q6",.35),(Z_("q6"),0.),("sA",.5),("sP",.85),("gw",.4),("uy",.9),("mn",.5),("er",.95),("sg",.5),("sv",.9),("j1",.95),("nl",.5),("ec",.9),("kz",.5),("td",.95),("au",.5),("ne",.95),("ca",.45),("af",.9),("es",.5),("ug",.95),("fr",.55),("tz",.95),("jp",.5),("mx",.9),("ru",0.),(ru,.9),("r2",.7),("bd",.5),("m1",.3),("br",.8),("us",.6),("c1",0.),("cn",.5),(iw,1.),("m2",.3),("sZ",.6),("z1",.3),("z2",.25),(Z_("z2"),0.),("z3",.9),("z4",.7),("z5",1.)); hat=[(a,q*.14) for a,q in kick]; lively=[(a,.35 if q>.75 else .0) for a,q in kick]
        L=dict(pluck=b((0,1.),("q2",.7),("q3",.3),(m0,.8),("q5",1.),("q6",.5),("sA",.9),("sP",.9),("ru",.3),(ru,1.),("m1",.6),("us",.9),("c1",.3),(iw,1.),("m2",.5),("z1",.6),("z2",.5),("z3",1.),("z5",1.)),bass=b((0,.8),("q3",.3),(m0,.7),("q5",.9),("q6",.5),("sA",.7),("sP",.9),("ru",.3),(ru,1.),("c1",.3),(iw,1.),("m2",.6),("z2",.5),("z3",1.)),pad=b((0,.5),("q3",.9),("q5",.5),("q6",.8),("sA",1.),("sP",.6),("m1",1.1),("br",.8),("c1",1.2),(iw,.7),("m2",1.),("z1",1.),("z3",.7)),kick=kick,hat=hat,fast=lively,drone=b((0,0.),("ru",.5),(ru-.1,.6),(ru,.0),("c1",.7),(iw-.1,.9),(iw,0.)),rise=[(AT["q3"],m0,.5),(TS["sA"]-2.,TS["sA"]-.1,.45),(TS["sP"]-1.8,TS["sP"]-.1,.5),(AT["ru"]-.8,ru,.5),(AT["c1"],iw,.8),(h1-1.2,h1,.5),(AT["z2"],AT["z3"]-.1,.6)])
        for k in("kick","hat","fast"): z=sorted(L[k]); L[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,2.,L,[(AT["q1"]-.45,.5),(m0+.9,.8),(TS["sP"],.8),(ru,1.),(iw,1.2),(AT["z3"],1.),(AT["z5"],1.)],key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.050/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6
