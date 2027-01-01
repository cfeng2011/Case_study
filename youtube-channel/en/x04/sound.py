"""x04, sound: every country that is called plays a note (the bigger, the deeper, always out of the chord of the moment); small noises for the events; music in 2-second bars, because a name falls on every beat"""
import numpy as np,math
import base as F, tune
from saga import Saga
W,E_,Z_,AT,TS=F.W,F.E_,F.Z_,F.AT,F.TS
KEYS=[(0,0),("sA",3),("sP",5),("jm",0),("ch",2),("nl",3),("d0",-2),("kr",0),("d3",2),("d4",3),("es",5),("fr",0),("e1",-2),("e2",2),("mn",3),("gl",0),("ar",-3),("in",0),("au",2),("cn",-2),("f5",-3),("ru",3),("g2",0),("sZ",2),("h5",5)]
at=lambda k: k if isinstance(k,(int,float)) else AT[k] if k in AT else TS[k]
KT=[(at(k),v) for k,v in KEYS]
def key(t): return [v for a,v in KT if a<=t+.01][-1]
def note(t,m):
    """the tone of the chord playing at t that is closest to the (midi) height m"""
    C=[q+key(t)+12*o for q in tune.CH[int(t/2.)%4][:5] for o in(-2,-1,0,1,2,3)]; q=min(C,key=lambda z:abs(z-m)); return 440*2**((q-69)/12)
