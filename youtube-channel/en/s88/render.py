"""A paper ring with half a twist, cut along the middle: one long ring. Cut again: two linked rings."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S88(Real):
    SUBT="still"
    CUT=(("why","end"),)
    BEATS=dict(ring=("q","This paper"),snip=("q","Cut it along"),many=("q","How many"),two_=("a","Two?"),no=("a","No!"),still=("a","It's still"),twice=("a","One ring"),again=("w","Now cut"),two=("w","This time"),linked=("w","And they're"),why=("x","Why?"),turn=("x","Half a twist"),so=("x","So the two"))
    HOLD={"a":.9,"w":1.9,"x":1.2}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50)
        a=e(t,-1,.25)*(1-sm(t,s.two_-.1,.2)); s.title(c,["Cut along the middle:","*how many rings?*"],185,100,a); s.timer(c,t,372)
        g=pop(t,s.still,.35)*(1-sm(t,s.again-.1,.2)); s.title(c,["Still just *one ring!*"]+(["*twice as long*"] if t>s.twice+.25 else []),185 if t>s.twice+.25 else 205,112,min(1,g),max(.01,g))
        a=e(t,s.again,.25)*(1-sm(t,s.two-.1,.2)); s.title(c,["Now cut *that one*","along the middle"],185,108,a)
        g=pop(t,s.two+.35,.35)*(1-sm(t,s.linked-.1,.2)); s.title(c,["*Two rings!*"],205,124,min(1,g),max(.01,g))
        g=pop(t,s.linked+.05,.35); s.title(c,["Two rings…","*linked together!*"],185,112,min(1,g),max(.01,g))
    def sounds(s):
        o=[(.30,"wood",300.,.6,0.),(.64,"wood",340.,.3,0.)]+[(k*math.pi/11,"clack",900.+70*(k%3),.26,.2*math.sin(k)) for k in range(2,int((s.snip+.10)*11/math.pi)+1)]
        for a,b in((s.snip+.10,s.many-.05),(s.again+.10,s.two-.10)):
            k=int(a*11/math.pi)+1
            while k*math.pi/11<b: o.append((k*math.pi/11,"clack",900.+70*(k%3),.34,.25*math.sin(k))); k+=1
        return o+[(s.still+.02,"mar",note(7),.5,0.),(s.still+.14,"mar",note(9),.45,0.)]+[(s.no+.1+.12*j,"soft",260.*2**(j/9),.12,-.3+.05*j) for j in range(12)]+[(s.two+.05+.1*j,"soft",330.*2**(j/8),.12,-.3+.05*j) for j in range(12)]+[(s.linked+.35+.34,"wood",190.,.5,0.),(s.linked+1.25+.34,"wood",210.,.5,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.no-.05,"whoosh"),(s.two,"whoosh"),(s.linked+.05,"ding")]
if __name__=="__main__": S88(D).cli()
