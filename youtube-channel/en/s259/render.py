"""Open a zip tie without cutting it"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"
class S259(Real):
    BEATS=dict(way=("q","Way too"),can=("q","Can you"),wit=("q","without"),a_=("a","Yes"),loo=("w","Look inside"),ton=("w","tiny tongue"),fwd=("w","Pull the strap"),clk=("w","and it clicks"),bak=("w","Pull it back"),dig=("w","and the tongue"),har=("w","The harder"),tig=("w","the tighter"),don=("w","So don't"),lif=("w","Lift the"),sli=("w","and the strap"),inv=("x","Zip ties"),fif=("x","nineteen"),air=("x","For air"))
    HOLD={"q":1.62,"a":1.0,"w":1.0,"x":2.3}; SUBT="a_"; SUBD=-.1; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; C2,C3,C4=s.loo-.14,s.sli+.72,s.inv-.14
        s.title(c,["Open it *without*","*cutting?*"],196,116,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(C2-.06); s.title(c,["*Yes!*"],240,170,min(1,g),.8+.2*g)
        s.title(c,["Look *inside* the head"],236,98,e(t,s.loo,.2)*off(s.ton-.14)); g=pop(t,s.ton,.25)*off(s.fwd-.14); s.title(c,["A tiny *tongue!*"],236,116,min(1,g),.8+.2*g)
        g=pop(t,s.ton+.1,.25)*off(s.fwd-.1)
        if g>0 and "pa" in s._A: x,y=A("pa"); q=9*math.sin(t*7); s.arrow(c,x+230+q,y-230-q,x+40+q,y-40-q,YEL,min(1,g),24)
        s.title(c,["Forward:","*click, click!*"],196,120,e(t,s.fwd,.2)*off(s.bak-.14)); s.title(c,["Back:","*it bites!*"],196,124,e(t,s.bak,.2)*off(s.har-.14))
        s.title(c,["Pull harder:","*locks tighter!*"],196,116,e(t,s.har,.2)*off(s.don-.14)); s.title(c,["So *don't pull!*"],236,116,e(t,s.don,.2)*off(s.lif-.14)); s.title(c,["Lift the tongue","*with a pin*"],196,110,e(t,s.lif,.2)*off(s.sli-.14))
        if C2<=t<C3:
            g=pop(t,s.fwd+.05,.25)*off(s.bak-.12)
            if g>0: x,y=A("sr"); q=14*math.sin(t*9); s.arrow(c,x-170+q,y,x+170+q,y,"#35E08A",min(1,g),30)
            g=pop(t,s.bak+.05,.25)*off(s.don-.02)
            if g>0: k=1+.38*sm(t,s.har,1.2); x,y=A("st"); q=10*math.sin(t*(9+9*(t>s.har))); s.arrow(c,x+150*k+q,y,x-150*k+q,y,RD,min(1,g),26*k)
        g=pop(t,s.sli+.05,.25)*off(C4-.06); s.title(c,["*Right out!*"],240,140,min(1,g),.8+.2*g)
        s.title(c,["Zip ties:","*invented in 1958*"],196,104,e(t,s.inv,.2)*off(s.air-.13)); g=pop(t,s.air,.25); s.title(c,["For the wires","*in airplanes!*"],196,116,min(1,g),.8+.2*g)
    def zips(s):
        """the clicks of the tie when it is pulled: fast first, slow at the end"""
        return [.95*(1-(1-k/26)**(1/1.8)) for k in range(27)]
    def sounds(s):
        rg=random.Random(4); o=[(.01+x,"clack",980+14*i+40*rg.random(),.42,.35) for i,x in enumerate(s.zips())]+[(.97,"thud",120.,.5,0),(1.0,"wood",240.,.5,0),(s.can+.1,"soft",note(4),.3,0),(s.cd,"bell",note(3),.2,0),(s.cd+.35,"wood",150.,.35,0),(s.cd+1.25,"wood",140.,.35,0)]
        o+=[(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2),(s.ton,"mar",note(6),.36,0)]; n=4; g=(s.bak-.10-s.fwd)/n
        o+=[(s.fwd+g*(k+.915),"clack",640.,.95,.1) for k in range(n)]+[(s.fwd+g*(k+.915),"tick",2100.,.5,.1) for k in range(n)]+[(s.bak+.06,"thud",130.,.8,-.1),(s.bak+.07,"clack",300.,.8,-.1),(s.dig+.05,"wood",120.,.6,0)]
        x=s.har; 
        while x<s.don-.05: o.append((x,"wood",105+30*(x-s.har),.26+.14*(x-s.har)/(s.don-s.har),0)); x+=.085
        return o+[(s.don,"soft",note(3),.3,0),(s.lif+.55,"tick",1700.,.5,.3),(s.lif+.85,"clack",900.,.6,.1),(s.lif+.95,"bell",note(8),.28,0)]+[(s.sli+.05+.05*i,"tick",1500+40*i,.20,.2-.05*i) for i in range(11)]+[(s.sli+.72+.28,"clack",500.,.6,0),(s.sli+1.02,"bell",note(9),.34,-.2),(s.sli+1.14,"bell",note(13),.30,.2)]+[(s.sli+.72+.66+.42*i,"wood",170.-10*i,.4,0) for i in range(3)]+[(s.fif-.25+.30*i+.07*j,"clack",900+30*j,.32,-.4+.4*i) for i in range(3) for j in range(4)]+[(s.fif-.25+.30*i+.24,"mar",note(5+2*i),.36,-.4+.4*i) for i in range(3)]+[(s.air+.05,"bell",note(11),.34,0),(s.air+.19,"bell",note(14),.28,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.loo-.14,"whoosh"),(s.sli+.0,"whoosh"),(s.sli+.72,"whoosh"),(s.inv-.14,"whoosh")]
if __name__=="__main__": S259(D).cli()