class Sound:
    def sounds(s):
        E=[]; add=lambda *v: E.append(v)
        for q in s.p.I:
            if q.kind=="tower" or q.wake>1e8 or q.wake<TS["sA"]: continue
            u=(math.log(q.d)-math.log(.37))/(math.log(3475)-math.log(.37)); m=91-41*u; f=note(q.wake,m); add(q.wake+.01,"mar",f,.62,0.); q.kind=="moon" and add(q.wake+.03,"bell",note(q.wake,m+12),.20,.2); add(q.wake+.40,"thud",150-80*u,.10+.16*u,0.)
        t=W("q2","Lift",.05); [add(t+.05*i,"soft",note(t,64+2*i),.35,-.3+.05*i) for i in range(12)]; t=W("q2","roll",-.15); [add(t+.11*i,"mar",note(t,60+2.5*i),.34,0.) for i in range(9)]; t=W("q3","Bonjour"); [add(t+d,"bell",note(t,m),.30,0.) for d,m in((0,79),(.09,84))]
        t=AT["q4"]; [add(t+.05+.9*((i*73)%195)/195,"mar",note(t,72+(i*7)%24),.17,(i%20)/10-1) for i in range(0,195,4)]; w0,w1=W("q4","from"),E_("q4","biggest"); [add(w0+(w1-w0)*i/39,"mar",note(w0,88-34*i/39),.30,-.8+1.6*((i*5)%20)/20) for i in range(40)]
        for p in("Pluto","Australia","the United","Russia"): t=W("q5",p,-.05); add(t,"mar",note(t,72),.5,0.)
        def ticks(a,d): [add(a+d*i/3,"tick",1500.,.5,0.) for i in range(3)]
        ticks(Z_("q5")+.08,1.45); ticks(Z_("d4")+.05,1.15); ticks(Z_("g2")+.05,1.45); ticks(Z_("h2")+.05,1.5)
        def twin(t): [add(t+d,"bell",note(t,m),.26,p) for d,m,p in((0,76,-.4),(.14,83,.4))]
        [twin(x) for x in(W("b2","Both"),W("hr","Two"),W("kr","As far"),W("np","As planets"),W("ph","Almost"),W("jp","By"),W("e1","as big"),W("ar","They"),W("au","Titania",.35),W("ru","Just"))]
        t=W("mt","asteroid",.25); add(t,"thud",52.,.95,.2); add(t+.02,"clack",300.,.35,.2); [add(W("ch","only four",.16*i+.15),"clack",900+80*i,.34,0.) for i in range(4)]; [add(W("ch","sixteen",.055*i),"tick",1100+30*i,.20,0.) for i in range(16)]; [add(W("mn","everybody",.022*i*3),"tick",1300+18*i,.16,0.) for i in range(20)]; [add(W("c3","four times",.12*i),"mar",note(AT["c3"],72+3*i),.42,0.) for i in range(4)]
        t=W("id","finally",-.1); [add(t+.03*i,"wood",700+20*i,.20,0.) for i in range(12)]; add(t+.42,"thud",80.,.55,0.); rg=np.random.default_rng(1); [add(float(x),"soft",float(f),.16,0.) for x,f in zip(rg.uniform(W("cn","without"),W("cn","without")+1.7,46),rg.uniform(500,1400,46))]; [add(float(x),"soft",float(f),.10,0.) for x,f in zip(rg.uniform(W("e2","sprays"),Z_("e2"),60),rg.uniform(900,2400,60))]; [add(float(x),"soft",float(f),.15,float(p)) for x,f,p in zip(rg.uniform(W("h4","water"),AT["h5"]-.3,110),rg.uniform(380,1500,110),rg.uniform(-.8,.8,110))]
        t=AT["ru"]+.62; add(t,"thud",44.,1.,0.); [add(AT["g3"]+.12+.045*i,"clack",700+22*i,.24,-.5+i/20) for i in range(20)]; t=W("g1","your gut"); [add(t+.10*i,"bell",note(t,76+4*i),.34,0.) for i in range(4)]
        for _,d,a,_,_,_ in s.ga()[::3]: add(a+.95,"clack",500+900*math.exp(-d/300),.22,0.)
        t=W("h3","Mars"); [add(t+.1*i,"bell",note(t,76+4*i),.34,0.) for i in range(4)]; t=W("h5","Hello"); [add(t+.09*i,"bell",note(t,72+3.5*i),.32,0.) for i in range(6)]; return E
    def ga(s):
        if not hasattr(s,"_ga"):
            import skia,look; q=look.surf(64,36); s.finale(q.getCanvas(),TS["sZ"])
        return s._ga
    def track(s,out): s.UI=[(x,"whoosh") for x in(AT["q2"]-.45,W("q2","roll",-.1),W("q5","Pluto",-.5),TS["sA"]-.25,W("kn","We need"),W("mt","asteroid",-.3),W("cl","Rolled"),W("gl","As a planet"),W("h3","Mars",-.4),W("h4","water",.1),AT["h6"]-.3)]+[(x,"pop") for x in(W("ls","completely"),W("ch","sixteen"),W("d3","sponge"),W("mn","everybody"),W("gl","maps"),W("fr","Bonjour"),W("e1","Please"),W("g2","four hundred"),W("q5","Guess"))]+[(x,"ding") for x in(AT["jp"]+.05,AT["ru"]+.7)]; return super().track(out)
    def bed(s,n):
        b=lambda *v: sorted((at(k)+.01,q) for k,q in v); f5=AT["f5"]; ru=AT["ru"]+.62; h1=TS["sZ"]; h3=W("h3","Mars"); h5=W("h5","Hello")
        kick=b((0,.55),("q2",.0),("q4",.8),("q5",.35),(Z_("q5"),0.),("sA",.5),(W("kn","We need"),.2),("sP",.85),(W("b2","This is"),.5),("sg" if "sg" in AT else "b4",.9),("jm",.55),("ls",.55),("ch",.5),("nl",.6),("hr",.9),("d0",.5),("kr",.6),("np",.35),("d3",.5),("ph",.9),("d4",.2),(Z_("d4"),0.),("jp",.95),("es",.5),("fr",.9),("e1",.5),("cl",.5),("e2",.5),("mn",.6),("gl",.5),("ar",.5),("in",.8),("f2",.95),("cn",.6),("f5",.0),(ru-.05,0.),(ru,1.),("g2",.35),(Z_("g2"),0.),("g3",.7),("g4",.3),(h1,.6),("h2",.25),(Z_("h2"),0.),(h3,.9),("h4",.3),(h5,1.),("h6",.7)); hat=[(a,q*.14) for a,q in kick]; lively=[(a,.35 if q>.75 else .0) for a,q in kick]
        L=dict(pluck=b((0,1.),("q2",.6),("q4",1.),("q5",.5),("sA",.9),("sP",.9),("f5",.3),(ru,1.),("g2",.5),("g3",.9),("h2",.5),(h3,1.),("h4",.5),(h5,1.)),bass=b((0,.8),("q2",.4),("q4",.9),("q5",.5),("sA",.7),("sP",.9),("f5",.3),(ru,1.),("g2",.6),("g3",.9),("h2",.5),(h3,1.),("h4",.5),(h5,1.)),pad=b((0,.5),("q2",.8),("q4",.5),("q5",.8),("sA",.5),(W("kn","We need"),1.),("sP",.6),("f5",1.2),(ru,.7),("g4",1.),("h2",.9),("h4",1.3),(h5,.7)),kick=kick,hat=hat,fast=lively,drone=b((0,0.),("f5",.7),(ru-.1,.9),(ru,.0)),rise=[(TS["sA"]-2.2,TS["sA"]-.2,.45),(W("kn","We need")-.2,W("kn","We need")+1.9,.5),(f5+.5,ru,.9),(h1-1.,AT["h2"],.6),(W("h4","water"),h5,.9)])
        for k in("kick","hat","fast"):      # steps, no slow fades
            z=sorted(L[k]); L[k]=[p for i,(a,q) in enumerate(z) for p in ([(a-.001,z[i-1][1])] if i else [])+[(a,q)]]
        x=tune.tune(s.total,2.,L,[(AT["q1"]-.45,.5),(W("kn","We need")+1.9,.8),(ru,1.2),(h3,.9),(h5,1.1)],key=key)[:n]; x=np.pad(x,((0,n-len(x)),(0,0))); g=.050/max(1e-6,float(np.sqrt((x**2).mean()))); return np.tanh(x*g*2.6)/2.6
