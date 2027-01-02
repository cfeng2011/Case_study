"""Two paper clips on a dollar bill link themselves."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S106(Real):
    CUT=(("try_","end"),); SUBT="link"; SUBD=.9
    BEATS=dict(clips_=("q","Two paper"),what=("q","What happens"),both=("q","both"),three=("a","Three"),two_=("a","two"),one_=("a","one"),pull=("a","pull"),link=("a","They"),why=("w","Why"),look=("w","Look"),each=("w","Each"),inside=("w","inside"),other=("w","the other"),strt=("w","So when"),intoo=("w","right into"),try_=("x","Try it"))
    HOLD={"a":1.5,"w":2.0,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["*Pull* both ends.","What happens?"],185,112,a); s.timer(c,t,372)
        for i,(k,b) in enumerate((("3",s.three),("2",s.two_),("1",s.one_))): n=(s.two_,s.one_,s.pull)[i]; g=pop(t,b,.2)*(1-sm(t,n-.08,.08)); s.title(c,["*"+k+"*"],235,220,min(1,g),max(.01,g))
        g=pop(t,s.pull,.2)*(1-sm(t,s.link-.1,.12)); s.title(c,["*Pull!*"],215,170,min(1,g),max(.01,g))
        g=pop(t,s.link,.3)*(1-sm(t,s.why-.05,.2)); s.title(c,["*They linked up!*"],205,122,min(1,g),max(.01,g))
        g=pop(t,s.why+.1,.3)*(1-sm(t,s.each-.1,.15)); s.title(c,["Look from *above*"],205,112,min(1,g),max(.01,g))
        g=pop(t,s.each,.3)*(1-sm(t,s.strt-.1,.2)); s.title(c,["Each clip is *inside*","the other one's loop"],185,98,min(1,g),max(.01,g))
        g=pop(t,s.intoo,.3); s.title(c,["Linked!"],205,150,min(1,g),max(.01,g))
        for k,b,col,dx,dy,(tx,ty) in(("la",s.inside,"#FF3B4E",-150,-250,(-180,-290)),("lb",s.other,YEL,150,250,(180,300))):
            a=e(t,b,.25)*(1-sm(t,s.strt-.1,.2))
            if a>0: x,y=A(k); s.arrow(c,x+dx,y+dy,x+dx*.16,y+dy*.16,col,a,20)
    def sounds(s):
        P1=s.pull+.62; S1=s.intoo+.30; o=[(b,"wood",360.,.5,0.) for b in(s.three,s.two_,s.one_)]+[(.10+.43*j+.03*i,"soft",260.*2**(i/9),.22,0.) for j in range(3) for i in range(5)]
        for b in(P1,S1): o+=[(b-.04,"clack",700.,.6,0.),(b,"clack",2100.,.45,0.),(b+.08,"bell",note(14),.30,0.),(b+1.12,"clack",1900.,.5,0.),(b+1.26,"clack",2300.,.38,.05),(b+1.45,"clack",2600.,.25,-.05)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.pull+.1,"whoosh"),(s.why+.1,"whoosh"),(s.link+.1,"ding")]
if __name__=="__main__": S106(D).cli()
