"""A full box of 40 cans, and one more can."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S81(Real):
    BEATS=dict(full=("q","This box"),eight=("q","Eight rows"),five=("q","with five"),fit=("q","Can you fit"),yes=("a","Yes"),take=("a","Take one"),shift=("a","and shift"),push=("a","Now push"),sink=("w","The rows"),sudd=("w","And suddenly"),four=("w","the four"),extra=("w","and the extra"),n41=("x","Forty-one"),hundred=("x","And in a"),fm=("x","five more"))
    CAPY=1600; HOLD={"a":.45,"w":.75,"x":1.7}; DISP=[("Eight rows","8 rows"),("with five cans each","with 5 cans each"),("fit one more can","fit 1 more can"),("Take one can","Take 1 can"),("for one more row","for 1 more row"),("the four cans","the 4 cans"),("Forty-one cans","41 cans"),("for one hundred","for 100"),("for five more","for 5 more")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; N=(5,4)*4+(5,)
        a=e(t,s.eight,.2)*(1-sm(t,s.fit-.1,.2)); s.title(c,["8 × 5 = *40 cans*"],200,112,a)
        a=e(t,s.fit,.25)*(1-sm(t,s.yes-.05,.2)); s.title(c,["Can you fit","*1 more can?*"],190,112,a); s.timer(c,t,372)
        for r in range(8): x,y=A(f"r{r}"); s.tagp(c,str(N[r]),x,y,46,"#FFFFFF" if N[r]==5 else YEL,pop(t,s.sink+.10+.10*r,.25))
        x,y=A("r8"); s.tagp(c,"5",x,y,46,"#FFFFFF",pop(t,s.extra+.85,.25))
        g=pop(t,s.sudd+.35,.3)*(1-sm(t,s.n41-.1,.2)); s.title(c,["Space for","a *9th row!*"],190,112,min(1,g),max(.01,g))
        g=pop(t,s.n41,.35)*(1-sm(t,s.hundred-.05,.2)); s.title(c,["*41 cans!*","Same box"],190,120,min(1,g),max(.01,g))
        a=e(t,s.hundred,.25); s.title(c,["Box for 100:"],190,104,a); g=pop(t,s.fm,.3); s.title(c,["*105 cans!*"],312,124,min(1,g),max(.01,g))
    def sounds(s):
        o=[(s.eight+.05+.09*r,"mar",note(4+r),.32,-.4) for r in range(8)]+[(s.fit+.6+.683*i+.34,"clack",900.,.55,0.) for i in range(int((s.yes-s.fit-.7)/.683))]
        o+=[(s.take+.35+.20*k+.60,"clack",1500.+90*k,.45,-.4+.26*k) for k in range(4)]+[(s.shift+.10+.12*k+.40,"clack",1100.+80*k,.40,.2) for k in range(4)]+[(s.push+.25+.07*i,"clack",800.+60*(i%4),.30,-.3+.05*i) for i in range(14)]+[(s.push+1.35,"wood",190.,.8,0.)]
        o+=[(s.sink+.10+.10*r,"mar",note(5+r%2*2),.30,-.5) for r in range(8)]+[(s.four+.17*k+.58,"clack",1400.+100*k,.5,-.4+.26*k) for k in range(4)]+[(s.extra+.74,"wood",240.,.8,0.),(s.extra+.76,"bell",note(12),.4,0.)]
        return o+[(s.n41+.12+.05*i,"mar",note(4+i),.26,-.5+.08*i) for i in range(12)]+[(s.fm,"bell",note(14),.35,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.fit+.1,"whoosh"),(s.push-.4,"whoosh"),(s.sudd+.35,"ding"),(s.extra+.15,"whoosh"),(s.n41,"ding")]
if __name__=="__main__": S81(D).cli()
