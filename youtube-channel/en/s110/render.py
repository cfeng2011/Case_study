"""Ball, disk, ring: who is first at the bottom of the ramp?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
from race import *
class S110(Real):
    SUBT="last"; SUBD=.75; HOLD={"a":1.5,"w":.55,"x":2.35}
    BEATS=dict(ball_=("q","A ball"),disk_=("q","a disk"),ring_=("q","and a ring"),which=("q","Which one"),ready=("a","Ready"),set_=("a","set"),gate=("a","go!"),lead=("a","The ball"),close_=("a","The disk"),last=("a","last"),why=("w","Why"),outs=("w","on the outside"),hard=("w","the hardest"),size_=("x","And size"),even=("x","Even"))
    def runs(s): g=s.gate; a0=start_gravity(s.last+.22-g,"ring"); return {k:Run(k,.62,g,a0) for k in("ball","disk","ring")},{k:Run(c,r,s.even+.05,a0) for k,c,r in(("marble","ball",.17),("giant","ring",1.18))}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; r1,r2=s.runs(); sw=s.size_-.3
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["Ball, disk, or ring:","which one is *fastest?*"],185,104,a); s.timer(c,t,372)
        for k,b in(("ready",s.ready),("set",s.set_),("go!",s.gate)): n={"ready":s.set_,"set":s.gate,"go!":s.gate+.8}[k]; g=pop(t,b,.2)*(1-sm(t,n-.06,.08)); s.title(c,["*"+k.capitalize()+"*"],235,170,min(1,g),max(.01,g))
        for i,k in enumerate(("ball","disk","ring")):
            x,y=A(k+"t"); g=pop(t,(s.ball_,s.disk_,s.ring_)[i]+.1,.25)*(1-sm(t,s.gate-.1,.15)); s.tagp(c,k,x,y-22,46,"#FFFFFF",g)
            g=pop(t,r1[k].tf,.25)*(1-sm(t,sw-.05,.12)); s.tagp(c,("1st","2nd","3rd")[i],x,y-26,54,YEL if i==0 else "#FFFFFF",g)
        g=pop(t,r1["ball"].tf+.05,.3)*(1-sm(t,s.why-.1,.2)); s.title(c,["The *ball* wins!"],205,128,min(1,g),max(.01,g))
        g=pop(t,s.outs,.3)*(1-sm(t,sw-.1,.15)); s.title(c,["Weight on the *outside*","is hard to spin"],185,104,min(1,g),max(.01,g))
        x,y=A("ring"); a=e(t,s.outs+.1,.25)*(1-sm(t,sw-.1,.12)); s.arrow(c,x+190,y-205,x+92,y-112,YEL,a,20)
        g=pop(t,s.size_,.3)*(1-sm(t,r2["marble"].tf-.05,.12)); s.title(c,["*Size* doesn't matter!"],205,112,min(1,g),max(.01,g))
        for k,n in(("marble","marble"),("giant","giant ring")): x,y=A(k+"t"); g=pop(t,s.size_+.35,.25)*(1-sm(t,s.even+.5,.15)); s.tagp(c,n,x-(60 if k=="marble" else 0),y-24,44,"#FFFFFF",g)
        g=pop(t,r2["marble"].tf,.3); s.title(c,["The *marble* wins!"],205,122,min(1,g),max(.01,g)); x,y=A("marblet"); s.tagp(c,"1st",x,y-26,54,YEL,g)
    def sounds(s):
        r1,r2=s.runs(); o=[(b+(.13 if i else -.0),"wood",200.+60*i,.55,-.3+.1*i) for i,b in enumerate((s.ball_,s.disk_,s.ring_))]+[(s.ready,"mar",note(4),.45,0.),(s.set_,"mar",note(4),.45,0.),(s.gate,"mar",note(11),.5,0.),(s.gate,"clack",900.,.4,-.3)]
        for R,g in((r1,s.gate),(r2,s.even+.05)):
            for i,(k,r) in enumerate(R.items()):
                o+=[(r.tc,"thud",110.+30*i,.5 if k!="marble" else .2,.4),(r.tf,"bell" if i==0 else "mar",note(13-3*i),.34-.06*i,.3)]; d=0
                while True:      # the rolling: soft ticks that come faster and faster
                    d+=.62
                    if d>SR: break
                    u=math.sqrt(2*d/r.a); o.append((g+u,"tick",(420.,560.,700.)[i%3],.07+.05*d/SR,-.3+.6*d/SR))
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.size_-.25,"whoosh"),(s.why-.1,"whoosh")]
if __name__=="__main__": S110(D).cli()
