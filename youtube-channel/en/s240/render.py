"""Truck wheels that do not touch the road: why?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; COL=("#FF9ACB","#8FC4FF","#FFE14D")
class S240(Real):
    BEATS=dict(why_=("q","Why?"),A_=("q","A:"),B__=("q","B:"),C_=("q","C:"),a_=("a","C!"),thos=("a","Those wheels"),fill=("w","Fill it up"),down=("w","and they come down"),more=("w","More wheels"),less=("w","so less weight"),save=("w","That saves"),tire=("w","and the tires"),but_=("w","But in an"),rub_=("w","they'd only"),airb=("w","So an airbag"),now_=("x","So now"),whup=("x","Wheels up"),hard=("x","There's hardly"))
    HOLD={"q":1.62,"a":1.05,"w":1.0,"x":1.9}; SUBT="thos"; SUBD=.0; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["These wheels *don't*","*touch* the road!"],196,98,e(t,1.36,.2)*off(s.why_-.06)); s.title(c,["Why?"],236,140,e(t,s.why_,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.fill-.15); s.title(c,["The truck is *empty!*"],236,100,min(1,g),.8+.2*g)
        s.title(c,["*Full* truck:","wheels down!"],196,110,e(t,s.fill,.25)*off(s.more-.06)); s.title(c,["More wheels,","*less weight* on each"],196,100,e(t,s.more,.25)*off(s.save-.06)); s.title(c,["Saves the *road*","and the *tires*"],196,108,e(t,s.save,.25)*off(s.but_-.06)); s.title(c,["Empty truck:","they'd just *wear out*"],196,98,e(t,s.but_,.25)*off(s.airb-.06)); g=pop(t,s.airb,.3)*off(s.now_-.25); s.title(c,["*Airbag!* Up they go"],236,98,min(1,g),.8+.2*g)
        s.title(c,["Now look *through*","*every truck*"],196,104,e(t,s.now_,.25)*off(s.whup-.06)); g=pop(t,s.whup,.3); s.title(c,["Wheels *up*","= almost *empty!*"],196,108,min(1,g),.8+.2*g)
        g=e(t,.15,.25)*off(s.why_-.5)
        if g>0: x,y=A("gap"); s.arrow(c,x+250,y+150,x+34,y+18,YEL,g,17)
        for i,(k,T) in enumerate((("A  broken",s.A_),("B  spares",s.B__),("C  empty",s.C_))):
            g=pop(t,T,.3)*off(s.thos-.25)
            if i<2: g*=off(s.a_,.2)
            else: g*=1+.22*pop(t,s.a_,.3)*off(s.a_+.7,.3)
            if g>0: x,y=A("o%d"%i); s.tagp(c,k,x+40,y,74*min(1.25,g),COL[i],min(1,g),DARK)
        g=pop(t,s.rub_+.1,.3)*off(s.airb-.05)
        if g>0: x,y=A("tagw"); s.tagp(c,"wears out",x-60,y-235,58,"#FF9AA2",min(1,g),DARK)
        g=pop(t,s.airb+.1,.3)*off(s.now_-.35)
        if g>0: x,y=A("bag"); s.arrow(c,x+170,y+190,x+28,y+42,"#FFFFFF",min(1,g),14); s.tagp(c,"airbag",x+200,y+232,60,"#FFFFFF",min(1,g),DARK)
    def sounds(s):
        o=[(.05,"thud",90.,.5,0),(.10,"bell",note(4),.2,0)]+[(s.why_,"bell",note(7),.24,0),(s.A_,"mar",note(3),.32,-.2),(s.B__,"mar",note(5),.32,0),(s.C_,"mar",note(7),.32,.2),(s.a_,"bell",note(12),.38,0),(s.a_+.1,"mar",note(9),.3,0)]
        o+=[(s.fill+.05*i+.42*(i>3)+.02,"clack",240.+35*(i%4),.55,-.3+.15*(i%4)) for i in range(8)]+[(s.down+.66,"thud",110.,.95,-.2),(s.down+.68,"clack",300.,.7,-.2),(s.more,"bell",note(6),.2,0),(s.less,"bell",note(8),.2,0),(s.save,"bell",note(9),.22,0),(s.but_,"soft",note(3),.3,0)]
        o+=[(x,"tick",700+90*(i%4),.13,-.2) for i,x in enumerate(np.arange(s.rub_,s.airb+.5,.07))]+[(s.airb+.45+.09*i,"soft",note(2+i),.26,0) for i in range(8)]+[(s.airb+1.2,"bell",note(11),.3,0)]
        return o+[(s.now_,"bell",note(5),.22,0),(s.now_+.7,"bell",note(9),.24,0),(s.whup,"bell",note(12),.34,0),(s.hard,"mar",note(7),.28,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.why_-.5,"whoosh"),(s.thos-.25,"whoosh"),(s.rub_-.3,"whoosh"),(s.now_-.5,"whoosh")]
if __name__=="__main__": S240(D).cli()
