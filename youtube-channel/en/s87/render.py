"""Two cubes of the same size, one goes through the other (Prince Rupert's cube)."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S87(Real):
    CUT=(("six","end"),)
    BEATS=dict(two=("q","Two cubes"),same=("q","exactly the same"),hole=("q","Can you cut"),slide=("q","for the other"),straight=("a","Straight through"),nothing=("a","There would be"),tip=("a","But tip"),outline=("a","Now its outline"),square=("a","and a square"),cutt=("w","Cut it out"),through=("w","and the other"),prince=("x","More than 300"),won=("x","and he won"),six=("x","It even works"))
    HOLD={"a":.35,"w":1.7,"x":1.5}; DISP=[("Two cubes","2 cubes")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.straight-.1,.2)); s.title(c,["Same size.","*Can 1 go through?*"],190,108,a); s.timer(c,t,372)
        g=pop(t,s.nothing+.05,.3)*(1-sm(t,s.tip-.1,.15)); s.title(c,["Nothing left!"],205,120,min(1,g),max(.01,g))
        a=e(t,s.tip+.1,.25)*(1-sm(t,s.outline-.1,.2)); s.title(c,["Tip it *on its corner*"],205,104,a)
        a=e(t,s.outline,.25)*(1-sm(t,s.cutt-.1,.2)); s.title(c,["*Hexagon* outside"]+(["*square* inside!"] if t>s.square else []),180,104,a)
        g=pop(t,s.through+.95,.35)*(1-sm(t,s.prince-.1,.2)); s.title(c,["*Right through!*"],205,118,min(1,g),max(.01,g))
        a=e(t,s.prince,.25)*(1-sm(t,s.six-.1,.2)); s.title(c,["A prince *bet on it*"]+(["and *won!*"] if t>s.won else []),180,108,a)
        a=e(t,s.six,.25); s.title(c,["Even *6% bigger*","still fits!"],180,108,a)
    def sounds(s):
        o=[(s.two+.45,"wood",170.,.5,-.4),(s.two+.62,"wood",190.,.5,.4),(s.slide+.34,"thud",120.,.6,0.),(s.straight+.60,"wood",150.,.6,-.2),(s.tip+.45,"wood",185.,.4,.4),(s.outline+.08,"mar",note(6),.45,0.),(s.square+.08,"mar",note(9),.45,0.)]
        o+=[(s.cutt+.03*j,"clack",900.+60*(j%4),.34,-.2+.05*j) for j in range(9)]+[(s.through+.25+.11*j,"tick",300.+14*j,.25,.4-.08*j) for j in range(11)]
        return o+[(s.prince+1.05,"bell",note(12),.35,0.),(s.won+.1,"mar",note(9),.4,-.2),(s.won+.22,"mar",note(11),.4,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.tip,"whoosh"),(s.cutt+.25,"pop"),(s.through,"whoosh"),(s.through+.95,"ding")]
if __name__=="__main__": S87(D).cli()
