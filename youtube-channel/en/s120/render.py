"""Ten friends on swings: will they ever line up again?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3"); sys.path.insert(0,D)
from real import *
import pend as P
TR=1.0
class S120(Real):
    THINK=.05; SUB="More like this?"; SUBT="two"; SUBD=-5.6; BY=290; FOLLOW=""; HOLD={"q":7.1,"b":.7,"w":4.66,"e":-.6}
    BEATS=dict(ever=("q","Will they"),two=("b","Two"),each=("w","Each"),and_=("e","And"),tog=("e","all together"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; end=TR+P.T
        s.title(c,["Will they *ever*","line up again?"],185,124,1-sm(t,4.3,.25))
        g=pop(t,TR+P.T/2-.12,.25)*(1-sm(t,s.each-.25,.15)); s.title(c,["*Two teams!*"],225,160,min(1,g),max(.01,g))
        g=pop(t,s.each,.3)*(1-sm(t,s.each+3.9,.2)); s.title(c,["Each one swings *once*","*more* than the one in front"],185,92,min(1,g),max(.01,g))
        for k in range(P.NK): x,y=A(f"n{k}"); g=pop(t,s.each+.35+.09*k,.22)*(1-sm(t,s.each+3.9,.2)); s.tagp(c,f"{P.N0+k}",x,y+6,40,YEL,g)
        g=pop(t,end-4.0,.3)*(1-sm(t,end-.25,.15)); s.title(c,["Wait for it..."],215,120,min(1,g),max(.01,g))
        g=pop(t,end-.04,.22); s.title(c,["*All together!*"],225,150,min(1,g),max(.01,g))
    def sounds(s):
        o=[]
        for k in range(P.NK):
            for m in range(1,P.N0+k): o.append((TR+m*P.T/(P.N0+k),"mar",note(k),.17,-.45+.08*k))
        o+=[(TR-.02,"wood",300.,.5,-.3),(TR+P.T-.01,"wood",300.,.5,-.3)]+[(TR+P.T,"mar",note(k),.26,-.45+.08*k) for k in range(P.NK)]+[(TR+P.T+.02*k,"bell",note(k+5),.14,-.4+.1*k) for k in(0,2,4,7)]
        return o
if __name__=="__main__": S120(D).cli()
