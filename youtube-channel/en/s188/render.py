"""A magnet falls through a plastic pipe and through a copper pipe (which isn't magnetic): in the copper pipe it almost floats."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S188(Real):
    SUBT="floats"; SUBD=.35; HOLD={"a":.7,"w":.75,"x":1.5}
    BEATS=dict(plast=("q","One is plastic"),copp=("q","one is copper"),isnt=("q","isn't"),which=("q","So which"),first=("a","Plastic"),floats=("a","almost"),falling=("w","A falling"),currents=("w","electric currents"),push=("w","push back"),faster=("w","The faster"),harder=("w","the harder"),towers=("x","Many drop"),brakes=("x","So the brakes"),even=("x","even when"),power=("x","the power"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Which magnet comes","out *first?*"],185,112,-1,s.go-.05); s.timer(c,t,372)
        T(["*Plastic!*"],205,150,s.first-.05,s.floats-.45,1); T(["In copper, the magnet","*almost floats*"],185,108,s.floats-.3,s.falling-.15)
        T(["The magnet makes","*currents* in the copper"],185,104,s.falling-.02,s.push-.35); T(["And they *push back!*"],205,112,s.push-.2,s.faster-.12,1); T(["Faster fall,","*harder* push"],185,116,s.faster,s.towers-.5)
        T(["Many *drop towers*","brake like this"],185,112,s.towers-.1,s.brakes-.12); T(["It works even","*without power*"],185,116,s.brakes,s.total+1)
        a=1-sm(t,s.go+.15,.2)
        for k,b,q,col in(("p0",s.plast,"plastic","#BFE6FF"),("p1",s.copp,"copper","#FFB27A")): x,y=A(k); s.tagp(c,q,x,y,56,col,pop(t,b,.3)*(1-sm(t,s.falling-.35,.15)))
        x,y=A("m"); s.tagp(c,"doesn't stick",x-120,y+118,48,"#FFFFFF",pop(t,s.isnt+.05,.25)*(1-sm(t,s.isnt+.75,.15)))
        g=e(t,s.push-.15,.25)*(1-sm(t,s.harder+.45,.15))
        if g>0:
            k=.72+.28*sm(t,s.faster+.9,.9); h=190*k; w=20*k; s.arrow(c,x-4,y+h*.5,x-4,y-h*.55,YEL,g,w+4); s.tagp(c,"push",x-205,y-20,54,YEL,pop(t,s.push,.25)*(1-sm(t,s.harder+.45,.15)))
    def sounds(s):
        o=[(.40,"clack",900.,.35,-.4),(.48,"clack",1000.,.35,.4),(s.isnt,"clack",1400.,.5,.4),(s.isnt+.17,"clack",1300.,.35,.4),(s.go+.06,"soft",700.,.25,0.)]
        o+=[(s.go+.72,"clack",620.,.8,-.4),(s.go+1.06,"clack",700.,.45,-.4),(s.go+1.23,"clack",760.,.25,-.4)]
        ex=s.harder+.62; o+=[(s.go+.5+.5*j,"soft",(330.,392.)[j%2],.13,.4) for j in range(int((ex-s.go-.5)/.5))]+[(ex+.36,"clack",620.,.8,.4),(ex+.64,"clack",700.,.4,.4)]
        o+=[(s.currents-.1+.09*j,"bell",note(6+j%4),.10,.3) for j in range(10)]+[(s.push,"mar",note(8),.45,.2)]
        f1,f2=s.towers-.38+.20,s.even-.07; o+=[(f+.02*j*2,"soft",900.*2**(-j/9),.14,0.) for f in(f1,f2) for j in range(14)]+[(f+.65,"mar",note(5),.4,0.) for f in(f1,f2)]+[(s.even-.05,"clack",260.,.8,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go+.04,"whoosh"),(s.first-.05,"ding"),(s.towers-.40,"whoosh"),(s.towers-.15,"whoosh"),(s.even-.05,"whoosh")]
if __name__=="__main__": S188(D).cli()
