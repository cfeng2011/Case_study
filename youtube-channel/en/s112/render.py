"""One block for three holes."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S112(Real):
    SUBT="yes"; SUBD=.9; HOLD={"a":1.5,"w":.5,"x":2.0}
    BEATS=dict(rd0=("q","A round"),sq0=("q","a square"),tr0=("q","and a tri"),one=("q","Is there"),all3=("q","all three"),yes=("a","Yes"),top_=("a","From the top"),cir=("a","circle"),frnt=("a","From the front"),squ=("a","square"),side_=("a","And from"),tria=("a","triangle"),just=("w","It's just"),cyl=("w","cylinder"),cuts=("w","two slanted"),carve=("x","You can"),cuc=("x","cucumber"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["*One block* for all","three holes: possible?"],185,104,a); s.timer(c,t,372)
        for k,b in(("round",s.rd0),("square",s.sq0),("tri",s.tr0)): x,y=A(k); a=e(t,b,.2)*(1-sm(t,b+1.25,.25)); s.arrow(c,x,y-235,x,y-95+10*math.sin(t*9),YEL,a,22)
        g=pop(t,s.yes,.3)*(1-sm(t,s.top_-.1,.2)); s.title(c,["*Yes!*"],215,160,min(1,g),max(.01,g))
        for L,b,z in((["From the top:","*a circle*"],s.top_,s.frnt),(["From the front:","*a square*"],s.frnt,s.side_),(["From the side:","*a triangle*"],s.side_,s.just)): g=pop(t,b,.25)*(1-sm(t,z-.1,.12)); s.title(c,L,185,112,min(1,g),max(.01,g))
        g=pop(t,s.just,.3)*(1-sm(t,s.carve-.1,.15)); s.title(c,["A cylinder with","*two slanted cuts*"],185,108,min(1,g),max(.01,g))
        g=pop(t,s.carve,.3); s.title(c,["Carve one from","a *cucumber!*"],185,112,min(1,g),max(.01,g))
    def sounds(s):
        o=[(b,"wood",200.+30*i,.6,(-.4,0.,.4)[i]) for i,b in enumerate((.24,s.sq0+.18,s.tr0+.18))]+[(s.one-.30+.07*i,"clack",700.+120*i,.3,(-.4,0.,.4)[i]) for i in range(3)]+[(b,"mar",note(5+2*i),.36,(-.4,0.,.4)[i]) for i,b in enumerate((s.rd0,s.sq0,s.tr0))]+[(s.yes,"mar",note(12),.35,0.)]
        for i,b in enumerate((s.cir,s.squ,s.tria)): p=(-.4,0.,.4)[i]; o+=[(b+.32,"clack",1100.,.35,p),(b+.50,"wood",210.+25*i,.6,p),(b+.50,"thud",120.,.4,p),(b+.62,"bell",note(11+2*i),.28,p)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.yes-.1,"whoosh")]+[(b-.25,"whoosh") for b in(s.top_,s.frnt,s.side_)]+[(s.just-.2,"whoosh")]
if __name__=="__main__": S112(D).cli()
