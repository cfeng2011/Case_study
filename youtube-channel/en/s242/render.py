"""A pencil right through a bag of water: how much spills out?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; CY="#8DEBFA"
class S242(Real):
    BEATS=dict(strt=("q","straight through"),spil=("q","How much"),a_=("a","Not a single"),chai=("w","The plastic is"),side=("w","The pencil pushes"),hug=("w","and they hug"),past=("w","no water"),one=("x","One more"),nopr=("x","No problem"),seve=("x","Seven pencils"),dry=("x","still dry"),dont=("x","Just don't"))
    HOLD={"q":1.62,"a":1.05,"w":.85,"x":2.6}; SUBT="a_"; SUBD=.1; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.40); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Straight through","*a bag of water*"],196,106,e(t,1.36,.2)*off(s.spil-.06)); s.title(c,["How much","*spills out?*"],196,118,e(t,s.spil,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_+.1,.25)*off(s.chai-.2); s.title(c,["*Not one drop!*"],236,124,min(1,g),.8+.2*g)
        s.title(c,["Plastic =","*long chains*"],196,116,e(t,s.chai,.25)*off(s.side-.06)); s.title(c,["The pencil","pushes them *aside* …"],196,98,e(t,s.side,.25)*off(s.hug-.06)); s.title(c,["… and they","*hug it tight!*"],196,112,e(t,s.hug,.25)*off(s.one-.12))
        s.title(c,["*One more?*"],236,124,e(t,s.one,.2)*off(s.seve-.06)); g=pop(t,s.seve,.25)*off(s.dont-.08); s.title(c,["7 pencils,","*0 drops!*"],196,118,min(1,g),.8+.2*g); g=pop(t,s.dont,.25); s.title(c,["Just don't","*pull them out!*"],196,112,min(1,g),.8+.2*g)
    def sounds(s):
        po=lambda T,i:[(T,"wood",300.+40*i,.9,.1),(T+.02,"soft",note(3+i),.34,.1),(T+.10,"wood",240.+40*i,.7,-.2)]; G=[s.a_,s.one+.05]+[s.one+.55+(i-2)*(s.seve+.35-s.one-.55)/4 for i in range(2,6)]+[s.seve+.42]; P0=s.dont+.62; rg=random.Random(4)
        o=[(.25+.5*i,"soft",note(2+2*(i%4)),.22,0) for i in range(5)]+[(s.strt,"bell",note(4),.2,0),(s.spil,"bell",note(7),.26,0)]
        for i,T in enumerate(G): o+=po(T+(.06 if i else .02),i)
        o+=[(s.a_+.35,"bell",note(11),.34,0),(s.a_+1.27,"wood",150.,.35,0),(s.a_+1.67,"wood",150.,.35,0),(s.chai,"bell",note(5),.2,0)]+[(s.side+.12*i,"soft",note(3+i),.20,-.2+.05*i) for i in range(9)]+[(s.hug,"mar",note(8),.34,0),(s.hug+.14,"mar",note(10),.34,0),(s.past,"bell",note(9),.26,0),(s.dry,"bell",note(12),.34,0),(s.dont,"bell",note(3),.3,0)]
        o+=[(P0+.05*i,"clack",620.+50*i,.6,-.3+.1*i) for i in range(7)]+[(P0+.45,"thud",120.,.8,0)]+[(P0+.45+.045*i,"tick",rg.uniform(1500,3200),.20,rg.uniform(-.4,.4)) for i in range(50)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.chai-.25,"whoosh"),(s.past+.82,"whoosh"),(s.dont+.55,"whoosh")]
import random
if __name__=="__main__": S242(D).cli()
