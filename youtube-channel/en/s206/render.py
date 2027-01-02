"""A round loaf in five equally thick slices: every slice has the same amount of crust."""
import sys,os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D+"/../b3")
from real import *
class S206(Real):
    LAND=((.30,105.,.6),)
    BEATS=dict(cut=("q","cut into"),slices=("q","slices"),which=("q","Which slice"),crust=("q","crust"),none=("a","None of"),all_=("a","They all"),same=("a","the same amount"),end_=("w","The end"),smallb=("w","small"),flat_=("w","almost flat"),mid_=("w","The middle"),big_=("w","is big"),up_=("w","stands up"),even=("x","It even"),ten=("x","ten slices"),arch=("x","Archimedes"),ball_=("x","a ball"))
    HOLD={"a":1.25,"w":.45,"x":1.6}; SUBT="same"; SUBD=.55
    def draw(s,c,t):
        s.shade(c,0,430,.62); s.shade(c,1920,1330,.50); A=s.an
        a=e(t,-1,.25)*(1-sm(t,s.none-.1,.2)); s.title(c,["Which slice has","the *most crust?*"],200,104,a,1+.05*pop(t,s.crust,.3)); s.timer(c,t,372)
        for k in range(5):
            g=pop(t,s.which+.10*k,.3)*(1-sm(t,s.none-.1+.04*k,.15))
            if g>0: x,y=A(f"n{k}"); c.save(); c.translate(x,y); c.scale(g,g); c.drawCircle(0,0,47,P("#0B142B")); c.drawCircle(0,0,40,P(YEL)); text(c,str(k+1),0,20,56,"#0B142B",1,900,"c"); c.restore()
            g=pop(t,s.all_+.65+.07*k,.3)*(1-sm(t,s.end_-.45,.2))
            if g>0: x,y=A(f"n{k}"); s.tagp(c,"20%",x,y+6,48,YEL,g)
        g=pop(t,s.none,.3)*(1-sm(t,s.all_-.08,.15)); s.title(c,["*None* of them!"],250,120,min(1,g),max(.01,g))
        g=pop(t,s.all_,.35)*(1-sm(t,s.end_-.1,.2)); s.title(c,["All *the same!*"],250,128,min(1,g),max(.01,g))
        g=e(t,s.end_,.25)*(1-sm(t,s.even-.1,.2)); s.title(c,["Same *crust*,","different slices"],190,98,g)
        for k,b,dx,L in(("e1",s.smallb,0,("small,","*flat* crust")),("e3",s.big_,10,("big,","*steep* crust"))):
            g=pop(t,b,.3)*(1-sm(t,s.even-.25,.15))
            if g>0:
                x,y=A(k); c.save(); c.translate(x+dx,1292); c.scale(g,g)
                for q,z in enumerate(L):
                    P_=[(p,h%2) for h,p in enumerate(z.split("*")) if p]; X=-sum(tw(p,62) for p,_ in P_)/2
                    for p,h in P_: text(c,p,X,q*72,62,YEL if h else "#FFFFFF",1,800,"l",out=10); X+=tw(p,62)
                c.restore()
        g=e(t,s.even,.25)*(1-sm(t,s.arch-.1,.2)); s.title(c,["Even with","*10 slices*"],200,112,g)
        for k in range(10):
            g=pop(t,s.ten+.35+.05*k,.25)*(1-sm(t,s.arch-.3,.15))
            if g>0 and k%2==0: x,y=A(f"t{k}"); s.tagp(c,"10%",x,y,38,YEL,g)
        g=e(t,s.arch,.25); s.title(c,["Archimedes:","*a ball in a can*"],200,100,g)
    def sounds(s):
        o=[(s.cut-.05+.27*i,"clack",1300.,.5,-.3+.2*i) for i in range(4)]+[(s.cut-.02+.27*i,"wood",170.+10*i,.5,-.3+.2*i) for i in range(4)]+[(s.which+.10*k,"mar",note(3+k),.3,-.3+.15*k) for k in range(5)]
        o+=[(s.none+.30+.06*i,"soft",note(9-i),.3,0) for i in range(5)]+[(s.all_+.05*i,"mar",note(3+i),.3,0) for i in range(10)]+[(s.same+.1*i,"bell",note(7+2*i),.26,0) for i in range(3)]
        o+=[(s.smallb,"mar",note(8),.35,0),(s.flat_,"soft",note(5),.4,0),(s.big_,"mar",note(4),.35,0),(s.up_,"soft",note(8),.4,0)]
        o+=[(s.ten+.05*i,"mar",note(3+i),.28,-.4+.09*i) for i in range(10)]+[(s.arch,"thud",95.,.7,0)]+[(s.ball_+.1*i,"bell",note(6+2*i),.26,0) for i in range(4)]
        return o
    def __init__(s,d): super().__init__(d); s.UI+=[(s.all_-.05,"whoosh"),(s.same,"ding"),(s.end_-.3,"whoosh"),(s.even-.3,"whoosh"),(s.ten,"whoosh"),(s.arch-.25,"whoosh")]
if __name__=="__main__": S206(D).cli()
