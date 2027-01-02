"""The car speeds up: the helium balloon goes forward."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S109(Real):
    SUBT="forward_"; SUBD=.9; FY=175
    BEATS=dict(speeds=("q","The car suddenly"),which=("q","Which way"),back_=("q","backward"),forw=("q","forward"),forward_=("a","Forward"),when=("w","When the car"),pressed=("w","gets pressed"),you=("w","just like"),heavier=("w","Air is heavier"),push_=("w","So it"),front=("w","to the front"),brake=("x","And when"))
    HOLD={"a":1.1,"w":.35,"x":2.3}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["The car *speeds up.*","Where does the balloon go?"],185,104,a); s.timer(c,t,372)
        for b,k,x,d in((s.back_,"backward",290,-1),(s.forw,"forward",790,1)):
            g=pop(t,b,.25)*(1-sm(t,s.go-.05,.15)); X,Y=s.upr(x,1385); s.tagp(c,k,X,Y,56,"#FFFFFF",g); X,Y=s.upr(x,1300); s.arrow(c,X-d*70,Y,X+d*70,Y,YEL,min(1,g),17)
        g=pop(t,s.forward_,.3)*(1-sm(t,s.when-.1,.2)); s.title(c,["*Forward!*"],205,150,min(1,g),max(.01,g))
        g=pop(t,s.when+.1,.3)*(1-sm(t,s.heavier-.1,.15)); s.title(c,["The *air* goes back,","just like you"],185,108,min(1,g),max(.01,g))
        g=pop(t,s.heavier,.3)*(1-sm(t,s.push_-.1,.15)); s.title(c,["Air is *7 times*","as heavy as helium"],185,108,min(1,g),max(.01,g))
        g=pop(t,s.push_,.3)*(1-sm(t,s.brake-.1,.15)); s.title(c,["It *pushes* the balloon","to the front"],185,108,min(1,g),max(.01,g))
        g=pop(t,s.brake+.1,.3); s.title(c,["*Brakes:* backward!"],205,118,min(1,g),max(.01,g))
        x,y=A("bal"); a=e(t,s.push_+.1,.25)*(1-sm(t,s.brake-.15,.15)); q=min(1,max(0,(t-s.push_-.1)/.4)); s.arrow(c,x-215,y,x-215+120*q,y,YEL,a,24)
    def sounds(s):
        o=[(s.back_,"mar",note(5),.38,-.4),(s.forw,"mar",note(9),.38,.4),(s.go-.02,"thud",80.,.8,0.),(s.go+.02,"soft",note(0),.7,0.)]+[(s.go+.12*i,"tick",300.+90*i,.30,-.2+.05*i) for i in range(12)]
        o+=[(s.forward_+.1,"bell",note(13),.28,.2),(s.when+.05,"soft",note(1),.6,0.)]+[(s.pressed+.09*i,"tick",1500.-90*i,.22,.3-.08*i) for i in range(8)]+[(s.push_+.2,"mar",note(8),.35,-.1),(s.push_+.35,"mar",note(11),.35,.2)]
        o+=[(s.brake-.05,"clack",700.,.4,0.)]+[(s.brake+.10*i,"tick",1100.-60*i,.28,.2) for i in range(10)]+[(s.brake+1.1,"soft",note(3),.4,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go-.05,"whoosh"),(s.forward_,"ding"),(s.brake,"whoosh")]
if __name__=="__main__": S109(D).cli()
