"""Turn the fish around by moving three of eight matches."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S74(Real):
    SUBT="five"
    CUT=(("two","off"),)
    BEATS=dict(eight=("q","Eight matches"),swim=("q","And it's"),can=("q","Can you"),just=("q","by moving"),m1=("a","This one"),m2=("a","And this"),m3=("a","Now the last"),five=("w","Five matches"),now=("w","But now"),two=("w","Could you"),no=("w","No."),off=("x","And off"),bye=("x","Bye bye"))
    HOLD={"a":.75,"w":.05,"x":1.1}; DISP=[("moving just three matches","moving just 3 matches"),("Eight matches make","8 matches make"),("Five matches never","5 matches never"),("with only two?","with only 2?")]
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.m1-.05,.2)); s.title(c,["Turn the fish around:","move just *3 matches!*"],200,98,a,1+.05*pop(t,s.just,.3)); s.timer(c,t,372)
        for i,T0 in enumerate((s.m1,s.m2,s.m3)):
            x,y=A(f"b{i}"); s.tagp(c,str(i+1),x+(-62,62,-70)[i],y+(-20,34,20)[i],62,YEL,pop(t,T0+(.85,.85,1.1)[i],.3)*(1-sm(t,s.five+.2,.2)))
        g=pop(t,s.now+.1,.35)*(1-sm(t,s.two-.1,.2)); s.title(c,["*Turned around!*"],250,124,min(1,g),max(.01,g))
        g=e(t,s.two,.25)*(1-sm(t,s.off-.05,.2)); s.title(c,["Only *2 matches?*"],215,112,g); s.title(c,["*Impossible.* I checked them all."],345,66,pop(t,s.no-.02,.3)*(1-sm(t,s.off-.05,.2)))
    def sounds(s):
        o=[(.28+.05*i,"wood",400.+30*i,.5,-.4+.11*i) for i in range(8)]+[(.62,"mar",note(12),.4,0)]+[(s.swim+.25,"bell",note(2),.30,-.6),(s.swim+.45,"bell",note(1),.30,-.6)]
        o+=[(T0+.88+(.3 if i==2 else 0),"wood",430.+60*i,.7,(-.3,.4,0)[i]) for i,T0 in enumerate((s.m1,s.m2,s.m3))]+[(T0+.95+(.3 if i==2 else 0),"mar",note(7+2*i),.4,0) for i,T0 in enumerate((s.m1,s.m2,s.m3))]+[(s.m3+1.5,"mar",note(13),.4,.3)]
        o+=[(s.off+.13*i,"soft",note(5+i%3),.30,-.2+.09*i) for i in range(9)]+[(s.bye+.15+.10*i,"bell",note(11-2*i),.26,-.5) for i in range(3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.swim-.3,"whoosh"),(s.m1,"whoosh"),(s.m2,"whoosh"),(s.m3,"whoosh"),(s.now+.12,"ding"),(s.no,"boom"),(s.off-.1,"whoosh")]
if __name__=="__main__": S74(D).cli()
