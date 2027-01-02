"""The floor is lava: one cut like a staircase turns a 9 by 4 board into a 6 by 6 lid."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S179(Real):
    SUBT="fits"; SUBD=1.3; QT=1e9; HOLD={"a":1.5,"w":.75,"x":1.5}
    BEATS=dict(hole=("q","The hole"),six6=("q","six by six"),yours=("q","Your board"),nine4=("q","nine by four"),how=("q","How do you"),stairs=("a","staircase"),slide=("a","Then slide"),fits=("a","And it fits"),why=("w","Nine times"),t36=("w","thirty-six"),six=("w","And six"),s36=("w","thirty-six, too"),screen=("x","Now cut"),square=("x","into a square"),doit=("x","How do you"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["The floor is","*LAVA!*"],185,128,-1,s.yours-.1); T(["Close the hole","with *only 1 cut!*"],185,112,s.yours,s.go-.1); s.timer(c,t,372)
        T(["Cut it like a","*staircase!*"],185,120,s.go+.05,s.slide-.1); T(["Slide it *up 1 step*"],200,112,s.slide,s.fits-.12); T(["*IT FITS!*"],205,150,s.fits+.12,s.why-.1,1)
        T(["9 × 4 = "+("*36*" if t>=s.t36 else "?")],200,140,s.why,s.six-.1); T(["6 × 6 = "+("*36*" if t>=s.s36 else "?")],200,140,s.six,s.screen-.3)
        T(["Now cut a *16 × 9* screen","into a square!"],185,98,s.screen-.1,s.total+1)
        g1=pop(t,s.six6-.05,.25)*(1-sm(t,s.fits-.35,.15)); g2=pop(t,s.nine4-.05,.25)*(1-sm(t,s.go-.1,.15)); tag=lambda w,k,dx,dy,g,col=YEL: s.tagp(c,w,A(k)[0]+dx,A(k)[1]+dy,60,col,g)
        tag("6","h6a",0,-44,g1); tag("6","h6b",52,0,g1); tag("9","b9",0,40,g2,"#FFFFFF"); tag("4","b4",52,0,g2,"#FFFFFF")
        g3=pop(t,s.screen+.45,.25)*(1-sm(t,s.QT,.15)); tag("16","t16",0,-46,g3,"#FFFFFF"); tag("9","t9",52,0,g3,"#FFFFFF"); g4=pop(t,s.square+.1,.25)*(1-sm(t,s.QT,.15)); tag("?","hole",0,0,g4)
    def sounds(s):
        r=np.random.default_rng(3); o=[(t0+float(u),"soft",float(f),.16,float(p)) for t0,u,f,p in zip(np.arange(.1,s.fits,.42),r.uniform(0,.3,99),r.uniform(90,170,99),r.uniform(-.4,.4,99))]      # bubbles
        o+=[(.60,"thud",85.,.8,0.)]+[(.62+.035*i,"soft",700.*2**(-i/7),.20,.05*(-1)**i) for i in range(12)]
        o+=[(s.go+.05+.15*i,"wood",330.+40*(i%2),.34,-.2+.04*i) for i in range(10)]+[(s.slide+.50,"clack",420.,.6,0.),(s.slide+.02,"soft",300.,.3,0.)]+[(s.fits+.06,"thud",70.,1.,0.),(s.fits+.07,"wood",170.,.9,0.)]
        for i,sx in((0,-1),(1,1)): b=s.fits+.55+.16*i; o+=[(b+.5,"wood",200.+30*i,.6,.3*sx),(b+.84,"wood",215.+30*i,.35,.3*sx),(b+1.42,"thud",130.,.35,.6*sx)]
        o+=[(s.why+.022*9*j+.02,"mar",note(5+j),.30,-.3+.2*j) for j in range(4)]+[(s.why+.022*k,"wood",600.+20*(k%9),.08,0.) for k in range(0,36,2)]+[(s.six+.28+.016*k,"wood",520.+16*(k%9),.10,0.) for k in range(0,36,2)]+[(s.six+.30+.19*j,"mar",note(7+j),.30,-.3+.2*j) for j in range(4)]
        return o+[(s.screen+.20,"thud",95.,.6,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.slide-.02,"whoosh"),(s.fits-.46,"whoosh"),(s.fits+.2,"ding"),(s.screen-.25,"whoosh")]
if __name__=="__main__": S179(D).cli()
