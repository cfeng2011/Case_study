"""Pull the lower pedal of a bike backward: the whole bike rolls backward."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S192(Real):
    SUBT="back_"; SUBD=.40; BY=408; HOLD={"a":.55,"w":.70,"x":1.5}
    BEATS=dict(tie=("q","I tie"),pull=("q","pull it"),which=("q","Which way"),fwd=("q","Forward"),bwd=("q","or backward"),back_=("a","Backward"),faster=("a","It even"),ride=("w","When you"),push=("w","pushing"),fwd2=("w","moves you"),path_=("w","But watch"),never=("w","The pedal"),bottom=("w","Not even"),rope_=("w","So if"),whole=("w","the whole"),tryit=("x","Try it"),upper=("x","And what"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Pull the pedal *backward:*","which way does it roll?"],185,104,-1,s.go-.05); s.timer(c,t,372)
        T(["*Backward!*"],205,160,s.back_-.05,s.faster-.1,1); T(["Even *faster*","than the rope"],185,112,s.faster,s.ride-.3)
        T(["You push it back,","you go *forward*"],185,108,s.push-.1,s.path_-.15); T(["But its path","*never* goes back"],185,112,s.path_,s.bottom-.1); T(["Not even at","the *bottom!*"],185,116,s.bottom,s.rope_-.12)
        T(["Pedal back =","*whole bike* back"],185,112,s.rope_,s.tryit-.15); T(["*Try it!*"],205,150,s.tryit,s.upper-.15,1); T(["And the","*upper* pedal?"],185,116,s.upper,s.total+1)
        x,y=A("gr"); g=1-sm(t,s.go-.12,.14); W_=s.W>1080
        for b,d,q,col in((s.fwd,1,"forward?","#8FD0FF"),(s.bwd,-1,"backward?",YEL)):
            k=e(t,b,.25)*g
            if k>0: s.arrow(c,x+d*45,y+62,x+d*(45+330*k),y+62,col,k,26)
            if k>0 and W_: s.tagp(c,q,x+d*225,y+150,50,col,pop(t,b+.08,.25)*g)
        k=e(t,s.back_-.05,.3)*(1-sm(t,s.ride-.35,.15))
        if k>0: s.arrow(c,540+190,y+62,540+190-400*k,y+62,YEL,k,30)
        x,y=A("ped"); k=e(t,s.push,.25)*(1-sm(t,s.path_-.3,.15))
        if k>0: s.arrow(c,x-40,y,x-40-150*k,y,YEL,k,20)
        k=e(t,s.bottom+.10,.25)*(1-sm(t,s.rope_-.25,.15))
        if k>0: s.arrow(c,x+45,y,x+45+170*k,y,"#7CF29A",k,20)
    def sounds(s):
        o=[(s.tie+.1,"wood",420.,.4,-.2),(s.pull,"wood",520.,.5,-.3),(s.fwd,"mar",note(7),.35,.3),(s.bwd,"mar",note(4),.35,-.3)]
        o+=[(s.go+.12+.11*j,"tick",1500.+40*(j%3),.20,-.2) for j in range(14)]+[(s.back_+.05,"bell",note(9),.35,0.),(s.back_+.2,"bell",note(11),.3,0.)]
        o+=[(s.ride+.14*j,"tick",1700.,.12,.1) for j in range(int((s.bottom+1.3-s.ride)/.14))]+[(s.bottom+.1,"mar",note(8),.45,.1),(s.bottom+.25,"mar",note(10),.4,.2)]
        o+=[(s.rope_+.1,"wood",480.,.5,-.3)]+[(s.rope_+.4+.10*j,"tick",1500.,.18,-.2) for j in range(int((s.tryit-.4-s.rope_-.4)/.10))]+[(s.ride+.3,"bell",2093.,.25,.3),(s.ride+.42,"bell",2093.,.25,.3),(s.tryit+.15,"bell",2093.,.3,.3),(s.tryit+.27,"bell",2093.,.3,.3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go+.04,"whoosh"),(s.back_-.05,"ding"),(s.ride-.22,"whoosh"),(s.rope_-.2,"whoosh"),(s.upper-.20,"whoosh")]
if __name__=="__main__": S192(D).cli()
