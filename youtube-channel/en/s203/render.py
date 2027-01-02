"""One cut turns a bagel into a knot."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S203(Real):
    LAND=((.35,110.,.55),)
    BEATS=dict(into=("q","into a knot"),just=("q","With just"),yes=("a","Yes!"),push=("a","Push the"),around=("a","and go around"),blade=("a","But turn"),onehalf1=("a","one and a half"),openit=("a","Now pull"),still=("w","It's still"),tied=("w","And it's tied"),three=("w","Three crossings"),undo=("w","and no way"),full=("x","One full"),rings_=("x","linked rings"),onehalf=("x","One and a half"),what=("x","So what"))
    HOLD={"a":1.05,"w":.35,"x":1.9}; DISP=[("With just one cut","With just 1 cut")]; SUBT="tied"; SUBD=.9
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.push-.1,.2)); s.title(c,["Cut a bagel","*into a knot?*"],200,108,a,1+.05*pop(t,s.into,.3)); s.timer(c,t,372)
        g=e(t,s.push+.1,.25)*(1-sm(t,s.blade-.1,.2)); s.title(c,["Once around ..."],250,104,g)
        g=e(t,s.blade,.25)*(1-sm(t,s.openit-.1,.2)); s.title(c,["1 trip around =","*1½ turns* of the blade"],200,88,g)
        g=e(t,s.openit+.05,.25)*(1-sm(t,s.still-.12,.15)); s.title(c,["Pull it *open* ..."],250,108,g)
        g=e(t,s.still,.25)*(1-sm(t,s.tied-.05,.15)); s.title(c,["Still *1 piece*"],250,112,g)
        g=pop(t,s.tied,.35)*(1-sm(t,s.three-.1,.2)); s.title(c,["*It's a KNOT!*"],250,128,min(1,g),max(.01,g))
        g=e(t,s.three,.25)*(1-sm(t,s.undo-.05,.15)); s.title(c,["*3* crossings"],250,120,g)
        g=e(t,s.undo,.25)*(1-sm(t,s.full-.1,.2)); s.title(c,["You *can't* untie it"],250,108,g)
        for j,k in enumerate(sorted(("x0","x1","x2"),key=lambda k:A(k)[0])):
            g=pop(t,s.three+.05+.28*j,.25)*(1-sm(t,s.full-.25,.2))
            if g>0: x,y=A(k); c.save(); c.translate(x,y); c.scale(g,g); c.drawCircle(0,0,46,P("#0B142B",min(1,g))); c.drawCircle(0,0,39,P(YEL,min(1,g))); text(c,str(j+1),0,19,54,"#0B142B",min(1,g),800,"c"); c.restore()
        g=e(t,s.full,.25)*(1-sm(t,s.what-.05,.2)); s.title(c,["How often does","the blade *turn?*"],190,92,g)
        for k,b,L in(("L",s.full+.25,("1 turn:","*2 rings*")),("K",s.onehalf+.05,("1½ turns:","*a knot*"))):
            g=pop(t,b,.3)
            if g>0: x,y=A(k); s.two(c,x,y,L,min(1,g),g)
        g=pop(t,s.what,.35); s.title(c,["And with","*2 turns?*"],200,116,min(1,g),max(.01,g))
        g=pop(t,s.what+.35,.3)
        if g>0: x,y=A("W"); text(c,"?",x,y+62,190*g+1,YEL,min(1,g),800,"c",out=16)
    def two(s,c,x,y,L,a,z):
        """two short lines under a picture"""
        c.save(); c.translate(x,y); c.scale(z,z)
        for i,q in enumerate(L): h="*" in q; text(c,q.replace("*",""),0,i*74,64,YEL if h else "#FFFFFF",a,800,"c",out=10)
        c.restore()
    def sounds(s):
        K0=s.around-.10; KD=max(2.,s.openit-K0-.40); n=20
        o=[(s.into+.1*i,"bell",note(8+2*i),.26,-.2+.2*i) for i in range(3)]+[(s.push+.05,"clack",1400.,.5,0),(s.push+.12,"wood",180.,.5,0)]+[(K0+KD*(i+.5)/n,"clack",1250. if i%2 else 1500.,.36,.6*math.sin(math.tau*i/n)) for i in range(n)]+[(K0+KD*i/12,"mar",note(2+i),.28,.6*math.sin(math.tau*i/8)) for i in range(12)]
        o+=[(s.openit+.11*i,"soft",note(4+i),.32,0) for i in range(9)]; v=max(1.,s.tied+.95-s.still); o+=[(s.still+.05+v*i/16,"mar",note(4+i%8+(i//8)*3),.28,.6*math.sin(math.tau*i/8)) for i in range(17)]
        o+=[(s.tied+.1*i,"bell",note(7+2*i),.28,0) for i in range(4)]+[(s.three+.05+.28*i,"wood",230.+40*i,.55,-.3+.3*i) for i in range(3)]+[(s.undo+.30+.48*i,"wood",150.,.7,0) for i in range(3)]
        o+=[(s.full+.25+.1*i,"bell",note(6+2*i),.24,-.4) for i in range(2)]+[(s.onehalf+.05+.1*i,"bell",note(7+2*i),.24,.4) for i in range(3)]+[(s.what,"wood",170.,.6,0)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.push-.4,"whoosh"),(s.openit,"whoosh"),(s.tied,"ding"),(s.full-.2,"whoosh"),(s.what,"whoosh")]
if __name__=="__main__": S203(D).cli()
