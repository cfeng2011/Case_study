"""Hang the Mona Lisa on two nails so that she falls if either one is pulled out."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S183(Real):
    SUBT="b2e"; SUBD=.55; BY=306; HOLD={"a":1.1,"b":.95,"w":1.15,"x":1.4}
    BEATS=dict(pull1=("q","Pull out the red"),red=("q","red nail"),fall1=("q","and it falls"),pull2=("q","Pull out the blue"),blue=("q","blue one"),fall2=("q","falls, too"),how=("q","How did"),norm=("a","Normally"),other=("a","the other"),wind=("b","So wind"),r1=("b","Around the red"),b1=("b","around the blue"),r2=("b","Then back"),b2=("b","and back around"),pullx=("w","Now pull"),any=("w","any nail"),fallx=("w","it falls"),x3=("x","Can you"),three=("x","three nails"))
    def __init__(s,d):
        super().__init__(d); s.b["b2e"]=s.b["b2"]+1.42; s.UI+=[(s.wind-.3,"whoosh"),(s.b2e,"whoosh"),(s.pull2-.28,"whoosh"),(s.how-.42,"whoosh"),(s.x3-.3,"whoosh")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Pull out *either* nail:","it falls! *How?*"],185,104,-1,s.norm-.15); s.timer(c,t,1222)
        x=(A("red")[0]+A("blue")[0])/2; y=A("red")[1]; g=pop(t,s.how-.02,.3)*(1-sm(t,s.norm+.02,.18))
        g*=1+.75*max(0,1-abs(t-s.norm+.08)/.13)
        if g>0: s.tagp(c,"?",x,y+34,212,YEL,g)
        T(["Normally, it hangs","on the *other* nail"],185,98,s.norm,s.wind-.1); T(["*Wind the string!*"],205,124,s.wind,s.r1-.08,1)
        for k,w,a,b in((1,"around red",s.r1,s.b1),(2,"around blue",s.b1,s.r2),(3,"*back* around red",s.r2,s.b2),(4,"*back* around blue",s.b2,s.pullx)): T(["%d. %s"%(k,w)],205,112,a,b-.08)
        T(["Pull out *any* nail ..."],205,104,s.pullx,s.fallx-.14); T(["*It falls!*"],205,150,s.fallx,s.x3-.1,1)
        T(["Can you do it","with *3 nails?*"],185,116,s.x3,s.total+1)
    def sounds(s):
        pl=lambda a: [(a-.04,"wood",520.,.7,0.),(a-.01,"mar",note(9),.3,0.)]; cr=lambda a,d: [(a+d,"thud",70.,.9,0.),(a+d+.03,"wood",190.,.8,-.2),(a+d+.10,"wood",260.,.6,.3),(a+d+.20,"wood",150.,.5,0.)]
        o=pl(s.red-.10)+cr(s.red-.10,.80)+pl(s.blue-.10)+cr(s.blue-.10,.80)+[(s.how,"mar",note(4),.4,0.)]+pl(s.other-.62)+[(s.other-.12,"thud",120.,.4,.3)]
        for j,(a,n) in enumerate(((s.r1,3),(s.b1,5),(s.r2,7),(s.b2,9))): o+=[(a+.05+.09*i,"soft",note(n)*2**(i/14),.17,(-.4,.4,-.4,.4)[j]) for i in range(9)]
        return o+[(s.b2e+.45,"bell",note(11),.28,0.)]+pl(s.any)+cr(s.any,1.25)+[(s.three-.05,"thud",150.,.45,0.),(s.three,"mar",note(8),.3,0.)]
if __name__=="__main__": S183(D).cli()
