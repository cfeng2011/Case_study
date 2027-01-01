"""An orange and the Earth, both drilled until a ring two inches high is left: same volume (napkin ring problem)."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S91(Real):
    SUBT="neither"
    CUT=(("so","end"),); FY=175
    BEATS=dict(drill=("q","Drill a hole"),tall=("q","so that a ring"),now=("q","Now do the same"),earth=("q","with the whole"),which=("q","Which ring"),neither=("a","Neither"),both=("a","Both rings"),bigger=("w","The bigger"),thinner=("w","but also"),real_=("w","The Earth's"),atom=("w","and thinner"),so=("x","So only"),same=("x","always"))
    HOLD={"a":1.1,"w":1.7,"x":1.4}; DISP=[("a ring two inches high","a ring 2 inches high"),("two inches high:","2 inches high:")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.neither-.1,.2)); s.title(c,["Orange ring or Earth ring:","*which has more?*"],190,100,a); s.timer(c,t,372)
        x,y=A("oh"); s.tagp(c,"2 inches",x+20,y,50,YEL,pop(t,s.tall+.5,.3)*(1-sm(t,s.now-.3,.15)))
        for k_ in("oh","eh"): x,y=A(k_); s.tagp(c,"2 inches",x+(20 if k_=="oh" else 10),y,46,YEL,pop(t,s.which+.75,.3)*(1-sm(t,s.neither-.1,.15)))
        g=pop(t,s.neither+.05,.3)*(1-sm(t,s.bigger-.1,.2)); s.title(c,["*Exactly the same!*"],205,116,min(1,g),max(.01,g))
        x,y=A("mid"); s.tagp(c,"=",x,y,84,YEL,pop(t,s.both+.35,.3)*(1-sm(t,s.bigger-.3,.15)))
        a=e(t,s.bigger,.25)*(1-sm(t,s.real_-.1,.2)); s.title(c,["Longer,"]+(["*but thinner*"] if t>s.thinner else []),185,116,a)
        a=e(t,s.real_,.25); s.title(c,["Earth's ring: *25,000 miles*"]+(["*thinner than an atom*"] if t>s.atom else []),185,96,a)
        x,y=A("ein"); text(c,"not to scale",x,y+150,40,"#FFFFFF",.75*(e(t,s.earth+2.0,.3)*(1-sm(t,s.neither-.1,.2))+e(t,s.real_,.3)),600,"c")
    def sounds(s):
        a0=s.drill+.15; b0=s.earth+.60
        o=[(a0+.10+.05*j,"clack",700.+40*(j%3),.30,0.) for j in range(8)]+[(a0+1.35,"thud",120.,.4,0.),(s.now+.67,"thud",62.,.95,0.),(s.now+.69,"wood",90.,.7,0.)]+[(b0-.1+.05*j,"clack",420.+30*(j%3),.34,0.) for j in range(8)]+[(b0+1.2,"thud",85.,.6,0.)]
        return o+[(s.neither+.10+.09*j,"mar",note(12-j),.26,-.3+.07*j) for j in range(9)]+[(s.both+.97,"wood",150.,.45,-.2),(s.both+1.07,"wood",150.,.45,.2)]+[(s.bigger+.1+.14*j,"mar",note(3+j),.26,-.3+.07*j) for j in range(10)]+[(s.atom+.1,"bell",note(14),.35,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.now,"whoosh"),(s.neither+.05,"ding")]
if __name__=="__main__": S91(D).cli()
