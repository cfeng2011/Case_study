"""One free square of chocolate, and where it comes from."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S77(Real):
    CUT=(("forever","end"),)
    BEATS=dict(cut=("q","Cut this"),swap=("q","swap two"),free=("q","and you get"),same=("q","But the bar"),where=("q","So where"),edge=("a","Watch the"),shorter=("a","The new bar"),quarter=("a","Only a quarter"),across=("w","But that's"),fourq=("w","And four"),yours=("w","Your free"),forever=("x","So, free"),no=("x","No."),after=("x","After twenty"),gone=("x","the bar is"))
    HOLD={"a":.05,"w":.10,"x":1.6}; DISP=[("one square for free","1 square for free"),("swap two pieces","swap 2 pieces"),("all four columns","all 4 columns"),("four quarters make","4 quarters make"),("exactly one square","exactly 1 square"),("twenty-four free squares","24 free squares")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        x,y=A("free"); s.tagp(c,"free!",x+150,y-60,64,YEL,pop(t,s.free+.85,.3)*(1-sm(t,s.where-.15,.2)))
        a=1-sm(t,s.where-.15,.2); s.title(c,["Free chocolate","*forever?*"],200,112,a)
        a=e(t,s.where,.25)*(1-sm(t,s.edge-.05,.2)); s.title(c,["Where does the","*free square* come from?"],200,96,a); s.timer(c,t,372)
        x,y=A("gap"); s.tagp(c,"¼",x,y,74,YEL,pop(t,s.quarter+.1,.3)*(1-sm(t,s.fourq-.05,.2)))
        for i in range(1,4): x,y=A(f"g{i}"); s.tagp(c,"¼",x,y,74,YEL,pop(t,s.across+.2+.16*i,.3)*(1-sm(t,s.fourq-.05,.2)))
        g=e(t,s.shorter,.25)*(1-sm(t,s.fourq-.1,.2)); s.title(c,["The bar got","*shorter!*"],200,112,g)
        g=pop(t,s.fourq+.2,.35)*(1-sm(t,s.forever-.1,.2)); s.title(c,["4 × ¼ = *1 square*"],250,124,min(1,g),max(.01,g))
        g=e(t,s.forever,.25)*(1-sm(t,s.after-.1,.2)); s.title(c,["Free chocolate","*forever?*"],200,112,g)
        n=int(max(0,min(24,24*sm(t,s.after-.05,max(1.2,s.gone+.45-s.after))))); g=e(t,s.after,.2); g and s.title(c,[f"*{n}* free squares"],250,120,g)
    def sounds(s):
        o=[(s.cut+.28+.065*i,"clack",1500.-60*(i%3),.42,-.5+.12*i) for i in range(8)]+[(s.cut+.92+.06*i,"clack",1300.,.42,-.3) for i in range(4)]+[(s.cut+1.36,"wood",300.,.6,-.4)]
        o+=[(s.swap+.62,"wood",170.,.7,-.2),(s.swap+.70,"wood",210.,.6,.4)]+[(s.free+.05+.08*i,"mar",note(6+i),.36,-.3) for i in range(8)]+[(s.free+.82,"bell",note(13),.35,-.4)]
        o+=[(s.edge+.06*i,"soft",note(6-i),.32,-.4+.13*i) for i in range(6)]+[(s.quarter+.1,"mar",note(7),.45,-.5)]+[(s.across+.2+.16*i,"mar",note(7+2*i),.45,-.5+.3*i) for i in range(1,4)]+[(s.fourq+.10*i+.72,"wood",300.+50*i,.5,.5) for i in range(4)]
        import math as m
        def inv(v):
            a,b=0.,1.
            for _ in range(30):
                q=(a+b)/2; a,b=(q,b) if q*q*(3-2*q)<v else (a,q)
            return (a+b)/2
        o+=[(s.after-.05+max(1.2,s.gone+.45-s.after)*inv(i/24)+.5,"mar",note(2+i%12),.30,(-.5,.5)[i%2]) for i in range(24)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.swap-.2,"whoosh"),(s.free,"whoosh"),(s.shorter+.1,"boom"),(s.fourq+.9,"ding"),(s.gone+.9,"boom")]
if __name__=="__main__": S77(D).cli()
