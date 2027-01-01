"""A cake with a piece missing: one straight cut through both middles is fair."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S92(Real):
    SUBT="both"
    CUT=(("wher","end"),)
    BEATS=dict(some=("q","Somebody"),took=("q","took a piece"),can=("q","Can you split"),cut1=("q","just one"),mid=("a","Find the middle of the whole"),mid2=("a","Find the middle of the missing"),cutt=("a","Now cut"),both=("a","through both"),every=("w","Every line"),lost=("w","So both sides"),keep=("w","and both sides"),wher=("x","It works"))
    HOLD={"a":1.5,"w":1.5,"x":1.4}; DISP=[("just one straight cut","just 1 straight cut")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.mid-.1,.2)); s.title(c,["Fair for 2 with","*1 straight cut?*"],190,108,a); s.timer(c,t,372)
        a=e(t,s.mid,.25)*(1-sm(t,s.mid2-.1,.2)); s.title(c,["Middle of *the cake*"],205,104,a)
        a=e(t,s.mid2,.25)*(1-sm(t,s.cutt-.1,.2)); s.title(c,["Middle of *the hole*"],205,104,a)
        a=e(t,s.cutt,.25)*(1-sm(t,s.both+.65,.15)); s.title(c,["Cut *through both!*"],205,112,a)
        g=pop(t,s.both+.90,.35)*(1-sm(t,s.lost-.1,.2)); s.title(c,["*Perfectly fair!*"],205,122,min(1,g),max(.01,g))
        for j in(0,1):
            x,y=A(f"h{j}"); a1=pop(t,s.both+.95+.1*j,.3)*(1-sm(t,s.lost-.05,.15)); s.tagp(c,"½",x,y,86,YEL,a1); a2=pop(t,s.lost+.25+.1*j,.3); s.tagp(c,"½ cake − ½ hole",x,y+10,46,"#FFFFFF",a2)
        a=e(t,s.lost,.25); s.title(c,["Both sides:","*same cake!*"] if t>s.keep else ["Both sides:"],185,112,a)
    def sounds(s):
        K0,KD=s.both-.10,.75; o=[(s.took+.38,"wood",150.,.4,.5),(s.mid+.15,"mar",note(4),.4,-.2),(s.mid+.45,"mar",note(6),.4,.2),(s.mid+.72,"mar",note(9),.5,0.),(s.mid2+.15,"mar",note(5),.4,.1),(s.mid2+.45,"mar",note(7),.4,.4),(s.mid2+.72,"mar",note(10),.5,.3),(s.cutt+.3,"mar",note(12),.35,0.)]
        return o+[(K0+KD*j/7,"clack",800.+50*(j%3),.34,.4-.11*j) for j in range(8)]+[(K0+KD+.03,"wood",140.,.6,0.),(s.keep+.57,"wood",150.,.45,-.3),(s.keep+.71,"wood",165.,.45,.3)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.took-.35,"whoosh"),(s.both+.92,"ding"),(s.keep+.1,"ding")]
if __name__=="__main__": S92(D).cli()
