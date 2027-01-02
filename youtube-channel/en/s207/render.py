"""One straight, tilted cut through a donut: two perfect circles that cross."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S207(Real):
    LAND=((.30,105.,.6),)
    BEATS=dict(straight=("q","straight down"),twoc=("q","two circles"),but=("q","But what"),tilt=("q","tilt the"),like=("q","like this"),again=("a","Two circles"),cross=("a","they cross"),perfect=("w","perfect"),trick=("w","The trick"),touch=("w","touch the"),both=("w","both sides"),so=("x","So on"),four=("x","four perfect"),every=("x","every single"))
    HOLD={"a":.75,"w":.75,"x":1.9}; SUBT="cross"; SUBD=.55
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.but-.1,.2)); s.title(c,["Cut it straight:","*2 circles*"],200,108,a,1+.05*pop(t,s.twoc,.3))
        a=e(t,s.but,.25)*(1-sm(t,s.again-.1,.2)); s.title(c,["Tilt the knife:","*what do you see?*"],200,104,a,1+.05*pop(t,s.tilt,.3)); s.timer(c,t,372)
        g=pop(t,s.again,.35)*(1-sm(t,s.cross-.08,.15)); s.title(c,["*2 circles* again!"],250,112,min(1,g),max(.01,g))
        g=pop(t,s.cross,.35)*(1-sm(t,s.perfect-.25,.2)); s.title(c,["But they *cross!*"],250,118,min(1,g),max(.01,g))
        g=pop(t,s.perfect-.05,.35)*(1-sm(t,s.trick-.1,.2)); s.title(c,["Two *perfect* circles"],250,98,min(1,g),max(.01,g))
        g=e(t,s.trick,.25)*(1-sm(t,s.so-.2,.2)); s.title(c,["The knife touches","*both sides* of the hole"],200,92,g)
        g=e(t,s.so,.25); s.title(c,["*4 perfect circles*","through every point"],200,98,g)
    def sounds(s):
        o=[(s.straight+.10,"clack",1300.,.5,0),(s.straight+.16,"wood",170.,.6,0)]+[(s.twoc-.10+.1*i,"bell",note(6+2*i),.26,(-.4,.4)[i%2]) for i in range(2)]+[(s.go-.10,"clack",1200.,.5,0),(s.go+.06,"wood",160.,.6,0)]
        o+=[(s.again+.10+.45*j+.09*i,"mar",note(4+i+2*j),.30,(-.3,.3)[j]) for j in range(2) for i in range(6)]+[(s.cross+.10+.12*i,"bell",note(8+2*i),.3,0) for i in range(2)]
        o+=[(s.perfect+.18*i,"soft",note(4+i%5),.26,0) for i in range(8)]+[(s.trick+.25,"wood",180.,.55,0),(s.touch+.05,"bell",note(6),.32,-.4),(s.both+.05,"bell",note(9),.32,.4)]
        o+=[(s.four-.15+.26*i+.07*j,"mar",note(3+2*i+j),.28,-.3+.2*i) for i in range(4) for j in range(3)]+[(s.every+.1*i,"bell",note(7+2*i),.26,0) for i in range(4)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.straight+.25,"whoosh"),(s.but-.15,"whoosh"),(s.tilt-.3,"whoosh"),(s.go+.2,"whoosh"),(s.cross,"ding"),(s.trick-.2,"whoosh"),(s.so-.15,"whoosh")]
if __name__=="__main__": S207(D).cli()
