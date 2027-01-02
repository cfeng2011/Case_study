"""Eight equal pieces of cake with three straight cuts, and then fairly."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S72(Real):
    SUBT="eight"
    CUT=(("cuts","end"),)
    BEATS=dict(guests=("q","Eight guests"),can=("q","Can you"),eq=("q","eight equal"),three=("q","just three"),one=("a","One."),two=("a","Two."),four=("a","four pieces"),trick=("a","And now"),side=("a","from the side"),eight=("a","Eight equal"),wait=("w","But wait"),half=("w","Only half"),fair=("w","So, the"),line=("w","Line the"),once=("w","And cut once"),cuts=("x","Three cuts"),b2=("x","Two,"),b4=("x","four,"),b8=("x","eight."),every=("x","Every cut"))
    HOLD={"a":.30,"w":.85,"x":1.4}; DISP=[("eight equal pieces, with","8 equal pieces, with"),("just three straight cuts","just 3 straight cuts"),("four pieces.","4 pieces."),("Three cuts, eight happy","3 cuts, 8 happy")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.one-.15,.2)); s.title(c,["8 equal pieces with just","*3 straight cuts?*"],200,96,a,1+.05*pop(t,s.three,.3)); s.timer(c,t,372)
        for ti,en,q in((s.one+.35,s.two+.25,"2 pieces"),(s.two+.35,s.side+.75,"4 pieces"),(s.side+.85,s.wait-.1,"8 pieces!")): g=pop(t,ti,.3)*(1-sm(t,en,.15)); s.title(c,[f"*{q}*"],250,130,min(1,g),max(.01,g))
        a=e(t,s.wait,.25)*(1-sm(t,s.fair-.1,.2)); s.title(c,["Only half got","*cherries!*"],205,112,a)
        a=e(t,s.fair,.25)*(1-sm(t,s.cuts-.35,.2)); s.title(c,["*The fair way*"],250,120,a)
        g=e(t,s.cuts,.25)*(1-sm(t,s.b2-.15,.2)); s.title(c,["Still just *3 cuts*"],250,112,g)
        L=[("2",s.b2),("4",s.b4),("8",s.b8)]
        for i,(q,ti) in enumerate(L):
            g=pop(t,ti,.3); x=540+(i-1)*250
            if g>0: c.save(); c.translate(x,250); c.scale(g,g); text(c,q,0,55,170,(FG,FG,YEL)[i],1,800,"c",out=13); c.restore()
            if i: s.arrow(c,x-175,250,x-85,250,YEL,e(t,ti-.05,.2),13)
    LAND=((.35,95.,.6),(.60,130.,.25))
    def sounds(s):
        o=[(s.guests+.07*i,"mar",note(6+i),.30,(-.6,.6)[i//4]) for i in range(8)]; CT=s.once-.05
        for a,p in((s.one+.05,0),(s.two+.05,.2)): o+=[(a+.03+.07*i,"clack",1500.-80*i,.42,p) for i in range(5)]+[(a+.36,"wood",150.,.7,p)]
        o+=[(s.side+.05+.08*i,"clack",1300.+60*i,.42,.6-.14*i) for i in range(9)]
        o+=[(s.side+.95+.07*q+l+.60,"mar",note(6+q+(4 if l else 0)),.42,(.6 if l else -.6)) for q in range(4) for l in(0.,.30)]
        o+=[(s.wait+.2+.08*i,"soft",note(3-i),.35,.6) for i in range(4)]+[(s.line+.06*q+.80,"thud",95.,.45,0) for q in range(4)]
        o+=[(CT+2.05*i/22,"clack",1500. if i%2 else 1250.,.40,0) for i in range(22)]+[(CT+2.05*(6.1-(y-.9))/12.1+.05,"wood",170.+12*i,.6,0) for i,y in enumerate((4.35,1.45,-1.45,-4.35))]
        o+=[(CT+2.15+.10*q+.68,"mar",note(7+q+4*l),.42,(-.6,.6)[l]) for q in range(4) for l in(0,1)]+[(s.b2,"mar",note(8),.5,-.4),(s.b4,"mar",note(10),.5,0),(s.b8,"bell",note(12),.45,.4)]+[(s.every+.9+.06*i,"bell",note(9+i),.16,.5-.12*i) for i in range(8)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.side+.9,"whoosh"),(s.eight+.1,"ding"),(s.fair-.1,"whoosh"),(s.line-.1,"whoosh"),(s.once+2.05,"whoosh"),(s.cuts+.3,"ding")]
if __name__=="__main__": S72(D).cli()
