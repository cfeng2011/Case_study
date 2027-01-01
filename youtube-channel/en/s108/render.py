"""Four houses, the shortest road: 300, 283, 273 feet. A soap film knows it."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
A=1.75; DS=A-A/math.sqrt(3); step=lambda u,w,d: 0. if u<=0 else 1-math.exp(-d*u)*(math.cos(w*u)+d/w*math.sin(w*u)); LEN=lambda d: (2*d+4*math.hypot(A-d,A))*100/(2*A)
class S108(Real):
    CUT=(("small_","end"),); SUBT="split"; SUBD=1.1
    BEATS=dict(three=("q","Three sides"),cross=("q","A cross"),beat_=("q","Can you"),yes=("a","Yes"),split=("a","Split"),only=("a","Only"),now=("w","Now"),degs=("w","a hundred and"),soap=("w","And soap"),finds=("w","finds"),itself=("w","all by"),small_=("x","Soap film"))
    HOLD={"a":1.5,"w":2.0,"x":1.6}
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A_=s.an
        a=e(t,-1,.25)*(1-sm(t,s.beat_-.15,.2)); s.title(c,["Connect 4 houses with","the *shortest road*"],185,100,a)
        a=e(t,s.beat_,.25)*(1-sm(t,s.go-.1,.2)); s.title(c,["Can you","*beat the cross?*"],185,112,a); s.timer(c,t,372)
        g=pop(t,s.split,.3)*(1-sm(t,s.now-.1,.2)); s.title(c,["Split it in *two!*"],205,118,min(1,g),max(.01,g))
        g=pop(t,s.now+.1,.3)*(1-sm(t,s.soap-.15,.15)); s.title(c,["Always *120 degrees*"],205,108,min(1,g),max(.01,g))
        g=pop(t,s.soap+.1,.3); s.title(c,["*Soap film* finds it","all by itself!"],185,104,min(1,g),max(.01,g))
        x,y=A_("lw"); g=pop(t,.75,.25)*(1-sm(t,s.cross-.4,.2)); s.tagp(c,"100 ft",x+62,y,40,"#FFFFFF",g)
        for k,b,z in(("300 feet",s.three+.95,s.cross-.35),("283 feet",s.cross+.55,s.split+.05)): g=pop(t,b,.25)*(1-sm(t,z,.15)); s.tagp(c,k,540,1400,70,"#FFFFFF",g)
        g=pop(t,s.split+.12,.2)*(1-sm(t,s.now-.05,.2)); s.tagp(c,f"{LEN(DS*step(t-s.split-.10,8.2,3.9)):.0f} feet",540,1400,78,YEL,g)
        for i in range(2):
            for j in range(3): x,y=A_(f"d{i}{j}"); g=pop(t,s.degs+.10*(3*i+j),.25)*(1-sm(t,s.soap-.2,.15)); s.tagp(c,"120°",x,y,37,YEL if i==0 else "#FFFFFF",g)
    def sounds(s):
        o=[(.05+.13*i,"mar",note(4+2*i),.38,-.4+.26*i) for i in range(4)]+[(s.three-.05+.45*i,"tick",900.+120*i,.35,-.3+.3*i) for i in range(3)]+[(s.three+.95,"wood",250.,.45,0.),(s.cross+.5,"wood",330.,.5,0.)]
        o+=[(s.split+.10,"clack",900.,.45,0.),(s.split+.20,"bell",note(11),.28,0.)]+[(s.split+.28+.06*i,"mar",note(7+i),.28,-.4+.26*i) for i in range(4)]+[(s.degs+.10*i,"mar",note(8+i),.28,-.4+.16*i) for i in range(6)]
        o+=[(s.soap-.02+.05*i,"clack",1500.+150*i,.25,-.3+.2*i) for i in range(4)]+[(s.soap+.40,"clack",620.,.5,0.),(s.soap+.44,"soft",note(3),.5,0.)]+[(s.soap+.62+.24*i,"soft",note(6+i%3),.34-.05*i,(-1)**i*.3) for i in range(5)]+[(s.soap+1.9,"bell",note(13),.28,0.)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.soap-.1,"whoosh"),(s.only,"ding")]
if __name__=="__main__": S108(D).cli()
