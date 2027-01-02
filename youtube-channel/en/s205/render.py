"""The cat on the slipping ladder: a quarter circle."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
CA,CB,CC,CL="#FF4B5C","#FFFFFF","#FFC93C","#FF7DBB"
class S205(Real):
    BEATS=dict(pulls=("q","pulls"),which=("q","Which path"),aa=("q","A, B"),bb=("q","B, or"),cc=("q","or C"),itsc=("a","It's C"),quarter=("a","A perfect"),look=("w","Look at"),corner=("w","corner"),however=("w","However"),always=("w","the cat is"),half=("w","exactly half"),higher=("x","And if"),then=("x","Then it"),ell=("x","an ellipse"))
    HOLD={"a":.75,"w":.45,"x":2.0}; SUBT="quarter"; SUBD=.5
    def draw(s,c,t):
        s.shade(c,0,430,.60); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.itsc-.15,.2)); s.title(c,["Which path does","*the cat* take?"],200,104,a,1+.05*pop(t,s.which,.3)); s.timer(c,t,372)
        for i,(k,b,col) in enumerate((("A",s.aa,CA),("B",s.bb,CB),("C",s.cc,CC))):
            g=pop(t,s.which+.35+.28*i,.3); out=1-sm(t,s.go+1.25,.25) if k!="C" else 1-sm(t,s.itsc+.45,.2); g*=max(0,out); z=1+.45*max(0,1-abs(t-b-.14)/.22)+(.35*pop(t,s.itsc,.3) if k=="C" else 0)
            if g>.01: x,y=A(k); c.save(); c.translate(x+(0 if k!="C" else 26),y-(0 if k!="C" else 26)); c.scale(g*z,g*z); c.drawCircle(0,0,47,P("#0B142B")); c.drawCircle(0,0,40,P(col)); text(c,k,0,20,56,"#0B142B",1,900,"c"); c.restore()
        g=pop(t,s.itsc,.3)*(1-sm(t,s.quarter-.08,.15)); s.title(c,["It's *C!*"],250,140,min(1,g),max(.01,g))
        g=pop(t,s.quarter,.35)*(1-sm(t,s.look-.1,.2)); s.title(c,["A perfect","*quarter circle!*"],182,98,min(1,g),max(.01,g))
        g=e(t,s.look,.25)*(1-sm(t,s.always-.05,.2)); s.title(c,["Look at","*the corner*"],182,98,g)
        g=e(t,s.always,.25)*(1-sm(t,s.higher-.1,.2)); s.title(c,["Always *half a ladder*","from the corner"],200,92,g)
        g=e(t,s.corner+.25,.25)*(1-sm(t,s.higher-.4,.2))
        if g>0:
            for k,dx,dy in(("hc",-4,-4),("ht",0,0),("hf",0,0)): x,y=A(k); free=1. if k!="hc" else min(1,max(0,(min(max(abs(A(q)[0]-x)/165,abs(A(q)[1]-y)/78) for q in("ht","hf"))-.92)/.12)); s.tagp(c,"½ ladder" if k=="hc" else "½",x+dx,y+dy,50,CL,g*free)
        g=e(t,s.higher,.25)*(1-sm(t,s.ell-.05,.15)); s.title(c,["And if the cat","sits *higher?*"],200,104,g)
        g=pop(t,s.ell,.35); s.title(c,["Then it's","*an ellipse*"],200,116,min(1,g),max(.01,g))
    def sounds(s):
        a1,d1=s.go-.20,1.35; a2=s.however-.05; d2=max(2.2,s.half+.55-a2); a3=s.then-.15; d3=max(1.2,s.ell+.15-a3); sq=lambda a,d,n,v:[(a+d*((i+.5)/n)**.62,"clack",900.+60*i,v,-.1+.5*i/n) for i in range(n)]
        o=[(.12+.07*i,"clack",1000.+80*i,.34,.4) for i in range(5)]+[(s.which+.10+.28*i,"mar",note(3+2*i),.34,-.2+.2*i) for i in range(3)]
        o+=sq(a1,d1,11,.34)+[(a1+d1*(i/9)**.6,"mar",note(12-i),.28,.05*i) for i in range(10)]+[(a1+d1,"thud",95.,.7,.2),(a1+d1+.34,"soft",note(6),.4,0)]+[(s.quarter+.1*i,"bell",note(7+2*i),.26,0) for i in range(3)]
        o+=[(s.corner+.1*i,"bell",note(5+2*i),.24,-.3+.2*i) for i in range(3)]+sq(a2,d2,14,.22)+[(a2+d2*i/10,"mar",note(4+i%7),.22,0) for i in range(11)]+[(a2+d2,"thud",100.,.5,.2)]
        o+=[(s.higher+.40,"wood",240.,.6,0)]+sq(a3,d3,10,.34)+[(a3+d3*(i/8)**.6,"mar",note(13-i),.28,0) for i in range(9)]+[(a3+d3,"thud",95.,.7,.2)]+[(s.ell+.1*i,"bell",note(6+2*i),.26,0) for i in range(3)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.go-.25,"whoosh"),(s.itsc,"ding"),(s.look-.35,"whoosh"),(s.higher-.75,"whoosh"),(s.then-.15,"whoosh"),(s.ell+.05,"ding")]
if __name__=="__main__": S205(D).cli()
