"""A triangle table becomes a square one with three cuts and three hinges."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S71(Real):
    SUBT="wood"
    CUT=(("wood","dinner"),)
    BEATS=dict(friends=("q","Three friends"),fourth=("q","But a fourth"),turn=("q","Can you turn"),square=("q","a square"),three=("q","with just"),yes=("a","Yes"),long=("a","One long"),short=("a","Two short"),short2=("a","square onto"),hinges=("a","three hinges"),swing=("a","And swing"),wood=("w","Same wood"),four=("w","four pieces"),nothing=("w","nothing left"),only=("w","Could it"),pieces3=("w","only three"),years=("w","over a hundred"),proof=("x","The proof"),y2024=("x","twenty"),no=("x","no",.02),dinner=("x","Dinner"))
    HOLD={"a":1.05,"w":.05,"x":1.9}; DISP=[("just three cuts","just 3 cuts"),("three hinges","3 hinges"),("four pieces","4 pieces"),("only three pieces","only 3 pieces"),("over a hundred years","over 100 years"),("twenty twenty-four","2024")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.long-.35,.25)); s.title(c,["Turn it into a square","with just *3 cuts?*"],200,98,a,1+.05*pop(t,s.three,.3)); s.timer(c,t,372)
        for k,(ti,p,q,en,dx,dy) in enumerate(((s.long,"E","J",s.short-.25,-120,-85),(s.short,"D","L",s.hinges-.1,-60,-78),(s.short2,"K","M",s.hinges-.1,95,70))): (x0,y0),(x1,y1)=A(p),A(q); s.tagp(c,f"cut {k+1}",(x0+x1)/2+dx,(y0+y1)/2+dy,62,YEL,pop(t,ti+.28,.3)*(1-sm(t,en,.2)))
        a=pop(t,s.swing+1.95,.35)*(1-sm(t,s.only-.15,.2)); s.title(c,["*A square!*"],250,136,min(1,a),max(.01,a))
        a=e(t,s.only,.3)*(1-sm(t,s.dinner-.1,.25)); s.title(c,["Only *3 pieces?*"],215,112,a); s.title(c,["*Impossible.* Proved in 2024."],345,70,pop(t,s.no-.05,.3)*(1-sm(t,s.dinner-.1,.25)))
        for i,n in enumerate(("cP1","cP2","cP3","cP4")): x,y=A(n); s.tagp(c,str(i+1),x,y,70,YEL,pop(t,s.four+.12*i,.3)*(1-sm(t,s.only-.2,.2)))
    LAND=((.35,90.,.7),(.60,120.,.3))
    def sounds(s):
        o=[(s.friends+.13*i,"mar",note(8+2*i),.38,(-.5,.5,0)[i]) for i in range(3)]+[(s.fourth-.15+.29*(j+1),"wood",180.+20*j,.45,.6) for j in range(4)]
        for ti,du,n in((s.long-.30,1.15,9),(s.short-.16,.52,4),(s.short2,.52,4)): o+=[(ti+du*(i+.4)/n,"clack",1500. if i%2 else 2100.,.55,0) for i in range(n)]
        o+=[(s.hinges+.16*i,"bell",note(9+2*i),.34,(-.4,.4,.1)[i]) for i in range(3)]+[(s.swing+.12*i,"mar",note(4+i),.30,-.5+.07*i) for i in range(15)]+[(s.swing+2.05,"thud",62.,1.,0)]+[(s.swing+1.35+.32*(j+1),"wood",190.,.4,.2) for j in range(3)]
        o+=[(s.four+.12*i,"mar",note(8+2*i),.4,0) for i in range(4)]+[(s.dinner+.40,"thud",70.,.9,0)]+[(s.dinner+.5+.09*i,"bell",note(10+2*i),.3,0) for i in range(4)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.swing-.1,"whoosh"),(s.swing+.9,"whoosh"),(s.swing+2.0,"ding"),(s.no,"boom"),(s.dinner-.15,"whoosh")]
if __name__=="__main__": S71(D).cli()
