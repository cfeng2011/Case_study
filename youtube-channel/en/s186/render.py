"""Two paper rings with opposite half twists, glued crosswise and cut along the middle: two linked hearts."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S186(Real):
    SUBT="linked"; SUBD=.75; HOLD={"q":3.02,"a":1.25,"w":.55,"x":1.5}
    BEATS=dict(give=("q","Give each"),left=("q","to the left"),rgt=("q","one to the right"),nowcut=("q","Now cut"),what=("q","What do you"),two=("a","Two hearts"),linked=("a","linked"),without=("w","Without"),square=("w","square"),half=("w","The half"),bends=("w","bends"),so=("w","So two"),tips=("w","tips"),andtwo=("w","and two"),dips=("w","dips"),strips=("x","Two strips"),who=("x","Who would"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Twist, glue, *cut:*","*what do you get?*"],185,112,-1,s.go-.08); s.timer(c,t,372)
        T(["*2 HEARTS!*"],205,160,s.two-.05,s.linked-.25,1); T(["*2 HEARTS*","linked together!"],185,124,s.linked-.1,s.without-.35,1)
        T(["Without the twists:","*a square*"],185,112,s.without-.1,s.half-.35); T(["The half *twist*","bends every side"],185,112,s.half-.15,s.so-.12)
        T(["2 corners = *2 tips*"],205,112,s.so,s.andtwo-.12); T(["2 corners = *2 dips*"],205,112,s.andtwo,s.strips-.30)
        T(["2 strips, tape,","*2 cuts*"],185,120,s.strips-.1,s.who-.15); T(["Who would *you*","give one to?"],185,120,s.who,s.total+1)
        x,y=A("up"); g=pop(t,s.give+.9,.25)*(1-sm(t,s.nowcut-.15,.15)); s.tagp(c,"½ twist left",x,y-92,50,"#FFFFFF",g)
        x,y=A("lo"); g=pop(t,s.rgt+.1,.25)*(1-sm(t,s.nowcut-.15,.15)); s.tagp(c,"½ twist right",x,y+104,50,"#FFFFFF",g)
        for k in range(4):
            x,y=A("c%d"%k); b=(s.tips if k<2 else s.dips)-.02+.12*(k%2); g=pop(t,b,.25)*(1-sm(t,(s.andtwo-.05 if k<2 else s.strips-.3),.15)); s.tagp(c,"tip" if k<2 else "dip",x,y+(88 if k<2 else -88),54,YEL,g)
    def sounds(s):
        o=[(.36,"wood",210.,.6,0.),(.38,"clack",520.,.3,0.)]+[(s.give+.1+.12*j,"soft",240.*2**(j/10),.12,-.2) for j in range(11)]+[(s.left+.02,"clack",560.,.5,-.1),(s.left+.02,"mar",note(4),.4,-.1)]+[(s.rgt-.45+.10*j,"soft",330.*2**(-j/10),.12,.2) for j in range(11)]+[(s.rgt+.72,"clack",560.,.5,.1),(s.rgt+.72,"mar",note(6),.4,.1)]
        a,b=s.go-.02,s.go+.82; k=int(a*15/math.pi)+1
        while k*math.pi/15<b: o.append((k*math.pi/15,"clack",900.+70*(k%3),.34,.3*math.sin(k))); k+=1
        o+=[(s.go+.86+.05*j,"soft",330.*2**(j/8),.14,-.3+.05*j) for j in range(12)]+[(s.go+1.0+.11*j,"mar",note((4,6,8,11)[j]),.45,-.3+.2*j) for j in range(4)]+[(s.go+1.30,"bell",note(11),.35,0.)]
        o+=[(s.square+.17+.07*k,"mar",note(4+k),.34,(-.4,.4,-.4,.4)[k]) for k in range(4)]+[(s.bends+.09*j,"soft",400.*2**(j/10),.13,.4*math.sin(j)) for j in range(12)]
        return o+[(s.tips-.35+.08*k,"mar",note(7+2*k),.42,-.3+.6*k) for k in range(2)]+[(s.dips-.45+.08*k,"mar",note(6-2*k),.42,-.3+.6*k) for k in range(2)]+[(s.who+.55,"bell",note(9),.26,-.3),(s.who+.75,"bell",note(11),.26,.3)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go+.84,"whoosh"),(s.go+1.25,"ding"),(s.without-.32,"whoosh"),(s.half-.37,"whoosh")]
if __name__=="__main__": S186(D).cli()
