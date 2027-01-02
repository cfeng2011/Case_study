"""Two linked rubber rings, grown together at one spot, come apart without a cut."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S180(Real):
    SUBT="meet"; SUBD=1.6; HOLD={"a":1.5,"w":1.1,"x":1.5}
    BEATS=dict(soft=("q","soft rubber"),can=("q","Can you"),wo=("q","without"),yes=("a","You can"),stretch=("a","Stretch the"),two_=("a","two feet"),f1=("a","One foot"),f2=("a","The other one"),meet=("a","They meet"),free=("a","the rings are free"),nocut=("w","No cut"),backw=("w","And it works"),linked=("w","linked"),unlinked=("w","unlinked"),what=("x","But what"),notj=("x","not joined"),still=("x","Could you"))
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        T=lambda L,y,z,a,b,g=0: s.title(c,L,y,z,(e(t,a,.25) if not g else min(1,pop(t,a,.3)))*(1-sm(t,b,.15)),1. if not g else max(.01,pop(t,a,.3)))
        T(["Unlink the 2 rings","*without cutting!*"],185,106,-1,s.go-.1); s.timer(c,t,372); x,y=A("joint"); g=pop(t,s.soft-.9,.25)*(1-sm(t,s.go-.15,.15)); s.arrow(c,x-10,y+210,x-4,y+60,YEL,min(1,g),16) if g>0 else 0; s.tagp(c,"joined here!",x-10,y+250,58,YEL,g)
        T(["*You can!*"],205,150,s.yes,s.stretch-.1,1); T(["Stretch the joint","*into 2 feet*"],185,106,s.stretch,s.f1-.1); T(["*Foot 1* walks","around the front"],185,106,s.f1,s.f2-.1); T(["*Foot 2* walks","around the back"],185,106,s.f2,s.meet-.1); T(["They *meet* again ..."],205,104,s.meet,s.free-.05); T(["*... and they're FREE!*"],205,100,s.free,s.nocut-.1,1)
        T(["*No* cut, *no* glue"],205,112,s.nocut,s.backw-.1); T(["It works *backward*, too"],205,90,s.backw,s.linked-.08); T(["*Linked ...*"],205,140,s.linked-.05,s.unlinked-.05,1); T(["*Unlinked!*"],205,146,s.unlinked+.45,s.what-.35,1)
        T(["What if they are","*not joined?*"],185,110,s.what,s.total+1)
        for k,col,dx,dy in(("ft1",YEL,-10,125),("ft2","#FFFFFF",20,-125)): x,y=A(k); s.tagp(c,k[2],x+dx,y+dy,74,col,pop(t,s.two_,.25)*(1-sm(t,s.meet+.1,.15)))
    def sounds(s):
        o=[(s.yes,"bell",note(8),.3,0.)]+[(a+.03*j,"soft",190.*2**(j/8),.24,0.) for a in(.06,.66) for j in range(8)]+[(a+.30,"mar",note(2),.30,0.) for a in(.06,.66)]; 
        o+=[(s.stretch+.15+.07*j,"soft",170.*2**(j/10),.24,0.) for j in range(11)]+[(s.two_,"mar",note(5),.34,-.3),(s.two_+.12,"mar",note(7),.34,.3)]
        for a,lo in((s.f1,210.),(s.f2,250.)): o+=[(a-.05+.32*j+.17,"wood",lo*2**(j/12),.55,-.3+.12*j) for j in range(5)]
        o+=[(s.meet-.02,"thud",120.,.6,0.),(s.free,"bell",note(11),.3,0.)]
        return o+[(s.backw-.1+.07*j,"soft",520.*2**(-j/8),.15,0.) for j in range(14)]+[(s.linked+.02,"thud",130.,.5,0.)]+[(s.unlinked-.1+.07*j,"soft",220.*2**(j/8),.15,0.) for j in range(13)]+[(s.unlinked+.88,"wood",300.,.5,0.)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.free-.02,"ding"),(s.meet+.5,"whoosh"),(s.what-.4,"whoosh")]
if __name__=="__main__": S180(D).cli()
