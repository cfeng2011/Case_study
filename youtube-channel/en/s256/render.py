"""Black dots on the windshield"""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
import random
DARK="#0B142B"; RD="#FF4D5E"; YL="#FFC93C"; PK="#FF6FB1"
class S256(Real):
    BEATS=dict(why=("q","Why does every"),dot=("q","these little black"),a_=("a","To protect"),scr=("w","Your windshield"),glu=("w","It's glued"),sun=("w","But sunlight"),ban=("w","So a black band"),shd=("w","like a sunshade"),hrd=("w","And a hard edge"),stre=("w","stress in"),fad=("w","So the black fades"),dbd=("w","dot by dot"),loo=("x","Look behind"),sam=("x","the same dots"),too=("x","Because that's"))
    HOLD={"q":1.62,"a":1.15,"w":1.0,"x":2.4}; SUBT="a_"; SUBD=-.1; DISP=()
    def draw(s,c,t):
        s.shade(c,0,430,.50); s.shade(c,1920,1330,.42); A=s.an; off=lambda a,d=.15:1-sm(t,a,d); T=s.total; C2,C3,C4=s.sun-.14,s.hrd-.14,s.loo-.14
        s.title(c,["Why these","*black dots?*"],196,126,e(t,1.36,.2)*off(s.go-.02)); s.timer(c,t,372)
        g=e(t,2.30,.25)*off(s.go-.05)
        if g>0 and "d" in s._A: x,y=A("d"); q=10*math.sin(t*6); s.arrow(c,x-20+q,y-360+q,x-88+q,y-196+q,YEL,g,20)
        g=pop(t,s.a_,.25)*off(s.scr-.12); s.title(c,["To protect","*the glue!*"],176,112,min(1,g),.8+.2*g)
        g=pop(t,s.a_+.55,.25)*off(s.scr-.4)
        if g>0: x,y=A("gl"); s.tagp(c,"glue",x,y+120,78,PK,min(1,g),DARK); 
        s.title(c,["No *screws* here"],236,118,e(t,s.scr,.2)*off(s.glu-.14)); g=pop(t,s.scr+1.05,.2)*off(s.glu-.06)
        if g>0: s.markp(c,False,*s.upr(540,870),min(1,g),34,150)
        g=pop(t,s.glu,.25)*off(C2-.05); s.title(c,["It's *glued* in!"],236,126,min(1,g),.8+.2*g)
        s.title(c,["Sunlight would","*destroy the glue*"],196,112,e(t,s.sun,.2)*off(s.ban-.14)); s.title(c,["So: a","*black band*"],196,122,e(t,s.ban,.2)*off(s.shd-.14)); g=pop(t,s.shd,.25)*off(C3-.05); s.title(c,["Like a","*sunshade!*"],196,126,min(1,g),.8+.2*g)
        if C2<=t<C3:
            g=e(t,s.sun+.15,.25); x,y=A("gl"); s.tagp(c,"glue",x,y+62,60,PK,g,DARK); x,y=A("pane"); s.tagp(c,"windshield",x+40,y,54,"#DFF8FF",g,DARK)
            g=pop(t,s.sun+1.25,.25)*off(s.ban-.16)
            if g>0: x,y=A("gl"); s.markp(c,False,x+235,y-130,min(1,g),17,44)
            g=pop(t,s.ban+1.5,.25)
            if g>0: x,y=A("gl"); s.markp(c,True,x+235,y-130,min(1,g),17,40)
        # the oven
        s.title(c,["Hot glass with","a *hard edge*"],196,112,e(t,s.hrd,.2)*off(s.stre-.02)); g=pop(t,s.stre+.12,.25)*off(s.fad-.14); s.title(c,["Hard edge:","*stress!*"],196,126,min(1,g),.8+.2*g); s.title(c,["So the black","*fades out*"],196,118,e(t,s.fad,.2)*off(s.dbd-.14)); g=pop(t,s.dbd,.25)*off(C4-.05); s.title(c,["*Dot* by *dot!*"],236,132,min(1,g),.8+.2*g)
        if C3<=t<C4:
            g=e(t,s.hrd+.55,.25)*off(s.fad-.1); x,y=A("hot"); s.tagp(c,"hot",x,y,70,"#FF6A1A",g,"#FFFFFF"); x,y=A("cold"); s.tagp(c,"less hot",x+60,y,70,"#DFF8FF",g,DARK)
            g=e(t,s.stre-.1,.25)*off(s.fad-.12)
            if g>0:
                _,y=A("edge"); k=int(t*15); rg=random.Random(k//2); xl=s.upr(0,0)[0]; xl=xl-20 if s.W<1200 else A("edge")[0]-562; pts=[(xl+x,y+rg.uniform(8,30)*(1 if i%2 else -1)) for i,x in enumerate(range(0,1140,38))]; p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
                for col,w,a in((DARK,24,.8),("#FFFFFF",13,1.)): P_=P(col,a*g,w); P_.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,P_)
                u=sm(t,s.stre+.25,.35); rg=random.Random(9)
                for x0,ln in((590,520),(880,430)):
                    x,yy=s.upr(x0,0)[0],y; p=skia.Path(); p.moveTo(x,yy); n=11
                    for i in range(int(n*u)): x+=rg.uniform(-52,52); yy+=ln/n; p.lineTo(x,yy)
                    for col,w,a in((DARK,17,.55),("#FFFFFF",8,1.)): P_=P(col,a*g,w); P_.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p,P_)
            g=pop(t,s.dbd+.9,.25)
            if g>0: s.markp(c,True,*s.upr(880,1230),min(1,g),24,70)
        s.title(c,["Look behind","*the mirror*"],196,118,e(t,s.loo,.2)*off(s.sam-.12)); g=pop(t,s.sam,.25)*off(s.too-.14); s.title(c,["The *same* dots!"],236,120,min(1,g),.8+.2*g); g=pop(t,s.too,.25); s.title(c,["Glued on,","*too!*"],196,126,min(1,g),.8+.2*g)
        g=e(t,s.sam+.05,.2)*off(T-2.5,.2)
        if g>0 and "m" in s._A: x,y=A("m"); q=10*math.sin(t*6); s.arrow(c,x-330-q,y+250+q,x-205-q,y+105+q,YEL,g,20)
    def sounds(s):
        rg=random.Random(5); C2,C3,C4=s.sun-.14,s.hrd-.14,s.loo-.14; o=[(s.dot,"mar",note(5),.34,0),(2.3,"soft",note(8),.36,-.2),(s.cd,"bell",note(3),.2,0)]+[(s.dot+.3+.07*i,"tick",1900+70*i,.14,-.4+.05*i) for i in range(14)]
        o+=[(s.a_,"bell",note(9),.34,0),(s.a_+.05,"wood",210.,.6,0),(s.a_+.55,"mar",note(7),.34,0)]+[(s.a_+.08+.05*i,"soft",240+40*i,.16,0) for i in range(7)]+[(s.scr-.08,"thud",80.,.8,0)]
        o+=[(s.scr+.08+.05*i,"clack",620+60*i,.34,-.5+.14*i) for i in range(8)]+[(s.scr+.98+.04*i,"tick",2400+120*i,.34,-.5+.14*i) for i in range(8)]+[(s.scr+1.9+.11*i,"clack",900+rg.uniform(-150,200),.16,rg.uniform(-.5,.5)) for i in range(7)]
        o+=[(s.glu+.03+.05*i,"wood",130+13*i,.34,0) for i in range(14)]+[(s.glu+.86,"thud",70.,1.,0),(s.glu+.88,"clack",240.,.5,0)]
        o+=[(C2+.3+.11*i,"tick",3000+300*(i%3),.07,-.3) for i in range(18)]+[(s.sun+.75+.10*i,"clack",300+260*rg.random(),.20+.01*i,-.35) for i in range(13)]+[(s.sun+1.25,"mar",note(1),.4,-.3)]+[(s.ban+.2+.07*i,"soft",300+22*i,.18,-.3) for i in range(16)]+[(s.ban+1.5,"bell",note(9),.32,-.3),(s.shd+.1,"mar",note(8),.3,-.3),(s.shd+.45,"mar",note(10),.3,-.3)]
        o+=[(s.hrd+.1+.06*i,"wood",90+40*rg.random(),.16,rg.uniform(-.5,.5)) for i in range(70)]+[(s.stre+.12,"mar",note(1),.42,0),(s.stre+.25,"clack",1500.,.6,0),(s.stre+.28,"tick",3300.,.6,0),(s.stre+.36,"tick",2700.,.5,.3),(s.stre+.47,"tick",3600.,.4,-.3)]
        o+=[(s.fad+.10+.21*r+.018*i,"mar",note(12-r),.13,-.5+.1*i) for r in range(8) for i in range(9)]+[(s.dbd+.9,"bell",note(11),.34,.2)]
        return o+[(s.loo+.2,"soft",note(5),.34,0),(s.sam,"bell",note(9),.34,0)]+[(s.sam+.1+.05*i,"tick",2100+60*i,.12,0) for i in range(12)]+[(s.too,"bell",note(12),.34,0),(s.too+.14,"bell",note(14),.26,.2)]
    def __init__(s,d): super().__init__(d); s.UI+=[(.02,"whoosh"),(s.dot-.3,"whoosh"),(s.sun-.14,"whoosh"),(s.hrd-.14,"whoosh"),(s.fad-.1,"whoosh"),(s.loo-.14,"whoosh")]
if __name__=="__main__": S256(D).cli()
