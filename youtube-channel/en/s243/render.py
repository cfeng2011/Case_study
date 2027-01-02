"""A sharp pencil on its tip: can it stand?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"
class S243(Real):
    BEATS=dict(tip_=("q","stand on its tip"),alls=("q","All by itself"),a_=("a","Yes"),forks=("a","two forks"),heav=("w","The forks are"),low=("w","and they hang"),bala=("w","Now the balance"),belo=("w","below the tip"),lean=("w","So when"),back_=("w","the weight swings"),stan=("x","It isn't"),hang=("x","It's hanging"),push=("x","Give it"),danc=("x","and it dances"))
    HOLD={"q":1.62,"a":1.15,"w":1.0,"x":2.2}; SUBT="a_"; SUBD=.55; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.45); s.shade(c,1920,1330,.40); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Can a pencil","*stand on its tip?*"],196,104,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.2)*off(s.forks-.2); s.title(c,["*Yes!*"],236,150,min(1,g),.8+.2*g); g=pop(t,s.forks,.25)*off(s.heav-.2); s.title(c,["With *2 forks!*"],236,122,min(1,g),.8+.2*g)
        s.title(c,["Heavy, and","*hanging low*"],196,112,e(t,s.heav,.25)*off(s.bala-.06)); s.title(c,["Balance point:","*below* the tip!"],196,104,e(t,s.bala,.25)*off(s.lean-.06)); s.title(c,["It leans over …"],236,108,e(t,s.lean,.2)*off(s.back_-.16,.12)); g=pop(t,s.back_,.25)*off(s.stan-.1); s.title(c,["… and *swings back!*"],236,104,min(1,g),.8+.2*g)
        s.title(c,["It isn't standing …"],236,104,e(t,s.stan,.2)*off(s.hang-.04)); g=pop(t,s.hang,.25)*off(s.push-.06); s.title(c,["… it's *hanging!*"],236,118,min(1,g),.8+.2*g); s.title(c,["Give it *a push!*"],236,118,e(t,s.push,.2)*off(s.danc-.04)); g=pop(t,s.danc,.25); s.title(c,["*It dances!*"],236,130,min(1,g),.8+.2*g)
        g=pop(t,s.bala-.35,.3)*off(s.stan-.2,.2)
        if g>0:
            x,y=A("com"); r=38*g; c.save(); c.translate(x,y); c.drawCircle(0,0,r+9,P("#FFFFFF",1)); [c.drawArc(skia.Rect.MakeLTRB(-r,-r,r,r),90*k,90,True,P(DARK if k%2 else YEL,1)) for k in range(4)]; c.restore()
            k=pop(t,s.belo-.1,.3)*off(s.lean-.1); xt,yt=A("tip")
            if k>0: s.tagp(c,"balance point",x+(345 if x<700 else -345),y+10,50,YEL,k,DARK)
    def sounds(s):
        T2=1.72; T3=s.cd-.42; F1=s.forks-.06; PU=s.danc-.12; rg=random.Random(3); o=[(.42+.2*i,"soft",note(6-i),.24,-.1*i) for i in range(4)]+[(1.55,"wood",190.,.8,-.5),(1.66,"clack",700.,.3,-.5),(T2+.22,"wood",420.,.7,0)]+[(T2+.55+.2*i,"soft",note(6-i),.24,.1*i) for i in range(4)]+[(T2+1.75,"wood",190.,.7,.5),(T3+.24,"wood",440.,.7,0),(s.alls,"bell",note(7),.24,0)]
        o+=[(s.a_,"bell",note(9),.34,0),(F1,"clack",950.,.9,.3),(F1+.01,"thud",150.,.7,.3),(F1+.16,"clack",1050.,.9,-.3),(F1+.17,"thud",160.,.7,-.3),(F1+.5,"bell",note(12),.34,0),(s.heav,"soft",note(2),.3,0),(s.heav+.1,"soft",note(0),.3,0)]+[(s.bala-.05+.09*i,"mar",note(9-i),.26,0) for i in range(8)]+[(s.belo,"bell",note(4),.3,0)]
        o+=[(s.lean+.1*i,"soft",note(3+i),.24,.1*i) for i in range(4)]+[(s.back_+.1*i,"soft",note(6-i),.24,.3-.1*i) for i in range(4)]+[(s.hang,"bell",note(11),.34,0),(PU,"wood",260.,.9,.5)]+[(T,"mar",note([7,9,11,9,12,11,9,7][i%8]),.30,(-.2,.2)[i%2]) for i,T in enumerate(np.arange(s.danc+.30,s.total-.35,.23))]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(1.50,"whoosh"),(s.heav-.25,"whoosh"),(s.lean-.3,"whoosh")]
import random
if __name__=="__main__": S243(D).cli()
