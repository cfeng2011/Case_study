"""How much can you write with one single pencil? A whole novel."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; CY="#8DEBFA"
class S245(Real):
    BEATS=dict(ten_=("q","Ten pages"),note_=("q","A whole notebook"),a_=("a","A whole novel"),penn=("w","In Pennsylvania"),vol=("w","volunteers"),copi=("w","copied"),just=("w","with just one"),hund=("w","one hundred thousand"),stub=("x","And there was"),ever=("x","So every time"),lose=("x","you lose a whole"))
    HOLD={"q":1.62,"a":1.15,"w":1.35,"x":2.0}; SUBT="a_"; SUBD=-.3; DISP=()
    def words(s,t): a=s.b["copi"]; b=s.b["hund"]+1.15; return int(round(100388*max(0.,min(1.,(t-a)/(b-a)))**1.6))
    def draw(s,c,t):
        s.shade(c,0,430,.55); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["How much can","*one pencil* write?"],196,106,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.25)*off(s.penn-.2); s.title(c,["*A whole novel!*"],236,122,min(1,g),.8+.2*g)
        s.title(c,["*26* volunteers,","*1* pencil"],196,112,e(t,s.penn,.25)*off(s.copi-.06)); k=s.words(t); g=e(t,s.copi,.2)*off(s.stub-.1); big=pop(t,s.hund+1.15,.3); s.title(c,[f"*{k:,}*","words"],200,132+12*(big if t<s.stub else 1)*(t>s.hund+1.15),g)
        s.title(c,["And still","*a stub* left!"],196,118,e(t,s.stub,.25)*off(s.ever-.06)); s.title(c,["Lose a pencil =","*lose a book!*"],196,108,e(t,s.ever,.25))
        for T,T2,w,k in((s.ten_,s.note_-.08,"10 pages?","top"),(s.note_,s.a_-.1,"a notebook?","top")):
            g=pop(t,T,.3)*off(T2); x,y=A(k); g>0 and s.tagp(c,w,x-20,y-40,66,YEL,min(1,g),DARK)
    def sounds(s):
        rg=random.Random(5); EW=s.hund+1.15; wr=lambda a,b,d,v:[(x,"tick",rg.uniform(1500,2600),v*(.6+.4*rg.random()),.2+.3*math.sin(x*2)) for x in np.arange(a,b,d)]; o=wr(.05,s.cd,.085,.16)+wr(s.cd,s.go,.2,.12)+[(s.ten_,"mar",note(6),.3,0),(s.note_,"mar",note(8),.3,0)]+[(s.note_+.11*i,"soft",note(1+i%3),.16,.3) for i in range(10)]
        o+=[(s.a_+.32,"thud",75.,1.,-.4),(s.a_+.33,"wood",150.,.9,-.4),(s.a_+.5,"bell",note(11),.34,0)]+wr(s.copi,EW,.05,.16)+[(s.copi+.14*i,"soft",note(1+i%4),.15,.3) for i in range(int((EW-s.copi)/.14))]+[(s.copi+k*(EW-s.copi)/16,"mar",note(1+k*.75//1),.20,0) for k in range(16)]+[(EW,"bell",note(13),.4,0),(EW+.12,"bell",note(15),.3,0)]+[(s.hund+.9+.05*i,"wood",170.+15*i,.28,-.4+.11*i) for i in range(8)]
        return o+[(s.stub+.2,"wood",420.,.6,0),(s.stub+.5,"bell",note(9),.3,0),(s.ever,"soft",note(4),.3,0)]+[(s.lose-.05+.07*i,"wood",300.+20*(i%2),.35,0) for i in range(10)]+[(s.lose+1.0,"clack",900.,.5,0),(s.lose+1.35,"thud",70.,1.,-.4),(s.lose+1.36,"wood",140.,.8,-.4),(s.lose+1.6,"bell",note(3),.3,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.penn-.35,"whoosh"),(s.stub-.3,"whoosh"),(s.ever,"whoosh"),(s.lose+.45,"whoosh")]
import random
if __name__=="__main__": S245(D).cli()
