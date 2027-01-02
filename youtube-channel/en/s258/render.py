"""Which key opens the lock?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#35E08A"; BL="#8FD0FF"; PK="#FF9AC0"
LV=(2,4,1,5,3)
class S258(Real):
    BEATS=dict(whi=("q","Which one"),la=("q","A, B"),lb=("q","B, or"),lc=("q","C?"),a_=("a","It's"),loo=("w","A looks"),bac=("w","but it's"),wat=("w","Watch"),lon=("w","A long"),dee=("w","deep cut"),sho=("w","A short"),sha=("w","shallow one"),now=("w","Now they"),sam=("w","at the same"),tur=("w","and the lock"),ide=("x","The idea"),fou=("x","four thousand"),egy=("x","In ancient"),woo=("x","they made"))
    HOLD={"q":2.0,"a":1.0,"w":.95,"x":2.3}; SUBT="a_"; SUBD=-.1; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; C2,C3=s.tur-.30,s.ide-.14
        s.title(c,["Which key","*opens* the lock?"],196,112,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        for k,T0,col in(("A",s.la,PK),("B",s.lb,"#C9ABFF"),("C",s.lc,YL)):
            g=pop(t,.30+.12*"ABC".index(k),.25)*off(s.loo-.05)
            if g>0 and t<C2 and k in s._A: x,y=A(k); u=(t-T0)/.36; b=1+.28*(4*u*(1-u) if 0<u<1 else 0); s.tagp(c,k,x,y,64,col,min(1,g)*b,DARK)
        g=pop(t,s.a_,.25)*off(s.loo-.14); s.title(c,["It's *C!*"],236,150,min(1,g),.8+.2*g)
        if t<C2 and "C" in s._A:
            g=pop(t,s.a_+.05,.25)*off(s.loo-.05)
            if g>0: x,y=A("C"); s.markp(c,True,x+4,y-6,min(1,g),17,46)
        s.title(c,["*A* looks right…"],236,116,e(t,s.loo,.2)*off(s.bac-.16)); g=pop(t,s.bac+.28,.25)*off(s.wat-.14); s.title(c,["…but it's","*backwards!*"],196,120,min(1,g),.8+.2*g)
        if t<C2:      # where the pins stop: above or below the line
            g=pop(t,s.loo+1.52,.25)*off(s.wat-.45)
            if g>0: [s.markp(c,False,*A(f"p{i}"),min(1,g),13,34) for i,l in enumerate(LV) if l!=3]
            g=pop(t,s.sam-.25,.25)*off(C2-.1)
            if g>0: [s.markp(c,True,*A(f"p{i}"),min(1,pop(t,s.sam-.25+.07*i,.22)),13,34) for i in range(5)]
            for i,T0,T1,T2 in((3,s.lon,s.dee,s.sho-.12),(2,s.sho,s.sha,s.now-.10)):
                g=pop(t,T0+.05,.22)*off(T2)
                if g>0: x,y=A(f"m{i}"); s.arrow(c,x-6,y-330+10*math.sin(7*t),x-6,y-120+10*math.sin(7*t),YEL,min(1,g),20)
                g=pop(t,T1,.22)*off(T2)
                if g>0: x,y=A(f"t{i}"); s.arrow(c,x,y+330-10*math.sin(7*t),x,y+(62 if i==3 else 72)-10*math.sin(7*t),BL,min(1,g),20)
        s.title(c,["*Watch* the pins!"],236,112,e(t,s.wat,.2)*off(s.lon-.14)); s.title(c,["Long pin:","*deep cut*"],196,120,e(t,s.lon,.2)*off(s.sho-.14)); s.title(c,["Short pin:","*shallow cut*"],196,120,e(t,s.sho,.2)*off(s.now-.14)); s.title(c,["All at the","*same line!*"],196,120,e(t,s.now,.2)*off(C2-.06))
        g=pop(t,s.tur+.62,.25)*off(C3-.05); s.title(c,["*Open!*"],240,160,min(1,g),.8+.2*g)
        g=pop(t,s.fou,.25)*off(s.egy-.12); s.title(c,["*4,000* years old!"],236,112,min(1,g),.8+.2*g); g=e(t,s.egy,.2); s.title(c,["Ancient Egypt:","*made of wood!*"],196,112,g)
    def sounds(s):
        rg=random.Random(5); o=[(.10+.11*i,"tick",1900+120*i,.34,-.2+.1*i) for i in range(5)]+[(.34+.11*i,"clack",620.+30*i,.30,-.2+.1*i) for i in range(5)]+[(s.la,"mar",note(4),.36,-.3),(s.lb,"mar",note(6),.36,0),(s.lc,"mar",note(8),.36,.3),(s.cd,"bell",note(3),.2,0),(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2)]
        o+=[(s.loo+.62+.085*i,"clack",700+60*rg.random(),.34,-.3+.06*i) for i in range(9)]+[(s.loo+1.47,"thud",120.,.6,-.1)]+[(s.loo+1.55+.07*i,"clack",330.,.5,-.2) for i in range(5)]+[(s.loo+2.10+.07*i,"clack",330.,.5,-.2) for i in range(4)]+[(s.loo+1.52,"mar",note(0),.42,0)]
        o+=[(s.wat+.20+.095*i,"clack",760+50*rg.random(),.34,-.3+.06*i) for i in range(11)]+[(s.wat+1.27,"thud",150.,.5,-.1),(s.lon+.05,"mar",note(3),.34,.2),(s.dee,"mar",note(1),.36,.2),(s.sho+.05,"mar",note(5),.34,0),(s.sha,"mar",note(8),.36,0)]+[(s.sam-.25+.07*i,"mar",note(4+i),.36,-.2+.1*i) for i in range(5)]
        T=s.tur+.10; o+=[(T+.02+.09*i,"tick",1300+90*i,.45,0) for i in range(5)]+[(T+.50,"clack",520.,.95,0),(T+.51,"thud",170.,.7,0),(T+.56,"bell",note(8),.34,0),(T+.68,"bell",note(11),.32,.2),(T+.80,"bell",note(15),.28,-.2)]
        C3=s.ide-.14; return o+[(C3+.28+.13*i,"wood",190.+14*i,.6,-.2+.2*i) for i in range(3)]+[(s.fou,"bell",note(5),.32,0),(s.egy+.02,"wood",150.,.4,-.3),(s.egy+.36,"wood",230.,.55,0),(s.woo-.12,"wood",120.,.5,0),(s.woo+.10,"wood",130.,.45,0),(s.woo+.32,"wood",125.,.45,-.1),(s.woo+.58,"thud",120.,.7,-.2),(s.woo+.64,"bell",note(11),.3,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.loo-.02,"whoosh"),(s.wat-.45,"whoosh"),(s.tur-.30,"whoosh"),(s.ide-.14,"whoosh")]
if __name__=="__main__": S258(D).cli()
