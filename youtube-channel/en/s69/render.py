"""Too long, too narrow, and a hole in the middle: two snips fix the blanket."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S69(Real):
    BEATS=dict(long=("q","too long"),narrow=("q","too narrow"),hole=("q","a hole"),can=("q","Can you"),snips=("q","two snips"),yes=("a","Yes"),s1=("a","Snip from"),s2=("a","Then from"),slide=("a","Now slide"),up=("a","up four"),over=("a","over two"),nohole=("w","No hole"),fits=("w","And it fits"),how=("w","How?"),was=("w","It was six"),minus=("w","minus the hole"),n64=("w","sixty-four patches"),and64=("w","And sixty-four"),n88=("w","eight times"),size=("x","right size"),shape=("x","Just the"),night=("x","Good night"))
    HOLD={"a":.02,"x":1.5}; DISP=[("two snips","2 snips"),("six by twelve","6 × 12"),("sixty-four","64"),("eight times eight","8 × 8")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        # the three problems, each at its place
        off=1-sm(t,s.can-.05,.2)
        if off>0:
            y=A("long")[1]; s.tagp(c,"too long",540,y-215,76,RED,pop(t,s.long,.3)*off,"#FFFFFF")
            g=pop(t,s.narrow,.3)*off; s.tagp(c,"too narrow",540,A("left")[1]-215,76,RED,g,"#FFFFFF"); (lx,ly),(rx,ry)=A("left"),A("right"); a=e(t,s.narrow+.1,.25)*off; s.arrow(c,lx+150,ly,lx+12,ly,YEL,a); s.arrow(c,rx-150,ry,rx-12,ry,YEL,a)
            x,y=A("hole"); s.tagp(c,"hole",x,y,84,RED,pop(t,s.hole,.3)*off,"#FFFFFF")
        a=e(t,s.can,.25)*(1-sm(t,s.yes-.05,.2)); s.title(c,["Can you fix it with","just *2 snips?*"],205,98,a,1+.05*pop(t,s.snips,.3)); s.timer(c,t,372)
        for k,(ti,p) in enumerate(((s.s1,"c1"),(s.s2,"c2"))): x,y=A(p); g=pop(t,ti+.55,.3)*(1-sm(t,(s.s2 if k==0 else s.slide)-.1,.2)); s.tagp(c,f"snip {k+1}",x+(90 if k==0 else -90),y-150,70,YEL,g)
        x,y=A("B"); g=e(t,s.up-.1,.2)*(1-sm(t,s.over+.05,.2)); s.arrow(c,x,y+90,x,y-110,YEL,g,20); s.tagp(c,"4 up",x+170,y,72,YEL,g); g=e(t,s.over+.02,.2)*(1-sm(t,s.nohole-.05,.25)); s.arrow(c,x+110,y,x-110,y,YEL,g,20); s.tagp(c,"2 over",x,y-120,72,YEL,g)
        a=pop(t,s.fits+.12,.35)*(1-sm(t,s.how-.05,.2)); s.title(c,["*It fits!*"],250,150,min(1,a),max(.01,a))
        off=1-sm(t,s.size-.25,.25); a=e(t,s.was,.25)*off; b=e(t,s.minus,.25)*off; g=e(t,s.n64,.25)*off; 
        if a>0:
            L=[("6 × 12",a,"#FFFFFF")]+([(" − 8",b,RED)] if b>0 else [])+([(" = 64",g,YEL)] if g>0 else []); w=sum(tw(q,112)*k for q,k,_ in L); X=540-w/2
            for q,k,col in L: text(c,q,X,235,112,col,k,800,"l",out=11); X+=tw(q,112)*k
        g=pop(t,s.n88-.05,.35)*off; s.title(c,["64 = *8 × 8*"],375,112,min(1,g),max(.01,g))
        s.title(c,["right size,"],235,104,e(t,s.size,.25)); s.title(c,["*wrong shape*"],350,104,e(t,s.shape+.35,.25))
        i=int((t-s.n64)/.012) if s.n64<=t<s.n64+.9 else -1
    def sounds(s):
        o=[(s.long,"thud",80.,.7,0),(s.narrow,"thud",80.,.7,0),(s.hole,"thud",80.,.8,0),(s.nohole+.02,"thud",70.,.8,0),(s.fits+.28,"thud",52.,1.,0),(s.fits+.30,"soft",note(5),.4,0)]
        for a in(s.snips,s.snips+.38): o+=[(a+.05,"clack",2600.,.6,.3),(a+.17,"clack",1900.,.8,.3)]
        for a in(s.s1,s.s2):
            for i in range(4): o+=[(a+.34+.17*i,"clack",2600.,.55,-.4 if a==s.s1 else .4),(a+.42+.17*i,"clack",1900.,.7,-.4 if a==s.s1 else .4)]
        o+=[(s.up-.1+.09*i,"mar",note(5+i),.45,0) for i in range(5)]+[(s.over-.05+.09*i,"mar",note(10+i),.45,-.2) for i in range(4)]+[(s.nohole+.05,"bell",note(12),.4,0),(s.nohole+.15,"bell",note(14),.35,0)]
        o+=[(s.n64+.013*i,"mar",note(4+i//6),.16,math.sin(i)*.6) for i in range(64)]+[(s.n88+.09*i,"bell",note(10+2*i),.32,0) for i in range(3)]+[(s.night+.12,"clack",700.,.9,.5)]
        t=s.night+.5
        while t<s.total-.1: o+=[(t+.045*i,"tick",4300.,.10,.5-.05*i) for i in range(4)]; t+=.52      # crickets
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.yes-.1,"whoosh"),(s.yes+.02,"ding"),(s.slide,"whoosh"),(s.fits-.4,"whoosh")]
if __name__=="__main__": S69(D).cli()
