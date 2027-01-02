"""An L-shaped brownie cut into four small L's: each of them can be cut the same way again."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S95(Real):
    SUBT="three"
    CUT=()
    BEATS=dict(shape=("q","This brownie"),four=("q","Can you cut"),same=("q","exactly the same"),small=("a","Think small"),little=("a","Four little"),mid_=("a","one in the middle"),three=("a","and three"),size=("w","They're all"),form=("w","and the same shape"),each=("x","And every"),again1=("x","Again"),again2=("x","and again"))
    HOLD={"a":.6,"w":.6,"x":1.9}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50)
        a=e(t,-1,.25)*(1-sm(t,s.small-.1,.2)); s.title(c,["4 pieces, all","*exactly the same?*"],185,108,a); s.timer(c,t,372); T2,T3,T4,T5=s.each+1.45,s.again1+.10,s.again2+.10,s.again2+.78
        g=pop(t,s.small,.3)*(1-sm(t,s.mid_-.1,.2)); s.title(c,["Think *small!*"],205,124,min(1,g),max(.01,g))
        g=pop(t,s.mid_+.05,.3)*(1-sm(t,s.size-.1,.2)); s.title(c,["*4 little L's!*"],205,124,min(1,g),max(.01,g))
        a=e(t,s.size,.25)*(1-sm(t,s.each-.1,.2)); s.title(c,["Same size,"]+(["*same shape*"] if t>s.form else []),185,112,a)
        a=e(t,s.each,.25)*(1-sm(t,T2-.05,.12)); s.title(c,["Now every piece,","*the same way*"],185,108,a)
        for n,a0,a1 in((16,T2,T3),(64,T3,T4),(256,T4,T5),(1024,T5,99)):
            if a0<=t<a1: g=pop(t,a0,.28); s.title(c,[f"*{n:,}* pieces"],205,132 if n<1000 else 124,1,.75+.25*g)
    LAND=((.35,100.,.65),(.60,135.,.25))
    def sounds(s):
        T=(s.each+1.45,s.again1+.10,s.again2+.10,s.again2+.78); o=[(s.little-.95+.19*i+.10,"wood",150.+12*(i%3),.6,-.15+.07*i) for i in range(5)]+[(s.mid_+.02,"mar",note(4),.5,0.)]+[(s.three+.17*i+.02,"mar",note(6+2*i),.45,-.3+.3*i) for i in range(3)]+[(s.size+.37+.20*i,"wood",140.+14*i,.5,0.) for i in range(4)]
        for j,x in enumerate(T): o+=[(x+.035*i,"clack",520.+110*j+30*(i%4),.34-.02*i,-.4+.11*i) for i in range(8)]+[(x+.02,"mar",note(5+2*j),.4,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.size-.2,"whoosh"),(s.each-.3,"whoosh")]
if __name__=="__main__": S95(D).cli()
