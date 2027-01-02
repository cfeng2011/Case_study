"""Nobody drills a hole into a pencil. So how does the lead get inside?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
class S226(Real):
    BEATS=dict(dri=("q","drills a hole"),howq=("q","So how"),a_=("a","It's a sandwich"),take=("w","Take a flat"),groo=("w","and cut eight"),lead_=("w","Put a lead"),glu=("w","Glue a second"),cutb=("w","and cut the whole"),eigh=("w","eight pencils"),look=("x","Now look"),line_=("x","the line"))
    HOLD={"q":1.62,"a":.75,"w":.9,"x":1.6}; SUBT="a_"; SUBD=.35; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        g=pop(t,s.dri+.28,.25)*off(s.howq-.05,.2); x,y=A("end"); g>0 and s.markp(c,False,x,y,g,44,150*g)
        s.title(c,["How does the","*lead get in?*"],196,116,e(t,s.howq,.25)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.3)*off(s.take-.1); s.title(c,["It's a *sandwich!*"],236,112,min(1,g),max(.01,g))
        s.title(c,["1. A flat","*piece of wood*"],196,108,e(t,s.take+.1,.25)*off(s.groo-.08)); s.title(c,["2. Cut","*8 grooves*"],196,112,e(t,s.groo,.25)*off(s.lead_-.1)); s.title(c,["3. Put in","*8 leads*"],196,112,e(t,s.lead_,.25)*off(s.glu-.1)); s.title(c,["4. Glue a second","*piece on top*"],196,104,e(t,s.glu,.25)*off(s.cutb-.08)); s.title(c,["5. Cut it …"],236,116,e(t,s.cutb,.25)*off(s.eigh-.05))
        g=pop(t,s.eigh,.3)*off(s.look-.1); s.title(c,["*8 pencils!*"],236,136,min(1,g),max(.01,g))
        s.title(c,["Look at *your*","pencil's end"],196,108,e(t,s.look,.25)*off(s.line_-.1)); s.title(c,["See the line?","*Two halves!*"],196,112,e(t,s.line_,.25))
        for a,b,n in((s.groo+.20,s.groo+1.35,"cy1"),(s.cutb+.28,s.cutb+1.53,"cy2")): s.chips(c,t,a,b)
        g=e(t,s.line_-.05,.5)
        if g>0:
            M=[A(f"m{i}") for i in range(4)]; k=1+.25*math.sin(t*7)
            for (x0,y0),(x1,y1) in((M[1],M[0]),(M[2],M[3])): c.drawLine(x0,y0,x0+(x1-x0)*g,y0+(y1-y0)*g,P(YEL,.45,34*k,blur=10)); c.drawLine(x0,y0,x0+(x1-x0)*g,y0+(y1-y0)*g,P("#FFF3B0",.95,9))
    def chips(s,c,t,a,b):
        """wood chips that fly off behind the cutter"""
        if not a<=t<=b+.5: return
        (x0,y0),(x1,y1)=s.an("wl"),s.an("wr"); rg=random.Random(int(a*77))
        for i in range(90):
            T=a+(b-a)*i/90; u=(t-T)/.48; f,vx,vy,q=rg.random(),rg.uniform(-190,190),rg.uniform(260,620),rg.random()
            if 0<=u<1: X=x0+(x1-x0)*f+vx*u; Y=y0+(y1-y0)*f-vy*u+900*u*u; c.save(); c.translate(X,Y); c.rotate(q*360+u*500); rr(c,-11,-4,22,8,3,("#F3C58F","#D99A5B","#FFE0B4")[i%3],1-u**3); c.restore()
    def sounds(s):
        rg=random.Random(3); o=[(.12+.045*i,"tick",rg.uniform(900,1300),.30,-.2) for i in range(20)]+[(s.dri+.30,"clack",300.,.8,0),(s.dri+.33,"mar",note(0),.36,0)]
        o+=[(s.a_+.02,"mar",note(7),.36,0),(s.a_+.14,"mar",note(9),.36,0),(s.a_+.26,"bell",note(11),.36,0),(s.a_+.10,"clack",700.,.7,0),(s.a_+.50,"wood",240.,.7,-.2)]+[(x,"wood",150.,.40,q) for x,q in((s.a_+.71,-.3),(s.a_+1.11,-.3),(s.a_+.83,.3),(s.a_+1.23,.3))]
        o+=[(s.take+.36,"thud",100.,.95,0),(s.take+.37,"wood",210.,.9,0)]+[(s.groo+.20+1.15*i/26,"tick",rg.uniform(1500,2600),.34,-.3+.6*i/26) for i in range(26)]+[(s.lead_+.38+.10*i,"clack",1100.+90*i,.50,-.5+.14*i) for i in range(8)]+[(s.lead_+.38+.10*i,"mar",note(3+i),.20,-.5+.14*i) for i in range(8)]
        o+=[(s.glu+.05+.06*i,"soft",note(2+i),.24,0) for i in range(8)]+[(s.glu+.96,"thud",90.,1.,0),(s.glu+.97,"wood",180.,.9,0)]+[(s.cutb+.28+1.25*i/34,"tick",rg.uniform(1100,2100),.36,(-.4,.4)[i%2]) for i in range(34)]
        return o+[(s.eigh+.50+.07*i,"mar",note(4+i),.30,-.5+.14*i) for i in range(8)]+[(s.eigh+.66+.07*i,"wood",170.+15*i,.34,-.5+.14*i) for i in range(8)]+[(s.line_+.02,"bell",note(8),.34,0),(s.line_+.16,"bell",note(12),.34,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.dri+.62,"whoosh"),(s.howq-.2,"whoosh"),(s.a_-.03,"whoosh"),(s.take-.35,"whoosh"),(s.groo-.2,"whoosh"),(s.glu+.55,"whoosh"),(s.cutb-.1,"whoosh"),(s.look-.1,"whoosh")]
if __name__=="__main__": S226(D).cli()
