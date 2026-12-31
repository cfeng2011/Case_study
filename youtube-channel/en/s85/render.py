"""A five-pointed star out of a square of paper with one straight cut."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S85(Real):
    CUT=(("folds","more"),); FY=0
    BEATS=dict(can=("q","Can you cut"),star=("q","star"),just=("q","with just"),fold=("a","Fold it first"),half=("a","In half"),o1=("a","over"),o2=("a","over",.48),o3=("a","over",.98),o4=("a","over",1.46),now=("a","Now make"),cutt=("a","one straight cut"),unf=("w","And unfold"),perf=("w","A perfect"),folds=("w","The folds"),ten=("w","all ten"),line=("w","on one"),more=("x","And it's not"),fac=("x","Folding and"),anys=("x","any shape"),stra=("x","straight sides"))
    THINK=2.3; HOLD={"a":1.15,"w":.75,"x":1.5}; DISP=[("just one straight cut?","just 1 straight cut?"),("make one straight cut","make 1 straight cut"),("all ten edges","all 10 edges"),("on one single line","on 1 single line"),("Folding and one cut","Folding and 1 cut")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.half-.1,.2)); s.title(c,["A perfect star with","*1 straight cut?*"],190,106,a,1+.05*pop(t,s.just,.3)); s.timer(c,t,372)
        a=e(t,s.half,.2)*(1-sm(t,s.now-.05,.15)); n=1+sum(t>q for q in(s.o1,s.o2,s.o3,s.o4)); s.title(c,[f"Fold *{n}*"],215,140,a,1+.10*max(pop(t,q,.25)*(1-sm(t,q+.1,.2)) for q in(s.half,s.o1,s.o2,s.o3,s.o4)))
        g=pop(t,s.cutt,.3)*(1-sm(t,s.unf-.1,.15)); s.title(c,["*1 cut!*"],215,150,min(1,g),max(.01,g))
        g=pop(t,s.perf,.35)*(1-sm(t,s.folds-.1,.2)); s.title(c,["*A perfect star!*"],215,122,min(1,g),max(.01,g))
        a=e(t,s.ten-.1,.25)*(1-sm(t,s.more-.15,.2)); s.title(c,["10 edges"]+(["*on 1 line!*"] if t>s.line-.05 else []),190,118,a)
        a=e(t,s.fac,.25); s.title(c,["*Any shape* with","straight sides!"],190,112,a)
    def sounds(s):
        o=[(q+d-.03,"clack",f,.42,p) for q,d,f,p in((s.half,.62,700.,.1),(s.o1,.36,820.,.2),(s.o2,.36,860.,.25),(s.o3,.36,900.,.3),(s.o4,.36,940.,.3))]+[(q,"soft",note(4+2*i),.32,.1*i) for i,q in enumerate((s.half,s.o1,s.o2,s.o3,s.o4))]
        o+=[(s.cutt+.06+.075*i,"clack",1500.+130*(i%2),.42,.35-.05*i) for i in range(10)]+[(s.cutt+.90,"wood",190.,.6,0.)]
        o+=[(s.unf+.02+.21*i,"mar",note(5+2*i),.45,.3-.15*i) for i in range(5)]+[(s.ten+.30*i+.40,"mar",note(12-2*i),.40,-.2+.1*i) for i in range(5)]+[(s.line+.05,"bell",note(12),.40,0.)]+[(s.line+1.15+.17*i,"mar",note(4+2*i),.36,.3-.15*i) for i in range(5)]
        return o+[(s.fac+.12+.24*i,"mar",note(5+i),.44,-.45+.15*i) for i in range(7)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.half-.08,"whoosh"),(s.unf-.02,"whoosh"),(s.perf+.10,"ding"),(s.stra+.3,"ding")]
if __name__=="__main__": S85(D).cli()
