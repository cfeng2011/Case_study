"""Hang the Mona Lisa on two nails so that she falls if either one is pulled out."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S183(Real):
    SUBT="fall1"; SUBD=.9; BY=306; HOLD={"a":1.25,"b":.95,"w":1.1,"v":1.0,"x":1.4}
    BEATS=dict(hang_=("q","Hang a painting"),either=("q","But if"),must=("q","it must"),how=("q","How"),norm=("a","Normally"),other=("a","the other"),wind=("b","So wind"),r1=("b","Around the red"),b1=("b","around the blue"),r2=("b","Then back"),b2=("b","and back around"),pullr=("w","Now pull"),red=("w","the red one"),fall1=("w","it falls"),pb=("v","And if"),blue=("v","the blue one"),fall2=("v","It falls"),x3=("x","Can you"),three=("x","three nails"))
    def __init__(s,d):
        super().__init__(d); s.b["b2e"]=s.b["b2"]+1.42; s.UI+=[(s.wind-.3,"whoosh"),(s.b2e,"whoosh"),(s.pb-.35,"whoosh"),(s.x3-.3,"whoosh")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Pull out *either* nail:","it must *fall!*"],185,104,-1,s.go-.1); s.timer(c,t,372)
        for k,n in(("red",0),("blue",1)): x,y=A(k); s.tagp(c,"nail %d"%(n+1),x,y+118,50,"#FFFFFF",pop(t,s.hang_+.75+.15*n,.22)*(1-sm(t,s.either-.05,.15)))
        T(["Normally, it hangs","on the *other* nail"],185,98,s.norm,s.wind-.1); T(["*Wind the string!*"],205,124,s.wind,s.r1-.08,1)
        for k,w,a,b in((1,"around red",s.r1,s.b1),(2,"around blue",s.b1,s.r2),(3,"*back* around red",s.r2,s.b2),(4,"*back* around blue",s.b2,s.pullr)): T(["%d. %s"%(k,w)],205,112,a,b-.08)
        T(["Pull out the *red* one ..."],205,92,s.pullr,s.fall1-.14); T(["*It falls!*"],205,150,s.fall1,s.pb-.1,1); T(["Pull out the *blue* one ..."],205,90,s.pb,s.fall2-.14); T(["*It falls, too!*"],205,138,s.fall2,s.x3-.1,1)
        T(["Can you do it","with *3 nails?*"],185,116,s.x3,s.total+1)
    def sounds(s):
        pl=lambda a: [(a-.04,"wood",520.,.7,0.),(a-.01,"mar",note(9),.3,0.)]; cr=lambda a: [(a+1.27,"thud",70.,.9,0.),(a+1.30,"wood",190.,.8,-.2),(a+1.37,"wood",260.,.6,.3),(a+1.47,"wood",150.,.5,0.)]
        o=[(s.either+.55,"wood",430.,.4,-.5),(s.either+.85,"wood",470.,.4,.5)]+pl(s.norm+.38)+[(s.norm+.82,"thud",120.,.4,.3)]
        for j,(a,n) in enumerate(((s.r1,3),(s.b1,5),(s.r2,7),(s.b2,9))): o+=[(a+.05+.09*i,"soft",note(n)*2**(i/14),.17,(-.4,.4,-.4,.4)[j]) for i in range(9)]
        return o+[(s.b2e+.45,"bell",note(11),.28,0.)]+pl(s.red)+cr(s.red)+pl(s.blue)+cr(s.blue)+[(s.three-.05,"thud",150.,.45,0.),(s.three,"mar",note(8),.3,0.)]
if __name__=="__main__": S183(D).cli()
