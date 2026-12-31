"""One cut turns a bagel into two linked rings."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S76(Real):
    CUT=(("halfway","end"),)
    BEATS=dict(can=("q","Can you"),linked=("q","linked like"),just=("q","With just"),yes=("a","Yes!"),push=("a","Push the"),around=("a","and go around"),keep=("a","But keep"),one=("a","one full turn"),trip=("a","for one trip"),pull=("a","Now pull"),two=("w","Two halves"),same=("w","exactly the"),neither=("w","And neither"),hold=("w","They hold"),links=("w","like links"),halfway=("x","And if you"),stays=("x","Then the"),twice=("x","It just goes"))
    HOLD={"a":.95,"w":.15,"x":1.6}; DISP=[("With just one cut","With just 1 cut")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.push-.1,.2)); s.title(c,["2 linked rings with","just *1 cut?*"],200,104,a,1+.05*pop(t,s.just,.3)); s.timer(c,t,372)
        g=e(t,s.keep,.25)*(1-sm(t,s.pull-.1,.2)); s.title(c,["1 trip around =","*1 full turn* of the blade"],200,88,g)
        g=pop(t,s.pull+1.05,.35)*(1-sm(t,s.neither-.1,.2)); s.title(c,["*2 linked rings!*"],250,124,min(1,g),max(.01,g))
        g=e(t,s.neither,.25)*(1-sm(t,s.halfway-.1,.2)); s.title(c,["They can't let go!"],250,112,g)
        g=e(t,s.halfway+.1,.25)*(1-sm(t,s.twice-.05,.2)); s.title(c,["Only *half a turn*","of the blade?"],200,104,g)
        g=pop(t,s.twice,.35); s.title(c,["*1 piece,*","around twice"],200,116,min(1,g),max(.01,g))
        v=(t-s.stays-.9)/max(1.,s.total-.35-s.stays-.9)
        if 0<v<1: x,y=A("bead"); s.tagp(c,"lap 1" if v<.5 else "lap 2",min(max(x,110),970),min(y-78,1395),54,YEL,min(1,v*20,(1-v)*20))
    def sounds(s):
        K0=s.around-.10; KD=max(2.,s.pull-K0-.45); n=16
        o=[(s.linked+.1*i,"bell",note(8+2*i),.26,-.2+.2*i) for i in range(3)]+[(s.push+.05,"clack",1400.,.5,0),(s.push+.12,"wood",180.,.5,0)]+[(K0+KD*(i+.5)/n,"clack",1250. if i%2 else 1500.,.36,.6*math.sin(math.tau*i/n)) for i in range(n)]+[(K0+KD*i/8,"mar",note(3+i),.28,.6*math.sin(math.tau*i/8)) for i in range(8)]
        o+=[(s.pull+.12*i,"soft",note(4+i),.32,0) for i in range(8)]+[(s.pull+1.2,"wood",160.,.7,0)]+[(s.neither+.27,"wood",150.,.8,0),(s.neither+1.02,"wood",150.,.8,0)]+[(s.links+.1*i,"bell",note(7+2*i),.26,0) for i in range(3)]
        o+=[(s.halfway+.8,"wood",170.,.6,0)]+[(s.stays+.10+.09*i,"soft",note(4+i),.32,0) for i in range(8)]+[(s.stays+.9+(s.total-.35-s.stays-.9)*i/16,"mar",note(4+i),.30,.6*math.sin(math.tau*i/8)) for i in range(17)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.push-.4,"whoosh"),(s.pull,"whoosh"),(s.pull+1.1,"ding"),(s.halfway-.1,"whoosh"),(s.twice+.05,"ding")]
if __name__=="__main__": S76(D).cli()
