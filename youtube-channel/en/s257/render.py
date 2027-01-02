"""The little arrow at the gas gauge"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; GR="#46D58C"
class S257(Real):
    BEATS=dict(you=("q","You're at"),gas=("q","Is your gas cap"),lef=("q","on the left"),rgt=("q","or on the right"),tel=("q","Your car is"),whe=("q","Where"),a_=("a","The little"),nex=("w","Right next"),poi=("w","It points to"),des=("w","A designer"),idea=("w","had the idea"),wro=("w","He had picked"),soa=("w","and he got"),mem=("x","So he wrote"),wor=("x","And now it's"))
    HOLD={"q":1.62,"a":1.15,"w":.9,"x":2.3}; SUBT="a_"; SUBD=-.1; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; C2,C3,C4,C5=s.poi-.14,s.des-.14,s.mem-.14,s.wor-.14
        s.title(c,["Gas cap:","*left or right?*"],196,118,e(t,1.36,.2)*off(s.tel-.14)); s.title(c,["Your car *tells* you!","Where?"],196,106,e(t,s.tel,.2)*off(s.go-.02)); s.timer(c,t,372)
        for k,T0,x,d in(("left?",s.lef,170,-1),("right?",s.rgt,900,1)):
            g=pop(t,T0+.05,.25)*off(s.tel-.1)
            if g>0: X,Y=s.upr(x,640); s.tagp(c,k,X,Y,70,"#FFFFFF",min(1,g),DARK); X,Y=s.upr(x,775); s.arrow(c,X-d*70,Y,X+d*70,Y,YEL,min(1,g),20)
        g=pop(t,s.a_,.25)*off(s.nex-.12); s.title(c,["The little *arrow!*"],236,116,min(1,g),.8+.2*g)
        g=e(t,s.a_+.55,.25)*off(C2-.06)
        if g>0 and "fa" in s._A: x,y=A("fa"); q=9*math.sin(t*7); s.arrow(c,x+10-q,y+330+q,x+10-q,y+150+q,YEL,g,24)
        s.title(c,["Right next to","the tiny *gas pump*"],196,104,e(t,s.nex,.2)*off(C2-.06)); s.title(c,["It points to","*the gas cap!*"],196,116,e(t,s.poi,.2)*off(C3-.06))
        g=pop(t,s.poi+1.5,.25)*off(C3-.05)
        if g>0: x,y=A("cap"); s.markp(c,True,x-20,y-130,min(1,g),20,54)
        s.title(c,["A designer","*at Ford*"],196,120,e(t,s.des,.2)*off(s.idea+.55)); g=pop(t,s.idea+.72,.25)*off(s.wro-.14); s.title(c,["*1986*"],240,170,min(1,g),.8+.2*g)
        s.title(c,["Oops:","*wrong side!*"],196,122,e(t,s.wro,.2)*off(s.soa-.14)); g=pop(t,s.soa,.25)*off(C4-.06); s.title(c,["Soaked","*in the rain!*"],196,122,min(1,g),.8+.2*g)
        g=pop(t,s.wro+.95,.25)*off(s.soa+.2)
        if C3<=t<C4 and g>0: x,y=A("pump"); s.markp(c,False,x-20,y-40,min(1,g),20,54)
        s.title(c,["So he wrote","*a memo*"],196,120,e(t,s.mem,.2)*off(C5-.06)); g=pop(t,s.wor,.25); s.title(c,["Now it's *all over*","*the world!*"],196,112,min(1,g),.8+.2*g)
    def sounds(s):
        rg=random.Random(8); C2,C3,C4,C5=s.poi-.14,s.des-.14,s.mem-.14,s.wor-.14; o=[(.06*i,"wood",64.-1.2*i,.30-.013*i,0) for i in range(17)]+[(.85,"bell",note(8),.28,0),(1.0,"bell",note(5),.28,0),(s.lef+.05,"mar",note(5),.38,-.5),(s.rgt+.05,"mar",note(8),.38,.5),(s.tel+.1,"soft",note(6),.36,0),(s.whe,"mar",note(10),.36,0),(s.cd,"bell",note(3),.2,0)]
        o+=[(s.a_,"bell",note(9),.36,0),(s.a_+.14,"bell",note(13),.28,-.2)]+[(s.a_+.6+.785*i,"soft",note(11),.22,-.2) for i in range(5)]
        o+=[(s.poi+.05,"mar",note(7),.34,-.3),(s.poi+.75,"clack",760.,.45,-.4),(s.poi+1.45,"thud",140.,.6,-.4),(s.poi+1.5,"bell",note(11),.32,-.3)]
        x=s.des+.1
        while x<C4: k=.55 if x<s.wro-.2 else 1.; o.append((x,"tick",2400+2700*rg.random(),(.04+.05*rg.random())*k,rg.uniform(-.8,.8))); x+=.030/k
        o+=[(s.idea+.72,"bell",note(6),.32,0),(s.des+1.3,"clack",700.,.4,-.3),(s.wro+.1,"mar",note(2),.4,0)]+[(s.wro+.15+.11*i,"wood",230-9*i,.32,.4-.13*i) for i in range(7)]+[(s.wro+.95,"mar",note(0),.42,.4)]+[(s.soa+.1+.17*i,"soft",260+70*(i%3),.24,-.4) for i in range(12)]
        o+=[(C4+.1+.085*i,"tick",1500+500*(i%3),.20,-.2) for i in range(int((s.mem+.85-C4)/.085))]+[(s.mem+.88,"bell",note(10),.34,-.1)]
        return o+[(C5+.10*i,"mar",note(4+i),.32,-.6+.15*i) for i in range(9)]+[(s.wor+1.2,"bell",note(13),.32,0),(s.wor+1.34,"bell",note(15),.26,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.a_-.1,"whoosh"),(s.poi-.14,"whoosh"),(s.des-.14,"whoosh"),(s.mem-.14,"whoosh"),(s.wor-.14,"whoosh")]
if __name__=="__main__": S257(D).cli()
