"""A broom balances on a finger. Saw it in two at that point: the short piece with the brush is heavier."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
# check: 200 g, middle at 45 cm = 300 g, middle at 30 cm (handle 120 cm with 2.22 g per cm: 90 cm on the long side, 30 cm on the short side; straw 233 g, middle at 34.3 cm)
L_=200/90; assert abs(L_*30+233.3-300)<.1 and abs(L_*90*45-(L_*30*15+233.3*34.29))<2
class S190(Real):
    SUBT="brush"; SUBD=.5; FY=0; HOLD={"a":1.5,"w":.75,"x":1.5}
    BEATS=dict(now=("q","Now"),sawit=("q","saw"),there=("q","right there"),which=("q","Which"),short=("a","The short"),brush=("a","with the"),bal=("w","Balance"),times=("w","It's weight"),dist=("w","distance"),handle=("w","The handle"),far=("w","reaches"),itw=("x","It works"),sit=("x","Sit"),twice=("x","twice"),lift=("x","you can lift"),heavy=("x","twice as heavy"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Saw it where it balances:","which piece is *heavier?*"],185,86,-1,s.go-.05); s.timer(c,t,372)
        T(["The *short* one!"],205,130,s.short-.05,s.bal-.35,1); T(["Not *equal* weight:"],205,112,s.bal-.1,s.times-.12); T(["*Weight × distance*"],205,112,s.times-.05,s.itw-.4,1)
        T(["On a *seesaw*, too"],205,112,s.itw-.1,s.sit-.15); T(["*2x* as far out","lifts *2x* the weight"],185,110,s.sit,s.total+1)
        q=pop(t,s.which+.25,.25)*(1-sm(t,s.go-.02,.1))
        for k,d in(("ha",1),("hb",1)):
            if k in s._A and q>0: x,y=A(k); s.tagp(c,"?",x+d*92,y,70,"#FFFFFF",q)
        q=1-sm(t,s.bal-.35,.12)
        for k,n,d in(("ha","200 g",1),("hb","300 g",-1)):
            if k in s._A: x,y=A(k); s.tagp(c,n,x-(140 if d>0 else 0),y+(0 if d>0 else 185),60,YEL if d<0 else "#FFFFFF",pop(t,s.brush+.15,.3)*q)
        if "ma" in s._A and s.bal<t<s.itw-.05:
            (xa,ya),(xb,yb),(xc,yc)=A("ma"),A("mb"),A("cut"); z=1-sm(t,s.itw-.4,.15); g=e(t,s.times-.05,.3)*z
            if g>0:
                k=.5-.5*math.cos(min(1,max(0,(t-s.times)/.35))*math.pi); s.arrow(c,xa,ya+14,xa,ya+14+135*k,"#FFFFFF",g,20); s.arrow(c,xb,yb+14,xb,yb+14+202*k,YEL,g,26); s.tagp(c,"200 g",xa,ya+205,52,"#FFFFFF",pop(t,s.times+.1,.25)*z); s.tagp(c,"300 g",xb,yb+275,52,YEL,pop(t,s.times+.1,.25)*z)
            g=e(t,s.dist-.15,.3)*z
            if g>0:
                Y=min(ya,yb,yc)-130
                for x1,n,col,b in((xa,"45 cm","#FFFFFF",0),(xb,"30 cm",YEL,.12)):
                    u=min(1,max(0,(t-s.dist+.1-b)/.4)); X=xc+(x1-xc)*u; d=1 if x1>xc else -1; p=P(col,g,8); c.drawLine(xc+6*d,Y,X,Y,p); c.drawLine(X,Y-20,X,Y+20,p); c.drawLine(xc+6*d,Y-20,xc+6*d,Y+20,p); s.tagp(c,n,(xc+x1)/2,Y-58,50,col,pop(t,s.dist+b,.25)*z)
            g=pop(t,s.far-.1,.3)*z; s.tagp(c,"200 × 45 = 300 × 30",540,min(ya,yb,yc)-310,58,"#35D07F",g)
        if "s" in s._A and t>s.itw:
            (x0,y0),(x1,y1),(x2,y2)=A("d0"),A("d1"),A("d2"); g=pop(t,s.sit-.5,.25)
            s.tagp(c,"1x",A("s")[0],A("s")[1]+118,46,"#FFFFFF",pop(t,s.itw+.45,.25)); s.tagp(c,"2x",A("b")[0],A("b")[1]+148,54,YEL,pop(t,s.itw+.6,.25))
    def sounds(s):
        o=[(.06,"clack",620.,.6,.2),(.30,"clack",760.,.25,.2),(s.now+.30,"clack",500.,.5,0.)]; c0,c1=s.now+.42,s.there+.38; n=int((c1-c0)/.116)
        o+=[(c0+.116*i,"soft",(880.,740.)[i%2],.30,.15) for i in range(n)]+[(c1,"clack",420.,.8,.1),(c1+.9,"bell",note(3),.3,-.4),(c1+.95,"bell",note(5),.3,.4)]
        o+=[(s.go+.25,"thud",150.,.6,.4),(s.brush,"mar",note(7),.5,.3),(s.brush+.12,"mar",note(9),.4,.3)]
        o+=[(s.bal+.35,"clack",620.,.5,.2),(s.times,"mar",note(5),.45,0.),(s.dist,"mar",note(7),.45,-.3),(s.dist+.12,"mar",note(7),.45,.3),(s.far,"bell",note(9),.4,0.)]
        o+=[(s.itw+.10,"thud",140.,.7,0.),(s.sit+.55,"thud",170.,.7,-.5),(s.sit+.95,"soft",440.,.4,.3),(s.lift,"mar",note(8),.5,.3),(s.lift+.12,"mar",note(10),.4,.3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(.01,"whoosh"),(s.now,"whoosh"),(s.there+.50,"whoosh"),(s.short-.05,"ding"),(s.bal-.25,"whoosh"),(s.itw-.16,"whoosh"),(s.sit+.05,"whoosh")]
if __name__=="__main__": S190(D).cli()
