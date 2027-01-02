"""In space, a spinning handle flips over and back again and again, though nothing touches it."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S189(Real):
    SUBT="backk"; SUBD=.35; FY=0; HOLD={"a":.9,"w":.7,"x":1.4}
    BEATS=dict(spins=("q","spins"),lets=("q","lets go"),nothing=("q","Nothing"),what=("q","What does"),flipo=("a","flips over"),backk=("a","flips back"),again=("a","Again"),andag=("a","and again"),three=("w","Everything"),ways=("w","three ways"),fast=("w","The fastest"),sta1=("w","stable"),slow=("w","The slowest"),sta2=("w","stable, too"),mid=("w","But the one"),tips=("w","always tips"),tryit=("x","Try it"),flipit=("x","Flip it"),twi=("x","it twists"),over=("x","But over"),bedd=("x","bed,"))
    PER=1.35
    def draw(s,c,t):
        s.shade(c,0,430,.55); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["It spins in space.","*What happens next?*"],185,108,-1,s.go-.05); s.timer(c,t,372)
        f=[s.go+.37+s.PER*i for i in range(5)]
        T(["It *flips over!*"],205,136,f[0]-.02,f[1]-.25,1); T(["And *back!*"],205,140,f[1]-.02,f[2]-.25,1); T(["*Again ...*"],205,140,f[2]-.02,f[3]-.25,1); T(["... and *again!*"],205,136,f[3]-.02,s.three-.45,1)
        T(["*3 ways* to spin"],205,124,s.three-.1,s.fast-.12); T(["The *fastest* is stable"],205,96,s.fast,s.slow-.12); T(["The *slowest* is stable"],205,96,s.slow,s.mid-.12); T(["The *middle* one","always *flips!*"],185,112,s.mid,s.tryit-.35)
        T(["Flip your phone:"],205,112,s.tryit-.1,s.twi-.1); T(["It *twists*, too!"],205,128,s.twi+.05,s.over-.3,1); T(["Over your *bed*,","please!"],185,120,s.over-.1,s.total+1)
        if t>s.nothing-.1 and t<s.go: x,y=A("h"); g=pop(t,s.nothing,.3)*(1-sm(t,s.what-.25,.2)); s.tagp(c,"nothing touches it",540,y-262,54,"#FFFFFF",g)
        if "z0" in s._A:
            for k,(n,b,r,z,col) in enumerate((("fastest",s.ways,"stable",s.sta1,"#35D07F"),("slowest",s.ways+.2,"stable",s.sta2,"#35D07F"),("middle",s.ways+.4,"flips!",s.tips,"#FF5A4D"))):
                x,y=A("z%d"%k); X=205 if s.W<1081 else x+390; q=1-sm(t,s.tryit-.35,.15); s.tagp(c,n,X,y-38,54,"#FFFFFF",pop(t,b,.3)*q); s.tagp(c,r,X,y+48,54,col,pop(t,z,.3)*q)
    def sounds(s):
        f=[s.go+.37+s.PER*i for i in range(4)]; o=[(.15+.42*j,"soft",523.,.10,.5*(-1)**j) for j in range(5)]+[(s.lets+.10,"soft",392.,.35,0.)]
        o+=[(s.nothing+.75,"bell",note(2),.35,0.),(s.nothing+1.0,"bell",note(0),.25,0.)]
        for i,x in enumerate(f): o+=[(x-.06,"soft",300.*1.5,.35,0.),(x,"mar",note(7 if i%2==0 else 4),.55,(-.3,.3)[i%2]),(x+.10,"mar",note(9 if i%2==0 else 2),.40,(.3,-.3)[i%2])]
        o+=[(s.ways+.2*i,"mar",note((4,6,8)[i]),.4,(-.3,0.,.3)[i]) for i in range(3)]+[(s.sta1,"bell",note(9),.35,0.),(s.sta2,"bell",note(9),.35,0.),(s.tips,"clack",300.,.6,0.),(s.tips+.12,"clack",240.,.5,0.)]
        t1=s.flipit+.12; t2=s.bedd-.72; o+=[(t1+1.0,"clack",900.,.5,0.),(t2+1.10,"thud",120.,.8,0.),(t2+1.40,"thud",160.,.35,0.)]
        return o
    def __init__(s,d): super().__init__(d); f=[s.go+.37+s.PER*i for i in range(4)]; s.UI+=[(.05,"whoosh"),(s.three-.3,"whoosh"),(s.tryit-.2,"whoosh"),(s.flipit+.10,"whoosh"),(s.bedd-.74,"whoosh")]+[(x-.15,"whoosh") for x in f]+[(f[0],"ding")]
if __name__=="__main__": S189(D).cli()
