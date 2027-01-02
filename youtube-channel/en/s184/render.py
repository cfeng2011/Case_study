"""How many holes has a straw, a T-shirt, a pair of pants? Count them when everything is flat."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S184(Real):
    SUBT="ring"; SUBD=2.2; HOLD={"a":.62,"b":1.25,"c":.45,"w":1.0,"x":1.5}
    BEATS=dict(how=("q","How many"),o1=("q","One, or"),o2=("q","two"),ans=("a","It's one"),short=("a","Make it"),ring=("a","just a ring"),one=("a","One hole"),tshirt=("b","So how"),shirt_=("b","T-shirt"),four=("c","four openings"),only=("c","But only"),three=("c","three holes"),pull=("w","Pull the"),flat=("w","lay it flat"),see_=("w","See"),disk=("w","A disk"),w3=("w","three holes"),and_=("x","And how"),pnt=("x","your pants"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["How many *holes*","does a straw have?"],185,98,-1,s.go-.1); s.timer(c,t,372)
        T(["*1 hole!*"],205,160,s.ans,s.short-.1,1); T(["Make it *shorter ...*"],205,112,s.short,s.ring-.1); T(["Just a *ring: 1 hole!*"],205,98,s.ring,s.tshirt-.2,1)
        T(["And how many *holes*","does a *T-shirt* have?"],185,97,s.tshirt,s.four-.15); T(["4 openings ..."],205,126,s.four-.05,s.only-.05); T(["... but only *3 holes!*"],205,104,s.only,s.pull-.1,1)
        T(["Pull the bottom *wide*"],205,100,s.pull,s.see_-.1); T(["A disk with","*3 holes!*"],185,126,s.disk,s.and_-.3,1); T(["How many holes do","your *pants* have?"],185,104,s.and_,s.total+1)
        for k,w,b,dx in(("e1","1?",s.o1,-10),("e2","2?",s.o2,10)): x,y=A(k); s.tagp(c,w,x+dx,y-150,84,YEL if k=="e1" else "#FFFFFF",pop(t,b,.25)*(1-sm(t,s.go-.1,.15)))
        if s.four-.3<t<s.only+.2:
          for i,(k,dx,dy) in enumerate((("l_neck",0,0),("l_L",0,0),("l_R",0,0),("l_hem",0,20))): x,y=A(k); g=pop(t,s.four+.16*i,.22)*(1-sm(t,s.only-.02,.12)); s.tagp(c,str(i+1),x+dx,y+dy,76,YEL,g)
        for i,j in enumerate((0,1,2)): x,y=A("h%d"%j); g=pop(t,s.disk+.62+.13*i,.22)*(1-sm(t,s.and_-.3,.12)); s.tagp(c,str(i+1),x,y-155,70,YEL,g)
    def sounds(s):
        o=[(.02+.075*i,"mar",note(5+(i*3)%7),.20,.1+.03*i) for i in range(13)]+[(s.ans,"bell",note(7),.3,0.)]+[(s.short+.13*j,"soft",note(3)*2**(j/10),.16,0.) for j in range(12)]+[(s.ring,"bell",note(9),.34,0.),(s.one-.02,"wood",420.,.6,0.)]+[(s.tshirt-.02,"thud",110.,.5,0.)]
        o+=[(s.four+.16*i,"mar",note(4+i),.36,(0,-.5,.5,0)[i]) for i in range(4)]+[(s.pull+.55+.09*j,"soft",200.*2**(j/9),.16,(-1)**j*.3) for j in range(14)]+[(s.disk+.05+.13*i+.1,"wood",380.+60*i,.6,(-.5,0,.5)[i]) for i in range(3)]+[(s.disk+.62+.13*i,"mar",note(6+i),.34,(-.5,0,.5)[i]) for i in range(3)]
        return o+[(s.and_+.52,"thud",100.,.5,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.tshirt-.5,"whoosh"),(s.only,"ding"),(s.pull,"whoosh"),(s.and_-.3,"whoosh")]
if __name__=="__main__": S184(D).cli()
