"""A paper roll cut at an angle and unrolled: the edge is a wave."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S94(Real):
    SUBT="wave_"
    CUT=(("pure","end"),)
    BEATS=dict(cut=("q","Cut a roll"),angle=("q","at an angle"),now=("q","Now unroll"),edge_=("q","What does"),what=("q","the edge look"),wave_=("a","It's a wave"),perf=("a","A perfect"),knife_=("w","The knife"),round_=("w","but the paper"),up=("w","So the edge"),pure=("x","It's the same"))
    HOLD={"a":2.3,"w":1.9,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.wave_-.1,.2)); s.title(c,["Cut it. Unroll it.","*What shape is the edge?*"],185,104,a); s.timer(c,t,372)
        # the choices
        g0=1-sm(t,s.wave_-.1,.2)
        for i,(k,x) in enumerate((("line",230),("zig",540),("wave",850))):
            g=pop(t,s.edge_+.10+.22*i,.3)*g0
            if g<=0: continue
            c.save(); c.translate(x,1180); c.scale(g,g); rr(c,-135,-92,270,184,36,"#0B142B",.82); p=skia.Path(); p.moveTo(-95,0)
            if k=="line": p.lineTo(95,0)
            elif k=="zig": [p.lineTo(-95+190*(j+1)/6,(-42 if j%2==0 else 42)) for j in range(6)]
            else:
                for j in range(1,61): p.lineTo(-95+190*j/60,-42*math.sin(j/60*math.tau*2))
            c.drawPath(p,P("#FFFFFF",1,13)); c.restore()
        g=pop(t,s.wave_+.10,.35)*(1-sm(t,s.knife_-.1,.2)); s.title(c,["*A perfect wave!*"],205,124,min(1,g),max(.01,g))
        a=e(t,s.knife_,.25)*(1-sm(t,s.up-.1,.2)); s.title(c,["Straight knife,"]+(["*round paper*"] if t>s.round_ else []),185,112,a)
        a=e(t,s.up,.25)*(1-sm(t,s.pure-.1,.2)); s.title(c,["Up and down,","*up and down*"],185,112,a)
        a=e(t,s.pure,.25); s.title(c,["Same curve as","*a pure sound*"],185,112,a)
    def sounds(s):
        K0=s.cut+.55; o=[(K0+.65*j/8,"clack",620.+40*(j%3),.36,0.) for j in range(9)]+[(K0+.68,"wood",150.,.6,0.)]+[(s.edge_+.12+.22*i,"mar",note(4+2*i),.38,-.4+.4*i) for i in range(3)]
        return o+[(s.wave_-.3+.11*j,"soft",330.*2**(math.sin(j*.9)*.5),.10,-.3+.03*j) for j in range(20)]+[(s.knife_+.05+.1*j,"soft",330.*2**(math.sin(-j*.9)*.5),.10,.3-.03*j) for j in range(16)]+[(s.up-.1+.11*j,"soft",330.*2**(math.sin(j*.9)*.5),.10,-.3+.03*j) for j in range(20)]+[(s.perf+.1+.05*j,"mar",note(7+round(3*math.sin(j*.8))),.22,-.5+.05*j) for j in range(20)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.wave_-.35,"whoosh"),(s.wave_+.1,"ding")]
if __name__=="__main__": S94(D).cli()
