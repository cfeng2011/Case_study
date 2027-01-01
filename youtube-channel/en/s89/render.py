"""Square wheels on a flat road and on the road that fits them."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
q=.74; V1=1.45; WB=3*2*math.asinh(1)*q
class S89(Real):
    SUBT="now"
    ENV={"DNP":"ACCURATE"}
    CUT=(("hang","end"),)
    BEATS=dict(square=("q","This car"),ever=("q","Can it ever"),noton=("a","Not on this"),change=("a","So let's change"),now=("w","Now every flat"),middle=("w","The middle of"),never=("w","never goes"),drop=("w","Not a drop"),hang=("x","Every bump"),five=("x","Five sides"),three=("x","But not three"))
    HOLD={"a":1.0,"w":1.9,"x":1.5}
    def draw(s,c,t):
        s.shade(c,0,430,.42); s.shade(c,1920,1330,.45); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.noton-.1,.2)); s.title(c,["Square wheels.","*Smooth ride?*"],190,120,a); s.timer(c,t,380)
        a=e(t,s.noton,.2)*(1-sm(t,s.change-.1,.15)); s.title(c,["*Not* on this road"],205,112,a)
        g=pop(t,s.change+.1,.3)*(1-sm(t,s.middle-.1,.2)); s.title(c,["*New road!*"],205,140,min(1,g),max(.01,g))
        a=e(t,s.middle,.25)*(1-sm(t,s.drop-.1,.2)); s.title(c,["The middle stays","*perfectly level*"],185,108,a)
        g=pop(t,s.drop+.05,.35); s.title(c,["*Not a drop!*"],205,138,min(1,g),max(.01,g))
    def hits(s):
        o=[]
        for sx in(-1,1):
            k=0
            while True:
                th=(k*2*q+q-sx*WB/2)/V1; k+=1
                if th>s.change+.1: break
                if th>0: o.append(th)
        return sorted(o)
    def sounds(s):
        o=[(h,"thud",85.+9*(i%3),.62,(-.35,.35)[i%2]) for i,h in enumerate(s.hits())]+[(h+.01,"wood",140.+12*(i%4),.5,0.) for i,h in enumerate(s.hits())]; T2=s.change+.12+.85
        o+=[(T2,"thud",80.,.7,0.)]+[(s.change+.12+.045*j,"mar",note(1+j),.26,-.4+.09*j) for j in range(10)]; t=T2+.3; j=0
        while t<s.total-.1: o.append((t,"tick",210.+(j%2)*34,.20,(-.2,.2)[j%2])); t+=2*math.asinh(1)*q/2.75; j+=1
        return o+[(s.middle+.1,"mar",note(9),.4,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.change+.05,"whoosh"),(s.drop+.05,"ding")]
if __name__=="__main__": S89(D).cli()
