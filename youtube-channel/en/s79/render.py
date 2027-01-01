"""The hexagon hidden in a cube of cheese."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S79(Real):
    BY=455; SUBT="hexa"
    ENV={"DNP":"ACCURATE"}
    CUT=(("why","full"),)
    BEATS=dict(cutq=("q","Can you cut"),hexq=("q","so that the"),stand=("a","Stand it"),aim=("a","Now aim"),through=("a","and cut"),hexa=("a","A perfect"),why=("w","Why six"),knife=("w","The knife"),all6=("w","all six sides"),leaves=("w","and leaves"),equal=("w","And all six"),full=("x","A cube"),but=("x","But there's"),hiding=("x","hiding"))
    HOLD={"a":.55,"w":.25,"x":1.7}; DISP=[("has six square","has 6 square"),("Why six?","Why 6?"),("all six sides","all 6 sides"),("all six are","all 6 are")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.stand-.1,.2)); s.title(c,["Can *1 cut* make","a *hexagon*?"],190,108,a); s.timer(c,t,372)
        TT=[(s.cutq+.25,s.hexq+.15,"square: 4 corners"),(s.hexq+.30,s.cd+.15,"triangle: 3 corners"),(s.cd+.30,s.cd+1.10,"rectangle: 4 corners"),(s.cd+1.22,s.go-.02,"pentagon: 5 corners")]
        for i,(u,v,w) in enumerate(TT): x,y=A(f"t{i}"); g=pop(t,u,.22)*(1-sm(t,v-.06,.06)); s.tagp(c,w,540,1240,60,"#FFFFFF",g)
        g=pop(t,s.hexa+.25,.35)*(1-sm(t,s.why-.1,.2)); s.title(c,["A *perfect*","*hexagon!*"],190,124,min(1,g),max(.01,g))
        six=[s.knife+.55+.24*i for i in range(6)]; a=e(t,s.why,.25)*(1-sm(t,s.full-.1,.2)); s.title(c,["Cut through *6 sides*","= *6 edges*"],190,104,a)
        for i in range(6): x,y=A(f"f{i}"); s.tagp(c,str(i+1),x,y,58,YEL,pop(t,six[i],.25)*(1-sm(t,s.full-.05,.2)))
        a=e(t,s.but,.25); s.title(c,["A hexagon hides","in *every cube!*"],190,108,a)
    def sounds(s):
        o=[(.36,"wood",150.,.8,0.),(s.stand+.72,"wood",260.,.6,0.)]+[(q,"mar",note(5+2*i),.36,-.3+.2*i) for i,q in enumerate((s.cutq+.25,s.hexq+.30,s.cd+.30,s.cd+1.22))]
        o+=[(s.through+.10*i,"clack",1300.+80*(i%3),.25,-.3+.1*i) for i in range(int((s.hexa-.2-s.through)/.10))]+[(s.hexa-.10,"wood",190.,.8,0.)]
        o+=[(s.knife+.55+.24*i,"mar",note(7+i),.45,-.5+.2*i) for i in range(6)]+[(s.equal+.35,"bell",note(12),.35,0.),(s.full+1.0,"wood",170.,.8,0.),(s.hiding+.88,"wood",150.,.7,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.stand,"whoosh"),(s.aim+.05,"whoosh"),(s.hexa+.25,"ding"),(s.hexa+.1,"whoosh"),(s.full+.05,"whoosh")]
if __name__=="__main__": S79(D).cli()
