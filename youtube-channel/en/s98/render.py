"""A wobbly table: turn it, and somewhere within a quarter turn all four legs stand."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S98(Real):
    SUBT="turn"
    ENV={"DNP":"ACCURATE"}
    CUT=(("why","end"),); FY=0
    BEATS=dict(wob=("q","This table"),fix=("q","Can you fix"),turn=("a","Just turn"),some=("w","Somewhere in"),four_=("w","all four"),always=("w","It always"),why=("x","Why?"),first=("x","At first,"),quarter=("x","After a"),between=("x","So somewhere"),stands=("x","And right"))
    HOLD={"a":1.9,"w":1.6,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.42); s.shade(c,1920,1330,.45); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.turn-.3,.2)); s.title(c,["Fix a *wobbly* table","with *nothing?*"],185,104,a); s.timer(c,t,372)
        g=pop(t,s.turn+.02,.3)*(1-sm(t,s.some-.1,.2)); s.title(c,["Just *turn* it!"],205,138,min(1,g),max(.01,g))
        a=e(t,s.some,.25)*(1-sm(t,s.always-.1,.2)); s.title(c,["Within *a quarter turn*"]+(["*all 4 legs* stand"] if t>s.four_ else []),185,98,a)
        a=e(t,s.always,.25)*(1-sm(t,s.why-.15,.2)); s.title(c,["It *always* works","on smooth ground"],185,104,a)
        a=e(t,s.why,.2)*(1-sm(t,s.first-.1,.15)); s.title(c,["*Why?*"],205,130,a)
        a=e(t,s.first,.25)*(1-sm(t,s.quarter-.1,.2)); s.title(c,["Now the *blue* legs","hang in the air"],185,100,a)
        a=e(t,s.quarter,.25)*(1-sm(t,s.between-.1,.2)); s.title(c,["A *quarter turn*:","now the *red* ones"],185,100,a)
        a=e(t,s.between,.25); s.title(c,["Somewhere in between"]+(["*all 4 stand!*"] if t>s.stands else []),185,98,a)
    def rocks(s,a,b):
        """moments at which two feet touch down, period 1.30 s as in the scene"""
        o=[]; k=0
        while True:
            t=.1+.65*k+.115; k+=1
            if t>b: return o
            if t>a: o.append(t)
    def sounds(s):
        R_=s.rocks(-1,s.turn+.1)+s.rocks(s.why+1.,s.between+.1)
        o=[(t,"thud",118.+14*(i%2),.42,(-.3,.3)[i%2]) for i,t in enumerate(R_)]+[(t+.01,"wood",190.+30*(i%2),.34,(-.3,.3)[i%2]) for i,t in enumerate(R_)]
        for t0 in(s.turn,s.between-.05): o+=[(t0+.2+.13*j,"mar",note(1+j),.24,-.4+.06*j) for j in range(14)]+[(t0+2.15,"thud",95.,.6,0.),(t0+2.17,"wood",150.,.5,0.)]
        return o+[(s.always+.1,"mar",note(9),.4,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.turn+.05,"whoosh"),(s.turn+2.2,"ding"),(s.between+1.75,"ding")]
if __name__=="__main__": S98(D).cli()
