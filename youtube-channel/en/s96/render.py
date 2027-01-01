"""A drill that makes square holes."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S96(Real):
    SUBT="bit"
    CUT=(("corners","end"),)
    BEATS=dict(circ=("q","Drills turn"),square=("q","So can a"),yes=("a","Yes!"),bit=("a","With this"),round_=("w","It's a rounded"),wid=("w","always exactly"),touch=("w","it touches"),fits=("w","And the cube"),corners=("x","Only the"),loop=("x","the middle of"),three=("x","three times"))
    HOLD={"a":1.3,"w":1.7,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.yes-.1,.2)); s.title(c,["Can a drill make","a *square* hole?"],185,112,a); s.timer(c,t,372)
        g=pop(t,s.yes+.02,.3)*(1-sm(t,s.round_-.1,.2)); s.title(c,["*Yes!* With *3 sides*"],205,112,min(1,g),max(.01,g))
        a=e(t,s.round_,.25)*(1-sm(t,s.touch-.1,.2)); s.title(c,["A rounded triangle"]+(["*as wide as the square*"] if t>s.wid else []),185,96,a)
        a=e(t,s.touch,.25)*(1-sm(t,s.fits-.25,.2)); s.title(c,["It touches *all 4 sides*","*at once*"],185,100,a)
        g=pop(t,s.fits+.35,.35)*(1-sm(t,s.corners-.1,.2)); s.title(c,["*It fits!*"],205,150,min(1,g),max(.01,g))
        a=e(t,s.corners,.25)*(1-sm(t,s.loop-.1,.2)); s.title(c,["Only the *corners*","stay a bit round"],185,100,a)
        a=e(t,s.loop,.25); s.title(c,["The middle runs in a loop:","*3 times per turn*"],185,88,a)
    def sounds(s):
        o=[(.16+.032*i,"clack",300.+50*(i%3)+2*i,.16+.05*(i%2),-.3) for i in range(46)]+[(s.square+.50,"thud",105.,.75,-.3),(s.square+.52,"wood",170.,.6,-.3),(s.square+.84,"wood",150.,.4,-.3)]; b=s.bit+.55; n=int((s.fits-1.15-b)/.085)
        o+=[(b+.085*i,"clack",250.+40*(i%3)+1.5*i,.13+.04*(i%2),.3) for i in range(n)]+[(s.touch+.05+.10*i,"mar",note(6+2*i),.32,-.3+.2*i) for i in range(4)]+[(s.fits+.40,"thud",78.,1.,.3),(s.fits+.42,"wood",120.,.8,.3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.bit-.2,"whoosh"),(s.fits-.45,"whoosh"),(s.fits+.42,"ding")]
if __name__=="__main__": S96(D).cli()
