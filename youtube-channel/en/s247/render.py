"""Why does a pencil have six sides?"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
DARK="#0B142B"; RED_="#FF6B78"
class S247(Real):
    BEATS=dict(sixn=("q","have six"),rolw=("q","Just so"),a_=("a","No"),save=("a","It also"),cutb=("w","Pencils are cut"),onebo=("w","One board"),eigh=("w","eight round"),sixs=("w","But with six"),nine=("w","Nine"),free=("w","That's one more"),stil=("x","And it still"))
    HOLD={"q":1.62,"a":1.0,"w":1.1,"x":2.2}; SUBT="a_"; SUBD=.1; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d)
        s.title(c,["Why does a pencil","have *six sides?*"],196,110,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=pop(t,s.a_,.22)*off(s.save-.04,.1); s.title(c,["*No!*"],236,140,min(1,g),.8+.2*g); g=pop(t,s.save+.06,.25)*off(s.cutb-.14); s.title(c,["It *saves wood!*"],236,118,min(1,g),.8+.2*g)
        s.title(c,["Cut out of","*flat boards*"],196,118,e(t,s.cutb,.2)*off(s.onebo-.06)); s.title(c,["Same board,","*round* pencils:"],196,112,e(t,s.onebo,.2)*off(s.eigh-.05)); g=pop(t,s.eigh,.25)*off(s.sixs-.06); s.title(c,["Round: *8*"],236,132,min(1,g),.8+.2*g)
        s.title(c,["Six sides: …"],236,126,e(t,s.sixs,.2)*off(s.nine-.05)); g=pop(t,s.nine,.25)*off(s.free-.06); s.title(c,["Six sides: *9!*"],236,126,min(1,g),.8+.2*g); s.title(c,["1 pencil","*for free!*"],196,122,e(t,s.free,.2)*off(s.stil-.1)); s.title(c,["… and it","*doesn't roll!*"],196,118,e(t,s.stil,.2))
        for j in range(6):      # the six sides, counted
            g=pop(t,s.sixn+.10+.11*j,.2)*off(s.a_-.1)
            if g>0: x,y=A(f"s{j}"); text(c,str(j+1),x,y+22,62*min(1.15,.6+.4*g),YEL,min(1,g),800,"c",out=9)
        g=pop(t,s.cd-.35,.3)*off(s.a_-.05)
        if g>0: x,y=A("bigh"); s.tagp(c,"?",x,y-330,96*(1+.06*math.sin(t*6)),YEL,min(1,g),DARK)
        for k,(T,st,n,col) in enumerate(((s.eigh+.02,.085,8,"#FFFFFF"),(s.nine+.04,.075,9,"#FFFFFF"))):
            for i in range(n):
                g=pop(t,T+st*i,.2)*off(s.stil+.1)
                if g>0: x,y=A(f"n{k}{i}"); last=k==1 and i==8; text(c,str(i+1),x,y+20,(70 if not last else 92)*min(1.1,.6+.4*g),YEL if last else col,min(1,g),800,"c",out=9)
        g=pop(t,s.free+.25,.3)*off(s.stil-.50)
        if g>0: x,y=A("nin"); s.tagp(c,"FREE!",x+20,y-6,84,"#46D58C",min(1,g),DARK)
    def sounds(s):
        rg=random.Random(6); o=[(.33,"clack",430.,.7,-.3),(.34,"wood",210.,.7,-.3),(.86,"clack",400.,.8,-.3),(.87,"wood",190.,.8,-.3)]+[(s.sixn+.10+.11*j,"mar",note(1+j),.26,-.2) for j in range(6)]; r0=s.rolw+.30; u=.1
        while u<1.15: o.append((r0+u,"wood",230.+60*rg.random(),.10+.18*u,.3+.5*u)); u+=max(.035,.13-.09*u)
        o+=[(r0+1.50,"clack",820.,.55,.9),(r0+1.64,"clack",900.,.4,.9),(r0+1.74,"clack",860.,.28,.9),(s.rolw+.34,"wood",300.,.4,-.4),(s.rolw+.76,"wood",280.,.25,-.4),(s.cd,"bell",note(3),.2,0)]
        o+=[(s.a_,"thud",82.,.7,0),(s.a_+.55,"wood",170.,.7,0),(s.save+.2,"bell",note(9),.32,0),(s.save+1.19,"thud",70.,1.,0),(s.save+1.20,"wood",150.,.8,0),(s.save+1.43,"thud",66.,1.,0),(s.save+1.44,"wood",140.,.8,0)]
        for a,b in((s.cutb+.85,max(s.cutb+2.2,s.eigh-.05)),(s.sixs-.55,s.nine-.06)): o+=[(x,"tick",rg.uniform(700,1300),.22+.10*math.sin(x*3),.3*math.sin(x*5)) for x in np.arange(a,b,.022)]+[(a+.2*i,"thud",58.,.25,0) for i in range(int((b-a)/.2))]
        o+=[(s.eigh+.02+.085*i,"mar",note(1+i),.30,-.5+.14*i) for i in range(8)]+[(s.nine+.04+.075*i,"mar",note(1+i),.30,-.5+.125*i) for i in range(9)]+[(s.nine+.70,"bell",note(13),.42,.5),(s.free+.25,"bell",note(11),.34,.5),(s.free+.37,"bell",note(13),.3,.5)]
        return o+[(s.stil+.25+.06*i,"wood",210.+50*rg.random(),.14+.02*i,.2+.03*i) for i in range(20)]+[(s.stil+.25+math.sqrt(2*(5.3+3.7-1.03*i)/6.5)+.28,"clack",780.+60*rg.random(),.5,.9) for i in range(8)]+[(s.stil+.22+.1*i,"wood",330.,.25-.06*i,-.2) for i in range(4)]+[(s.total-2.,"bell",note(8),.22,0)]
    def __init__(s,d): super().__init__(d); s.UI+=[(s.save+.45,"whoosh"),(s.eigh-.02,"ding"),(s.stil-.1,"whoosh")]
import random
if __name__=="__main__": S247(D).cli()
