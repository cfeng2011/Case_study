"""One large pizza or two medium ones: three cuts and a triangle tell."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S86(Real):
    SUBT="wins"
    CUT=(("narrow","end"),)
    BEATS=dict(large=("q","One large"),two=("q","or two"),price=("q","Same price"),which=("q","Which deal"),check=("q","You can check"),three=("q","three cuts"),cutt=("a","Cut every"),take=("a","Now take"),put=("a","and put"),tri=("a","so that they"),look=("w","Look at"),wider=("w","It's wider"),wins=("w","So the large"),pyt=("w","That's Pythagoras"),narrow=("x","If the corner"),takem=("x","take the two"),exact=("x","And if it"),same=("x","both deals"))
    THINK=2.0; HOLD={"a":.45,"w":.8,"x":1.6}; DISP=[("One large pizza, or two medium","1 large pizza, or 2 medium"),("just three cuts","just 3 cuts"),("take the two medium","take the 2 medium"),("take one half","take 1 half")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; q=1-sm(t,s.cutt-.15,.2)
        a=e(t,-1,.25)*q; s.title(c,["1 large or 2 medium?","*Which is more?*"],190,104,a); s.timer(c,t,372)
        x,y=A("L"); s.tagp(c,"18 inch",x,y,62,YEL,pop(t,s.large+.35,.3)*(q if t<s.take else 0)+pop(t,s.look+.2,.3)*(1-sm(t,s.narrow,.2)))
        for i in(0,1): x,y=A(f"M{i}"); s.tagp(c,"12 inch",x,y,50,"#FFFFFF",pop(t,s.two+.35+.12*i,.3)*(q if t<s.take else 0)+pop(t,s.look+.3+.1*i,.3))
        x,y=A("L"); s.tagp(c,"16 inch",x,y,62,YEL,pop(t,s.narrow+.45,.3)*(1-sm(t,s.exact,.2))); s.tagp(c,"16.97 inch",x,y,62,YEL,pop(t,s.exact+.45,.3))
        a=e(t,s.cutt,.2)*(1-sm(t,s.take-.1,.15)); n=1+sum(t>z for z in(s.cutt+.63,s.cutt+1.17)); s.title(c,[f"Cut *{n}*"],215,140,a)
        a=e(t,s.tri,.25)*(1-sm(t,s.wider-.1,.2)); s.title(c,["Make *a triangle*"],215,118,a)
        g=pop(t,s.wider+.05,.35)*(1-sm(t,s.wins-.1,.2)); s.title(c,["Wider than *90°*"],215,124,min(1,g),max(.01,g))
        x,y=A("up")
        for w_,a_,b_,cc,fc in(("97°",s.wider+.25,s.narrow+.1,RED,"#FFFFFF"),("84°",s.narrow+.65,s.exact,RED,"#FFFFFF"),("90°",s.exact+.7,99,YEL,BG)): s.tagp(c,w_,x,y,60,cc,pop(t,a_,.3)*(1-sm(t,b_,.15)),fc)
        g=pop(t,s.wins+.05,.35)*(1-sm(t,s.narrow-.1,.2)); s.title(c,["*The large wins!*"],190,122,min(1,g),max(.01,g))
        a=e(t,s.pyt,.25)*(1-sm(t,s.narrow-.1,.2)); s.title(c,["18² beats 12² + 12²"],322,88,a)
        a=e(t,s.narrow+.2,.25)*(1-sm(t,s.exact-.1,.2)); s.title(c,["Narrower?"],190,112,a); g=pop(t,s.takem,.3)*(1-sm(t,s.exact-.1,.2)); s.title(c,["*Take the 2 medium!*"],315,100,min(1,g),max(.01,g))
        a=e(t,s.exact+.2,.25); s.title(c,["Exactly *90°*?"],190,112,a); g=pop(t,s.same,.3); s.title(c,["*Both the same!*"],315,108,min(1,g),max(.01,g))
    LAND=((.31,100.,.6),(.41,125.,.45),(.51,135.,.45))
    def sounds(s):
        o=[(s.large+.45,"thud",95.,.4,0.),(s.two+.45,"thud",120.,.35,-.4),(s.two+.57,"thud",130.,.35,.4)]
        for a,d,p in((s.cutt-.05,.58,0.),(s.cutt+.63,.46,-.4),(s.cutt+1.17,.46,.4)): o+=[(a+d*j/6,"clack",1100.+70*(j%3),.36,p) for j in range(7)]+[(a+d,"wood",170.,.55,p)]
        o+=[(s.take+.95,"thud",100.,.5,0.),(s.put+.88,"thud",125.,.45,-.3),(s.put+1.10,"thud",130.,.45,.3),(s.look+.15,"mar",note(6),.42,-.2),(s.look+.45,"mar",note(8),.42,.2),(s.wider+.20,"wood",300.,.5,0.)]
        return o+[(s.pyt+.05,"bell",note(10),.35,0.),(s.takem+.10,"mar",note(8),.45,-.3),(s.takem+.22,"mar",note(10),.45,.3)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.take,"whoosh"),(s.wins+.05,"ding"),(s.narrow+.05,"whoosh"),(s.exact+.05,"whoosh"),(s.same+.05,"ding")]
if __name__=="__main__": S86(D).cli()
