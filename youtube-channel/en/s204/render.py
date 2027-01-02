"""Three houses, three utilities, nine lines: not on flat ground, but on a donut."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S204(Real):
    LAND=((.34,105.,.6),)
    BEATS=dict(water=("q","water"),power=("q","power"),net=("q","internet"),can=("q","Can you"),without=("q","without"),flat_=("a","On flat"),nobody=("a","nobody"),eight=("a","Eight"),ninth=("a","But the"),blocked=("a","always blocked"),donut=("w","Now put"),last=("w","The last"),dives=("w","dives"),comes=("w","and comes"),hole=("w","the hole"),ball_=("x","on a ball"))
    HOLD={"a":1.25,"w":1.55,"x":2.1}; SUBT="hole"; SUBD=.75
    def draw(s,c,t):
        s.shade(c,0,430,.42); s.shade(c,1920,1330,.30); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.flat_-.1,.2)); s.title(c,["Connect them all,","*no crossings!*"],200,104,a,1+.05*pop(t,s.without,.3)); s.timer(c,t,372)
        for k,w,y in(("h1",s.water,"water"),("h3",s.power,"power"),("h5",s.net,"internet")):
            g=pop(t,w,.25)*(1-sm(t,w+1.5,.2))
            if g>0: X,Y=A(k); s.tagp(c,y,min(max(X,120),960),Y-26,50,{"water":"#8FDCFF","power":YEL,"internet":"#FFB0DE"}[y],g)
        for k in("h2","h4"):
            g=pop(t,s.cd+.1,.3)*(1-sm(t,s.flat_-.1,.2))
            if g>0: X,Y=A(k); text(c,"?",X,Y+10,120*g+1,YEL,min(1,g),900,"c",out=12)
        g=e(t,s.flat_,.25)*(1-sm(t,s.eight-.05,.15)); s.title(c,["On flat ground:","*nobody can*"],200,104,g)
        g=pop(t,s.eight,.3)*(1-sm(t,s.ninth-.1,.2)); s.title(c,["*8 lines* work"],250,120,min(1,g),max(.01,g))
        g=e(t,s.ninth,.25)*(1-sm(t,s.donut-.1,.2)); s.title(c,["Number 9:","*always blocked*"],200,104,g)
        for k,t0,t1 in(("x1",s.A1+.34,s.A2-.26),("x2",s.A2+.50,s.donut-.05)):
            g=pop(t,t0,.25)*(1-sm(t,t1,.15))
            if g>.01: X,Y=A(k); s.markp(c,False,X,Y,min(1,g),22*g+.1,46*g+.1)
        g=pop(t,s.donut+.25,.35)*(1-sm(t,s.last-.05,.15)); s.title(c,["The same town","on a *donut*"],200,104,min(1,g),max(.01,g))
        g=e(t,s.last,.25)*(1-sm(t,s.comes-.05,.15)); s.title(c,["Number 9 dives","*under the edge ...*"],200,98,g)
        g=e(t,s.comes,.25)*(1-sm(t,s.hole+.40,.15)); s.title(c,["... and comes up","*through the hole!*"],200,98,g)
        g=pop(t,s.hole+.45,.35)*(1-sm(t,s.ball_-.65,.2)); s.title(c,["*9 of 9!*"],250,150,min(1,g),max(.01,g))
        g=pop(t,s.ball_-.35,.35); s.title(c,["Would it work","on a *ball?*"],182,98,min(1,g),max(.01,g))
        g=pop(t,s.ball_+.35,.3)
        if g>0: X,Y=A("ball"); text(c,"?",X,Y+110,300*g+1,YEL,min(1,g),900,"c",out=20)
    def sounds(s):
        fl=[s.water-.05,s.net-.05,s.power-.05,s.flat_+.05,s.flat_+.38,s.flat_+.71,s.flat_+1.04,s.eight-.10]; o=[]
        for j,t0 in enumerate(fl): o+=[(t0+.09*i,"mar",note(3+j%5+i),.30,-.3+.15*i) for i in range(4)]
        for a,d in((s.A1,.36),(s.A2,.53)): o+=[(a+.09*i,"mar",note(4+i),.28,0) for i in range(4)]+[(a+d,"thud",90.,.8,0),(a+d+.02,"clack",500.,.5,0)]
        d=s.hole+.45-s.dives+.15; o+=[(s.donut+.35,"wood",170.,.6,0)]+[(s.dives-.15+d*i/16,"mar",note(1+i),.30,.5*math.sin(math.tau*i/16)) for i in range(17)]+[(s.hole+.5+.1*i,"bell",note(7+2*i),.30,0) for i in range(5)]+[(s.hole+.92+.09*i,"wood",200.+20*i,.35,-.3+.12*i) for i in range(6)]+[(s.ball_-.2,"wood",150.,.6,0)]
        return o
    def __init__(s,d): super().__init__(d); s.A1=s.ninth-.20; s.A2=max(s.blocked+.22,s.A1+1.02); s.UI+=[(s.donut+.05,"whoosh"),(s.dives-.1,"whoosh"),(s.hole+.45,"ding"),(s.ball_-.55,"whoosh")]
if __name__=="__main__": S204(D).cli()
