"""5 cats catch 5 mice in 5 minutes. 100 cats and 100 mice: 5 minutes, too."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
assert 5*5/5==5 and 100*5/100==5 and 100*5/100==5      # cat-minutes per mouse; minutes for 100 cats; cats for 100 mice in 100 minutes
class S191(Real):
    SUBT="justf"; SUBD=.55; BY=462; FY=0; HOLD={"a":1.1,"w":.9,"x":1.5}
    BEATS=dict(fmice=("q","five mice"),minutes=("q","minutes"),how=("q","How long"),hcats=("q","a hundred cats"),hmice=("q","a hundred mice"),notb=("a","Not a"),justf=("a","Just five"),one=("w","One cat"),mouse=("w","one mouse"),withh=("w","And with"),times=("w","a hundred times"),once=("w","once"),so=("x","So how"),hmin=("x","a hundred minutes"),tell=("x","Tell me"))
    def clock(s,c,t,a,b,z,y,n=5,p=.3):
        """minutes run from 0 to n between a and b"""
        if t<a-p or t>z: return
        u=min(1,max(0,(t-a)/(b-a))); m=int(u*n*60+1e-6); g=pop(t,a-p,.25)*(1-sm(t,z-.15,.15)); s.tagp(c,f"{m//60}:{m%60:02d}",540,y,92,"#35D07F" if u>=1 else "#FFFFFF",g*(1+.18*math.sin(min(1,max(0,(t-b)/.25))*math.pi)))
    def draw(s,c,t):
        s.shade(c,0,430,.66); s.shade(c,1920,1330,.55); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["5 cats catch 5 mice","in *5 minutes*"],185,104,-1,s.how-.12); T(["100 cats, 100 mice:","*how many minutes?*"],185,104,s.how,s.go-.05); s.timer(c,t,372)
        T(["Not 100 minutes ..."],190,104,s.notb-.05,s.justf-.13); T(["*Just 5!*"],190,146,s.justf,s.one-.42,1)
        T(["1 cat, 1 mouse:","*5 minutes*"],185,112,s.one-.1,s.withh-.15); T(["*100 times* at once"],190,104,s.withh+.1,s.so-.4); T(["100 mice in *100 minutes:*","how many *cats?*"],185,88,s.so-.1,s.total+1)
        s.clock(c,t,.30,s.minutes+.30,s.how-.05,505); s.clock(c,t,s.go+.10,s.justf+.10,s.one-.3,340,p=.02); s.clock(c,t,s.one+.1,s.mouse+.25,s.withh-.1,606); s.clock(c,t,s.withh+.9,s.once+.10,s.so-.35,340)
        if t>s.hmin-.6: s.clock(c,t,s.hmin-.3,s.hmin+.8,s.total+2,430,100)
    def sounds(s):
        o=[]; tc=(s.minutes+.30,s.justf+.10,s.mouse+.25,s.once+.10); st=(.30,s.go+.10,s.one+.1,s.withh+.9)
        for a,b in zip(st,tc): n=max(4,int((b-a)/.13)); o+=[(a+(b-a)*i/n,"tick",1500. if i%2 else 1250.,.28,0.) for i in range(n)]
        for k,b in enumerate(tc): o+=[(b-.16,"soft",520.,.3,0.),(b,"clack",700.,.7,-.2),(b+.02,"thud",190.,.45,.2),(b+.06,"mar",note(9),.45,0.),(b+.16,"mar",note(11),.40,.1)]+([(b+.02*j,"clack",600.+40*(j%5),.16,-.6+.15*(j%9)) for j in range(9)] if k in(1,3) else [])
        return o+[(s.how+.1+.035*j,"bell",note(2+j%8),.10,-.6+.15*(j%9)) for j in range(28)]+[(s.so+.1+.03*j,"soft",900.-20*j,.12,-.6+.15*(j%9)) for j in range(16)]+[(s.tell,"bell",note(9),.35,0.),(s.tell+.12,"bell",note(12),.3,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.how-.05,"whoosh"),(s.justf,"ding"),(s.one-.28,"whoosh"),(s.withh-.1,"whoosh"),(s.so-.2,"whoosh")]
if __name__=="__main__": S191(D).cli()
