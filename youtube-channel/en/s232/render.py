"""A rug that is too long and too narrow: one cut makes it fit."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S232(Real):
    BEATS=dict(narr=("q","too narrow"),just=("q","You get just"),can_=("q","Can you make"),a_=("a","Yes"),stai=("a","Just cut a"),ever=("w","Every step is"),four=("w","and four feet"),slid=("w","Now slide one"),shor=("w","The rug gets"),wide_=("w","and wider"),perf=("w","A perfect fit"),it_h=("x","It has to"),nine=("x","Nine times"),twel=("x","And twelve times"),alsq=("x","Also a hundred"))
    HOLD={"q":1.62,"a":1.15,"w":1.0,"x":1.9}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Too *long* …"],236,128,e(t,1.36,.2)*off(s.narr-.08)); s.title(c,["… and too *narrow!*"],236,112,e(t,s.narr,.2)*off(s.just-.08)); s.title(c,["Just *1 cut* …"],236,128,e(t,s.just,.25)*off(s.can_-.08)); s.title(c,["Can you make","it *fit?*"],196,116,e(t,s.can_,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.ever-.1); s.title(c,["Cut a *staircase!*"],236,112,min(1,g),.8+.2*g)
        s.title(c,["Each step:","*3 × 4* feet"],196,116,e(t,s.ever,.25)*off(s.slid-.1)); s.title(c,["Slide it over","by *1 step* …"],196,112,e(t,s.slid,.25)*off(s.shor-.08)); s.title(c,["*Shorter* …"],236,124,e(t,s.shor,.2)*off(s.wide_-.06)); s.title(c,["… and *wider*"],236,124,e(t,s.wide_,.2)*off(s.perf-.08)); g=pop(t,s.perf+.12,.3)*off(s.it_h-.1); s.title(c,["A *perfect* fit!"],236,124,min(1,g),.8+.2*g)
        s.title(c,["9 × 16 = *144*"],236,128,e(t,s.nine-.3,.25)*off(s.twel-.08)); g=pop(t,s.twel,.3); s.title(c,["12 × 12 =","*144*, too!"] if t>=s.alsq else ["12 × 12 = *?*"],196 if t>=s.alsq else 236,128,min(1,g),.8+.2*g)
        for k,T,tx,dx,dy in(("s3",s.ever+.55,"3 ft",0,-62),("s4",s.four+.15,"4 ft",112,0)):
            g=pop(t,T,.3)*off(s.slid-.05)
            if g>0: x,y=A(k); s.tagp(c,tx,x+dx,y+dy,62,YEL,min(1,g))
        for k,tx,dy in(("front","12 ft",-46),("side","12 ft",0)):
            g=pop(t,s.twel+.25,.3)*off(s.total-2.5,.2)
            if g>0: x,y=A(k); s.tagp(c,tx,x+(0 if k=="front" else 104),y+dy,54,YEL,min(1,g))
    def sounds(s):
        cs=s.stai+.02; cd=(s.ever-cs)*1.02; o=[(x,"wood",120+6*i,.20,0) for i,x in enumerate(np.arange(.02,1.2,.11))]+[(1.28,"thud",95.,.7,0),(s.narr+.05,"clack",700.,.5,-.4),(s.narr+.20,"clack",700.,.5,.4),(s.just+.15,"clack",1100.,.5,0),(s.just+.3,"bell",note(10),.24,0)]
        o+=[(s.a_+.05,"mar",note(7),.36,0),(s.a_+.18,"mar",note(9),.36,0),(s.a_+.31,"bell",note(12),.36,0)]+[(x,"clack",1500.,.30,0) for x in np.arange(cs+.05,cs+cd,.185)]+[(s.ever+.55,"mar",note(8),.34,-.2),(s.four+.15,"mar",note(10),.34,0),(s.slid+.3,"soft",note(5),.3,0),(s.slid+1.75,"clack",500.,.6,0),(s.slid+1.8,"bell",note(11),.28,0)]
        o+=[(s.perf+.20,"thud",80.,1.,0),(s.perf+.21,"wood",140.,.7,0),(s.perf+.30,"bell",note(12),.34,0),(s.perf+.45,"bell",note(14),.30,0)]+[(s.nine-.05,"thud",110.,.7,0),(s.nine+.35,"wood",220.,.6,.4),(s.nine+.60,"wood",260.,.6,-.4),(s.twel+.25,"mar",note(9),.34,0),(s.alsq+.02,"mar",note(12),.34,0),(s.alsq+.14,"bell",note(14),.34,0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.a_-.05,"whoosh"),(s.slid+.6,"whoosh"),(s.perf-.15,"whoosh")]
if __name__=="__main__": S232(D).cli()
