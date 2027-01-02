"""Two paper rings glued crosswise, both cut along the middle: first handcuffs, then a square."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S178(Real):
    SUBT="square"; SUBD=1.5; HOLD={"a":.75,"b":1.8,"w":.45,"x":1.5}
    BEATS=dict(eight=("q","like an eight"),cutq=("q","Cut both"),what=("q","What do you"),first=("a","The first"),cuffs=("a","handcuffs"),second=("b","And the second"),square=("b","square"),why=("w","The crossing"),corner=("w","the four"),sides=("w","And the half"),twist=("x","Now twist"),tell=("x","What do you"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; o1=s.go+1.11
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["2 rings, 2 cuts:","*what do you get?*"],185,112,-1,s.go-.1); s.timer(c,t,372)
        T(["Cut *1*"],205,130,s.go,o1-.05); T(["*Handcuffs!*"],205,140,o1+.15,s.second-.25,1); T(["Cut *2*"],205,130,s.second-.15,s.square-.1); T(["*A SQUARE!*"],205,146,s.square+.12,s.why-.1,1)
        T(["The crossing leaves","*4 corners*"],185,104,s.why,s.sides-.1); T(["The half rings are","the *4 sides*"],185,104,s.sides,s.twist-.12); T(["Now *twist* both rings:","what do you get?"],185,100,s.twist,s.total+1)
        a=(1-sm(t,s.square+1.50,.38))*(t>=s.square+1.46)      # say cheese
        if a>0: c.drawRect(skia.Rect.MakeWH(3000,3000),skia.Paint(Color4f=skia.Color4f(1,1,1,.9*a)))
        for i in range(4):
            x,y=A("c%d"%i); g=pop(t,s.corner+.10*i,.25)*(1-sm(t,s.sides-.1,.15)); s.tagp(c,"90°",x+(58,-58,58,-58)[i],y+(-52,-52,52,52)[i],44,YEL,g)
            x,y=A("s%d"%i); g=pop(t,s.sides+.15+.12*i,.25)*(1-sm(t,s.twist-.15,.12)); s.tagp(c,"½ ring",x+(92,-92,0,0)[i],y+(0,0,-64,64)[i],44,("#FFFFFF","#FFFFFF","#FFFFFF","#FFFFFF")[i],g)
    def sounds(s):
        o=[(.50,"wood",210.,.6,0.),(.52,"clack",520.,.3,0.)]
        for a,b in((s.go-.05,s.go+1.15),(s.second-.22,s.second+1.02)):
            k=int(a*11/math.pi)+1
            while k*math.pi/11<b: o.append((k*math.pi/11,"clack",900.+70*(k%3),.34,.25*math.sin(k))); k+=1
        o1=s.go+1.11; o+=[(o1+.05+.07*j,"soft",260.*2**(j/8),.13,-.3+.05*j) for j in range(9)]+[(o1+.55,"bell",1800.,.16,-.5),(o1+.62,"bell",2100.,.16,.5)]+[(s.square+.05*j,"soft",330.*2**(j/8),.14,-.3+.05*j) for j in range(12)]+[(s.square+.62,"wood",180.,.5,0.),(s.square+1.44,"clack",1500.,.5,0.),(s.square+1.50,"clack",900.,.5,0.)]
        return o+[(s.corner+.10*i,"mar",note(7+i),.34,(-.4,.4,-.4,.4)[i]) for i in range(4)]+[(s.sides+.15+.12*i,"mar",note(10-i),.34,(-.4,.4,0,0)[i]) for i in range(4)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go+1.1,"whoosh"),(s.square-.06,"whoosh"),(s.square+.5,"ding"),(s.twist-.1,"whoosh")]
if __name__=="__main__": S178(D).cli()
