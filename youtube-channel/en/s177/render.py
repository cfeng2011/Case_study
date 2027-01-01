"""A sprinkler that sucks water in: which way does it spin? (Mach 1883, Feynman about 1940, solved in 2024)"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
PNK="#FF6FA0"
class S177(Real):
    SUBT="ans"; SUBD=1.5; HOLD={"a":1.7,"w":.8,"x":1.5}
    BEATS=dict(spin_=("q","and spins"),tank=("q","Now put"),suck=("q","and suck"),which=("q","Which way"),same=("q","The same"),other=("q","The other"),none_=("q","Or not"),ans=("a","The other way"),slow=("a","But fifty"),inside=("w","Look inside"),miss=("w","just miss"),pushes=("w","And that pushes"),years=("x","It took"))
    def inner(s,c,t,t0,t1):
        """what is written into the view from above"""
        A=s.an; g=pop(t,t0+.5,.3)*(1-sm(t,s.b.get("dont",s.miss)-.1,.2)); x,y=A("jr"); s.tagp(c,"jet 1",x,y,50,"#FFC21F",g); x,y=A("jl"); s.tagp(c,"jet 2",x,y,50,"#39DDFF",g)
    def speed(s,c,t,a,b): x,y=s.an("no"); s.tagp(c,"10× speed",x,y+40,48,"#FFFFFF",pop(t,a,.25)*(1-sm(t,b,.1)))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Water shoots *out:*","it spins *this way*"],185,104,-1,s.tank-.1); T(["Now *suck* the water *in*"],205,100,s.tank+.1,s.which-.1); T(["Which way does it *spin?*"],205,96,s.which,s.go-.1); s.timer(c,t,330)
        for k,w,b,col in(("aS","same way?",s.same,YEL),("aO","other way?",s.other,PNK),("no","not at all?",s.none_,"#FFFFFF")): x,y=A(k); x=min(max(x,190),890); g=pop(t,b,.25)*(1-sm(t,s.go-.05,.15)); s.tagp(c,w,x,y+(70 if k!="no" else 0),50,col,g)
        T(["*The other way!*"],205,128,s.ans,s.slow-.08,1); T(["*50 times* slower"],205,124,s.slow,s.inside-.12,1); s.speed(c,t,s.slow+1.45,s.inside-.1); s.speed(c,t,s.years,s.total+1)
        T(["*Look inside*"],205,130,s.inside,s.miss-.1,1); T(["They *miss* each other"],205,104,s.miss,s.pushes-.1); T(["...and *push* it around!"],205,104,s.pushes,s.years-.12); T(["*140 years*","to find that out!"],185,116,s.years,s.total+1)
        s.inner(c,t,s.inside,s.years)
    def water_sounds(s,a,b,v=.16):
        """soft ticks like drops"""
        r=np.random.default_rng(3); return [(float(u),"tick",float(r.uniform(900,2600)),v*float(r.uniform(.3,1.)),float(r.uniform(-.7,.7))) for u in np.sort(r.uniform(a,b,int((b-a)*26)))]
    def sounds(s):
        o=s.water_sounds(.05,s.tank-.1)+[(s.tank+.42,"thud",82.,.9,0.),(s.tank+.44,"clack",420.,.4,-.3),(s.tank+.62,"thud",120.,.3,.2)]+[(s.tank+.6+.07*i,"mar",note(3+i),.16,-.4+.06*i) for i in range(13)]
        o+=[(s.suck+.25*i,"wood",150.+12*(i%3),.22,.4) for i in range(int(max(1,(s.inside-s.suck)/.25)))]+[(s.same,"mar",note(9),.36,.4),(s.other,"mar",note(6),.36,-.4),(s.none_,"mar",note(7),.36,0.)]
        o+=[(s.ans+.05+.11*i,"mar",note(12-i),.26,.3-.08*i) for i in range(6)]+[(s.miss+.05*i,"mar",note(8+i),.20,-.4) for i in range(6)]+[(s.miss+.32+.05*i,"mar",note(8+i),.20,.4) for i in range(6)]+[(s.pushes,"soft",note(2),.6,0.)]+[(s.years+.1,"bell",note(9),.35,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[] if "bang" in s.b else [(s.tank-.05,"whoosh"),(s.ans,"ding"),(s.inside-.1,"whoosh"),(s.years-.1,"whoosh")]
if __name__=="__main__": S177(D).cli()
